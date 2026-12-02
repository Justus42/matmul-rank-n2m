"""Messlauf zu Defektprofilen, Gegenproben und Ketten im gescherten Rahmen."""

from csv import DictWriter
import hashlib
from itertools import product
from pathlib import Path
from random import Random
from runpy import run_path
import signal
import sys
import time


HERE = Path(__file__).resolve().parent
REPO = HERE.parents[1]
COMMAND = "python3 -I -B erkundung/defektprofile/messlauf.py"

RANGSATZ = run_path(str(REPO / "erkundung/astra-lage-2/test/rangsatz.py"))
BASIS = RANGSATZ["basis"]
P = RANGSATZ["P"]
SEEDS = RANGSATZ["SEEDS"]

# --- GF(2^16) über x^16 + x^5 + x^3 + x^2 + 1 ---

GF_BITS = 16
GF_SIZE = 1 << GF_BITS
GF_ORDER = GF_SIZE - 1
GF_POLY = 0x1002D


def _build_gf_tables():
    exp_table = [0] * (2 * GF_ORDER)
    log_table = [0] * GF_SIZE
    val = 1
    for i in range(GF_ORDER):
        exp_table[i] = val
        exp_table[i + GF_ORDER] = val
        log_table[val] = i
        val <<= 1
        if val & GF_SIZE:
            val ^= GF_POLY
    if val != 1 or len(set(exp_table[:GF_ORDER])) != GF_ORDER:
        raise RuntimeError("GF(2^16)-Polynom ist nicht primitiv")
    return exp_table, log_table


GF_EXP, GF_LOG = _build_gf_tables()


def gf_mul_s(a, b):
    return 0 if (a == 0 or b == 0) else GF_EXP[GF_LOG[a] + GF_LOG[b]]


def gf_inv_s(a):
    if a == 0:
        raise ZeroDivisionError("Inverses von 0 in GF(2^16)")
    return GF_EXP[GF_ORDER - GF_LOG[a]]


def gf_scale(factor, vector):
    if factor == 0:
        return [0] * len(vector)
    lf = GF_LOG[factor]
    exp_t = GF_EXP
    log_t = GF_LOG
    return [0 if v == 0 else exp_t[lf + log_t[v]] for v in vector]


def gf_mul(left, right):
    exp_t = GF_EXP
    log_t = GF_LOG
    return [0 if (a == 0 or b == 0) else exp_t[log_t[a] + log_t[b]]
            for a, b in zip(left, right)]


def gf_add(*vectors):
    out = [0] * len(vectors[0])
    for vec in vectors:
        for i, v in enumerate(vec):
            out[i] ^= v
    return out


def gf_dot(left, right):
    acc = 0
    exp_t = GF_EXP
    log_t = GF_LOG
    for a, b in zip(left, right):
        if a and b:
            acc ^= exp_t[log_t[a] + log_t[b]]
    return acc


def gf_combine(multipliers, rows, width):
    if not rows:
        return [0] * width
    out = [0] * width
    exp_t = GF_EXP
    log_t = GF_LOG
    for mult, row in zip(multipliers, rows):
        if mult:
            lm = log_t[mult]
            for j, v in enumerate(row):
                if v:
                    out[j] ^= exp_t[lm + log_t[v]]
    return out


def gf_rref(rows, width):
    rows = [list(row) for row in rows]
    pivots = []
    exp_t = GF_EXP
    log_t = GF_LOG
    order = GF_ORDER
    for col in range(width):
        start = len(pivots)
        pivot = next((i for i in range(start, len(rows)) if rows[i][col]), None)
        if pivot is None:
            continue
        rows[start], rows[pivot] = rows[pivot], rows[start]
        inv_log = order - log_t[rows[start][col]]
        row = rows[start] = [0 if v == 0 else exp_t[inv_log + log_t[v]]
                             for v in rows[start]]
        for i, other in enumerate(rows):
            if i != start and other[col]:
                lf = log_t[other[col]]
                rows[i] = [a ^ (0 if b == 0 else exp_t[lf + log_t[b]])
                           for a, b in zip(other, row)]
        pivots.append(col)
        if len(pivots) == len(rows):
            break
    return rows, pivots


