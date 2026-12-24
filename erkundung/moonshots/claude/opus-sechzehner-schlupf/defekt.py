"""Affine defects in one colour (report, section 4).

A defect of colour c is a family (w_P)_P, w_P in G_{P,c}, with sum_P P (x) w_P = 0.  By Lemma H
(Fable, a10-a12/fable-beweisarchitektur.md section 4) w_P = x(P) + x0 with x linear.  Under S2,
x is injective and the spaces G_{P,c} meet pairwise in 0; in a smallest counterexample (all widths
below m have rank >= 5j) there is no linear defect (x0 = 0).

Part 1: the three types of a single defect (Lin, Aff3, Aff4) and the value r' - w' of the
         configuration G'_P = <w_P> (r' = dim sum P (x) G'_P, w' = dim sum G'_P).
Part 2: all two-dimensional defect spaces.  Two defects a, b are given by eight generator vectors
         x_a(e_1..e_3), x0_a, x_b(e_1..e_3), x0_b; a configuration is a subspace K of F_2^8 of
         relations among them (all 417199 subspaces).  Conditions: for a, b and a + b the linear
         part is injective and the translation is nonzero; G'_P = <a(P), b(P)> meet pairwise in 0.
         Output: the minimum of r' - w' and the distribution.
"""
import os
import sys
from itertools import combinations

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from gf2 import rank, echelon, reduce, tensor, POINTS


def apply(xs, x0, P):
    v = x0
    for i in range(3):
        if (P >> i) & 1:
            v ^= xs[i]
    return v


def config_value(G, w):
    """r' - w' for point spaces G[P] (lists of vectors in F_2^w)."""
    T = [tensor(P, y, w) for P in POINTS for y in G[P]]
    W = [y for P in POINTS for y in G[P]]
    zeta = sum(rank(G[P]) for P in POINTS)
    r = rank(T)
    return r, rank(W), zeta - r


def part1():
    print("Part 1: single defects (x injective)")
    e = [1, 2, 4, 8]
    types = {"Lin": (e[:3], 0), "Aff3": (e[:3], 1), "Aff4": (e[:3], 8)}
    ok = True
    for name, (xs, x0) in types.items():
        G = {P: ([apply(xs, x0, P)] if apply(xs, x0, P) else []) for P in POINTS}
        r, w, ed = config_value(G, 4)
        nz = sum(1 for P in POINTS if G[P])
        print("   %-4s: %d nonzero values, span %d, r' = %d, e' = %d, r' - w' = %d" % (name, nz, w, r, ed, r - w))
        ok &= ed == 1
    # every affine family with injective x is of one of the three types (up to GL(4)):
    seen = set()
    for x1 in range(1, 16):
        for x2 in range(1, 16):
            for x3 in range(1, 16):
                if rank([x1, x2, x3]) < 3:
                    continue
                for x0 in range(16):
                    G = {P: ([apply([x1, x2, x3], x0, P)] if apply([x1, x2, x3], x0, P) else []) for P in POINTS}
                    seen.add(config_value(G, 4))
    print("   all injective affine families in F_2^4: (r', w', e') in", sorted(seen))
    return ok


def subspaces(n):
    """All subspaces of F_2^n as pivot dictionaries (reduced echelon form, pivot = highest bit)."""
    for k in range(n + 1):
        for pivs in combinations(range(n), k):
            frees = []
            for i, p in enumerate(pivs):
                frees.append([b for b in range(p) if b not in pivs])
            total = sum(len(f) for f in frees)
            for mask in range(1 << total):
                rows = {}
                pos = 0
                for p, f in zip(pivs, frees):
                    v = 1 << p
                    for b in f:
                        if (mask >> pos) & 1:
                            v |= 1 << b
                        pos += 1
                    rows[p] = v
                yield rows


def part2():
    print("Part 2: two-dimensional defect spaces")
    gens = [1 << i for i in range(8)]
    count = 0
    admissible = 0
    dist = {}
    best = None
    for K in subspaces(8):
        count += 1
        q = [reduce(g, K) for g in gens]
        xa, x0a, xb, x0b = q[0:3], q[3], q[4:7], q[7]
        xc = [xa[i] ^ xb[i] for i in range(3)]
        x0c = x0a ^ x0b
        if x0a == 0 or x0b == 0 or x0c == 0:
            continue
        if rank(xa) < 3 or rank(xb) < 3 or rank(xc) < 3:
            continue
        G = {}
        for P in POINTS:
            G[P] = [v for v in (apply(xa, x0a, P), apply(xb, x0b, P)) if v]
        bad = False
        piv = {P: echelon(G[P]) for P in POINTS}
        for P in POINTS:
            for Q in POINTS:
                if P < Q and G[P] and G[Q] and rank(G[P] + G[Q]) < len(piv[P]) + len(piv[Q]):
                    bad = True
                    break
            if bad:
                break
        if bad:
            continue
        admissible += 1
        r, w, ed = config_value(G, 8)
        key = (r - w, ed)
        dist[key] = dist.get(key, 0) + 1
        if best is None or r - w < best[0]:
            best = (r - w, r, w, ed)
    print("   subspaces of F_2^8: %d, admissible configurations: %d" % (count, admissible))
    print("   (r' - w', e') distribution:", sorted(dist.items()))
    print("   minimum r' - w' = %d (r' = %d, w' = %d, e' = %d)" % best)
    return count == 417199 and best[0] >= 3, best[0]


def main():
    ok1 = part1()
    ok2, mn = part2()
    print("all checks passed" if ok1 and ok2 else "CHECK FAILED")
    return 0 if ok1 and ok2 else 1


if __name__ == "__main__":
    sys.exit(main())
