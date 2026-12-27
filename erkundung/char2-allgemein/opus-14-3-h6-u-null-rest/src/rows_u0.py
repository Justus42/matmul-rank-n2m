# Budget rows of the non-binary H6 at u = 0 (row logic of ../opus-14-3-h6-budget/src/budget.py,
# imported read-only): for every label type, the sorted colour gaps beta_c - w_c, the bound
# rho' <= sum_c floor(gap_c / 2) (Lemma B) and kappa0max (Satz D, Griesmer, Delta = 11 + rho').
# Prints one line per (type, sorted gaps, rho' bound, kappa0max) with the number of rows,
# then the maximum of the rho' bound over all rows.
import os, sys
here = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(here, '..', '..', 'opus-14-3-h6-budget', 'src'))
from itertools import product
from collections import Counter
from budget import types, options, kappa_max
u = 0; O = 17 + u
res = Counter()
for K, ds, th, ys in types(u):
    js = tuple(sum(a in K[c] for a in ys) for c in range(3))
    opts = {(c, B): list(options(B, K[c], O, u, js[c])) for c in range(3) for B in range(1, 25)}
    for B0 in range(1, 24):
        for B1 in range(1, 25 - B0):
            B = (B0, B1, 25 - B0 - B1)
            if min(B) <= 0: continue
            ol = [opts[c, B[c]] for c in range(3)]
            if any(not l for l in ol): continue
            for V in product(*ol):
                if sum(v[0] for v in V) < 14: continue
                gaps = tuple(B[c] - V[c][0] for c in range(3))
                rho = sum(g // 2 for g in gaps)
                res[(''.join(map(str, ds)), tuple(sorted(gaps)), rho, kappa_max(rho, O))] += 1
for k in sorted(res):
    print('u=0 delta=%s gaps=%s rho_bound=%d kappa0max=%d rows=%d' % (k[0], ''.join(map(str, k[1])), k[2], k[3], res[k]))
print('max rho bound at u=0: %d' % max(k[2] for k in res))
