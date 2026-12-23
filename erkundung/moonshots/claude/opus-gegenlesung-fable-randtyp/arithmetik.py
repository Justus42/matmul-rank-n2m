"""Independent arithmetic for the review of fable-randtyp-steigung.md (sections 6 and 8).

A  the certificate 20m - 181k >= 0, written out row by row, and a primal point with equality (LP optimum);
B  the boundary type m = 9k + 2;
C  the constant beta: optimum of m/k under dim K2(H) <= beta (g + d), exact formula and a grid check;
D  the form dim K2(H) <= 3 rho + c (g + d + q - rho) (Fable's lever 3);
E  an integer profile count for m <= 700 with rows written down here (not Fable's feasible());
F  the split of Satz 1 at the LP corner.
Only the standard library is used.
"""
from fractions import Fraction as Fr
import itertools

print('A. Certificate for 20 m - 181 k >= 0')
# variables: m k g d e q rho u D mu0 K2 ; every row is written as  (linear form) >= 0
V = ['m', 'k', 'g', 'd', 'e', 'q', 'rho', 'u', 'D', 'mu0', 'K2']


def lf(s):
    """parse 'a*x + b*y - ...' with integer coefficients"""
    out = dict.fromkeys(V, 0)
    for tok in s.replace(' ', '').replace('-', '+-').split('+'):
        tok = tok.strip()
        if not tok:
            continue
        if '*' in tok:
            c, v = tok.split('*')
            c = int(c) if c not in ('', '-') else (1 if c == '' else -1)
        else:
            c, v = (-1, tok[1:]) if tok.startswith('-') else (1, tok)
        out[v.strip()] += c
    return out


# n = 3k + g + d + e  (e >= 0 is the Lean row), dim S = 2m - k - g
ROWS = [
    ('I1  6n - K2 <= dim S', '2*m - 19*k - 7*g - 6*d - 6*e + K2', 1),
    ('I2  3n - rho <= m', 'm - 9*k - 3*g - 3*d - 3*e + rho', 18),
    ('I3  K2 <= 7D + 5u - 3mu0', '7*D + 5*u - 3*mu0 - K2', 1),
    ('I4  rho <= u', 'u - rho', 18),
    ('    u <= D', 'D - u', 23),
    ('    D <= g + d + q', 'g + d + q - D', 30),
    ('    q <= g + d', 'g + d - q', 30),
    ('    mu0 >= 0', 'mu0', 3),
    ('    g >= 0', 'g', 1),
    ('    e >= 0', 'e', 60),
]
tot = dict.fromkeys(V, 0)
for name, s, w in ROWS:
    f = lf(s)
    for v in V:
        tot[v] += w * f[v]
    print('   %3d x [%s]' % (w, name))
assert tot == lf('20*m - 181*k'), tot
print('   sum = 20 m - 181 k  (checked coefficient by coefficient)')
# primal point with equality everywhere: g = e = 0, q = d, D = u = rho = 2d, mu0 = 0, K2 = 24 d, k = 20 d, m = 181 d
d = 1
pt = dict(m=181, k=20, g=0, d=1, e=0, q=1, rho=2, u=2, D=2, mu0=0, K2=24)
slack = [sum(lf(s)[v] * pt[v] for v in V) for _, s, _ in ROWS]
assert all(x >= 0 for x in slack)
tight = [ROWS[i][0].strip() for i, x in enumerate(slack) if x == 0]
print('   primal point m = 181, k = 20, d = 1, q = 1, D = u = rho = 2, K2 = 24: all rows hold; tight:', len(tight), 'of', len(ROWS))
print('   hence min m/k over these rows is exactly 181/20; slope 5 - 20/181 = %s; 885/181 - 44/9 = %s'
      % (Fr(885, 181), Fr(885, 181) - Fr(44, 9)))
print('   note: the point has rho = 2d, which Dot (K+) excludes at g = 0 (rho <= 2d - 1); this changes the optimum')
print('         only by O(1/d), not the slope.')

print()
print('B. Boundary type g = e = 0, d = 1, rho_H = 1, n = 3k + 1, m = 9k + 2, dOm = q = 1, u in {1, 2}')
for k in range(5, 40):
    m, n = 9 * k + 2, 3 * k + 1
    dimS = 2 * m - k
    kH = 3 * n - 1
    assert kH == m and 6 * n - dimS == k + 2
    rhoJ = 3 * m - dimS
    assert rhoJ - 3 * n == k - 1          # h* with s = 0
    D = 0 + 1 + 1
    cap = {u: 7 * D + 5 * u for u in (1, 2)}
    if k in (17, 18, 22, 23):
        print('   k = %2d: dim K2(H) = %2d, Satz 1 cap: u=1 -> %d, u=2 -> %d' % (k, k + 2, cap[1], cap[2]))
kmax = {u: max(k for k in range(1, 100) if k + 2 <= 7 * 2 + 5 * u) for u in (1, 2)}
print('   largest k not excluded: u=1 -> %d, u=2 -> %d' % (kmax[1], kmax[2]))
assert kmax == {1: 17, 2: 22}


print()
print('C. dim K2(H) <= beta (g + d):  min m/k with rows I1, I2, rho <= 2(g + d), e >= 0')


