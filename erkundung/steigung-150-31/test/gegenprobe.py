"""Numerische Gegenprobe über dem Primkörper F_P."""

import csv
from itertools import combinations_with_replacement, product
import json
from pathlib import Path
from random import Random
import signal
import sys


P = 1_000_000_007
SEEDS = (7, 31, 83, 370, 20261202)
HERE = Path(__file__).resolve().parent
REPO = HERE.parents[2]


def rref(rows, width):
    """Gauß-Jordan mit Pivotspalten < width, auch für erweiterte Matrizen."""
    rows = [[entry % P for entry in row] for row in rows]
    pivots = []
    for col in range(width):
        start = len(pivots)
        pivot = next((i for i in range(start, len(rows)) if rows[i][col]), None)
        if pivot is None:
            continue
        rows[start], rows[pivot] = rows[pivot], rows[start]
        inv = pow(rows[start][col], -1, P)
        row = rows[start] = [value * inv % P for value in rows[start]]
        for i, other in enumerate(rows):
            if i != start and other[col]:
                factor = other[col]
                rows[i] = [(a - factor * b) % P for a, b in zip(other, row)]
        pivots.append(col)
        if len(pivots) == len(rows):
            break
    return rows, pivots


def span(rows):
    if not rows:
        return []
    reduced, pivots = rref(rows, len(rows[0]))
    return reduced[:len(pivots)]


def kernel(rows, width):
    reduced, pivots = rref(rows, width)
    pivot_set = set(pivots)
    basis = []
    for free in range(width):
        if free not in pivot_set:
            vector = [0] * width
            vector[free] = 1
            for row, pivot in zip(reduced, pivots):
                vector[pivot] = -row[free] % P
            basis.append(vector)
    return basis


def scale(factor, vector):
    return [factor * value % P for value in vector]


def mul(left, right):
    return [a * b % P for a, b in zip(left, right)]


def dot(left, right):
    return sum(a * b for a, b in zip(left, right)) % P


def combine(multipliers, rows, width):
    return [dot(multipliers, column) for column in zip(*rows)] if rows else [0] * width


def image(basis, values, width):
    return [combine(vector, values, width) for vector in basis]


def add(*vectors):
    return [sum(entries) % P for entries in zip(*vectors)]


def sub(left, right):
    return [(a - b) % P for a, b in zip(left, right)]


class Quotient:
    """Koordinaten im Quotienten mittels Rest nach RREF-Reduktion."""

    def __init__(self, rows, width):
        reduced, self.pivots = rref(rows, width)
        self.width = width
        self.basis = reduced[:len(self.pivots)]

    def __call__(self, vector):
        return sub(vector, combine([vector[i] for i in self.pivots],
                                   self.basis, self.width))


def preimage(domain, *maps):
    """Basis im Raum der Koeffizienten von domain."""
    return kernel([row for values in maps for row in zip(*values)], len(domain))


def unit(width, index):
    return [int(i == index) for i in range(width)]


def schoolbook(m):
    return [(unit(6, 2 * i + t), unit(2 * m, t * m + j), unit(3 * m, i * m + j))
            for i, t, j in product(range(3), range(2), range(m))]


def read_hk(path):
    data = json.loads(path.read_text(encoding="utf-8"))
    terms = [tuple([int(x) for row in term[key] for x in row] for key in ("u", "v", "w"))
             for term in data["products"]]
    if len(terms) != data["rank"]:
        raise ValueError(f"{path}: Anzahl der Summanden")
    return data["m"], terms


def hk_split(terms, m):
    alpha, beta, gamma = terms[0]
    part = unit(3 * m, 0)
    return [(alpha, beta, part), (alpha, beta, sub(gamma, part))] + terms[1:]


def hk_redundant(terms, m):
    rng = Random(71)
    extra = []
    for _ in range(3):
        alpha, beta, gamma = ([rng.randrange(1, P) for _ in range(size)]
                              for size in (6, 2 * m, 3 * m))
        extra.extend([(alpha, beta, gamma), (alpha, beta, scale(-1, gamma))])
    return terms + extra


