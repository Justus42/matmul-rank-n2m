#!/usr/bin/env python3
"""S10-01 cross-check: Lemma (A) dim V_0 <= 2e and inequality (B) e <= 2*delta + 2*eta
on the stored algorithms in verfahren/, after random basis changes and scaling.

Exact arithmetic over Q (fractions.Fraction). No external packages.
Usage: python3 erkundung/s10-01/gegenprobe.py [trials_per_algorithm] [seed]

Notation (see erkundung/s10-01-lemma-ungleichung.md, Section 1):
  scaled algorithm: alpha_t(e_00) = 1 for all t
  a_i(t) = alpha_t(e_{i0}), b_i(t) = alpha_t(e_{i1}), c_i = b_i - a_i*b_0
  p_k(t) = beta_t(e_{0k}), q_k(t) = beta_t(e_{1k})
  W(v) = sum_t v_t C_t, K' = ker W, J = span q_k
  D_N = {g in J : a_i g in J for i = 1..n-1}
  V_0 = {g in D_N : a_i g in D_N for i = 1..n-1}
  V_1 = {g in J : a_1 g in J, a_1^2 g in J}           (V_0 is contained in V_1)
  Y = {t : rank alpha_t = 1}, e = sum_t rank alpha_t - 2nm
  K'' = K' + sum_i a_i K', delta = dim K'' - nm
  M = K[a_1..a_{n-1}] K' (module closure), eta = dim M - dim K''
"""
import json
import random
import sys
from fractions import Fraction as Fr
from pathlib import Path

REPO = Path(__file__).resolve().parents[2]


# ---------------------------------------------------------------- linear algebra over Q

def rref(rows, ncols):
    """Row-reduce a list of rows (lists of Fractions). Returns (reduced rows, pivot columns)."""
    A = [list(r) for r in rows]
    piv = []
    ri = 0
    for c in range(ncols):
        p = None
        for i in range(ri, len(A)):
            if A[i][c] != 0:
                p = i
                break
        if p is None:
            continue
        A[ri], A[p] = A[p], A[ri]
        inv = 1 / A[ri][c]
        A[ri] = [x * inv for x in A[ri]]
        for i in range(len(A)):
            if i != ri and A[i][c] != 0:
                f = A[i][c]
                A[i] = [x - f * y for x, y in zip(A[i], A[ri])]
        piv.append(c)
        ri += 1
        if ri == len(A):
            break
    return A[:ri], piv


def rank(vectors, dim):
    if not vectors:
        return 0
    return len(rref(vectors, dim)[1])


def basis(vectors, dim):
    """A basis (list of vectors) of the span."""
    if not vectors:
        return []
    R, _ = rref(vectors, dim)
    return R


def nullspace(rows, ncols):
    """Basis of {x : rows * x = 0}."""
    if not rows:
        return [[Fr(int(i == j)) for i in range(ncols)] for j in range(ncols)]
    R, piv = rref(rows, ncols)
    free = [c for c in range(ncols) if c not in piv]
    out = []
    for f in free:
        x = [Fr(0)] * ncols
        x[f] = Fr(1)
        for i, pc in enumerate(piv):
            x[pc] = -R[i][f]
        out.append(x)
    return out


def annihilator(B, dim):
    """Rows spanning the annihilator of span(B) (B a list of vectors of length dim)."""
    return nullspace(B, dim)


def in_span(v, B, dim):
    return rank(B + [v], dim) == rank(B, dim)


def mul(a, v):
    return [x * y for x, y in zip(a, v)]


def comb(coeffs, B, dim):
    out = [Fr(0)] * dim
    for c, b in zip(coeffs, B):
        if c != 0:
            out = [x + c * y for x, y in zip(out, b)]
    return out


def preimage(X, conds, dim):
    """{g in span(X) : for each (a, Y): a*g in span(Y)}. X, Y given as bases."""
    if not X:
        return []
    rows = []
    for a, Y in conds:
        ann = annihilator(Y, dim)
        for w in ann:
            # w . (a * sum c_j X_j) = sum_j c_j (w . a*X_j)
            rows.append([sum(wi * ai * xi for wi, ai, xi in zip(w, a, x)) for x in X])
    if not rows:
        return list(X)
    N = nullspace(rows, len(X))
    return basis([comb(c, X, dim) for c in N], dim)


