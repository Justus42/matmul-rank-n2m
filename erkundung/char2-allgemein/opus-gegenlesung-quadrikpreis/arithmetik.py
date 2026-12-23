"""Independent exact arithmetic for the review of Dot's Satz Q (chatgpt-quadrikpreis-allgemein.md, sections 4-5).

Part A re-derives the linear forms Q, Q1', QP from Q1 and Q2 and checks Dot's three certificates
coefficient by coefficient (own encoding, standard library only).
Part B solves the linear programs  min m/k  under several row sets with an exact two-phase simplex
over the rationals, and checks primal feasibility of the optimum and the dual certificate exactly.
Nothing here enumerates schemes.
"""
from fractions import Fraction as Fr

V = ['m', 'k', 'g', 'd', 'e', 'q', 'rho', 'u', 'D', 'mu', 'K', 't']


def f(**kw):
    return {v: Fr(kw.get(v, 0)) for v in V}


def comb(*terms):
    out = {v: Fr(0) for v in V}
    for c, row in terms:
        for v in V:
            out[v] += Fr(c) * row[v]
    return out


def show(row):
    return ' '.join('%+d%s' % (row[v], v) if row[v].denominator == 1 else '%+s%s' % (row[v], v)
                    for v in V if row[v] != 0)


# all rows are "form >= 0"
I1 = f(m=2, k=-19, g=-7, d=-6, e=-6, K=1)        # HP2 in S, n = 3k+g+d+e, dim S = 2m-k-g
I2 = f(m=1, k=-9, g=-3, d=-3, e=-3, rho=1)       # HP1 in J
ALT = f(D=7, u=5, mu=-3, K=-1)                   # Fable, Satz 1
Q1 = f(D=13, u=5, rho=-18, t=6, K=-1)            # Dot (Q1)
Q2 = f(D=13, u=2, rho=-9, t=-1, K=-1)            # Dot (Q2)
TMAX = f(u=3, rho=-3, t=-1)                      # t <= dim Z_a <= 3(u - rho)
DU = f(D=1, u=-1)                                # U in D1
AD = f(g=1, d=1, q=1, D=-1)                      # D <= g+d+q (Fable P1)
QG = f(g=1, d=1, q=-1)                           # q <= g+d (qOm_le)
UR = f(u=1, rho=-1)                              # rho <= u (I4)
K3 = f(K=1, rho=-3)                              # K >= 3 rho (multiples of linear relations)
Q = comb((1, Q1), (6, Q2))
Q1P = comb((1, Q1), (6, TMAX))
QP = comb((1, Q), (5, Q1P))

print('Part A: linear forms')
print('  Q1 + 6 Q2       :', show(Q))
print('  Q1 + 6 TMAX     :', show(Q1P))
print('  Q + 5 Q1prime   :', show(QP))
assert Q == f(D=91, u=17, rho=-72, K=-7)
assert Q1P == f(D=13, u=23, rho=-36, K=-1)
assert QP == f(D=156, u=132, rho=-252, K=-12)
# QP with D, u <= A*: 13D + 11u - 21 rho <= 24 A* - 21 rho
QPA = comb((Fr(1, 12), QP), (11, DU), (24, AD))
assert QPA == f(g=24, d=24, q=24, rho=-21, K=-1)
print('  QP/12 + 11(D-u) + 24(A*-D):', show(QPA), ' i.e. K <= 3 rho + 24 (g+d+q-rho)')

certs = {
    '68m >= 619k + 7g + 204e (Dot, with Fable Satz 1)':
        ([(28, I1), (216, I2), (7, ALT), (3, Q), (86, DU), (408, AD), (408, QG),
          (21, f(mu=1)), (28, f(g=1)), (816, f(e=1))], f(m=272, k=-2476)),
    '86m >= 781k + ... (Dot, without Satz 1)':
        ([(7, I1), (72, I2), (1, Q), (17, DU), (108, AD), (108, QG), (49, f(g=1)), (42, f(d=1)), (258, f(e=1))],
         f(m=86, k=-781)),
    '72m >= 655k + 7g + 216e + 14 rho (own, without Satz 1, with rho >= 0)':
        ([(7, I1), (58, I2), (1, Q), (17, DU), (108, AD), (108, QG), (7, f(g=1)), (216, f(e=1)), (14, f(rho=1))],
         f(m=72, k=-655)),
    '10m >= 91k + g + 30e + rho + t (own, Q2 alone, without Satz 1 and without Q1)':
        ([(1, I1), (8, I2), (1, Q2), (2, DU), (15, AD), (15, QG), (1, f(g=1)), (30, f(e=1)), (1, f(rho=1)), (1, f(t=1))],
         f(m=10, k=-91)),
}
for name, (terms, target) in certs.items():
    assert all(c >= 0 for c, _ in terms)
    got = comb(*terms)
    assert got == target, (name, show(got))
    print('  certificate ok:', name)
# Dot's certificate without Satz 1 uses d >= 0; it can be replaced by q >= 0:
alt = comb((7, I1), (72, I2), (1, Q), (17, DU), (108, AD), (150, QG), (7, f(g=1)), (42, f(q=1)), (258, f(e=1)))
assert alt == f(m=86, k=-781)
print('  same with q >= 0 instead of d >= 0: ok')


