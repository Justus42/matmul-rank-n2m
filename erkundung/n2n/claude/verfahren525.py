"""Explicit bilinear algorithms for <5,2,5> with 40 products.

Construction (Hopcroft-Kerr type count 2n + 3*n(n-1)/2 = 40 for n = 5), written in the
cyclically equivalent format <n,n,2>: X (n x n) times W (n x 2), Y = X W.
The slice of x_ij is M_ij = sum_k w_jk (x) y_ik, a 2n x 2n matrix (rows: w, cols: y)
with an identity block at (row block j, col block i).
Rank-one matrices used:
  * for each i: P_i1 = e1 (1,-a_i), P_i2 = (a_i,1) e2^T in block (i,i)  (they sum to I);
  * for each pair i<j: three rank-one matrices R spanning, together with the P's,
    the slices M_ji and M_ij (pencil G1 = [[P_i1, I],[0, P_j2]], G2 = [[P_i2, 0],[I, P_j1]],
    det(s G1 + t G2) restricted = -s t (a_i - a_j)(s - t), roots (0:1),(1:0),(1:1)).
The a_i must be pairwise distinct, so the field needs at least n = 5 elements.
The x-forms are then obtained by solving M_ij = sum_k coef R_k.
Output: list of (alpha, beta, C) with alpha a 5x2, beta a 2x5, C a 5x5 coefficient matrix,
meaning A B = sum_t alpha_t(A) beta_t(B) C_t with alpha_t(A) = sum alpha[i][k] A[i][k].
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


def load_gf2(path):
    """Read a GF(2) scheme in bit format (A: i*2+k, B: k*5+j, C: i*5+j)."""
    algo = []
    for line in open(path):
        a, b, c = map(int, line.split())
        alpha = [[(a >> (i * 2 + k)) & 1 for k in range(2)] for i in range(5)]
        beta = [[(b >> (k * 5 + j)) & 1 for j in range(5)] for k in range(2)]
        C = [[(c >> (i * 5 + j)) & 1 for j in range(5)] for i in range(5)]
        algo.append((alpha, beta, C))
    return algo


if __name__ == "__main__":
    from felder import Rationals, GFp
    for F in (Rationals(), GFp(5), GFp(7)):
        algo = construct(F, [F.from_int(a) for a in range(5)])
        print(F.name, len(algo), verify(F, algo))


def standard(F, n=5, m=5):
    """The naive algorithm with 2nm products."""
    algo = []
    for i in range(n):
        for k in range(2):
            for j in range(m):
                al = [[F.one if (a, b) == (i, k) else F.zero for b in range(2)] for a in range(n)]
                be = [[F.one if (a, b) == (k, j) else F.zero for b in range(m)] for a in range(2)]
                C = [[F.one if (a, b) == (i, j) else F.zero for b in range(m)] for a in range(n)]
                algo.append((al, be, C))
    return algo


def bordered44(F):
    """<4,2,4> by the construction (26 products) in rows/cols 0..3, plus the naive
    products for row 4 (10) and for column 4 in rows 0..3 (8): 44 products."""
    small = construct(F, [F.from_int(a) for a in range(4)])
    algo = []
    for al, be, C in small:
        al5 = [list(row) for row in al] + [[F.zero, F.zero]]
        be5 = [list(row) + [F.zero] for row in be]
        C5 = [list(row) + [F.zero] for row in C] + [[F.zero] * 5]
        algo.append((al5, be5, C5))
    for al, be, C in standard(F):
        i = next(a for a in range(5) for b in range(2) if al[a][b] != F.zero)
        j = next(b for a in range(2) for b in range(5) if be[a][b] != F.zero)
        if i == 4 or j == 4:
            algo.append((al, be, C))
    return algo