def gf_kernel(rows, width):
    reduced, pivots = gf_rref(rows, width)
    pivot_set = set(pivots)
    basis = []
    for free in range(width):
        if free not in pivot_set:
            vector = [0] * width
            vector[free] = 1
            for row, pivot in zip(reduced, pivots):
                vector[pivot] = row[free]
            basis.append(vector)
    return basis


def gf_image(basis, values, width):
    return [gf_combine(vector, values, width) for vector in basis]


def gf_preimage(domain, *maps):
    return gf_kernel([row for values in maps for row in zip(*values)], len(domain))


class GFQuotient:
    def __init__(self, rows, width):
        reduced, self.pivots = gf_rref(rows, width)
        self.width = width
        self.basis = reduced[:len(self.pivots)]

    def __call__(self, vector):
        proj = gf_combine([vector[i] for i in self.pivots], self.basis, self.width)
        return [a ^ b for a, b in zip(vector, proj)]


def gf_verify_tensor(name, m, terms):
    if any(len(a) != 6 or len(b) != 2 * m or len(w) != 3 * m or not any(a)
           for a, b, w in terms):
        raise ValueError(f"{name} (GF(2^16)): ungültiger Summand")
    output = [gamma for _, _, gamma in terms]
    tensor_entry = BASIS["tensor_entry"]
    for left, right in product(range(6), range(2 * m)):
        weights = [gf_mul_s(a[left], b[right]) for a, b, _ in terms]
        actual = gf_combine(weights, output, 3 * m)
        expected = [tensor_entry(m, left, right, out) for out in range(3 * m)]
        if actual != expected:
            raise ValueError(f"{name} (GF(2^16)): Tensoridentität bei ({left}, {right})")


def gf_matrices(terms, m, rng):
    unit = BASIS["unit"]
    while True:
        left = [[rng.randrange(GF_SIZE) for _ in range(3)] for _ in range(3)]
        extended, pivots = gf_rref([row + unit(3, i) for i, row in enumerate(left)], 3)
        if len(pivots) != 3:
            continue
        left_inv = [row[3:] for row in extended]
        right = [[rng.randrange(GF_SIZE) for _ in range(2)] for _ in range(2)]
        extended, pivots = gf_rref([row + unit(2, i) for i, row in enumerate(right)], 2)
        if len(pivots) != 2:
            continue
        right_inv = [row[2:] for row in extended]
        changed = []
        for alpha, beta, gamma in terms:
            alpha_rows = list(zip(alpha[::2], alpha[1::2]))
            changed_rows = [gf_combine(col, alpha_rows, 2) for col in zip(*left)]
            a, b = [[gf_dot(row, direction) for row in changed_rows] for direction in right]
            if not a[0]:
                break
            inv = gf_inv_s(a[0])
            changed_beta = [gf_dot(column, row) for column in zip(*right_inv)
                            for row in zip(beta[:m], beta[m:])]
            output_rows = [gamma[i:i + m] for i in range(0, 3 * m, m)]
            changed_gamma = [gf_mul_s(value, a[0]) for row in left_inv
                             for value in gf_combine(row, output_rows, m)]
            changed.append((gf_scale(inv, a), gf_scale(inv, b), changed_beta, changed_gamma))
        if len(changed) == len(terms):
            return changed


def gf_moving_frame(terms, m, rng):
    frozen = gf_matrices(terms, m, rng)
    while True:
        z = rng.randrange(GF_SIZE)
        denominators = [a[0] ^ gf_mul_s(z, b[0]) for a, b, _, _ in frozen]
        if all(denominators):
            break
    moved = []
    for (a, b, beta, gamma), denom in zip(frozen, denominators):
        inv = gf_inv_s(denom)
        p, q = beta[:m], beta[m:]
        alpha = [value for pair in zip(gf_scale(inv, gf_add(a, gf_scale(z, b))),
                                       gf_scale(inv, b))
                 for value in pair]
        moved.append((alpha, p + gf_add(q, gf_scale(z, p)), gf_scale(denom, gamma)))
    return z, moved


def mod2_terms(terms):
    return [tuple([x & 1 for x in vec] for vec in term) for term in terms]


