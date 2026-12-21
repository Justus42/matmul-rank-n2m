#!/usr/bin/env python3
"""Run count.modes of chatgpt-13-3-pi-zwei-rest WITHOUT the hard-coded
deletions in run() and list, per n_A = 18 - kappa0, which whole-colour
signatures (beta, W) survive the numerical filter.  Compares them with the
signatures the report removes by hand (rest §§3-5).
Usage (from chatgpt-13-3-pi-zwei-rest): PYTHONPATH=. python3 ../gegenlesung-13-3-pi-zwei/count_ohne_streichungen.py input.jsonl
"""
import json,sys
from collections import defaultdict
from count import modes
surv=defaultdict(set); rows=defaultdict(set)
for l in open(sys.argv[1]).read().split('\n'):
    if not l.strip(): continue
    k,j,r,e,b,vs=json.loads(l)
    n=18-k; ymx=0 if any(e) else 3
    for w,F in vs:
        for B,W in F:
            if next(modes(tuple(B),tuple(W),n,ymx),None) is not None:
                sig=tuple(sorted(zip(B,W)))
                surv[n].add(sig); rows[n].add((k,j,tuple(r),tuple(e),b))
for n in sorted(surv):
    print('n_A',n,'kappa0',18-n,'Zeilen',len(rows[n]))
    for s in sorted(surv[n]): print('  ',s)
