"""Checks for the report opus-vh-frobenius.md.  Output is compared with ref/pruefe.txt."""
import random
import sys

import gf
import rahmen
from daten import T3, T5, SCHEMES, load_scheme

S0 = random.Random(20261229).getrandbits(64)


def poly_check(places, m, Gmask, d):
    """Independent exact check that G(s) = sum s^k G_k is a transporter: expand
    (G(s)(u + s v)) x (p + s q) as a polynomial in s over F2 and test every coefficient."""
    W = 3 * m
    blocks = [(Gmask >> (W * k)) & ((1 << W) - 1) for k in range(d + 1)]

    def gv(Gb, x):
        return [bin((Gb >> (i * m)) & x).count("1") & 1 for i in range(3)]

    def cr(a, b):
        return [a[1] & b[2] ^ a[2] & b[1], a[2] & b[0] ^ a[0] & b[2], a[0] & b[1] ^ a[1] & b[0]]

    for (p, q, u, v) in places:
        P = [p >> i & 1 for i in range(3)]
        Q = [q >> i & 1 for i in range(3)]
        coef = {}
        for k, Gb in enumerate(blocks):
            for e_r, x in ((0, u), (1, v)):
                y = gv(Gb, x)
                for e_l, l in ((0, P), (1, Q)):
                    c = cr(y, l)
                    e = k + e_r + e_l
                    coef[e] = [a ^ b for a, b in zip(coef.get(e, [0, 0, 0]), c)]
        if any(any(c) for c in coef.values()):
            return False
    return True


def kos0_in_V0perp(F):
    """Binary check: every [e_a]_x G, G colour-independent, is orthogonal to every colour tensor."""
    m = F.m
    for g in F.G0:
        G = [(g >> t) & 1 for t in range(3 * m)]
        for Y in rahmen.koszul(G, m):
            ymask = sum((y & 1) << t for t, y in enumerate(Y))
            for (p, q, u, v) in F.places:
                for a, b in ((p, u), (q, v), (p ^ q, u ^ v)):
                    if bin(ymask & F.tens2(a, b)).count("1") & 1:
                        return False
    return True


def same_space(F, s1, s2):
    """dim of M(s1) + M(s2), where M(x) = polynomial transporter basis evaluated at x."""
    W = 3 * F.m
    A = [rahmen.eval_poly(g, F.m, F.d, s1) for g in F.Mbasis_poly]
    B = [rahmen.eval_poly(g, F.m, F.d, s2) for g in F.Mbasis_poly]
    return gf.rank(A + B, W)


def report(name, m, places, d=3, r=None):
    F = rahmen.Frame(places, m, S0, d=d)
    k = 2 * m - F.dimV
    print("==", name)
    print("  m=%d places=%d%s span_right=%d dimV=%d (k=%d) dimDc=%s dimV0=%d theta=%d g=%d e0=%d"
          % (m, len(places), "" if r is None else " r=%d" % r, F.span_right, F.dimV, k, F.dimDc,
             F.dimV0, F.theta, F.g, F.e0))
    print("  n in [%d,%d] n0=%d dimKos=%d h*=%d k_H=%d rho_H=%d rank F=%d"
          % (F.n_lower, F.n_upper, F.n0, F.dimKos, F.hstar, F.kH, F.rhoH, F.rankF))
    exact = F.n_lower == F.n_upper and F.dimKos == 3 * F.n_lower and F.g == 0
    print("  generic values exact: %s" % exact)
    print("  twisted polynomial transporters (outside M0 (x) K): %d" % len(F.twisted))
    print("  polynomial identities re-checked independently: %s"
          % all(poly_check(places, m, g, d) for g in F.Mbasis_poly))
    defects = [F.frobenius_defect(G) for G in F.Mbasis]
    print("  Frobenius defect of basis of M_s (places failing colour s^2): %s" % defects)
    print("  dim(M(s0) + M(s0^2)) = %d  vs n = %d" % (same_space(F, S0, gf.mul(S0, S0)), F.n_lower))
    print("  placewise saturation over K (D + A(x)ker E = Kos^perp): %s" % F.sat_K)
    print("  criterion: kerE=0 -> (sat_K <=> h*=0): %s"
          % ("n/a" if F.kH < m else (F.sat_K == (F.hstar == 0))))
    print("  Kos0 in V0^perp: %s   3*n0 <= m+k+g-e0: %d <= %d   U0 = A(x)H0 (rank F = 3 n0): %s"
          % (kos0_in_V0perp(F), 3 * F.n0, m + k + F.g - F.e0, F.rankF == 3 * F.n0))
    print("  n = n0 would force h* >= e0 and 3n <= m: values h*=%d e0=%d 3n=%d m=%d"
          % (F.hstar, F.e0, 3 * F.n_lower, m))
    return F


def main():
    print("modulus x^64+x^4+x^3+x+1 irreducible (Rabin):", gf.check_modulus())
    print("s0 =", hex(S0))
    F3 = report("Toy T3", *T3, d=2)
    F5 = report("Toy T5", *T5, d=2)
    for name, rel in SCHEMES.items():
        m, places, r = load_scheme(rel)
        report(name, m, places, d=3, r=r)
    ok = (F3.n_lower == F3.n_upper == 1 and F3.n0 == 0 and F3.hstar == 1 and F3.sat_K
          and F5.n_lower == F5.n_upper == 2 and F5.n0 == 0 and F5.hstar == 0 and F5.sat_K
          and F5.kH == 5 and F5.rhoH == 1 and F5.g == 0 and F5.dimV == 9 and F5.span_right == 5)
    print("toy claims hold:", ok)
    if not ok:
        sys.exit(1)


if __name__ == "__main__":
    main()
