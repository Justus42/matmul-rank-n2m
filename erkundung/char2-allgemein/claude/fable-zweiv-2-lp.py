# Rows from the variation of the first left row and from the injectivity of
# the evaluation G_0^3 -> inputs, tested in the GA-LP.
#
# Call:  python3 -I -B fable-zweiv-2-lp.py
#
# Loads fable-zweiv-lp.py from its own directory (which executes the LP code
# of chatgpt-zweiv.md, appendix A) and adds single rows. Needs sympy and scipy.
import importlib.util
import os

HERE = os.path.dirname(os.path.abspath(__file__))
spec = importlib.util.spec_from_file_location('fzlp', os.path.join(HERE, 'fable-zweiv-lp.py'))
lp = importlib.util.module_from_spec(spec)
spec.loader.exec_module(lp)
Q, solve = lp.Q, lp.solve

R1 = ('3t<=s+6R', dict(t=3, s=-1, R=-6))
R2 = ('3t<=s+9R-3EE', dict(t=3, s=-1, R=-9, EE=3))
R3 = ('3t<=s', dict(t=3, s=-1))
EV = ('3(N-2R)<=m', lp.with_m(1, n=3, B=-3, R=-6))
S1 = ('2t<=N+2R', dict(t=2, n=-1, B=1, R=-2))
S2 = ('2t<=N+2R+v', dict(t=2, n=-1, B=1, R=-2, v=-1))
CASES = [[R1], [R2], [R1, R2], [R3], [EV], [EV, R1], [S1], [S1, R1], [S2], [S2, R1], [S2, R1, R2]]


def main():
    print('target 606/125 = %.6f' % float(lp.TARGET))
    print('%-28s | %-34s | %-34s' % ('extra rows', 'GA', 'GA+DK+RET'))
    for rows in CASES:
        cells = []
        for base in ([], lp.DK + lp.RET):
            val, _ = solve('all', base + rows, verbose=False)
            rm = (24 + val) / 5
            cells.append('%-10s %.6f %s' % (rm, float(rm), '>=target' if rm >= lp.TARGET else '<target '))
        print('%-28s | %-34s | %-34s' % (' & '.join(n for n, _ in rows), cells[0], cells[1]))


if __name__ == '__main__':
    main()
