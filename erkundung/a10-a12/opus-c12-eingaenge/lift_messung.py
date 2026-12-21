#!/usr/bin/env python3
"""Measurement only: depth profile of the point-wise exact lift (nachbau_lift.py) for one
surviving class (atom P=3, colour 10, d=1; reference frame (1,4), d=4), stopped after
argv[2] seconds.  Not a decision procedure."""
import time, sys, signal
from nachbau_lift import *
m = Model(1, 161); bank = m.omega_bank()
s = [a for a in m.atoms(3, (1, 0)) if a["d"] == 1][0]
r = [x for x in bank if (x["al"], x["be"], x["d"]) == (1, 4, 4)][0]
order = [int(c) for c in sys.argv[1]]
L = Lift(m, bank, s, r, order=order)
depth = Counter(); passed = Counter()
orig = L.rec
def rec(idx, chosen, budget):
    depth[idx] += 1
    rk, n = L.bound(chosen)
    if rk >= L.target: passed[idx] += 1
    else: return
    if idx == len(L.pts): L.found.append(dict(chosen)); return
    P = L.pts[idx]
    for (S, T, df) in L.opts[P]:
        if df > budget: continue
        chosen[P] = (S[0], S[1], S[2], T); rec(idx+1, chosen, budget-df); del chosen[P]
L.rec = rec
t0=time.time()
def h(*a):
    print("visited", dict(depth), "passed", dict(passed), round(time.time()-t0)); sys.exit()
signal.signal(signal.SIGALRM, h); signal.alarm(int(sys.argv[2]))
L.found=[]; rec(0,{},L.deficit); h()
