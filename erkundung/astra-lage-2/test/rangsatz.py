"""Rangrechnung für (A) und (C) im bewegten Rahmen."""

from csv import DictWriter
from itertools import combinations_with_replacement
from pathlib import Path
from random import Random
from runpy import run_path
import signal
import sys


HERE = Path(__file__).resolve().parent
REPO = HERE.parents[2]
basis = run_path(str(REPO / "erkundung/steigung-150-31/test/gegenprobe.py"))
P, SEEDS = basis["P"], basis["SEEDS"]
Quotient = basis["Quotient"]
add, sub, mul, scale = (basis[name] for name in ("add", "sub", "mul", "scale"))
image, kernel, preimage, rref, span = (
    basis[name] for name in ("image", "kernel", "preimage", "rref", "span")
)


def algorithms():
    yield from basis["algorithms"]()
    configurations = (
        ((5, 5, 5, 5, 5), 101),
        ((5, 5, 5, 5, 5, 5), 102),
        ((5, 5, 5, 5, 7), 103),
        ((5, 5, 5, 5, 8), 104),
        ((5, 5, 5, 7, 8), 105),
    )
    hk = {m: basis["read_hk"](next((REPO / "verfahren").glob(f"3x2x{m}-*-hk71.json")))[1]
          for m in (5, 7, 8)}
    for widths, extra_seed in configurations:
        m = sum(widths)
        terms = direct_sum(widths, hk)
        rng = Random(extra_seed)
        alpha, beta, gamma = ([rng.randrange(1, P) for _ in range(size)]
                              for size in (6, 2 * m, 3 * m))
        blocks = "+".join(map(str, widths))
        yield (f"HK-Summe({blocks})-Paar-{extra_seed}", m,
               terms + [(alpha, beta, gamma), (alpha, beta, scale(-1, gamma))])


def direct_sum(widths, hk):
    """Spaltenblöcke mit eigenen konstanten Basiswechseln."""
    m = sum(widths)
    offset = 0
    terms = []
    for block, width in enumerate(widths):
        frame = basis["matrices"](hk[width], width, Random(201 + block))
        for a, b, beta, gamma in frame:
            alpha = [value for pair in zip(a, b) for value in pair]
            terms.append((alpha, pad_rows(beta, width, offset, m),
                          pad_rows(gamma, width, offset, m)))
        offset += width
    return terms


def pad_rows(vector, width, offset, total_width):
    return [entry for start in range(0, len(vector), width)
            for entry in ([0] * offset + vector[start:start + width]
                          + [0] * (total_width - offset - width))]


