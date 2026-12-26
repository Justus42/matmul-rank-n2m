"""UC1 test (KMC plus contraction with every f in A*) for the masks with n = 1.

Usage: uc1run.py [--delta-full] [--no-frank] [--part U]
  --delta-full  use Delta instead of Delta_f in UC1 (falsified run)
  --no-frank    drop the F-rank condition at v = 3
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import sys
from collections import Counter
from uc1 import *

args = sys.argv[1:]
delta_full = '--delta-full' in args
no_frank = '--no-frank' in args
parts = (0, 1, 2)
if '--part' in args:
    parts = (int(args[args.index('--part') + 1]),)
res = Counter(); pat = Counter()
for u in parts:
    O = 17 + u
    for K, ds, th, ys in types(u):
        for pl, refs in refsets(u, K, ys):
            B = kernel(constraints(K, refs))
            for S in subspaces(B):
                if len(S) != 2 or common_normal(S):
                    continue
                ks = allowed(S, K)
                if capacity(ks) < O - 15:
                    continue
                Sb = basis_of(S)
                vv = vvis_refs(Sb, refs, 1)
                D, Df = delta_vectors(Sb, ks, 1)
                r = uc1_ok(u, vv, D, Df, delta_full, no_frank)
                res[(u, th, ''.join(map(str, ds)), bool(r))] += 1
                for x in set(r):
                    pat[(u, th) + x] += 1
for k, v in sorted(res.items()):
    print('u=%d theta=%d delta=%s n=1 %s %d' % (k[0], k[1], k[2], 'SURV' if k[3] else 'EXCL', v))
for k, v in sorted(pat.items()):
    print('pattern u=%d theta=%d dimC0=%d k=%d v=%d dimUC=%d masks=%d' % (k + (v,)))