def gf_direct_sum(widths, hk):
    m = sum(widths)
    offset = 0
    terms = []
    pad_rows = RANGSATZ["pad_rows"]
    for block, width in enumerate(widths):
        frame = gf_matrices(hk[width], width, Random(201 + block))
        for a, b, beta, gamma in frame:
            alpha = [value for pair in zip(a, b) for value in pair]
            terms.append((alpha, pad_rows(beta, width, offset, m),
                          pad_rows(gamma, width, offset, m)))
        offset += width
    return terms


def gf_algorithms():
    read_hk = BASIS["read_hk"]
    unit = BASIS["unit"]
    schoolbook = BASIS["schoolbook"]
    hk_mod2 = {}
    for m in range(5, 9):
        pattern = f"3x2x{m}-*-hk71.json"
        files = sorted((REPO / "verfahren").glob(pattern))
        for path in files:
            width, terms = read_hk(path)
            if width != m:
                raise ValueError(f"{path}: Matrixgröße")
            t2 = mod2_terms(terms)
            hk_mod2[m] = t2
            yield path.stem, m, t2
            if m == 5:
                alpha, beta, gamma = t2[0]
                part = unit(3 * m, 0)
                split_terms = [(alpha, beta, part),
                               (alpha, beta, [g ^ p for g, p in zip(gamma, part)])] + t2[1:]
                yield f"{path.stem}-Split", m, split_terms
                rng = Random(71)
                extra = []
                for _ in range(3):
                    a_e, b_e, g_e = ([rng.randrange(1, GF_SIZE) for _ in range(size)]
                                     for size in (6, 2 * m, 3 * m))
                    extra.extend([(a_e, b_e, g_e), (a_e, b_e, g_e)])
                yield f"{path.stem}-Redundanz", m, t2 + extra
    for m in range(3, 7):
        yield f"Naiv-m{m}", m, schoolbook(m)
    configurations = (
        ((5, 5, 5, 5, 5), 101),
        ((5, 5, 5, 5, 5, 5), 102),
        ((5, 5, 5, 5, 7), 103),
        ((5, 5, 5, 5, 8), 104),
        ((5, 5, 5, 7, 8), 105),
    )
    for widths, extra_seed in configurations:
        m = sum(widths)
        terms = gf_direct_sum(widths, hk_mod2)
        rng = Random(extra_seed)
        alpha, beta, gamma = ([rng.randrange(1, GF_SIZE) for _ in range(size)]
                              for size in (6, 2 * m, 3 * m))
        blocks = "+".join(map(str, widths))
        yield (f"HK-Summe({blocks})-Paar-{extra_seed}", m,
               terms + [(alpha, beta, gamma), (alpha, beta, gamma)])


# --- Messungen über F_p ---

