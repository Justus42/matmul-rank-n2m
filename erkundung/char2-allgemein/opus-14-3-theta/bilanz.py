"""Balance arithmetic of the 13.3 chain, evaluated at m = 13 and m = 14.

Every number printed here is plain arithmetic from the formulas quoted in
opus-14-3-theta.md (sections 1 to 6).  Input assumption: R(k) = 5k for
the quotients that occur (k <= 13).
"""
from math import ceil


def R(k):
    return 5 * k


def block(m):
    r = 5 * m - 1
    print('=== m = %d, r = %d ===' % (m, r))
    # profile (v,g,d,e,h*,n,s) = (4,0,1,0,m-11,4,0), k = 1
    v, g, d, e, s, k = 4, 0, 1, 0, 0, 1
    hstar = m - 8 - 2 * g - 3 * (d + e)
    x = 5 * r - 24 * m
    n = 3 * k + g + d + e
    print('profile (%d,%d,%d,%d,%d,%d,%d): x = %d = %d, n = %d, rho = %d'
          % (v, g, d, e, hstar, n, s, x, v + g + 2 * d + 2 * e + hstar, n, m + k + g))
    dimV = 2 * m - 1
    print('dim V = %d, colour hull at theta = 1: %d' % (dimV, dimV + 1))
    # Lemma S: f_j <= r - 3j - R(m - j)
    print('Lemma S: f_1, f_2, f_3 <=', [r - 3 * j - R(m - j) for j in (1, 2, 3)])
    # pair count beta >= dimV - 3d + u + dO - 2q, pi' = dimV - beta
    print('pair count: tuples (u,dO,q) with u <= dO + q, max pi\', |Omega|, |Y|')
    for q in (0, 1):
        for dO in (0, 1):
            for u in range(0, dO + q + 1):
                pmax = 3 * d + 2 * q - u - dO
                om = m + 1 + u + dO + q
                print('   (%d,%d,%d): pi\' <= %d, |Omega| = %d, |Y| = %d'
                      % (u, dO, q, pmax, om, r - om))
    # pi' = 5, (0,0,1): triangle, normal price per colour
    hull = dimV + 1
    print('pi\'=5 triangle, hull %d:' % hull)
    for name, cols in (('three full', [11, 11, 11]),
                       ('one cheap, collinear type', [11, 11, 6 + 2]),
                       ('two cheap, collinear type', [11, 8, 8]),
                       ('three cheap, collinear type', [8, 8, 8]),
                       ('one cheap, at m=13 kernel line only', [11, 11, 6])):
        print('   %-36s %s = %d (%s %d)' % (name, cols, sum(cols),
                                           '>' if sum(cols) > hull else '<=', hull))
    # (0,0,1), pi' = 3: Lemma K with dim E/E0 = 3m - beta - 1
    beta = dimV - 3
    q_ = 3 * m - beta - 1
    b0 = ceil((q_ - 6) / 2)          # q_ <= 2*beta_0 + 6
    b1 = ceil((q_ - 1) / 2)          # q_ <= 2*beta_c + 1
    print('(0,0,1), pi\'=3: beta = %d, dim E/E0 = %d, beta_0 >= %d, beta_1,2 >= %d'
          % (beta, q_, b0, b1))
    full = 10
    for name, cols in (('both full', [b0, full, full]),
                       ('one full, cheap collinear type', [b0, b1, full]),
                       ('one full, cheap rank-2 type', [b0, max(b1, 5 + 4), full]),
                       ('both cheap, collinear type', [b0, b1, b1])):
        print('   %-32s %s = %d (%s %d)' % (name, cols, sum(cols),
                                           '>' if sum(cols) > beta else '<=', beta))
    # pi' = 4, theta = 1, tuple (0,1,1): cross budget
    beta = dimV - 4
    c0 = 3 * m - 2 - beta
    lo = lambda t: ceil((c0 - 3 * t) / 2)   # c0 + beta_c - 3 beta_c <= 3 t
    print('pi\'=4: beta = %d, cross constant %d; beta_c >= %d (t<=2), %d (t<=1), %d (t=0)'
          % (beta, c0, lo(2), lo(1), lo(0)))
    rows = (('cheap, then full in c', [12, lo(2), lo(2)]),
            ('cheap c, full d', [lo(0), 9, lo(2)]),
            ('full c, cheap d', [10, lo(1), lo(2)]),
            ('full c, full c', [12, lo(2), lo(2)]),
            ('cheap c, cheap d (new at 14)', [lo(0), lo(1), lo(2)]),
            ('cheap c, cheap c (new at 14)', [lo(0), lo(2), lo(2)]))
    for name, cols in rows:
        print('   %-30s %s = %d (%s %d)' % (name, cols, sum(cols),
                                           '>' if sum(cols) > beta else '<=', beta))
    # pi' = 4, section 2: inner >= 8, outer >= m, compared with beta
    print('pi\'=4 section 2: inner + outer >= 8 + %d = %d, beta = %d, slack %d'
          % (m, 8 + m, beta, beta - 8 - m))
    print('   h = 4 case: dim K_f = %d, preimage rank 2*%d + 12 = %d, '
          'Hopcroft-Kerr <2,2,%d> >= %d'
          % (m - 4, m - 4, 2 * (m - 4) + 12, m - 4, ceil(7 * (m - 4) / 2)))
    print()


for m in (13, 14):
    block(m)
