"""Balance bookkeeping of opus-14-3-theta-zwei.md at m = 13 (control) and m = 14.

Pure arithmetic from the formulas in the report:
  class formula (Lemma K)   q := dim E/E0 <= 3 dim What_c - beta_c + i_c,
                            dim What_c <= beta_c + e_c,
                            so beta_c >= ceil((q - 3 e_c - i_c) / 2);
  colour hull               dim D_c = beta_c + delta_c;
  collision prices          full (alpha != 0): dim D_c >= 11,
                            cheap collinear: >= 8, cheap rank 2: >= 10,
                            no collision between distinct points: >= 6;
  compatibility (f_1 <= 1)  every k in K \\ 0 carries pure paths in at most
                            one colour; a rank-2 colour uses all of K \\ 0;
  Lemma S at K              f(K) <= r - 6 - R(m - 2); the explicit vectors
                            of kern.py give f(K) >= FK[branch] when all
                            collision colours are cheap collinear.
Input values R(k) = 5k for k <= 13 (IH_14); nothing about R(14).

Usage: python3 kette.py [FALSIFY] with FALSIFY in
  kf-aus       drop the class-formula bound (deliberately wrong filter),
  fk-aus       drop the Lemma S filter at K (deliberately wrong filter),
  kern-gerade  treat ker E as a line at m = 14 (deliberately wrong input).
"""
import sys
from itertools import product
from math import ceil

FALSIFY = sys.argv[1] if len(sys.argv) > 1 else ''

PRICE = {'full': 11, 'coll': 8, 'rank2': 10, 'none': 6}

# f(K) lower bound from kern.py (all collision colours cheap collinear)
FK = {'H1a': 4, 'H1b': 4, 'H1c': 4, 'H2': 3}


def R(k):
    return 5 * k


def branches(m):
    dimV = 2 * m - 1
    out = []
    # name, pi', |Y0| , dim Pi(Y0), excess e_c, invisible i_c, hull delta_c,
    # collision colours (others have no collision between distinct points)
    b = dimV - 5
    out.append(('H1a', "pi'=5 (0,0,1)", b, 2 * b + 9, dimV,
                (1, 1, 1), (0, 0, 0), (2, 2, 2), (0, 1, 2)))
    b = dimV - 4
    out.append(('H1b', "pi'=4 (0,0,1), seventh Y", b, 2 * b + 6, dimV,
                (0, 1, 1), (1, 0, 0), (1, 2, 2), (0, 1, 2)))
    b = dimV - 3
    out.append(('H1c', "pi'=3 (0,0,1), Q != R", b, 2 * b + 3, b + 2,
                (1, 0, 0), (0, 1, 1), (2, 1, 1), (0, 1, 2)))
    out.append(('H2', "pi'=3 (0,0,1), Q = R", b, 2 * b + 3, b + 2,
                (2, 0, 0), (0, 1, 1), (2, 1, 1), (1, 2)))
    return out


def lower(q, e, i, delta, typ):
    kf = ceil((q - 3 * e - i) / 2)
    if FALSIFY == 'kf-aus':
        kf = 0
    return max(kf, PRICE[typ] - delta)


def admissible(types, nk):
    cheap = [t for t in types if t in ('coll', 'rank2')]
    if 'rank2' in types:
        return nk == 3 and len(cheap) == 1
    return len(cheap) <= nk


def block(m):
    r = 5 * m - 1
    dimV = 2 * m - 1
    nk = 3 if m == 14 and FALSIFY != 'kern-gerade' else 1
    if m == 13:
        nk = 1
    f1 = r - 3 - R(m - 1)
    f2 = r - 6 - R(m - 2)
    print('=== m = %d, r = %d, dim V = %d, dim E = %d, |K \\ 0| = %d, '
          'f1 <= %d, f2 <= %d ===' % (m, r, dimV, 3 * m, nk, f1, f2))
    for key, name, beta, y0, piy0, e, i, delta, coll in branches(m):
        dimE0 = y0 - piy0
        q = 3 * m - dimE0
        kf = [ceil((q - 3 * e[c] - i[c]) / 2) for c in range(3)]
        print('%s %s: beta = %d, |Y0| = %d, dim Pi(Y0) = %d, dim E0 = %d, '
              'dim E/E0 = %d' % (key, name, beta, y0, piy0, dimE0, q))
        print('   excess e = %s, invisible i = %s, hull delta = %s, '
              'class bound beta_c >= %s (sum %d)'
              % (e, i, delta, kf, sum(kf)))
        choices = [('full', 'coll', 'rank2') if c in coll else ('none',)
                   for c in range(3)]
        bad = 0
        for types in product(*choices):
            if not admissible(types, nk):
                bad += 1
                continue
            lo = [lower(q, e[c], i[c], delta[c], types[c]) for c in range(3)]
            s = sum(lo)
            if s > beta:
                verdict = 'excluded, %d > %d' % (s, beta)
            else:
                allcoll = all(types[c] == 'coll' for c in coll)
                if allcoll and m == 14 and FALSIFY != 'fk-aus' and FK[key] > f2:
                    verdict = ('excluded by Lemma S at K, f(K) >= %d > %d '
                               '(sum %d <= %d)' % (FK[key], f2, s, beta))
                else:
                    verdict = 'open, %d <= %d' % (s, beta)
            print('   %-22s %s = %d: %s' % (','.join(types), lo, s, verdict))
        print('   %d further type choices incompatible (f1 <= 1 over K)' % bad)


