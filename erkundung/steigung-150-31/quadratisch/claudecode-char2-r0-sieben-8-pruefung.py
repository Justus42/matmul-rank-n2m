# Außerhalb der Stufen, ungeprüft, kein Status.
"""Check script for claudecode-char2-r0-sieben-8.md (characteristic 2, N_2 = 3, r_0 = 7).

Standard library only.  Run with:  python3 -I -B claudecode-char2-r0-sieben-8-pruefung.py

Changes against claudecode-char2-r0-sieben-7-pruefung.py (the three corrections of
chatgpt-35-char2-n2-drei-fassung.md §7, points 1-3):
  (1) Part D: the four rows of §9.3(b) (Q3 = Y'Z') are replaced by the bounds (35.4)-(35.7),
      computed from the orders (0,2,2), (2,2,2) of the quartics F, G; new Part A6 checks the
      polynomial identities (35.1), (35.3), (35.6) and the restriction step of (35.7).
  (2) Part C/E: the atom "line q1p*" in the non-collinear Jordan case carries the bound (35.10)
      = 3 instead of 2; new Part A7 checks the polynomial example of C35 §4.3.
  (3) Part E: the GCD degree h = deg H runs up to min(deg K, deg N) (before: min - 1);
      Part C keeps d <= 4 (d = 5 is the proportional branch).

Part A  explicit identities over GF(2^8) (control only, never an argument for all fields):
        A1 semilinearity C_{aD+bD'} = sqrt(a) C_D + sqrt(b) C_D'  (33.1)
        A2 the unsquared combination c2*D1 + c1*D2 is NOT the right one (counterexample found)
        A3 phi identity (D P^[2]) . Q*^[2] = C_D(P)^2  (33.3)
        A4 partial derivatives of the comparison polynomials (all four types)
        A5 the polynomial configuration Q3 = M1 = Y'(X'+Z') with (X'+Z') | Phi2
        A6 identities of §9.3(b): (35.1), (35.3), (35.5) ingredients, (35.6), restriction in (35.7)
        A7 the example of C35 §4.3 (L^2 divides both comparison curves, Q3 does not divide C_v2)
Part B  linear factors of quadrics in I_2* (enumeration over GF(4) and GF(8), control only)
Part C  exhaustive enumeration of all factorisations G = gcd(M1~, M2~) of degree d = 0..4
        built from the extended divisor list (including the line through q3 from (33.4),
        the classes F2/F3 resp. A/B, and L_{q2} = Z + sX with s = 0), with one-time booking of
        every distinct component and of every local order (no reserve is used twice).
        Prints, per case and d, the maximal arithmetic bound and every configuration that
        exceeds the threshold, together with the named special rule of the prose that closes it.
Part E  the GCD subcases H = gcd(K, N) of the non-collinear proportional branch, booked in
        the same exact way (orders of K and N as stated in the prose, §10), with every GCD
        degree h = 0..min(deg K, deg N).
Part D  arithmetic of the remaining explicit bounds in the proportional branches.
Option --raw switches the named special rules off and lists every configuration above the
threshold (used to find the cases that need a geometric argument).
"""

import itertools
import random
import sys
import time
from fractions import Fraction as Fr

T0 = time.time()
FAIL = []
RAW = '--raw' in sys.argv
VERBOSE = 40 if RAW else 3


def check(cond, msg):
    if not cond:
        FAIL.append(msg)
        print("FAIL:", msg)


# ----------------------------------------------------------------------------------------
# Part A: GF(2^k) arithmetic and explicit identities
# ----------------------------------------------------------------------------------------
class GF:
    def __init__(self, deg, poly):
        self.q = 1 << deg
        self.exp = [0] * (2 * self.q)
        self.log = [-1] * self.q
        x = 1
        for i in range(self.q - 1):
            self.exp[i] = x
            self.log[x] = i
            x <<= 1
            if x & self.q:
                x ^= poly
        for i in range(self.q - 1, 2 * self.q):
            self.exp[i] = self.exp[i - (self.q - 1)]
        self.sqrt_tab = [0] * self.q
        for a in range(self.q):
            self.sqrt_tab[self.mul(a, a)] = a

    def mul(self, a, b):
        return 0 if (a == 0 or b == 0) else self.exp[self.log[a] + self.log[b]]

    def sqrt(self, a):
        return self.sqrt_tab[a]

    def rnd(self, nonzero=False):
        while True:
            a = random.randrange(self.q)
            if a or not nonzero:
                return a


G8 = GF(8, 0x11D)


def det3(g, a, b, c):
    m = g.mul
    return (m(a[0], m(b[1], c[2])) ^ m(a[0], m(b[2], c[1])) ^ m(a[1], m(b[0], c[2]))
            ^ m(a[1], m(b[2], c[0])) ^ m(a[2], m(b[0], c[1])) ^ m(a[2], m(b[1], c[0])))


def matvec(g, M, v):
    return [g.mul(M[i][0], v[0]) ^ g.mul(M[i][1], v[1]) ^ g.mul(M[i][2], v[2]) for i in range(3)]


def msqrt(g, D):
    return [[g.sqrt(x) for x in row] for row in D]


def C_of(g, Estar, D, P):
    """C_{w_D}(P) = det(P, E* P, E P) with E = D^[1/2]."""
    E = msqrt(g, D)
    return det3(g, P, matvec(g, Estar, P), matvec(g, E, P))


def cross(g, a, b):
    m = g.mul
    return [m(a[1], b[2]) ^ m(a[2], b[1]), m(a[2], b[0]) ^ m(a[0], b[2]), m(a[0], b[1]) ^ m(a[1], b[0])]


def rmat(g):
    return [[g.rnd() for _ in range(3)] for _ in range(3)]


def part_a():
    g = G8
    random.seed(7)  # fixed seed: reproducible control values
    mu = 0x53
    diag = [[0, 0, 0], [0, 1, 0], [0, 0, mu]]
    jord = [[0, 1, 0], [0, 0, 0], [0, 0, 1]]  # E* P = (X, 0, Y) for P = (Z, X, Y)
    n_ok = 0
    found_counter = False
    for Estar in (diag, jord):
        for _ in range(400):
            D1, D2 = rmat(g), rmat(g)
            a, b = g.rnd(True), g.rnd(True)
            P = [g.rnd() for _ in range(3)]
            Dc = [[g.mul(a, D1[i][j]) ^ g.mul(b, D2[i][j]) for j in range(3)] for i in range(3)]
            lhs = C_of(g, Estar, Dc, P)
            rhs = g.mul(g.sqrt(a), C_of(g, Estar, D1, P)) ^ g.mul(g.sqrt(b), C_of(g, Estar, D2, P))
            check(lhs == rhs, "A1 semilinearity")
            # A2: c2*C_{D1} + c1*C_{D2} equals C of (c2^2 D1 + c1^2 D2), in general not of (c2 D1 + c1 D2)
            c1, c2 = a, b
            Dsq = [[g.mul(g.mul(c2, c2), D1[i][j]) ^ g.mul(g.mul(c1, c1), D2[i][j]) for j in range(3)] for i in range(3)]
            Dlin = [[g.mul(c2, D1[i][j]) ^ g.mul(c1, D2[i][j]) for j in range(3)] for i in range(3)]
            target = g.mul(c2, C_of(g, Estar, D1, P)) ^ g.mul(c1, C_of(g, Estar, D2, P))
            check(C_of(g, Estar, Dsq, P) == target, "A2 squared scaling")
            if C_of(g, Estar, Dlin, P) != target:
                found_counter = True
            # A3: phi identity
            Qs = cross(g, P, matvec(g, Estar, P))
            P2 = [g.mul(x, x) for x in P]
            v = matvec(g, D1, P2)
            Qs2 = [g.mul(x, x) for x in Qs]
            lhs3 = g.mul(v[0], Qs2[0]) ^ g.mul(v[1], Qs2[1]) ^ g.mul(v[2], Qs2[2])
            c = C_of(g, Estar, D1, P)
            check(lhs3 == g.mul(c, c), "A3 phi identity")
            n_ok += 1
    check(found_counter, "A2 counterexample to unsquared scaling not found")
    print("A1-A3: %d random instances per identity, unsquared-scaling counterexample found: %s"
          % (n_ok, found_counter))


