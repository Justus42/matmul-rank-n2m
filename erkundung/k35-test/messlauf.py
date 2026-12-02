"""Messlauf zu K35 (Rang von h*P_1 auf J und h*P_2 auf H) ueber F_p."""

from csv import DictWriter
import hashlib
from pathlib import Path
from random import Random
from runpy import run_path
import signal
import subprocess
import sys
import time


HERE = Path(__file__).resolve().parent
REPO = HERE.parents[1]
COMMAND = "python3 -I -B erkundung/k35-test/messlauf.py"
TUPEL_SCRIPT = HERE / "defekttupel.py"
TUPEL_COMMAND = "python3 -I -B erkundung/k35-test/defekttupel.py"

RANGSATZ = run_path(str(REPO / "erkundung/astra-lage-2/test/rangsatz.py"))
BASIS = RANGSATZ["basis"]
P = RANGSATZ["P"]
SEEDS = RANGSATZ["SEEDS"]

RANDOM_SAMPLES = 200
RANDOM_PIVOTS_J = 50
RANDOM_PIVOTS_H = 100
REFINE_TOP = 8
REFINE_COORDS = 8
REFINE_ROUNDS = 2


def derived_rng(seed, name, tag):
    digest = hashlib.sha256(f"{seed}:{name}:{tag}".encode("utf-8")).digest()
    return Random(int.from_bytes(digest[:8], "big"))


def support_of(vec):
    return [i for i, val in enumerate(vec) if val]


def normalize_vec(vec):
    for val in vec:
        if val:
            if val == 1:
                return tuple(vec)
            inv = pow(val, -1, P)
            return tuple(x * inv % P for x in vec)
    raise ValueError("Nullvektor in normalize_vec")


def rank_fp_rows(rows):
    """Exakter Rang ueber F_P fuer eine kleine Matrix (z. B. 3 oder 6 Zeilen)."""
    if not rows:
        return 0
    nrows = len(rows)
    ncols = len(rows[0])
    mat = [list(row) for row in rows]
    rank = 0
    for col in range(ncols):
        pivot = -1
        for i in range(rank, nrows):
            if mat[i][col]:
                pivot = i
                break
        if pivot == -1:
            continue
        if pivot != rank:
            mat[rank], mat[pivot] = mat[pivot], mat[rank]
        piv_row = mat[rank]
        inv = pow(piv_row[col], -1, P)
        for i in range(rank + 1, nrows):
            val = mat[i][col]
            if val:
                factor = val * inv % P
                row_i = mat[i]
                for j in range(col + 1, ncols):
                    b = piv_row[j]
                    if b:
                        row_i[j] = (row_i[j] - factor * b) % P
                row_i[col] = 0
        rank += 1
        if rank == nrows:
            return rank
    return rank


def rref_in_order(rows, width, col_order):
    """Gauss-Jordan-Elimination ueber F_P entlang gegebener Spaltenreihenfolge."""
    n_cols = len(col_order)
    mat = [[row[c] for c in col_order] for row in rows]
    pivots = []
    for col in range(n_cols):
        start = len(pivots)
        pivot = next((i for i in range(start, len(mat)) if mat[i][col]), None)
        if pivot is None:
            continue
        if pivot != start:
            mat[start], mat[pivot] = mat[pivot], mat[start]
        inv = pow(mat[start][col], -1, P)
        piv_row = [val * inv % P for val in mat[start]]
        mat[start] = piv_row
        for i, other in enumerate(mat):
            if i != start:
                factor = other[col]
                if factor:
                    mat[i] = [(a - factor * b) % P for a, b in zip(other, piv_row)]
        pivots.append(col)
        if len(pivots) == len(mat):
            break
    result = []
    for row in mat[:len(pivots)]:
        vec = [0] * width
        for idx, val in enumerate(row):
            if val:
                vec[col_order[idx]] = val
        result.append(vec)
    return result


def sample_random_vectors(basis_rows, width, count, rng):
    """Erzeugt `count` zufaellige Nichtnull-Linearkombinationen der Basis ueber F_P."""
    combine = BASIS["combine"]
    dim = len(basis_rows)
    if dim == 0:
        return []
    out = []
    for _ in range(count):
        while True:
            coeffs = [rng.randrange(P) for _ in range(dim)]
            if any(coeffs):
                vec = combine(coeffs, basis_rows, width)
                if any(vec):
                    out.append(vec)
                    break
    return out


