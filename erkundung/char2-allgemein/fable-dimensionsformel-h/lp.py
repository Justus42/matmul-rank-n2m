# Außerhalb der Stufen, ungeprüft, kein Status.
"""Linear and integer programs for fable-dimensionsformel-h.md.

Rows and variables are those of ../opus-kubik-fq/lp_steigung.py and
../opus-kubik-fq/ilp_laengen.py (imported).  New row of this report:

  MAC : s - w <= v + floor(v/3)        (LP form: 3s - 4v - 3w <= 0)
  MACq: j_q >= s - (q+5)(q-2)/6 * v    (sum of the Macaulay bounds hf(k) <= (k+1) v / 3, k = 3..q)
  JMAC: 2v <= 3 v0, v0 = m - n = 2m/5 + 3x/5 - g - d - e   (Macaulay one level up)

Usage: python3 lp.py [MMAX]
"""
import os, sys
from fractions import Fraction as Fr
import numpy as np
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'opus-kubik-fq'))
import lp_steigung as L   # noqa: E402
import ilp_laengen as I   # noqa: E402
from scipy.optimize import milp, LinearConstraint, Bounds  # noqa: E402

row = L.row
MAC = (row(s=3, v=-4, w=-3), 0.0)
# JMAC with m = 1: 2v - 3*(2/5 + 3x/5 - g - d - e) <= 0  ->  2v - 9x/5 + 3g + 3d + 3e <= 6/5
JMAC = (row(v=2) - 1.8 * L.X + row(g=3, d=3, e=3), 1.2)


def exact_certificate(rows, mu, lam_eq):
    """x + sum mu_i (A_i z - b_i) - lam_eq (E z - 3) >= const for all z >= 0."""
    def frow(r_): return [Fr(t).limit_denominator(1000) for t in r_]
    tot = frow(L.X); const = Fr(0)
    for (A_, b_), m_ in zip(rows, mu):
        tot = [a + m_ * b for a, b in zip(tot, frow(A_))]
        const -= m_ * Fr(b_).limit_denominator(1000)
    tot = [a - lam_eq * b for a, b in zip(tot, frow(L.EQ[0]))]
    return all(t >= 0 for t in tot), dict(zip(L.V, map(str, tot))), 3 * lam_eq + const


