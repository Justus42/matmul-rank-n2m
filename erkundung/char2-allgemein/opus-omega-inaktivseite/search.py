"""Random search for inactive models (rho' = 0) with small sum_n d_n^in.

Usage: python3 search.py KAPPA J B SEED TRIES
Prints the best model found that satisfies: j, b as asked, no zero right,
B_c direct (rho' = 0), B^E direct, K4, f_1.
"""
import os
import sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

import random
import sys
from inactive import check, cells, rights

kappa, J, B, seed, tries = map(int, sys.argv[1:6])
rng = random.Random(seed)
PAIRS = [(p, q) for p in range(1, 8) for q in range(1, 8) if p != q]


def rand_model():
    lines = [rng.choice(PAIRS) for _ in range(kappa)]
    C = cells(lines)
    big = [cp for cp, idx in C.items() if len(idx) >= 2]
    if not big:
        return None
    K = []
    need = 2 * kappa - J
    for _ in range(need):
        c, P = rng.choice(big)
        idx = C[c, P]
        k = rng.randint(2, len(idx))
        S = rng.sample(idx, k)
        v = 0
        for i in S:
            v ^= rights(i)[c]
        K.append(v)
    return lines, K


best = None
for t in range(tries):
    m = rand_model()
    if m is None:
        continue
    lines, K = m
    r = check(lines, K)
    if r['j'] != J or r['b'] != B:
        continue
    if r['zero_right'] or not r['rho0'] or not r['direct'] or not r['K4'] or not r['f1']:
        continue
    if best is None or r['sum_d_in'] < best[0]['sum_d_in']:
        best = (r, lines, K)
        print('found', r['sum_d_in'], r['d_in'], r['r_in'], 'try', t, flush=True)
if best:
    r, lines, K = best
    print('BEST', r)
    print('LINES', lines)
    print('K', K)