def collect_small_support_vectors(basis_rows, width, omega_set, y_set, rng,
                                  n_random_orders, quotient_check):
    """Sucht Vektoren mit kleinem Traeger ueber Gauss-Elimination auf verschiedenen Pivotmengen."""
    dim = len(basis_rows)
    if dim == 0:
        return [], 0
    if dim == 1:
        norm = normalize_vec(basis_rows[0])
        vec = list(norm)
        if any(quotient_check(vec)):
            raise ValueError("Kleintraeger-Vektor ausserhalb des Unterraums")
        return [vec], 1

    active = [j for j in range(width) if any(row[j] for row in basis_rows)]
    active_len = len(active)
    y_active = [j for j in active if j in y_set]
    omega_active = [j for j in active if j in omega_set]
    col_weights = {j: sum(1 for row in basis_rows if row[j]) for j in active}

    orders = []
    seen_orders = set()

    def add_order(order):
        key = tuple(order)
        if key not in seen_orders:
            seen_orders.add(key)
            orders.append(list(key))

    add_order(active)
    add_order(reversed(active))
    step = max(1, active_len // 10)
    for shift in range(step, active_len, step):
        add_order(active[shift:] + active[:shift])
    if y_active and omega_active:
        add_order(y_active + omega_active)
        add_order(omega_active + y_active)
        add_order(list(reversed(y_active)) + list(reversed(omega_active)))
        add_order(list(reversed(omega_active)) + list(reversed(y_active)))
    add_order(sorted(active, key=lambda j: (-col_weights[j], j)))
    add_order(sorted(active, key=lambda j: (col_weights[j], j)))

    # Bei dim = 2 liefert jeder aktive Index als erster Pivot alle moeglichen 1-Pivot-Eliminationen.
    if dim == 2:
        for col in active:
            add_order([col] + [c for c in active if c != col])
    else:
        for _ in range(n_random_orders):
            perm = list(active)
            rng.shuffle(perm)
            add_order(perm)

    unique = {}
    pivot_runs = 0

    def run_orders(order_list):
        nonlocal pivot_runs
        new_best = False
        best_before = min((s for s, _ in unique.values()), default=width + 1)
        for order in order_list:
            pivot_runs += 1
            for vec in rref_in_order(basis_rows, width, order):
                key = normalize_vec(vec)
                if key not in unique:
                    if any(quotient_check(vec)):
                        raise ValueError("RREF-Vektor ausserhalb des Unterraums")
                    s_len = sum(1 for val in key if val)
                    unique[key] = (s_len, list(key))
                    if s_len < best_before:
                        new_best = True
        return new_best

    run_orders(orders)

    # Gezielte Traegerverkleinerung: Komplement von supp(v) plus ein Element aus supp(v) zuerst.
    if dim >= 3:
        for _ in range(REFINE_ROUNDS):
            ranked = sorted(unique.values(), key=lambda item: item[0])[:REFINE_TOP]
            refine_orders = []
            for s_len, vec in ranked:
                supp = support_of(vec)
                supp_set = set(supp)
                comp = [c for c in active if c not in supp_set]
                if len(supp) <= REFINE_COORDS:
                    picks = supp
                else:
                    picks = rng.sample(supp, REFINE_COORDS)
                for j in picks:
                    cand = comp + [j] + [c for c in supp if c != j]
                    key = tuple(cand)
                    if key not in seen_orders:
                        seen_orders.add(key)
                        refine_orders.append(cand)
            if not refine_orders:
                break
            improved = run_orders(refine_orders)
            if not improved:
                break

    vectors = [vec for _, vec in sorted(unique.values(), key=lambda item: item[0])]
    return vectors, pivot_runs


def eval_rank_j(h, a1, a2, verify_rref=False):
    supp = support_of(h)
    if not supp:
        raise ValueError("Nullvektor in J")
    rows = [
        [h[i] for i in supp],
        [a1[i] * h[i] % P for i in supp],
        [a2[i] * h[i] % P for i in supp],
    ]
    rk = rank_fp_rows(rows)
    if verify_rref:
        rk_ref = len(BASIS["rref"](rows, len(supp))[1])
        if rk != rk_ref:
            raise RuntimeError(f"Rang-Abweichung J: {rk} != {rk_ref}")
    return rk, supp


def eval_rank_h(h, a1, a2, a11, a12, a22, verify_rref=False):
    supp = support_of(h)
    if not supp:
        raise ValueError("Nullvektor in H")
    rows = [
        [h[i] for i in supp],
        [a1[i] * h[i] % P for i in supp],
        [a2[i] * h[i] % P for i in supp],
        [a11[i] * h[i] % P for i in supp],
        [a12[i] * h[i] % P for i in supp],
        [a22[i] * h[i] % P for i in supp],
    ]
    rk = rank_fp_rows(rows)
    if verify_rref:
        rk_ref = len(BASIS["rref"](rows, len(supp))[1])
        if rk != rk_ref:
            raise RuntimeError(f"Rang-Abweichung H: {rk} != {rk_ref}")
    return rk, supp


def measure_frame(name, m, terms, seed):
    sub, mul = BASIS["sub"], BASIS["mul"]
    image, preimage = BASIS["image"], BASIS["preimage"]
    Quotient = BASIS["Quotient"]

    rng = Random(seed)
    z, moved = BASIS["moving_frame"](terms, m, rng)
    BASIS["verify_tensor"](f"{name}, Seed {seed}", m, moved)
    r = len(moved)
    a = [list(row) for row in zip(*(alpha[::2] for alpha, _, _ in moved))]
    b = [list(row) for row in zip(*(alpha[1::2] for alpha, _, _ in moved))]
    if not all(val == 1 for val in a[0]):
        raise ValueError(f"{name}, Seed {seed}: a_0 != 1")
    beta_columns = [list(row) for row in zip(*(beta for _, beta, _ in moved))]
    q = beta_columns[m:]
    c = [sub(bi, mul(ai, b[0])) for ai, bi in zip(a, b)]
    omega = [i for i in range(r) if c[1][i] or c[2][i]]
    y_indices = [i for i in range(r) if not (c[1][i] or c[2][i])]
    omega_set = set(omega)
    y_set = set(y_indices)

    j_space = Quotient(q, r)
    if len(j_space.pivots) != m:
        raise ValueError(f"{name}, Seed {seed}: Rang(q_z) != m")

    h_coords = preimage(q, *([j_space(mul(ai, row)) for row in q] for ai in a[1:]))
    h_space = image(h_coords, q, r)
    n = len(h_space)
    h_quotient = Quotient(h_space, r)
    if len(h_quotient.pivots) != n:
        raise ValueError(f"{name}, Seed {seed}: Rang(H) != n")

    v0_coords = preimage(h_space, *([h_quotient(mul(ai, row)) for row in h_space]
                                    for ai in a[1:]))
    s = len(v0_coords)

    a1, a2 = a[1], a[2]
    a11 = mul(a1, a1)
    a12 = mul(a1, a2)
    a22 = mul(a2, a2)

    deviations = []

    def test_vectors(space_name, category, vectors, expected_rank, verify_rref=False):
        if not vectors:
            return 0, "", "", 0
        min_rank = expected_rank + 1
        min_supp = r + 1
        abw = 0
        for vec in vectors:
            if space_name == "J":
                rk, supp = eval_rank_j(vec, a1, a2, verify_rref=verify_rref)
            else:
                rk, supp = eval_rank_h(vec, a1, a2, a11, a12, a22, verify_rref=verify_rref)
            if rk < min_rank:
                min_rank = rk
            if len(supp) < min_supp:
                min_supp = len(supp)
            if rk != expected_rank:
                abw += 1
                deviations.append(dict(
                    Raum=space_name,
                    Kategorie=category,
                    Verfahren=name,
                    Seed=seed,
                    z=z,
                    m=m,
                    r=r,
                    Rang=rk,
                    Erwartet=expected_rank,
                    Traeger_Groesse=len(supp),
                    Omega_Anteil=sum(1 for idx in supp if idx in omega_set),
                    Y_Anteil=sum(1 for idx in supp if idx in y_set),
                    Traeger=",".join(map(str, supp)),
                ))
        return len(vectors), min_rank, min_supp, abw

    # 1. Tests auf J (erwarteter Rang: 3)
    j_rand_rng = derived_rng(seed, name, "J_rand")
    j_piv_rng = derived_rng(seed, name, "J_pivots")
    j_rand = sample_random_vectors(q, r, RANDOM_SAMPLES, j_rand_rng)
    j_small, j_piv_runs = collect_small_support_vectors(
        q, r, omega_set, y_set, j_piv_rng, RANDOM_PIVOTS_J, j_space
    )
    jb_n, jb_mr, jb_ms, jb_abw = test_vectors("J", "Basis", q, 3, verify_rref=True)
    jr_n, jr_mr, jr_ms, jr_abw = test_vectors("J", "Zufall", j_rand, 3)
    jk_n, jk_mr, jk_ms, jk_abw = test_vectors("J", "Kleintraeger", j_small, 3)

    # 2. Tests auf H (erwarteter Rang: 6)
    h_rand_rng = derived_rng(seed, name, "H_rand")
    h_piv_rng = derived_rng(seed, name, "H_pivots")
    h_rand = sample_random_vectors(h_space, r, RANDOM_SAMPLES, h_rand_rng)
    h_small, h_piv_runs = collect_small_support_vectors(
        h_space, r, omega_set, y_set, h_piv_rng, RANDOM_PIVOTS_H, h_quotient
    )
    hb_n, hb_mr, hb_ms, hb_abw = test_vectors("H", "Basis", h_space, 6, verify_rref=True)
    hr_n, hr_mr, hr_ms, hr_abw = test_vectors("H", "Zufall", h_rand, 6)
    hk_n, hk_mr, hk_ms, hk_abw = test_vectors("H", "Kleintraeger", h_small, 6)

    row = dict(
        Feld=f"F_{P}",
        Verfahren=name,
        Seed=seed,
        z=z,
        m=m,
        r=r,
        n=n,
        s=s,
        Omega=len(omega),
        Y=len(y_indices),
        J_Basis_Anz=jb_n,
        J_Basis_MinRang=jb_mr,
        J_Basis_MinTraeger=jb_ms,
        J_Basis_Abw=jb_abw,
        J_Zufall_Anz=jr_n,
        J_Zufall_MinRang=jr_mr,
        J_Zufall_MinTraeger=jr_ms,
        J_Zufall_Abw=jr_abw,
        J_Klein_Pivotmengen=j_piv_runs,
        J_Klein_Anz=jk_n,
        J_Klein_MinRang=jk_mr,
        J_Klein_MinTraeger=jk_ms,
        J_Klein_Abw=jk_abw,
        H_Basis_Anz=hb_n,
        H_Basis_MinRang=hb_mr,
        H_Basis_MinTraeger=hb_ms,
        H_Basis_Abw=hb_abw,
        H_Zufall_Anz=hr_n,
        H_Zufall_MinRang=hr_mr,
        H_Zufall_MinTraeger=hr_ms,
        H_Zufall_Abw=hr_abw,
        H_Klein_Pivotmengen=h_piv_runs,
        H_Klein_Anz=hk_n,
        H_Klein_MinRang=hk_mr,
        H_Klein_MinTraeger=hk_ms,
        H_Klein_Abw=hk_abw,
        Abweichungen_Gesamt=len(deviations),
    )
    return row, deviations


def write_outputs(rows, deviations, elapsed_s, exit_code, script_sha256,
                  tupel_info):
    fieldnames = tuple(rows[0].keys())
    with (HERE / "messwerte.txt").open("w", encoding="utf-8", newline="") as stream:
        writer = DictWriter(stream, fieldnames=fieldnames, delimiter="\t", lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows)

    md_table = BASIS["md_table"]

    by_alg = {}
    for row in rows:
        by_alg.setdefault(row["Verfahren"], []).append(row)

    total_j_basis = sum(r["J_Basis_Anz"] for r in rows)
    total_j_rand = sum(r["J_Zufall_Anz"] for r in rows)
    total_j_klein = sum(r["J_Klein_Anz"] for r in rows)
    total_j = total_j_basis + total_j_rand + total_j_klein
    total_j_abw = sum(r["J_Basis_Abw"] + r["J_Zufall_Abw"] + r["J_Klein_Abw"] for r in rows)

    total_h_basis = sum(r["H_Basis_Anz"] for r in rows)
    total_h_rand = sum(r["H_Zufall_Anz"] for r in rows)
    total_h_klein = sum(r["H_Klein_Anz"] for r in rows)
    total_h = total_h_basis + total_h_rand + total_h_klein
    total_h_abw = sum(r["H_Basis_Abw"] + r["H_Zufall_Abw"] + r["H_Klein_Abw"] for r in rows)
    h_nonempty_frames = sum(r["n"] > 0 for r in rows)

    report = ["Außerhalb der Stufen, ungeprüft, kein Status."]

    # 3. Jede Abweichung mit Verfahren, Seed und Traeger an den Anfang des Berichts.
    if deviations:
        report.append("## Abweichungen (Rang ≠ 3 auf J oder Rang ≠ 6 auf H)")
        report.append(md_table(
            ("Raum", "Kategorie", "Verfahren", "Seed", "Rang", "Erwartet",
             "|Träger|", "davon Ω", "davon Y", "Träger (0-basiert)"),
            [
                (
                    d["Raum"], d["Kategorie"], d["Verfahren"], d["Seed"],
                    d["Rang"], d["Erwartet"], d["Traeger_Groesse"],
                    d["Omega_Anteil"], d["Y_Anteil"], f"`{d['Traeger']}`",
                )
                for d in deviations
            ],
        ))
    else:
        report.append(
            "## Abweichungen (Rang ≠ 3 auf J oder Rang ≠ 6 auf H)\n\n"
            f"Keine Abweichungen: Alle {total_j} getesteten Vektoren in J erreichten Rang 3 "
            f"({len(rows)} Rahmen), alle {total_h} getesteten Vektoren in H erreichten Rang 6 "
            f"({h_nonempty_frames} Rahmen mit n > 0)."
        )

    report.append("# Messlauf zu K35 und Aufzählung der Defekt-Tupel")

    metadata = [
        ("Befehl (K35-Messlauf)", f"`{COMMAND}`"),
        ("Exitcode (K35-Messlauf)", str(exit_code)),
        ("Laufzeit (K35-Messlauf)", f"{elapsed_s:.2f} s"),
        ("SHA256 (`messlauf.py`)", f"`{script_sha256}`"),
        ("Befehl (Defekt-Tupel)", f"`{TUPEL_COMMAND}`"),
        ("Exitcode (Defekt-Tupel)", str(tupel_info["exit_code"])),
        ("Laufzeit (Defekt-Tupel)", f"{tupel_info['elapsed_s']:.3f} s"),
        ("SHA256 (`defekttupel.py`)", f"`{tupel_info['sha256']}`"),
        ("Primkörper 𝔽ₚ", f"p = {P}"),
        ("Seeds", ", ".join(map(str, SEEDS))),
        ("Umfang", f"{len(by_alg)} Verfahren × {len(SEEDS)} Seeds = {len(rows)} Rahmen über 𝔽ₚ"),
        ("Stichproben je Rahmen",
         f"Basis (m bzw. n Vektoren), {RANDOM_SAMPLES} Zufallskombinationen, "
         f"Kleinträger via Gauß-Elimination auf verschiedenen Pivotmengen "
         f"(Standard, rückwärts, zyklische Verschiebungen, Y/Ω-Sortierung, Spaltengewichte, "
         f"bei dim = 2 alle 1-Pivot-Starts, sonst {RANDOM_PIVOTS_J} zufällige Permutationen "
         f"auf J / {RANDOM_PIVOTS_H} auf H + bis zu {REFINE_ROUNDS} Runden gezielter "
         f"Trägerverkleinerung)"),
        ("Grundlage", "[defektprofile/messlauf.py](../defektprofile/messlauf.py), "
                      "[rangsatz.py](../astra-lage-2/test/rangsatz.py), "
                      "[gegenprobe.py](../steigung-150-31/test/gegenprobe.py)"),
        ("Rohdaten", "[messwerte.txt](messwerte.txt), [defekttupel.txt](defekttupel.txt)"),
    ]
    report.append(md_table(("Größe", "Wert"), metadata))

    overview_rows = [
        ("J · Basis (erwartet 3)", len(rows), total_j_basis,
         min(r["J_Basis_MinRang"] for r in rows),
         min(r["J_Basis_MinTraeger"] for r in rows),
         sum(r["J_Basis_Abw"] for r in rows)),
        ("J · 200 Zufallskombinationen (erwartet 3)", len(rows), total_j_rand,
         min(r["J_Zufall_MinRang"] for r in rows),
         min(r["J_Zufall_MinTraeger"] for r in rows),
         sum(r["J_Zufall_Abw"] for r in rows)),
        ("J · Kleinträger-Vektoren (erwartet 3)", len(rows), total_j_klein,
         min(r["J_Klein_MinRang"] for r in rows),
         min(r["J_Klein_MinTraeger"] for r in rows),
         sum(r["J_Klein_Abw"] for r in rows)),
        ("H · Basis (erwartet 6)", h_nonempty_frames, total_h_basis,
         min((r["H_Basis_MinRang"] for r in rows if r["n"] > 0), default="—"),
         min((r["H_Basis_MinTraeger"] for r in rows if r["n"] > 0), default="—"),
         sum(r["H_Basis_Abw"] for r in rows)),
        ("H · 200 Zufallskombinationen (erwartet 6)", h_nonempty_frames, total_h_rand,
         min((r["H_Zufall_MinRang"] for r in rows if r["n"] > 0), default="—"),
         min((r["H_Zufall_MinTraeger"] for r in rows if r["n"] > 0), default="—"),
         sum(r["H_Zufall_Abw"] for r in rows)),
        ("H · Kleinträger-Vektoren (erwartet 6)", h_nonempty_frames, total_h_klein,
         min((r["H_Klein_MinRang"] for r in rows if r["n"] > 0), default="—"),
         min((r["H_Klein_MinTraeger"] for r in rows if r["n"] > 0), default="—"),
         sum(r["H_Klein_Abw"] for r in rows)),
    ]
    report.append("## Zusammenfassung der K35-Prüfungen über 𝔽ₚ")
    report.append(md_table(
        ("Testgruppe", "Rahmen", "Geprüfte Vektoren", "Min. Rang", "Min. |Träger|", "Abweichungen"),
        overview_rows,
    ))

    # Tabelle pro Verfahren (aggregiert ueber alle 5 Seeds)
    alg_rows_j = []
    alg_rows_h = []
    seed_diffs = []
    for name, grp in by_alg.items():
        first = grp[0]
        alg_rows_j.append((
            name, first["m"], first["r"], first["n"], first["s"],
            sum(r["J_Basis_Anz"] for r in grp),
            sum(r["J_Zufall_Anz"] for r in grp),
            sum(r["J_Klein_Anz"] for r in grp),
            min(min(r["J_Basis_MinRang"], r["J_Zufall_MinRang"], r["J_Klein_MinRang"]) for r in grp),
            min(r["J_Klein_MinTraeger"] for r in grp),
            sum(r["J_Basis_Abw"] + r["J_Zufall_Abw"] + r["J_Klein_Abw"] for r in grp),
        ))
        if first["n"] > 0:
            alg_rows_h.append((
                name, first["m"], first["r"], first["n"], first["s"],
                sum(r["H_Basis_Anz"] for r in grp),
                sum(r["H_Zufall_Anz"] for r in grp),
                sum(r["H_Klein_Anz"] for r in grp),
                min(min(r["H_Basis_MinRang"], r["H_Zufall_MinRang"], r["H_Klein_MinRang"])
                    for r in grp),
                min(r["H_Klein_MinTraeger"] for r in grp),
                sum(r["H_Basis_Abw"] + r["H_Zufall_Abw"] + r["H_Klein_Abw"] for r in grp),
            ))
        else:
            alg_rows_h.append((name, first["m"], first["r"], 0, 0, 0, 0, 0, "—", "—", 0))
        for row in grp[1:]:
            for key in ("n", "s", "J_Basis_MinRang", "J_Zufall_MinRang", "J_Klein_MinRang",
                        "H_Basis_MinRang", "H_Zufall_MinRang", "H_Klein_MinRang"):
                if row[key] != first[key]:
                    seed_diffs.append((name, row["Seed"], key, first[key], row[key]))

    report.append("## Ergebnisse für J (Rang von (h, a₁h, a₂h), über alle 5 Seeds)")
    report.append(md_table(
        ("Verfahren", "m", "r", "n", "s", "Basis", "Zufall", "Kleinträger",
         "Min. Rang", "Min. |Träger| (Klein)", "Abw."),
        alg_rows_j,
    ))

    report.append("## Ergebnisse für H (Rang von h·{1, a₁, a₂, a₁², a₁a₂, a₂²}, über alle 5 Seeds)")
    report.append(md_table(
        ("Verfahren", "m", "r", "n", "s", "Basis", "Zufall", "Kleinträger",
         "Min. Rang", "Min. |Träger| (Klein)", "Abw."),
        alg_rows_h,
    ))

    report.append(f"## Rang- und Dimensionsabweichungen gegenüber Seed {SEEDS[0]}")
    report.append(md_table(
        ("Verfahren", "Seed", "Größe", f"Seed {SEEDS[0]}", "Wert"),
        seed_diffs,
        "Keine Abweichungen",
    ))

    # Abschnitt 4: Defekt-Tupel-Aufzaehlung
    report.append("## Aufzählung der Defekt-Tupel für m = 9 bis 20 und r = ⌈(24m+2)/5⌉ bis HK − 1")
    report.append(
        "Verwendete Bedingungen (`HK = 5m`, `x = 5r − 24m`, `k = r − 3m`, "
        "`v, g, d, e, h*, n, s ∈ ℤ≥0`, `s = n − v`):\n"
        "- DIM1: `x = v + g + 2d + 2e + h*`\n"
        "- DIM3: `5n = 3m − 3x + 5(g + d + e)`\n"
        "- Kernungleichung: `5s ≤ 12g + 24d + h*`\n"
        "- `v = 0 ⇒ n = 0`\n"
        "- K39: `s > 0 ⇒ v ≥ 2` und `s ≥ 2 ⇒ v ≥ 3`\n"
        "- K42 (falls `2 ≤ n < 6`): `s ≤ 2v − 3`\n"
        "- E2 (falls `g = d = 0`): `6n ≤ r − 3m`\n\n"
        "Vollständige Liste aller verbleibenden Tupel: [defekttupel.txt](defekttupel.txt)."
    )
    report.append(tupel_info["stdout"].strip())

    (HERE / "bericht.md").write_text("\n\n".join(report) + "\n", encoding="utf-8")


def main():
    signal.alarm(30 * 60)
    t0 = time.perf_counter()
    script_sha256 = hashlib.sha256(Path(__file__).read_bytes()).hexdigest()

    rows = []
    deviations = []
    for name, m, terms in RANGSATZ["algorithms"]():
        BASIS["verify_tensor"](name, m, terms)
        for seed in SEEDS:
            row, frame_devs = measure_frame(name, m, terms, seed)
            rows.append(row)
            deviations.extend(frame_devs)

    elapsed_s = time.perf_counter() - t0

    # Zusatzskript fuer Punkt 4 ausfuehren
    t_tup0 = time.perf_counter()
    tup_proc = subprocess.run(
        [sys.executable, "-I", "-B", str(TUPEL_SCRIPT)],
        cwd=str(REPO),
        capture_output=True,
        text=True,
        check=False,
    )
    tup_elapsed_s = time.perf_counter() - t_tup0
    tup_sha256 = hashlib.sha256(TUPEL_SCRIPT.read_bytes()).hexdigest()
    if tup_proc.returncode != 0:
        raise RuntimeError(f"defekttupel.py fehlgeschlagen (Exitcode {tup_proc.returncode}): "
                           f"{tup_proc.stderr}")

    tupel_info = dict(
        exit_code=tup_proc.returncode,
        elapsed_s=tup_elapsed_s,
        sha256=tup_sha256,
        stdout=tup_proc.stdout,
    )

    exit_code = int(bool(deviations))
    write_outputs(rows, deviations, elapsed_s, exit_code, script_sha256, tupel_info)
    signal.alarm(0)
    return exit_code


if __name__ == "__main__":
    sys.exit(main())
