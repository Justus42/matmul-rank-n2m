"""Intersects T1_new surviving masks (from t1_filter.cpp) with exact UC1 (n=1)
and KMC short test (n>=2) from ../opus-14-3-h6-budget/src.
"""
import os, sys
from collections import Counter
here = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(here, '..', '..', 'opus-14-3-h6-budget', 'src'))
from budget import types, allowed, common_normal, subspaces, kernel, constraints, refsets, basis_of
from masks import capacity
from kmc import vvis_refs, delta_vectors, rank, quot_dim, jtypes
from uc1 import uc1_ok

u = int(sys.argv[1]); O = 17 + u
surv_file = sys.argv[2]
surv = {}
for line in open(surv_file):
    p = line.split()
    surv[int(p[0])] = int(p[3])

JT = {n: jtypes(n) for n in range(1, 4)}
def kmc_short(Sb, vv, keys, n):
    D, Df = delta_vectors(Sb, keys, n)
    dv0 = rank(vv); dd0 = rank(D)
    if 3 * dv0 - 3 * n - 2 > dd0: return False
    if n >= 4: return True
    for Jb in JT[n]:
        rmax = n - len(Jb)
        if 3 * quot_dim(vv, Jb, n) - 2 - 3 * rmax <= quot_dim(D, Jb, n, True): return True
    return False

res = Counter()
by_delta = Counter()
idx = 0
for K, ds, th, ys in types(u):
    for pl, refs in refsets(u, K, ys):
        B = kernel(constraints(K, refs))
        for S in subspaces(B):
            if not S or len(S) == 1: continue
            if common_normal(S): continue
            n = len(S).bit_length() - 1
            ks = allowed(S, K)
            if capacity(ks) < O - 15: continue
            my = idx; idx += 1
            if my not in surv: continue
            m_new = surv[my]
            Sb = basis_of(S)
            vv = vvis_refs(Sb, refs, n)
            if n == 1:
                ok = bool(uc1_ok(u, vv, *delta_vectors(Sb, ks, 1)))
            else:
                ok = kmc_short(Sb, vv, ks, n)
            if ok:
                res[(th, n)] += 1
                by_delta[(th, ''.join(map(str, ds)), n, m_new)] += 1
print(f'=== u={u} T1_new intersect (UC1/KMC) ===')
for (th, n), cnt in sorted(res.items()):
    print(f'  u={u} th={th} n={n} survive={cnt}')
print('  by (th, delta, n, m_new):')
for k, cnt in sorted(by_delta.items()):
    print(f'    th={k[0]} delta={k[1]} n={k[2]} mnew={k[3]} masks={cnt}')