# ------------------------------------------------------------------ exact simplex
def simplex_min(c, A, b):
    """min c.x s.t. A x >= b, x >= 0 (all rational).  Two-phase tableau simplex, Bland's rule.
    Returns (value, x)."""
    mrows, n = len(A), len(c)
    # A x - s + a = b with b >= 0 after sign flip where needed
    rows = []
    for i in range(mrows):
        coef = [Fr(x) for x in A[i]]
        sl = [Fr(0)] * mrows
        sl[i] = Fr(-1)
        rhs = Fr(b[i])
        if rhs < 0:
            coef = [-x for x in coef]
            sl = [-x for x in sl]
            rhs = -rhs
        rows.append(coef + sl + [Fr(0)] * mrows + [rhs])
        rows[-1][n + mrows + i] = Fr(1)
    N = n + 2 * mrows
    basis = [n + mrows + i for i in range(mrows)]

    def pivot(r, col):
        pv = rows[r][col]
        rows[r] = [x / pv for x in rows[r]]
        for i in range(mrows):
            if i != r and rows[i][col] != 0:
                fac = rows[i][col]
                rows[i] = [x - fac * y for x, y in zip(rows[i], rows[r])]
        basis[r] = col

    def run(cost, allowed):
        while True:
            # reduced costs
            red = []
            for j in range(N):
                if j not in allowed:
                    red.append(None)
                    continue
                rc = cost[j] - sum(cost[basis[i]] * rows[i][j] for i in range(mrows))
                red.append(rc)
            ent = next((j for j in range(N) if red[j] is not None and red[j] < 0), None)
            if ent is None:
                return
            best = None
            for i in range(mrows):
                if rows[i][ent] > 0:
                    ratio = rows[i][-1] / rows[i][ent]
                    if best is None or ratio < best[0] or (ratio == best[0] and basis[i] < basis[best[1]]):
                        best = (ratio, i)
            assert best is not None, 'unbounded'
            pivot(best[1], ent)

    cost1 = [Fr(0)] * (n + mrows) + [Fr(1)] * mrows
    run(cost1, set(range(N)))
    assert sum(rows[i][-1] for i in range(mrows) if basis[i] >= n + mrows) == 0, 'infeasible'
    # drive artificials out of the basis where possible
    for i in range(mrows):
        if basis[i] >= n + mrows:
            col = next((j for j in range(n + mrows) if rows[i][j] != 0), None)
            if col is not None:
                pivot(i, col)
    cost2 = [Fr(x) for x in c] + [Fr(0)] * (2 * mrows)
    run(cost2, set(range(n + mrows)))
    x = [Fr(0)] * N
    for i in range(mrows):
        x[basis[i]] = rows[i][-1]
    return sum(Fr(ci) * xi for ci, xi in zip(c, x[:n])), x[:n]


def lp(rows, free_rho=False, label=''):
    """min m with k = 1 under rows (form >= 0); all variables >= 0 unless free_rho."""
    vars_ = [v for v in V if v != 'k'] + (['rhominus'] if free_rho else [])
    A, b = [], []
    for row in rows:
        A.append([row[v] if v != 'rhominus' else -row['rho'] for v in vars_])
        b.append(-row['k'])
    c = [1 if v == 'm' else 0 for v in vars_]
    val, x = simplex_min(c, A, b)
    pt = dict(zip(vars_, x))
    pt['k'] = Fr(1)
    if free_rho:
        pt['rho'] = pt['rho'] - pt.pop('rhominus')
    for row in rows:   # exact primal feasibility of the optimum
        assert sum(row[v] * pt.get(v, 0) for v in V) >= 0
    slope = 5 - 1 / val
    print('  %-58s m/k >= %-9s = %.6f  slope %s = %.7f' % (label, val, float(val), slope, float(slope)))
    return val, pt


BASE = [I1, I2, DU, AD, QG]
print()
print('Part B: exact LP optima of m/k (k = 1), all quantities >= 0 unless stated')
v0, _ = lp(BASE + [ALT, UR], label='Fable: I1, I2, Satz 1, rho <= u')
assert v0 == Fr(181, 20)
v1, p1 = lp(BASE + [ALT, Q], label='Dot certificate rows: I1, I2, Satz 1, Q')
assert v1 == Fr(619, 68)
v1b, _ = lp(BASE + [ALT, Q1, Q2, TMAX, UR, K3], label='all rows: + Q1, Q2, t <= 3(u-rho), rho <= u, K >= 3 rho')
assert v1b == Fr(619, 68)
v2, _ = lp(BASE + [Q], free_rho=True, label='without Satz 1: I1, I2, Q, rho free')
assert v2 == Fr(781, 86)
v3, p3 = lp(BASE + [Q], label='without Satz 1: I1, I2, Q, rho >= 0')
assert v3 == Fr(655, 72)
v4, p4 = lp(BASE + [Q1, Q2, TMAX, UR, K3], label='without Satz 1: Q1, Q2, t >= 0, t <= 3(u-rho), rho <= u, K >= 3 rho')
assert v4 == Fr(91, 10)
v4b, _ = lp(BASE + [Q2], label='without Satz 1: I1, I2, Q2 alone (t >= 0, rho >= 0)')
assert v4b == Fr(91, 10)
v5, _ = lp(BASE + [QPA, K3, UR], label='QP alone (K <= 3 rho + 24(A*-rho)), I1, I2')
assert v5 == Fr(145, 16)
print('  optimum point without Satz 1 (rows Q1, Q2):', {k_: str(v_) for k_, v_ in p4.items() if v_})
print('  Dot corner (with Satz 1):', {k_: str(v_) for k_, v_ in p1.items() if v_})
print('all checks passed')