# ---------------------------------------------------------------- algorithms

def load(path):
    d = json.loads(Path(path).read_text())
    n, k, m, r = d["n"], d["k"], d["m"], d["rank"]
    assert k == 2
    P = []
    for pr in d["products"]:
        u = [[Fr(x) for x in row] for row in pr["u"]]
        v = [[Fr(x) for x in row] for row in pr["v"]]
        w = [[Fr(x) for x in row] for row in pr["w"]]
        P.append((u, v, w))
    return n, m, r, P


def matmul(A, B):
    return [[sum(A[i][l] * B[l][j] for l in range(len(B))) for j in range(len(B[0]))]
            for i in range(len(A))]


def transpose(A):
    return [list(r) for r in zip(*A)]


def inverse(A):
    n = len(A)
    M = [list(A[i]) + [Fr(int(i == j)) for j in range(n)] for i in range(n)]
    R, piv = rref(M, 2 * n)
    if piv[:n] != list(range(n)):
        return None
    return [row[n:] for row in R]


def brent_ok(n, m, P):
    for i in range(n):
        for j in range(2):
            for j2 in range(2):
                for l in range(m):
                    for i3 in range(n):
                        for l3 in range(m):
                            s = sum(u[i][j] * v[j2][l] * w[i3][l3] for u, v, w in P)
                            want = 1 if (j == j2 and i == i3 and l == l3) else 0
                            if s != want:
                                return False
    return True


def change(P, S, T):
    """alpha'(A) = alpha(S A T), beta'(B) = beta(T^-1 B), C' = S^-1 C."""
    Si, Ti = inverse(S), inverse(T)
    St, Tt, Tit = transpose(S), transpose(T), transpose(Ti)
    return [(matmul(matmul(St, u), Tt), matmul(Tit, v), matmul(Si, w)) for u, v, w in P]


def scale(P):
    out = []
    for u, v, w in P:
        s = u[0][0]
        assert s != 0
        out.append(([[x / s for x in row] for row in u], v, [[x * s for x in row] for row in w]))
    return out


# ---------------------------------------------------------------- invariants

