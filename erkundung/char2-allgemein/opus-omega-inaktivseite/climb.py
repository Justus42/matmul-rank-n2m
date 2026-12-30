"""Local search (hill climbing) for inactive models with small sum d_n^in.

Usage: python3 climb.py KAPPA J B SEED STEPS
Same admissibility conditions as search.py.  Deterministic for a fixed seed.
"""
import os
import sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

import random
import sys
from inactive import check, cells, rights

kappa, J, B, seed, steps = map(int, sys.argv[1:6])
rng = random.Random(seed)
PAIRS = [(p, q) for p in range(1, 8) for q in range(1, 8) if p != q]


def codeword(lines):
    C = cells(lines)
    big = [cp for cp, idx in C.items() if len(idx) >= 2]
    if not big:
        return 0
    c, P = rng.choice(big)
    idx = C[c, P]
    S = rng.sample(idx, rng.randint(2, len(idx)))
    v = 0
    for i in S:
        v ^= rights(i)[c]
    return v


def ok(r):
    return (r['j'] == J and r['b'] == B and not r['zero_right'] and r['rho0']
            and r['direct'] and r['K4'] and r['f1'])


def score(lines, K):
    r = check(lines, K)
    return (r['sum_d_in'] if ok(r) else 99), r


cur = None
while cur is None:
    lines = [rng.choice(PAIRS) for _ in range(kappa)]
    K = [codeword(lines) for _ in range(2 * kappa - J)]
    s, r = score(lines, K)
    if s < 99:
        cur = (s, lines, K)
best = cur
for t in range(steps):
    s0, lines, K = cur
    lines2, K2 = list(lines), list(K)
    if rng.random() < 0.5:
        K2[rng.randrange(len(K2))] = codeword(lines2)
    else:
        i = rng.randrange(kappa)
        lines2[i] = rng.choice(PAIRS)
        K2 = [codeword(lines2) for _ in range(2 * kappa - J)] if rng.random() < 0.3 else K2
    s, r = score(lines2, K2)
    if s <= s0:
        cur = (s, lines2, K2)
        if s < best[0]:
            best = cur
            print('improved', s, r['d_in'], 'step', t, flush=True)
s, lines, K = best
print('BEST', s, check(lines, K))
print('LINES', lines)
print('K', K)