# polynomials in (Z, X, Y) as dict {(ez, ex, ey): coeff}
def padd(A, B):
    out = dict(A)
    for k, v in B.items():
        out[k] = out.get(k, 0) ^ v
    return {k: v for k, v in out.items() if v}


def pmul(g, A, B):
    out = {}
    for ka, va in A.items():
        for kb, vb in B.items():
            k = (ka[0] + kb[0], ka[1] + kb[1], ka[2] + kb[2])
            out[k] = out.get(k, 0) ^ g.mul(va, vb)
    return {k: v for k, v in out.items() if v}


def pscale(g, c, A):
    return {k: g.mul(c, v) for k, v in A.items() if g.mul(c, v)}


def pder(A, i):
    out = {}
    for k, v in A.items():
        if k[i] % 2 == 1:
            kk = list(k)
            kk[i] -= 1
            out[tuple(kk)] = out.get(tuple(kk), 0) ^ v
    return {k: v for k, v in out.items() if v}


def rpoly(g, deg):
    out = {}
    for ez in range(deg + 1):
        for ex in range(deg + 1 - ez):
            c = g.rnd()
            if c:
                out[(ez, ex, deg - ez - ex)] = c
    return out


Zp, Xp, Yp = {(1, 0, 0): 1}, {(0, 1, 0): 1}, {(0, 0, 1): 1}


def pdivides_linear(g, L, A):
    """exact division test of A by a linear form L with nonzero Z- or X-coefficient (synthetic)."""
    # brute force: A vanishes on the line L=0 as a polynomial identity, test on a parametrisation
    a, b, c = L.get((1, 0, 0), 0), L.get((0, 1, 0), 0), L.get((0, 0, 1), 0)
    # two independent points on L
    pts = []
    for P in ([b, a, 0], [c, 0, a], [0, c, b]):
        if any(P):
            pts.append(P)
    P, R = pts[0], pts[1]
    # evaluate A(sP+tR) for many (s,t): degree <= 10 so 12 distinct ratios suffice
    for s in range(1, 14):
        pt = [P[i] ^ g.mul(s, R[i]) for i in range(3)]
        val = 0
        for k, v in A.items():
            term = v
            for i in range(3):
                for _ in range(k[i]):
                    term = g.mul(term, pt[i])
            val ^= term
        if val:
            return False
    return True


def part_a4():
    g = G8
    random.seed(11)
    for _ in range(50):
        M1, M2, C1, C2 = rpoly(g, 2), rpoly(g, 2), rpoly(g, 3), rpoly(g, 3)
        q = [g.rnd() for _ in range(3)]
        al, be, ga, c3 = g.rnd(True), g.rnd(True), g.rnd(True), g.rnd(True)
        # diagonal, Q3 in span{X'Y', Y'Z', X'Z'}
        Q3 = {k: v for k, v in {(0, 1, 1): q[0], (1, 0, 1): q[1], (1, 1, 0): q[2]}.items() if v}
        Q3sq = pmul(g, Q3, Q3)
        Phi2 = padd(pscale(g, c3, pmul(g, Yp, pmul(g, M1, M1))), pscale(g, al, pmul(g, Zp, Q3sq)))
        Phi3 = padd(pscale(g, c3, pmul(g, Yp, pmul(g, M2, M2))), pscale(g, be, pmul(g, Xp, Q3sq)))
        check(pder(Phi2, 1) == {}, "A4 d_X' Phi2")
        check(pder(Phi2, 2) == pscale(g, c3, pmul(g, M1, M1)), "A4 d_Y' Phi2")
        check(pder(Phi2, 0) == pscale(g, al, Q3sq), "A4 d_Z' Phi2")
        check(pder(Phi3, 0) == {}, "A4 d_Z' Phi3")
        check(pder(Phi3, 2) == pscale(g, c3, pmul(g, M2, M2)), "A4 d_Y' Phi3")
        check(pder(Phi3, 1) == pscale(g, be, Q3sq), "A4 d_X' Phi3")
        Pt2 = padd(pscale(g, c3, pmul(g, C1, C1)), pscale(g, al, pmul(g, pmul(g, Zp, Yp), Q3sq)))
        check(pder(Pt2, 1) == {}, "A4 d_X' Phi2~")
        check(pder(Pt2, 0) == pscale(g, al, pmul(g, Yp, Q3sq)), "A4 d_Z' Phi2~")
        check(pder(Pt2, 2) == pscale(g, al, pmul(g, Zp, Q3sq)), "A4 d_Y' Phi2~")
        # Jordan, Q3 in span{XY, YZ, X^2}
        Q3j = {k: v for k, v in {(0, 1, 1): q[0], (1, 0, 1): q[1], (0, 2, 0): q[2]}.items() if v}
        Qj2 = pmul(g, Q3j, Q3j)
        J2 = padd(pmul(g, Xp, pmul(g, M1, M1)), pscale(g, al, pmul(g, Zp, Qj2)))
        J3 = padd(pmul(g, Xp, pmul(g, M2, M2)), pscale(g, ga, pmul(g, Yp, Qj2)))
        check(pder(J2, 2) == {} and pder(J2, 1) == pmul(g, M1, M1) and pder(J2, 0) == pscale(g, al, Qj2), "A4 Jordan Phi2")
        check(pder(J3, 0) == {} and pder(J3, 1) == pmul(g, M2, M2) and pder(J3, 2) == pscale(g, ga, Qj2), "A4 Jordan Phi3")
        Jt2 = padd(pmul(g, C1, C1), pscale(g, al, pmul(g, pmul(g, Zp, Xp), Qj2)))
        Jt3 = padd(pmul(g, C2, C2), pscale(g, ga, pmul(g, pmul(g, Xp, Yp), Qj2)))
        check(pder(Jt2, 2) == {} and pder(Jt3, 0) == {}, "A4 Jordan Phi~")
    # A5: Q3 = M1 = Y'(X'+Z')
    c3, al = 0x1F, 0x2B
    L = padd(Xp, Zp)
    Q3 = pmul(g, Yp, L)
    Phi2 = padd(pscale(g, c3, pmul(g, Yp, pmul(g, Q3, Q3))), pscale(g, al, pmul(g, Zp, pmul(g, Q3, Q3))))
    target = pmul(g, padd(pscale(g, c3, Yp), pscale(g, al, Zp)), pmul(g, Q3, Q3))
    check(Phi2 == target, "A5 factorisation")
    check(pdivides_linear(g, L, Phi2), "A5 (X'+Z') | Phi2")
    check(pder(L, 1) != {}, "A5 d_X' (X'+Z') != 0")
    print("A4: derivative identities on 50 random instances; A5: (X'+Z') divides Phi2 in the example")