def invariants(n, m, r, P):
    a = [[u[i][0] for u, _, _ in P] for i in range(n)]
    b = [[u[i][1] for u, _, _ in P] for i in range(n)]
    c = [[b[i][t] - a[i][t] * b[0][t] for t in range(r)] for i in range(n)]
    p = [[v[0][k] for _, v, _ in P] for k in range(m)]
    q = [[v[1][k] for _, v, _ in P] for k in range(m)]
    assert all(x == 1 for x in a[0])
    # W as (nm) x r matrix, K' = ker W
    Wrows = [[w[i][l] for _, _, w in P] for i in range(n) for l in range(m)]
    Kp = nullspace(Wrows, r)
    dimKp = len(Kp)
    assert dimKp == r - n * m
    J = basis(q, r)
    assert len(J) == m
    # ranks of alpha_t
    rk = [rank([list(row) for row in u], 2) for u, _, _ in P]
    Y = [t for t in range(r) if rk[t] == 1]
    e = sum(rk) - 2 * n * m
    assert e == 2 * dimKp - len(Y)
    # D_N, V_0, V_1
    DN = preimage(J, [(a[i], J) for i in range(1, n)], r)
    V0 = preimage(DN, [(a[i], DN) for i in range(1, n)], r)
    a1sq = mul(a[1], a[1])
    V1 = preimage(J, [(a[1], J), (a1sq, J)], r)
    # K'', M
    Kpp = basis(Kp + [mul(a[i], x) for i in range(1, n) for x in Kp], r)
    M = list(Kpp)
    while True:
        M2 = basis(M + [mul(a[i], x) for i in range(1, n) for x in M], r)
        if len(M2) == len(M):
            break
        M = M2
    delta = len(Kpp) - n * m
    eta = len(M) - len(Kpp)
    # (FE)
    pts = [tuple(a[i][t] for i in range(1, n)) for t in range(r)]
    fe = True
    for t in range(r):
        for t2 in range(t + 1, r):
            if pts[t] == pts[t2]:
                same = P[t][0] == P[t2][0]
                both1 = rk[t] == 1 and rk[t2] == 1
                if not (same or both1):
                    fe = False
    # step 1: dim D = e, D = {(u,t) in K'xK' : (b_0 u - t)|_Y = 0}
    Dvecs = []
    for x in Kp:
        Dvecs.append([b[0][s] * x[s] for s in Y])
    for x in Kp:
        Dvecs.append([-x[s] for s in Y])
    rkPsi = rank(Dvecs, len(Y)) if Y else 0
    dimD = 2 * dimKp - rkPsi
    # step 4: c_1 injective on D_1 = J cap a_1^{-1} J
    D1 = preimage(J, [(a[1], J)], r)
    cinj = rank([mul(c[1], h) for h in D1], r) == len(D1)
    # steps 2 and 3 on a basis of V_1
    Kpp_check = True
    ident = True
    # pi: J -> K^r, q_k -> p_k
    Qmat = [list(col) for col in zip(*q)]  # r x m

    def coords(h):
        rows = [Qmat[s] + [h[s]] for s in range(r)]
        R, piv = rref(rows, m + 1)
        assert m not in piv
        y = [Fr(0)] * m
        for i, pc in enumerate(piv):
            y[pc] = R[i][m]
        return y

    def pi(h):
        return comb(coords(h), p, r)

    def F(h):
        ah = mul(a[1], h)
        u_ = [x - y + z for x, y, z in zip(pi(ah), mul(a[1], pi(h)), mul(c[1], h))]
        t_ = [x - y for x, y in zip(mul(b[0], pi(ah)), mul(b[1], pi(h)))]
        return u_, t_

    def G(ut):
        u_, t_ = ut
        return [x - y for x, y in zip(mul(b[0], u_), t_)]

    images = []
    for v in V1:
        uv, tv = F(v)
        for x in (uv, tv):
            if not in_span(x, Kp, r):
                Kpp_check = False
        if any(G((uv, tv))[s] != 0 for s in Y):
            Kpp_check = False
        av = mul(a[1], v)
        lhs = mul(mul(c[1], c[1]), v)
        rhs = [x + y - z for x, y, z in zip(mul(c[1], uv), mul(a[1], G((uv, tv))), G(F(av)))]
        if lhs != rhs:
            ident = False
    return dict(r=r, n=n, m=m, dimKp=dimKp, Y=len(Y), e=e, dimDN=len(DN), dimV0=len(V0),
                dimV1=len(V1), dimKpp=len(Kpp), dimM=len(M), delta=delta, eta=eta, FE=fe,
                dimD=dimD, cinj=cinj, step2=Kpp_check, step3=ident)


def split(P, n, m, rng, count):
    """Replace product t by (alpha_t + gamma) beta_t C_t and (-gamma) beta_t C_t, gamma a random
    form; the result is again an algorithm (one product longer per split)."""
    P = list(P)
    for _ in range(count):
        t = rng.randrange(len(P))
        u, v, w = P[t]
        g = [[Fr(rng.randint(-2, 2)) for _ in range(2)] for _ in range(n)]
        P[t] = ([[x + y for x, y in zip(ru, rg)] for ru, rg in zip(u, g)], v, w)
        P.append(([[-y for y in rg] for rg in g], v, w))
    return P


def lagrange(mm, roots):
    """<3,2,mm> by interpolation at the six distinct rational points `roots` (one block per
    output column): u(x) = (x^2, x, 1), v(x) = (x^3, 1); the entries of u(x)v(x) are the
    monomials of degree 0..5. alpha_t(A) = lambda_A(P(X)/(X - t)), beta_t(B) = v(t) B (column l),
    C_t = u(t)/P'(t) in column l."""
    assert len(roots) == 6
    # monomial degree of entry (i, j) of u v: u_i = x^(2-i), v_j = x^(3(1-j))
    deg = [[(2 - i) + 3 * (1 - j) for j in range(2)] for i in range(3)]
    P = []
    for l in range(mm):
        for t in roots:
            # coefficients of P(X)/(X - t) = prod_{s != t} (X - s)
            poly = [Fr(1)]
            for s in roots:
                if s != t:
                    poly = [Fr(0)] + poly
                    for i in range(len(poly) - 1):
                        poly[i] -= s * poly[i + 1]
            dP = Fr(1)
            for s in roots:
                if s != t:
                    dP *= (t - s)
            u = [[poly[deg[i][j]] for j in range(2)] for i in range(3)]
            v = [[Fr(0)] * mm for _ in range(2)]
            v[0][l] = Fr(t) ** 3
            v[1][l] = Fr(1)
            w = [[Fr(0)] * mm for _ in range(3)]
            for i in range(3):
                w[i][l] = Fr(t) ** (2 - i) / dP
            P.append((u, v, w))
    return P


