#!/usr/bin/env python3
"""opus-c12-nr7-a1, block 5: the projection test (L, j0) in detail.

Uses the frame lists of iia_rahmen_h0.py (exact H0 data).  The defect atom at P0
has j0-value m = s (normalisation of report 1, 1.2.5 / 2.1.3).  Y products
contribute to (L, j0), L(Q1) = 0, only through the defect atom: x (x) s with
x in span{ell_c} (TRIPLE: all of F2^2; SINGLE: x = ell_t0).
For each IIa model and L in {Y0, Y1, Y0+Y1}: the rank-one matrices L(A) (x) j0(Q)
by colour, whether the span contains an invertible matrix, and why not.
"""
import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import io, contextlib
from itertools import product
with contextlib.redirect_stdout(io.StringIO()):
    import iia_rahmen_h0 as H     # runs the block-4 computation silently
from iia_rahmen import lin, at, FORM, FRAMES, t5_values, hprime, comb, pmul, has_invertible, outer, E0, E1v, Ep, ev, fname
from f2z import Z

def frames(r4, p, s):
    supp, typ0 = {}, set()
    for a, b in FRAMES:
        y0 = lin(E0, a, b)
        for h in product((0, 1), repeat=3):
            g = (0, 0); S = (0, 0)
            for j in range(3):
                if h[j]:
                    g = H.padd2(g, lin(p[j], a, b)); S = H.padd2(S, lin(s[j], a, b))
            if g == (0, 0): continue
            for T in t5_values(a, b, g):
                if comb(r4, T) != S: continue
                ra = at(lin(r4, a, b))
                UF = at(S) * at(S) + Z * at(g) * at(g) + ra * ra * hprime(a, b, T, g)
                if y0 == (0, 0):
                    if UF.is0(): typ0.add((a, b, g))
                    continue
                if UF.is0() or pmul(y0, g) != (0, 1, 0): continue
                kap = UF * (at(y0) * at(g)).inv()
                supp.setdefault(kap, set()).add(("C1" if y0 == (1, 0) else "C2", a, b, g))
    common = {k: v for k, v in supp.items() if {c for c, *_ in v} == {"C1", "C2"}}
    assert len(common) == 1
    return next(iter(common.values())), typ0

M_DEFECT = (1, 0)   # m = s
for nm, r4, p, s in H.MODELS:
    sup, typ0 = frames(r4, p, s)
    print(f"{nm} (r4 = {fname(r4)}):")
    c1 = sorted({(a, b) for c, a, b, g in sup if c == "C1"})
    print(f"    C1 frames (alpha|beta): {[''.join(map(str, a)) + '|' + ''.join(map(str, b)) for a, b in c1]}, "
          f"Y1(A) on C1: {sorted({FORM[lin(E1v, a, b)] for a, b in c1})}; Typ-0 frames: {len(typ0)}")
    for L, Ln in ((E0, "Y0"), (E1v, "Y1"), ((1, 1, 0), "Y0+Y1")):
        by = {}
        for c, a, b, g in sup:
            by.setdefault(c, set()).add((FORM[lin(L, a, b)], FORM[g]))
        for a, b, g in typ0:
            by.setdefault("T0", set()).add((FORM[lin(L, a, b)], FORM[g]))
        mats = [outer(lin(L, a, b), g) for c, a, b, g in sup] + [outer(lin(L, a, b), g) for a, b, g in typ0]
        verdict = []
        for xs, lab in (([(1, 0), (0, 1)], "TRIPLE"), ([(1, 0)], "SINGLE l=s"), ([(0, 1)], "SINGLE l=t"), ([(1, 1)], "SINGLE l=s+t")):
            extra = [outer(x, M_DEFECT) for x in xs] if ev(L, (0, 1, 0)) else []
            verdict.append(f"{lab}: {'ok' if has_invertible(mats + extra) else 'FAILS'}")
        print(f"    L = {Ln:5s} (L(A), j0(Q)) by colour: " + "; ".join(f"{k}: {sorted(v)}" for k, v in sorted(by.items())))
        print(f"               " + ", ".join(verdict))