def ppow(g, c, e):
    r = 1
    for _ in range(e):
        r = g.mul(r, c)
    return r


def peval(g, A, pt):
    val = 0
    for k, v in A.items():
        term = v
        for i in range(3):
            term = g.mul(term, ppow(g, pt[i], k[i]))
        val ^= term
    return val


def restrict_x(g, A, s):
    """A(s, x, 1) in the chart Y' = 1 on the line Z' = sY', as {power of x: coefficient}."""
    out = {}
    for k, v in A.items():
        out[k[1]] = out.get(k[1], 0) ^ g.mul(v, ppow(g, s, k[0]))
    return {k: v for k, v in out.items() if v}


def part_a6():
    """§9.3(b), Q3 = Y'Z', Q3~ = Z'L3~, L3~ = uX' + vY' (u != 0), coordinates (Z', X', Y')."""
    g = G8
    random.seed(13)
    n = 0
    for _ in range(200):
        M1, M2 = rpoly(g, 2), rpoly(g, 2)
        Cw1, Cw2 = rpoly(g, 3), rpoly(g, 3)
        u, v = g.rnd(True), g.rnd()
        c3, al, be = g.rnd(True), g.rnd(True), g.rnd(True)
        Lt3 = padd(pscale(g, u, Xp), pscale(g, v, Yp))
        Q3 = pmul(g, Yp, Zp)
        Qt3 = pmul(g, Zp, Lt3)
        Cv1, Cv2, Cv3, Cw3 = pmul(g, Yp, M1), pmul(g, Yp, M2), pmul(g, Yp, Q3), pmul(g, Yp, Qt3)
        # L12 * M1~ = C_v2 C_w3 + C_v3 C_w2,  L12 * M2~ = C_v1 C_w3 + C_v3 C_w1  (§3.3, L12 = Y')
        YM1t = padd(pmul(g, Cv2, Cw3), pmul(g, Cv3, Cw2))
        YM2t = padd(pmul(g, Cv1, Cw3), pmul(g, Cv3, Cw1))
        N1 = padd(pmul(g, M2, Lt3), Cw2)
        N2 = padd(pmul(g, M1, Lt3), Cw1)
        YYZ = pmul(g, Yp, pmul(g, Yp, Zp))
        check(YM1t == pmul(g, YYZ, N1), "A6 (35.3) M1~ = Z'Y'N1")
        check(YM2t == pmul(g, YYZ, N2), "A6 (35.3) M2~ = Z'Y'N2")
        # (35.1): Phi2 = Y' F, Phi3 = Y' G
        Q3sq = pmul(g, Q3, Q3)
        Phi2 = padd(pscale(g, c3, pmul(g, Yp, pmul(g, M1, M1))), pscale(g, al, pmul(g, Zp, Q3sq)))
        Phi3 = padd(pscale(g, c3, pmul(g, Yp, pmul(g, M2, M2))), pscale(g, be, pmul(g, Xp, Q3sq)))
        Z3Y = {(3, 0, 1): 1}
        XYZ2 = {(2, 1, 1): 1}
        F = padd(pscale(g, c3, pmul(g, M1, M1)), pscale(g, al, Z3Y))
        G = padd(pscale(g, c3, pmul(g, M2, M2)), pscale(g, be, XYZ2))
        check(Phi2 == pmul(g, Yp, F) and Phi3 == pmul(g, Yp, G), "A6 (35.1)")
        # derivatives used for (35.5)
        check(pder(F, 1) == {} and pder(G, 0) == {}, "A6 d_X' F = d_Z' G = 0")
        check(pder(F, 2) == pscale(g, al, {(3, 0, 0): 1}) and pder(F, 0) == pscale(g, al, {(2, 0, 1): 1}),
              "A6 d_Y' F, d_Z' F")
        check(pder(G, 1) == pscale(g, be, {(2, 0, 1): 1}) and pder(G, 2) == pscale(g, be, {(2, 1, 0): 1}),
              "A6 d_X' G, d_Y' G")
        # (35.5), Y-power: if Y' | M1, then F = al Z'^3 Y' mod Y'^2 (so Y'^2 does not divide F)
        M1y = pmul(g, Yp, rpoly(g, 1))
        Fy = padd(pscale(g, c3, pmul(g, M1y, M1y)), pscale(g, al, Z3Y))
        check({k: w for k, w in Fy.items() if k[2] <= 1} == pscale(g, al, Z3Y), "A6 (35.5) Y'-power")
        # (35.5), Z-power: if Z' | M2, M2 = Z' l, then G = Z'^2 (c3 l^2 + be X'Y') and the bracket
        # restricted to Z' = 0 keeps the term be X'Y' (so Z'^3 does not divide G)
        lin = rpoly(g, 1)
        M2z = pmul(g, Zp, lin)
        Gz = padd(pscale(g, c3, pmul(g, M2z, M2z)), pscale(g, be, XYZ2))
        br = padd(pscale(g, c3, pmul(g, lin, lin)), pscale(g, be, {(0, 1, 1): 1}))
        check(Gz == pmul(g, pmul(g, Zp, Zp), br), "A6 (35.5) G = Z'^2 * bracket")
        check({k: w for k, w in br.items() if k[0] == 0}.get((0, 1, 1), 0) == be, "A6 (35.5) Z'-power")
        # (35.6): M1 = Z'(aZ' + bY')  =>  F = Z'^2 (c3 (aZ'+bY')^2 + al Z'Y')
        a, b = g.rnd(), g.rnd()
        lab = padd(pscale(g, a, Zp), pscale(g, b, Yp))
        M1b = pmul(g, Zp, lab)
        FB = padd(pscale(g, c3, pmul(g, M1b, M1b)), pscale(g, al, Z3Y))
        rhs = pmul(g, pmul(g, Zp, Zp), padd(pscale(g, c3, pmul(g, lab, lab)), pscale(g, al, {(1, 0, 1): 1})))
        check(FB == rhs, "A6 (35.6)")
        # (35.7): M2 without X'^2 term; on Z' = sY' (s != 0), chart Y' = 1, G(s, x, 1) has degree <= 2
        # in x and x-coefficient be*s^2 != 0
        M2r = {k: w for k, w in rpoly(g, 2).items() if k != (0, 2, 0)}
        G2 = padd(pscale(g, c3, pmul(g, M2r, M2r)), pscale(g, be, XYZ2))
        sv = g.rnd(True)
        rx = restrict_x(g, G2, sv)
        check(max(rx, default=0) <= 2 and rx.get(1, 0) == g.mul(be, g.mul(sv, sv)), "A6 (35.7) restriction")
        n += 1
    print("A6: identities (35.1), (35.3), (35.5), (35.6), (35.7) on %d random instances" % n)


