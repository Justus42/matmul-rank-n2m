"""Check of two claims from the Gemini reading of the M2 report (HK5-HK8, exact mod p).

Claim 1: under a generic inner basis change H, the alternating cross operator
D_t = A_t (H J H^-1) B_t has no zero columns (z_x = 0); since Delta_A = Delta_B = 0
for HK, M2.1 then forces k_x = r - 3m - rho_x = 0.
Claim 2: D_M for M in sl2 satisfies D_M E = tr(M) I = 0; ranks of D_M for the
nilpotent family M(z) = [[-z,1],[-z^2,z]], its derivative and a random sl2 element.
Also: rho_11 <= rank of the Y_A columns <= r - 3m - u_A (u_A = relations among the
outputs of rank-2 A terms).
"""
import json, random, sys

P = 101
random.seed(1)


def rank(rows, p=P):
    a = [[x % p for x in r] for r in rows]
    k = 0
    ncol = len(a[0]) if a else 0
    for j in range(ncol):
        piv = next((i for i in range(k, len(a)) if a[i][j]), None)
        if piv is None:
            continue
        a[k], a[piv] = a[piv], a[k]
        inv = pow(a[k][j], p - 2, p)
        a[k] = [x * inv % p for x in a[k]]
        for i in range(len(a)):
            if i != k and a[i][j]:
                t = a[i][j]
                a[i] = [(x - t * y) % p for x, y in zip(a[i], a[k])]
        k += 1
    return k


def load(m):
    d = json.load(open(f"verfahren/3x2x{m}-r{5*m}-hk71.json"))
    return [([[int(x) for x in r] for r in t["u"]], [[int(x) for x in r] for r in t["v"]],
             [[int(x) for x in r] for r in t["w"]]) for t in d["products"]]


def col(A, M, B, m):
    # (A M B) flattened over 3 x m
    AM = [[sum(A[i][a] * M[a][b] for a in range(2)) % P for b in range(2)] for i in range(3)]
    return [sum(AM[i][b] * B[b][j] for b in range(2)) % P for i in range(3) for j in range(m)]


def inv2(H):
    det = (H[0][0] * H[1][1] - H[0][1] * H[1][0]) % P
    di = pow(det, P - 2, P)
    return [[H[1][1] * di % P, -H[0][1] * di % P], [-H[1][0] * di % P, H[0][0] * di % P]]


def mul(X, Y):
    return [[sum(X[i][k] * Y[k][j] for k in range(2)) % P for j in range(2)] for i in range(2)]


J = [[0, 1], [-1, 0]]
for m in (5, 6, 7, 8):
    T = load(m)
    r = len(T)
    # Brent identity check
    for i in range(3):
        for a in range(2):
            for b in range(2):
                for j in range(m):
                    for k in range(3 * m):
                        s = sum(A[i][a] * B[b][j] * C[k // m][k % m] for A, B, C in T)
                        assert (s - (a == b and k == i * m + j)) % P == 0
    out = [[c for row in C for c in row] for _, _, C in T]
    assert rank(out) == 3 * m
    res = []
    for name, M in [("J", J)]:
        D = [col(A, M, B, m) for A, B, _ in T]
        res.append((name, rank(D), sum(1 for c in D if not any(c))))
    for trial in range(3):
        while True:
            H = [[random.randrange(P) for _ in range(2)] for _ in range(2)]
            if (H[0][0] * H[1][1] - H[0][1] * H[1][0]) % P:
                break
        M = mul(mul(H, J), inv2(H))
        D = [col(A, M, B, m) for A, B, _ in T]
        res.append((f"HJH^-1#{trial}", rank(D), sum(1 for c in D if not any(c))))
    z = random.randrange(1, P)
    Mz = [[-z, 1], [-z * z, z]]
    M1 = [[-1, 0], [-2 * z, 1]]
    x, y, w = (random.randrange(P) for _ in range(3))
    Ms = [[x, y], [w, -x]]
    for name, M in [("M(z)", Mz), ("M'(z)", M1), ("sl2 random", Ms)]:
        D = [col(A, M, B, m) for A, B, _ in T]
        # D_M E = tr(M) I = 0: sum_t D_t (x) c_t must vanish
        for i in range(3 * m):
            for k in range(3 * m):
                assert sum(D[t][i] * out[t][k] for t in range(r)) % P == 0
        res.append((name, rank(D), sum(1 for c in D if not any(c))))
    # coupling rho_11 <= r - 3m - u_A
    rkA = [rank(A) for A, _, _ in T]
    rkB = [rank(B) for _, B, _ in T]
    Om = [t for t in range(r) if rkA[t] == 2]
    uA = len(Om) - rank([out[t] for t in Om]) if Om else 0
    D = [col(A, J, B, m) for A, B, _ in T]
    rho11 = rank([D[t] for t in range(r) if rkA[t] == 1 and rkB[t] == 1])
    rhoY = rank([D[t] for t in range(r) if rkA[t] == 1])
    print(f"HK{m}: r-3m={r-3*m} uA={uA} rho11={rho11} rhoY={rhoY} bound={r-3*m-uA}")
    for name, rk, zc in res:
        print(f"   {name:14s} rank={rk:3d} k={r-3*m-rk:3d} zero_cols={zc}")
