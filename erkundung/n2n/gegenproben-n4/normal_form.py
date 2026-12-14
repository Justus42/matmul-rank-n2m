#!/usr/bin/env python3
"""Numeric probe of the normal form of section 2 on a true decomposition of <4,2,m>.

Outside the stages, unverified, no status.

Companion to erkundung/n2n/chatgpt-n4-beweisfassung.md, section 2. The script
reads a decomposition in the format of verfahren/README.md, specialises the
transcendental z to a random element of F_p (p = 2^31 - 1), builds a, b, W, J,
Q = ker W / J, F_1, F_2, F_3, L and the skew augmentation H exactly as in the
write-up, and compares the resulting ranks with

    dim Q = r - 5m,
    Yang's equation (1):  3m + h <= l + 3 dim Q,
    (S_t), (S), (BS), rho >= 3, the bounds for s, and (K5).

A random specialisation can only lower ranks on a thin set of z; two seeds are
run to make an accident visible. This is a plausibility check of conventions,
not a verification of any statement for m = 6..9.

Usage:  python3 normal_form.py PATH/TO/4x2xM-decomposition.json [SEED ...]
Exit code 0 if all comparisons hold, 1 otherwise. Standard library only.
"""
import json
import random
import sys

P = 2147483647


def _eliminate(rows, ncol):
    """Reduced row echelon form modulo P. Returns (matrix, pivot columns)."""
    mat = [[x % P for x in row] for row in rows]
    pivots = []
    rk = 0
    for c in range(ncol):
        piv = next((i for i in range(rk, len(mat)) if mat[i][c]), None)
        if piv is None:
            continue
        mat[rk], mat[piv] = mat[piv], mat[rk]
        inv = pow(mat[rk][c], P - 2, P)
        mat[rk] = [x * inv % P for x in mat[rk]]
        for i in range(len(mat)):
            if i != rk and mat[i][c]:
                f = mat[i][c]
                mat[i] = [(x - f * y) % P for x, y in zip(mat[i], mat[rk])]
        pivots.append(c)
        rk += 1
    return mat, pivots


def rank(rows):
    """Rank modulo P of a list of vectors."""
    if not rows:
        return 0
    return len(_eliminate(rows, len(rows[0]))[1])


def nullspace(rows, ncol):
    """Basis of {x : rows * x = 0} modulo P."""
    mat, pivots = _eliminate(rows, ncol)
    basis = []
    for f in (c for c in range(ncol) if c not in pivots):
        vec = [0] * ncol
        vec[f] = 1
        for i, c in enumerate(pivots):
            vec[c] = (-mat[i][f]) % P
        basis.append(vec)
    return basis


