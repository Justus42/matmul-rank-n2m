"""Independent exact check (Begleitchat) of a <3,2,m> scheme over Q: Z = sum_t w_t <u_t,X><v_t,Y> on all matrix-unit pairs."""
import json, sys, hashlib
from fractions import Fraction as F
raw = open(sys.argv[1], 'rb').read(); d = json.loads(raw)
n, k, m, r = d['n'], d['k'], d['m'], d['rank']
T = [tuple([[F(x) for x in row] for row in t[key]] for key in ('u', 'v', 'w')) for t in d['products']]
assert len(T) == r
bad = 0
for i in range(n):
  for j in range(k):
    for b in range(k):
      for l in range(m):
        Z = [[sum(U[i][j] * V[b][l] * W[x][y] for U, V, W in T) for y in range(m)] for x in range(n)]
        want = [[F(int(x == i and j == b and y == l)) for y in range(m)] for x in range(n)]
        bad += Z != want
def rk(M):
  A = [r[:] for r in M]; rr = 0
  for c in range(len(A[0])):
    p = next((i for i in range(rr, len(A)) if A[i][c] != 0), None)
    if p is None: continue
    A[rr], A[p] = A[p], A[rr]
    for i in range(len(A)):
      if i != rr and A[i][c] != 0:
        f = A[i][c] / A[rr][c]; A[i] = [a - f * bb for a, bb in zip(A[i], A[rr])]
    rr += 1
  return rr
from collections import Counter
ty = Counter((rk(U), rk(V)) for U, V, W in T)
dens = sorted({x.denominator for t in T for M in t for row in M for x in row})
lA = sum(c for (a, b), c in ty.items() if a == 2); lB = sum(c for (a, b), c in ty.items() if b == 2)
print('sha256', hashlib.sha256(raw).hexdigest()[:16], 'm', m, 'r', r, 'ring', d['ring'])
print('unit-pair checks', n*k*k*m, 'failed', bad, 'types', sorted(ty.items()), 'Delta_A', r + lA - 6*m, 'Delta_B', r + lB - 6*m, 'denominators', dens)