def tensor_entry(m, left, right, out):
    i, t = divmod(left, 2)
    u, j = divmod(right, m)
    return int(t == u and out == i * m + j)


def verify_tensor(name, m, terms):
    if any(len(a) != 6 or len(b) != 2 * m or len(w) != 3 * m or not any(a)
           for a, b, w in terms):
        raise ValueError(f"{name}: ungültiger Summand")
    output = [gamma for _, _, gamma in terms]
    for left, right in product(range(6), range(2 * m)):
        weights = [a[left] * b[right] % P for a, b, _ in terms]
        actual = combine(weights, output, 3 * m)
        expected = [tensor_entry(m, left, right, out) for out in range(3 * m)]
        if actual != expected:
            raise ValueError(f"{name}: Tensoridentität bei ({left}, {right})")


def quadratic_evaluation():
    """Auswertungsverfahren mit A_i(z)A_j(z)(U+zV) im Bild von q_z."""
    pairs = list(combinations_with_replacement(range(3), 2))
    m = 3 * len(pairs)
    rng = Random(183)
    alpha, beta = [], []
    half = 12 * m
    half_inv = pow(2, -1, P)
    for i in range(2 * half):
        a, b, factors, x, y = ([rng.randrange(P) for _ in range(size)]
                               for size in (3, 3, 2, len(pairs), len(pairs)))
        u, v = factors
        rank_one = i >= half
        if rank_one:
            b = scale(rng.randrange(P), a)
        aa = [a[i] * a[j] % P for i, j in pairs]
        ab = [(a[i] * b[j] + b[i] * a[j]) % P for i, j in pairs]
        bb = [b[i] * b[j] % P for i, j in pairs]
        if not rank_one:
            x = scale(-u * half_inv, ab)
            y = add(scale(-v * half_inv, ab), scale(-u, bb))
        p = x + y + scale(-v, bb)
        q = scale(u, aa) + add(x, scale(v, aa), scale(u, ab)) + add(
            y, scale(v, ab), scale(u, bb))
        alpha.append([value for pair in zip(a, b) for value in pair])
        beta.append(p + q)
    return m, brent_summands(m, alpha, beta)


def second_error_evaluation():
    """Auswertungsverfahren mit nichtverschwindendem zweiten Fehler auf ker u."""
    m = 9
    rng = Random(184)
    alpha, beta = [], []
    for _ in range(12 * m):
        a, b = ([rng.randrange(P) for _ in range(3)] for _ in range(2))
        u, v, w, g = (rng.randrange(P) for _ in range(4))
        p = sub(scale(g, a), scale(u, b)) + scale(g - v, b) + scale(-w, b)
        q = scale(u, a) + scale(v + g, a) + add(scale(w, a), scale(g, b))
        alpha.append([value for pair in zip(a, b) for value in pair])
        beta.append(p + q)
    return m, brent_summands(m, alpha, beta)


def brent_summands(m, alpha, beta):
    # Bestimme die Ausgabespalten aus sämtlichen Brent-Gleichungen.
    width = len(alpha)
    rows = []
    for left, right in product(range(6), range(2 * m)):
        rows.append([a[left] * b[right] % P for a, b in zip(alpha, beta)]
                    + [tensor_entry(m, left, right, out) for out in range(3 * m)])
    reduced, pivots = rref(rows, width)
    if any(any(row[width:]) for row in reduced[len(pivots):]):
        raise ValueError("Auswertungsverfahren: inkonsistente Brent-Gleichungen")
    return [(alpha[col], beta[col], row[width:]) for col, row in zip(pivots, reduced)]


