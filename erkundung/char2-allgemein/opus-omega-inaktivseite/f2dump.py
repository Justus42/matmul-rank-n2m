"""Write the B^E basis of a stored inactive model as 3 x j bit rows.

Output: first line 'j n', then n lines 'r0 r1 r2' (rows = coordinates of A).
Used by f2.cpp to test Lemma S at j = 1, 2 (f_1 <= 1, f_2 <= 3).
"""
import os
import sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

import sys
import gf2
from inactive import cells, rights
from model import load

lines, K = load(sys.argv[1])
kappa = len(lines)
w = 2 * kappa
Kb = gf2.span(K)
# coordinates of F/K: the non-pivot bits of the reduced representative
free = [i for i in range(w) if i not in Kb]


def coords(v):
    r = gf2.reduce_vec(Kb, v)
    return sum(1 << t for t, i in enumerate(free) if r >> i & 1)


gens = []
for (c, P), idx in sorted(cells(lines).items()):
    b = {}
    for i in idx:
        x = rights(i)[c]
        if gf2.add(b, gf2.reduce_vec(Kb, x)):
            y = coords(x)
            gens.append(tuple(y if P >> k & 1 else 0 for k in range(3)))
print(len(free), len(gens))
for g in gens:
    print(*g)
