#!/usr/bin/env python3
"""Symbolic probe of (S_y), (R), (QS) and (I1) on true decompositions of <n,2,m>.

Outside the stages, unverified, no status.

Companion to erkundung/n2n/chatgpt-n4-beweisfassung.md, sections 2.1, 3.1, 3.2
and 3.4. The proofs of the return equation (S_y), the polar identity (R) and
the quadric injectivity (QS) depend neither on the length r nor on n = 4. The
script therefore evaluates them over F = K(z), K = Q or GF(p), on decompositions
whose common kernel D is nonzero:

    a(x)_j = alpha_j(x p),  p = (1, z);   b(y)_j = beta_j(v y^T),  v = (-z, 1)^T
    D      = { y : a(x) . b(y) in u . b(Y) for all x },   u = a(x_0)
    (S_y)  b(E_y x) = mu_y . a(x),  mu_y = b(y) / u
    (R)    W((d mu_y / dz) . a(x) . a(x')) = -x' (E_y x)^T - x (E_y x')^T
    (QS)   the n(n+1)/2 vectors mu_y . a(e_i) . a(e_j), i <= j, are independent
    (I1)   dim(E_y(X) meet E_y'(X)) <= 1 for independent y, y' in D

Sources: "strassen" (<2,2,2>, r = 7), "strassen+column" (<2,2,3>, r = 11,
Strassen on the first two columns plus four single products for the third),
or a JSON file in the format of verfahren/README.md.

Usage:  python3 probe_identities.py SOURCE [--char P]
Exit code 0 if every identity holds, 1 otherwise. Requires sympy.
"""
import argparse
import itertools
import json
import random
import sys

from sympy import GF, QQ, symbols
from sympy.polys.matrices import DomainMatrix

z = symbols('z')


def strassen(extra_column):
    """Strassen's decomposition as (n, m, [(u, v, w), ...]) in the layout of verfahren/README.md."""
    m = 3 if extra_column else 2

    def mat(rows, cols, entries):
        out = [[0] * cols for _ in range(rows)]
        for i, j, c in entries:
            out[i][j] = c
        return out

    raw = [
        ([(0, 0, 1), (1, 1, 1)], [(0, 0, 1), (1, 1, 1)], [(0, 0, 1), (1, 1, 1)]),      # M1
        ([(1, 0, 1), (1, 1, 1)], [(0, 0, 1)], [(1, 0, 1), (1, 1, -1)]),                # M2
        ([(0, 0, 1)], [(0, 1, 1), (1, 1, -1)], [(0, 1, 1), (1, 1, 1)]),                # M3
        ([(1, 1, 1)], [(1, 0, 1), (0, 0, -1)], [(0, 0, 1), (1, 0, 1)]),                # M4
        ([(0, 0, 1), (0, 1, 1)], [(1, 1, 1)], [(0, 0, -1), (0, 1, 1)]),                # M5
        ([(1, 0, 1), (0, 0, -1)], [(0, 0, 1), (0, 1, 1)], [(1, 1, 1)]),                # M6
        ([(0, 1, 1), (1, 1, -1)], [(1, 0, 1), (1, 1, 1)], [(0, 0, 1)]),                # M7
    ]
    terms = [(mat(2, 2, u), mat(2, m, v), mat(2, m, w)) for u, v, w in raw]
    if extra_column:
        for i in range(2):
            for k in range(2):
                terms.append((mat(2, 2, [(i, k, 1)]), mat(2, m, [(k, 2, 1)]), mat(2, m, [(i, 2, 1)])))
    return 2, m, terms


def load(path):
    data = json.load(open(path))
    if data['k'] != 2:
        raise SystemExit('expected a decomposition of <n,2,m>')
    terms = [tuple([[int(x) for x in row] for row in prod[key]] for key in ('u', 'v', 'w'))
             for prod in data['products']]
    return data['n'], data['m'], terms


