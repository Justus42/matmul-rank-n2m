"""Independent count of Fano line loads modulo GL(3,2).

Builds GL(3,2) as all invertible 3x3 binary matrices, lets it act on the seven
lines and counts the orbits of load vectors with a given sum. Also counts the
orbits with all loads at most four (sum 10, used in kappa.cpp) and the orbits
by number of occupied lines (sum 11, used in linebudget.py)."""
from itertools import product
from collections import Counter

pts = range(1, 8)
lines = sorted({frozenset((p, q, p ^ q)) for p in pts for q in pts if p != q}, key=sorted)
assert len(lines) == 7

def apply(M, v):
    return sum((((bin(M[i] & v).count('1')) & 1) << i) for i in range(3))

G = []
for rows in product(range(8), repeat=3):
    img = {apply(rows, v) for v in pts}
    if len(img) == 7 and 0 not in img:
        G.append(tuple(lines.index(frozenset(apply(rows, v) for v in l)) for l in lines))
assert len(set(G)) == 168

def loads(total, k=7):
    if k == 1:
        yield (total,); return
    for i in range(total + 1):
        for r in loads(total - i, k - 1):
            yield (i,) + r

for total in (10, 11):
    reps = set()
    for v in loads(total):
        reps.add(min(tuple(v[g[i]] for i in range(7)) for g in G))
    occ = Counter(sum(x > 0 for x in v) for v in reps)
    print('Summe', total, 'Bahnen', len(reps),
          'davon alle Lasten <= 4:', sum(max(v) <= 4 for v in reps),
          'nach besetzten Geraden', dict(sorted(occ.items())))
