"""Hang point H1: the price-one forms in full width m = 14 (n_0 = 4).

For each price-one orbit of the degree-one rank-one type we take the full
local model (all four constants, two of them free when r = 2), so that
W = X has dimension 14.  We compute the unique extra output direction c
(mod L_0 = [A] x T) with price(L_0 + c) = 0 and report: dim W, input
fixpoint, price(L_0), price(L_0 + c), dim L_0, rank of c as a 3 x 14 matrix
(minimum over the class c + L_0 is not attempted; we report the rank of the
canonical representative and of c restricted to the moving coordinates).
"""

import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from gf2 import nullspace, echelon, reduce_vec, rank, basis
from modell import det3, apply, tau
from grad1 import build

# orbit representatives (g, z, constant columns) of the three price-one orbits
PRICE_ONE = [(1, 2, [2, 40]), (1, 2, [2, 44]), (1, 2, [2, 4, 24])]


def extra_direction(M, W):
    d = M.d
    k = len(W)
    rows = []
    for H in M.hull:
        for b in range(3):
            row = 0
            for a in range(3):
                for i in range(k):
                    if det3(1 << a, 1 << b, apply(H, W[i])):
                        row |= 1 << (a * k + i)
            rows.append(row)
    L0 = basis(rows)
    ys = nullspace(rows, 3 * k)
    PY = echelon(M.products(W, only_dependent=True))
    res = []
    for y in ys:
        t = 0
        for a in range(3):
            for i in range(k):
                if y >> (a * k + i) & 1:
                    t ^= tau(1 << a, W[i], d)
        res.append(reduce_vec(t, PY))
    # kernel of y -> res (as combination of ys)
    # build matrix columns res[j]; find combos with zero residue
    trans = {}
    for j, r in enumerate(res):
        b = 0
        while r:
            if r & 1:
                trans[b] = trans.get(b, 0) | (1 << j)
            r >>= 1
            b += 1
    kerc = nullspace(list(trans.values()), len(ys))
    Hk = []
    for z in kerc:
        y = 0
        for j in range(len(ys)):
            if z >> j & 1:
                y ^= ys[j]
        Hk.append(y)
    # c: covectors vanishing on Hk, modulo L0  (dimension must be dim L0 + 1)
    cands = nullspace(Hk, 3 * k)
    pv = echelon(L0)
    extra = [v for v in cands if reduce_vec(v, pv)]
    full = basis(L0 + extra)
    assert len(full) == len(L0) + 1, (len(full), len(L0))
    c = reduce_vec(extra[0], pv)
    return L0, c


def main():
    for g, z, Sb in PRICE_ONE:
        cols = list(Sb) + [0] * (4 - len(Sb))
        M, rel, d = build(g, z, cols)
        W = nullspace(rel, d)
        k = len(W)
        Wf, seq = M.input_fixpoint(W)
        p0 = M.price(W)
        L0, c = extra_direction(M, W)
        cf = lambda a, w, c=c, W=W: (c >> (a.bit_length() - 1) * k + W.index(w)) & 1
        p1 = M.price(W, extra_outputs=[cf])
        # c as 3 x k matrix in the W basis
        mat = [(c >> (a * k)) & ((1 << k) - 1) for a in range(3)]
        print("orbit", (g, z, Sb), "dim W", k, "input", seq, "price(L0)", p0,
              "dim L0", len(L0), "price(L0+c)", p1, "rank c", rank(mat),
              "k_H", kH(M, W)[0])


def kH(M, W):
    """Rank over GF(2^8) of the stacked transporter rows H(s) restricted to W at
    s = x.  This is a lower bound for k_H; when it equals dim W it is k_H."""
    from injektiv import gmul, gpow, rank_gf256
    s = 0b10
    rows = []
    for H in M.trans:
        for b in range(3):
            row = []
            for w in W:
                val = 0
                for poly, idx in H:
                    if apply(M.hull[idx], w) >> b & 1:
                        e = 0
                        while poly >> e:
                            if poly >> e & 1:
                                val ^= gpow(s, e)
                            e += 1
                row.append(val)
            rows.append(row)
    return rank_gf256(rows), len(rows)


if __name__ == "__main__":
    main()

