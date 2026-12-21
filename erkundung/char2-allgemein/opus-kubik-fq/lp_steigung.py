# Außerhalb der Stufen, ungeprüft, kein Status.
"""Linear programs for the slope over F_3 (2 != 0).

Normalise m = 1 and minimise x = 5r - 24m.  Slope r/m = 24/5 + x/5.
Variables (all >= 0): v, g, d, e, h (= h_*), s, bE, EE, qY, aS, w.

Rows taken over from lean/YangBounds/Slope558.lean (slope_1626_moving, 2 != 0):
  h7 : bE + EE + qY            <= 2 (g + 2d)
  h11: 2s + bE + aS + 2 EE     <= 6 (g + 2d)
  h15: 5s <= 6 bE + 6 v + qY + 3 EE
  DIM1: x = v + g + 2d + 2e + h;   DIM2: 5s = 3m - 8x + 10g + 15d + 15e + 5h
New rows of this report:
  L  : 2w <= g + 2d               (Moore lemma, weak form, w' <= w)
  Lq : 2w + qY <= g + 2d          (Moore lemma 3w - w' <= u_S with Lean first_budget u_S + qY <= g + 2d)
  N1 : w >= 3s - 2n = s - 2v      (definition of I, generic kernel count)
  N2 : w >= 3s - 3bE - 2(g + 2d)  (rho_H budget via psi; prose inputs)
  N0 : 2s <= 3bE + 2(g + 2d)      (same budget with w <= s only; no lemma)
  HYP(lam): w >= s - lam*v        (hypothetical sharper inner-space bound)
Exact optimum is recovered as a fraction; the dual certificate is printed.

Usage: python3 lp_steigung.py
"""
from fractions import Fraction
import numpy as np
from scipy.optimize import linprog

V = ['v', 'g', 'd', 'e', 'h', 's', 'bE', 'EE', 'qY', 'aS', 'w']
ix = {k: i for i, k in enumerate(V)}


def row(**c):
    r = np.zeros(len(V))
    for k, val in c.items(): r[ix[k]] = val
    return r


X = row(v=1, g=1, d=2, e=2, h=1)                         # x
# DIM2 with x substituted: 5s + 8x - 10g - 15d - 15e - 5h = 3
EQ = [row(s=5) + 8 * X - row(g=10, d=15, e=15, h=5)]
EQB = [3.0]

BASE = {
    'h7': (row(bE=1, EE=1, qY=1, g=-2, d=-4), 0.0),
    'h11': (row(s=2, bE=1, aS=1, EE=2, g=-6, d=-12), 0.0),
    'h15': (row(s=5, bE=-6, v=-6, qY=-1, EE=-3), 0.0),
    'w<=s': (row(w=1, s=-1), 0.0),
}
NEW = {
    'L': (row(w=2, g=-1, d=-2), 0.0),
    'Lq': (row(w=2, qY=1, g=-1, d=-2), 0.0),
    'N1': (row(s=1, v=-2, w=-1), 0.0),
    'N2': (row(s=3, bE=-3, g=-2, d=-4, w=-1), 0.0),
    'N0': (row(s=2, bE=-3, g=-2, d=-4), 0.0),
    'HYPw=s': (row(s=1, w=-1), 0.0),
}


def solve(names, extra=()):
    rows = [BASE[k] if k in BASE else NEW[k] for k in names] + list(extra)
    A = np.array([r for r, _ in rows]); b = np.array([c for _, c in rows])
    res = linprog(X, A_ub=A, b_ub=b, A_eq=np.array(EQ), b_eq=np.array(EQB),
                  bounds=[(0, None)] * len(V), method='highs')
    assert res.status == 0, res.message
    xf = Fraction(res.fun).limit_denominator(10000)
    slope = Fraction(24, 5) + xf / 5
    sol = {k: Fraction(val).limit_denominator(10000) for k, val in zip(V, res.x) if abs(val) > 1e-9}
    duals = {nm: Fraction(-mu).limit_denominator(10000) for nm, mu in zip(names + ['extra'] * len(extra), res.ineqlin.marginals) if abs(mu) > 1e-9}
    return xf, slope, sol, duals


def show(title, names, extra=()):
    xf, slope, sol, duals = solve(names, extra)
    print('%-58s x/m = %-8s Steigung = %-9s = %.5f' % (title, xf, slope, float(slope)))
    print('      Optimum: %s' % {k: str(v_) for k, v_ in sol.items()})
    print('      aktive Zeilen (Duale): %s' % {k: str(v_) for k, v_ in duals.items()})
    return slope


if __name__ == '__main__':
    base = ['h7', 'h11', 'h15', 'w<=s']
    print('Vergleich: 165/34 = %.5f, 1626/335 = %.5f, 39/8 = %.5f, 29/6 = %.5f' % (
        165 / 34, 1626 / 335, 39 / 8, 29 / 6))
    print()
    show('A  Lean-Zeilen (2 != 0)', base)
    show('B  A + Lemma L + N1', base + ['L', 'N1'])
    show('Bq A + Lemma Lq + N1  (Hauptfassung)', base + ['Lq', 'N1'])
    show('Cq A + Lq + N1 + N2', base + ['Lq', 'N1', 'N2'])
    show('B0 nur DIM + L + N1 (ohne Lean-Zeilen)', ['w<=s', 'L', 'N1'])
    show('C0 A + N0 (Prosa-Budget, ohne Lemma)', base + ['N0'])
    show('C  A + L + N1 + N2', base + ['L', 'N1', 'N2'])
    show('D  A + L + Hypothese w = s', base + ['L', 'HYPw=s'])
    print()
    print('Schwelle: A + L + Hypothese w >= s - lam*v')
    for lam in [Fraction(0), Fraction(1, 4), Fraction(1, 2), Fraction(2, 3), Fraction(1), Fraction(3, 2), Fraction(2)]:
        xf, slope, _, _ = solve(base + ['L'], [(row(s=1, v=-float(lam), w=-1), 0.0)])
        print('   lam = %-4s  Steigung %-10s = %.5f   %s' % (
            lam, slope, float(slope), 'ueber 1626/335' if slope > Fraction(1626, 335) else 'nicht ueber 1626/335'))


