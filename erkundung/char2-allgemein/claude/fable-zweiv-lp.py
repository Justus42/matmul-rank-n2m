# Candidate rows for the GA-LP in characteristic 2.
#
# Call:  python3 -I -B fable-zweiv-lp.py
#
# The LP model is not copied: this script reads the Python block of appendix A
# of erkundung/char2-allgemein/chatgpt-zweiv.md (one directory up), executes it
# and adds single rows. Needs sympy and scipy, exactly as the source code.
# A row is a dict of coefficients c with the meaning  sum c[var] * var <= 0.
# The objective is x; the bound is r/m >= (24 + x)/5 at the LP minimum of x.
import os

HERE = os.path.dirname(os.path.abspath(__file__))
SOURCE = os.path.join(HERE, os.pardir, 'chatgpt-zweiv.md')


def source_block():
    text = open(SOURCE, encoding='utf-8').read()
    start = text.index('## Anhang A.')
    a = text.index('```python', start) + len('```python')
    b = text.index('```', a)
    return text[a:b]


NS = {'__name__': 'zv_lp'}
exec(compile(source_block(), 'chatgpt-zweiv.md:Anhang-A', 'exec'), NS)
solve, Q = NS['solve'], NS['Q']


def with_m(c, **kw):
    """Row  (kw) - c*m <= 0  with  m = (5n + 3x - 5g - 5d - 5e)/3  (DIM3 of the source)."""
    r = dict(kw)
    for var, a in dict(n=5, x=3, g=-5, d=-5, e=-5).items():
        r[var] = r.get(var, 0) - Q(c) * Q(a, 3)
    return r


DK = [('DK', dict(dT=1, L=-1, ell0=-1, t=3, v=-3, R=-6, nu=-7))]
RET = [('RET-c', dict(dT=1, n=-4, B=4, t=3, v=-1, qY=-1, R=-4, EE=2, nu=-2)),
       ('RET-v', dict(dT=1, n=-1, B=1, v=-4, qY=-1, R=-4, EE=2, nu=-2))]
TARGET = Q(606, 125)

ROWS = [
    # the cap of the assignment and weaker caps of the same shape
    ('dT<=2v+h', dict(dT=1, v=-2, h=-1)),
    ('dT<=3v+h', dict(dT=1, v=-3, h=-1)),
    ('dT<=4v+h', dict(dT=1, v=-4, h=-1)),
    ('dT<=8v+h', dict(dT=1, v=-8, h=-1)),
    ('dT<=2v+h+R+nu', dict(dT=1, v=-2, h=-1, R=-1, nu=-1)),
    ('dT<=2v+h+t/2', dict(dT=1, v=-2, h=-1, t=-Q(1, 2))),
    ('dT<=2v+h+t', dict(dT=1, v=-2, h=-1, t=-1)),
    ('dT<=2v+h+B/4', dict(dT=1, v=-2, h=-1, B=-Q(1, 4))),
    # two-shear separation of T0 = E0 cap W:  2 t0 <= N0, hence 2t <= N + a_* <= N + 2R
    ('2t<=N', dict(t=2, n=-1, B=1)),
    ('2t<=N+2R', dict(t=2, n=-1, B=1, R=-2)),
    ('2t<=N+3R-EE', dict(t=2, n=-1, B=1, R=-3, EE=1)),
    ('2t<=N+2R+v', dict(t=2, n=-1, B=1, R=-2, v=-1)),
    ('2t<=N+2R+nu+qY+h', dict(t=2, n=-1, B=1, R=-2, nu=-1, qY=-1, h=-1)),
    ('2t<=N+2R+v+nu+qY+h', dict(t=2, n=-1, B=1, R=-2, v=-1, nu=-1, qY=-1, h=-1)),
    ('2t<=N+2R+2v', dict(t=2, n=-1, B=1, R=-2, v=-2)),
    ('2t<=N+3R', dict(t=2, n=-1, B=1, R=-3)),
    ('2t<=N+2R+2nu', dict(t=2, n=-1, B=1, R=-2, nu=-2)),
    # two-shear separation of W and of H
    ('2s<=m', with_m(1, s=2)),
    ('2s<=m+v', with_m(1, s=2, v=-1)),
    ('2s<=m+2R+2nu', with_m(1, s=2, R=-2, nu=-2)),
    ('2n-N<=m', with_m(1, n=1, B=1)),
    # homogeneous rows in v alone
    ('t<=v', dict(t=1, v=-1)),
    ('s<=3v/2', dict(s=1, v=-Q(3, 2))),
    ('s<=3v', dict(s=1, v=-3)),
    ('n<=4v', dict(n=1, v=-4)),
    ('N<=2v', dict(n=1, B=-1, v=-2)),
]


def main():
    print('sources: LP code of chatgpt-zweiv.md appendix A; target 606/125 = %.6f, 63/13 = %.6f'
          % (float(TARGET), 63 / 13))
    for label, base in (('GA', []), ('GA+DK+RET', DK + RET)):
        val, _ = solve('all', base, verbose=False)
        print('%-10s base: x/m >= %s, r/m >= %s = %.6f' % (label, val, (24 + val) / 5, float((24 + val) / 5)))
    print('%-22s | %-34s | %-34s' % ('extra row', 'GA', 'GA+DK+RET'))
    for name, kw in ROWS:
        cells = []
        for base in ([], DK + RET):
            val, _ = solve('all', base + [(name, kw)], verbose=False)
            rm = (24 + val) / 5
            cells.append('%-10s %.6f %s' % (rm, float(rm), '>=target' if rm >= TARGET else '<target '))
        print('%-22s | %-34s | %-34s' % (name, cells[0], cells[1]))
    print('dual certificate for GA + row 2t<=N+2R:')
    solve('all', [ROWS[9]], verbose=True)
    print('dual certificate for GA + row 2s<=m:')
    solve('all', [('2s<=m', with_m(1, s=2))], verbose=True)


if __name__ == '__main__':
    main()