def matrices(terms, m, rng):
    """Konstanter Basiswechsel und SC vor der Scherung aus SlopeFrame.lean."""
    while True:
        left = [[rng.randrange(P) for _ in range(3)] for _ in range(3)]
        extended, pivots = rref([row + unit(3, i) for i, row in enumerate(left)], 3)
        if len(pivots) != 3:
            continue
        left_inv = [row[3:] for row in extended]
        right = [[rng.randrange(P) for _ in range(2)] for _ in range(2)]
        extended, pivots = rref([row + unit(2, i) for i, row in enumerate(right)], 2)
        if len(pivots) != 2:
            continue
        right_inv = [row[2:] for row in extended]
        changed = []
        for alpha, beta, gamma in terms:
            alpha_rows = list(zip(alpha[::2], alpha[1::2]))
            changed_rows = [combine(col, alpha_rows, 2) for col in zip(*left)]
            a, b = [[dot(row, direction) for row in changed_rows] for direction in right]
            if not a[0]:
                break
            inv = pow(a[0], -1, P)
            changed_beta = [dot(column, row) for column in zip(*right_inv)
                            for row in zip(beta[:m], beta[m:])]
            output_rows = [gamma[i:i + m] for i in range(0, 3 * m, m)]
            changed_gamma = [value * a[0] % P for row in left_inv
                             for value in combine(row, output_rows, m)]
            changed.append((scale(inv, a), scale(inv, b), changed_beta, changed_gamma))
        if len(changed) == len(terms):
            return changed


def moving_frame(terms, m, rng):
    frozen = matrices(terms, m, rng)
    while True:
        z = rng.randrange(P)
        denominators = [(a[0] + z * b[0]) % P for a, b, _, _ in frozen]
        if all(denominators):
            break
    moved = []
    for (a, b, beta, gamma), denom in zip(frozen, denominators):
        inv = pow(denom, -1, P)
        p, q = beta[:m], beta[m:]
        alpha = [value for pair in zip(scale(inv, add(a, scale(z, b))), scale(inv, b))
                 for value in pair]
        moved.append((alpha, p + sub(q, scale(z, p)), scale(denom, gamma)))
    return z, moved


