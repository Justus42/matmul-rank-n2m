"""Explicit bilinear algorithms for <n,2,m> (n <= m), generalising the construction of
../nachtrag-allgemein/verfahren_nn.py (square case).

Format <n,2,m> written as  sum_{j,k,i} A_jk (x) B_ki (x) C_ji  with w-blocks j in [n]
(A side) and y-blocks i in [m] (B side).  The slice of C_ji is the identity block at
(w-block j, y-block i) of a 2n x 2m matrix.  Rank-one matrices:
  * D-edges: for every y-block i one edge (sigma(i), i), sigma(i) = i mod n, carrying the two
    rank-one matrices P1 = e1 (1,-a), P2 = (a,1) e2^T with its own value a (pairwise distinct);
  * gadgets: for D-edges (a,b), (c,d) with a != c the two cross slices (a,d), (c,b) are covered
    by three rank-one matrices (pencil G1 = [[P_ab1, I],[0, P_cd2]], G2 = [[P_ab2, 0],[I, P_cd1]],
    roots (0:1), (1:0), (1:1));
  * every remaining slice costs two rank-one matrices.
For n = m this is the construction with (3n^2+n)/2 products; for m > n it is not optimal
(<5,2,6>: 50, <5,2,8>: 67 products; Hopcroft-Kerr: 48, 64).  Needs m pairwise distinct a's.
"""
import os
import sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "nachtrag-allgemein"))
from felder import rref, nullspace, transpose  # noqa: E402


def _colspace(F, M):
    return rref(F, transpose(M))[0]


def _intersect(F, U, V, n):
    m = [list(u) for u in U] + [[F.neg(x) for x in v] for v in V]
    ns = nullspace(F, transpose(m), ncols=len(m))
    out = []
    for c in ns:
        vec = [F.zero] * n
        for coef, u in zip(c[:len(U)], U):
            vec = [F.add(x, F.mul(coef, y)) for x, y in zip(vec, u)]
        out.append(vec)
    return rref(F, out)[0] if out else []


def construct(F, n, m, alphas):
    assert n <= m and len(alphas) == m
    NW, NY = 2 * n, 2 * m
    one, zero = F.one, F.zero
    sigma = [i % n for i in range(m)]
    dedges = {(sigma[i], i): alphas[i] for i in range(m)}

    def P(a):
        return ([one, zero], [one, F.neg(a)]), ([a, one], [zero, one])

    def embw(vec2, j):
        v = [zero] * NW
        v[2 * j], v[2 * j + 1] = vec2
        return v

    def emby(vec2, i):
        v = [zero] * NY
        v[2 * i], v[2 * i + 1] = vec2
        return v

    def mat(entries):  # entries: list of (wblock, yblock, 2x2)
        M = [[zero] * NY for _ in range(NW)]
        for j, i, B in entries:
            for s in range(2):
                for t in range(2):
                    M[2 * j + s][2 * i + t] = F.add(M[2 * j + s][2 * i + t], B[s][t])
        return M

    outer = lambda u, v: [[F.mul(x, y) for y in v] for x in u]
    I2 = [[one, zero], [zero, one]]
    rank1 = []
    for (j, i), a in dedges.items():
        for u, v in P(a):
            rank1.append((embw(u, j), emby(v, i)))
    covered = set(dedges)
    # gadgets: for each unordered pair of w-blocks {a, c}
    for a in range(n):
        for c in range(a + 1, n):
            ds = [i for i in range(m) if sigma[i] == c]   # y-blocks with D-edge to c
            bs = [i for i in range(m) if sigma[i] == a]   # y-blocks with D-edge to a
            for d, b in zip(ds, bs):
                (Pab1, Pab2), (Pcd1, Pcd2) = P(dedges[(a, b)]), P(dedges[(c, d)])
                o = lambda uv: outer(uv[0], uv[1])
                G1 = mat([(a, b, o(Pab1)), (a, d, I2), (c, d, o(Pcd2))])
                G2 = mat([(a, b, o(Pab2)), (c, b, I2), (c, d, o(Pcd1))])
                roots = [(zero, one), (one, zero), (one, one)]
                Zs = [[[F.add(F.mul(s, x), F.mul(t, y)) for x, y in zip(r1, r2)]
                       for r1, r2 in zip(G1, G2)] for s, t in roots]
                cols = [_colspace(F, Z) for Z in Zs]
                rows = [_colspace(F, transpose(Z)) for Z in Zs]
                for k in range(3):
                    o2 = [x for x in range(3) if x != k]
                    bu = _intersect(F, cols[o2[0]], cols[o2[1]], NW)
                    bv = _intersect(F, rows[o2[0]], rows[o2[1]], NY)
                    assert len(bu) == 1 and len(bv) == 1
                    rank1.append((bu[0], bv[0]))
                covered |= {(a, d), (c, b)}
    for j in range(n):
        for i in range(m):
            if (j, i) not in covered:
                rank1.append((embw([one, zero], j), emby([one, zero], i)))
                rank1.append((embw([zero, one], j), emby([zero, one], i)))
    r = len(rank1)
    vecR = [[F.mul(u[s], v[t]) for s in range(NW) for t in range(NY)] for (u, v) in rank1]
    Amat = transpose(vecR)
    algo_C = {}
    for j in range(n):
        for i in range(m):
            M = mat([(j, i, I2)])
            rhs = [M[s][t] for s in range(NW) for t in range(NY)]
            R, piv = rref(F, [row + [x] for row, x in zip(Amat, rhs)])
            assert r not in piv, "slice not in span"
            sol = [zero] * r
            for row, cc in zip(R, piv):
                sol[cc] = row[r]
            algo_C[(j, i)] = sol
    algo = []
    for t, (u, v) in enumerate(rank1):
        alpha = [[u[2 * j + k] for k in range(2)] for j in range(n)]
        beta = [[v[2 * i + k] for i in range(m)] for k in range(2)]
        C = [[algo_C[(j, i)][t] for i in range(m)] for j in range(n)]
        algo.append((alpha, beta, C))
    return algo


def verify(F, algo, n, m):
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


if __name__ == "__main__":
    from felder import Rationals
    Q = Rationals()
    for n, m in ((5, 5), (5, 6), (5, 8)):
        algo = construct(Q, n, m, [Q.from_int(a) for a in range(m)])
        print(n, m, len(algo), verify(Q, algo, n, m))