if __name__ == '__main__':
    base = ['h7', 'h11', 'h15', 'w<=s']
    print('Vergleich: 1626/335 = %.5f, 3303/680 = %.5f, 345/71 = %.5f, 277/57 = %.5f, 39/8 = %.5f' % (
        1626 / 335, 3303 / 680, 345 / 71, 277 / 57, 39 / 8))
    print()
    print('Frage 1 (jeder Koerper mit 2 != 0, Zeilen von slope_1626_moving):')
    L.show('A   Lean-Zeilen', base)
    L.show('A + MAC', base, [MAC])
    L.show('A + MAC + JMAC', base, [MAC, JMAC])
    print()
    print('Frage 2 (F_3, Moore-Lemma Lq):')
    L.show('Bq  A + Lq + N1 (Opus, lam = 2)', base + ['Lq', 'N1'])
    L.show('M   A + Lq + MAC (lam = 4/3)', base + ['Lq'], [MAC])
    L.show('M2  A + Lq + MAC + N2 (N2: Prosa)', base + ['Lq', 'N2'], [MAC])
    L.show('M0  nur DIM + L + MAC', ['w<=s', 'L'], [MAC])
    print()
    print('Schwelle mit Lq: w >= s - lam*v')
    for lam in [Fr(0), Fr(1, 2), Fr(1), Fr(4, 3), Fr(3, 2), Fr(2)]:
        xf, slope, _, _ = L.solve(base + ['Lq'], [(row(s=1, v=-float(lam), w=-1), 0.0)])
        print('   lam = %-4s  Steigung %-10s = %.5f' % (lam, slope, float(slope)))
    print()
    # exact certificate for M
    names = ['h11', 'h15', 'Lq']
    xf, slope, sol, duals = L.solve(base + ['Lq'], [MAC])
    print('Duale von M:', {k: str(v_) for k, v_ in duals.items()})
    rows = [L.BASE['h11'], L.BASE['h15'], L.NEW['Lq'], MAC]
    mu = [duals.get('h11', Fr(0)), duals.get('h15', Fr(0)), duals.get('Lq', Fr(0)), duals.get('extra', Fr(0))]
    for lam_eq_den in range(1, 20000):
        lam_eq = Fr(round(float(xf) / 3 * lam_eq_den), lam_eq_den)
        if 3 * lam_eq == xf: break
    ok, rest, bound = exact_certificate(rows, mu, lam_eq)
    print('Zertifikat M (exakt): Rest >= 0: %s, x/m >= %s, Steigung >= %s = %.5f' % (
        ok, bound, Fr(24, 5) + bound / 5, float(Fr(24, 5) + bound / 5)))
    print('   Multiplikatoren (h11, h15, Lq, MAC):', [str(t) for t in mu], ' DIM2:', lam_eq)
    print('   Restkoeffizienten:', rest)
    print()
    print('Allgemeines q: Lemma Lq auf J_q mit MACq statt der Kernzaehlung')
    for q in (3, 5, 7):
        lam = Fr((q + 5) * (q - 2), 6)
        xf, slope = L.solve(['h7', 'h11', 'h15', 'Lq'], [(row(s=1, v=-float(lam), w=-1), 0.0)])[:2]
        print('   q = %d (2 != 0): lam = %s, Steigung %s = %.5f' % (q, lam, slope, float(slope)))
    VV = L.V + ['pY']; jx = {k: i for i, k in enumerate(VV)}
    def r2(**c):
        r_ = np.zeros(len(VV))
        for k, val in c.items(): r_[jx[k]] = val
        return r_
    XX = r2(v=1, g=1, d=2, e=2, h=1)
    E2 = r2(s=5) + 8 * XX - r2(g=10, d=15, e=15, h=5)
    char2 = [r2(bE=1, EE=1, qY=1, g=-2, d=-4), r2(s=2, pY=2, bE=1, aS=1, EE=2, g=-6, d=-12),
             r2(s=4, bE=-5, v=-5, qY=-1, pY=-1, EE=-3, aS=-1), r2(w=1, s=-1)]
    for q in (4, 8):
        lam = Fr((q + 5) * (q - 2), 6)
        rows2 = char2 + [r2(w=2, qY=1, g=-1, d=-2), r2(s=1, v=-float(lam), w=-1)]
        xf, slope = L.solve_generic(rows2, (XX, E2))
        print('   q = %d (char 2, Zeilen von slope_165_moving): lam = %s, Steigung %s = %.5f' % (q, lam, slope, float(slope)))

    # ---------------- integer lengths over F_3 ----------------
    mmax = int(sys.argv[1]) if len(sys.argv) > 1 else 80
    V2 = I.V + ['k']                      # k = floor(v/3) as integer variable with 3k <= v
    def ext(r_): return np.append(r_, 0.0)
    def rk(**c):
        r_ = np.zeros(len(V2))
        for key, val in c.items(): r_[V2.index(key)] = val
        return r_
    NEWR = [rk(k=3, v=-1), rk(s=1, w=-1, v=-1, k=-1)]     # 3k <= v ; s - w <= v + k
    SMALL = [ext(r_) for r_ in I.B_SMALL] + NEWR; SMALL_RHS = I.B_SMALL_RHS + [0, 0]
    BIG = [ext(r_) for r_ in I.B_BIG] + NEWR; BIG_RHS = I.B_BIG_RHS + [0, 0]

    def feas(m, r, rows, rhs, fix=None):
        x = 5 * r - 24 * m
        if x < 0: return False
        eqs = [ext(I.XR), ext(I.row(s=5) + 8 * I.XR - I.row(g=10, d=15, e=15, h=5))]
        lo = np.zeros(len(V2)); hi = np.full(len(V2), 10.0 * m + 10)
        for key, val in (fix or {}).items(): lo[V2.index(key)] = hi[V2.index(key)] = val
        cons = [LinearConstraint(np.array(eqs), [x, 3 * m], [x, 3 * m]),
                LinearConstraint(np.array(rows), -np.inf, np.array(rhs, dtype=float))]
        return milp(np.zeros(len(V2)), constraints=cons, integrality=np.ones(len(V2)), bounds=Bounds(lo, hi)).status == 0

    def feasM(m, r, fix=None):
        return feas(m, r, SMALL, SMALL_RHS, fix) or feas(m, r, BIG, BIG_RHS, fix)

    def smallestM(m):
        r = (24 * m + 4) // 5
        while not feasM(m, r): r += 1
        return r

    print()
    print('Ganzzahlig ueber F_3: B = Opus (A + Lq + N1), M = B + MAC')
    print(' m  Yang+7  1626/335  A(Lean)  B(Opus)  M(neu)  oben(B-043)  M>B')
    gains = []; top = []
    for m in range(12, mmax + 1):
        y7 = -(-(24 * m + 7) // 5); s1626 = -(-(1626 * m) // 335)
        a = I.smallest(m, I.A_ROWS); b = I.smallest(m, 'B'); mm = smallestM(m)
        up = 5 * m - (2 * m) // 25
        if mm > b: gains.append(m)
        if mm >= up: top.append(m)
        print('%2d  %5d  %8d  %7d  %7d  %6d  %11d  %s' % (m, y7, s1626, a, b, mm, up, 'ja' if mm > b else ''))
    print('m mit M > B:', gains)
    print('m mit M = obere Schranke:', top)
    m, r = 17, 83
    pb = I.surviving_profiles(m, r, 'B')
    pm = [p for p in pb if feasM(m, r, dict(v=p[0], g=p[1], d=p[2], e=p[3], h=p[4], s=p[6]))]
    print('(m, r) = (17, 83): Profile (v,g,d,e,h*,n,s), die B ueberstehen: %d; die M ueberstehen: %d' % (len(pb), len(pm)))
    print('   M-Ueberlebende:', pm)
