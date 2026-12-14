"""Explicit bilinear algorithms for <n,2,n> with 2n + 3n(n-1)/2 = (3n^2 + n)/2 products
(Hopcroft-Kerr count; n = 6 gives 57).  Same construction as in
erkundung/n2n/claude/verfahren525.py (branch of PR #1116), here used for general n.

Construction, written in the cyclically equivalent format <n,n,2>: X (n x n) times W (n x 2).
The slice of x_ij is M_ij = sum_k w_jk (x) y_ik (identity block at row block j, col block i).
Rank-one matrices: for each i, P_i1 = e1 (1,-a_i) and P_i2 = (a_i,1) e2^T in block (i,i);
for each pair i<j, three rank-one matrices from the pencil
G1 = [[P_i1, I],[0, P_j2]], G2 = [[P_i2, 0],[I, P_j1]] (roots (0:1),(1:0),(1:1)).
Needs n pairwise distinct a_i, i.e. a field with at least n elements.
Output: list of (alpha, beta, C) with A B = sum_t alpha_t(A) beta_t(B) C_t.
"""
from felder import rref, rank, nullspace, transpose, matmul


def _block(F, n, bi, bj, M2):
    Z = [[F.zero] * (2 * n) for _ in range(2 * n)]
    for a in range(2):
        for b in range(2):
            Z[2 * bi + a][2 * bj + b] = M2[a][b]
    return Z


def _outer(F, u, v):
    return [[F.mul(x, y) for y in v] for x in u]


def _colspace(F, M):
    R, piv = rref(F, transpose(M))
    return R  # rows spanning the column space of M


def _intersect(F, U, V, n):
    # U, V: lists of row vectors spanning subspaces of F^n; return basis of intersection
    m = [list(u) for u in U] + [[F.neg(x) for x in v] for v in V]
    ns = nullspace(F, transpose(m), ncols=len(m))
    out = []
    for c in ns:
        vec = [F.zero] * n
        for coef, u in zip(c[:len(U)], U):
            vec = [F.add(x, F.mul(coef, y)) for x, y in zip(vec, u)]
        out.append(vec)
    R, _ = rref(F, out) if out else ([], [])
    return R


def construct(F, alphas):
    n = len(alphas)
    N = 2 * n
    one, zero = F.one, F.zero
    rank1 = []  # list of (u, v) with R = u v^T, u,v in F^{2n}

    def P(a):
        P1 = ([one, zero], [one, F.neg(a)])
        P2 = ([a, one], [zero, one])
        return P1, P2

    def emb(vec2, blk):
        v = [zero] * N
        v[2 * blk], v[2 * blk + 1] = vec2
        return v

    for i in range(n):
        for (u, v) in P(alphas[i]):
            rank1.append((emb(u, i), emb(v, i)))
    for i in range(n):
        for j in range(i + 1, n):
            (Pi1, Pi2), (Pj1, Pj2) = P(alphas[i]), P(alphas[j])
            m = lambda uv: _outer(F, uv[0], uv[1])
            I2 = [[one, zero], [zero, one]]
            G1 = _add(F, _add(F, _block(F, n, i, i, m(Pi1)), _block(F, n, i, j, I2)),
                      _block(F, n, j, j, m(Pj2)))
            G2 = _add(F, _add(F, _block(F, n, i, i, m(Pi2)), _block(F, n, j, i, I2)),
                      _block(F, n, j, j, m(Pj1)))
            roots = [(zero, one), (one, zero), (one, one)]
            Zs = [_add(F, _scale(F, s, G1), _scale(F, t, G2)) for s, t in roots]
            cols = [_colspace(F, Z) for Z in Zs]
            rows = [_colspace(F, transpose(Z)) for Z in Zs]
            for k in range(3):
                o = [x for x in range(3) if x != k]
                bu = _intersect(F, cols[o[0]], cols[o[1]], N)
                bv = _intersect(F, rows[o[0]], rows[o[1]], N)
                assert len(bu) == 1 and len(bv) == 1, (i, j, k, len(bu), len(bv))
                rank1.append((bu[0], bv[0]))
    r = len(rank1)
    # solve M_ij = sum_k coef_k R_k for all i,j
    vecR = [[F.mul(u[a], v[b]) for a in range(N) for b in range(N)] for (u, v) in rank1]
    Amat = transpose(vecR)  # N^2 x r
    coefs = {}
    for i in range(n):
        for j in range(n):
            M = _block(F, n, j, i, [[one, zero], [zero, one]])
            rhs = [M[a][b] for a in range(N) for b in range(N)]
            aug = [row + [x] for row, x in zip(Amat, rhs)]
            R, piv = rref(F, aug)
            assert r not in piv, "slice not in span"
            sol = [zero] * r
            for row, c in zip(R, piv):
                sol[c] = row[r]
            coefs[(i, j)] = sol
    # translate to <n,2,n>: A_{jk} <-> w_{jk} (rows of R side), B_{ki} <-> y_{ik}, C_{ji} <-> x_ij
    algo = []
    for t, (u, v) in enumerate(rank1):
        alpha = [[u[2 * j + k] for k in range(2)] for j in range(n)]
        beta = [[v[2 * i + k] for i in range(n)] for k in range(2)]
        C = [[coefs[(i, j)][t] for i in range(n)] for j in range(n)]
        algo.append((alpha, beta, C))
    return algo


def _add(F, A, B):
    return [[F.add(x, y) for x, y in zip(r, s)] for r, s in zip(A, B)]


def _scale(F, c, A):
    return [[F.mul(c, x) for x in r] for r in A]


def verify(F, algo, n=5, m=5):
    """Check sum_t alpha_t (x) beta_t (x) C_t equals the <n,2,m> tensor."""
    for i in range(n):
        for k in range(2):
            for k2 in range(2):
                for j in range(m):
                    S = [[F.zero] * m for _ in range(n)]
                    for alpha, beta, C in algo:
                        c = F.mul(alpha[i][k], beta[k2][j])
                        if not F.is_zero(c):
                            S = [[F.add(x, F.mul(c, y)) for x, y in zip(r1, r2)]
                                 for r1, r2 in zip(S, C)]
                    for a in range(n):
                        for b in range(m):
                            want = F.one if (k == k2 and a == i and b == j) else F.zero
                            if S[a][b] != want:
                                return False
    return True

