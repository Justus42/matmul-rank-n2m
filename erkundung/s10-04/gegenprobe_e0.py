# S10-04 counter-check of the e = 0 form of Lemma (A) on stored algorithms.
# Exact arithmetic over Q (fractions), standard library only.
# Usage: python3 -I gegenprobe_e0.py <repo-root> <transforms-per-algorithm> <seed>
import json, random, sys
from fractions import Fraction as F

def rref(rows):
    """Row-reduced basis of the span of rows."""
    M = [list(r) for r in rows]
    out, piv = [], []
    for r in M:
        r = list(r)
        for c, b in zip(piv, out):
            if r[c] != 0:
                f = r[c]; r = [x - f * y for x, y in zip(r, b)]
        nz = [i for i, x in enumerate(r) if x != 0]
        if not nz:
            continue
        c = nz[0]; inv = 1 / r[c]; r = [x * inv for x in r]
        for i, b in enumerate(out):
            if b[c] != 0:
                f = b[c]; out[i] = [x - f * y for x, y in zip(b, r)]
        piv.append(c); out.append(r)
    return out

def rank(rows):
    return len(rref(rows))

def nullspace(rows, n):
    """Basis of {x in Q^n : rows * x = 0}."""
    B = rref(rows)
    piv = [next(i for i, x in enumerate(b) if x != 0) for b in B]
    res = []
    for f in [c for c in range(n) if c not in piv]:
        x = [F(0)] * n; x[f] = F(1)
        for b, c in zip(B, piv):
            x[c] = -b[f]
        res.append(x)
    return res

def mul(x, y): return [a * b for a, b in zip(x, y)]
def add(x, y): return [a + b for a, b in zip(x, y)]
def sub(x, y): return [a - b for a, b in zip(x, y)]
def lin(coeffs, vecs, r):
    out = [F(0)] * r
    for c, v in zip(coeffs, vecs):
        if c != 0:
            out = [o + c * x for o, x in zip(out, v)]
    return out

def in_span(v, basis):
    return rank(basis + [v]) == rank(basis)

def matmul(X, Y):
    return [[sum(X[i][k] * Y[k][j] for k in range(len(Y))) for j in range(len(Y[0]))] for i in range(len(X))]
def tr(X): return [list(r) for r in zip(*X)]
def inv(X):
    n = len(X); A = [list(row) + [F(int(i == j)) for j in range(n)] for i, row in enumerate(X)]
    for c in range(n):
        p = next((i for i in range(c, n) if A[i][c] != 0), None)
        if p is None: return None
        A[c], A[p] = A[p], A[c]; iv = 1 / A[c][c]; A[c] = [x * iv for x in A[c]]
        for i in range(n):
            if i != c and A[i][c] != 0:
                f = A[i][c]; A[i] = [x - f * y for x, y in zip(A[i], A[c])]
    return [row[n:] for row in A]

def brent_ok(alg, n, m):
    for i in range(n):
        for j in range(2):
            for k in range(2):
                for l in range(m):
                    S = [[F(0)] * m for _ in range(n)]
                    for (u, v, w) in alg:
                        c = u[i][j] * v[k][l]
                        if c != 0:
                            for x in range(n):
                                for y in range(m):
                                    S[x][y] += c * w[x][y]
                    for x in range(n):
                        for y in range(m):
                            if S[x][y] != (1 if (j == k and x == i and y == l) else 0):
                                return False
    return True

def transform_sc(alg, n, rng):
    """alpha'(A) = alpha(S A T), beta'(B) = beta(T^-1 B), C' = S^-1 C, then scale to (SC)."""
    while True:
        S = [[F(rng.randint(-3, 3)) for _ in range(n)] for _ in range(n)]
        T = [[F(rng.randint(-2, 2)) for _ in range(2)] for _ in range(2)]
        Si, Ti = inv(S), inv(T)
        if Si is None or Ti is None:
            continue
        out = []
        ok = True
        for u, v, w in alg:
            u2 = matmul(matmul(tr(S), u), tr(T))
            if u2[0][0] == 0:
                ok = False; break
            v2 = matmul(tr(Ti), v); w2 = matmul(Si, w)
            s = u2[0][0]
            out.append(([[x / s for x in row] for row in u2], v2, [[x * s for x in row] for row in w2]))
        if ok:
            return out

def preimage(basis, mults, targets, r):
    """{g in span(basis) : mults[i]*g in span(targets[i]) for all i}, as a basis."""
    if not basis:
        return []
    cons = []
    for a, T in zip(mults, targets):
        ann = nullspace(T, r) if T else [[F(int(i == j)) for i in range(r)] for j in range(r)]
        for wv in ann:
            cons.append([sum(wv[t] * a[t] * b[t] for t in range(r)) for b in basis])
    ys = nullspace(cons, len(basis)) if cons else [[F(int(i == j)) for i in range(len(basis))] for j in range(len(basis))]
    return rref([lin(y, basis, r) for y in ys])