def probe(path, seed):
    rnd = random.Random(seed)
    data = json.load(open(path))
    n, m, r = data['n'], data['m'], data['rank']
    if n != 4 or data['k'] != 2:
        raise SystemExit('expected a decomposition of <4,2,m>')
    terms = [tuple([[int(x) for x in row] for row in prod[key]] for key in ('u', 'v', 'w'))
             for prod in data['products']]

    z = rnd.randrange(2, P)
    # a(x)_j = alpha_j(x p), p = (1, z);   b(y)_j = beta_j(v y^T), v = (-z, 1)^T
    a = [[(u[i][0] + u[i][1] * z) % P for i in range(n)] for (u, _, _) in terms]      # r x n
    b = [[(-v[0][k] * z + v[1][k]) % P for k in range(m)] for (_, v, _) in terms]     # r x m
    w_rows = [[terms[j][2][i][k] % P for j in range(r)] for i in range(n) for k in range(m)]
    assert rank(w_rows) == n * m, 'W is not surjective'

    basis = [[rnd.randrange(P) for _ in range(n)] for _ in range(n)]                  # x_0, ..., x_3
    assert rank(basis) == n
    a_x = [[sum(a[j][i] * x[i] for i in range(n)) % P for j in range(r)] for x in basis]
    assert all(a_x[0]), 'u = a(x_0) has a zero coordinate'
    b_e = [[b[j][k] for j in range(r)] for k in range(m)]

    def psi(c, k):
        return [a_x[c][j] * b_e[k][j] % P for j in range(r)]

    for c in range(n):
        for k in range(m):
            vec = psi(c, k)
            assert all(sum(row[j] * vec[j] for j in range(r)) % P == 0 for row in w_rows), 'Psi not in ker W'

    J = [psi(0, k) for k in range(m)]
    assert rank(J) == m
    dim_q = (r - n * m) - m
    F = {c: [psi(c, k) for k in range(m)] for c in (1, 2, 3)}

    def rank_mod_j(vectors):
        return rank(J + vectors) - m

    rho = rank_mod_j(F[1])
    assert rho == max(rank_mod_j(F[c]) for c in (1, 2, 3)), 'x_1 is not of maximal rank'
    l = rank_mod_j(F[1] + F[2] + F[3])
    q = rank(J + F[1] + F[2] + F[3]) - rank(J + F[1])

    zero = [0] * r
    neg = lambda vec: [(-x) % P for x in vec]
    J3 = [vec + zero + zero for vec in J] + [zero + vec + zero for vec in J] + [zero + zero + vec for vec in J]
    # H(v1, v2, v3) = (F_2 v1 + F_3 v2, -F_1 v1 + F_3 v3, -F_1 v2 - F_2 v3)
    h_cols = [F[2][k] + neg(F[1][k]) + zero for k in range(m)]
    h_cols += [F[3][k] + zero + neg(F[1][k]) for k in range(m)]
    h_cols += [zero + F[3][k] + neg(F[2][k]) for k in range(m)]
    h = rank(J3 + h_cols) - 3 * m

    stacked = [F[1][k] + F[2][k] + F[3][k] for k in range(m)]
    s = m - (rank(J3 + stacked) - 3 * m)

    # N = ker F_1: solve  sum_k y_k Psi(x_1, e_k) + sum_k y'_k Psi(x_0, e_k) = 0
    cols = F[1] + J
    kernel = [vec[:m] for vec in nullspace([[cols[c][j] for c in range(2 * m)] for j in range(r)], 2 * m)]
    assert len(kernel) == m - rho
    combine = lambda vectors, y: [sum(vectors[k][j] * y[k] for k in range(m)) % P for j in range(r)]
    delta = rank_mod_j([combine(F[2], y) for y in kernel] + [combine(F[3], y) for y in kernel])

    # t = rank of y -> (F_3 y, -F_2 y) modulo I = im F_1 in both components
    JI = J + F[1]
    JI2 = [vec + zero for vec in JI] + [zero + vec for vec in JI]
    t = rank(JI2 + [F[3][k] + neg(F[2][k]) for k in range(m)]) - 2 * rank(JI)

    print('%s, seed %d: r=%d m=%d dimQ=%d rho=%d l=%d q=%d h=%d delta=%d t=%d s=%d'
          % (path.split('/')[-1], seed, r, m, dim_q, rho, l, q, h, delta, t, s))
    checks = [
        ('dim Q = r - 5m', dim_q == r - 5 * m and rank(nullspace(w_rows, r)) - m == dim_q),
        ("Yang (1): 3m + h <= l + 3 dim Q", 3 * m + h <= l + 3 * dim_q),
        ('(S_t): h >= 2 rho + delta + t', h >= 2 * rho + delta + t),
        ('(S): 2h >= 3 rho + l + 2 delta', 2 * h >= 3 * rho + l + 2 * delta),
        ('(BS): q <= 2 rho - delta', q <= 2 * rho - delta),
        ('q = l - rho', q == l - rho),
        ('rho >= 3', rho >= 3),
        ('m - rho - 2 delta <= s <= m - rho', m - rho - 2 * delta <= s <= m - rho),
        ('(K5): s >= 2 implies s <= m - 5', not (s >= 2 and s > m - 5)),
    ]
    for name, ok in checks:
        print('    %s  %s' % ('ok  ' if ok else 'FAIL', name))
    return all(ok for _, ok in checks)


def main(argv):
    if len(argv) < 2:
        raise SystemExit(__doc__)
    seeds = [int(x) for x in argv[2:]] or [1, 2]
    results = [probe(argv[1], seed) for seed in seeds]
    return 0 if all(results) else 1


if __name__ == '__main__':
    sys.exit(main(sys.argv))
