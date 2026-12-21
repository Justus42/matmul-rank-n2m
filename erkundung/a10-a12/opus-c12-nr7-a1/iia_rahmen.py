#!/usr/bin/env python3
"""opus-c12-nr7-a1, block 3.

(a) Membership: the Helium normal forms IIa-1, IIa-2 lie in the orbits found by
    iia_normalformen.py; explicit data (f, R') of the third model r4 = Y0+Y1+Y2.
(b) Frame level for the three IIa models (r4 = Y2, Y0+Y2, Y0+Y1+Y2), using the
    exact kappa formula of Unterfall II (derived in opus-gegenlesung-c12-nr7-nr8,
    Teil C/B of gegenpruefer.py):  U_F(t) = S^2 + z j0^2 + r4(a)^2 h',
    S = r4 . T5(Q), h' from T_{h'} = T5 + z T4 (T4 = e2 (x) j0).
    Lists support frames (kappa = 1+z on both colours) and Typ-0 frames
    (Y0(A) = 0, j0(Q) != 0, U_F = 0), with r4(A) and E'(A).
(c) Projection test (L, j0) for L in {Y0, Y1, Y0+Y1} (L(Q1) = 0, so Y contributes
    only through the defect atom at P0 with right value m): does the span of all
    admissible rank-one matrices L(A) (x) j0(Q), plus x (x) m (x free, if L(P0) = 1),
    contain an invertible 2x2 matrix?  Necessary condition; maximal frame sets.
"""
import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from itertools import product
from f2z import F, Z, ONE, ZERO, rank, left_kernel
import iia_normalformen as N   # reuses GL3, canon, local_ok, global_ok (its main loop is guarded below)

FORMS, ev, fname, Ep = N.FORMS, N.ev, N.fname, N.Ep
def v3(x): return (x & 1, (x >> 1) & 1, (x >> 2) & 1)
def lin(f, a, b): return (ev(f, a), ev(f, b))
def at(p): return F(p[0] | (p[1] << 1))
FORM = {(0, 0): "0", (1, 0): "s", (0, 1): "t", (1, 1): "s+t"}
E0, E1v, E2v = (1, 0, 0), (0, 1, 0), (0, 0, 1)
def pmul(p, q): return (p[0] & q[0], (p[0] & q[1]) ^ (p[1] & q[0]), p[1] & q[1])
def padd(p, q): return tuple(x ^ y for x, y in zip(p, q))
FRAMES = [(v3(a), v3(b)) for a in range(1, 8) for b in range(1, 8) if a != b]

def t5_values(a, b, g):
    A = [lin(e, a, b) for e in (E0, E1v, E2v)]
    V0 = [pmul(A[1], g), pmul(A[0], g), (0, 0, 0)]
    if any(c[2] for c in V0): return []           # s | V0
    rhs = [(0, c[0], c[1]) for c in V0]            # s * (A x T5) = t * V0
    out = []
    for x in range(64):
        T = [((x >> i) & 1, (x >> (i + 3)) & 1) for i in range(3)]
        cr = [padd(pmul(A[(c + 1) % 3], T[(c + 2) % 3]), pmul(A[(c + 2) % 3], T[(c + 1) % 3]))
              for c in range(3)]
        if cr == rhs: out.append(T)
    return out

def hprime(a, b, T, g):
    A = [lin(e, a, b) for e in (E0, E1v, E2v)]
    vals = [at(T[k]) + (Z * at(g) if k == 2 else ZERO) for k in range(3)]
    i = [k for k in range(3) if A[k] != (0, 0)][0]
    h = vals[i] * at(A[i]).inv()
    for k in range(3): assert vals[k] == h * at(A[k])
    return h

def comb(alpha, T):
    S = (0, 0)
    for k in range(3):
        if alpha[k]: S = (S[0] ^ T[k][0], S[1] ^ T[k][1])
    return S

MODELS = [("IIa-1", (0, 0, 1)), ("IIa-2", (1, 0, 1)), ("IIa-3", (1, 1, 1))]