def part_a7():
    """example of C35 §4.3 in Jordan coordinates (Z, X, Y): L = X + Y, Q3 = X L,
    C_v1 = X Z L, C_v2 = Y Z L, C_v3 = X^2 L.  Polynomial level only, no tensor configuration."""
    g = G8
    random.seed(17)
    I3 = {(2, 0, 1), (1, 2, 0), (1, 1, 1), (1, 0, 2), (0, 3, 0), (0, 2, 1), (0, 1, 2)}
    I2 = {(0, 1, 1), (1, 0, 1), (0, 2, 0)}

    def w1(A):  # weighted order at q1 = [1:0:0], chart Z = 1, w(X) = 1, w(Y) = 2
        return min(k[1] + 2 * k[2] for k in A)

    def m2(A):  # order at q2 = [0:0:1]
        return min(k[0] + k[1] for k in A)
    L = padd(Xp, Yp)
    Q3 = pmul(g, Xp, L)
    Cv1 = pmul(g, pmul(g, Xp, Zp), L)
    Cv2 = pmul(g, pmul(g, Yp, Zp), L)
    Cv3 = pmul(g, pmul(g, Xp, Xp), L)
    check(set(Q3) <= I2 and all(set(C) <= I3 for C in (Cv1, Cv2, Cv3)), "A7 example in I2*, I3*")
    check(w1(Cv1) >= 2 and m2(Cv1) >= 2 and w1(Cv2) >= 3 and m2(Cv2) >= 1 and w1(Q3) >= 2 and m2(Q3) >= 1,
          "A7 eigenpoint orders")
    for _ in range(20):
        al, ga = g.rnd(True), g.rnd(True)
        L2 = pmul(g, L, L)
        P2 = padd(pmul(g, Cv1, Cv1), pscale(g, al, pmul(g, pmul(g, Zp, Xp), pmul(g, Q3, Q3))))
        P3 = padd(pmul(g, Cv2, Cv2), pscale(g, ga, pmul(g, pmul(g, Xp, Yp), pmul(g, Q3, Q3))))
        f2 = pmul(g, pmul(g, Xp, pmul(g, Xp, Zp)), padd(Zp, pscale(g, al, Xp)))
        f3 = pmul(g, Yp, padd({(2, 0, 1): 1}, pscale(g, ga, {(0, 3, 0): 1})))
        check(P2 == pmul(g, L2, f2) and P3 == pmul(g, L2, f3), "A7 L^2 divides both comparison curves")
    pst = [1, 1, 1]
    check(all(peval(g, C, pst) == 0 for C in (Q3, Cv1, Cv2, Cv3)), "A7 p* = [1:1:1] is a common zero")
    pt = [1, 0, 1]  # Q3(pt) = 0, C_v2(pt) != 0  =>  Q3 does not divide C_v2
    check(peval(g, Q3, pt) == 0 and peval(g, Cv2, pt) != 0, "A7 Q3 does not divide C_v2")
    print("A7: example of C35 §4.3: L^2 | Phi2~, Phi3~, Q3 does not divide C_v2 (polynomial level)")


# ----------------------------------------------------------------------------------------
# Part B: linear factors of quadrics in I_2* (control over GF(4), GF(8))
# ----------------------------------------------------------------------------------------
def part_b():
    for deg, poly in ((2, 0x7), (3, 0xB)):
        g = GF(deg, poly)
        q = g.q
        lines = []
        for a in range(q):
            for b in range(q):
                for c in range(q):
                    v = (a, b, c)
                    if any(v):
                        lead = next(x for x in v if x)
                        if lead == 1:
                            lines.append(v)
        diag_ok = jord_ok = True
        diag_types, jord_types = set(), set()
        for L1 in lines:
            for L2 in lines:
                # product coefficients in monomials Z^2, X^2, Y^2, ZX, ZY, XY
                m = g.mul
                sq = (m(L1[0], L2[0]), m(L1[1], L2[1]), m(L1[2], L2[2]))
                zx = m(L1[0], L2[1]) ^ m(L1[1], L2[0])
                zy = m(L1[0], L2[2]) ^ m(L1[2], L2[0])
                xy = m(L1[1], L2[2]) ^ m(L1[2], L2[1])
                s1 = frozenset(i for i in range(3) if L1[i])
                s2 = frozenset(i for i in range(3) if L2[i])
                if sq == (0, 0, 0):  # in span{XY, YZ, XZ} (diagonal I_2*)
                    if s1 & s2 or min(len(s1), len(s2)) != 1:
                        diag_ok = False
                    diag_types.add(tuple(sorted((len(s1), len(s2)))))
                # Jordan I_2* = span{XY, YZ, X^2}: no Z^2, no Y^2, no ZX
                if sq[0] == 0 and sq[2] == 0 and zx == 0:
                    ok = False
                    # allowed: X * (aY + bX), Y * (aX + bZ)
                    for A, B in ((L1, L2), (L2, L1)):
                        if A[0] == 0 and A[2] == 0 and B[0] == 0:
                            ok = True  # A = X, B in span{X, Y}
                        if A[0] == 0 and A[1] == 0 and B[2] == 0:
                            ok = True  # A = Y, B in span{Z, X}
                    if not ok:
                        jord_ok = False
                    jord_types.add(1)
        check(diag_ok, "B diagonal linear-factor lemma over GF(%d)" % q)
        check(jord_ok, "B Jordan linear-factor lemma over GF(%d)" % q)
        print("B GF(%d): diagonal factor supports %s, lemma holds: %s; Jordan lemma holds: %s"
              % (q, sorted(diag_types), diag_ok, jord_ok))


# ----------------------------------------------------------------------------------------
# Part C: enumeration of all factorisations of G
# ----------------------------------------------------------------------------------------
def pos(x):
    return x if x > 0 else 0