def measure(name, m, terms, seed):
    rng = Random(seed)
    # Derselbe konstante Basiswechsel für die unskalierten Koeffizienten.
    frozen_rng = Random(seed)
    frozen = basis["matrices"](terms, m, frozen_rng)
    z, moved = basis["moving_frame"](terms, m, rng)
    basis["verify_tensor"](f"{name}, Seed {seed}", m, moved)
    r = len(moved)
    a = [list(row) for row in zip(*(alpha[::2] for alpha, _, _ in moved))]
    b = [list(row) for row in zip(*(alpha[1::2] for alpha, _, _ in moved))]
    p, q_z = columns(moved, m, 1)
    A = [list(row) for row in zip(*(first for first, _, _, _ in frozen))]
    B = [list(row) for row in zip(*(second for _, second, _, _ in frozen))]
    p_fixed, q = columns(frozen, m, 2)
    if p != p_fixed or q_z != [sub(qj, scale(z, pj)) for qj, pj in zip(q, p)]:
        raise ValueError(f"{name}, Seed {seed}: q_z im bewegten Rahmen")
    denominators = add(A[0], scale(z, B[0]))
    if any(mul(ai, denominators) != add(Ai, scale(z, Bi))
           or mul(bi, denominators) != Bi for ai, bi, Ai, Bi in zip(a, b, A, B)):
        raise ValueError(f"{name}, Seed {seed}: Spalten im bewegten Rahmen")
    c1, c2 = (sub(b[i], mul(a[i], b[0])) for i in (1, 2))
    omega = [j for j in range(r) if c1[j] or c2[j]]
    while True:
        t = rng.randrange(P)
        c_lambda = add(c1, scale(t, c2))
        if all(c_lambda[j] for j in omega):
            break

    kprime = kernel(list(zip(*(gamma for _, _, gamma in moved))), r)
    dim_kpp = len(span([mul(ai, vector) for ai in a for vector in kprime]))
    s_generators = [mul(ai, row) for ai in a for row in q_z]
    s_space = Quotient(s_generators, r)
    syzygies = kernel(list(zip(*s_generators)), 3 * m)
    theta = [mul(bi, row) for bi in b for row in q_z]
    dim_z = len(span(image(syzygies, theta, r)))
    g = len(kprime) - len(s_space.basis)
    d = dim_kpp - len(kprime) - dim_z
    if dim_z != len(syzygies) or g < 0 or d < 0:
        raise ValueError(f"{name}, Seed {seed}: Defektdimensionen")

    j_space = Quotient(q_z, r)
    h_coords = preimage(q_z, *([j_space(mul(ai, row)) for row in q_z] for ai in a[1:]))
    h_space = image(h_coords, q_z, r)
    n = len(h_space)
    qp, pivots = rref([qj + pj for qj, pj in zip(q_z, p)], r)
    if len(pivots) != m:
        raise ValueError(f"{name}, Seed {seed}: Rang(q_z)")
    pi_rows = [row[r:] for row in qp]

    def n3_errors(h, ai, bi):
        ah = mul(ai, h)
        pi_ah = basis["combine"]([ah[j] for j in pivots], pi_rows, r)
        errors = add(pi_ah, mul(bi, h))
        return [errors[j] for j in omega]

    n3_coords = preimage(h_space, *([n3_errors(h, ai, bi) for h in h_space]
                                    for ai, bi in zip(a, b)))
    h_n3 = image(n3_coords, h_space, r)
    b_n3 = n - len(h_n3)
    k2_h = quadratic_nullity(a, h_space, s_space)
    k2_n3 = quadratic_nullity(a, h_n3, s_space)
    t2 = k2_h - k2_n3
    if not 0 <= t2 <= 6 * b_n3:
        raise ValueError(f"{name}, Seed {seed}: quadratische Nullitäten")

    coefficient_rows = []
    at_z = []
    a0_coefficients = coefficient_rows_for_term(A[0], B[0], p, q)
    zeros = [0] * m
    for i in (1, 2):
        ai_coefficients = coefficient_rows_for_term(A[i], B[i], p, q)
        blocks = []
        for left, right in zip(ai_coefficients, a0_coefficients):
            if i == 1:
                rows = [scale(-1, xi) + list(eta) + zeros for xi, eta in zip(left, right)]
            else:
                rows = [scale(-1, xi) + zeros + list(eta) for xi, eta in zip(left, right)]
            blocks.append(rows)
        coefficient_rows.extend(row for block in blocks for row in block)
        at_z.extend(add(row0, scale(z, row1), scale(z * z, row2))
                    for row0, row1, row2 in zip(*blocks))
    f = 3 * m - len(rref(coefficient_rows, 3 * m)[1])
    if 3 * m - len(rref(at_z, 3 * m)[1]) != n or not 0 <= f <= n:
        raise ValueError(f"{name}, Seed {seed}: Nullitäten der Fortsetzung")

    return dict(Verfahren=name, Seed=seed, z=z, T=t, m=m, r=r, n=n, g=g, d=d,
                f=f, b_N3=b_n3, K2_H=k2_h, K2_H_N3=k2_n3, t2=t2,
                sechs_b_N3=6 * b_n3, vier_g_d=4 * (g + d), n_minus_f=n - f,
                g_d=g + d, A_nichttrivial=6 * b_n3 > 4 * (g + d),
                C_nichttrivial=n > f, A_verletzt=t2 > 4 * (g + d),
                C_verletzt=n - f > g + d)


def columns(terms, m, beta_index):
    beta = [list(row) for row in zip(*(term[beta_index] for term in terms))]
    return beta[:m], beta[m:]


def quadratic_nullity(a, space, s_space):
    products = [mul(mul(a[i], a[j]), h)
                for i, j in combinations_with_replacement(range(3), 2) for h in space]
    if any(any(s_space(row)) for row in products):
        raise ValueError("Quadratisches Produkt außerhalb S")
    return 6 * len(space) - len(span(products))


def coefficient_rows_for_term(A, B, p, q):
    """Zeilen der drei Koeffizienten von (A + XB)(q - Xp)."""
    return tuple(list(zip(*values)) for values in (
        [mul(A, qj) for qj in q],
        [sub(mul(B, qj), mul(A, pj)) for pj, qj in zip(p, q)],
        [scale(-1, mul(B, pj)) for pj in p],
    ))


REPORT_FIELDS = {
    "m": "m", "r": "r", "n": "n", "f": "f", "g": "g", "d": "d",
    "g_d": "g+d", "n_minus_f": "n−f", "b_N3": "b_N3", "sechs_b_N3": "6b_N3",
    "K2_H": "dim 𝒦₂(H)", "K2_H_N3": "dim 𝒦₂(H_N3)", "t2": "t₂",
    "vier_g_d": "4(g+d)",
}


