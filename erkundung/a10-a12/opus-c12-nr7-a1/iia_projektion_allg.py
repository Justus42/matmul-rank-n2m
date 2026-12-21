#!/usr/bin/env python3
"""opus-c12-nr7-a1, block 6: projection test (L, r) for every binary right form
r = sum_{j<=3} c_j . T_j + c5 . T5   (c_j, c5 in F2^3), all three IIa models.

Omega: every admissible product (all 42 frames, h = (h1,h2,h3) in F2^3, T5(Q) from
the T5 normalisation with g = j0(Q) = E'(A) h1, r4.T5(Q) = sum s_j(A) h_j, and
U_F = kappa E(a) j0 with kappa = 1+z: on supp(U) E(A) j0(Q) = s t, elsewhere U_F = 0).
  r(Q) = sum_j h_j c_j(A) + c5 . T5(Q).
Y (conservative; a point counts as support unless r provably vanishes there):
  w_P = (c1.P, c2.P, c3.P, c5.P).  At P not in {P0, Q1, X1, X2}: r = 0 on Y_P if w_P in K R'(P)
  (T_j, T5 map the rows at good pairs into F2 P, and h_t is orthogonal to R'(P)).
  At the exceptions X1, X2: w_P in K R'(P) + K e1 suffices (j0 = E'(a) h1 = 0 on Y there).
  At Q1 additionally c5 . e2 = 0 is needed (T5 = T_{h4'} + z T4 there).
  At P0 (defect atom; T5 leaves F2 P0 there) r counts as vanishing only if c5 = 0
  and w_P0 in K R'(P0).
The combination (c1, c2, c3, c5) = (s1, s2, s3, r4) is the zero form (T5 relation) and is skipped.
Test: for every nonzero L vanishing on the Y-support of r, the span of all
L(A) (x) r(Q) over admissible Omega products must contain an invertible matrix.
"""
import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import io, contextlib
from itertools import product
with contextlib.redirect_stdout(io.StringIO()):
    import iia_rahmen_h0 as H
from iia_rahmen import lin, at, FORM, FRAMES, t5_values, hprime, comb, pmul, has_invertible, outer, E0, Ep, ev, fname
from f2z import F, Z, ZERO, rank
import iia_normalformen as N

FORMS = N.FORMS
def padd2(x, y): return (x[0] ^ y[0], x[1] ^ y[1])
KAPPA = Z + F(1)

def omega_products(r4, p, s):
    out = []
    for a, b in FRAMES:
        y0 = lin(E0, a, b)
        for h in product((0, 1), repeat=3):
            g = (0, 0); S = (0, 0)
            for j in range(3):
                if h[j]:
                    g = padd2(g, lin(p[j], a, b)); S = padd2(S, lin(s[j], a, b))
            for T in t5_values(a, b, g):
                if comb(r4, T) != S: continue
                ra = at(lin(r4, a, b))
                UF = at(S) * at(S) + Z * at(g) * at(g) + ra * ra * hprime(a, b, T, g)
                if y0 != (0, 0) and g != (0, 0):
                    if pmul(y0, g) != (0, 1, 0): continue
                    if not (UF == KAPPA * at(y0) * at(g)): continue
                else:
                    if not UF.is0(): continue
                out.append((a, b, h, T))
    return out

def Rprime(r4, p, s, P):
    return [F(ev(s[j], P) | (ev(p[j], P) << 1)) for j in range(3)] + [F(ev(r4, P))]

def in_line(w, R):
    if not any(w): return True
    return rank([[F(x) for x in w], R]) == 1

def run(nm, r4, p, s):
    prods = omega_products(r4, p, s)
    Rp = {k: Rprime(r4, p, s, P) for k, P in N.PTS.items()}
    fails, tested = [], 0
    for cs in product(range(8), repeat=4):
        c = [FORMS[x] for x in cs]           # c1, c2, c3, c5 as forms on the outer space
        if not any(any(x) for x in c): continue
        if c == [s[0], s[1], s[2], r4]: continue      # r4.T5 + sum s_j.T_j is the zero form of W* (the T5 relation)
        supp = []
        for k, P in N.PTS.items():
            w = [ev(cj, P) for cj in c]
            if k == "P0":
                van = (not any(c[3])) and in_line(w, Rp[k])
            elif k == "Q1":
                van = c[3][2] == 0 and in_line(w, Rp[k])
            elif k in ("X1", "X2"):
                # exceptions: D_P lies in R'(P)^perp and, since j0 = E'(a) h1 vanishes on Y there, in e1^perp
                van = (not any(w)) or rank([[F(x) for x in w], Rp[k], [F(1), ZERO, ZERO, ZERO]]) == rank([Rp[k], [F(1), ZERO, ZERO, ZERO]])
            else:
                van = in_line(w, Rp[k])
            if not van: supp.append(P)
        Ls = [L for L in FORMS if any(L) and all(ev(L, P) == 0 for P in supp)]
        if not Ls: continue
        mats_by_L = {L: [] for L in Ls}
        for a, b, h, T in prods:
            rv = (0, 0)
            for j in range(3):
                if h[j]: rv = padd2(rv, lin(c[j], a, b))
            rv = padd2(rv, comb(c[3], T))
            if rv == (0, 0): continue
            for L in Ls:
                la = lin(L, a, b)
                if la != (0, 0): mats_by_L[L].append(outer(la, rv))
        for L in Ls:
            tested += 1
            if not has_invertible(mats_by_L[L]):
                fails.append((fname(L), tuple(fname(x) for x in c), [N.fname(P) if False else ''.join(map(str, P)) for P in supp]))
    print(f"{nm} (r4 = {fname(r4)}): {len(prods)} admissible Omega products, {tested} pairs (L, r) tested, "
          f"{len(fails)} failing")
    for f in fails[:12]:
        print(f"    FAILS: L = {f[0]}, r = c1.T1 + c2.T2 + c3.T3 + c5.T5 with (c1, c2, c3, c5) = {f[1]}, Y-support {f[2]}")

for nm, r4, p, s in H.MODELS:
    run(nm, r4, p, s)
