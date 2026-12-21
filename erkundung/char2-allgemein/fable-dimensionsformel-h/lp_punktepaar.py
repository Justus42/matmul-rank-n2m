# Außerhalb der Stufen, ungeprüft, kein Status.
"""Linear and integer programs for the point-pair lemma (fable-dimensionsformel-h.md, §8).

New rows (variables and base rows as in ../opus-kubik-fq/lp_steigung.py):
  R3 : 2(2s - n) + qY <= g + 2d,  n = s + v      (F_3, pairs in W)
  R2 : 2(2n - m) + qY <= g + 2d                  (F_2, pairs in H)
  Rq : 2(2 j_{q-1} - j_{q-2}) + qY <= g + 2d     (F_q), with the Macaulay bound
       2 j_{q-1} - j_{q-2} >= s - (q^2 + 3q - 12)/6 * v  for q >= 3

Usage: python3 lp_punktepaar.py [MMAX]
"""
import os, sys
from fractions import Fraction as Fr
import numpy as np
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'opus-kubik-fq'))
import lp_steigung as L   # noqa: E402
import ilp_laengen as I   # noqa: E402
from lp import MAC, exact_certificate  # noqa: E402
from scipy.optimize import milp, LinearConstraint, Bounds  # noqa: E402

row = L.row
R3 = (row(s=2, v=-2, qY=1, g=-1, d=-2), 0.0)

