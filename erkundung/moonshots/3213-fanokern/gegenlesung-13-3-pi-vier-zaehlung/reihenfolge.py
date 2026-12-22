"""Colour order: recompute every class and t-pattern in all six colour orders.

Capacity, key count and cross channels must not depend on the order (S3 acts on
colours together with (p, q) and (a, b)).  Also: closed one-relation formula of
K14 2.1 against the DP family for t = 1, d = 0.
"""
import itertools
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import schluessel as S  # noqa: E402
import lokal  # noqa: E402
from f2 import POINTS  # noqa: E402


def stats(colspec, tpat, pc):
    r, _ = S.run_pattern(colspec, tpat, pc, with_normal=False)
    return (r["models"], r["maxkeys"], r["maxcap"], r["keys8"], r["cap8"], r["cross"], r["cross_outer"])


def one_relation_formula(pc):
    """K14 2.1: models (I, R, L) for t = 1, beta = w; returned as (labelmask, n)."""
    P1, P2 = lokal.PKG[pc]
    loc = lokal.local_set(pc)
    out = set()
    for I in (1, 2, 3):
        n = {1: (0, 1), 2: (1, 0), 3: (1, 1)}[I]     # n is orthogonal to the kernel label I
        out.add((loc, n))                            # |S| >= 3: no foreign point
        marked = {P for i, P in ((0, P1), (1, P2)) if (I >> i) & 1}
        for U, V in itertools.combinations(POINTS, 2):
            if not marked <= {U, V}:
                continue
            R = U ^ V
            m = loc
            for l in (1, 2, 3):
                ok = all(((l >> i) & 1) == ((I >> i) & 1) for i, P in ((0, P1), (1, P2)) if P != R)
                if ok:
                    m |= 1 << ((R - 1) * 4 + l)
            out.add((m, n))
    return out


def main():
    bad = 0
    n = 0
    for cls in S.TABLE:
        cs = [(b, w) for (b, w, _) in S.TABLE[cls]]
        for tp in S.patterns(cls):
            for pc in ("diff", "same"):
                ref = stats(cs, tp, pc)
                for perm in itertools.permutations(range(3)):
                    if perm == (0, 1, 2):
                        continue
                    got = stats([cs[i] for i in perm], tuple(tp[i] for i in perm), pc)
                    n += 1
                    if got != ref:
                        bad += 1
                        print("ORDER MISMATCH", cls, tp, pc, perm, ref, got)
    print("colour orders compared:", n, "mismatches:", bad)
    for pc in ("diff", "same"):
        dp = set(S.fam(0, 1, pc))
        fo = one_relation_formula(pc)
        print("one relation", pc, "DP", len(dp), "formula", len(fo), "equal", dp == fo)


if __name__ == "__main__":
    main()
