"""Independent check (Begleitchat) of a <3,2,m> scheme over GF(2^k); elements as ints (bit i = coeff of X^i). Args: file k modulus."""
import json, sys, hashlib, itertools
from collections import Counter
path, k, mod = sys.argv[1], int(sys.argv[2]), int(sys.argv[3], 0)
q = 1 << k
def mul(a, b):
    r = 0
    while b:
        if b & 1: r ^= a
        b >>= 1; a <<= 1
        if a & q: a ^= mod
    return r
def pmod(a, b):  # polynomial remainder over F2
    while a and a.bit_length() >= b.bit_length(): a ^= b << (a.bit_length() - b.bit_length())
    return a
irred = all(pmod(mod, f) for f in range(2, 1 << (k // 2 + 1)))
inv = {a: next(b for b in range(1, q) if mul(a, b) == 1) for a in range(1, q)}
raw = open(path, 'rb').read(); d = json.loads(raw)
n, kk, m, r = d['n'], d['k'], d['m'], d['rank']
T = [tuple([[int(x) for x in row] for row in t[key]] for key in ('u', 'v', 'w')) for t in d['products']]
assert len(T) == r and all(0 <= x < q for t in T for M in t for row in M for x in row)
bad = 0
for i, j, b, l in itertools.product(range(n), range(kk), range(kk), range(m)):
    Z = [[0] * m for _ in range(n)]
    for U, V, W in T:
        c = mul(U[i][j], V[b][l])
        if c:
            for x in range(n):
                for y in range(m): Z[x][y] ^= mul(c, W[x][y])
    bad += any(Z[x][y] != int(x == i and j == b and y == l) for x in range(n) for y in range(m))
def rk(M):
    A = [row[:] for row in M]; rr = 0
    for c in range(len(A[0])):
        p = next((i for i in range(rr, len(A)) if A[i][c]), None)
        if p is None: continue
        A[rr], A[p] = A[p], A[rr]; s = inv[A[rr][c]]; A[rr] = [mul(s, a) for a in A[rr]]
        for i in range(len(A)):
            if i != rr and A[i][c]:
                f = A[i][c]; A[i] = [a ^ mul(f, bb) for a, bb in zip(A[i], A[rr])]
        rr += 1
    return rr
ty = Counter((rk(U), rk(V)) for U, V, W in T)
lA = sum(c for (a, b), c in ty.items() if a == 2); lB = sum(c for (a, b), c in ty.items() if b == 2)
print('sha256', hashlib.sha256(raw).hexdigest()[:16], f'GF(2^{k}) mod {bin(mod)} irreducible {irred}', 'm', m, 'r', r,
      'unit-pair checks', n*kk*kk*m, 'failed', bad, 'types', sorted(ty.items()), 'Delta_A', r + lA - 6*m, 'Delta_B', r + lB - 6*m)
