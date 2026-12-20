"""Enumeration for the "constant part" (report, section 5).

Setting: D is a five-dimensional binary space of maps X -> F2^3 with joint
kernel zero, X = F2^12, so X embeds into F2^3 (x) Lambda, Lambda = D^*, with a
three-dimensional space RR of relations R = (R_1, R_2, R_3) in D^3,
sum_i (R_i x)_i = 0.  For a point P put rank_P = dim { P^T R : R in RR } and
N_P = { R in RR : P^T R = 0 }.  A vector P (x) lambda lies in X iff lambda is
annihilated by all P^T R, so   w_P <= 5 - rank_P = 2 + dim N_P.

The map  RR (x) F2^3 -> D, R (x) P -> P^T R,  has a kernel WW of dimension
4 + l, where l = dim { lambda : F2^3 (x) lambda lies in X }.  RR is determined
by WW up to the choice of coordinates, and
    N_P = { R : R (x) P in WW }.
The script runs through all subspaces WW of F2^9 of dimension 4, 5, 6, 7 in
which no R (x) F2^3 is contained (R != 0 is a nonzero map) and lists the
distribution of sum_P dim N_P.  The Y part needs sum_P w_P >= 21, hence
sum_P dim N_P >= 7.  With the bounds w_P <= 4 and <= 11 on every line it also
counts the subspaces that remain possible.
"""
import itertools
import sys
import time
from collections import Counter

LINES = [tuple(sorted((a, b, a ^ b))) for a in range(1, 8)
         for b in range(a + 1, 8) if a ^ b > b]


def spaces(n, k):
    """All k-dimensional subspaces of F2^n by reduced row echelon bases."""
    for piv in itertools.combinations(range(n), k):
        q = set(piv)
        opts = []
        for p in piv:
            lo = [j for j in range(p) if j not in q]
            opts.append([(1 << p) | sum(((m >> i) & 1) << kk for i, kk in enumerate(lo))
                         for m in range(1 << len(lo))])
        yield from itertools.product(*opts)


def span(rows):
    out = [0]
    for b in rows:
        out += [b ^ s for s in out]
    return out


RANK_ONE = {}
for R in range(1, 8):
    for P in range(1, 8):
        v = 0
        for j in range(3):
            for p in range(3):
                if R >> j & 1 and P >> p & 1:
                    v |= 1 << (3 * j + p)
        RANK_ONE[v] = (R, P)


def feasible(cap):
    for w in itertools.product(*[range(max(0, c - 3), c + 1) for c in cap]):
        if sum(w) >= 21 and all(w[a - 1] + w[b - 1] + w[c - 1] <= 11 for a, b, c in LINES):
            return True
    return False


def main():
    good = True
    for k in (4, 5, 6, 7):
        start = time.time()
        hist, possible, total = Counter(), 0, 0
        for rows in spaces(9, k):
            S = set(span(rows))
            by_p, by_r = Counter(), Counter()
            for v, (R, P) in RANK_ONE.items():
                if v in S:
                    by_p[P] += 1
                    by_r[R] += 1
            if any(c == 7 for c in by_r.values()):
                continue
            total += 1
            dn = [(by_p[P] + 1).bit_length() - 1 for P in range(1, 8)]
            hist[sum(dn)] += 1
            if sum(dn) >= 7:
                cap = [min(4, 2 + d) for d in dn]
                if sum(cap) >= 21 and feasible(cap):
                    possible += 1
        print(f"dim WW={k} (l={k - 4}): admissible subspaces={total} "
              f"sum dim N_P: {sorted(hist.items())} possible={possible} "
              f"({time.time() - start:.0f} s)", flush=True)
        if k == 4:
            good &= max(hist) == 6 and possible == 0
    print("all checks passed" if good else "CHECK FAILED")
    sys.exit(0 if good else 1)


if __name__ == "__main__":
    main()
