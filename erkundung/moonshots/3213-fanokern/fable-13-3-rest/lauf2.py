"""Run 2: product spans with two packets and active Omega products.

There is no binary algorithm of minimal length with theta > 0 at hand.  To test
the statements that involve labels, two packets are added to the path space of
a known algorithm.  The packet values are chosen such that active Omega
products exist (a collinear collision in one colour).  The result is a product
span of length r + 4 with theta = 2 and the block form of the report.  All
statements that do not use m = 13 or the length are then checked.
"""
import random
import sys
from lin import POINTS, Space, full, load_json, load_txt, path, tensor
from struktur import Struktur
from lauf1 import CASES, report


def build(S0, rng, same_point):
    """Two packets on top of the path space of S0; returns a Struktur or None."""
    m, w = S0.m, S0.w
    packets = []
    cand = [(R, c1, c2) for R in POINTS for c1 in range(3) for c2 in range(3)
            if c1 != c2 and S0.W[R][c1].dim and S0.W[R][c2].dim]
    P1 = None
    for i in range(2):
        r = [0, 0, 0]
        if cand and rng.random() < 0.8:
            R, c1, c2 = rng.choice(cand)
            c0 = 3 - c1 - c2
            a = rng.choice(S0.W[R][c1].basis())
            c = rng.choice(S0.W[R][c2].basis())
            P = P1 if (same_point and P1) else rng.choice([Q for Q in POINTS if Q != R])
            if P == R:
                return None
            r[c0], r[c1], r[c2] = a ^ c, a, rng.randrange(1, 1 << m)
        else:
            P = P1 if (same_point and P1) else rng.choice(POINTS)
            r = [rng.randrange(1, 1 << m) for _ in range(3)]
        P1 = P1 or P
        packets.append((P, tuple(r)))
    gens = S0.V.basis()
    for P, r in packets:
        gens.append(tensor(P, r[0], m) | tensor(P, r[1], m) << w)
        gens.append(tensor(P, r[0], m) | tensor(P, r[2], m) << (2 * w))
    S = Struktur(m, gens, packets)
    if S.V.dim != S0.V.dim + 4 or S.beta != S0.beta or S.theta != 2:
        return None
    if any(S.D[c].dim != S.beta[c] + 2 for c in range(3)):
        return None
    return S


def main(samples):
    rng = random.Random(20261222)
    total_active = 0
    for label, kind, name in CASES:
        m, terms = (load_json if kind == "json" else load_txt)(name)
        S0 = Struktur(m, [full(path(c, r, m), m) for c, r in terms])
        done, tries, act, shown = 0, 0, 0, False
        while done < samples and tries < 40 * samples:
            tries += 1
            S = build(S0, rng, same_point=(tries % 4 == 0))
            if S is None:
                continue
            assert S.Rrank == 3 * m + S.V.dim
            bad, active, spans = S.check_classes()
            assert bad == 0 and spans, (label, bad, spans)
            assert all(x[0] for x in S.colour_span())
            for (a, b, c), z, gb, both, ub, delta, holds, slack in S.quotient_inequality():
                assert holds and both, (label, a, b, c)
            assert all(x[1] and x[2] for x in S.quotient_inequality_omega())
            assert all(d <= e for direct, d, e in S.point_direct() if direct)
            vp, bp, vl, bl = S.left_substitution()
            assert max(vp) <= bp and max(vl) <= bl
            n2, worst = S.alternation()
            assert worst <= 1
            done += 1
            act += active
            if active and not shown:
                shown = True
                report(label + " with two packets (first sample with active Omega products)", S)
        total_active += act
        print(f"{label}: {done} spans with two packets checked ({tries} tries),"
              f" active Omega products in total: {act}")
    assert total_active > 0
    print("run 2: all assertions hold")


if __name__ == "__main__":
    main(int(sys.argv[1]) if len(sys.argv) > 1 else 40)