def probe(n, m, terms, K, label):
    r = len(terms)
    zz, one, zero = K.convert(z), K.one, K.zero
    num = K.convert
    p, v = [one, zz], [-zz, one]
    dp, dv = [zero, one], [-one, zero]          # derivatives of p and v with respect to z

    def a_vec(x, row):                          # (alpha_j(x row))_j
        return [sum((num(u[i][k]) * x[i] * row[k] for i in range(n) for k in range(2) if u[i][k]), zero)
                for (u, _, _) in terms]

    def b_vec(y, col):                          # (beta_j(col y^T))_j
        return [sum((num(b[k][j]) * col[k] * y[j] for k in range(2) for j in range(m) if b[k][j]), zero)
                for (_, b, _) in terms]

    def W(c):                                   # sum_j c_j O_j as an n x m matrix
        out = [[zero] * m for _ in range(n)]
        for cj, (_, _, w) in zip(c, terms):
            if cj == zero:
                continue
            for i in range(n):
                for j in range(m):
                    if w[i][j]:
                        out[i][j] = out[i][j] + num(w[i][j]) * cj
        return out

    def ddz(c):                                 # formal derivative in K(z)
        top, bottom = c.numer, c.denom
        gen = top.ring.gens[0]
        return K.field.new(top.diff(gen) * bottom - top * bottom.diff(gen), bottom * bottom)

    # Equality is tested through differences: over GF(p), p > 2, sympy does not
    # always store equal fractions in the same normal form.
    def same_vec(s, t):
        return all((x - y) == zero for x, y in zip(s, t))

    def same_mat(s, t):
        return all(same_vec(x, y) for x, y in zip(s, t))

    def had(*vectors):                          # coordinatewise product
        out = vectors[0]
        for vec in vectors[1:]:
            out = [x * y for x, y in zip(out, vec)]
        return out

    e_x = [[one if i == k else zero for i in range(n)] for k in range(n)]
    e_y = [[one if i == k else zero for i in range(m)] for k in range(m)]
    outer = lambda x, y, sign: [[sign * x[i] * y[j] for j in range(m)] for i in range(n)]

    # Input check and sign conventions: the three identities (8) of section 3.1.
    brent = True
    for x in e_x:
        for y in e_y:
            brent = brent and same_mat(W(had(a_vec(x, p), b_vec(y, v))), outer(x, y, zero))
            brent = brent and same_mat(W(had(a_vec(x, dp), b_vec(y, v))), outer(x, y, one))
            brent = brent and same_mat(W(had(a_vec(x, p), b_vec(y, dv))), outer(x, y, -one))
    if not brent:
        print('%s: the input does not satisfy the identities (8)' % label)
        return False

    # Basis x_0, e_1, ..., e_{n-1} of X with first coordinate of x_0 equal to 1 and
    # u = a(x_0) coordinatewise invertible.
    rnd = random.Random(7)
    for _ in range(200):
        x0 = [one] + [sum((num(rnd.randrange(0, 2)) * zz ** e for e in range(5)), zz ** (5 + k))
                      for k in range(1, n)]
        u = a_vec(x0, p)
        if all(c != zero for c in u):
            break
    else:
        print('%s: no base point x_0 with invertible u found' % label)
        return False
    a_basis = [a_vec(x, p) for x in [x0] + e_x[1:]]
    b_basis = [b_vec(y, v) for y in e_y]

    # D: unknowns (y, y'_1, ..., y'_{n-1}) with a(x_i) . b(y) = u . b(y'_i), i = 1..n-1.
    rows = []
    for i in range(1, n):
        for j in range(r):
            row = [a_basis[i][j] * b_basis[k][j] for k in range(m)]
            for i2 in range(1, n):
                row += [(-u[j] * b_basis[k][j]) if i2 == i else zero for k in range(m)]
            rows.append(row)
    kernel = DomainMatrix(rows, (len(rows), m * n), K).nullspace().to_Matrix()
    s = kernel.shape[0]
    print('%s: n=%d m=%d r=%d dim D = %d' % (label, n, m, r, s))
    if s == 0:
        print('    nothing to probe')
        return True

    ok = True
    images = []
    pairs = [(i, j) for i in range(n) for j in range(i, n)]
    for index in range(s):
        vec = [K.convert(c) for c in kernel.row(index)]
        y = vec[:m]
        # Columns of E_y in the standard basis: E e_i = y'_i (i >= 1), E e_0 = y - sum_k x0[k] y'_k.
        cols = [None] + [vec[m * i: m * (i + 1)] for i in range(1, n)]
        cols[0] = [y[c] - sum((x0[k] * cols[k][c] for k in range(1, n)), zero) for c in range(m)]
        E = lambda x: [sum((cols[k][c] * x[k] for k in range(n)), zero) for c in range(m)]
        mu = [bj / uj for bj, uj in zip(b_vec(y, v), u)]
        dmu = [ddz(c) for c in mu]

        ok_s = all(same_vec(b_vec(E(x), v), had(mu, a_vec(x, p))) for x in e_x)
        ok_r = True
        for x in e_x:
            for x2 in e_x:
                lhs = W(had(dmu, a_vec(x, p), a_vec(x2, p)))
                ex, ex2 = E(x), E(x2)
                rhs = [[-x2[i] * ex[j] - x[i] * ex2[j] for j in range(m)] for i in range(n)]
                ok_r = ok_r and same_mat(lhs, rhs)
        quadrics = [had(mu, a_vec(e_x[i], p), a_vec(e_x[j], p)) for i, j in pairs]
        rank_q = DomainMatrix(quadrics, (len(pairs), r), K).rank()
        rank_e = DomainMatrix([[cols[k][c] for k in range(n)] for c in range(m)], (m, n), K).rank()
        ok_q = rank_q == len(pairs) and rank_e == n
        print('    y#%d: (S_y) %s, (R) %s, rk E_y = %d of %d, weighted quadrics: rank %d of %d'
              % (index, 'ok' if ok_s else 'FAIL', 'ok' if ok_r else 'FAIL', rank_e, n, rank_q, len(pairs)))
        ok = ok and ok_s and ok_r and ok_q
        images.append(cols)

    for i, j in itertools.combinations(range(s), 2):
        joint = [[images[i][k][c] for k in range(n)] + [images[j][k][c] for k in range(n)] for c in range(m)]
        meet = 2 * n - DomainMatrix(joint, (m, 2 * n), K).rank()
        print('    (I1) y#%d, y#%d: dim of the intersection of the images = %d (bound 1)' % (i, j, meet))
        ok = ok and meet <= 1
    return ok


def main():
    parser = argparse.ArgumentParser(description='Probe (S_y), (R), (QS), (I1) on a decomposition of <n,2,m>.')
    parser.add_argument('source', help='"strassen", "strassen+column" or a JSON file as in verfahren/README.md')
    parser.add_argument('--char', type=int, default=0, help='characteristic of K: 0 for Q (default) or a prime p')
    args = parser.parse_args()
    if args.source in ('strassen', 'strassen+column'):
        n, m, terms = strassen(args.source.endswith('column'))
        name = args.source
    else:
        n, m, terms = load(args.source)
        name = args.source.split('/')[-1]
    K = QQ.frac_field(z) if args.char == 0 else GF(args.char).frac_field(z)
    field = 'Q(z)' if args.char == 0 else 'GF(%d)(z)' % args.char
    return 0 if probe(n, m, terms, K, '%s over %s' % (name, field)) else 1


if __name__ == '__main__':
    sys.exit(main())