def evaluate(name, m, terms, seed):
    rng = Random(seed)
    z, moved = moving_frame(terms, m, rng)
    verify_tensor(f"{name}, Seed {seed}", m, moved)
    r = len(moved)
    a = [list(row) for row in zip(*(alpha[::2] for alpha, _, _ in moved))]
    b = [list(row) for row in zip(*(alpha[1::2] for alpha, _, _ in moved))]
    beta_columns = [list(row) for row in zip(*(beta for _, beta, _ in moved))]
    p, q = beta_columns[:m], beta_columns[m:]
    c = [sub(bi, mul(ai, b[0])) for ai, bi in zip(a, b)]
    omega = [i for i in range(r) if c[1][i] or c[2][i]]
    while True:
        t = rng.randrange(P)
        c_lambda = add(c[1], scale(t, c[2]))
        if all(c_lambda[i] for i in omega):
            break
    ell = add(a[1], scale(t, a[2]))
    b_lambda = add(b[1], scale(t, b[2]))
    kprime = kernel(list(zip(*(gamma for _, _, gamma in moved))), r)
    kpp = Quotient([mul(ai, vector) for ai in a for vector in kprime], r)
    s_generators = [mul(ai, vector) for ai in a for vector in q]
    s_space = Quotient(s_generators, r)
    syzygies = kernel(list(zip(*s_generators)), 3 * m)
    theta = [mul(bi, vector) for bi in b for vector in q]
    sigma_pi = [mul(ai, vector) for ai in a for vector in p]
    u_all = image(syzygies, [sub(api, bq) for api, bq in zip(sigma_pi, theta)], r)
    w_all = [mul(bi, pi) for bi in b for pi in p]
    u_kernel = preimage(syzygies, u_all)
    q_on_ker_u = image(image(u_kernel, syzygies, 3 * m), w_all, r)
    e_all = Quotient(u_all, r)
    s_l0 = len(preimage(s_space.basis, [kpp(mul(b[0], v)) for v in s_space.basis]))

    # Mit gleicher Zeilenreduktion auf q und p wird pi: q*xi -> p*xi berechnet.
    qp, pivots = rref([v + w for v, w in zip(q, p)], r)
    if len(pivots) != m:
        raise ValueError(f"{name}, Seed {seed}: Rang(q_z)")
    j_space = Quotient(q, r)

    def pi(h):
        if any(j_space(h)):
            raise ValueError(f"{name}, Seed {seed}: pi außerhalb J")
        return combine([h[i] for i in pivots], [row[r:] for row in qp], r)

    def h_for(direction):
        coords = preimage(q, [j_space(mul(direction, row)) for row in q])
        return image(coords, q, r)

    def error(h, direction, c_direction, b_direction):
        pi_h = pi(h)
        pi_ell_h = pi(mul(direction, h))
        u = add(sub(pi_ell_h, mul(direction, pi_h)), mul(c_direction, h))
        w = sub(mul(b[0], pi_ell_h), mul(b_direction, pi_h))
        return u, w

    def psi(h):
        value = add(pi(h), mul(b[0], h))
        return [value[i] for i in omega]

    h_coords = preimage(q, *([j_space(mul(ai, row)) for row in q] for ai in a[1:]))
    h_space = image(h_coords, q, r)
    h_quotient = Quotient(h_space, r)
    v_coords = preimage(h_space, *([h_quotient(mul(ai, row)) for row in h_space]
                                   for ai in a[1:]))
    v_space = image(v_coords, h_space, r)
    h_e = image(preimage(h_space, [psi(h) for h in h_space]), h_space, r)
    intersection = image(preimage(v_space, [psi(h) for h in v_space]), v_space, r)
    v_h_e = len(intersection)
    h_lambda = h_for(ell)
    pairs_lambda = [error(h, ell, c_lambda, b_lambda) for h in h_lambda]
    e_lambda = Quotient([u for u, _ in pairs_lambda], r)
    u_lambda_kernel = preimage(h_lambda, [u for u, _ in pairs_lambda])
    w_lambda_ker = image(u_lambda_kernel, [w for _, w in pairs_lambda], r)
    pairs_h = [error(h, ell, c_lambda, b_lambda) for h in h_space]
    r_e = len(span([error(h, ell, c_lambda, b_lambda)[0] for h in h_e]))
    directional = [[error(h, a[i], c[i], b[i])[0] for h in h_e] for i in (1, 2)]
    e_e = len(span(directional[0] + directional[1]))
    r_e_min = max(len(span(rows)) for rows in directional)
    koszul_rank = len(span([mul(ci, h) for ci in c[1:] for h in intersection]))

    k, dim_s, dim_kpp, n, s = map(len, (kprime, s_space.basis, kpp.basis, h_space, v_space))
    z_j = len(span(image(syzygies, theta, r)))
    g, d, e = k - dim_s, dim_kpp - k - z_j, 3 * k - 3 * m + n - dim_kpp
    v, h_star, x = n - s, z_j - 3 * n + s, 5 * r - 24 * m
    eps = len(e_lambda.basis)
    b_e = n - len(h_e)
    q_err = len(span([[u[i] for i in omega] for u in u_all]))
    rank_f_h = len(span([u + w for u, w in pairs_h]))
    outside_omega = sorted(set(range(r)) - set(omega))
    w_out = list(zip(*(gamma for _, _, gamma in moved)))

    def excess_in_u(rows, error_space):
        return len(span([error_space(row) + [row[i] for i in outside_omega]
                         + [dot(out, row) for out in w_out] for row in rows]))

    values = dict(m=m, r=r, k=k, dim_Kpp=dim_kpp, dim_S=dim_s, dim_J30=len(syzygies),
                  z_J=z_j, n=n, g=g, d=d, e=e, v=v, s=s, h_star=h_star, x=x,
                  dim_S_inter_L0=s_l0, dim_u_J30=len(e_all.basis), q_err=q_err,
                  dim_H_lambda=len(h_lambda), epsilon_lambda=eps, b_e=b_e, r_e=r_e,
                  dim_V0_inter_H_e=v_h_e, rank_F_lambda_H=rank_f_h, dim_E_e=e_e,
                  rank_Koszul=koszul_rank, max_rank_u_i_H_e=r_e_min,
                  dim_ker_u=len(u_kernel), dim_Q_ker_u=len(span(q_on_ker_u)),
                  dim_ker_u_lambda=len(u_lambda_kernel),
                  dim_w_lambda_ker_u_lambda=len(span(w_lambda_ker)))
    checks = [
        ("L1", "dim(S ∩ L₀) = d", s_l0, "=", d),
        ("L2", "rk(u(J³₀) mod S) = 0", len(span([s_space(u) for u in u_all])), "=", 0),
        ("L3a", "dim u(J³₀) ≤ 2g + 3d", len(e_all.basis), "≤", 2 * g + 3 * d),
        ("L3a", "q_err ≤ 2g + 3d", q_err, "≤", 2 * g + 3 * d),
        ("L3b", "ε_λ ≤ g + 2d", eps, "≤", g + 2 * d),
        ("L4", "rk(Q(ker u) mod (E_all ∩ U)) = 0", excess_in_u(q_on_ker_u, e_all), "=", 0),
        ("L4", "rk(w_λ(ker u_λ) mod (E_λ ∩ U)) = 0",
         excess_in_u(w_lambda_ker, e_lambda), "=", 0),
        ("L5", "b_e + r_e = rk F_λ|H", b_e + r_e, "=", rank_f_h),
        ("L5", "rk F_λ|H ≤ 2ε_λ", rank_f_h, "≤", 2 * eps),
        ("L6", "2 dim(V₀ ∩ H_e) ≤ b_e + dim E_e", 2 * v_h_e, "≤", b_e + e_e),
        ("L6", "b_e + dim E_e ≤ b_e + min(d, 2r_e)", b_e + e_e, "≤", b_e + min(d, 2 * r_e)),
        ("L7", "s ≤ 3ε_λ", s, "≤", 3 * eps),
        ("L7", "3ε_λ ≤ 3g + 6d", 3 * eps, "≤", 3 * g + 6 * d),
        ("S2", "6m + 15v + 60e + 25h_* + 5g ≤ 31x",
         6 * m + 15 * v + 60 * e + 25 * h_star + 5 * g, "≤", 31 * x),
        ("DIM1", "x = v + g + 2d + 2e + h_*", x, "=", v + g + 2 * d + 2 * e + h_star),
        ("DIM2", "5s = 3m − 8x + 10g + 15d + 15e + 5h_*",
         5 * s, "=", 3 * m - 8 * x + 10 * g + 15 * d + 15 * e + 5 * h_star),
        ("DIM3", "5n = 3m − 3x + 5(g + d + e)", 5 * n, "=", 3 * m - 3 * x + 5 * (g + d + e)),
        ("P2", "dim P(c_λ K′) ≤ g + d",
         len(span([kpp(mul(c_lambda, row)) for row in kprime])), "≤", g + d),
        ("S1", "3m + 15e + 5h_* ≤ 8x + 5g + 15d",
         3 * m + 15 * e + 5 * h_star, "≤", 8 * x + 5 * g + 15 * d),
        ("Rang", "max_i rk(u_i|H_e) ≤ r_e", r_e_min, "≤", r_e),
        ("Koszul", "rk(c₁W + c₂W) = 2 dim W", koszul_rank, "=", 2 * v_h_e),
    ]
    return dict(Verfahren=name, Seed=seed, z=z, T=t, **values), checks