def measure_fp(name, m, terms, seed):
    add, sub, mul, scale = (BASIS[k] for k in ("add", "sub", "mul", "scale"))
    combine, image, kernel, preimage, rref, span = (
        BASIS[k] for k in ("combine", "image", "kernel", "preimage", "rref", "span")
    )
    Quotient = BASIS["Quotient"]

    rng = Random(seed)
    z, moved = BASIS["moving_frame"](terms, m, rng)
    BASIS["verify_tensor"](f"{name}, Seed {seed}", m, moved)
    r = len(moved)
    a = [list(row) for row in zip(*(alpha[::2] for alpha, _, _ in moved))]
    b = [list(row) for row in zip(*(alpha[1::2] for alpha, _, _ in moved))]
    beta_columns = [list(row) for row in zip(*(beta for _, beta, _ in moved))]
    p, q = beta_columns[:m], beta_columns[m:]
    c = [sub(bi, mul(ai, b[0])) for ai, bi in zip(a, b)]
    omega = [i for i in range(r) if c[1][i] or c[2][i]]
    y_indices = [i for i in range(r) if not (c[1][i] or c[2][i])]
    while True:
        t = rng.randrange(P)
        c_lambda = add(c[1], scale(t, c[2]))
        if all(c_lambda[i] for i in omega):
            break
    ell = add(a[1], scale(t, a[2]))

    kprime = kernel(list(zip(*(gamma for _, _, gamma in moved))), r)
    k = len(kprime)
    kpp = Quotient([mul(ai, vec) for ai in a for vec in kprime], r)
    dim_kpp = len(kpp.basis)

    s_generators = [mul(ai, vec) for ai in a for vec in q]
    s_space = Quotient(s_generators, r)
    dim_s = len(s_space.basis)
    syzygies = kernel(list(zip(*s_generators)), 3 * m)
    theta = [mul(bi, vec) for bi in b for vec in q]
    z_j = len(span(image(syzygies, theta, r)))
    if z_j != len(syzygies):
        raise ValueError(f"{name}, Seed {seed}: Theta-Injektivität verletzt")

    qp, pivots = rref([v + w for v, w in zip(q, p)], r)
    if len(pivots) != m:
        raise ValueError(f"{name}, Seed {seed}: Rang(q_z)")
    pi_rows = [row[r:] for row in qp]
    j_space = Quotient(q, r)

    def pi(h):
        if any(j_space(h)):
            raise ValueError(f"{name}, Seed {seed}: pi außerhalb J")
        return combine([h[i] for i in pivots], pi_rows, r)

    h_coords = preimage(q, *([j_space(mul(ai, row)) for row in q] for ai in a[1:]))
    h_space = image(h_coords, q, r)
    n = len(h_space)

    h_quotient = Quotient(h_space, r)
    v0_coords = preimage(h_space, *([h_quotient(mul(ai, row)) for row in h_space]
                                    for ai in a[1:]))
    v0_space = image(v0_coords, h_space, r)
    s = len(v0_space)

    # Kette V_0 >= V_1 >= ... bis zum Stillstand
    chain = [s]
    current = v0_space
    while current:
        cur_q = Quotient(current, r)
        nxt_coords = preimage(current, *([cur_q(mul(ai, row)) for row in current]
                                         for ai in a[1:]))
        nxt = image(nxt_coords, current, r)
        if len(nxt) == len(current):
            break
        chain.append(len(nxt))
        current = nxt

    # nu = dim(E_lambda|_Y), E_lambda = u_lambda(H_lambda)
    h_lambda_coords = preimage(q, [j_space(mul(ell, row)) for row in q])
    h_lambda = image(h_lambda_coords, q, r)
    u_lambda = [
        add(sub(pi(mul(ell, h)), mul(ell, pi(h))), mul(c_lambda, h))
        for h in h_lambda
    ]
    if y_indices and u_lambda:
        nu = len(span([[u[i] for i in y_indices] for u in u_lambda]))
    else:
        nu = 0

    g = k - dim_s
    d = dim_kpp - k - z_j
    e = 3 * k - 3 * m + n - dim_kpp
    v = n - s
    h_star = z_j - 3 * n + s
    x = 5 * r - 24 * m

    dim1_diff = x - (v + g + 2 * d + 2 * e + h_star)
    dim3_diff = 5 * n - (3 * m - 3 * x + 5 * (g + d + e))
    schlupf_5s = (12 * g + 24 * d + h_star - 2 * nu) - 5 * s
    schlupf_q21 = 25 * x - 6 * m - 9 * v - 5 * g - 48 * e - 17 * h_star - 4 * nu

    return dict(
        Feld=f"F_{P}",
        Verfahren=name,
        Seed=seed,
        z=z,
        T=t,
        m=m,
        r=r,
        x=x,
        n=n,
        s=s,
        v=v,
        g=g,
        d=d,
        e=e,
        h_star=h_star,
        nu=nu,
        DIM1_Diff=dim1_diff,
        DIM3_Diff=dim3_diff,
        Schlupf_5s=schlupf_5s,
        Schlupf_Q21=schlupf_q21,
        Kette="->".join(map(str, chain)),
        Kettenlaenge=len(chain) - 1,
        Endwert=chain[-1],
    )


