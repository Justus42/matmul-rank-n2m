"""Exact check of the F4 configuration in chatgpt-a10-frobenius-dreipunkt-wurzeltest.md, section 4.

F4 = {0, 1, w, w+1} encoded as 0, 1, 2, 3; addition is XOR, w^2 = w + 1.
Checks: the six points (x_i, y_j, 1), i != j, have 15 secants in five directions,
each direction a perfect matching; the eleven chosen normals are distinct secants
in four directions (2, 3, 3, 3); the 11 x 10 matrix of cubic monomials has rank 10.
"""
import itertools
from collections import defaultdict

INV = {1: 1, 2: 3, 3: 2}


def mul(a, b):
    r = 0
    for i in range(2):
        if (b >> i) & 1:
            r ^= a << i
    if r & 4:
        r ^= 4 ^ 3
    return r


def dot(n, p):
    s = 0
    for a, b in zip(n, p):
        s ^= mul(a, b)
    return s


def normalize(v):
    k = next(x for x in v if x)
    return tuple(mul(INV[k], x) for x in v)


def rank(rows):
    m = [r[:] for r in rows]
    r = 0
    for c in range(len(m[0])):
        piv = next((i for i in range(r, len(m)) if m[i][c]), None)
        if piv is None:
            continue
        m[r], m[piv] = m[piv], m[r]
        m[r] = [mul(INV[m[r][c]], x) for x in m[r]]
        for i in range(len(m)):
            if i != r and m[i][c]:
                f = m[i][c]
                m[i] = [x ^ mul(f, y) for x, y in zip(m[i], m[r])]
        r += 1
    return r


W, W1 = 2, 3
X, Y = [0, 1, W], [0, 1, W1]
pts = [(X[i], Y[j], 1) for i in range(3) for j in range(3) if i != j]

lines = {}
for n in itertools.product(range(4), repeat=3):
    if n == (0, 0, 0):
        continue
    nn = normalize(n)
    on = frozenset(i for i, p in enumerate(pts) if dot(nn, p) == 0)
    if len(on) >= 2:
        lines[nn] = on
assert len(lines) == 15 and all(len(v) == 2 for v in lines.values())

dirs = defaultdict(list)
for n, on in lines.items():
    a, b, _ = n
    dirs[normalize((b, a))].append(n)  # point at infinity of a x + b y + c = 0 (char 2)
assert len(dirs) == 5
for L in dirs.values():
    assert len(L) == 3 and len(set().union(*(lines[n] for n in L))) == 6

sel = [(1, 0, 0), (1, 0, 1), (1, 1, 1), (1, 1, W), (1, 1, W1), (1, W, 1), (1, W, W),
       (1, W, 0), (1, W1, W1), (1, W1, W), (1, W1, 1)]
assert len(set(sel)) == 11 and all(s in lines for s in sel)
per_dir = sorted(sum(1 for s in sel if s in L) for L in dirs.values())
assert per_dir == [0, 2, 3, 3, 3]

mons = list(itertools.combinations_with_replacement(range(3), 3))
rows = []
for s in sel:
    row = []
    for m in mons:
        v = 1
        for i in m:
            v = mul(v, s[i])
        row.append(v)
    rows.append(row)
print("secants", len(lines), "directions", len(dirs), "chosen per direction", per_dir)
print("cubic rank", rank(rows), "of", len(mons))
