#!/usr/bin/env python3
"""opus-c12-nr7-a1, block 2: independent recomputation of the Unterfall-II normal forms.

Data (Unterfall II, E' = Y1 + Y2 after the lemma E cap E' = Q2):
  j0 = sum_j p_j(a) h_j            L' = (p1, p2, p3, 0)
  alpha.T5 = sum_j s_j(a) h_j, alpha = r4 = (a0, a1, 1)
  R' = (s1 + z p1, s2 + z p2, s3 + z p3, r4)   (basis h1, h2, h3, h4' = T5 + z T4)
Necessary conditions used (each derived in the report):
  (N1) rk R' = 3 over F2(z);
  (N2) f . L' is a nonzero multiple of E' for f spanning F0 = (im R')^perp;
  (N3) at P in {Q2, R1, R2} (on E', full points, j0 = 0 on Y): L'(P) in K R'(P);
  (N4) at P in {P0, Q1} (j0 nonzero on Y at P): L'(P) not in K R'(P).
Symmetries: GL3(F2) on (h1, h2, h3) (acts on the index j of p and s),
            shift T5 -> T5 + beta.T  (s_j -> s_j + beta_j r4).
Output: orbits for each r4, IIa (r4 != E') and IIb (r4 = E').
"""
import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from itertools import product
from f2z import F, Z, ONE, ZERO, rank, left_kernel

PTS = {"P0": (0,1,0), "Q1": (0,0,1), "Q2": (0,1,1), "R1": (1,0,0), "R2": (1,1,1),
       "X1": (1,1,0), "X2": (1,0,1)}
FORMS = [(x & 1, (x >> 1) & 1, (x >> 2) & 1) for x in range(8)]   # (Y0, Y1, Y2) coefficients
def fname(f):
    n = [nm for nm, c in zip(("Y0", "Y1", "Y2"), f) if c]
    return "+".join(n) if n else "0"
def ev(f, P): return sum(a & b for a, b in zip(f, P)) & 1
Ep = (0, 1, 1)

def vec(trip, P):                  # value of a triple of forms at P, as a binary 3-vector
    return tuple(ev(f, P) for f in trip)

def gl3():
    out = []
    for rows in product(range(1, 8), repeat=3):
        M = [FORMS[r] for r in rows]
        if rank([[F(x) for x in r] for r in M]) == 3: out.append(M)
    return out
GL3 = gl3(); assert len(GL3) == 168

def act(g, trip):                  # (g . trip)_j = sum_k g[j][k] trip_k
    return tuple(tuple(sum(g[j][k] & trip[k][i] for k in range(3)) & 1 for i in range(3))
                 for j in range(3))
def shift(s, beta, r4):
    return tuple(tuple(s[j][i] ^ (beta[j] & r4[i]) for i in range(3)) for j in range(3))

def canon(p, s, r4):
    best = None
    for g in GL3:
        gp, gs = act(g, p), act(g, s)
        for beta in FORMS:
            key = (gp, shift(gs, beta, r4))
            if best is None or key < best: best = key
    return best

def local_ok(p, s, r4):
    for nm in ("Q2", "R1", "R2"):
        P = PTS[nm]; pv, sv = vec(p, P), vec(s, P)
        if ev(r4, P):
            if any(pv): return False
        else:
            # (p, 0) in K (s + z p, 0): pv = 0, or sv in {0, pv}
            if any(pv) and any(sv) and sv != pv: return False
    for nm in ("P0", "Q1"):
        P = PTS[nm]; pv, sv = vec(p, P), vec(s, P)
        if ev(r4, P):
            if not any(pv): return False
        else:
            if not any(pv) or not any(sv) or sv == pv: return False
    return True

def global_ok(p, s, r4):
    Rp = [[F(s[j][i] | (p[j][i] << 1)) for i in range(3)] for j in range(3)] + [[F(x) for x in r4]]
    if rank(Rp) != 3: return False
    ker = left_kernel(Rp); assert len(ker) == 1
    f = ker[0]
    fL = [sum((f[j] * F(p[j][i]) for j in range(3)), ZERO) for i in range(3)]
    if all(x.is0() for x in fL): return False
    return rank([fL, [F(x) for x in Ep]]) == 1

def main():
    for r4 in [(a0, a1, 1) for a0 in (0, 1) for a1 in (0, 1)]:
        orbits = {}
        pcount = 0
        for pb in product(range(8), repeat=3):
            p = tuple(FORMS[x] for x in pb)
            for sb in product(range(8), repeat=3):
                s = tuple(FORMS[x] for x in sb)
                if not local_ok(p, s, r4): continue
                if not global_ok(p, s, r4): continue
                pcount += 1
                c = canon(p, s, r4)
                orbits.setdefault(c, 0); orbits[c] += 1
        kind = "IIb (r4 = E')" if r4 == Ep else "IIa (r4 != E')"
        print(f"r4 = {fname(r4):10s} {kind}: {pcount} solutions (p, s), {len(orbits)} orbit(s)")
        for (p, s), n in sorted(orbits.items()):
            print(f"    p = ({', '.join(fname(x) for x in p)}),  s = ({', '.join(fname(x) for x in s)})   [{n} members]")

if __name__ == "__main__":
    main()