def analyse(alg, n, m):
    r = len(alg)
    assert all(u[0][0] == 1 for u, v, w in alg)
    a = [[u[i][0] for u, v, w in alg] for i in range(n)]
    b = [[u[i][1] for u, v, w in alg] for i in range(n)]
    p = [[v[0][k] for u, v, w in alg] for k in range(m)]
    q = [[v[1][k] for u, v, w in alg] for k in range(m)]
    c = [sub(b[i], mul(a[i], b[0])) for i in range(n)]
    Wrows = [[w[x][y] for u, v, w in alg] for x in range(n) for y in range(m)]
    Kp = nullspace(Wrows, r)
    def inK(x): return all(sum(row[t] * x[t] for t in range(r)) == 0 for row in Wrows)
    rk = [rank([u[i] for i in range(n)]) for u, v, w in alg]
    Y = [t for t in range(r) if rk[t] == 1]
    e = sum(rk) - 2 * n * m
    # Psi : K' x K' -> K^Y, (u, s) -> (b0*u - s)|_Y ; columns = basis images
    cols = [[b[0][t] * x[t] for t in Y] for x in Kp] + [[-x[t] for t in Y] for x in Kp]
    rankPsi = rank(cols) if Y else 0
    dimKerPsi = 2 * len(Kp) - rankPsi
    J = rref(q)
    DN = preimage(J, a[1:n], [J] * (n - 1), r)
    V0 = preimage(DN, a[1:n], [DN] * (n - 1), r)
    D1 = preimage(J, [a[1]], [J], r)
    V1 = preimage(D1, [a[1]], [D1], r)
    # coordinates: h = sum y_k q_k, a1*h = sum y'_k q_k ; pi(h) = sum y_k p_k
    def coords(x):
        sol = nullspace([[q[k][t] for k in range(m)] + [-x[t]] for t in range(r)], m + 1)
        sol = [s for s in sol if s[m] != 0]
        assert sol, "not in J"
        s = sol[0]; return [y / s[m] for y in s[:m]]
    def pi(x): return lin(coords(x), p, r)
    checks = dict(u_s_in_K=True, G_zero_on_Y=True, u_s_zero=True, c1_inj_on_D1=True, A6=True)
    for h in D1:
        ah = mul(a[1], h)
        uh = add(sub(pi(ah), mul(a[1], pi(h))), mul(c[1], h))
        sh = sub(mul(b[0], pi(ah)), mul(b[1], pi(h)))
        if not (inK(uh) and inK(sh)): checks['u_s_in_K'] = False
        G = sub(mul(b[0], uh), sh)
        if G != mul(c[1], add(pi(h), mul(b[0], h))) or any(G[t] != 0 for t in Y):
            checks['G_zero_on_Y'] = False
        if any(x != 0 for x in uh + sh): checks['u_s_zero'] = False
    if D1 and rank([mul(c[1], h) for h in D1]) < len(D1): checks['c1_inj_on_D1'] = False
    for v in V1:
        av = mul(a[1], v)
        def F_(h):
            ah = mul(a[1], h)
            uh = add(sub(pi(ah), mul(a[1], pi(h))), mul(c[1], h))
            sh = sub(mul(b[0], pi(ah)), mul(b[1], pi(h)))
            return uh, sh
        u1, s1 = F_(v); u2, s2 = F_(av)
        lhs = mul(mul(c[1], c[1]), v)
        rhs = sub(add(mul(c[1], u1), mul(a[1], sub(mul(b[0], u1), s1))), sub(mul(b[0], u2), s2))
        if lhs != rhs: checks['A6'] = False
    return dict(r=r, dimK=len(Kp), Y=len(Y), e=e, twoK_minus_Y=2 * len(Kp) - len(Y),
                dimKerPsi=dimKerPsi, D1=len(D1), DN=len(DN), V0=len(V0), V1=len(V1), **checks)

def load(path):
    d = json.load(open(path))
    prods = [([[F(x) for x in row] for row in P['u']], [[F(x) for x in row] for row in P['v']],
              [[F(x) for x in row] for row in P['w']]) for P in d['products']]
    return d['n'], d['m'], prods

def split(alg, n, rng):
    t = rng.randrange(len(alg)); u, v, w = alg[t]
    g = [[F(rng.randint(-2, 2)) for _ in range(2)] for _ in range(n)]
    alg = list(alg)
    alg[t] = ([[x + y for x, y in zip(r1, r2)] for r1, r2 in zip(u, g)], v, w)
    alg.append(([[-x for x in row] for row in g], v, w))
    return alg

def pad(alg, n, m, rng):
    """Append a cancelling pair (alpha, beta, C), (alpha, beta, -C); beta has zero q-row,
    so J, D_1 keep their old vectors (extended by zeros) while e grows."""
    u = [[F(rng.randint(-2, 2)) for _ in range(2)] for _ in range(n)]
    u[0][0] = F(1)
    v = [[F(rng.randint(-2, 2)) for _ in range(m)], [F(0)] * m]
    w = [[F(rng.randint(-2, 2)) for _ in range(m)] for _ in range(n)]
    return list(alg) + [(u, v, w), (u, v, [[-x for x in row] for row in w])]

if __name__ == '__main__':
    root, N, seed = sys.argv[1], int(sys.argv[2]), int(sys.argv[3])
    rng = random.Random(seed)
    names = ['3x2x5-r25-hk71', '3x2x6-r30-hk71', '3x2x7-r35-hk71']
    keys = ['r', 'dimK', 'Y', 'e', 'twoK_minus_Y', 'dimKerPsi', 'D1', 'DN', 'V0', 'V1',
            'u_s_in_K', 'G_zero_on_Y', 'u_s_zero', 'c1_inj_on_D1', 'A6']
    print('case', *keys, sep='\t')
    for name in names:
        n, m, alg = load(f'{root}/verfahren/{name}.json')
        assert brent_ok(alg, n, m)
        for variant, nsplit in (('stored', 0), ('split1', 1), ('split3', 3), ('pad', -1)):
            for i in range(N):
                base = alg
                if nsplit < 0:
                    base = pad(base, n, m, rng)
                for _ in range(max(nsplit, 0)):
                    base = split(base, n, rng)
                A = transform_sc(base, n, rng)
                assert brent_ok(A, n, m)
                R = analyse(A, n, m)
                print(f'{name}/{variant}/{i}', *[R[k] for k in keys], sep='\t')
                sys.stdout.flush()
