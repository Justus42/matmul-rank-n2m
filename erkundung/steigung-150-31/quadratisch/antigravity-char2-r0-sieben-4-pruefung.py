"""Verification script for antigravity-char2-r0-sieben-4.md (char 2, <3,2,9>, Case A, r_0 = 7, N_2 = 3).

Standard library only; run with `python3 -I -B`.
Finite-field checks verify explicit algebraic identities, base-point multiplicities,
resultant decompositions, and integer inequalities; they never serve as an argument
for general fields of characteristic 2.

Parts:
  Part 0: Hilfssatz 2(1) kernel dimension check (dim(H x (l*P_1) + <R>) = 10 => dim W_L <= 8).
  Part 1: N_2 = 3, E* = diag_3, collinear (Satz 14):
          exact multiplicities & partial derivatives of M1t, M2t, Phi2h, Phi3h, resultant check
          over GF(64), exhaustive verification of the integer bound for all d in {0..4},
          and q_3 in P_1 tangency / s_1*s_2 = 0 checks over GF(16).
  Part 2: N_2 = 3, E* = jordan_2+1, collinear (Satz 15):
          weighted orders at q_1 (w(X)=1, w(Y)=2), ordinary multiplicities at q_2, partial
          derivatives, resultant check (I(q_1)>=10, I(q_2)>=6 => rem<=9<11) over GF(64),
          and exhaustive verification of the integer bound (|S| <= 10 < 11) for all d in {0..4}.
  Part 3: N_2 = 3, non-collinear partial exclusions (Satz 16):
          |S cap L_12| <= 1, resultant checks for coprime M1t, M2t (rem <= 8 < 9 for diag_3,
          rem <= 8 < 10 for jordan_2+1) over GF(64), and clean-factor inequality checks.
"""

import math
import random
import time


