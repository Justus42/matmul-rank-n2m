"""Symmetric alternative of j = 1 with a kernel line (Astra section 3, Dot section 3).

Three independent binary G_1, G_2, G_3 in T with Z(x) = (G_1 x, G_2 x, G_3 x)
symmetric.  Their span meets M_s in the plane b(s)^perp, b primitive of
degree <= 2.  Local model on the Z-coordinates (Sym_3, 6 bits:
z11, z22, z33, z12, z13, z23); transporters H_k = sum_i (b(s) x e_k)_i G_i.
Input fixpoint from the full Sym_3; the true image of X lies in it, and the
G_i must stay linearly independent on it.  Own implementation.
"""

import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from collections import Counter
from modell import Model, apply
from gf2 import rank
from paare import pgcd

# column maps: bit -> image in A for each G_i
G1 = [1, 0, 0, 2, 4, 0]
G2 = [0, 2, 0, 1, 0, 4]
G3 = [0, 0, 4, 0, 1, 2]
HULL = [G1, G2, G3]


def coord_polys(b):
    """b = (b0, b1, b2) coefficient vectors in A; returns the three coordinate
    polynomials as bit masks."""
    return [sum(((b[e] >> k) & 1) << e for e in range(3)) for k in range(3)]


def polymul(a, c):
    r = 0
    while c:
        if c & 1:
            r ^= a
        c >>= 1
        a <<= 1
    return r


def cross_poly(beta, k):
    """(beta x e_k) as three polynomials."""
    e = [0, 0, 0]
    e[k] = 1
    b1, b2, b3 = beta
    e1, e2, e3 = e
    return [polymul(b2, e3) ^ polymul(b3, e2), polymul(b3, e1) ^ polymul(b1, e3),
            polymul(b1, e2) ^ polymul(b2, e1)]


def primitive_normals():
    out = []
    for b0 in range(8):
        for b1 in range(8):
            for b2 in range(8):
                beta = coord_polys((b0, b1, b2))
                if not any(beta):
                    continue
                g = 0
                for p in beta:
                    g = pgcd(g, p) if g else p
                if g == 1:
                    out.append((b0, b1, b2))
    return out


def test(b):
    beta = coord_polys(b)
    trans = []
    for k in range(3):
        c = cross_poly(beta, k)
        T = [(c[i], i) for i in range(3) if c[i]]
        if T:
            trans.append(T)
    M = Model(6, HULL, trans)
    Wf, seq = M.input_fixpoint([1 << i for i in range(6)])
    # independence of G_1, G_2, G_3 on the fixpoint
    rows = []
    for G in HULL:
        v = 0
        for j, w in enumerate(Wf):
            v |= apply(G, w) << (3 * j)
        rows.append(v)
    indep = rank(rows) == 3
    return len(Wf), seq, indep


def main():
    N = primitive_normals()
    H = Counter()
    for b in N:
        dimf, seq, indep = test(b)
        H[(tuple(seq), indep)] += 1
    print("primitive normals", len(N))
    for k in sorted(H):
        print(k, H[k])
    print("survivors (G_i independent on the fixpoint):", sum(v for (s, i), v in H.items() if i))


if __name__ == "__main__":
    main()