def opt_beta(beta):
    # exact: g = e = 0 and rho = 2d are worst (see report); m = max(9 + d, (19 + (6 - beta) d)/2), minimise over d >= 0
    beta = Fr(beta)
    if beta <= 6:
        return Fr(19, 2)
    d = 1 / (beta - 4)
    return 9 + d


def grid_beta(beta, steps=60):
    best = None
    for g, d, e in itertools.product(range(0, 4), range(0, steps + 1), range(0, 3)):
        g_, d_, e_ = Fr(g, 4), Fr(d, steps), Fr(e, 4)
        rho = 2 * (g_ + d_)
        m = max(9 + 3 * g_ + 3 * d_ + 3 * e_ - rho, (19 + 7 * g_ + 6 * d_ + 6 * e_ - beta * (g_ + d_)) / 2)
        best = m if best is None else min(best, m)
    return best


for beta in (4, 5, 6, 7, 8, 12, 17, 24):
    o = opt_beta(beta)
    gr = grid_beta(beta)
    assert gr >= o
    print('   beta = %2d: m/k >= %-7s = %.4f   slope >= %.5f   (grid min %.4f)' % (beta, o, float(o), 5 - 1 / float(o), float(gr)))
print('   for beta <= 6 the optimum is the d = 0 profile 2m = 19k: below 6 nothing is gained (93/19 = %.5f)'
      % float(Fr(93, 19)))

print()
print('D. Lever 3 of the report: dim K2(H) <= 3 rho + c (g + d + q - rho), with rho <= u <= D <= g + d + q, q <= g + d')


def grid_c(c, steps=40):
    best, arg = None, None
    for d, t, qq in itertools.product(range(1, steps + 1), range(0, 21), range(0, 11)):
        d_ = Fr(d, steps)
        q_ = d_ * Fr(qq, 10)
        rho = (d_ + q_) * Fr(t, 20)
        K2 = 3 * rho + c * (d_ + q_ - rho)
        m = max(9 + 3 * d_ - rho, (19 + 6 * d_ - K2) / 2)
        if best is None or m < best:
            best, arg = m, (d_, rho, q_)
    return best, arg


for c in (3, 4, 6, 12):
    b, arg = grid_c(c)
    formula = Fr(19, 2) if c <= 3 else 9 + Fr(3, 2 * c)
    print('   c = %2d: grid min m/k = %.4f at (d, rho, q) = (%s, %s, %s); formula %s = %.4f'
          % (c, float(b), arg[0], arg[1], arg[2], formula, float(formula)))
print('   the worst case is rho = 0, not rho = 2d: the lever reaches 19/2 only for c <= 3')

print()
print('E. Integer profiles, m <= 700, rows written out here')


def feasible(m, k, new):
    rest = m - 8 * k                              # = 2g + 3d + 3e + h*, h* >= 0
    if rest < 0:
        return False
    for g in range(rest // 2 + 1):
        for d in range((rest - 2 * g) // 3 + 1):
            for e in range((rest - 2 * g - 3 * d) // 3 + 1):
                n = 3 * k + g + d + e
                dimS = 2 * m - k - g
                if d == 0 and 6 * n > dimS:      # null-defect theorem
                    continue
                for q in range(g + d + 1):        # q <= g + d
                    for dOm in range(d + 1):
                        D = g + dOm + q
                        rho_lo = max(0, 3 * n - m)
                        rho_hi = min(d + q, D)    # rho <= u_S <= d + q (Dot), rho <= u <= D
                        if g == 0 and rho_lo > 0:
                            rho_hi = min(rho_hi, dOm + q - 1)       # (K+)
                        if rho_lo > rho_hi:
                            continue
                        if new:
                            # 6n - dim S <= dim K2(H) <= 7D + 5u - 3mu0 <= 12 D
                            if 6 * n - dimS > 12 * D:
                                continue
                        return True
    return False


def kmax_of(m, new):
    k = m // 8
    while k > 0 and not feasible(m, k, new):
        k -= 1
    return k


better = []
for m in range(1, 701):
    ko, kn = kmax_of(m, False), kmax_of(m, True)
    assert kn <= ko
    assert 181 * (5 * m - kn) >= 885 * m
    if kn < ko:
        better.append(m)
print('   first m where the new row lowers the largest saving: %d' % better[0])
print('   m <= 700 improved: %d values; first twelve %s' % (len(better), better[:12]))
for m in (209, 218, 227, 371, 380):
    print('   m = %d: k <= %d before, k <= %d with Satz 1;  R >= %d' % (m, kmax_of(m, False), kmax_of(m, True), 5 * m - kmax_of(m, True)))

print()
print('F. Split of Satz 1 at the LP corner (g = e = 0, q = d, D = u = 2d, mu0 = 0):')
dd = 1
D, u, mu0 = 2 * dd, 2 * dd, 0
B = D + u - mu0
print('   6B <= 6 (D + u - mu0) = %d d,  3 dim EE <= 3 mu0 = %d,  D - u = %d;  total %d d'
      % (6 * B, 3 * mu0, D - u, 6 * B + 3 * mu0 + D - u))
print('   so the whole constant 24 is 6 x (D + u): six entries times the doubled pair space')
print('done')
