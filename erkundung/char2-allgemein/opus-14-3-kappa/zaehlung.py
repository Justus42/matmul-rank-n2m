"""Counting blocks for H3a and H6 (standard library only).

Block H3a (branch pi' = 4, tuple (0,1,1), theta = 1, all active Omega in the plane L):
  dim V = 2m - 1, beta = dim V - 4, number of Omega = r - 2 beta - 6 with r = 5m - 1
  (six packet Y), dim M = 4, h = 4, dim K_f = m - 4.
  i = inner pure basis vectors (left point in L), o = outer ones, i + o = beta,
  i >= 8 (normals of the outer inactive Omega), o >= m (outer rights span X).
  kappa_out = outer inactive Omega (left plane != L), 8 <= kappa_out <= kappa_0 <= m.
  Products in L^2 (x) K_f^2: 2 i + 6 + (Omega - kappa_out).
  Preimage of V cap (L (x) K_f)^3 there: 2 dim K_f + dim(B cap (L (x) X)^3) + 4,
  with dim(B cap (L (x) X)^3) = i if the outer right projections X_c are independent
  (sum dim X_c = o), and i + (o - sum dim X_c) otherwise.
  The product span covers the preimage (hence tau(L (x) K_f), a <2,2,m-4>) exactly
  when products = preimage; then R(<2,2,m-4>) <= products is compared with
  Hopcroft-Kerr ceil(7(m-4)/2).
Block H6: the plain budget inequalities of the tight chain at pi' = 1 (first filter only).

Usage: python3 zaehlung.py [--kappa0]
  --kappa0  counter-check: count with kappa_0 (all inactive Omega outside) and only
            i = beta - m, as in the predecessor; the output must change.
"""
import sys
import math
import itertools


def h3a(m):
    r = 5 * m - 1
    dimV = 2 * m - 1
    beta = dimV - 4
    omega = r - 2 * beta - 6
    kf = m - 4
    hk = math.ceil(7 * kf / 2)
    print("m=%d r=%d dimV=%d beta=%d Omega=%d dimK_f=%d HK(<2,2,%d>)>=%d" % (m, r, dimV, beta, omega, kf, kf, hk))
    cases = []
    for i in range(8, beta - m + 1):
        o = beta - i
        for sx in range(m, o + 1):  # sum dim X_c, at least dim X = m
            cases.append((i, o, sx))
    for i, o, sx in cases:
        bl = i + (o - sx)
        pre = 2 * kf + bl + 4
        for kout in range(8, m + 1):
            prod = 2 * i + 6 + omega - kout
            gap = pre - prod
            if gap < 0:
                res = "unmoeglich (mehr unabhaengige Produkte als Dimension)"
            elif gap == 0:
                res = "spannt: Laenge <= %d %s %d" % (prod, "<" if prod < hk else ">=", hk)
            else:
                res = "Luecke %d" % gap
            print("  (i,o)=(%d,%d) sum dim X_c=%d dim(B cap (LxX)^3)=%d urbild=%d kappa_out=%d produkte=%d  %s"
                  % (i, o, sx, bl, pre, kout, prod, res))


def fj(m, j):
    r = 5 * m - 1
    if j == m:
        return 2 * m - 1
    n = m - j
    R = {1: 6, 2: 11}
    return r - 3 * j - R.get(n, 5 * n)


def budget(m, pi):
    beta = 2 * m - 1 - pi
    for k0 in range(9, m + 1):
        js = set()
        n = 0
        for j in range(1, m + 1):
            for rr in itertools.product(range(math.ceil(k0 / 2), k0 + 1), repeat=3):
                if list(rr) != sorted(rr):
                    continue
                S = sum(rr)
                if S > min(beta, 3 * j - k0, fj(m, j)):
                    continue
                for E in range(0, 3 * k0):
                    D = S + E
                    lo = max(0, k0 - D + j)
                    if any(7 * b <= 3 * k0 - D and 6 * b <= 2 * k0 - j for b in range(lo, k0 + 1)):
                        js.add(j)
                        n += 1
        print("  m=%d pi'=%d k0=%d: Breiten j mit Restfaellen %s (%d Tupel)" % (m, pi, k0, sorted(js), n))


def main(argv):
    use_kappa0 = "--kappa0" in argv
    print("Block H3a")
    for m in (13, 14):
        if use_kappa0:
            # predecessor reading: inner part fixed to beta - m, kappa_in counted as harmful
            r = 5 * m - 1
            beta = 2 * m - 1 - 4
            omega = r - 2 * beta - 6
            kf = m - 4
            i = beta - m
            pre = 2 * kf + i + 4
            print("m=%d (Lesart Vorgaenger)" % m)
            for k0 in range(8, m + 1):
                prod = 2 * i + 6 + omega - k0
                print("  innen=%d urbild=%d kappa0=%d produkte=%d" % (i, pre, k0, prod))
        else:
            h3a(m)
    print("Block H6 (nur die einfachen Budgetungleichungen, erster Filter)")
    for m in (13, 14):
        budget(m, 1)
    print("  f_j bei m=14:", [fj(14, j) for j in range(1, 15)])


if __name__ == "__main__":
    main(sys.argv[1:])