def frame_A(m):
    """(A): colourwise equality |Y_c| = dim V - dim D_c, i.e. a_c = pi' - delta_c."""
    print('=== (A) colourwise equality a_c = pi\' - delta_c (any m) ===')
    rows = (("pi'=5", 5, (3, 3, 3), (2, 2, 2)),
            ("pi'=4 seventh Y", 4, (3, 2, 2), (1, 2, 2)),
            ("pi'=3 (0,0,1)", 3, (1, 2, 2), (2, 1, 1)))
    for name, p, a, d in rows:
        s3 = [p - d[c] - a[c] for c in range(3)]
        print('   %-16s a = %s, delta = %s, sigma3_c = %s, sum a = %d = 2pi\'-1'
              % (name, a, d, s3, sum(a)))


def tuples_C(m):
    """(C): shortened tuple list with theta <= u + dO + q (T2)."""
    print('=== (C) tuple list at m = %d, theta <= s = u + dO + q, '
          'theta <= 2 pi\', a_Y = 2 pi\' - s >= 0 ===' % m)
    tup = [(0, 0, 0), (0, 0, 1), (0, 1, 0), (0, 1, 1), (1, 0, 1), (1, 1, 0),
           (1, 1, 1), (2, 1, 1)]
    for p in range(1, 6):
        for u, dO, q in tup:
            s = u + dO + q
            pmax = 3 + 2 * q - u - dO
            if p > pmax or s == 0:
                continue
            aY = 2 * p - s
            if aY < 0:
                continue
            note = ''
            if p == 3 and q == 0:
                note = ' (D3 sec. 2: excluded)'
            if (u, dO, q) == (1, 0, 1) and p in (3, 4):
                note = ' (D3 sec. 2 / 4.1: excluded)'
            th = list(range(1, min(s, 2 * p) + 1))
            print('   pi\'=%d (%d,%d,%d): a_Y = %d, theta in %s, sigma3 = s - theta in %s%s'
                  % (p, u, dO, q, aY, th, [s - t for t in th], note))


def h3(m):
    dimV = 2 * m - 1
    beta = dimV - 4
    y0 = 2 * beta + 6
    q = 3 * m - (y0 - dimV)
    print('=== H3: pi\'=4 (0,1,1), m = %d, beta = %d, dim E/E0 = %d ===' % (m, beta, q))
    for name, e in (('collision colour (e=0)', 0), ('second collision (e=1)', 1),
                    ('no collision (e=2)', 2)):
        print('   %-24s beta_c >= %d' % (name, ceil((q - 3 * e) / 2)))
    inner = beta - m
    kf = m - 4
    rk = 2 * kf + inner + 4
    hk = ceil(7 * kf / 2)
    omega = 5 * m - 1 - (2 * beta + 6)
    print('   H3a: inner = beta - m = %d, dim K_f = %d, preimage rank 2*%d + %d + 4 = %d, '
          'Hopcroft-Kerr <2,2,%d> >= %d, |Omega| = %d' % (inner, kf, kf, inner, rk, kf, hk, omega))
    opened = []
    for kout in range(12 - 4, omega + 1):
        n = 2 * inner + 6 + (omega - kout)
        if n > rk:
            v = 'impossible (more independent products than rank)'
        elif n == rk:
            v = 'products span, length <= %d %s %d' % (n, '<' if n < hk else '>=', hk)
            v += ': contradiction' if n < hk else ': none'
        else:
            opened.append(kout)
            continue
        print('      kappa_out = %2d: products in preimage %d -> %s' % (kout, n, v))
    print('      kappa_out = %d..%d: products in preimage %d..%d < %d, do not span: open'
          % (opened[0], opened[-1], 2 * inner + 6 + omega - opened[0],
             2 * inner + 6 + omega - opened[-1], rk))


def main():
    for m in (13, 14):
        block(m)
    frame_A(14)
    tuples_C(14)
    for m in (13, 14):
        h3(m)


if __name__ == '__main__':
    main()
