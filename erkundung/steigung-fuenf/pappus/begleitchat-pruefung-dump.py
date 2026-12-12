"""Independent check (Begleitchat) of <3,2,m> schemes in Codex' --dump format (one term per line: A 3x2, B 2xm, C 3xm,
row-wise flattened, one digit per entry). Fields GF(3) and GF(4) (digits 2 = X, 3 = X+1, X^2 = X + 1).
Algorithm reading: Z[k][l] = sum_t C_t[k][l] * <A_t, X> * <B_t, Y>; checks Z = XY on all pairs of matrix units
and on random matrices; reports factor ranks and Delta_A, Delta_B."""
import sys, random
def field(q):
    if q == 3:
        return (lambda a, b: (a + b) % 3), (lambda a, b: a * b % 3), (lambda a: (-a) % 3)
    mul = [[0] * 4 for _ in range(4)]
    exp = [1, 2, 3]  # powers of X: 1, X, X+1
    for i in range(1, 4):
        for j in range(1, 4):
            mul[i][j] = exp[(exp.index(i) + exp.index(j)) % 3]
    return (lambda a, b: a ^ b), (lambda a, b: mul[a][b]), (lambda a: a)
def check(lines, q, m):
    add, mul, neg = field(q)
    T = []
    for ln in lines:
        a, b, c = ln.split()
        assert len(a) == 6 and len(b) == 2 * m and len(c) == 3 * m
        A = [[int(a[2 * i + j]) for j in range(2)] for i in range(3)]
        B = [[int(b[m * i + j]) for j in range(m)] for i in range(2)]
        C = [[int(c[m * i + j]) for j in range(m)] for i in range(3)]
        T.append((A, B, C))
    def dot(U, X):
        s = 0
        for ru, rx in zip(U, X):
            for u, x in zip(ru, rx): s = add(s, mul(u, x))
        return s
    def alg(X, Y):
        Z = [[0] * m for _ in range(3)]
        for A, B, C in T:
            p = mul(dot(A, X), dot(B, Y))
            if p:
                for i in range(3):
                    for j in range(m): Z[i][j] = add(Z[i][j], mul(p, C[i][j]))
        return Z
    def prod(X, Y):
        Z = [[0] * m for _ in range(3)]
        for i in range(3):
            for j in range(m):
                s = 0
                for l in range(2): s = add(s, mul(X[i][l], Y[l][j]))
                Z[i][j] = s
        return Z
    bad = 0
    for i in range(3):
        for j in range(2):
            for b in range(2):
                for l in range(m):
                    X = [[int((x, y) == (i, j)) for y in range(2)] for x in range(3)]
                    Y = [[int((x, y) == (b, l)) for y in range(m)] for x in range(2)]
                    bad += alg(X, Y) != prod(X, Y)
    rnd = random.Random(7); badr = 0
    for _ in range(100):
        X = [[rnd.randrange(q) for _ in range(2)] for _ in range(3)]
        Y = [[rnd.randrange(q) for _ in range(m)] for _ in range(2)]
        badr += alg(X, Y) != prod(X, Y)
    def rk2(M):  # rank of a matrix with 2 rows or 2 columns: 0, 1 or 2 via 2x2 minors
        if not any(any(r) for r in M): return 0
        R = len(M); Cn = len(M[0])
        for i in range(R):
            for h in range(i + 1, R):
                for j in range(Cn):
                    for l in range(j + 1, Cn):
                        if add(mul(M[i][j], M[h][l]), neg(mul(M[i][l], M[h][j]))): return 2
        return 1
    cnt = {}
    for A, B, C in T:
        k = (rk2(A), rk2(B)); cnt[k] = cnt.get(k, 0) + 1
    r = len(T); lA = sum(v for (a, b), v in cnt.items() if a == 2); lB = sum(v for (a, b), v in cnt.items() if b == 2)
    print(f'GF({q}) m={m} r={r} 5m-r={5*m-r} unit-pair checks {6*2*m} failed {bad} random failed {badr} types {sorted(cnt.items())} Delta_A {r+lA-6*m} Delta_B {r+lB-6*m}')
if __name__ == '__main__':
    path, label, q, m, r = sys.argv[1], sys.argv[2], int(sys.argv[3]), int(sys.argv[4]), int(sys.argv[5])
    L = open(path).read().splitlines()
    i = next(k for k, s in enumerate(L) if s.split()[:2] == [label, str(q)])
    check([s for s in L[i + 1:i + 2 + r] if not s.startswith("Brent")][:r], q, m)
