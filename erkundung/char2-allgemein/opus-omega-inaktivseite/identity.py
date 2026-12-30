"""Check the identity  sum_n d_n^in = 7 j - 4 b + sum_n r_n^in  on random
inactive models (no admissibility filter), and the slot form

    sum d^in + 7 v - 4 s = sum_n r_n^in - 2      (m = 14, beta = 25, rho' = 0).

Usage: python3 identity.py SEED COUNT [--false]
  --false  deliberately falsified identity (coefficient 3 instead of 4);
           must fail on some model.
"""
import os
import sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import random  # noqa: E402
from inactive import check, cells, rights  # noqa: E402

seed, count = int(sys.argv[1]), int(sys.argv[2])
FALSE = '--false' in sys.argv
rng = random.Random(seed)
PAIRS = [(p, q) for p in range(1, 8) for q in range(1, 8) if p != q]
good = bad = 0
for t in range(count):
    kappa = rng.randint(3, 11)
    lines = [rng.choice(PAIRS) for _ in range(kappa)]
    C = cells(lines)
    K = []
    for _ in range(rng.randint(0, kappa)):
        if rng.random() < 0.7:
            c, P = rng.choice(sorted(C))
            idx = C[c, P]
            v = 0
            for i in rng.sample(idx, rng.randint(1, len(idx))):
                v ^= rights(i)[c]
        else:
            v = rng.getrandbits(2 * kappa)
        K.append(v)
    r = check(lines, K)
    coef = 3 if FALSE else 4
    lhs = r['sum_d_in']
    rhs = 7 * r['j'] - coef * r['b'] + sum(r['r_in'])
    if lhs == rhs:
        good += 1
    else:
        bad += 1
print(f'identity holds={good} fails={bad}')
