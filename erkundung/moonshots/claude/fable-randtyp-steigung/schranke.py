"""Arithmetic behind the report: the linear certificate for 20 m >= 181 k and the integer profile count.

Part A checks, with exact integer linear forms, that 20m - 181k is a nonnegative combination of the
inequalities used in the report.  Part B enumerates the necessary integer profiles (no schemes are
searched) with and without the new row and prints where the new row first helps.
"""
from fractions import Fraction

# ---------------------------------------------------------------- Part A
VARS = ['m', 'k', 'g', 'd', 'e', 'q', 'rho', 'u', 'D1', 'a2', 'K2']


def form(**kw):
    return {v: Fraction(kw.get(v, 0)) for v in VARS}


def add(*terms):
    out = form()
    for c, f in terms:
        for v in VARS:
            out[v] += Fraction(c) * f[v]
    return out


rows = {
    # HP_2 <= S:  6n - K2 <= 2m - k - g  with  n = 3k + g + d + e
    'I1 (HP2 in S)': form(m=2, k=-19, g=-7, d=-6, e=-6, K2=1),
    # dim HP_1 = 3n - rho <= m
    'I2 (HP1 in J)': form(m=1, k=-9, g=-3, d=-3, e=-3, rho=1),
    # Theorem 1:  K2 <= 7 D1 + 5 u - 3 a''
    'I3 (Satz 1)': form(D1=7, u=5, a2=-3, K2=-1),
    'I4 (rho <= u)': form(u=1, rho=-1),
    'I5 (u <= D1)': form(D1=1, u=-1),
    'I6 (D1 <= g+d+q)': form(g=1, d=1, q=1, D1=-1),
    'I7 (q <= g+d)': form(g=1, d=1, q=-1),
    'a2 >= 0': form(a2=1),
    'g >= 0': form(g=1),
    'e >= 0': form(e=1),
}
weights = {'I1 (HP2 in S)': 1, 'I2 (HP1 in J)': 18, 'I3 (Satz 1)': 1, 'I4 (rho <= u)': 18, 'I5 (u <= D1)': 23,
           'I6 (D1 <= g+d+q)': 30, 'I7 (q <= g+d)': 30, 'a2 >= 0': 3, 'g >= 0': 1, 'e >= 0': 60}
total = add(*[(weights[name], rows[name]) for name in rows])
target = form(m=20, k=-181)
assert total == target, total
print('Part A: 20m - 181k = ' + ' + '.join('%d*[%s]' % (weights[n], n) for n in rows))
print('        certificate verified;  181 r >= 885 m  (r = 5m - k),  885/181 - 44/9 = %s' % (Fraction(885, 181) - Fraction(44, 9)))
for beta in (6, 8, 12, 17, 24):
    # K2 <= beta (g + d) at g = 0, with q = d and rho = 2d:  m >= 9k + d,  2m >= 19k - (beta - 6) d
    ratio = Fraction(9 * beta - 35, beta - 4)
    print('        if dim K2(H) <= %2d (g+d):  m/k >= %s = %.4f,  slope >= %.5f' % (beta, ratio, float(ratio), 5 - 1 / float(ratio)))

# ---------------------------------------------------------------- Part B


def feasible(m, k, new):
    """Is there a necessary integer profile (g, d, e, h*) for length 5m - k?  Old rows as in
    chatgpt-f2-kopplungspreis-44-9/pruefer.py; the new row is 6n - dim S <= 24 (g + d)."""
    rest = m - 8 * k
    if rest < 0:
        return None
    for g in range(rest // 2 + 1):
        for d in range((rest - 2 * g) // 3 + 1):
            for e in range((rest - 2 * g - 3 * d) // 3 + 1):
                n = 3 * k + g + d + e
                if 2 * g > d + e or 2 * n > m:
                    continue
                dimS = 2 * m - k - g
                if d == 0 and 6 * n > dimS:
                    continue
                alo = max(0, 3 * n - m)
                ahi = g + 2 * d - (1 if (g == 0 and d > 0) else 0)
                if alo > ahi:
                    continue
                if new and 6 * n - dimS > 24 * (g + d):
                    continue
                return (g, d, e, rest - 2 * g - 3 * d - 3 * e, n, alo)
    return None


def kmax(m, new):
    k = m // 8
    while k > 0 and feasible(m, k, new) is None:
        k -= 1
    return k


print()
print('Part B: largest saving k = 5m - r that survives the integer rows')
print('  m | old (rows of the 44/9 report) | new (with Satz 1) | floor(20m/181) | r >= old | r >= new')
first = None
M = 700
tab = {}
for m in range(1, M + 1):
    ko, kn = kmax(m, False), kmax(m, True)
    assert kn <= ko, (m, ko, kn)
    assert 181 * (5 * m - kn) >= 885 * m, m
    tab[m] = (ko, kn)
    if first is None and kn < ko:
        first = m
print('  first m with new < old: %d' % first)
improved = [m for m in tab if tab[m][1] < tab[m][0]]
print('  m <= %d with new < old: %d values; the first twelve: %s' % (M, len(improved), improved[:12]))
for m in (99, 209, 218, 227, 371, 380, 500, 600, 700):
    ko, kn = tab[m]
    print('  %3d | %2d | %2d | %2d | %4d | %4d' % (m, ko, kn, 20 * m // 181, 5 * m - ko, 5 * m - kn))

print()
print('Part C: the boundary type m = 9k + 2, g = e = 0, d = 1, rho_H = 1, q = dOmega = 1, u <= 2')
for k in (5, 10, 22, 23, 30):
    m = 9 * k + 2
    n = 3 * k + 1
    need = 6 * n - (2 * m - k)          # dim K2(H) >= k + 2
    cap = 7 * 2 + 5 * 2                 # D1 <= d + q = 2, u <= 2, a'' >= 0
    print('  k = %2d, m = %3d: dim K2(H) >= %2d, Satz 1 allows at most %d -> %s' % (k, m, need, cap, 'excluded' if need > cap else 'not excluded'))