def ceil_half(x):
    return -((-x) // 2)


class Case:
    pass


def make_case(kind, noncol, ppos):
    """kind in {'diag', 'jord'}; ppos: position of p* (noncollinear only): None, 'Z', 'X' (diag) / None, 'Y' (Jordan)."""
    c = Case()
    c.kind, c.noncol, c.ppos = kind, noncol, ppos
    if kind == 'diag':
        c.pts = ['q1', 'q2', 'q3'] + (['p'] if noncol else [])
        c.weighted = set()
        c.minor = {'q1': (3, 2), 'q2': (2, 3), 'q3': (2, 2), 'p': (1, 1)}
        if noncol:
            c.D = 6
            c.phi = [{'q1': 2, 'q2': 4, 'q3': 2, 'p': 2}, {'q1': 4, 'q2': 2, 'q3': 2, 'p': 2}]
        else:
            c.D = 5
            c.phi = [{'q1': 1, 'q2': 3, 'q3': 2}, {'q1': 3, 'q2': 1, 'q3': 2}]
        # special lines: name -> {point: intersection multiplicity of the line at the point}
        c.lines = {"Y'": {'q1': 1, 'q2': 1}, "Z'": {'q2': 1, 'q3': 1}, "X'": {'q1': 1, 'q3': 1}}
        if noncol:
            if ppos == 'Z':
                c.lines["Z'"]['p'] = 1
            if ppos == 'X':
                c.lines["X'"]['p'] = 1
            if ppos != 'X':
                c.lines['q1p'] = {'q1': 1, 'p': 1}
            if ppos != 'Z':
                c.lines['q2p'] = {'q2': 1, 'p': 1}
            if ppos is None:
                c.lines['q3p'] = {'q3': 1, 'p': 1}
    else:
        c.pts = ['q1', 'q2'] + (['p'] if noncol else [])
        c.weighted = {'q1'}
        c.minor = {'q1': (5, 4), 'q2': (2, 3), 'p': (1, 1)}
        if noncol:
            c.D = 6
            c.phi = [{'q1': 4, 'q2': 4, 'p': 2}, {'q1': 6, 'q2': 2, 'p': 2}]
        else:
            c.D = 5
            c.phi = [{'q1': 3, 'q2': 3}, {'q1': 5, 'q2': 1}]
        # weighted order of the line at q1 (X: 1, Y: 2, L_{q1}: 1)
        c.lines = {'X': {'q1': 1, 'q2': 1}, 'Y': {'q1': 2}}
        if noncol:
            if ppos == 'Y':
                c.lines['Y']['p'] = 1
            else:
                c.lines['q1p'] = {'q1': 1, 'p': 1}
            c.lines['q2p'] = {'q2': 1, 'p': 1}
    c.atoms = build_atoms(c)
    c.pair = (5, 5)
    c.hcap = {}
    c.exclude = set()
    c.q3_in_P1 = False
    return c


def local_I(c, q, a, b):
    """lower bound for the local intersection number of curves with orders a, b at q."""
    if q in c.weighted:
        return Fr(a * b, 2)
    return a * b


def bez(c, orders, deg, j):
    """Bezout bound for points of a curve (coprime to comparison curve j) outside the base points."""
    return c.D * deg - sum(local_I(c, q, orders.get(q, 0), c.phi[j][q]) for q in c.pts)


def line_ok(c, orders, deg):
    """necessary conditions for a curve (no component equal to a special line)."""
    for ln, mults in c.lines.items():
        s = 0
        for q, lm in mults.items():
            s += local_I(c, q, orders.get(q, 0), lm)
        if s > deg:
            return False
    for q in c.pts:
        cap = 2 * deg if q in c.weighted else deg
        if orders.get(q, 0) > cap:
            return False
    return True


def atom(label, deg, orders, on, unique, cls):
    return {'label': label, 'deg': deg, 'ord': orders, 'on': on, 'unique': unique, 'cls': cls}


def build_atoms(c):
    A = []
    if c.kind == 'diag':
        pz = 1 if c.ppos == 'Z' else 0
        px = 1 if c.ppos == 'X' else 0
        P = (lambda d, v: dict(d, p=v)) if c.noncol else (lambda d, v: d)
        A.append(atom("Y'", 1, P({'q1': 1, 'q2': 1}, 0), 0, True, 'Seite L12'))
        A.append(atom("Z'", 1, P({'q2': 1, 'q3': 1}, pz), 2 - pz, True, 'Koordinatenseite'))
        A.append(atom("X'", 1, P({'q1': 1, 'q3': 1}, px), 2 - px, True, 'Koordinatenseite'))
        A.append(atom("Lq2", 1, P({'q2': 1}, 0), 2, False, 'Gerade durch q2'))
        A.append(atom("Lq1", 1, P({'q1': 1}, 0), 2, False, 'Gerade durch q1'))
        if c.noncol:
            A.append(atom("Lq3", 1, P({'q3': 1}, 0), 4, False, 'Gerade durch q3 (allgemein)'))
            if c.ppos != 'Z':
                A.append(atom("Lq2p", 1, P({'q2': 1}, 1), 1, True, 'Gerade q2p*'))
            if c.ppos != 'X':
                A.append(atom("Lq1p", 1, P({'q1': 1}, 1), 1, True, 'Gerade q1p*'))
            if c.ppos is None:
                A.append(atom("Lq3p", 1, P({'q3': 1}, 1), 2, True, 'Gerade q3p* (33.4)'))
        else:
            A.append(atom("Lq3", 1, {'q3': 1}, 3, False, 'Gerade durch q3 inkl. (33.4)'))
        A.append(atom("Q3irr", 2, P({'q1': 1, 'q2': 1, 'q3': 1}, 1), 2, True, 'irreduzibles Q3'))
        # F2 = X'^2 A + B (divides only Phi_2, bound via Phi_3), F3 symmetric
        for k in (2, 3, 4):
            rng = range(0, k)
            for ma in rng:
                for m3 in rng:
                    for mp in (range(0, k) if c.noncol else [0]):
                        for cls, fixed, free in (('F2', 'q2', 'q1'), ('F3', 'q1', 'q2')):
                            o = {fixed: k - 2, free: ma, 'q3': m3}
                            if c.noncol:
                                o['p'] = mp
                            if not line_ok(c, o, k):
                                continue
                            if sum(o[q] * (o[q] - 1) // 2 for q in o) > (k - 1) * (k - 2) // 2:
                                continue
                            j = 1 if cls == 'F2' else 0
                            on = bez(c, o, k, j)
                            if on < 0:
                                continue
                            A.append(atom('%s(k=%d,%s)' % (cls, k, ','.join('%s%d' % (q, o[q]) for q in c.pts)),
                                          k, o, on, False, 'Klasse ' + cls))
    else:
        py = 1 if c.ppos == 'Y' else 0
        P = (lambda d, v: dict(d, p=v)) if c.noncol else (lambda d, v: d)
        A.append(atom('X', 1, P({'q1': 1, 'q2': 1}, 0), 0, True, 'Seite L12'))
        A.append(atom('Y', 1, P({'q1': 2}, py), 2 - py, True, 'Koordinatenseite'))
        A.append(atom('Lq1', 1, P({'q1': 1}, 0), 4 if c.noncol else 3, False, 'Gerade durch q1'))
        A.append(atom('Lq2', 1, P({'q2': 1}, 0), 2, False, 'Gerade Z+sX inkl. s=0'))
        if c.noncol:
            if c.ppos != 'Y':
                # (35.10): if q1p* does not divide Q3, Bezout with Phi2~ gives 6 - ceil(4/2) - 2 = 2;
                # if it divides Q3, it does not divide Phi2~^(1) (weighted order >= 4 at q1,
                # zero at p* by 16a): 6 - ceil(1*4/2) - 1 = 3
                on_q1p = max(6 * 1 - ceil_half(1 * 4) - 2 * 1, 6 * 1 - ceil_half(1 * 4) - 1 * 1)
                A.append(atom('Lq1p', 1, P({'q1': 1}, 1), on_q1p, True, 'Gerade q1p* (35.10)'))
            A.append(atom('Lq2p', 1, P({'q2': 1}, 1), 1, True, 'Gerade q2p*'))
        A.append(atom('Q3irr', 2, P({'q1': 2, 'q2': 1}, 1), 2, True, 'irreduzibles Q3'))
        for k in (2, 3, 4):
            for w in range(0, 2 * k + 1):
                for m2 in range(0, k):
                    for mp in (range(0, k) if c.noncol else [0]):
                        for cls in ('A', 'B'):
                            if cls == 'A' and m2 != k - 2:
                                continue
                            if cls == 'B' and not (k - 2 <= w <= 2 * (k - 2)):
                                continue
                            o = {'q1': w, 'q2': m2}
                            if c.noncol:
                                o['p'] = mp
                            if not line_ok(c, o, k):
                                continue
                            j = 1 if cls == 'A' else 0
                            on = bez(c, o, k, j)
                            if on < 0:
                                continue
                            A.append(atom('%s(k=%d,%s)' % (cls, k, ','.join('%s%d' % (q, o[q]) for q in c.pts)),
                                          k, o, on, False, 'Typ ' + cls))
    return A


def off_bound(c, d, m):
    nA, nB = c.pair
    for q, cap in c.hcap.items():
        if m.get(q, 0) > cap:
            return None
    val = (nA - d) * (nB - d)
    for q in c.pts:
        a, b = c.minor[q]
        ra, rb = pos(a - m.get(q, 0)), pos(b - m.get(q, 0))
        for r, n in ((ra, nA - d), (rb, nB - d)):
            if r > (2 * n if q in c.weighted else n):
                return None
        val -= ceil_half(ra * rb) if q in c.weighted else ra * rb
    if val < 0:
        return None
    if not residual_lines_ok(c, m, d):
        return None
    return val


def residual_lines_ok(c, m, d):
    """a residual of degree 1 is a line; it must have the required local orders."""
    cand = [dict(v) for v in c.lines.values()]
    cand += [{q: (1 if q not in c.weighted else 1)} for q in c.pts]  # a line through one point
    if c.kind == 'jord':
        cand.append({'q1': 1})
    cand.append({})
    for idx in (0, 1):
        if c.pair[idx] - d != 1:
            continue
        req = {q: pos(c.minor[q][idx] - m.get(q, 0)) for q in c.pts}
        if not any(all(L.get(q, 0) >= req[q] for q in c.pts) for L in cand):
            return False
    return True


def generic_blocks(c, e):
    """all order vectors of a generic block (components coprime to both comparison curves)."""
    if e == 0:
        yield {}, 0
        return
    rngs = []
    for q in c.pts:
        rngs.append(range(0, (2 * e if q in c.weighted else e) + 1))
    for t in itertools.product(*rngs):
        o = dict(zip(c.pts, t))
        if not line_ok(c, o, e):
            continue
        b0, b1 = bez(c, o, e, 0), bez(c, o, e, 1)
        if b0 < 0 or b1 < 0:
            continue
        yield o, min(b0, b1)


SIDE_CURVE = {"Z'": 0, "X'": 1, 'Y': 1}  # an active side divides comparison curve j (§6.2)


def bez_phi(c, phi, D, orders, deg):
    return D * deg - sum(local_I(c, q, orders.get(q, 0), phi[q]) for q in c.pts)


def evaluate(c, chosen, go, e, m, off, act=None, deg_side=None, alt=None, tangent=False):
    """bound for one activity option of the coordinate sides (§6.2, §6.3).

    An active side carries S-points; then it divides one comparison curve, and all other
    components are compared with the quotient curve.  An inactive side carries no S-point.
    deg_side/alt: degeneration rule of §8.5/§8.6 on that side, alternative 'i' (at most
    1 - p points on the side) or 'ii' (side^2 divides both comparison curves).
    tangent: rule T of §8.4 (component through q3 meets the comparison curve with I >= 3)."""
    sides = sorted({a['label'] for a in chosen if a['cls'] == 'Koordinatenseite'})
    if act is None:
        return [(evaluate(c, chosen, go, e, m, off, ac), ac, sides)
                for ac in itertools.product((False, True), repeat=len(sides))]
    phis = [dict(c.phi[0]), dict(c.phi[1])]
    Ds = [c.D, c.D]
    divs = [{}, {}]
    for sd, on_flag in zip(sides, act):
        if on_flag:
            divs[SIDE_CURVE[sd]][sd] = 1
    if deg_side is not None and alt == 'ii':
        divs[0][deg_side] = 2
        divs[1][deg_side] = 2
    for j in (0, 1):
        for sd, ex in divs[j].items():
            sa = next(x for x in chosen if x['label'] == sd)
            Ds[j] -= ex
            for q in c.pts:
                phis[j][q] = max(0, phis[j][q] - ex * sa['ord'].get(q, 0))
    total = off
    seen = set()
    tangent_used = False
    for a in chosen:
        if a['unique'] and a['label'] in seen:
            continue
        seen.add(a['label'])
        if a['label'] in sides:
            if not act[sides.index(a['label'])]:
                continue
            on = a['on']
            if deg_side == a['label'] and alt == 'i':
                on = min(on, 1 - a['ord'].get('p', 0))
            total += on
        elif a['cls'].startswith('Klasse') or a['cls'].startswith('Typ'):
            j = 1 if a['cls'] in ('Klasse F2', 'Typ A') else 0
            val = bez_phi(c, phis[j], Ds[j], a['ord'], a['deg'])
            if tangent and a['ord'].get('q3', 0) == 1:
                val -= 1
                tangent_used = True
            total += val
        else:
            total += a['on']
    if e:
        b0 = bez_phi(c, phis[0], Ds[0], go, e)
        b1 = bez_phi(c, phis[1], Ds[1], go, e)
        val = min(b0, b1)
        if tangent and go.get('q3', 0) == 1:
            val -= 1
            tangent_used = True
        total += val
    if tangent and not tangent_used:
        return None
    return int(total // 1)


def enumerate_case(c, allowed, special, dmax=None):
    """dmax: largest degree of G resp. H.  Part C: min(pair) - 1 = 4 (d = 5 is the proportional
    branch).  Part E: min(pair) (H may be all of N, or all of K = N up to a scalar)."""
    atoms = c.atoms
    best = {}
    flagged = []
    if dmax is None:
        dmax = min(c.pair) - 1
    atoms = [a for a in atoms if a['label'] not in c.exclude]
    gen_cache = {e: [o for o, _ in generic_blocks(c, e)] for e in range(dmax + 1)}

    def rec(start, chosen, deg):
        yield list(chosen), deg
        for i in range(start, len(atoms)):
            a = atoms[i]
            if deg + a['deg'] <= dmax:
                chosen.append(a)
                yield from rec(i, chosen, deg + a['deg'])
                chosen.pop()

    n_conf = 0
    for chosen, t in rec(0, [], 0):
        typed_m = {}
        for a in chosen:
            for q, v in a['ord'].items():
                typed_m[q] = typed_m.get(q, 0) + v
        for e in range(0, dmax + 1 - t):
            d = t + e
            for go in gen_cache[e]:
                m = dict(typed_m)
                for q, v in go.items():
                    m[q] = m.get(q, 0) + v
                off = off_bound(c, d, m)
                if off is None:
                    continue
                n_conf += 1
                bound = -1
                for val, act, sides in evaluate(c, chosen, go, e, m, off):
                    rule = None
                    if val > allowed:
                        rule, newb = special(c, d, chosen, go, e, m, off, act, sides, val)
                        if newb is not None and newb <= allowed:
                            after = newb
                        else:
                            after = val
                            rule = (rule or 'KEINE REGEL') + ' -> nicht geschlossen'
                        flagged.append((d, [x['label'] for x in chosen], go, m, off, val, rule, after,
                                        [sd for sd, f in zip(sides, act) if f]))
                        val = after
                    bound = max(bound, val)
                best[d] = max(best.get(d, -1), bound)
    return best, flagged, n_conf


# ---- special rules of the prose (each cites the section of claudecode-char2-r0-sieben-8.md) ----
def special_rules(c, d, chosen, go, e, m, off, act, sides, bound):
    """named special rules; each checks its hypotheses and recomputes the bound."""
    if RAW or c.kind != 'diag' or not c.q3_in_P1 or d != 4:
        return None, None
    active = [sd for sd, f in zip(sides, act) if f]
    m1, m2, m3 = m.get('q1', 0), m.get('q2', 0), m.get('q3', 0)
    if not active:
        # rule T (§8.4): A = X', B = Z', G smooth at q3 with tangent L_nu
        if (m1, m2, m3) == (2, 2, 1):
            v = evaluate(c, chosen, go, e, m, off, act, tangent=True)
            if v is not None:
                return 'T (§8.4: Tangente L_nu, I(q3) >= 3)', v
        return 'T nicht anwendbar', None
    if len(active) == 1:
        sd = active[0]
        need = (m2 == 2) if sd == "Z'" else (m1 == 2)
        if m3 == 1 and need:
            v = max(evaluate(c, chosen, go, e, m, off, act, deg_side=sd, alt=al) for al in ('i', 'ii'))
            return 'E1 (§8.5: eine Seite, L_nu parallel zur Seite, Entartung)', v
        return 'E1 nicht anwendbar', None
    # two active sides (§8.6): s1 = 0 or s2 = 0; degeneration on Z' (s2 = 0) or X' (s1 = 0)
    v = max(evaluate(c, chosen, go, e, m, off, act, deg_side=sd, alt=al)
            for sd in ("Z'", "X'") for al in ('i', 'ii'))
    return 'E2 (§8.6: zwei Seiten, s1 = 0 oder s2 = 0, Entartung)', v


def part_c():
    results = []
    cases = []
    for ppos in [None]:
        cases.append(('diag', False, ppos, {'q3 nicht in P1': 10, 'q3 in P1': 9}))
        cases.append(('jord', False, ppos, {'': 10}))
    for ppos in (None, 'Z', 'X'):
        cases.append(('diag', True, ppos, {'q3 nicht in P1': 9, 'q3 in P1': 8}))
    for ppos in (None, 'Y'):
        cases.append(('jord', True, ppos, {'': 9}))
    total_conf = 0
    open_cases = []
    for kind, noncol, ppos, thr in cases:
        c = make_case(kind, noncol, ppos)
        for tname, allowed in thr.items():
            c.q3_in_P1 = (tname == 'q3 in P1')
            best, flagged, n = enumerate_case(c, allowed, special_rules)
            total_conf += n
            name = '%s %s%s%s' % (kind, 'nichtkollinear' if noncol else 'kollinear',
                                  (' p* auf %s' % ppos) if (noncol and ppos) else (' p* allgemein' if noncol else ''),
                                  (' / ' + tname) if tname else '')
            print('C %-45s atoms=%3d configs=%7d  max bound d=0..4: %s  allowed %d'
                  % (name, len(c.atoms), n, [best.get(d) for d in range(5)], allowed))
            rules = {}
            for fl in flagged:
                rules.setdefault(fl[6], []).append(fl)
            for r, lst in sorted(rules.items()):
                print('    rule %-60s used %3d times' % (r, len(lst)))
                for fl in lst[:VERBOSE]:
                    print('        d=%d typed=%s generic=%s G-orders=%s off=%d active=%s bound %d -> %d'
                          % (fl[0], fl[1], fl[2], fl[3], fl[4], fl[8], fl[5], fl[7]))
                if 'nicht geschlossen' in r:
                    open_cases.append((name, lst))
            results.append((name, best, allowed))
    print('C total configurations evaluated:', total_conf)
    return results, open_cases


# ----------------------------------------------------------------------------------------
# Part E: GCD subcases of the non-collinear proportional branch (Satz 17), exact booking
# ----------------------------------------------------------------------------------------
def part_e():
    """pairs (K, N) with H = gcd(K, N); orders of K, N taken from A6 §2 / C33 §7 (see §9 of the prose)."""
    specs = [
        # name, kind, ppos list, K deg, N deg, K orders, N orders, excluded atoms, H caps, extra points, allowed
        ("diag D=Z', c1c2!=0, Z' teilt P nicht", 'diag', (None, 'X'), 4, 3,
         {'q1': 0, 'q2': 2, 'q3': 2, 'p': 1}, {'q1': 2, 'q2': 1, 'q3': 1, 'p': 1}, {"Z'"}, {}, 1, 8),
        ("diag D=Y', c1c2!=0", 'diag', (None, 'Z', 'X'), 4, 4,
         {'q1': 2, 'q2': 2, 'q3': 0, 'p': 1}, {'q1': 2, 'q2': 2, 'q3': 2, 'p': 1}, set(), {'q3': 1}, 0, 8),
        ("diag D=Z', c2=0, Z' teilt P nicht", 'diag', (None, 'X'), 4, 4,
         {'q1': 2, 'q2': 2, 'q3': 2, 'p': 1}, {'q1': 2, 'q2': 2, 'q3': 1, 'p': 1}, {"Z'"}, {}, 1, 8),
        ("jord D=Y, c1c2!=0, Y teilt P nicht", 'jord', (None,), 4, 3,
         {'q1': 4, 'q2': 0, 'p': 1}, {'q1': 2, 'q2': 2, 'p': 1}, {'Y'}, {}, 1, 9),
        ("jord D=X, c1c2!=0", 'jord', (None, 'Y'), 4, 4,
         {'q1': 2, 'q2': 2, 'p': 1}, {'q1': 4, 'q2': 2, 'p': 1}, set(), {'q1': 3}, 0, 9),
        ("jord D=Y, c1=0 (P in I2*)", 'jord', (None,), 4, 4,
         {'q1': 4, 'q2': 2, 'p': 1}, {'q1': 3, 'q2': 2, 'p': 1}, {'Y'}, {}, 1, 9),
        ("jord D=X, c2=0 (P in I2*)", 'jord', (None, 'Y'), 4, 4,
         {'q1': 4, 'q2': 2, 'p': 1}, {'q1': 3, 'q2': 2, 'p': 1}, set(), {}, 0, 9),
    ]
    worst = []
    for name, kind, pposs, nK, nN, oK, oN, excl, caps, extra, allowed in specs:
        for ppos in pposs:
            c = make_case(kind, True, ppos)
            c.pair = (nK, nN)
            c.minor = {q: (oK[q], oN[q]) for q in c.pts}
            c.exclude = excl
            c.hcap = caps
            hmax = min(c.pair)
            best, flagged, n = enumerate_case(c, allowed - extra, lambda *x: (None, None), dmax=hmax)
            top = max(best.values()) + extra
            per_h = [(best[h] + extra) if h in best else None for h in range(hmax + 1)]
            worst.append((name, ppos, top, allowed, per_h))
            check(top <= allowed, 'E ' + name)
            print('E %-42s p* %-5s configs=%5d  (bound on K,N-part) + %d for h=0..%d: %s  max %d  allowed %d'
                  % (name, ppos, n, extra, hmax, per_h, top, allowed))
    return worst


# ----------------------------------------------------------------------------------------
# Part D: arithmetic of explicit bounds in the proportional branches and special subcases
# ----------------------------------------------------------------------------------------
def rows_q3_yz():
    """§9.3(b) after (35.3)-(35.7): Q3 = Y'Z', quartics F = Phi2/Y', G = Phi3/Y'.
    Case A (c1 != 0): orders in (q1, q2, q3) at least F (0,2,2), G (2,2,2) by (35.4);
    gcd(F, G) = Y'^a Z'^b, a in {0,1}, b in {0,2} by (35.5).  No point of S on Y' (Satz 13),
    at most 2 on Z' (§6.2); the points on Z' are added when Z' is removed with the GCD.
    Case B (c1 = 0): (35.7) = 2 + 2 * max(3, 2)."""
    oF, oG, oY, oZ = (0, 2, 2), (2, 2, 2), (1, 1, 0), (0, 1, 1)
    rows = []
    for a, b in ((0, 0), (1, 0), (0, 2), (1, 2)):
        deg = 4 - a - b
        rF = [pos(oF[i] - a * oY[i] - b * oZ[i]) for i in range(3)]
        rG = [pos(oG[i] - a * oY[i] - b * oZ[i]) for i in range(3)]
        val = deg * deg - sum(x * y for x, y in zip(rF, rG)) + (2 if b else 0)
        rows.append(("diag kol. D=Z' Q3=Y'Z' Fall A (a,b)=(%d,%d) (35.4)/(35.5)" % (a, b), val, 9))
    rows.append(("diag kol. D=Z' Q3=Y'Z' Fall B (35.7)", 2 + 2 * max(3, 2), 9))
    return rows


def part_d():
    rows = [
        # (label, expression value, threshold-allowed)
        ("diag kol. D=Y' irreduzibles K2", 2 * 4, 10),
        ("diag kol. D=Y' reduzibles K2", 4 + 4, 10),
        ("diag kol. D=Z' K3 irreduzibel, teilerfremd zu N", 12 - 1 - 2, 9),
        ("diag kol. D=Z' K3 irreduzibel, K3|N, via Phi2 (33.5)", 15 - (1 * 1 + 1 * 3 + 2 * 2), 9),
        ("diag kol. D=Z' K3=L_P*Kegelschnitt", 3 + (10 - 3 - 2), 9),
        ("diag kol. D=Z' K3=Z'^2*Gerade", 2 + 5, 9),
    ] + rows_q3_yz() + [
        ("jord kol. D=X, X|P, K2", 2 * 4, 10),
        ("jord kol. D=X, Q3=X^2, teilerfremd", 12 - 4, 10),
        ("jord kol. D=Y, Q3=XY, teilerfremd", 12 - 2, 10),
        ("jord kol. gem. Geradenanteil h=1", 3 * 1 + (3 - 1) * (4 - 1), 10),
        ("jord kol. gem. Geradenanteil h=2", 3 * 2 + (3 - 2) * (4 - 2), 10),
        ("jord kol. gem. Geradenanteil h=3", 3 * 3 + 0, 10),
        ("jord kol. D=Y,X|P K3 irred., teilerfremd", 12 - 3, 10),
        ("jord kol. D=Y,X|P K3|N, b!=0 via Phi2", 15 - ceil_half(3 * 3), 10),
        ("jord kol. D=Y,X|P K3|N, b=0 via Phi3", 15 - ceil_half(3 * 5), 10),
        ("jord kol. D=Y,X|P a=0 binaere Kubik (3 Geraden durch q1)", 3 + 3 + 3, 10),
        ("jord kol. D=Y,X|P a!=0 Y^2*(aZ+bY+cX)", 2 + 5, 10),
        ("diag kol. L_q2 proportional, q3 nicht in P1", 4 + 2 + 4, 10),
        ("diag kol. L_q2 proportional, q3 in P1, b=0", 2 + 2 + 4, 9),
        ("jord kol. L_q2 proportional", 4 + 2 + 4, 10),
        ("diag nk. L_q2 proportional, p* ausserhalb", 3 + 2 + 4, 9),
        ("diag nk. L_q2 proportional, p* auf L", 4 + 2 + 3, 9),
        ("diag nk. L_q2 proportional, p* auf X'", 4 + 1 + 4, 9),
        ("diag nk. L_q2 proportional, q3 in P1, b=0", 2 + 2 + 4, 8),
        ("jord nk. L_q2 proportional (drei Lagen)", max(3 + 2 + 4, 4 + 2 + 3, 4 + 1 + 4), 9),
        ("diag nk. Satz17 D=Z', Z'|P, teilerfremd", 1 + 6 - 1, 8),
        ("diag nk. Satz17 D=Z', K2|N3 irreduzibel", 1 + 12 - 4 - 2, 8),
        ("diag nk. Satz17 D=Z', reduzibel (a)", 1 + 4 + 3, 8),
        ("diag nk. Satz17 D=Z', reduzibel (b)", 1 + 2 + 4, 8),
        ("diag nk. Satz17 D=Z', Z' teilt P nicht, h=0..3", max(7 - h + h * h - 3 * mh for h, mh in ((0, 0), (1, 0), (2, 1), (3, 2))), 8),
        ("diag nk. Satz17 D=Y', h<=2", max(7 - 2 * h + h * h for h in (0, 1, 2)), 8),
        ("diag nk. Satz17 D=Y', h=3", 7 - 6 + 9 - 4, 8),
        ("diag nk. Satz17 D=Y', c2=0", 2 + 4, 8),
        ("diag nk. Satz17 D=Z', c1=0", 1 + 2 + 4, 8),
        ("diag nk. Satz17 D=Z', c2=0, Z'|P", 1 + 2 + 4, 8),
        ("diag nk. Satz17 D=Z', c2=0, h<=2", max(5 - 2 * h + h * h + 1 for h in (0, 1, 2)), 8),
        ("diag nk. Satz17 D=Z', c2=0, h=3", 5 - 6 + 9 - 4 + 1, 8),
        ("diag nk. Satz17 D=Z', c2=0, h=4", 5 - 8 + 16 - 7 + 1, 8),
        ("jord nk. Satz17 D=Y, Y|P teilerfremd", 1 + 6 - 1, 9),
        ("jord nk. Satz17 D=Y, K2|N3", 1 + 12 - 2 - 2, 9),
        ("jord nk. Satz17 D=Y, reduzibel", max(1 + 4 + 3, 1 + 2 + 6), 9),
        ("jord nk. Satz17 D=Y, Y teilt P nicht", max(7, int(7.5), int(9 - 3 + 0.5), int(13 - 6 + 0.5)), 9),
        ("jord nk. Satz17 D=X, h<=2", max(7 - 2 * h + h * h + 1 for h in (0, 1, 2)), 9),
        ("jord nk. Satz17 D=X, h=3", max(10 - 2 + 1, int(10 - 2 + 1.5)), 9),
        ("jord nk. Satz17 Randfaelle", max(7, 6, int(8.5 - 0.5 + 1.5), int(13.5 - 7.5 + 2)), 9),
    ]
    bad = 0
    for lab, val, allowed in rows:
        if 'Q3=Y\'Z\'' in lab:
            print('    %-62s %d (allowed %d)' % (lab, val, allowed))
        ok = val <= allowed
        if not ok:
            bad += 1
        check(ok, 'D ' + lab)
    print('D: %d explicit bounds recomputed, %d above their threshold' % (len(rows), bad))
    return rows


def main():
    part_a()
    part_a4()
    part_a6()
    part_a7()
    part_b()
    res, open_cases = part_c()
    part_e()
    part_d()
    print('open (not closed by arithmetic or a named rule):', len(open_cases))
    for name, lst in open_cases:
        print('  OPEN', name, len(lst))
    dt = time.time() - T0
    print('runtime %.1f s' % dt)
    if FAIL:
        print('FAILURES:', len(FAIL))
        sys.exit(1)
    print('all checks passed')
    sys.exit(0)


if __name__ == '__main__':
    main()
