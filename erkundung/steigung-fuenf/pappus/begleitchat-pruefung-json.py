"""Independent check (Begleitchat) of a <3,2,m> scheme over GF(p) given as repo JSON (u: 3x2, v: 2xm, w: 3xm).
Interprets the scheme as the algorithm Z[k][l] = sum_t w_t[k][l] * <u_t, X> * <v_t, Y> and checks Z = X Y:
(1) exhaustively on all pairs of matrix units (the full bilinear identity), (2) on random matrices.
Also reports factor ranks (n_11, n_12, n_21, n_22), Delta_A, Delta_B. Pure standard library, exact integers."""
import json, sys, random, hashlib
path = sys.argv[1]; p = int(sys.argv[2]) if len(sys.argv) > 2 else 3
raw = open(path, 'rb').read(); d = json.loads(raw)
n, k, m, r = d['n'], d['k'], d['m'], d['rank']
T = [tuple([[int(x) % p for x in row] for row in t[key]] for key in ('u', 'v', 'w')) for t in d['products']]
assert len(T) == r and n == 3 and k == 2
def alg(X, Y):
    Z = [[0] * m for _ in range(n)]
    for U, V, W in T:
        a = sum(U[i][j] * X[i][j] for i in range(n) for j in range(k)) % p
        b = sum(V[i][j] * Y[i][j] for i in range(k) for j in range(m)) % p
        if a and b:
            for x in range(n):
                for y in range(m):
                    Z[x][y] = (Z[x][y] + a * b * W[x][y]) % p
    return Z
def prod(X, Y):
    return [[sum(X[i][j] * Y[j][l] for j in range(k)) % p for l in range(m)] for i in range(n)]
bad = 0
for i in range(n):
    for j in range(k):
        for b in range(k):
            for l in range(m):
                X = [[int((x, y) == (i, j)) for y in range(k)] for x in range(n)]
                Y = [[int((x, y) == (b, l)) for y in range(m)] for x in range(k)]
                if alg(X, Y) != prod(X, Y): bad += 1
rnd = random.Random(20261212); badr = 0
for _ in range(200):
    X = [[rnd.randrange(p) for _ in range(k)] for _ in range(n)]
    Y = [[rnd.randrange(p) for _ in range(m)] for _ in range(k)]
    if alg(X, Y) != prod(X, Y): badr += 1
def rank(M):
    A = [row[:] for row in M]; rk = 0
    for c in range(len(A[0])):
        piv = next((i for i in range(rk, len(A)) if A[i][c] % p), None)
        if piv is None: continue
        A[rk], A[piv] = A[piv], A[rk]; inv = pow(A[rk][c], p - 2, p)
        A[rk] = [x * inv % p for x in A[rk]]
        for i in range(len(A)):
            if i != rk and A[i][c] % p:
                f = A[i][c]; A[i] = [(x - f * y) % p for x, y in zip(A[i], A[rk])]
        rk += 1
    return rk
cnt = {}
for U, V, W in T:
    key = (rank(U), rank(V)); cnt[key] = cnt.get(key, 0) + 1
lA = sum(v for (a, b), v in cnt.items() if a == 2); lB = sum(v for (a, b), v in cnt.items() if b == 2)
print('file', path.split('/')[-1], 'sha256', hashlib.sha256(raw).hexdigest())
print('n,k,m,r,p', n, k, m, r, p, ' zero terms', sum(1 for U, V, W in T if not any(map(any, U)) or not any(map(any, V)) or not any(map(any, W))))
print('unit-pair checks', n * k * k * m, 'failed', bad, ' random checks 200 failed', badr)
print('types', sorted(cnt.items()), ' Delta_A', r + lA - 2 * n * m, ' Delta_B', r + lB - 2 * n * m, ' 5m - r =', 5 * m - r)
