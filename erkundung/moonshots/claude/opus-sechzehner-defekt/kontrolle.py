"""Positive control of the universal model (report, section 8).

For the four known binary schemes of length 5m - 1 (two 79s, the 84, the 89; tight, point-direct,
b = 2) the program reads the rank-two places, their frames and their real right values, computes
the real local kernels and builds the universal model of modell.py from frames and kernels alone.
Printed for each scheme: the real m and the universal dimension, whether every dependency of the
right values is local (then both agree), the colour profiles (r, w, e), b, (T1), (T2), (T3), the
local (T2) test of the search (local independence of [L_t] (x) rho_a(t)), and the largest left side
of Lemma S over the subspaces tested by the search.  A filter of the search that rejected one of
these schemes (beyond the profile, which differs) would be wrong.
"""
import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from modell import Model, rank, nullspace, lambda_space, local_places
from lokal import local_independent
from pruefung import s1_subspaces

HERE = os.path.dirname(os.path.abspath(__file__))
SCHEMES = os.path.normpath(os.path.join(HERE, "..", "..", "..", "steigung-fuenf", "pappus"))
NAMES = ["3x2x16-r79-gf2.json", "3x2x16-r79-gf2-codex.json", "3x2x17-r84-gf2.json", "3x2x18-r89-gf2.json"]
COLOURS = [(1, 0), (0, 1), (1, 1)]


def load(name):
    with open(os.path.join(SCHEMES, name)) as fh:
        d = json.load(fh)
    conv = lambda M: [[int(x) & 1 for x in row] for row in M]
    return d["m"], [(conv(p["u"]), conv(p["v"]), conv(p["w"])) for p in d["products"]]


def left(A, c):
    return sum((((A[i][0] & c[0]) ^ (A[i][1] & c[1])) << i) for i in range(3))


def right(B, c, m):
    return sum((((B[0][j] & c[1]) ^ (B[1][j] & c[0])) << j) for j in range(m))


def brent_ok(m, prods):
    for i in range(3):
        for a in range(2):
            for b in range(2):
                for j in range(m):
                    acc = [0, 0, 0]
                    for (A, B, C) in prods:
                        if A[i][a] and B[b][j]:
                            for ii in range(3):
                                acc[ii] ^= sum(C[ii][jj] << jj for jj in range(m))
                    if acc != [((1 << j) if (a == b and ii == i) else 0) for ii in range(3)]:
                        return False
    return True


def analyse(name):
    m, prods = load(name)
    ok = brent_ok(m, prods)
    omega = []
    for (A, B, C) in prods:
        ls = [left(A, c) for c in COLOURS]
        if all(ls):
            omega.append((tuple(ls), [right(B, c, m) for c in COLOURS]))
    frames = [f for f, _ in omega]
    vals = [v for _, v in omega]
    loc = local_places(frames)
    K = {}
    for (a, P), pl in loc.items():
        # real local kernel: dependencies among rho_a(t), t at (P, a)
        rows = []
        for j in range(m):
            rows.append(sum(1 << i for i, t in enumerate(pl) if (vals[t][a] >> j) & 1))
        ker = nullspace(rows, len(pl))
        K[(a, P)] = [sum(1 << pl[i] for i in range(len(pl)) if (k >> i) & 1) for k in ker]
    mod = Model(frames, K)
    real_dim = rank([v for vv in vals for v in vv])
    lam = lambda_space(frames, K)
    profiles = [mod.colour_profile(a) for a in range(3)]
    rv, rs, r2 = mod.t1_t2()
    loc_ok = all(local_independent(frames, a, P, pl, K[(a, P)]) for (a, P), pl in loc.items())
    worst = None
    for U, tag in s1_subspaces(mod, lam):
        lhs, j = mod.s1_lhs(U)
        slack = 2 * j - 1 - lhs
        if worst is None or slack < worst[0]:
            worst = (slack, tag, j, lhs)
    print("%s: Brent %s, |Omega| = %d, m = %d, universal dimension %d, real span %d"
          % (name, ok, len(frames), m, mod.m, real_dim))
    print("   b = %d, profiles (r, w, e) = %s" % (len(lam), [p[:3] for p in profiles]))
    print("   rank V_0 = %d (2m - 1 = %d), sum of colour ranks %d, V_0 + classes %d (3m = %d), R injective %s"
          % (rv, 2 * m - 1, rs, r2, 3 * m, mod.injective()))
    print("   local (T2) test at every point and colour: %s; local kernels exact: %s"
          % (loc_ok, mod.local_kernels_exact()))
    print("   Lemma S over %d tested subspaces: smallest slack 2j - 1 - lhs = %d (%s, j = %d)"
          % (len(s1_subspaces(mod, lam)), worst[0], worst[1], worst[2]))
    good = (ok and mod.m == m == real_dim and rv == 2 * m - 1 and rs == rv and r2 == 3 * m
            and mod.injective() and loc_ok and mod.local_kernels_exact() and worst[0] >= 0)
    return good


def main():
    good = True
    for name in NAMES:
        good &= analyse(name)
    print("all checks passed" if good else "CHECK FAILED")
    return 0 if good else 1


if __name__ == "__main__":
    sys.exit(main())