if __name__ == '__main__':
    base = ['h7', 'h11', 'h15', 'w<=s']
    print('Vergleich: 1626/335 = %.5f, 3303/680 = %.5f, 2677/551 = %.5f, 345/71 = %.5f, 39/8 = %.5f' % (
        1626 / 335, 3303 / 680, 2677 / 551, 345 / 71, 39 / 8))
    print()
    print('F_3:')
    L.show('M   A + Lq + MAC (vorher)', base + ['Lq'], [MAC])
    L.show('Z   A + R3', base, [R3])
    L.show('Z+  A + R3 + Lq + MAC', base + ['Lq'], [MAC, R3])
    L.show('Z2  A + R3 + Lq + MAC + N2 (N2: Prosa)', base + ['Lq', 'N2'], [MAC, R3])
    L.show('Z0  nur DIM + R3', ['w<=s'], [R3])
    xf, slope, sol, duals = L.solve(base, [R3])
    mu = [duals.get('h7', Fr(0)), duals.get('h11', Fr(0)), duals.get('h15', Fr(0)), duals.get('extra', Fr(0))]
    rows = [L.BASE['h7'], L.BASE['h11'], L.BASE['h15'], R3]
    ok, rest, bound = exact_certificate(rows, mu, xf / 3)
    print('Zertifikat Z (exakt): Rest >= 0: %s, x/m >= %s, Steigung >= %s = %.5f' % (
        ok, bound, Fr(24, 5) + bound / 5, float(Fr(24, 5) + bound / 5)))
    print('   Multiplikatoren (h7, h11, h15, R3):', [str(t) for t in mu], ' DIM2:', xf / 3)
    print('   Restkoeffizienten:', rest)
    print()
    print('Allgemeines q, 2 != 0 (Zeilen von slope_1626_moving):')
    for q in (3, 5, 7):
        lam = Fr(q * q + 3 * q - 12, 6)
        xf, slope = L.solve(base, [(row(s=2, v=-2 * float(lam), qY=1, g=-1, d=-2), 0.0)])[:2]
        print('   q = %d: 2(s - %s v) + qY <= g + 2d, Steigung %s = %.5f' % (q, lam, slope, float(slope)))
    VV = L.V + ['pY']; jx = {k: i for i, k in enumerate(VV)}
    def r2(**c):
        r_ = np.zeros(len(VV))
        for k, val in c.items(): r_[jx[k]] = val
        return r_
    XX = r2(v=1, g=1, d=2, e=2, h=1)
    E2 = r2(s=5) + 8 * XX - r2(g=10, d=15, e=15, h=5)
    char2 = [r2(bE=1, EE=1, qY=1, g=-2, d=-4), r2(s=2, pY=2, bE=1, aS=1, EE=2, g=-6, d=-12),
             r2(s=4, bE=-5, v=-5, qY=-1, pY=-1, EE=-3, aS=-1), r2(w=1, s=-1)]
    print('Charakteristik 2 (Zeilen von slope_165_moving):')
    for q in (4, 8):
        lam = Fr(q * q + 3 * q - 12, 6)
        xf, slope = L.solve_generic(char2 + [r2(s=2, v=-2 * float(lam), qY=1, g=-1, d=-2)], (XX, E2))
        print('   q = %d: 2(s - %s v) + qY <= g + 2d, Steigung %s = %.5f' % (q, lam, slope, float(slope)))
    # F_2: cubic lemma 3s - w + qY <= g + 2d, R2 (m = 1: 4s + 4v + qY - g - 2d <= 2), R2W = R3
    from scipy.optimize import linprog
    def solve2(rows, rhs):
        res = linprog(XX, A_ub=np.array(rows), b_ub=np.array(rhs), A_eq=np.array([E2]), b_eq=[3.0],
                      bounds=[(0, None)] * len(VV), method='highs')
        xf = Fr(res.fun).limit_denominator(100000)
        return Fr(24, 5) + xf / 5, {k: str(Fr(v_).limit_denominator(10000)) for k, v_ in zip(VV, res.x) if abs(v_) > 1e-9}
    kub = r2(s=3, w=-1, qY=1, g=-1, d=-2)
    R2 = r2(s=4, v=4, qY=1, g=-1, d=-2)
    R2W = r2(s=2, v=-2, qY=1, g=-1, d=-2)
    sl, opt = solve2(char2 + [kub], [0] * 5)
    print('   F_2, Lean-Zeilen + Kubik-Lemma:            Steigung %s = %.5f  Optimum %s' % (sl, float(sl), opt))
    sl, opt = solve2(char2 + [kub, R2, R2W], [0] * 5 + [2, 0])
    print('   F_2, dazu R2 (Paare in H) und Paare in W:  Steigung %s = %.5f  Optimum %s' % (sl, float(sl), opt))
    sl, opt = solve2([r2(w=1, s=-1), R2], [0, 2])
    print('   F_2, nur DIM + R2:                         Steigung %s = %.5f  Optimum %s' % (sl, float(sl), opt))

    # ---------------- integer lengths over F_3 ----------------
    mmax = int(sys.argv[1]) if len(sys.argv) > 1 else 80
    V2 = I.V + ['k']
    def ext(r_): return np.append(r_, 0.0)
    def rk(**c):
        r_ = np.zeros(len(V2))
        for key, val in c.items(): r_[V2.index(key)] = val
        return r_
    NEWR = [rk(k=3, v=-1), rk(s=1, w=-1, v=-1, k=-1), rk(s=2, v=-2, qY=1, g=-1, d=-2)]
    SMALL = [ext(r_) for r_ in I.B_SMALL] + NEWR; SMALL_RHS = I.B_SMALL_RHS + [0, 0, 0]
    BIG = [ext(r_) for r_ in I.B_BIG] + NEWR; BIG_RHS = I.B_BIG_RHS + [0, 0, 0]

    def feas(m, r, rows, rhs, fix=None):
        x = 5 * r - 24 * m
        if x < 0: return False
        eqs = [ext(I.XR), ext(I.row(s=5) + 8 * I.XR - I.row(g=10, d=15, e=15, h=5))]
        lo = np.zeros(len(V2)); hi = np.full(len(V2), 10.0 * m + 10)
        for key, val in (fix or {}).items(): lo[V2.index(key)] = hi[V2.index(key)] = val
        cons = [LinearConstraint(np.array(eqs), [x, 3 * m], [x, 3 * m]),
                LinearConstraint(np.array(rows), -np.inf, np.array(rhs, dtype=float))]
        return milp(np.zeros(len(V2)), constraints=cons, integrality=np.ones(len(V2)), bounds=Bounds(lo, hi)).status == 0

    def feasZ(m, r, fix=None):
        return feas(m, r, SMALL, SMALL_RHS, fix) or feas(m, r, BIG, BIG_RHS, fix)

    def smallestZ(m):
        r = (24 * m + 4) // 5
        while not feasZ(m, r): r += 1
        return r

    print()
    print('Ganzzahlig ueber F_3: B = Opus (A + Lq + N1), Z = B + MAC + R3')
    print(' m  Yang+7  1626/335  A(Lean)  B(Opus)  Z(neu)  oben(B-043)  Z>B')
    gains = []; top = []
    for m in range(12, mmax + 1):
        y7 = -(-(24 * m + 7) // 5); s1626 = -(-(1626 * m) // 335)
        a = I.smallest(m, I.A_ROWS); b = I.smallest(m, 'B'); z = smallestZ(m)
        up = 5 * m - (2 * m) // 25
        if z > b: gains.append(m)
        if z >= up: top.append(m)
        print('%2d  %5d  %8d  %7d  %7d  %6d  %11d  %s' % (m, y7, s1626, a, b, z, up, 'ja' if z > b else ''))
    print('m mit Z > B:', gains)
    print('m mit Z = obere Schranke:', top)
    m, r = 17, 83
    pb = I.surviving_profiles(m, r, 'B')
    pz = [p for p in pb if feasZ(m, r, dict(v=p[0], g=p[1], d=p[2], e=p[3], h=p[4], s=p[6]))]
    print('(m, r) = (17, 83): Profile (v,g,d,e,h*,n,s), die B ueberstehen: %d; die Z ueberstehen: %d' % (len(pb), len(pz)))
    print('   Z-Ueberlebende:', pz)