def part_a():
    print("== (a) normal forms ==")
    ref = {"IIa-1": ((0, 0, 1), ((0, 1, 1), (0, 0, 0), (0, 0, 0)), ((0, 0, 0), (1, 0, 0), (0, 1, 0))),
           "IIa-2": ((1, 0, 1), ((0, 1, 1), (0, 0, 0), (0, 0, 0)), ((0, 0, 0), (1, 0, 0), (0, 1, 0))),
           "IIa-3": ((1, 1, 1), ((0, 1, 1), (0, 0, 0), (0, 0, 0)), ((0, 0, 0), (0, 1, 0), (0, 0, 1)))}
    for nm, (r4, p, s) in ref.items():
        ok = N.local_ok(p, s, r4) and N.global_ok(p, s, r4)
        Rp = [[F(s[j][i] | (p[j][i] << 1)) for i in range(3)] for j in range(3)] + [[F(x) for x in r4]]
        f = N.left_kernel(Rp)[0]
        piv = next(x for x in f if not x.is0()); f = [x * piv.inv() for x in f]
        fL = [sum((f[j] * F(p[j][i]) for j in range(3)), ZERO) for i in range(3)]
        print(f"  {nm}: r4 = {fname(r4)}, p = ({', '.join(fname(x) for x in p)}), "
              f"s = ({', '.join(fname(x) for x in s)})  N1-N4: {ok}")
        print(f"      canonical form = {N.canon(p, s, r4)}")
        print(f"      F0 = <f>, f = {f};  f.L' coefficients (Y0,Y1,Y2) = {fL}")
        print("      R'(P): " + ", ".join(f"{k}:{[repr(Rp[j][0]*F(P[0]) + Rp[j][1]*F(P[1]) + Rp[j][2]*F(P[2])) for j in range(4)]}"
                                       for k, P in N.PTS.items()))

def frames_for(r4):
    supp, typ0 = {}, []
    for a, b in FRAMES:
        y0 = lin(E0, a, b)
        for g in ((1, 0), (0, 1), (1, 1)):
            for T in t5_values(a, b, g):
                S = comb(r4, T)
                ra = at(lin(r4, a, b))
                UF = at(S) * at(S) + Z * at(g) * at(g) + ra * ra * hprime(a, b, T, g)
                if y0 == (0, 0):
                    if UF.is0(): typ0.append((a, b, g))
                    continue
                if UF.is0(): continue
                if pmul(y0, g) != (0, 1, 0): continue          # E(A) j0(Q) = s t on supp(U)
                col = "C1" if y0 == (1, 0) else "C2"
                kap = UF * (at(y0) * at(g)).inv()
                supp.setdefault(kap, []).append((col, a, b, g))
    common = {k: v for k, v in supp.items() if {c for c, *_ in v} == {"C1", "C2"}}
    return common, typ0

def has_invertible(mats):
    basis = []
    for m in mats:
        if m not in basis: basis.append(m)
    span = {(0, 0, 0, 0)}
    for m in basis:
        span |= {tuple(x ^ y for x, y in zip(e, m)) for e in span}
    return any((e[0] & e[3]) ^ (e[1] & e[2]) for e in span)

def outer(l, g): return (l[0] & g[0], l[0] & g[1], l[1] & g[0], l[1] & g[1])

def part_bc():
    print("\n== (b) frames, (c) projection test (L, j0) ==")
    for nm, r4 in MODELS:
        common, typ0 = frames_for(r4)
        print(f"  {nm} (r4 = {fname(r4)}): common kappa = {list(common)}")
        for k, fr in common.items():
            fr = sorted(set(fr))
            for col in ("C1", "C2"):
                xs = [(FORM[lin(r4, a, b)], FORM[lin(Ep, a, b)]) for c, a, b, g in fr if c == col]
                print(f"    {col}: {len(xs)} frames, (r4(A), E'(A)) = {sorted(xs)}")
        t0 = sorted(set(typ0))
        print(f"    Typ-0 frames (Y0(A) = 0, j0 != 0, U_F = 0): {len(t0)}")
        allfr = [(a, b, g) for v in common.values() for c, a, b, g in v] + t0
        for L, Ln in ((E0, "Y0"), (E1v, "Y1"), ((1, 1, 0), "Y0+Y1")):
            mats = [outer(lin(L, a, b), g) for a, b, g in allfr]
            res = []
            for m in ((1, 0), (0, 1), (1, 1)):
                extra = [outer(x, m) for x in ((1, 0), (0, 1))] if ev(L, (0, 1, 0)) else []
                res.append(f"m={FORM[m]}:{'ok' if has_invertible(mats + extra) else 'FAILS'}")
            print(f"    projection (L = {Ln}, j0): " + ", ".join(res))

if __name__ == "__main__":
    part_a()
    part_bc()