def write_outputs(measurements):
    with (HERE / "messwerte.txt").open("w", encoding="utf-8", newline="") as stream:
        writer = DictWriter(stream, fieldnames=tuple(measurements[0]), delimiter="\t",
                            lineterminator="\n")
        writer.writeheader()
        writer.writerows(measurements)

    by_algorithm = {}
    for row in measurements:
        by_algorithm.setdefault(row["Verfahren"], []).append(row)
    deviations = []
    failures = []
    summaries = []
    flags = ("A_nichttrivial", "C_nichttrivial", "A_verletzt", "C_verletzt")
    for name, rows in by_algorithm.items():
        first = rows[0]
        counts = [sum(row[key] for row in rows) for key in flags[:2]]
        summaries.append((name, *(first[key] for key in REPORT_FIELDS),
                          *(f"{value}/{len(rows)}" for value in counts)))
        for row in rows:
            deviations.extend((name, row["Seed"], REPORT_FIELDS.get(key, key),
                               first[key], row[key])
                              for key in (*REPORT_FIELDS, *flags) if row[key] != first[key])
            for test in ("A", "C"):
                if row[f"{test}_verletzt"]:
                    failures.append((name, row["Seed"], test,
                                     *(row[key] for key in REPORT_FIELDS)))

    metadata = [
        ("Aufruf", "`python3 -I -B erkundung/astra-lage-2/test/rangsatz.py`"),
        ("Feld und Laufzeitgrenze", f"𝔽ₚ mit p = {P}, 30 Minuten"),
        ("Seeds", ", ".join(map(str, SEEDS))),
        ("Umfang", f"12 Ausgangsverfahren + {len(by_algorithm) - 12} HK-Summen, "
                   f"{len(measurements)} Rahmen"),
        ("Rahmen", "Konstanter zufälliger Basiswechsel in GL₃ × GL₂ und (SC), "
                   "gleichverteiltes z mit A₀(z) ≠ 0 auf jeder Stelle, "
                   "gleichverteiltes T mit c₁+Tc₂ ≠ 0 auf Ω, jeweils mit Verwerfung"),
        ("Zusatzverfahren", "Spaltendirektsummen der angegebenen HK-Breiten, "
                           "Basiswechsel je Block mit Seeds 201, 202, …, "
                           "je ein Paar (α,β,γ), (α,β,−γ) mit Seed im Namen"),
        ("Tensoridentität", "Alle Paare von Eingabeeinheitsmatrizen pro Verfahren "
                            "vor dem Rahmenwechsel und in jedem bewegten Rahmen"),
        ("A", "Ränge der sechs Produktblöcke auf H und H_N3, "
              "t₂ als Differenz der Nullitäten"),
        ("C", "Nullität der gestapelten Koeffizienten von X⁰, X¹, X² "
              "für beide Rᵢ in (ξ, η₁, η₂), Nullität bei X=z zusätzlich mit n verglichen"),
        ("Nichttrivial", "A genau bei 6b_N3 > 4(g+d), C genau bei n−f > 0"),
        ("Grundlagen", "[OpenRouter, Abschnitt 2, Richtungen 1 und 3]"
                       "(../openrouter/antwort.md), "
                       "[Übergabe, §§1, 2.3, 5](../../steigung-150-31/uebergabe-chatgpt.md), "
                       "[gegenprobe.py](../../steigung-150-31/test/gegenprobe.py)"),
        ("Alle Messwerte", "[messwerte.txt](messwerte.txt)"),
    ]
    coverage = []
    for test, formula in (("A", "t₂ ≤ 4(g+d)"), ("C", "n−f ≤ g+d")):
        count_algorithms = sum(any(row[f"{test}_nichttrivial"] for row in rows)
                               for rows in by_algorithm.values())
        coverage.append((f"{test} · {formula}", count_algorithms,
                         sum(row[f"{test}_nichttrivial"] for row in measurements),
                         sum(row[f"{test}_verletzt"] for row in measurements)))
    table = basis["md_table"]
    report = [
        "Außerhalb der Stufen, ungeprüft, kein Status.",
        "# Rangrechnung im bewegten Rahmen",
        table(("Größe", "Wert"), metadata),
        f"## Werte bei Seed {SEEDS[0]} und Nichttrivialität über alle Seeds",
        table(("Verfahren", *REPORT_FIELDS.values(), "A nichttrivial", "C nichttrivial"),
              summaries),
        "## Vergleiche über alle Seeds",
        table(("Vergleich", "Nichttriviale Verfahren", "Nichttriviale Rahmen",
               "Verletzungen"), coverage),
        "## Verletzungen",
        table(("Verfahren", "Seed", "Vergleich", *REPORT_FIELDS.values()), failures, "Keine"),
        f"## Abweichungen gegenüber Seed {SEEDS[0]}",
        table(("Verfahren", "Seed", "Größe", f"Seed {SEEDS[0]}", "Wert"),
              deviations, "Keine Rang- oder Dimensionsabweichungen"),
    ]
    (HERE / "antwort.md").write_text("\n\n".join(report) + "\n", encoding="utf-8")
    return len(failures)


def main():
    signal.alarm(30 * 60)
    measurements = []
    for name, m, terms in algorithms():
        basis["verify_tensor"](name, m, terms)
        measurements.extend(measure(name, m, terms, seed) for seed in SEEDS)
    failures = write_outputs(measurements)
    signal.alarm(0)
    return int(bool(failures))


if __name__ == "__main__":
    sys.exit(main())