def measure_gf2_chain(name, m, terms, seed):
    rng = Random(seed)
    z, moved = gf_moving_frame(terms, m, rng)
    gf_verify_tensor(f"{name}, Seed {seed}", m, moved)
    r = len(moved)
    a = [list(row) for row in zip(*(alpha[::2] for alpha, _, _ in moved))]
    beta_columns = [list(row) for row in zip(*(beta for _, beta, _ in moved))]
    q = beta_columns[m:]

    j_space = GFQuotient(q, r)
    if len(j_space.pivots) != m:
        raise ValueError(f"{name}, Seed {seed} (GF(2^16)): Rang(q_z)")

    h_coords = gf_preimage(q, *([j_space(gf_mul(ai, row)) for row in q] for ai in a[1:]))
    h_space = gf_image(h_coords, q, r)
    n = len(h_space)

    h_quotient = GFQuotient(h_space, r)
    v0_coords = gf_preimage(h_space, *([h_quotient(gf_mul(ai, row)) for row in h_space]
                                       for ai in a[1:]))
    v0_space = gf_image(v0_coords, h_space, r)
    s = len(v0_space)

    chain = [s]
    current = v0_space
    while current:
        cur_q = GFQuotient(current, r)
        nxt_coords = gf_preimage(current, *([cur_q(gf_mul(ai, row)) for row in current]
                                            for ai in a[1:]))
        nxt = gf_image(nxt_coords, current, r)
        if len(nxt) == len(current):
            break
        chain.append(len(nxt))
        current = nxt

    return dict(
        Feld="F_2^16",
        Verfahren=name,
        Seed=seed,
        z=z,
        T="",
        m=m,
        r=r,
        x=5 * r - 24 * m,
        n=n,
        s=s,
        v=n - s,
        g="",
        d="",
        e="",
        h_star="",
        nu="",
        DIM1_Diff="",
        DIM3_Diff="",
        Schlupf_5s="",
        Schlupf_Q21="",
        Kette="->".join(map(str, chain)),
        Kettenlaenge=len(chain) - 1,
        Endwert=chain[-1],
    )