def algorithms():
    for m in range(5, 9):
        pattern = f"3x2x{m}-*-hk71.json"
        files = sorted((REPO / "verfahren").glob(pattern))
        if not files:
            raise FileNotFoundError(pattern)
        for path in files:
            width, terms = read_hk(path)
            if width != m:
                raise ValueError(f"{path}: Matrixgröße")
            yield path.stem, m, terms
            if m == 5:
                yield f"{path.stem}-Split", m, hk_split(terms, m)
                yield f"{path.stem}-Redundanz", m, hk_redundant(terms, m)
    for m in range(3, 7):
        yield f"Naiv-m{m}", m, schoolbook(m)
    yield "Auswertung-quadratisch", *quadratic_evaluation()
    yield "Auswertung-Zweitfehler", *second_error_evaluation()


def md_table(headers, rows, empty="—"):
    def line(cells):
        return "| " + " | ".join(str(cell).replace("|", r"\|") for cell in cells) + " |"

    return "\n".join([line(headers), line(["---"] * len(headers)),
                      *(line(row) for row in rows or [(empty, *(["—"] * (len(headers) - 1)))])])


def write_report(measurements, comparisons, differences):
    metric_columns = (
        ("m", "m"), ("r", "r"), ("k", "k"), ("g", "g"), ("d", "d"), ("e", "e"),
        ("v", "v"), ("s", "s"), ("h_star", "h_*"), ("x", "x"), ("n", "n"),
        ("dim_S_inter_L0", "dim(S ∩ L₀)"), ("dim_u_J30", "dim u(J³₀)"),
        ("epsilon_lambda", "ε_λ"), ("b_e", "b_e"), ("r_e", "r_e"),
        ("dim_V0_inter_H_e", "dim(V₀ ∩ H_e)"), ("rank_F_lambda_H", "rk F_λ|H"),
        ("dim_E_e", "dim E_e"),
    )
    representative = [row for row in measurements if row["Seed"] == SEEDS[0]]
    failures = [row for row in comparisons if row[-1] == "verletzt"]
    grouped = {}
    for _, _, check, expression, lhs, operator, rhs, verdict in comparisons:
        grouped.setdefault((check, expression), []).append((lhs, operator, rhs, verdict))
    summary = [
        (check, expression, len(rows), sum(lhs > 0 for lhs, _, _, _ in rows),
         sum(verdict == "verletzt" for _, _, _, verdict in rows))
        for (check, expression), rows in grouped.items()
    ]
    metadata = [
        ("Aufruf", "`python3 -I -B erkundung/steigung-150-31/test/gegenprobe.py`"),
        ("Primkörper", f"p = {P}"),
        ("Seeds", ", ".join(map(str, SEEDS))),
        ("Stichproben", f"{len(representative)} Verfahren × {len(SEEDS)} Seeds"
                        f" = {len(measurements)} Rahmen"),
        ("Rahmen", "Konstanter zufälliger Basiswechsel in GL₃ × GL₂ und (SC), "
                   "danach Aᵢ(z) = Aᵢ + zBᵢ, q_z = q − zp_β, Division von α und "
                   "Multiplikation von γ mit A₀(z), wie in [SlopeFrame.lean]"
                   "(../../steigung-bauplan/paket-b/SlopeFrame.lean)"),
        ("Richtung", "λ = (1,T), z und T gleichverteilt in 𝔽ₚ mit Wiederholung "
                     "bei A₀(z)(t) = 0 bzw. c_λ(t) = 0 auf Ω"),
        ("HK-Split", "Erstes γ → E₀₀ und γ − E₀₀ bei gleichen α,β"),
        ("HK-Redundanz", "Drei Paare (α,β,γ), (α,β,−γ) mit Seed 71"),
        ("Auswertung-quadratisch", "m = 18, sechs Paare i ≤ j mit je drei Spalten, "
                                   "q_z(ξ₀+zξ₁+z²ξ₂) = Aᵢ(z)Aⱼ(z)(U+zV). "
                                   "Seed 183, 216 Kandidaten je α-Rang eins und zwei"),
        ("Auswertung-Zweitfehler", "m = 9, drei Zeilen i mit je drei Spalten, "
                                  "q_z(ξ₀+zξ₁+z²ξ₂) = Aᵢ(z)(U+zV+z²W), "
                                  "p_β(ξ₀+zξ₁+z²ξ₂) = −Bᵢ(U+zV+z²W)+Aᵢ(z)G. "
                                  "Seed 184, 108 Kandidaten"),
        ("Ausgabespalten der Auswertungsverfahren",
         "γ durch Gauß-Jordan auf den Brent-Gleichungen"),
        ("Tensorvergleich", "Alle Paare von Eingabeeinheitsmatrizen je Ausgangsverfahren "
                           "und je Stichprobe"),
        ("Formeln", "[Übergabe, §§1–7 und 12.1]"
                   "(https://github.com/Justus42/matmul-rank-n2m/blob/"
                   "a8f5c9f5b7d8d527696b9858b06218088b5db53e/"
                   "erkundung/steigung-150-31/uebergabe-chatgpt.md), "
                   "[PR 370](https://github.com/Justus42/matmul-rank-n2m/pull/370)"),
        ("Rohdaten", "[messwerte.txt](messwerte.txt), [vergleiche.txt](vergleiche.txt)"),
    ]
    report = [
        "Außerhalb der Stufen, ungeprüft, kein Status.",
        "# Numerische Gegenprobe im bewegten Rahmen",
        md_table(("Größe", "Wert"), metadata),
        f"## Dimensionen bei Seed {SEEDS[0]}",
        md_table(("Verfahren", *(label for _, label in metric_columns)),
                 [(row["Verfahren"], *(row[key] for key, _ in metric_columns))
                  for row in representative]),
        "## Vergleiche über alle Seeds",
        md_table(("Formel", "Vergleich", "Stichproben", "Linke Seite > 0", "Verletzt"), summary),
        "## Bildräume bei den Inklusionen",
        md_table(("Formel", "Bild", "Stichproben mit Dimension > 0", "Maximale Dimension"), [
            (check, label, sum(row[key] > 0 for row in measurements),
             max(row[key] for row in measurements))
            for check, label, key in (
                ("L2", "u(J³₀)", "dim_u_J30"),
                ("L4", "Q(ker u)", "dim_Q_ker_u"),
                ("L4", "w_λ(ker u_λ)", "dim_w_lambda_ker_u_lambda"),
            )
        ]),
        "## Verletzungen",
        md_table(("Verfahren", "Seed", "Formel", "Vergleich", "Links", "Op.", "Rechts"),
                 [row[:-1] for row in failures], "Keine"),
        f"## Abweichungen gegenüber Seed {SEEDS[0]}",
        md_table(("Verfahren", "Seed", "Größe", f"Seed {SEEDS[0]}", "Wert"),
                 differences, "Keine Dimensions- oder Rangabweichungen"),
    ]
    (HERE / "antwort.md").write_text("\n\n".join(report) + "\n", encoding="utf-8")
    return len(failures)


