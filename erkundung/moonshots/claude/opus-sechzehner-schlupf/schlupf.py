"""Slack invariants of binary product sets (report, sections 2 and 3).

For an independent set of rank-one products A_t (x) B_t whose span R contains all tau_N
(every set that contains a scheme), we compute
  |Omega|, dim V, dim D_c, dim V0, |Y_c|, sigma_1, sigma_2, sigma_3, theta, g, e0
and check the identities of section 2:
  (I1) theta = (sigma_1 + sigma_2 - sigma_3) / 2,
  (I2) |Omega| = m + k + theta + sigma_3  with k = 5m - r,
  (I3) sigma_2 = theta + g - e0 with e0 = dim V0 - (dim V - g) >= 0, hence sigma_2 <= theta + g,
  (I4) sigma_1 >= theta - g + sigma_3.
Test material: the eight catalogue schemes and padded spans (scheme plus one or two further
rank-one products).  For padded spans with theta = g = 0 the pair basis of section 3 is built and
checked: it spans the same space, is independent and has sigma = 0 (it is tight).
"""
import os
import random
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from gf2 import (BINARY, HK, COLOURS, rank, echelon, reduce, tensor, load, left_value, right_value,
                 product_vector, brent_ok, gmul, grank)


def invariants(m, prods, rng):
    r = len(prods)
    L = [[left_value(A, c) for c in COLOURS] for (A, B) in prods]
    R = [[right_value(B, c, m) for c in COLOURS] for (A, B) in prods]
    omega = [t for t in range(r) if all(L[t])]
    Y = [[t for t in range(r) if L[t][c] == 0] for c in range(3)]
    z = [sum(tensor(L[t][c], R[t][c], m) << (c * 3 * m) for c in range(3)) for t in range(r)]
    dV = rank(z)
    D = [[tensor(L[t][c], R[t][c], m) for t in range(r)] for c in range(3)]
    dD = [rank(d) for d in D]
    dV0 = rank(D[0] + D[1] + D[2])
    s1 = len(omega) - (3 * m - dV0)
    s2 = sum(dD) - dV0
    s3 = sum(dV - dD[c] - len(Y[c]) for c in range(3))
    theta = sum(dD) - dV
    # generic evaluation z -> sum_c lambda_c(u) z_c over GF(2^16), best of three random directions
    best = 0
    for _ in range(3):
        u0, u1 = rng.randrange(1, 65536), rng.randrange(1, 65536)
        s = u0 ^ u1
        lam = [gmul(u0, s), gmul(u1, s), gmul(u0, u1)]
        rows = []
        for t in range(r):
            row = [0] * (3 * m)
            for c in range(3):
                T = D[c][t]
                for b in range(3 * m):
                    if (T >> b) & 1:
                        row[b] ^= lam[c]
            rows.append(row)
        best = max(best, grank(rows))
    g = dV - best
    e0 = dV0 - best
    return dict(m=m, r=r, omega=omega, L=L, R=R, Y=Y, dV=dV, dD=dD, dV0=dV0, s1=s1, s2=s2, s3=s3,
                theta=theta, g=g, e0=e0)


def check(inv, label):
    m, r = inv["m"], inv["r"]
    k = 5 * m - r
    s1, s2, s3, th, g, e0 = inv["s1"], inv["s2"], inv["s3"], inv["theta"], inv["g"], inv["e0"]
    ok = inv["dV"] == r - 3 * m
    ok &= 2 * th == s1 + s2 - s3
    ok &= len(inv["omega"]) == m + k + th + s3
    ok &= s2 == th + g - e0 and e0 >= 0 and s2 <= th + g
    ok &= s1 >= th - g + s3
    ok &= min(s1, s2, s3, th, g) >= 0
    print("   %-34s m=%2d r=%2d |Omega|=%2d dim D=%s dim V0=%2d sigma=(%d,%d,%d) theta=%d g=%d e0=%d  %s"
          % (label, m, r, len(inv["omega"]), inv["dD"], inv["dV0"], s1, s2, s3, th, g, e0, "ok" if ok else "FAIL"))
    return ok


def random_rank_one(m, rng, kind):
    """kind 'any': random nonzero A, B; kind 'Y': A of rank one."""
    while True:
        A = [[rng.randrange(2) for _ in range(2)] for _ in range(3)]
        if kind == "Y":
            P = [rng.randrange(2) for _ in range(3)]
            a = [rng.randrange(2) for _ in range(2)]
            A = [[P[i] & a[j] for j in range(2)] for i in range(3)]
        B = [[rng.randrange(2) for _ in range(m)] for _ in range(2)]
        if any(map(any, A)) and any(map(any, B)):
            return (A, B)