class GF2Ext:
    def __init__(self, deg, prim_poly):
        self.deg = deg
        self.q = 1 << deg
        self.exp = [0] * (2 * self.q)
        self.log = [-1] * self.q
        x = 1
        for i in range(self.q - 1):
            self.exp[i] = x
            self.log[x] = i
            x <<= 1
            if x & self.q:
                x ^= prim_poly
        for i in range(self.q - 1, 2 * self.q):
            self.exp[i] = self.exp[i - (self.q - 1)]

    def mul(self, a, b):
        return 0 if (a == 0 or b == 0) else self.exp[self.log[a] + self.log[b]]

    def inv(self, a):
        assert a != 0
        return self.exp[(self.q - 1) - self.log[a]]

    def sq(self, a):
        return 0 if a == 0 else self.exp[2 * self.log[a]]

    def sqrt(self, a):
        if a == 0:
            return 0
        l = self.log[a]
        return self.exp[(l // 2) if (l % 2 == 0) else ((l + self.q - 1) // 2)]

    def det(self, mat):
        n = len(mat)
        A = [r[:] for r in mat]
        d = 1
        for c in range(n):
            piv = next((i for i in range(c, n) if A[i][c]), None)
            if piv is None:
                return 0
            if piv != c:
                A[c], A[piv] = A[piv], A[c]
            d = self.mul(d, A[c][c])
            iv = self.inv(A[c][c])
            for i in range(c + 1, n):
                if A[i][c]:
                    f = self.mul(A[i][c], iv)
                    for j in range(c, n):
                        A[i][j] ^= self.mul(f, A[c][j])
        return d

    def rank(self, mat):
        if not mat:
            return 0
        m = [r[:] for r in mat]
        R, C = len(m), len(m[0])
        r = 0
        for c in range(C):
            piv = next((i for i in range(r, R) if m[i][c]), None)
            if piv is None:
                continue
            m[r], m[piv] = m[piv], m[r]
            iv = self.inv(m[r][c])
            rr = [self.mul(v, iv) for v in m[r]]
            m[r] = rr
            for i in range(R):
                if i != r and m[i][c]:
                    f = m[i][c]
                    m[i] = [m[i][j] ^ self.mul(f, rr[j]) for j in range(C)]
            r += 1
        return r


# ---------------------------------------------------------------------------
# Homogeneous polynomial helpers in (Z, X, Y) over GF2Ext
# ---------------------------------------------------------------------------

def hadd(A, B):
    out = dict(A)
    for k, v in B.items():
        out[k] = out.get(k, 0) ^ v
    return {k: v for k, v in out.items() if v}


def hmul(gf, A, B):
    out = {}
    for (az, ax, ay), ac in A.items():
        if ac == 0:
            continue
        for (bz, bx, by), bc in B.items():
            if bc == 0:
                continue
            k = (az + bz, ax + bx, ay + by)
            out[k] = out.get(k, 0) ^ gf.mul(ac, bc)
    return {k: v for k, v in out.items() if v}


def hscale(gf, c, A):
    if c == 0:
        return {}
    return {k: gf.mul(c, v) for k, v in A.items()}


def hdiv_var(A, var_idx):
    out = {}
    for k, v in A.items():
        assert k[var_idx] >= 1, f"Not divisible by var {var_idx}: {k}"
        nk = list(k)
        nk[var_idx] -= 1
        out[tuple(nk)] = v
    return out


def hderiv(A, var_idx):
    out = {}
    for k, v in A.items():
        if k[var_idx] % 2 == 1:
            nk = list(k)
            nk[var_idx] -= 1
            out[tuple(nk)] = v
    return out


def cubic_from_E(gf, E, Qstar):
    out = {}
    lvars = [(1, 0, 0), (0, 1, 0), (0, 0, 1)]
    for i in range(3):
        lin = {lvars[j]: E[i][j] for j in range(3) if E[i][j]}
        out = hadd(out, hmul(gf, lin, Qstar[i]))
    return out


def mult_at_coord_vertex(A, vertex_idx):
    """Multiplicity of homogeneous polynomial A at coordinate vertex e_{vertex_idx}."""
    if not A:
        return 999
    return min(sum(k[j] for j in range(3) if j != vertex_idx) for k in A)


def weighted_order_q1(A):
    """Weighted order of A at q_1 = [1:0:0] with weights w(X)=1, w(Y)=2."""
    if not A:
        return 999
    return min(k[1] + 2 * k[2] for k in A)


def sylvester_res(gf, f, g):
    df, dg = len(f) - 1, len(g) - 1
    n = df + dg
    M = [[0] * n for _ in range(n)]
    for i in range(dg):
        for j in range(df + 1):
            M[i][i + j] = f[df - j]
    for i in range(df):
        for j in range(dg + 1):
            M[dg + i][i + j] = g[dg - j]
    return gf.det(M)


def exact_intersections(gf, F, G, degF, degG, special_pts):
    """Compute exact resultant degree and intersection multiplicities at special_pts over GF(64)."""
    # Generic invertible projective change of variables M
    M = [[1, 0, 5], [0, 1, 7], [11, 13, 1]]
    aug = [M[i][:] + [1 if i == j else 0 for j in range(3)] for i in range(3)]
    for c in range(3):
        piv = next(i for i in range(c, 3) if aug[i][c])
        aug[c], aug[piv] = aug[piv], aug[c]
        iv = gf.inv(aug[c][c])
        aug[c] = [gf.mul(v, iv) for v in aug[c]]
        for i in range(3):
            if i != c and aug[i][c]:
                f = aug[i][c]
                aug[i] = [aug[i][j] ^ gf.mul(f, aug[c][j]) for j in range(6)]
    Minv = [r[3:] for r in aug]

    def pmul(a, b):
        r = [0] * (len(a) + len(b) - 1)
        for i, ca in enumerate(a):
            if not ca:
                continue
            for j, cb in enumerate(b):
                if cb:
                    r[i + j] ^= gf.mul(ca, cb)
        return r

    def ppow(p, e):
        r = [1]
        for _ in range(e):
            r = pmul(r, p)
        return r

    def eval_y_poly(H, degH, x_val):
        Zp = [1, 5]
        Xp = [x_val, 7]
        Yp = [11 ^ gf.mul(13, x_val), 1]
        res = [0] * (degH + 1)
        for (ez, ex, ey), c in H.items():
            t = pmul(pmul(ppow(Zp, ez), ppow(Xp, ex)), ppow(Yp, ey))
            for i, tv in enumerate(t):
                res[i] ^= gf.mul(c, tv)
        return res

    sp_xs = {}
    for pname, (pz, px, py) in special_pts:
        nz = gf.mul(Minv[0][0], pz) ^ gf.mul(Minv[0][1], px) ^ gf.mul(Minv[0][2], py)
        nx = gf.mul(Minv[1][0], pz) ^ gf.mul(Minv[1][1], px) ^ gf.mul(Minv[1][2], py)
        assert nz != 0
        sp_xs[pname] = gf.mul(nx, gf.inv(nz))
    assert len(set(sp_xs.values())) == len(special_pts)

    vals = [sylvester_res(gf, eval_y_poly(F, degF, x), eval_y_poly(G, degG, x)) for x in range(gf.q)]
    # DFT over GF(64)* (q - 1 = 63)
    qm1 = gf.q - 1
    coeffs = [0] * qm1
    coeffs[0] = vals[0]
    for k in range(1, qm1):
        s = 0
        for j in range(qm1):
            s ^= gf.mul(vals[gf.exp[j]], gf.exp[(qm1 - (j * k) % qm1) % qm1])
        coeffs[k] = s
    deg = max(k for k in range(qm1) if coeffs[k])
    poly = coeffs[: deg + 1]

    def peval(p, x):
        v = 0
        for c in reversed(p):
            v = gf.mul(v, x) ^ c
        return v

    mults = {}
    for pname, root in sp_xs.items():
        cnt = 0
        while len(poly) > 1 and peval(poly, root) == 0:
            qp = [0] * (len(poly) - 1)
            rem = 0
            for i in range(len(poly) - 1, 0, -1):
                rem = gf.mul(rem, root) ^ poly[i]
                qp[i - 1] = rem
            poly = qp
            cnt += 1
        mults[pname] = cnt
    return deg, mults, len(poly) - 1


# ---------------------------------------------------------------------------
# Part 0: Hilfssatz 2(1)
# ---------------------------------------------------------------------------

def part0(gf):
    print("=== Part 0: Hilfssatz 2(1) (dim(H x (l*P_1) + <R>) = 10 => Sigma_{P in L} d_P <= 8) ===")
    # Basis of H x P_2: 3 copies of {1, X, Y, X^2, XY, Y^2} (18 cols)
    # R = h_0*1 + h_11*X^2 + h_22*Y^2 -> indices 0, 6+3=9, 12+5=17
    rng = random.Random(100)
    R_vec = [0] * 18
    R_vec[0] = 1
    R_vec[9] = 1
    R_vec[17] = 1
    for _ in range(30):
        # Random nonconstant linear form l = a0 + a1 X + a2 Y with (a1, a2) != (0, 0)
        a0 = rng.randrange(gf.q)
        a1, a2 = 0, 0
        while a1 == 0 and a2 == 0:
            a1, a2 = rng.randrange(gf.q), rng.randrange(gf.q)
        # l * {1, X, Y} in {1, X, Y, X^2, XY, Y^2}:
        # l*1 = [a0, a1, a2, 0, 0, 0]
        # l*X = [0, a0, 0, a1, a2, 0]
        # l*Y = [0, 0, a0, 0, a1, a2]
        l_rows = [
            [a0, a1, a2, 0, 0, 0],
            [0, a0, 0, a1, a2, 0],
            [0, 0, a0, 0, a1, a2],
        ]
        mat = []
        for hi in range(3):
            for lr in l_rows:
                row = [0] * 18
                for j in range(6):
                    row[6 * hi + j] = lr[j]
                mat.append(row)
        assert gf.rank(mat) == 9
        mat.append(R_vec)
        assert gf.rank(mat) == 10
    print("  0a) dim(H x (l*P_1)) = 9 and R not in H x (l*P_1) => dim ker(ev_{2,L}) >= 10, dim W_L <= 8 (30/30 lines)")


# ---------------------------------------------------------------------------
# Part 1: N_2 = 3, diag_3, collinear (Satz 14)
# ---------------------------------------------------------------------------

def part1(gf16, gf64):
    print("\n=== Part 1: N_2 = 3, E* = diag_3, collinear (Satz 14) ===")
    mu = 3
    Q_diag = [{(0, 1, 1): mu ^ 1}, {(1, 0, 1): mu}, {(1, 1, 0): 1}]
    rng = random.Random(201)

    def rand_E_diag_col(van_q1=False, van_q2=False, van_p=False, h2_zero=False):
        E = [[rng.randrange(1, gf64.q) for _ in range(3)] for _ in range(3)]
        E[0][0] = 0
        if van_q1:
            E[1][0] = E[2][0] = 0
        if van_q2:
            E[0][1] = E[2][1] = 0
        if h2_zero:
            E[2][0] = E[2][1] = 0
        if van_p:
            E[2][1] = E[2][0]
            E[1][1] = E[0][0] ^ E[0][1] ^ E[1][0]
        return E

    # 1a) Verify divisibility, multiplicities, partial derivatives, and coprime resultant over GF(64)
    for _ in range(5):
        Cv1 = cubic_from_E(gf64, rand_E_diag_col(van_q2=True, van_p=True, h2_zero=True), Q_diag)
        Cv2 = cubic_from_E(gf64, rand_E_diag_col(van_q1=True, van_p=True, h2_zero=True), Q_diag)
        Cv3 = cubic_from_E(gf64, rand_E_diag_col(van_q1=True, van_q2=True, van_p=True, h2_zero=True), Q_diag)
        Cw1 = cubic_from_E(gf64, rand_E_diag_col(van_q2=True), Q_diag)
        Cw2 = cubic_from_E(gf64, rand_E_diag_col(van_q1=True), Q_diag)
        Cw3 = cubic_from_E(gf64, rand_E_diag_col(van_q1=True, van_q2=True, van_p=True, h2_zero=True), Q_diag)
        M1, M2, Q3, Q3t = [hdiv_var(C, 2) for C in (Cv1, Cv2, Cv3, Cw3)]
        M1t = hadd(hmul(gf64, Cv2, Q3t), hmul(gf64, Q3, Cw2))
        M2t = hadd(hmul(gf64, Cv1, Q3t), hmul(gf64, Q3, Cw1))
        alpha, beta, c3 = 1, 2, 3
        Phi2h = hadd(
            hmul(gf64, {(0, 0, 1): c3}, hmul(gf64, M1, M1)),
            hmul(gf64, {(1, 0, 0): alpha}, hmul(gf64, Q3, Q3)),
        )
        Phi3h = hadd(
            hmul(gf64, {(0, 0, 1): c3}, hmul(gf64, M2, M2)),
            hmul(gf64, {(0, 1, 0): beta}, hmul(gf64, Q3, Q3)),
        )
        assert mult_at_coord_vertex(M1t, 0) >= 3 and mult_at_coord_vertex(M1t, 1) >= 2 and mult_at_coord_vertex(M1t, 2) >= 2
        assert mult_at_coord_vertex(M2t, 0) >= 2 and mult_at_coord_vertex(M2t, 1) >= 3 and mult_at_coord_vertex(M2t, 2) >= 2
        assert mult_at_coord_vertex(Phi2h, 0) >= 1 and mult_at_coord_vertex(Phi2h, 1) >= 3 and mult_at_coord_vertex(Phi2h, 2) >= 2
        assert mult_at_coord_vertex(Phi3h, 0) >= 3 and mult_at_coord_vertex(Phi3h, 1) >= 1 and mult_at_coord_vertex(Phi3h, 2) >= 2
        assert hderiv(Phi2h, 1) == {} and hderiv(Phi3h, 0) == {}
    deg, mults, rem = exact_intersections(
        gf64, M1t, M2t, 5, 5, [("q1", (1, 0, 0)), ("q2", (0, 1, 0)), ("q3", (0, 0, 1))]
    )
    assert deg == 25 and mults["q1"] >= 6 and mults["q2"] >= 6 and mults["q3"] >= 4 and rem <= 9
    print(f"  1a) GF(64) diag_3 col: mults & d_X(Phi2h)=d_Z(Phi3h)=0 verified; Res deg={deg}, {mults}, rem={rem} (<=9<10)")

    # 1b) Exhaustive check of the integer inequality for diag_3 collinear (all d in {0..4})
    def check_diag3_col_bounds(thr):
        bad = [
            ("Y", 1, (1, 1, 0), 0, "Y", False, False),
            ("X", 1, (1, 0, 1), 2, "X", False, True),
            ("Z", 1, (0, 1, 1), 2, "Z", True, False),
            ("Lq2", 1, (0, 1, 0), 2, None, True, False),
            ("Lq1", 1, (1, 0, 0), 2, None, False, True),
            ("Q3", 2, (1, 1, 1), 2, "Q3", True, False),
        ]
        surv = []

        def dfs(idx, cur_d, m1, m2, m3, on_bad, used, chosen, d2, m2d, d3, m3d):
            rd2, rm2 = 5 - d2, [max(0, (1, 3, 2)[j] - m2d[j]) for j in range(3)]
            rd3, rm3 = 5 - d3, [max(0, (3, 1, 2)[j] - m3d[j]) for j in range(3)]
            for d0 in range(0, 5 - cur_d):
                d = cur_d + d0
                for c1 in range(d0 + 1):
                    for c2 in range(d0 + 1):
                        for c3 in range(d0 + 1):
                            if d0 == 0:
                                on_c = 0
                            else:
                                oc2 = rd2 * d0 - (rm2[0] * c1 + rm2[1] * c2 + rm2[2] * c3)
                                oc3 = rd3 * d0 - (rm3[0] * c1 + rm3[1] * c2 + rm3[2] * c3)
                                on_c = min(oc2, oc3)
                                if on_c < 0:
                                    continue
                            tm1, tm2, tm3 = m1 + c1, m2 + c2, m3 + c3
                            a1, b1 = max(0, 3 - tm1), max(0, 2 - tm1)
                            a2, b2 = max(0, 2 - tm2), max(0, 3 - tm2)
                            a3, b3 = max(0, 2 - tm3), max(0, 2 - tm3)
                            if max(a1, b1, a2, b2, a3, b3) > 5 - d:
                                continue
                            off_G = (5 - d) ** 2 - (a1 * b1 + a2 * b2 + a3 * b3)
                            if off_G < 0:
                                continue
                            if off_G + on_bad + on_c >= thr:
                                surv.append((off_G + on_bad + on_c, d, off_G, on_bad, on_c, tuple(chosen), (d0, c1, c2, c3)))
            if cur_d == 4:
                return
            for i in range(idx, len(bad)):
                nm, bd, bm, bon, slot, dv2, dv3 = bad[i]
                if cur_d + bd > 4:
                    continue
                if slot is not None and slot in used:
                    if nm not in chosen:
                        continue
                    add_on, ad2, am2, ad3, am3 = 0, 0, (0, 0, 0), 0, (0, 0, 0)
                else:
                    add_on = bon
                    ad2, am2 = (bd, bm) if dv2 else (0, (0, 0, 0))
                    ad3, am3 = (bd, bm) if dv3 else (0, (0, 0, 0))
                dfs(
                    i, cur_d + bd, m1 + bm[0], m2 + bm[1], m3 + bm[2],
                    on_bad + add_on, used | ({slot} if slot else set()), chosen + [nm],
                    d2 + ad2, tuple(m2d[j] + am2[j] for j in range(3)),
                    d3 + ad3, tuple(m3d[j] + am3[j] for j in range(3)),
                )

        dfs(0, 0, 0, 0, 0, 0, set(), [], 0, (0, 0, 0), 0, (0, 0, 0))
        return surv

    surv_11 = check_diag3_col_bounds(11)
    assert len(surv_11) == 0, f"Expected 0 survivors for q_3 not in P_1, got {len(surv_11)}"
    surv_10 = check_diag3_col_bounds(10)
    assert len(surv_10) == 4 and all(s[1] == 4 and s[0] == 10 for s in surv_10)
    print(f"  1b) Exhaustive factor bound: q_3 not in P_1 (thr=11) -> 0 survivors; q_3 in P_1 (thr=10) -> exactly 4 d=4 cases")

    # 1c) Verify q_3 in P_1 L_nu-tangency of M1t, M2t at q_3 = [0:0:1] over GF(16)
    nu0, nu1 = 4, 9  # nonzero in GF(16), sqrt(nu0)=2, sqrt(nu1)=3
    a_nu, b_nu = gf16.sqrt(nu1), gf16.sqrt(nu0)
    # L_nu = (mu+1) a_nu X' + mu b_nu Z'
    coef_X_nu = gf16.mul(mu ^ 1, a_nu)
    coef_Z_nu = gf16.mul(mu, b_nu)
    Q_diag16 = [{(0, 1, 1): mu ^ 1}, {(1, 0, 1): mu}, {(1, 1, 0): 1}]

    def make_E_q3(van_q1=False, van_q2=False, h2_zero=False):
        E = [[rng.randrange(1, gf16.q) for _ in range(3)] for _ in range(3)]
        E[0][0] = 0
        if van_q1:
            E[1][0] = E[2][0] = 0
        if van_q2:
            E[0][1] = E[2][1] = 0
        if h2_zero:
            E[2][0] = E[2][1] = 0
            E[1][1] = E[0][0] ^ E[0][1] ^ E[1][0]
        # q_3 constraint: (e02, e12) = s * (a_nu, b_nu)
        s = rng.randrange(1, gf16.q)
        E[0][2] = gf16.mul(s, a_nu)
        E[1][2] = gf16.mul(s, b_nu)
        return E

    for _ in range(20):
        Cv1 = cubic_from_E(gf16, make_E_q3(van_q2=True, h2_zero=True), Q_diag16)
        Cv2 = cubic_from_E(gf16, make_E_q3(van_q1=True, h2_zero=True), Q_diag16)
        Cv3 = cubic_from_E(gf16, [[0, 0, rng.randrange(1, gf16.q)], [0, 0, rng.randrange(1, gf16.q)], [0, 0, rng.randrange(1, gf16.q)]], Q_diag16)
        Cw1 = cubic_from_E(gf16, make_E_q3(van_q2=True), Q_diag16)
        Cw2 = cubic_from_E(gf16, make_E_q3(van_q1=True), Q_diag16)
        Cw3 = cubic_from_E(gf16, [[0, 0, rng.randrange(1, gf16.q)], [0, 0, rng.randrange(1, gf16.q)], [0, 0, rng.randrange(1, gf16.q)]], Q_diag16)
        Q3, Q3t = hdiv_var(Cv3, 2), hdiv_var(Cw3, 2)
        M1t = hadd(hmul(gf16, Cv2, Q3t), hmul(gf16, Q3, Cw2))
        M2t = hadd(hmul(gf16, Cv1, Q3t), hmul(gf16, Q3, Cw1))
        # Check leading quadratic at q_3 = [0:0:1] (monomials Z^2 Y^3, Z X Y^3, X^2 Y^3) is divisible by L_nu
        for M in (M1t, M2t):
            cZZ = M.get((2, 0, 3), 0)
            cZX = M.get((1, 1, 3), 0)
            cXX = M.get((0, 2, 3), 0)
            # Evaluate at Z = coef_X_nu, X = coef_Z_nu (root of L_nu = 0):
            val = (
                gf16.mul(cZZ, gf16.sq(coef_X_nu))
                ^ gf16.mul(cZX, gf16.mul(coef_X_nu, coef_Z_nu))
                ^ gf16.mul(cXX, gf16.sq(coef_Z_nu))
            )
            assert val == 0
    print("  1c) GF(16) q_3 in P_1: L_nu divides leading quadratics of both M1t and M2t at q_3 (20/20 trials)")


# ---------------------------------------------------------------------------
# Part 2: N_2 = 3, jordan_2+1, collinear (Satz 15)
# ---------------------------------------------------------------------------

def part2(gf64):
    print("\n=== Part 2: N_2 = 3, E* = jordan_2+1, collinear (Satz 15) ===")
    Q_j21 = [{(0, 1, 1): 1}, {(0, 1, 1): 1, (1, 0, 1): 1}, {(0, 2, 0): 1}]
    rng = random.Random(301)

    def rand_E_j21_col(van_q1=False, van_q2=False, van_p=False, h1_zero=False):
        E = [[rng.randrange(1, gf64.q) for _ in range(3)] for _ in range(3)]
        E[0][0] = 0
        if van_q1:
            E[1][0] = E[2][0] = 0
        if van_q2:
            E[0][2] = E[1][2] = 0
        if h1_zero:
            E[1][0] = E[1][2] = 0
        if van_p:
            E[1][2] = E[1][0]
            E[2][2] = E[0][0] ^ E[0][2] ^ E[2][0]
        return E

    for _ in range(5):
        Cv1 = cubic_from_E(gf64, rand_E_j21_col(van_q2=True, van_p=True, h1_zero=True), Q_j21)
        Cv2 = cubic_from_E(gf64, rand_E_j21_col(van_q1=True, van_p=True, h1_zero=True), Q_j21)
        Cv3 = cubic_from_E(gf64, rand_E_j21_col(van_q1=True, van_q2=True, van_p=True, h1_zero=True), Q_j21)
        Cw1 = cubic_from_E(gf64, rand_E_j21_col(van_q2=True), Q_j21)
        Cw2 = cubic_from_E(gf64, rand_E_j21_col(van_q1=True), Q_j21)
        Cw3 = cubic_from_E(gf64, rand_E_j21_col(van_q1=True, van_q2=True, van_p=True, h1_zero=True), Q_j21)
        M1, M2, Q3, Q3t = [hdiv_var(C, 1) for C in (Cv1, Cv2, Cv3, Cw3)]
        M1t = hadd(hmul(gf64, Cv2, Q3t), hmul(gf64, Q3, Cw2))
        M2t = hadd(hmul(gf64, Cv1, Q3t), hmul(gf64, Q3, Cw1))
        alpha, gamma = 1, 3
        Phi2h = hadd(
            hmul(gf64, {(0, 1, 0): 1}, hmul(gf64, M1, M1)),
            hmul(gf64, {(1, 0, 0): alpha}, hmul(gf64, Q3, Q3)),
        )
        Phi3h = hadd(
            hmul(gf64, {(0, 1, 0): 1}, hmul(gf64, M2, M2)),
            hmul(gf64, {(0, 0, 1): gamma}, hmul(gf64, Q3, Q3)),
        )
        assert weighted_order_q1(M1t) >= 5 and mult_at_coord_vertex(M1t, 2) >= 2
        assert weighted_order_q1(M2t) >= 4 and mult_at_coord_vertex(M2t, 2) >= 3
        assert weighted_order_q1(Phi2h) >= 3 and mult_at_coord_vertex(Phi2h, 2) >= 3
        assert weighted_order_q1(Phi3h) >= 5 and mult_at_coord_vertex(Phi3h, 2) >= 1
        assert hderiv(Phi2h, 2) == {} and hderiv(Phi3h, 0) == {}

    deg, mults, rem = exact_intersections(
        gf64, M1t, M2t, 5, 5, [("q1", (1, 0, 0)), ("q2", (0, 0, 1))]
    )
    assert deg == 25 and mults["q1"] >= 10 and mults["q2"] >= 6 and rem <= 9
    print(f"  2a) GF(64) jordan_2+1 col: weighted orders & d_Y(Phi2h)=d_Z(Phi3h)=0 verified; Res deg={deg}, {mults}, rem={rem} (<=9<11)")

    # 2b) Exhaustive check of the corrected integer inequality (with mult_{q2}(Phi3h) >= 1)
    # Verify BOTH direct formula (d in {0..3} and d=4 with eps_Y=0) AND Y-factorized formula (d=4, eps_Y=1)
    for d in range(5):
        for w1 in range(2 * d + 1):
            for m2 in range(d + 1):
                a1, b1 = max(0, 5 - w1), max(0, 4 - w1)
                a2, b2 = max(0, 2 - m2), max(0, 3 - m2)
                if max(a2, b2) > 5 - d or max(a1, b1) > 2 * (5 - d):
                    continue
                off_G = (5 - d) ** 2 - (math.ceil(a1 * b1 / 2) + a2 * b2)
                if off_G < 0:
                    continue
                # eps_Y = 0 bound:
                bound_noY = off_G + 5 * d - 2 * w1 - 2 * m2
                assert bound_noY <= 10, f"eps_Y=0 failed at d={d}, w1={w1}, m2={m2}: {bound_noY}"
                # eps_Y = 1 (Y | G => G = Y*G' of deg d-1, so w1 >= 2 and m2 = m2(G') <= d - 1):
                if d >= 1 and w1 >= 2 and m2 <= d - 1:
                    if d < 4:
                        bound_Y = off_G + 5 * d - 2 * w1 - 2 * m2 + 1
                        assert bound_Y <= 10, f"eps_Y=1 failed at d={d}, w1={w1}, m2={m2}: {bound_Y}"
                    else:
                        # d = 4 with Y | G, G = Y*G' (deg 3): off_G + 2 + floor(16.5 - 1.5*w1 - 2*m2)
                        bound_Y4 = off_G + 2 + math.floor(16.5 - 1.5 * w1 - 2 * m2)
                        assert bound_Y4 <= 10, f"eps_Y=1 d=4 failed at w1={w1}, m2={m2}: {bound_Y4}"
    print("  2b) Exhaustive integer inequality verified: |S| <= 10 < 11 for all d in {0..4} (both eps_Y=0 and eps_Y=1)")


# ---------------------------------------------------------------------------
# Part 3: N_2 = 3, non-collinear partial exclusions (Satz 16)
# ---------------------------------------------------------------------------

def part3(gf64):
    print("\n=== Part 3: N_2 = 3, non-collinear partial exclusions (Satz 16) ===")
    mu = 3
    Q_diag = [{(0, 1, 1): mu ^ 1}, {(1, 0, 1): mu}, {(1, 1, 0): 1}]
    Q_j21 = [{(0, 1, 1): 1}, {(0, 1, 1): 1, (1, 0, 1): 1}, {(0, 2, 0): 1}]
    rng = random.Random(401)

    # 3a) diag_3 non-collinear coprime resultant check
    def rand_E_diag(van_q1=False, van_q2=False, van_p=False):
        E = [[rng.randrange(1, gf64.q) for _ in range(3)] for _ in range(3)]
        E[0][0] = 0
        if van_q1:
            E[1][0] = E[2][0] = 0
        if van_q2:
            E[0][1] = E[2][1] = 0
        if van_p:
            s0 = E[0][0] ^ E[0][1] ^ E[0][2]
            E[1][2] = s0 ^ E[1][0] ^ E[1][1]
            E[2][2] = s0 ^ E[2][0] ^ E[2][1]
        return E

    Cv1 = cubic_from_E(gf64, rand_E_diag(van_q2=True, van_p=True), Q_diag)
    Cv2 = cubic_from_E(gf64, rand_E_diag(van_q1=True, van_p=True), Q_diag)
    Cv3 = cubic_from_E(gf64, rand_E_diag(van_q1=True, van_q2=True, van_p=True), Q_diag)
    Cw1 = cubic_from_E(gf64, rand_E_diag(van_q2=True), Q_diag)
    Cw2 = cubic_from_E(gf64, rand_E_diag(van_q1=True), Q_diag)
    Cw3 = cubic_from_E(gf64, rand_E_diag(van_q1=True, van_q2=True), Q_diag)
    Q3, Q3t = hdiv_var(Cv3, 2), hdiv_var(Cw3, 2)
    M1t = hadd(hmul(gf64, Cv2, Q3t), hmul(gf64, Q3, Cw2))
    M2t = hadd(hmul(gf64, Cv1, Q3t), hmul(gf64, Q3, Cw1))
    deg, mults, rem = exact_intersections(
        gf64, M1t, M2t, 5, 5, [("q1", (1, 0, 0)), ("q2", (0, 1, 0)), ("q3", (0, 0, 1)), ("p*", (1, 1, 1))]
    )
    assert deg == 25 and mults["q1"] >= 6 and mults["q2"] >= 6 and mults["q3"] >= 4 and mults["p*"] >= 1 and rem <= 8
    print(f"  3a) GF(64) diag_3 non-collinear coprime: Res deg={deg}, {mults}, rem={rem} (<=8<9)")

    # 3b) jordan_2+1 non-collinear coprime resultant check
    def rand_E_j21(van_q1=False, van_q2=False, van_p=False):
        E = [[rng.randrange(1, gf64.q) for _ in range(3)] for _ in range(3)]
        E[0][0] = 0
        if van_q1:
            E[1][0] = E[2][0] = 0
        if van_q2:
            E[0][2] = E[1][2] = 0
        if van_p:
            s0 = E[0][0] ^ E[0][1] ^ E[0][2]
            E[1][1] = s0 ^ E[1][0] ^ E[1][2]
            E[2][1] = s0 ^ E[2][0] ^ E[2][2]
        return E

    Cv1 = cubic_from_E(gf64, rand_E_j21(van_q2=True, van_p=True), Q_j21)
    Cv2 = cubic_from_E(gf64, rand_E_j21(van_q1=True, van_p=True), Q_j21)
    Cv3 = cubic_from_E(gf64, rand_E_j21(van_q1=True, van_q2=True, van_p=True), Q_j21)
    Cw1 = cubic_from_E(gf64, rand_E_j21(van_q2=True), Q_j21)
    Cw2 = cubic_from_E(gf64, rand_E_j21(van_q1=True), Q_j21)
    Cw3 = cubic_from_E(gf64, rand_E_j21(van_q1=True, van_q2=True), Q_j21)
    Q3, Q3t = hdiv_var(Cv3, 1), hdiv_var(Cw3, 1)
    M1t = hadd(hmul(gf64, Cv2, Q3t), hmul(gf64, Q3, Cw2))
    M2t = hadd(hmul(gf64, Cv1, Q3t), hmul(gf64, Q3, Cw1))
    deg, mults, rem = exact_intersections(
        gf64, M1t, M2t, 5, 5, [("q1", (1, 0, 0)), ("q2", (0, 0, 1)), ("p*", (1, 1, 1))]
    )
    assert deg == 25 and mults["q1"] >= 10 and mults["q2"] >= 6 and mults["p*"] >= 1 and rem <= 8
    print(f"  3b) GF(64) jordan_2+1 non-collinear coprime: Res deg={deg}, {mults}, rem={rem} (<=8<10)")

    # 3c) Verify clean-factor inequality for BOTH diag_3 (|S'| <= 8 < 9) and jordan_2+1 (|S'| <= 9 < 10)
    for d in range(5):
        for m1 in range(d + 1):
            for m2 in range(d + 1):
                for m3 in range(d + 1):
                    for mp in range(d + 1):
                        a1, b1 = max(0, 3 - m1), max(0, 2 - m1)
                        a2, b2 = max(0, 2 - m2), max(0, 3 - m2)
                        a3, b3 = max(0, 2 - m3), max(0, 2 - m3)
                        ap, bp = max(0, 1 - mp), max(0, 1 - mp)
                        if max(a1, b1, a2, b2, a3, b3, ap, bp) > 5 - d:
                            continue
                        off_G = (5 - d) ** 2 - (a1 * b1 + a2 * b2 + a3 * b3 + ap * bp)
                        if off_G < 0:
                            continue
                        on_G = min(6 * d - (2 * m1 + 4 * m2 + 2 * m3 + 2 * mp), 6 * d - (4 * m1 + 2 * m2 + 2 * m3 + 2 * mp))
                        if on_G >= 0:
                            assert off_G + on_G <= 8
        for w1 in range(2 * d + 1):
            for m2 in range(d + 1):
                for mp in range(d + 1):
                    a1, b1 = max(0, 5 - w1), max(0, 4 - w1)
                    a2, b2 = max(0, 2 - m2), max(0, 3 - m2)
                    ap, bp = max(0, 1 - mp), max(0, 1 - mp)
                    if max(a2, b2, ap, bp) > 5 - d or max(a1, b1) > 2 * (5 - d):
                        continue
                    off_G = (5 - d) ** 2 - (math.ceil(a1 * b1 / 2) + a2 * b2 + ap * bp)
                    if off_G < 0:
                        continue
                    on_G = min(6 * d - (math.ceil(4 * w1 / 2) + 4 * m2 + 2 * mp), 6 * d - (math.ceil(6 * w1 / 2) + 2 * m2 + 2 * mp))
                    if on_G >= 0:
                        assert off_G + on_G <= 9
    print("  3c) Clean-factor inequalities verified for all d in {0..4}: diag_3 (<=8<9) and jordan_2+1 (<=9<10)")


def main():
    t0 = time.monotonic()
    gf16 = GF2Ext(4, 0b10011)
    gf64 = GF2Ext(6, 0b1000011)
    part0(gf16)
    part1(gf16, gf64)
    part2(gf64)
    part3(gf64)
    elapsed = time.monotonic() - t0
    print(f"\nAll assertions passed. Total runtime: {elapsed:.3f} s")


if __name__ == "__main__":
    main()
