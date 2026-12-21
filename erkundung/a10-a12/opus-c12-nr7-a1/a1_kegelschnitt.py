#!/usr/bin/env python3
"""opus-c12-nr7-a1, block 1: which sets of support frames lie on a quadric
q = Y0*l + mu*Y1*Y2 (l in K^3, mu in K, mu != 0), K = F2(z), z transcendental?

Normalisation (from the reports): E = Y0, P0 = (0,1,0), Q1 = (0,0,1).
Support frames A(s,t) = s*alpha + t*beta, a = A(1,z):
  colour 1: Y0(A) = s  (Y0(alpha) = 1, Y0(beta) = 0), j0(Q) = t
  colour 2: Y0(A) = t  (Y0(alpha) = 0, Y0(beta) = 1), j0(Q) = s
Condition q(a) = 0 for every t in supp(j0) on Omega (P0 already kills Y1^2,
Q1 gives nothing).  Unknowns (l0, l1, l2, mu); monomials Y0^2, Y0Y1, Y0Y2, Y1Y2.
Output: every closed set of support frames (closure under 'same solution
space') admitting a solution with mu != 0, with both colours present.
"""
from itertools import combinations
import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from f2z import F, Z, ONE, ZERO, rank

def v3(x): return (x & 1, (x >> 1) & 1, (x >> 2) & 1)
FR = []
for a in range(1, 8):
    for b in range(1, 8):
        if a == b: continue
        al, be = v3(a), v3(b)
        if (al[0], be[0]) == (1, 0): FR.append(("C1", al, be))
        if (al[0], be[0]) == (0, 1): FR.append(("C2", al, be))
assert len(FR) == 24

def row(fr):
    _, al, be = fr
    x = [F(al[i] | (be[i] << 1)) for i in range(3)]    # alpha_i + z*beta_i
    return [x[0] * x[0], x[0] * x[1], x[0] * x[2], x[1] * x[2]]

ROWS = [row(f) for f in FR]
def name(i):
    c, al, be = FR[i]
    return f"{c}:{''.join(map(str, al))}|{''.join(map(str, be))}"

def mu_free_possible(idx):
    """True iff the system restricted to idx has a solution with mu != 0."""
    M = [ROWS[i] for i in idx]
    if not M: return True
    return rank([r[:3] for r in M]) == rank(M)   # mu-column in span of l-columns <=> solution with mu = 1

def closure(idx):
    M = [ROWS[i] for i in idx]
    r0 = rank(M)
    return frozenset(i for i in range(24) if rank(M + [ROWS[i]]) == r0)

closed = set()
for k in (1, 2, 3):
    for idx in combinations(range(24), k):
        if mu_free_possible(idx):
            cl = closure(idx)
            if mu_free_possible(cl):
                closed.add(cl)
# keep maximal ones
maxi = [c for c in closed if not any(c < d for d in closed)]
both = [c for c in maxi if {FR[i][0] for i in c} == {"C1", "C2"}]
print(f"support frames: {len(FR)}; closed sets with mu != 0: {len(closed)}; maximal: {len(maxi)}")
print(f"maximal sets with both colours: {len(both)}")
sizes = {}
for c in both: sizes[len(c)] = sizes.get(len(c), 0) + 1
print("sizes:", dict(sorted(sizes.items())))
for c in sorted(both, key=lambda c: (len(c), sorted(c))):
    print("  ", len(c), [name(i) for i in sorted(c)])
# sanity: a single frame never forces mu = 0, four generic frames do
print("max size of a closed set with mu != 0:", max(len(c) for c in closed))
