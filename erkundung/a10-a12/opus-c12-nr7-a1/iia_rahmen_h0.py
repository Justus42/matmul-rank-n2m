#!/usr/bin/env python3
"""opus-c12-nr7-a1, block 4: frame level with the exact H0 data of the IIa models.

On Omega, T_j(Q_t(v)) = h_{j,t} A_t(v) with h_{j,t} in F2 (report 1, 1.2.3).  The
binary identities in W* of the IIa models then give, per product t:
  j0(Q_t)       = sum_j p_j(A_t) h_{j,t} = E'(A_t) h_{1,t}       (p = (E', 0, 0))
  r4 . T5(Q_t)  = sum_j s_j(A_t) h_{j,t}
and R'(a) . h = 0 must hold with h4' read off from T5 (asserted, cross-check).
Support frames need U_F = kappa E(a) j0 with one kappa on both colours; Typ-0
frames (E(A) = 0, j0 != 0) need U_F = 0.  Then the projection test (L, j0).
"""
import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from itertools import product
from f2z import F, Z, ONE, ZERO
import iia_rahmen as RH
from iia_rahmen import lin, at, FORM, FRAMES, t5_values, hprime, comb, pmul, has_invertible, outer, E0, E1v, Ep, ev, fname

MODELS = [("IIa-1", (0, 0, 1), ((0, 1, 1), (0, 0, 0), (0, 0, 0)), ((0, 0, 0), (1, 0, 0), (0, 1, 0))),
          ("IIa-2", (1, 0, 1), ((0, 1, 1), (0, 0, 0), (0, 0, 0)), ((0, 0, 0), (1, 0, 0), (0, 1, 0))),
          ("IIa-3", (1, 1, 1), ((0, 1, 1), (0, 0, 0), (0, 0, 0)), ((0, 0, 0), (0, 1, 0), (0, 0, 1)))]

def padd2(x, y): return (x[0] ^ y[0], x[1] ^ y[1])

for nm, r4, p, s in MODELS:
    supp, typ0 = {}, set()
    for a, b in FRAMES:
        y0 = lin(E0, a, b)
        for h in product((0, 1), repeat=3):
            g = (0, 0)
            for j in range(3):
                if h[j]: g = padd2(g, lin(p[j], a, b))
            if g == (0, 0): continue                       # only frames with j0(Q) != 0 enter
            Ssum = (0, 0)
            for j in range(3):
                if h[j]: Ssum = padd2(Ssum, lin(s[j], a, b))
            for T in t5_values(a, b, g):
                if comb(r4, T) != Ssum: continue
                hp = hprime(a, b, T, g)
                # cross-check R'(a) . h = 0, R' = (s + z p, r4)
                tot = at(lin(r4, a, b)) * hp
                for j in range(3):
                    if h[j]: tot = tot + at(lin(s[j], a, b)) + Z * at(lin(p[j], a, b))
                assert tot.is0()
                ra = at(lin(r4, a, b))
                UF = at(Ssum) * at(Ssum) + Z * at(g) * at(g) + ra * ra * hp
                if y0 == (0, 0):
                    if UF.is0(): typ0.add((a, b, g, h))
                    continue
                if UF.is0() or pmul(y0, g) != (0, 1, 0): continue
                kap = UF * (at(y0) * at(g)).inv()
                supp.setdefault(kap, set()).add(("C1" if y0 == (1, 0) else "C2", a, b, g, h))
    common = {k: v for k, v in supp.items() if {c for c, *_ in v} == {"C1", "C2"}}
    print(f"{nm} (r4 = {fname(r4)}): kappa values {sorted(map(repr, supp))}, common: {sorted(map(repr, common))}")
    for k, v in common.items():
        for col in ("C1", "C2"):
            rows = sorted({(FORM[lin(r4, a, b)], FORM[lin(Ep, a, b)], h) for c, a, b, g, h in v if c == col})
            fr = {(a, b) for c, a, b, g, h in v if c == col}
            print(f"    {col}: {len(fr)} frames; (r4(A), E'(A), h1h2h3): {rows}")
    print(f"    Typ-0 (frame, h) pairs: {len(typ0)}; frames {len({(a, b) for a, b, g, h in typ0})}")
    allfr = [(a, b, g) for v in common.values() for c, a, b, g, h in v] + [(a, b, g) for a, b, g, h in typ0]
    for L, Ln in ((E0, "Y0"), (E1v, "Y1"), ((1, 1, 0), "Y0+Y1")):
        mats = [outer(lin(L, a, b), g) for a, b, g in allfr]
        res = []
        for m in ((1, 0), (0, 1), (1, 1)):
            extra = [outer(x, m) for x in ((1, 0), (0, 1))] if ev(L, (0, 1, 0)) else []
            res.append(f"m={FORM[m]}:{'ok' if has_invertible(mats + extra) else 'FAILS'}")
        print(f"    projection (L = {Ln}, j0): " + ", ".join(res))
