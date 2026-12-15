#!/usr/bin/env python3
"""Truncated polynomial model of a generic slice (no decomposition behind it).

Outside the stages, unverified, no status.

Companion to erkundung/fable-grundfragen.md, section on the lower side. The
model replaces the slice of a decomposition of <n,2,m> by evaluation vectors
at N random points of F_p^(n-1), p = 2^31 - 1:

    a(X) = polynomials of degree <= 1      (dimension n, x_0 -> a random such polynomial),
    b(Y) = polynomials of degree <= D      (dimension m = binom(D+n-1, n-1)),

so that a(x) . b(y) is the evaluation of the product polynomial. There are no
derivative families and no map W: the model only mimics the part of the
structure that the rank arguments in erkundung/n2n/ see. The script computes
the same invariants as kernel_ledger.py (rho, l, h, delta, s, p*, g, chain,
pair, growth; for n = 4 also t) and compares them with the closed formulas

    s = dim P_{<=D-1},  rho = dim S_D,  l = dim S_{D+1},  delta = 0,  p* = rho,
    h = rank of the Koszul map  wedge^2 V (x) S_D -> V (x) S_{D+1}
      = sum_{j>=2} (-1)^j binom(n-1, j) dim S_{D+2-j},
    chain = dim P_{<=D-2}, dim P_{<=D-3}, ..., 0

(P_{<=d}: polynomials of degree <= d in n-1 variables, S_d: forms of degree d,
V = S_1). It then prints the smallest e allowed by the two counting conditions
h <= l + (n-1) e (Yang's equation (1)) and l <= m + e, and checks the
derived conditions (P_s), (HK), (Qshort) and (S_t) (the last one for n = 4)
in the form generalised to n.

Usage:  python3 rm_model.py [--seeds S1,S2] N:D [N:D ...]      e.g.  rm_model.py 4:2 4:3 3:4
Exit code 0 if both seeds agree, the formulas match and all checks hold.
Needs numpy and kernel_ledger.py in the same directory.
"""
import argparse
import itertools
import sys
from math import comb

import numpy as np

from kernel_ledger import P, modmat, slice_invariants


def monomials(nvars, degree):
    """Exponent vectors of all monomials of degree <= degree."""
    return [exp for exp in itertools.product(range(degree + 1), repeat=nvars) if sum(exp) <= degree]


def evaluate(points, exps):
    cols = []
    for exp in exps:
        col = np.ones(points.shape[0], dtype=np.int64)
        for var, power in enumerate(exp):
            for _ in range(power):
                col = (col * points[:, var]) % P
        cols.append(col)
    return np.array(cols, dtype=np.int64).T


def forms(nvars, degree):
    """Dimension of the forms of degree `degree` in nvars variables."""
    return comb(degree + nvars - 1, nvars - 1) if degree >= 0 else 0


def upto(nvars, degree):
    """Dimension of the polynomials of degree <= degree in nvars variables."""
    return comb(degree + nvars, nvars) if degree >= 0 else 0


def expected(n, deg):
    v = n - 1
    koszul = sum((-1) ** j * comb(v, j) * forms(v, deg + 2 - j) for j in range(2, v + 1))
    chain = [upto(v, deg - 1 - j) for j in range(1, deg + 1)]
    return dict(m=upto(v, deg), s=upto(v, deg - 1), rho=forms(v, deg), l=forms(v, deg + 1), h=koszul,
                delta=0, pstar=forms(v, deg) if deg >= 1 else 0, chain=chain)


def run(n, deg, seed, growth):
    rng = np.random.default_rng(seed)
    v = n - 1
    m = upto(v, deg)
    npts = upto(v, deg + 2) + 5                                   # enough points for degree <= D + 2
    points = rng.integers(0, P, size=(npts, v), dtype=np.int64)
    b = evaluate(points, monomials(v, deg))
    lin = evaluate(points, monomials(v, 1))                       # N x n
    while True:
        basis = rng.integers(0, P, size=(n, n), dtype=np.int64)
        ax = modmat(lin, basis)
        if np.all(ax[:, 0]):
            break
    return m, slice_invariants(n, m, ax, b, rng, growth)


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument('cases', nargs='+', help='N:D with n = N and degree D')
    parser.add_argument('--seeds', default='1,2')
    parser.add_argument('--growth', type=int, default=4)
    args = parser.parse_args()
    seeds = [int(x) for x in args.seeds.split(',')]
    all_ok = True
    for case in args.cases:
        n, deg = (int(x) for x in case.split(':'))
        results = [run(n, deg, seed, args.growth) for seed in seeds]
        m, res = results[0]
        stable = all(x == results[0] for x in results[1:])
        exp = expected(n, deg)
        match = m == exp['m'] and all(res[key] == exp[key] for key in ('s', 'rho', 'l', 'h', 'delta', 'pstar', 'chain'))
        emin = max(-(-(res['h'] - res['l']) // (n - 1)), res['l'] - m)
        k = m - res['s']
        d = res['chain'][0] if res['chain'] else 0
        checks = {
            'Ps': res['s'] < 2 or res['pstar'] >= 2 * n - 3,
            'HK': n != 4 or res['s'] - d <= 3 * k - res['h'],
            'Qshort': d == 0 or d - 1 + comb(n + 1, 2) <= m,
        }
        if n == 4:
            checks['St'] = res['h'] >= 2 * res['rho'] + res['delta'] + res['t']
        all_ok &= stable and match and all(checks.values())
        print('n=%d D=%d: m=%d | rho=%d l=%d h=%d delta=%d%s | s=%d p*=%d g=%s chain=%s pair=%s growth=%s | e_min=%d r_min=%d lam=%d | formulas: %s | %s%s'
              % (n, deg, m, res['rho'], res['l'], res['h'], res['delta'], ' t=%d' % res['t'] if n == 4 else '',
                 res['s'], res['pstar'], res['g'], res['chain'], res['pair'], res['growth'],
                 emin, (n + 2) * m + emin, m + emin - res['l'], 'match' if match else 'MISMATCH',
                 ' '.join('%s:%s' % (key, 'ok' if val else 'FAIL') for key, val in checks.items()),
                 '' if stable else ' | UNSTABLE between seeds'), flush=True)
    return 0 if all_ok else 1


if __name__ == '__main__':
    sys.exit(main())
