"""Run 1: the lemmas of the report on the known binary algorithms (theta = 0).

For every algorithm: class formula and class basis, colour span theorem,
colour quotient inequality for all six ordered colour triples, the left
substitution bounds, and the alternation condition.
"""
import time
from lin import full, load_json, load_txt, path
from struktur import Struktur

CASES = [
    ("HK m=5", "json", "verfahren/3x2x5-r25-hk71.json"),
    ("HK m=8", "json", "verfahren/3x2x8-r40-hk71.json"),
    ("65er m=13", "txt", "erkundung/moonshots/3213-fanokern/69-gegen-65-pruefer/in65.txt"),
    ("69er m=13", "json", "erkundung/moonshots/3213-fanokern/frobenius-pruefer/bin69.json"),
    ("79er m=16", "json", "erkundung/steigung-fuenf/pappus/3x2x16-r79-gf2.json"),
    ("84er m=17", "json", "erkundung/steigung-fuenf/pappus/3x2x17-r84-gf2.json"),
    ("89er m=18", "json", "erkundung/steigung-fuenf/pappus/3x2x18-r89-gf2.json"),
]


def report(label, S):
    m = S.m
    print(f"{label}: m={m} dim V={S.V.dim} rank of rank-one products={S.Rrank}"
          f" (3m+dim V={3 * m + S.V.dim}) theta={S.theta} beta={S.beta}"
          f" w={[x.dim for x in S.Wc]} what={[x.dim for x in S.Whc]}"
          f" dim E_Y={S.EY.dim} dim B^E={S.BE.dim} Omega products={len(S.omegas)}")
    bad, active, spans = S.check_classes()
    print(f"    class formula: violations={bad}, active Omega products={active},"
          f" classes span E/E_Y: {spans}")
    assert bad == 0 and spans
    cs = S.colour_span()
    print(f"    colour span A(x)What_c + E_Y = E: {[x[0] for x in cs]}, excess e_c={[x[1] for x in cs]}")
    assert all(x[0] for x in cs)
    ok = True
    line = []
    for (a, b, c), z, gb, both, ub, delta, holds, slack in S.quotient_inequality():
        ok &= holds and both
        line.append(f"({a}{b}{c}): 3*{z}-{gb}<={ub}+{delta}")
    print("    colour quotient inequality 3z_c - dim G_b <= ubar_a + Delta_a: " + "; ".join(line))
    assert ok
    assert all(x[1] and x[2] for x in S.quotient_inequality_omega())
    pd = S.point_direct()
    print(f"    point-direct hull colours: {[x[0] for x in pd]}, Delta_a={[x[1] for x in pd]}")
    assert all(d <= e for direct, d, e in pd if direct)
    vp, bp, vl, bl = S.left_substitution()
    print(f"    left substitution: dim V_P={vp} <= {bp}; dim V_L={vl} <= {bl}")
    assert max(vp) <= bp and max(vl) <= bl
    n2, worst = S.alternation()
    print(f"    binary aligned maps: dim={n2}, largest number of dead points={worst}")
    assert worst <= 1


if __name__ == "__main__":
    for label, kind, name in CASES:
        t0 = time.time()
        m, terms = (load_json if kind == "json" else load_txt)(name)
        S = Struktur(m, [full(path(c, r, m), m) for c, r in terms])
        report(label, S)
        print(f"    ({time.time() - t0:.1f} s)")
    print("run 1: all assertions hold")