def write_outputs(fp_rows, gf_rows, elapsed_s, exit_code, script_sha256):
    all_rows = fp_rows + gf_rows
    fieldnames = tuple(all_rows[0].keys())
    with (HERE / "messwerte.txt").open("w", encoding="utf-8", newline="") as stream:
        writer = DictWriter(stream, fieldnames=fieldnames, delimiter="\t", lineterminator="\n")
        writer.writeheader()
        writer.writerows(all_rows)

    md_table = BASIS["md_table"]

    counterexamples = [row for row in all_rows if row["Endwert"] != 0]
    dim_failures = [row for row in fp_rows if row["DIM1_Diff"] != 0 or row["DIM3_Diff"] != 0]
    slack_failures = [row for row in fp_rows if row["Schlupf_5s"] < 0 or row["Schlupf_Q21"] < 0]

    # Seed-Abweichungen über F_p
    fp_by_alg = {}
    for row in fp_rows:
        fp_by_alg.setdefault(row["Verfahren"], []).append(row)
    compare_keys_fp = ("m", "r", "x", "n", "s", "v", "g", "d", "e", "h_star", "nu",
                       "DIM1_Diff", "DIM3_Diff", "Schlupf_5s", "Schlupf_Q21", "Kette", "Endwert")
    fp_diffs = []
    fp_summary_rows = []
    for name, rows in fp_by_alg.items():
        first = rows[0]
        fp_summary_rows.append((
            name, first["m"], first["r"], first["x"], first["n"], first["s"], first["v"],
            first["g"], first["d"], first["e"], first["h_star"], first["nu"],
            first["DIM1_Diff"], first["DIM3_Diff"], first["Schlupf_5s"], first["Schlupf_Q21"],
            first["Kette"], first["Endwert"],
        ))
        for row in rows[1:]:
            for key in compare_keys_fp:
                if row[key] != first[key]:
                    fp_diffs.append((name, row["Seed"], key, first[key], row[key]))

    # Seed-Abweichungen über F_{2^16}
    gf_by_alg = {}
    for row in gf_rows:
        gf_by_alg.setdefault(row["Verfahren"], []).append(row)
    compare_keys_gf = ("m", "r", "x", "n", "s", "v", "Kette", "Endwert")
    gf_diffs = []
    gf_summary_rows = []
    for name, rows in gf_by_alg.items():
        first = rows[0]
        gf_summary_rows.append((
            name, first["m"], first["r"], first["n"], first["s"], first["v"],
            first["Kette"], first["Endwert"],
        ))
        for row in rows[1:]:
            for key in compare_keys_gf:
                if row[key] != first[key]:
                    gf_diffs.append((name, row["Seed"], key, first[key], row[key]))

    min_s5 = min(row["Schlupf_5s"] for row in fp_rows)
    min_q21 = min(row["Schlupf_Q21"] for row in fp_rows)
    max_chain_fp = max(row["Kettenlaenge"] for row in fp_rows)
    max_chain_gf = max(row["Kettenlaenge"] for row in gf_rows) if gf_rows else 0

    report = ["Außerhalb der Stufen, ungeprüft, kein Status."]

    if counterexamples:
        report.append("## Gegenbeispiele zum Invarianzsatz (Endwert ≠ 0)")
        report.append(md_table(
            ("Feld", "Verfahren", "Seed", "m", "r", "n", "s", "Kette", "Endwert"),
            [(r["Feld"], r["Verfahren"], r["Seed"], r["m"], r["r"], r["n"], r["s"],
              r["Kette"], r["Endwert"]) for r in counterexamples],
        ))
    else:
        report.append("## Gegenbeispiele zum Invarianzsatz (Endwert ≠ 0)\n\n"
                      "Keine: Alle Ketten V₀ ⊇ V₁ ⊇ … enden bei 0 "
                      f"(über 𝔽ₚ: {len(fp_rows)} Rahmen, über 𝔽_(2^16): {len(gf_rows)} Rahmen).")

    report.append("# Messlauf zu Defektprofilen, Gegenproben und Ketten")

    metadata = [
        ("Befehl", f"`{COMMAND}`"),
        ("Exitcode", str(exit_code)),
        ("Laufzeit", f"{elapsed_s:.2f} s"),
        ("Skript-SHA256", f"`{script_sha256}`"),
        ("Primkörper 𝔽ₚ", f"p = {P}"),
        ("Charakteristik-2-Feld", f"𝔽_(2^16) über x¹⁶ + x⁵ + x³ + x² + 1 (0x{GF_POLY:x})"),
        ("Seeds", ", ".join(map(str, SEEDS))),
        ("Umfang 𝔽ₚ", f"{len(fp_by_alg)} Verfahren × {len(SEEDS)} Seeds = {len(fp_rows)} Rahmen"),
        ("Umfang 𝔽_(2^16)", f"{len(gf_by_alg)} Verfahren × {len(SEEDS)} Seeds = {len(gf_rows)} Rahmen "
                            "(Auswertung-quadratisch und Auswertung-Zweitfehler ausgelassen: "
                            "Konstruktionen setzen Charakteristik ≠ 2 voraus; in Charakteristik 2 "
                            "fehlt 2⁻¹ bzw. die Brent-Gleichungen werden inkonsistent)"),
        ("Grundlage", "[rangsatz.py](../astra-lage-2/test/rangsatz.py), "
                      "[gegenprobe.py](../steigung-150-31/test/gegenprobe.py), "
                      "[uebergabe-chatgpt.md](../steigung-150-31/uebergabe-chatgpt.md) §1, "
                      "[chatgpt-2-606-125.md](../steigung-150-31/quadratisch/chatgpt-2-606-125.md)"),
        ("Rohdaten", "[messwerte.txt](messwerte.txt)"),
    ]
    report.append(md_table(("Größe", "Wert"), metadata))

    report.append(f"## Defektprofile, Gegenproben und Ketten über 𝔽ₚ (Seed {SEEDS[0]})")
    report.append(md_table(
        ("Verfahren", "m", "r", "x", "n", "s", "v", "g", "d", "e", "h*", "ν",
         "ΔDIM1", "ΔDIM3", "Schlupf 5s", "Schlupf Q21", "Kette V₀→…", "Endwert"),
        fp_summary_rows,
    ))

    checks_summary = [
        ("DIM1: x = v + g + 2d + 2e + h*", len(fp_rows),
         sum(r["DIM1_Diff"] != 0 for r in fp_rows), "0"),
        ("DIM3: 5n = 3m − 3x + 5(g + d + e)", len(fp_rows),
         sum(r["DIM3_Diff"] != 0 for r in fp_rows), "0"),
        ("5s ≤ 12g + 24d + h* − 2ν", len(fp_rows),
         sum(r["Schlupf_5s"] < 0 for r in fp_rows), f"min Schlupf = {min_s5}"),
        ("Q21: 6m + 9v + 5g + 48e + 17h* + 4ν ≤ 25x", len(fp_rows),
         sum(r["Schlupf_Q21"] < 0 for r in fp_rows), f"min Schlupf = {min_q21}"),
        ("Kette V₀ ⊇ V₁ ⊇ … über 𝔽ₚ (Endwert = 0)", len(fp_rows),
         sum(r["Endwert"] != 0 for r in fp_rows), f"max Länge = {max_chain_fp}"),
        ("Kette V₀ ⊇ V₁ ⊇ … über 𝔽_(2^16) (Endwert = 0)", len(gf_rows),
         sum(r["Endwert"] != 0 for r in gf_rows), f"max Länge = {max_chain_gf}"),
    ]
    report.append("## Zusammenfassung der Gegenproben")
    report.append(md_table(("Prüfung", "Rahmen", "Verletzungen", "Kennwert"), checks_summary))

    if dim_failures or slack_failures:
        report.append("## Verletzungen der Gegenproben über 𝔽ₚ")
        bad = []
        for r in fp_rows:
            if r["DIM1_Diff"] != 0 or r["DIM3_Diff"] != 0 or r["Schlupf_5s"] < 0 or r["Schlupf_Q21"] < 0:
                bad.append((r["Verfahren"], r["Seed"], r["DIM1_Diff"], r["DIM3_Diff"],
                            r["Schlupf_5s"], r["Schlupf_Q21"]))
        report.append(md_table(
            ("Verfahren", "Seed", "ΔDIM1", "ΔDIM3", "Schlupf 5s", "Schlupf Q21"),
            bad,
        ))

    report.append(f"## Abweichungen gegenüber Seed {SEEDS[0]} über 𝔽ₚ")
    report.append(md_table(
        ("Verfahren", "Seed", "Größe", f"Seed {SEEDS[0]}", "Wert"),
        fp_diffs,
        "Keine Abweichungen",
    ))

    report.append(f"## Kette V₀ ⊇ V₁ ⊇ … über 𝔽_(2^16) (Seed {SEEDS[0]})")
    report.append(md_table(
        ("Verfahren", "m", "r", "n", "s", "v", "Kette V₀→…", "Endwert"),
        gf_summary_rows,
    ))

    report.append(f"## Abweichungen gegenüber Seed {SEEDS[0]} über 𝔽_(2^16)")
    report.append(md_table(
        ("Verfahren", "Seed", "Größe", f"Seed {SEEDS[0]}", "Wert"),
        gf_diffs,
        "Keine Abweichungen",
    ))

    (HERE / "bericht.md").write_text("\n\n".join(report) + "\n", encoding="utf-8")


def main():
    signal.alarm(30 * 60)
    t0 = time.perf_counter()
    script_sha256 = hashlib.sha256(Path(__file__).read_bytes()).hexdigest()

    fp_rows = []
    for name, m, terms in RANGSATZ["algorithms"]():
        BASIS["verify_tensor"](name, m, terms)
        for seed in SEEDS:
            fp_rows.append(measure_fp(name, m, terms, seed))

    gf_rows = []
    for name, m, terms in gf_algorithms():
        gf_verify_tensor(name, m, terms)
        for seed in SEEDS:
            gf_rows.append(measure_gf2_chain(name, m, terms, seed))

    elapsed_s = time.perf_counter() - t0
    has_failure = any(
        r["DIM1_Diff"] != 0 or r["DIM3_Diff"] != 0
        or r["Schlupf_5s"] < 0 or r["Schlupf_Q21"] < 0
        or r["Endwert"] != 0
        for r in fp_rows
    ) or any(r["Endwert"] != 0 for r in gf_rows)
    exit_code = int(has_failure)

    write_outputs(fp_rows, gf_rows, elapsed_s, exit_code, script_sha256)
    signal.alarm(0)
    return exit_code


if __name__ == "__main__":
    sys.exit(main())
