"""T1: budget capacity alone, all masks.

Usage: t1.py U [--part I/M]
For every mask (n >= 1, no common binary normal): is there a budget profile and a
choice of place sets with at least |Omega| - kappa0max actives?  Printed together
with the status in the register of opus-14-3-h6-nichtbinaer (capacity |Omega| - 15).
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from collections import Counter
from budget import *
from masks import capacity
u = int(sys.argv[1]); O = 17 + u
PART = [int(x) for x in sys.argv[sys.argv.index('--part') + 1].split('/')] if '--part' in sys.argv else [0, 1]
res = Counter(); no = -1
for K, ds, th, ys in types(u):
    prof = profiles(u, K, ys)
    for pl, refs in refsets(u, K, ys):
        B = kernel(constraints(K, refs))
        for S in subspaces(B):
            if len(S) == 1 or common_normal(S): continue
            no += 1
            if no % PART[1] != PART[0]: continue
            n = len(S).bit_length() - 1
            ks = allowed(S, K)
            old = capacity(ks) >= O - 15
            alive = any(max_active(K, refs, ks, pr[0], O - pr[1]) for pr in prof)
            res[(th, ''.join(map(str, ds)), n, int(old), int(alive))] += 1
for k, v in sorted(res.items()):
    print('T1 u=%d theta=%d delta=%s n=%d capold=%d budget=%d masks=%d' % ((u,) + k + (v,)))
