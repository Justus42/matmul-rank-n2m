#!/usr/bin/env python3
"""opus-c12-nr7-a1, block 4: machine check of the elementary algebra in the closing of A1.

(1) The map (m0, m1, m2) -> q = X0 m0 + X1 m1 + X2 m2, m_i in <X0, X1>_K, has kernel
    K (X1, X0, 0) and image <X0^2, X0X1, X1^2, X0X2, X1X2>.
(2) X1X2 and X1^2 do not lie in X0 P1 (Nr. 8: q in D P1 = X0 P1 forces q = X0 l).
(3) Nr. 7, c != 0: with R = (X, Y, Z, 0), E = X + Y, there is no linear form l'
    over F2(z) with E | R_i (R_i + l') for i = 1, 2, 3.
(4) Nr. 7: c q E' = L E E' with c != 0 gives E | q; consequence: in the
    5-dim space of (1) the subspace E P1 = X0 P1 (E = X0 after normalisation).
Polynomials over F2(z) as dicts {exponent tuple: F}.
"""
import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from itertools import product
from f2z import F, Z, ONE, ZERO, rank

def padd(p, q):
    r = dict(p)
    for k, v in q.items():
        r[k] = r.get(k, ZERO) + v
        if r[k].is0(): del r[k]
    return r
def pmul(p, q):
    r = {}
    for k1, v1 in p.items():
        for k2, v2 in q.items():
            k = tuple(x + y for x, y in zip(k1, k2))
            r[k] = r.get(k, ZERO) + v1 * v2
            if r[k].is0(): del r[k]
    return r
X = [{(1, 0, 0): ONE}, {(0, 1, 0): ONE}, {(0, 0, 1): ONE}]
MON2 = [(2,0,0),(1,1,0),(1,0,1),(0,2,0),(0,1,1),(0,0,2)]
def vec2(p): return [p.get(m, ZERO) for m in MON2]

# (1) six generators m = X_k e_i (k in {0,1}, i in {0,1,2})
cols, names = [], []
for i in range(3):
    for k in (0, 1):
        cols.append(vec2(pmul(X[i], X[k]))); names.append(f"X{k} e{i}")
rk = rank(cols)
print(f"(1) rank of (m) -> q on the 6 generators: {rk} (expected 5)")
img = rank(cols + [vec2(pmul(X[2], X[2]))])
print(f"    X2^2 outside the image: {img == 6}")
ker_vec = padd(pmul(X[0], X[1]), pmul(X[1], X[0]))
print(f"    X0*X1 + X1*X0 = 0 (kernel (X1, X0, 0)): {ker_vec == {}}")

# (2)
X0P1 = [vec2(pmul(X[0], X[i])) for i in range(3)]
for nm, q in (("X1X2", pmul(X[1], X[2])), ("X1^2", pmul(X[1], X[1]))):
    print(f"(2) {nm} in X0 P1: {rank(X0P1 + [vec2(q)]) == 3}")

# (3) restrict to the line E = X + Y = 0: points (u, u, w); l' = (x, y, w') generic.
#     R_i (R_i + l') restricted must vanish identically; the conditions are linear in (x, y, w').
#     Restricted forms in (u, w): X -> u, Y -> u, Z -> w;  l' -> (x+y) u + w' w.
#     R_i(R_i + l') = R_i^2 + R_i l'; coefficients of u^2, uw, w^2 as affine equations.
eqs = []
for Ri in ((1, 0), (1, 0), (0, 1)):       # restricted (coeff u, coeff w) of X, Y, Z
    # R_i^2: (Ri_u u + Ri_w w)^2 = Ri_u u^2 + Ri_w w^2 (binary)
    # R_i l' = (Ri_u u + Ri_w w)((x+y) u + w' w)
    # unknown vector (A = x+y, B = w'); equations: coeff = 0
    # u^2: Ri_u + Ri_u*A ; uw: Ri_u*B + Ri_w*A ; w^2: Ri_w + Ri_w*B
    eqs.append(((Ri[0], 0), Ri[0]))      # Ri_u*A = Ri_u
    eqs.append(((Ri[1], Ri[0]), 0))      # Ri_w*A + Ri_u*B = 0
    eqs.append(((0, Ri[1]), Ri[1]))      # Ri_w*B = Ri_w
M = [[F(a), F(b)] for (a, b), c in eqs]
Maug = [[F(a), F(b), F(c)] for (a, b), c in eqs]
print(f"(3) system for (x+y, w'): rank {rank(M)}, augmented rank {rank(Maug)} -> "
      f"{'inconsistent, c != 0' if rank(Maug) > rank(M) else 'CONSISTENT'}")

# (4) the q in the 5-dim image that are divisible by X0
sub = rank(X0P1)
both = rank(X0P1 + cols)
print(f"(4) dim X0 P1 = {sub}, dim(X0 P1 + image) = {both}; X0 P1 is inside the image: {both == 5}")