def certificate(names, mu, lam_eq):
    """Exact check: X + sum mu_i A_i - lam_eq * E >= 0 componentwise, with
    E z = 3 (DIM2, m = 1).  Then x >= 3 * lam_eq for every feasible profile."""
    Fr = Fraction
    def frow(r_): return [Fr(int(round(t * 6)), 6) for t in r_]   # rows have integer or half entries
    tot = frow(X)
    for nm in names:
        A_ = frow((BASE[nm] if nm in BASE else NEW[nm])[0])
        tot = [a + mu[nm] * b for a, b in zip(tot, A_)]
    E = frow(EQ[0])
    tot = [a - lam_eq * b for a, b in zip(tot, E)]
    return all(t >= 0 for t in tot), dict(zip(V, map(str, tot))), 3 * lam_eq


if __name__ == '__main__':
    print()
    for title, names, mu, lam_eq in [
        ('B ', ['h7', 'h11', 'h15', 'L', 'N1'],
         {'h7': Fraction(5, 171), 'h11': Fraction(25, 171), 'h15': Fraction(5, 171),
          'L': Fraction(35, 2052), 'N1': Fraction(35, 1026)}, Fraction(97, 1026)),
        ('Bq', ['h11', 'h15', 'Lq', 'N1'],
         {'h11': Fraction(21, 136), 'h15': Fraction(7, 272), 'Lq': Fraction(7, 272),
          'N1': Fraction(11, 272)}, Fraction(13, 136))]:
        ok, rest, bound = certificate(names, mu, lam_eq)
        print('Zertifikat %s (exakt): Rest >= 0: %s, x/m >= %s, Steigung >= %s' % (
            title, ok, bound, Fraction(24, 5) + bound / 5))
        print('   Multiplikatoren:', {k: str(v_) for k, v_ in mu.items()}, ' DIM2:', lam_eq)
        print('   Restkoeffizienten:', rest)
    print('   3303/680 > 1626/335: %s; > 165/34: %s; 3303/680 > 1661/342: %s' % (
        Fraction(3303, 680) > Fraction(1626, 335), Fraction(3303, 680) > Fraction(165, 34),
        Fraction(3303, 680) > Fraction(1661, 342)))


def solve_generic(rows, eqrow):
    """Same LP with an explicit list of rows over the variable list VV."""
    A = np.array(rows); b = np.zeros(len(rows))
    res = linprog(eqrow[0], A_ub=A, b_ub=b, A_eq=np.array([eqrow[1]]), b_eq=np.array([3.0]),
                  bounds=[(0, None)] * len(eqrow[0]), method='highs')
    assert res.status == 0, res.message
    xf = Fraction(res.fun).limit_denominator(100000)
    return xf, Fraction(24, 5) + xf / 5


if __name__ == '__main__':
    print()
    print('Allgemeines q: Lemma Lq auf J_q, generische Kernzaehlung j_q >= s - (2^(q-1) - 2) v')
    # q = 5 (2 != 0): Lean rows of slope_1626_moving
    for q in (3, 5, 7):
        lam = 2 ** (q - 1) - 2
        xf, slope = solve(['h7', 'h11', 'h15', 'Lq'], [(row(s=1, v=-float(lam), w=-1), 0.0)])[:2]
        print('   q = %d (2 != 0, Basis 1626/335): Steigung %s = %.5f' % (q, slope, float(slope)))
    # q = 2, 4 (char 2): rows of slope_165_moving (Slope165.lean) with pY
    VV = V + ['pY']; jx = {k: i for i, k in enumerate(VV)}
    def r2(**c):
        r_ = np.zeros(len(VV))
        for k, val in c.items(): r_[jx[k]] = val
        return r_
    XX = r2(v=1, g=1, d=2, e=2, h=1)
    E2 = r2(s=5) + 8 * XX - r2(g=10, d=15, e=15, h=5)
    char2 = [r2(bE=1, EE=1, qY=1, g=-2, d=-4),                          # brent_row_seven
             r2(s=2, pY=2, bE=1, aS=1, EE=2, g=-6, d=-12),              # brent_row_eleven_pure
             r2(s=4, bE=-5, v=-5, qY=-1, pY=-1, EE=-3, aS=-1),          # quadratic_row_pure
             r2(w=1, s=-1)]
    xf, slope = solve_generic(char2, (XX, E2))
    print('   Kontrolle char 2, nur Lean-Zeilen von slope_165_moving: Steigung %s = %.5f' % (slope, float(slope)))
    for q in (2, 4, 8):
        lam = 2 ** (q - 1) - 2
        rows = char2 + [r2(w=2, qY=1, g=-1, d=-2), r2(s=1, v=-float(lam), w=-1)]
        xf, slope = solve_generic(rows, (XX, E2))
        print('   q = %d (char 2): Steigung %s = %.5f' % (q, slope, float(slope)))