def pair_products(P, y, c, m):
    """The two Y-products with path vector P (x) y in channel c only."""
    out = []
    Pv = [(P >> i) & 1 for i in range(3)]
    for cp in range(3):
        if cp == c:
            continue
        cpp = 3 - c - cp
        a = {0: (0, 1), 1: (1, 0), 2: (1, 1)}[cp]          # a . v_cp = 0
        A = [[Pv[i] & a[j] for j in range(2)] for i in range(3)]
        ybits = [(y >> j) & 1 for j in range(m)]
        zero = [0] * m
        for b0 in (zero, ybits):
            for b1 in (zero, ybits):
                B = [b0, b1]
                if right_value(B, COLOURS[c], m) == y and right_value(B, COLOURS[cpp], m) == 0:
                    out.append((A, B))
                    break
            else:
                continue
            break
    assert len(out) == 2
    return out


def pair_basis(inv, prods):
    """Section 3: pure bases of the D_c, two products per pure tensor, Omega places completing E/V0."""
    m, L, R = inv["m"], inv["L"], inv["R"]
    new = []
    for c in range(3):
        piv = {}
        for t in range(len(prods)):
            T = tensor(L[t][c], R[t][c], m)
            if T and reduce(T, piv):
                piv = echelon(list(piv.values()) + [T])
                new += pair_products(L[t][c], R[t][c], c, m)
    V0 = echelon([tensor(L[t][c], R[t][c], m) for t in range(len(prods)) for c in range(3)])
    cur = dict(V0)
    for t in inv["omega"]:
        cl = tensor(L[t][0], R[t][1], m)
        if reduce(cl, cur):
            cur = echelon(list(cur.values()) + [cl])
            new.append(prods[t])
    return new


def main():
    rng = random.Random(20261224)
    good = True
    print("catalogue schemes")
    for name in BINARY + HK:
        m, P3 = load(name)
        good &= brent_ok(m, P3)
        prods = [(A, B) for (A, B, C) in P3]
        good &= check(invariants(m, prods, rng), name)
    print("padded spans")
    stats = {}
    for name in HK + BINARY[:1]:
        m, P3 = load(name)
        base = [(A, B) for (A, B, C) in P3]
        for kind in ("pure", "Y", "any", "any2"):
            for rep in range(3):
                prods = list(base)
                vecs = [product_vector(A, B, m) for (A, B) in prods]
                want = 2 if kind == "any2" else 1
                while len(prods) < len(base) + want:
                    if kind == "pure":
                        c = rng.randrange(3)
                        cand = pair_products(rng.randrange(1, 8), rng.randrange(1, 1 << m), c, m)[rng.randrange(2)]
                    else:
                        cand = random_rank_one(m, rng, "Y" if kind == "Y" else "any")
                    v = product_vector(cand[0], cand[1], m)
                    if rank(vecs + [v]) == len(vecs) + 1:
                        prods.append(cand)
                        vecs.append(v)
                inv = invariants(m, prods, rng)
                good &= check(inv, "%s +%s #%d" % (name[:12], kind, rep))
                key = (inv["theta"], inv["g"])
                stats[key] = stats.get(key, 0) + 1
                if inv["theta"] == 0 and inv["g"] == 0:
                    pb = pair_basis(inv, prods)
                    pv = [product_vector(A, B, m) for (A, B) in pb]
                    same = len(pb) == len(prods) and rank(pv) == len(pb) and rank(pv + vecs) == len(pb)
                    inv2 = invariants(m, pb, rng)
                    tight = (inv2["s1"], inv2["s2"], inv2["s3"]) == (0, 0, 0)
                    print("      pair basis: %d products, same span %s, sigma=(%d,%d,%d), |Omega|=%d = 6m - r: %s"
                          % (len(pb), same, inv2["s1"], inv2["s2"], inv2["s3"], len(inv2["omega"]),
                             len(inv2["omega"]) == 6 * m - len(pb)))
                    good &= same and tight
    print("padded spans by (theta, g):", sorted(stats.items()))
    print("all checks passed" if good else "CHECK FAILED")
    return 0 if good else 1


if __name__ == "__main__":
    sys.exit(main())