def standard(n, m):
    """The standard algorithm of length 2nm: alpha = e_ij, beta = e_jl, C = e_il."""
    P = []
    for i in range(n):
        for j in range(2):
            for l in range(m):
                u = [[Fr(int((a, b) == (i, j))) for b in range(2)] for a in range(n)]
                v = [[Fr(int((a, b) == (j, l))) for b in range(m)] for a in range(2)]
                w = [[Fr(int((a, b) == (i, l))) for b in range(m)] for a in range(n)]
                P.append((u, v, w))
    return P


def rand_inv(n, rng, lo=-3, hi=3):
    while True:
        A = [[Fr(rng.randint(lo, hi)) for _ in range(n)] for _ in range(n)]
        if inverse(A) is not None:
            return A


def main():
    trials = int(sys.argv[1]) if len(sys.argv) > 1 else 10
    seed = int(sys.argv[2]) if len(sys.argv) > 2 else 20261130
    rng = random.Random(seed)
    files = sorted((REPO / "verfahren").glob("*.json"))
    cases = []
    for f in files:
        n, m, r, P = load(f)
        cases.append((f.name, n, m, P))
    for f in files:
        n, m, r, P = load(f)
        for cnt in (1, 3):
            cases.append((f.name + f"+split{cnt}", n, m, split(P, n, m, rng, cnt)))
    for nn, mm in ((3, 2), (3, 3), (4, 2)):
        cases.append((f"standard-{nn}x2x{mm}", nn, mm, standard(nn, mm)))
        cases.append((f"standard-{nn}x2x{mm}+split2", nn, mm, split(standard(nn, mm), nn, mm, rng, 2)))
    for mm in (1, 2):
        cases.append((f"lagrange-m{mm}", 3, mm, lagrange(mm, [Fr(x) for x in range(6)])))
    print(f"seed={seed} trials={trials}")
    print("file|trial|n|m|r|dimK'|Y|e|dimD_N|dimV_0|dimV_1|2e|dimK''|delta|dimM|eta|2d+2eta|FE"
          "|dimD=e|c1inj|step2|step3|A:V0<=2e|A':V1<=2e|B:e<=2d+2eta")
    viol = 0
    for name, n, m, P in cases:
        r = len(P)
        assert brent_ok(n, m, P), name
        done = 0
        att = 0
        while done < trials and att < 50 * trials:
            att += 1
            lo = -2 if att % 2 else -3
            S, T = rand_inv(n, rng, lo, -lo), rand_inv(2, rng, lo, -lo)
            Q = change(P, S, T)
            if any(u[0][0] == 0 for u, _, _ in Q):
                continue
            Q = scale(Q)
            assert brent_ok(n, m, Q)
            d = invariants(n, m, r, Q)
            A = d["dimV0"] <= 2 * d["e"]
            A1 = d["dimV1"] <= 2 * d["e"]
            B = d["e"] <= 2 * d["delta"] + 2 * d["eta"]
            ok_steps = d["dimD"] == d["e"] and d["cinj"] and d["step2"] and d["step3"]
            if not (A and A1 and ok_steps and (B or not d["FE"])):
                viol += 1
            print("|".join(str(x) for x in [
                name, done, n, m, r, d["dimKp"], d["Y"], d["e"], d["dimDN"], d["dimV0"],
                d["dimV1"], 2 * d["e"], d["dimKpp"], d["delta"], d["dimM"], d["eta"],
                2 * d["delta"] + 2 * d["eta"], d["FE"], d["dimD"] == d["e"], d["cinj"],
                d["step2"], d["step3"], A, A1, B]))
            done += 1
    print(f"violations={viol}")


if __name__ == "__main__":
    main()
