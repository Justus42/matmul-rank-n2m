# Außerhalb der Stufen, ungeprüft, kein Status.
"""Integer profile check per m: smallest length r for which an integer profile
(v,g,d,e,h,s,bE,EE,qY,aS,w >= 0) satisfies DIM1/DIM2 with x = 5r - 24m and
  A: the Lean rows h7, h11, h15 of slope_1626_moving (2 != 0), w <= s;
  B: A + Lq (2w + qY <= g + 2d: Moore lemma with Lean first_budget)
       + N1 (w >= s - 2v, and w >= s - 2v + 3 if n = v + s >= 2: Lean
       finrank_HP1_le / inner_space_bound)        [F_3, this report].
Compared with Yang+7 (B-040: 5R >= 24m + 7 for m >= 12), with the upper bound
5m - floor(2m/25) (B-043, fields with more than two elements) and, for
m = 13..16, the exact values 64, 69, 74, 79 (B-043).
Only arithmetic of necessary profile data; no decompositions are searched.

Usage: python3 ilp_laengen.py [MMAX]
"""
import sys
import numpy as np
from scipy.optimize import milp, LinearConstraint, Bounds

V = ['v', 'g', 'd', 'e', 'h', 's', 'bE', 'EE', 'qY', 'aS', 'w']
ix = {k: i for i, k in enumerate(V)}


def row(**c):
    r = np.zeros(len(V))
    for k, val in c.items(): r[ix[k]] = val
    return r


XR = row(v=1, g=1, d=2, e=2, h=1)
A_ROWS = [row(bE=1, EE=1, qY=1, g=-2, d=-4), row(s=2, bE=1, aS=1, EE=2, g=-6, d=-12),
          row(s=5, bE=-6, v=-6, qY=-1, EE=-3), row(w=1, s=-1)]
B_SMALL = A_ROWS + [row(w=2, qY=1, g=-1, d=-2), row(s=1, v=-2, w=-1), row(v=1, s=1)]   # n <= 1
B_SMALL_RHS = [0, 0, 0, 0, 0, 0, 1]
B_BIG = A_ROWS + [row(w=2, qY=1, g=-1, d=-2), row(s=1, v=-2, w=-1), row(v=-1, s=-1)]  # n >= 2
B_BIG_RHS = [0, 0, 0, 0, 0, -3, -2]
B_ROWS = 'B'


def feasible(m, r, rows, rhs=None):
    if rows == 'B':
        return feasible(m, r, B_SMALL, B_SMALL_RHS) or feasible(m, r, B_BIG, B_BIG_RHS)
    x = 5 * r - 24 * m
    if x < 0: return False
    eqs = [XR, row(s=5) + 8 * XR - row(g=10, d=15, e=15, h=5)]
    ub = np.zeros(len(rows)) if rhs is None else np.array(rhs, dtype=float)
    cons = [LinearConstraint(np.array(eqs), [x, 3 * m], [x, 3 * m]),
            LinearConstraint(np.array(rows), -np.inf, ub)]
    res = milp(np.zeros(len(V)), constraints=cons, integrality=np.ones(len(V)),
               bounds=Bounds(0, 10 * m + 10))
    return res.status == 0


def smallest(m, rows):
    r = (24 * m + 4) // 5
    while not feasible(m, r, rows): r += 1
    return r


if __name__ == '__main__':
    mmax = int(sys.argv[1]) if len(sys.argv) > 1 else 60
    exact = {13: 64, 14: 69, 15: 74, 16: 79}
    print(' m  Yang+7  1626/335  A(Lean)  B(+Lemma)  oben(B-043)  exakt  B>max(A,Yang+7,1626/335)')
    gains = []
    for m in range(12, mmax + 1):
        y7 = -(-(24 * m + 7) // 5)
        s1626 = -(-(1626 * m) // 335)
        a = smallest(m, A_ROWS); b = smallest(m, B_ROWS)
        up = 5 * m - (2 * m) // 25
        g = b > max(a, y7, s1626)
        if g: gains.append(m)
        print('%2d  %5d  %8d  %7d  %9d  %11d  %5s  %s' % (m, y7, s1626, a, b, up, exact.get(m, ''), 'ja' if g else ''))
    print('m mit Gewinn:', gains)
    print('m mit Gewinn und B = obere Schranke:', [m for m in gains if smallest(m, B_ROWS) == 5 * m - (2 * m) // 25])


def surviving_profiles(m, r, rows):
    """Integer DIM profiles (v,g,d,e,h,n,s) at (m, r) for which some
    bE, EE, qY, aS, w >= 0 satisfy the rows."""
    x = 5 * r - 24 * m
    out = []
    for g in range(x + 1):
        for d in range((x - g) // 2 + 1):
            for e in range((x - g - 2 * d) // 2 + 1):
                for h in range(x - g - 2 * d - 2 * e + 1):
                    v = x - g - 2 * d - 2 * e - h
                    num = 3 * m - 8 * x + 10 * g + 15 * d + 15 * e + 5 * h
                    if num < 0 or num % 5: continue
                    s = num // 5
                    fix = {'v': v, 'g': g, 'd': d, 'e': e, 'h': h, 's': s}
                    def ok(rw, rhs):
                        lo = np.zeros(len(V)); hi = np.full(len(V), 10.0 * m + 10)
                        for k_, val in fix.items(): lo[ix[k_]] = hi[ix[k_]] = val
                        res = milp(np.zeros(len(V)), constraints=[LinearConstraint(np.array(rw), -np.inf, np.array(rhs, dtype=float))],
                                   integrality=np.ones(len(V)), bounds=Bounds(lo, hi))
                        return res.status == 0
                    good = (ok(B_SMALL, B_SMALL_RHS) or ok(B_BIG, B_BIG_RHS)) if rows == 'B' else ok(rows, [0] * len(rows))
                    if good: out.append((v, g, d, e, h, v + s, s))
    return out


if __name__ == '__main__':
    for (m, r) in [(17, 83)]:
        pa = surviving_profiles(m, r, A_ROWS); pb = surviving_profiles(m, r, 'B')
        print('(m, r) = (%d, %d): DIM-Profile (v,g,d,e,h*,n,s), die A ueberstehen: %d; die B ueberstehen: %d' % (m, r, len(pa), len(pb)))
        print('   B-Ueberlebende:', pb)
