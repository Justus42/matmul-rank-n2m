"""Begleitchat check of a <3,2,m> scheme over GF(9)=F3[X]/(X^2+1), entry a+3b encodes a+bX."""
import json, sys, hashlib, itertools
def mul(x, y):
    a, b = x % 3, x // 3; c, d = y % 3, y // 3
    re, im = (a*c - b*d) % 3, (a*d + b*c) % 3
    return re + 3*im
def add(x, y): return (x % 3 + y % 3) % 3 + 3*((x//3 + y//3) % 3)
raw = open(sys.argv[1], 'rb').read(); d = json.loads(raw)
n, k, m, r = d['n'], d['k'], d['m'], d['rank']
P = [{key: [[int(x) for x in row] for row in t[key]] for key in 'uvw'} for t in d['products']]
assert len(P) == r and all(0 <= x < 9 for t in P for key in 'uvw' for row in t[key] for x in row)
bad = 0
for i, j, b_, l in itertools.product(range(n), range(k), range(k), range(m)):
    for x in range(n):
        for y in range(m):
            s = 0
            for t in P:
                c = mul(t['u'][i][j], t['v'][b_][l])
                if c and t['w'][x][y]: s = add(s, mul(c, t['w'][x][y]))
            bad += s != (1 if (x == i and j == b_ and y == l) else 0)
print('sha256', hashlib.sha256(raw).hexdigest()[:16], 'GF(9) m', m, 'r', r, 'pairs', n*k*k*m, 'failed identities', bad)