def write_tsv(filename, headers, rows):
    with (HERE / filename).open("w", encoding="utf-8", newline="") as stream:
        writer = csv.writer(stream, delimiter="\t", lineterminator="\n", quoting=csv.QUOTE_NONE)
        writer.writerow(headers)
        writer.writerows(rows)


def main():
    signal.alarm(30 * 60)
    measurements, comparisons, differences = [], [], []
    for name, m, terms in algorithms():
        verify_tensor(name, m, terms)
        baseline = None
        for seed in SEEDS:
            row, checks = evaluate(name, m, terms, seed)
            for check, expression, lhs, operator, rhs in checks:
                valid = lhs == rhs if operator == "=" else lhs <= rhs
                comparisons.append((name, seed, check, expression, lhs, operator,
                                    rhs, "ok" if valid else "verletzt"))
            if baseline is None:
                baseline = row
            else:
                differences.extend((name, seed, key, baseline[key], value)
                                   for key, value in row.items()
                                   if key not in {"Seed", "z", "T"} and baseline[key] != value)
            measurements.append(row)
    write_tsv("messwerte.txt", measurements[0], (row.values() for row in measurements))
    write_tsv("vergleiche.txt",
              ("Verfahren", "Seed", "Formel", "Vergleich", "Links", "Op.", "Rechts", "Ergebnis"),
              comparisons)
    failures = write_report(measurements, comparisons, differences)
    signal.alarm(0)
    return int(bool(failures))


if __name__ == "__main__":
    sys.exit(main())
