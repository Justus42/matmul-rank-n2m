"""Deterministically intersects T1+Satz P surviving masks (from t1_satzp --dump)
with exact UC1 (n=1) and KMC short test (n>=2) from ../opus-14-3-h6-budget/src.

Uses sorted(subspaces(B), key=sorted) matching feed_t1_p.py and asserts that
every mask ID matches (theta, n, delta) identically.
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
    surv[int(p[0])] = (int(p[1]), int(p[2]), int(p[3]), p[4])

JT = {n: jtypes(n) for n in range(1, 4)}
def kmc_short(Sb, vv, keys, n):
    D, _ = delta_vectors(Sb, keys, n)
    dv0 = rank(vv); dd0 = rank(D)
    if 3 * dv0 - 3 * n - 2 > dd0: return False
    if n >= 4: return True
    for Jb in JT[n]:
        rmax = n - len(Jb)
        if 3 * quot_dim(vv, Jb, n) - 2 - 3 * rmax <= quot_dim(D, Jb, n, True): return True
    return False

res = Counter()
by_delta = Counter()
seen_ids = set()
idx = 0
for K, ds, th, ys in types(u):
    dstr = ''.join(map(str, ds))
    for pl, refs in refsets(u, K, ys):
        B = kernel(constraints(K, refs))
        for S in sorted(subspaces(B), key=sorted):
            if not S or len(S) == 1: continue
            if common_normal(S): continue
            n = len(S).bit_length() - 1
            ks = allowed(S, K)
            if capacity(ks) < O - 15: continue
            my = idx; idx += 1
            if my not in surv: continue
            seen_ids.add(my)
            sth, sn, m_new, sd = surv[my]
            assert (sth, sn, sd) == (th, n, dstr), (
                f'ID mismatch at {my}: dump=({sth},{sn},{sd}) vs stream=({th},{n},{dstr})'
            )
            Sb = basis_of(S)
            vv = vvis_refs(Sb, refs, n)
            if n == 1:
                ok = bool(uc1_ok(u, vv, *delta_vectors(Sb, ks, 1)))
            else:
                ok = kmc_short(Sb, vv, ks, n)
            if ok:
                res[(th, n)] += 1
                by_delta[(th, dstr, n, m_new)] += 1

assert seen_ids == set(surv.keys()), f'Unmatched IDs: {len(surv) - len(seen_ids)}'
print(f'=== u={u} T1+SatzP intersect (UC1/KMC) ===')
for (th, n), cnt in sorted(res.items()):
    print(f'  u={u} th={th} n={n} survive={cnt}')
print('  by (th, delta, n, m_new):')
for k, cnt in sorted(by_delta.items()):
    print(f'    th={k[0]} delta={k[1]} n={k[2]} mnew={k[3]} masks={cnt}')
