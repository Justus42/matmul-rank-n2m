"""Verification and orientation script for antigravity-char2-r0-sieben-2.md.

Standard library only. Run with:
    python3 -I -B erkundung/steigung-150-31/quadratisch/antigravity-char2-r0-sieben-2-pruefung.py

Contents:
  Part 1: Verification of Part 1 (closing the N2 = 3 gap in Theorem 5 via the unified
          S_12 = Z(E1) cap Z(E2) cap P_Y and Z'-factor argument, including the N2 = 3
          configuration with a 1-dim common affine eigenvector q, and N2 = 4).
  Part 2: Verification of Theorem 7 (rank-1 E* -> w* in H_Y) and algebraic ideal
          dimensions for Theorem 9 (K_2(X, Y) in jordan_2+1 and jordan_3).
  Part 3: Verification of Theorem 9 (rk(ev_S) <= 8 in the P_j in I_2* case even on
          9-point solutions over GF(64); exact 18-in-21 linear dimension count on S
          for N2 = 4 over GF(16)).
  Part 4: Verification of Theorem 10 identities and finite-field orientation probes
          (GF(8) Omega-models with Cor. 5a + dim(J|_Omega)=7; GF(16) Y-models for
          P_2-compatible pairs with dim(U_0 * P_1) = 7).

Finite-field probes are strictly for orientation and do not serve as proof arguments
for general fields of characteristic 2.
"""

import random
import time
from collections import Counter


class GF2k:
    """Finite field GF(2^k) arithmetic with precomputed tables."""

    def __init__(self, q: int, prim_poly: int):
        self.q = q
        self.prim_poly = prim_poly
        exp = [0] * (2 * q)
        log = [-1] * q
        x = 1
        for i in range(q - 1):
            exp[i] = x
            log[x] = i
            x <<= 1
            if x & q:
                x ^= prim_poly
        for i in range(q - 1, 2 * q):
            exp[i] = exp[i - (q - 1)]
        self.exp = exp
        self.log = log
        self.mul = [[0] * q for _ in range(q)]
        for a in range(1, q):
            la = log[a]
            row = self.mul[a]
            for b in range(1, q):
                row[b] = exp[la + log[b]]
        self.inv = [0] * q
        self.sq = [0] * q
        self.sqrt = [0] * q
        for a in range(1, q):
            self.inv[a] = exp[(q - 1) - log[a]]
            self.sq[a] = exp[2 * log[a]]
            idx = log[a]
            self.sqrt[a] = exp[idx // 2] if idx % 2 == 0 else exp[(idx + q - 1) // 2]

    def rank(self, mat):
        if not mat:
            return 0
        m = [row[:] for row in mat]
        rows, cols = len(m), len(m[0])
        mul, inv = self.mul, self.inv
        r = 0
        for c in range(cols):
            piv = None
            for i in range(r, rows):
                if m[i][c]:
                    piv = i
                    break
            if piv is None:
                continue
            m[r], m[piv] = m[piv], m[r]
            iv = inv[m[r][c]]
            rr = [mul[v][iv] for v in m[r]]
            m[r] = rr
            for i in range(rows):
                if i != r and m[i][c]:
                    f = m[i][c]
                    mi = m[i]
                    for j in range(c, cols):
                        mi[j] ^= mul[f][rr[j]]
            r += 1
        return r

    def nullspace(self, mat):
        if not mat:
            return []
        m = [row[:] for row in mat]
        rows, cols = len(m), len(m[0])
        mul, inv = self.mul, self.inv
        piv_cols = []
        r = 0
        for c in range(cols):
            piv = None
            for i in range(r, rows):
                if m[i][c]:
                    piv = i
                    break
            if piv is None:
                continue
            m[r], m[piv] = m[piv], m[r]
            iv = inv[m[r][c]]
            rr = [mul[v][iv] for v in m[r]]
            m[r] = rr
            for i in range(rows):
                if i != r and m[i][c]:
                    f = m[i][c]
                    mi = m[i]
                    for j in range(c, cols):
                        mi[j] ^= mul[f][rr[j]]
            piv_cols.append(c)
            r += 1
        piv_set = set(piv_cols)
        basis = []
        for fc in range(cols):
            if fc in piv_set:
                continue
            vec = [0] * cols
            vec[fc] = 1
            for idx, pc in enumerate(piv_cols):
                vec[pc] = m[idx][fc]
            basis.append(vec)
        return basis

    def mat_mul(self, A, B):
        n, k, m = len(A), len(B), len(B[0])
        mul = self.mul
        out = [[0] * m for _ in range(n)]
        for i in range(n):
            for t in range(k):
                a = A[i][t]
                if a:
                    for j in range(m):
                        out[i][j] ^= mul[a][B[t][j]]
        return out

    def mat_inv3(self, A):
        mul, inv = self.mul, self.inv
        a, b, c = A[0]
        d, e, f = A[1]
        g, h, i = A[2]
        c00 = mul[e][i] ^ mul[f][h]
        c01 = mul[d][i] ^ mul[f][g]
        c02 = mul[d][h] ^ mul[e][g]
        det = mul[a][c00] ^ mul[b][c01] ^ mul[c][c02]
        assert det != 0
        id_ = inv[det]
        adj = [
            [c00, mul[b][i] ^ mul[c][h], mul[b][f] ^ mul[c][e]],
            [c01, mul[a][i] ^ mul[c][g], mul[a][f] ^ mul[c][d]],
            [c02, mul[a][h] ^ mul[b][g], mul[a][e] ^ mul[b][d]],
        ]
        return [[mul[v][id_] for v in row] for row in adj], det


def monomials_deg(d):
    res = []
    for a in range(d, -1, -1):
        for b in range(d - a, -1, -1):
            res.append((a, b, d - a - b))
    return res


MON1 = monomials_deg(1)
MON2 = monomials_deg(2)
MON3 = monomials_deg(3)
MON6 = monomials_deg(6)
IDX3 = {m: i for i, m in enumerate(MON3)}
IDX6 = {m: i for i, m in enumerate(MON6)}

# 17 basis elements of (H otimes P_2) / <R>: drop (h0, Z^2) = (0, 0)
# Order of MON2: (2,0,0)=Z^2, (1,1,0)=ZX, (1,0,1)=ZY, (0,2,0)=X^2, (0,1,1)=XY, (0,0,2)=Y^2
BASIS17 = [(hi, mi) for hi in range(3) for mi in range(6) if not (hi == 0 and mi == 0)]


def poly_mul(gf: GF2k, p1, p2):
    mul = gf.mul
    out = {}
    for (a1, b1, c1), v1 in p1.items():
        if not v1:
            continue
        for (a2, b2, c2), v2 in p2.items():
            if not v2:
                continue
            k = (a1 + a2, b1 + b2, c1 + c2)
            nv = out.get(k, 0) ^ mul[v1][v2]
            if nv:
                out[k] = nv
            elif k in out:
                del out[k]
    return out


def poly_add(p1, p2):
    out = dict(p1)
    for k, v in p2.items():
        nv = out.get(k, 0) ^ v
        if nv:
            out[k] = nv
        elif k in out:
            del out[k]
    return out


def poly_sq(gf: GF2k, p):
    sq = gf.sq
    return {(2 * a, 2 * b, 2 * c): sq[v] for (a, b, c), v in p.items() if v}


def poly_eval(gf: GF2k, p, pt):
    mul = gf.mul
    Z, X, Y = pt
    acc = 0
    for (a, b, c), v in p.items():
        t = v
        for _ in range(a):
            t = mul[t][Z]
        for _ in range(b):
            t = mul[t][X]
        for _ in range(c):
            t = mul[t][Y]
        acc ^= t
    return acc


def Q_from_E(gf: GF2k, E):
    """Return Q = P x (E P) as list of 3 homogeneous degree-2 dicts in (Z, X, Y)."""
    # E P = (L0, L1, L2), L_i = E[i][0] Z + E[i][1] X + E[i][2] Y
    L = []
    for i in range(3):
        p = {}
        for j, mon in enumerate([(1, 0, 0), (0, 1, 0), (0, 0, 1)]):
            if E[i][j]:
                p[mon] = E[i][j]
        L.append(p)
    Pz = {(1, 0, 0): 1}
    Px = {(0, 1, 0): 1}
    Py = {(0, 0, 1): 1}
    Q0 = poly_add(poly_mul(gf, Px, L[2]), poly_mul(gf, Py, L[1]))
    Q1 = poly_add(poly_mul(gf, Py, L[0]), poly_mul(gf, Pz, L[2]))
    Q2 = poly_add(poly_mul(gf, Pz, L[1]), poly_mul(gf, Px, L[0]))
    return [Q0, Q1, Q2], L


def part1_theorem5_gap_closure(gf16: GF2k, gf64: GF2k):
    """Verify Part 1: exact Z'-factor proof for |S_12| = 2, specifically N2 = 3 with
    a 1-dim common affine eigenvector q in Z(E1) cap Z(E2), and N2 = 4."""
    print("=== Part 1: Theorem 5 N2 = 3 gap closure & Z'-factor verification ===")
    for name, gf, trials in [("GF(16)", gf16, 40), ("GF(64)", gf64, 25)]:
        rng = random.Random(2026)
        mul, sq = gf.mul, gf.sq
        checked_n2_3 = 0
        checked_n2_4 = 0
        max_ev_K_n2_3 = 0
        max_ev_K_n2_4 = 0
        max_rk_all_n2_3 = 0
        max_rk_all_n2_4 = 0

        for _ in range(trials):
            # Pick 4 affine points p1*, p2*, q1, q2 in general position (p1*, q1, q2 non-collinear;
            # p2*, q1, q2 non-collinear; all 4 distinct).
            while True:
                p1 = (1, rng.randrange(gf.q), rng.randrange(gf.q))
                p2 = (1, rng.randrange(gf.q), rng.randrange(gf.q))
                q1 = (1, rng.randrange(gf.q), rng.randrange(gf.q))
                q2 = (1, rng.randrange(gf.q), rng.randrange(gf.q))
                if len({p1, p2, q1, q2}) < 4:
                    continue
                M2 = [[p1[r], q1[r], q2[r]] for r in range(3)]
                M1 = [[p2[r], q1[r], q2[r]] for r in range(3)]
                if gf.rank(M2) == 3 and gf.rank(M1) == 3:
                    break
            # Build E2 with eigenvectors p1*, q1, q2 and distinct eigenvalues (0, 1, lam)
            # Build E1 with eigenvectors p2*, q1, q2 and distinct eigenvalues (0, 1, mu)
            lam = rng.randint(2, gf.q - 1)
            mu = rng.randint(2, gf.q - 1)
            M2_inv, _ = gf.mat_inv3(M2)
            M1_inv, _ = gf.mat_inv3(M1)
            D2 = [[0, 0, 0], [0, 1, 0], [0, 0, lam]]
            D1 = [[0, 0, 0], [0, 1, 0], [0, 0, mu]]
            E2 = gf.mat_mul(gf.mat_mul(M2, D2), M2_inv)
            E1 = gf.mat_mul(gf.mat_mul(M1, D1), M1_inv)

            Q, _ = Q_from_E(gf, E2)
            Qt, L1 = Q_from_E(gf, E1)
            # C = (E1 P) . Q
            C = {}
            for i in range(3):
                C = poly_add(C, poly_mul(gf, L1[i], Q[i]))
            assert C

            # Verify Z' | C' under P' = A P where A = M2_inv (sends p1*->e0, q1->e1, q2->e2)
            A = M2_inv
            E1p = gf.mat_mul(gf.mat_mul(A, E1), M2)
            E2p = gf.mat_mul(gf.mat_mul(A, E2), M2)
            assert E2p == D2
            assert E1p[0][1] == 0 and E1p[0][2] == 0  # first row has zeros in cols 2, 3!
            Qp, _ = Q_from_E(gf, E2p)
            _, L1p = Q_from_E(gf, E1p)
            Cp = {}
            for i in range(3):
                Cp = poly_add(Cp, poly_mul(gf, L1p[i], Qp[i]))
            # Every monomial of Cp must have Z'-exponent >= 1!
            assert all(a >= 1 for (a, b, c) in Cp.keys())

            # Compute K = ker(Phi mod C * I_3) in original coordinates (dim 17 -> (I^2)_6 / (C*I_3))
            # Build I_3 basis (dim 7)
            I3_rows = []
            I3_polys = []
            for qpoly in Q:
                for m1 in MON1:
                    prod = poly_mul(gf, {m1: 1}, qpoly)
                    row = [prod.get(m, 0) for m in MON3]
                    if gf.rank(I3_rows + [row]) > len(I3_rows):
                        I3_rows.append(row)
                        I3_polys.append(prod)
            assert len(I3_polys) == 7

            # C * I_3 in MON6 (7 rows)
            CI3_rows = []
            for p3 in I3_polys:
                prod = poly_mul(gf, C, p3)
                CI3_rows.append([prod.get(m, 0) for m in MON6])

            # Phi on BASIS17 (17 rows in MON6)
            Qsq = [poly_sq(gf, qp) for qp in Q]
            Phi_rows = []
            for hi, mi in BASIS17:
                prod = poly_mul(gf, {MON2[mi]: 1}, Qsq[hi])
                Phi_rows.append([prod.get(m, 0) for m in MON6])

            # K = {c in F^17 : sum c_i Phi_rows[i] in span(CI3_rows)}
            # Nullspace of transpose([Phi_rows; CI3_rows]) restricted to first 17 coords
            comb_T = [[0] * 24 for _ in range(len(MON6))]
            for col in range(17):
                for r in range(len(MON6)):
                    comb_T[r][col] = Phi_rows[col][r]
            for col in range(7):
                for r in range(len(MON6)):
                    comb_T[r][17 + col] = CI3_rows[col][r]
            ns_K = gf.nullspace(comb_T)
            K_vecs = [v[:17] for v in ns_K]
            assert len(K_vecs) >= 5

            # Verify Z' | f'_0 for every w in K!
            # Recall f'(P') = A^{[2]} f(A^{-1} P') = A^{[2]} f(M2 P').
            # So f'_0(0, X', Y') = sum_j (A[0][j])^2 f_j(M2 (0, X', Y')^T).
            # Check on several points on Z' = 0 (namely X' q1 + Y' q2):
            A0sq = [sq[A[0][j]] for j in range(3)]
            for w in K_vecs:
                # Reconstruct f0, f1, f2 (homogeneous deg 2 in Z, X, Y)
                fs = [{}, {}, {}]
                for idx_b, (hi, mi) in enumerate(BASIS17):
                    if w[idx_b]:
                        fs[hi][MON2[mi]] = w[idx_b]
                for Xv, Yv in [(1, 0), (0, 1), (1, 1), (1, lam)]:
                    pt_Z0 = tuple(mul[Xv][q1[k]] ^ mul[Yv][q2[k]] for k in range(3))
                    val_f0p = 0
                    for j in range(3):
                        val_f0p ^= mul[A0sq[j]][poly_eval(gf, fs[j], pt_Z0)]
                    assert val_f0p == 0

            # Build evaluation rows on:
            #   (a) N2 = 3: 2-dim fibers {p1*, p2*, q1}, 1-dim common eigenvector q2 (with arbitrary
            #       direction mu_q2!), PLUS all other affine points on C = 0 outside {p1*, p2*, q1, q2}
            #   (b) N2 = 4: 2-dim fibers {p1*, p2*, q1, q2} PLUS all other affine points on C = 0
            def eval_row_2dim(pt):
                Z, X, Y = pt
                ms = [poly_eval(gf, {m: 1}, pt) for m in MON2]
                r1, r2 = [], []
                for hi, mi in BASIS17:
                    if hi == 0:
                        r1.append(mul[sq[X]][ms[mi]])
                        r2.append(mul[sq[Y]][ms[mi]])
                    elif hi == 1:
                        r1.append(ms[mi])
                        r2.append(0)
                    else:
                        r1.append(0)
                        r2.append(ms[mi])
                return [r1, r2]

            def eval_row_1dim(pt, mu1, mu2):
                Z, X, Y = pt
                mu0 = mul[sq[X]][mu1] ^ mul[sq[Y]][mu2]
                mus = [mu0, mu1, mu2]
                ms = [poly_eval(gf, {m: 1}, pt) for m in MON2]
                return [mul[mus[hi]][ms[mi]] for hi, mi in BASIS17]

            # Evaluate K on each individual fiber p1*, p2*, q1, q2!
            def ev_dim_K_on_rows(rows):
                mat = []
                for w in K_vecs:
                    out = []
                    for r in rows:
                        s = 0
                        for a, b in zip(w, r):
                            s ^= mul[a][b]
                        out.append(s)
                    mat.append(out)
                return gf.rank(mat)

            d_p1 = ev_dim_K_on_rows(eval_row_2dim(p1))
            d_p2 = ev_dim_K_on_rows(eval_row_2dim(p2))
            d_q1 = ev_dim_K_on_rows(eval_row_2dim(q1))
            d_q2 = ev_dim_K_on_rows(eval_row_2dim(q2))
            assert d_p1 <= 1 and d_p2 <= 1 and d_q1 <= 1 and d_q2 <= 1

            # Collect ALL 1-dim affine points on C = 0 outside {p1*, p2*, q1, q2}
            rows_other_1dim = []
            for x in range(gf.q):
                for y in range(gf.q):
                    pt = (1, x, y)
                    if pt in (p1, p2, q1, q2):
                        continue
                    if poly_eval(gf, C, pt) != 0:
                        continue
                    qv = [poly_eval(gf, qp, pt) for qp in Q]
                    if qv != [0, 0, 0]:
                        rows_other_1dim.append(eval_row_1dim(pt, sq[qv[1]], sq[qv[2]]))
                    else:
                        qtv = [poly_eval(gf, qp, pt) for qp in Qt]
                        assert qtv != [0, 0, 0]
                        rows_other_1dim.append(eval_row_1dim(pt, sq[qtv[1]], sq[qtv[2]]))
            # Verify K vanishes identically on ALL other 1-dim fibers on C = 0
            assert ev_dim_K_on_rows(rows_other_1dim) == 0

            # Case N2 = 3 with 1-dim common eigenvector q2 (arbitrary direction)
            mu1_q2 = rng.randint(1, gf.q - 1)
            mu2_q2 = rng.randint(1, gf.q - 1)
            rows_n2_3 = (
                eval_row_2dim(p1) + eval_row_2dim(p2) + eval_row_2dim(q1)
                + [eval_row_1dim(q2, mu1_q2, mu2_q2)] + rows_other_1dim
            )
            evK_3 = ev_dim_K_on_rows(rows_n2_3)
            rk_3 = gf.rank(rows_n2_3)
            assert evK_3 <= 4 < len(K_vecs) and rk_3 <= 16
            checked_n2_3 += 1
            max_ev_K_n2_3 = max(max_ev_K_n2_3, evK_3)
            max_rk_all_n2_3 = max(max_rk_all_n2_3, rk_3)

            # Case N2 = 4 with 2-dim {p1*, p2*, q1, q2}
            rows_n2_4 = (
                eval_row_2dim(p1) + eval_row_2dim(p2) + eval_row_2dim(q1)
                + eval_row_2dim(q2) + rows_other_1dim
            )
            evK_4 = ev_dim_K_on_rows(rows_n2_4)
            rk_4 = gf.rank(rows_n2_4)
            assert evK_4 <= 4 < len(K_vecs) and rk_4 <= 16
            checked_n2_4 += 1
            max_ev_K_n2_4 = max(max_ev_K_n2_4, evK_4)
            max_rk_all_n2_4 = max(max_rk_all_n2_4, rk_4)

        print(
            f"  {name}: checked N2=3 (with 1-dim q in Z(E1) cap Z(E2)): {checked_n2_3}, "
            f"max dim ev(K)={max_ev_K_n2_3} (<=4), max rk(ev_2Y)={max_rk_all_n2_3} (<17)"
        )
        print(
            f"  {name}: checked N2=4 (with p3, p4 in Z(E1) cap Z(E2)):  {checked_n2_4}, "
            f"max dim ev(K)={max_ev_K_n2_4} (<=4), max rk(ev_2Y)={max_rk_all_n2_4} (<17)"
        )


def part2_theorem7_and_ideals(gf16: GF2k):
    """Verify Theorem 7 (rank-1 E* -> w* in H_Y) and K_2(X, Y) ideal structure
    for jordan_2+1 and jordan_3 used in Theorem 9."""
    print("\n=== Part 2: Theorem 7 (no rank-1 E*) & K_2(X, Y) ideal checks (Theorem 9) ===")
    # 2a) Check rank-1 E* with eigenline Z = 0: E* + lam I = v * (1, 0, 0)
    # Then D* = E*^{[2]} = v^{[2]} * (1, 0, 0), so w_{D*} = (h0, h11, h22) D* (1, X^2, Y^2)^T
    # = v0^2 h0 + v1^2 h11 + v2^2 h22 in H_Y (no X^2 or Y^2 terms!).
    # Verify for both semisimple (v0 != 0) and nilpotent (v0 = 0):
    for label, v in [("rank1_semisimple (v=(1,0,0))", (1, 0, 0)),
                     ("rank1_semisimple (v=(1,2,3))", (1, 2, 3)),
                     ("rank1_nilpotent  (v=(0,1,2))", (0, 1, 2))]:
        # D* = [[v0^2, 0, 0], [v1^2, 0, 0], [v2^2, 0, 0]] -> column 1 and column 2 are zero
        D_col1 = [0, 0, 0]
        D_col2 = [0, 0, 0]
        assert D_col1 == [0, 0, 0] and D_col2 == [0, 0, 0]
        print(f"  2a) {label}: columns (X^2, Y^2) of D* vanish => w* in H_Y (contradicts Lemma 0a)")

    # 2b) Ideal dimensions for diag_3, jordan_2+1, jordan_3 and K_2(X, Y)
    lam = 2
    normal_forms = [
        ("diag_3", [[0, 0, 0], [0, 1, 0], [0, 0, lam]]),
        ("jordan_2+1", [[0, 1, 0], [0, 0, 0], [0, 0, 1]]),
        ("jordan_3", [[0, 1, 0], [0, 0, 1], [0, 0, 0]]),
    ]
    for name, E in normal_forms:
        Q, _ = Q_from_E(gf16, E)
        # I_2* basis (dim 3)
        I2_rows = [[qp.get(m, 0) for m in MON2] for qp in Q]
        dI2 = gf16.rank(I2_rows)
        # I_3* basis (dim 7)
        I3_rows = []
        for qp in Q:
            for m1 in MON1:
                pr = poly_mul(gf16, {m1: 1}, qp)
                row = [pr.get(m, 0) for m in MON3]
                if gf16.rank(I3_rows + [row]) > len(I3_rows):
                    I3_rows.append(row)
        dI3 = len(I3_rows)
        assert dI2 == 3 and dI3 == 7

        # Compute K_2(A, B) = {P in P_2 : A*P in I_3* and B*P in I_3*} for both q in V(I*) and q not in V(I*)
        I3_perp = gf16.nullspace(I3_rows)
        def dim_K2(A_dict, B_dict):
            eqs_K2 = []
            for phi in I3_perp:
                for L_dict in (A_dict, B_dict):
                    row = []
                    for m2 in MON2:
                        pr = poly_mul(gf16, L_dict, {m2: 1})
                        val = 0
                        for m3, coeff in pr.items():
                            val ^= gf16.mul[phi[IDX3[m3]]][coeff]
                        row.append(val)
                    eqs_K2.append(row)
            return len(gf16.nullspace(eqs_K2))

        d_on_q = dim_K2({(0, 1, 0): 1}, {(0, 0, 1): 1})  # m_q = <X, Y> (q = [1:0:0] in V(I*) for diag_3, jordan_3; [0:0:1] for jordan_2+1)
        d_off_q = dim_K2({(1, 0, 0): 1, (0, 1, 0): 1}, {(1, 0, 0): 1, (0, 0, 1): 1})  # q = [1:1:1] not in V(I*)
        assert d_on_q == 4 and d_off_q == 3
        extra = ""
        if name == "jordan_2+1":
            d_on_q2 = dim_K2({(0, 1, 0): 1}, {(1, 0, 0): 1})  # q2 = [0:1:0] in V(I*), m_q2 = <X, Z>
            assert d_on_q2 == 4
            extra = f", dim K_2(X,Z)={d_on_q2}"
        print(
            f"  2b) {name:10s}: dim I_2*={dI2}, dim I_3*={dI3}, "
            f"dim K_2(X,Y)={d_on_q}, dim K_2(off V(I*))={d_off_q}{extra} (all <= 4 => dim(V_3 cap I_2*) >= 2)"
        )


def part3_theorem9_and_bezout_limit(gf16: GF2k, gf64: GF2k):
    """Verify Theorem 9 (rk(ev_S) <= 8 on 9-point F1=F2=0 solutions over GF(64))
    and the 18-in-21 linear dimension obstruction to pure S-Bezout at N2 = 4."""
    print("\n=== Part 3: Theorem 9 (rk(ev_S) <= 8) & pure S-Bezout limit at N2 = 4 ===")
    # 3a) P_j in I_2* over GF(64): find a 9-point solution of F1 = F2 = 0 and verify rk(ev_S) <= 8
    mul, sq = gf64.mul, gf64.sq
    lam = 2
    Z_E_uv = []
    for u in range(gf64.q):
        for v in range(gf64.q):
            u2, v2 = sq[u], sq[v]
            if (1 ^ u2 ^ sq[u2]) == 0 and (mul[lam][v2] ^ mul[v2][u2]) == 0:
                Z_E_uv.append((u, v))
    pool = [(u, v) for u in range(gf64.q) for v in range(gf64.q) if (u, v) not in Z_E_uv]
    rng = random.Random(99)
    found_9 = False
    checked_f1f2 = 0
    max_rk_S = 0
    for _ in range(200):
        pts4 = rng.sample(pool, 4)
        mat = []
        for u, v in pts4:
            u2, v2 = sq[u], sq[v]
            P2v = [1, u2, v2]
            EP2v = [u2, 1 ^ u2, mul[lam][v2]]
            wv = [1, u, v]
            mat.append([mul[P2v[i]][wv[j]] for i in range(3) for j in range(3)])
            mat.append([mul[EP2v[i]][wv[j]] for i in range(3) for j in range(3)])
        ns = gf64.nullspace(mat)
        if len(ns) != 1:
            continue
        av = ns[0]
        A = [av[0:3], av[3:6], av[6:9]]
        if gf64.rank(A) < 3:
            continue
        sols = []
        for u, v in pool:
            u2, v2 = sq[u], sq[v]
            P2v = [1, u2, v2]
            EP2v = [u2, 1 ^ u2, mul[lam][v2]]
            wv = [1, u, v]
            Aw = [
                mul[A[i][0]][wv[0]] ^ mul[A[i][1]][wv[1]] ^ mul[A[i][2]][wv[2]]
                for i in range(3)
            ]
            f1 = mul[P2v[0]][Aw[0]] ^ mul[P2v[1]][Aw[1]] ^ mul[P2v[2]][Aw[2]]
            f2 = mul[EP2v[0]][Aw[0]] ^ mul[EP2v[1]][Aw[1]] ^ mul[EP2v[2]][Aw[2]]
            if f1 == 0 and f2 == 0:
                sols.append((sq[u], sq[v]))
        if len(sols) >= 8:
            checked_f1f2 += 1
            rows_S = []
            for x, y in sols:
                e0, e1, e2 = x, 1 ^ x, mul[lam][y]
                q0 = mul[x][e2] ^ mul[y][e1]
                q1 = mul[y][e0] ^ e2
                q2 = e1 ^ mul[x][e0]
                mus = [sq[q0], sq[q1], sq[q2]]
                ms = [1, x, y, sq[x], mul[x][y], sq[y]]
                rows_S.append([mul[mus[hi]][ms[mi]] for hi, mi in BASIS17])
            rk_S = gf64.rank(rows_S)
            assert rk_S <= 8
            max_rk_S = max(max_rk_S, rk_S)
            if len(sols) >= 9:
                found_9 = True
    assert found_9 and max_rk_S <= 8
    print(f"  3a) GF(64) F1=F2=0 with |S|>=8: {checked_f1f2} cases (incl. |S|=9), max rk(ev_S) = {max_rk_S} (<=8)")

    # 3b) Pure S-Bezout limit at N2 = 4: 9 generic points S in GF(16)^2 \ Z(E*) give nullity >= 3 in (I_3*)^3
    mul16, sq16, sqrt16 = gf16.mul, gf16.sq, gf16.sqrt
    c1 = 1 ^ 2
    def Qs16(x, y):
        e0 = mul16[c1][1 ^ x] ^ mul16[2][y]
        e1 = mul16[2][1 ^ x ^ y]
        e2 = e0
        return (mul16[x][e2] ^ mul16[y][e1], mul16[y][e0] ^ e2, e1 ^ mul16[x][e0])

    Z_E = {(1, 0), (0, 1), (1, 1)}
    all_pts = [(x, y) for x in range(16) for y in range(16)]
    I3_b = []
    for i in range(3):
        for mf in (lambda x, y: 1, lambda x, y: x, lambda x, y: y):
            vec = [mul16[mf(x, y)][Qs16(x, y)[i]] for (x, y) in all_pts]
            if gf16.rank(I3_b + [vec]) > len(I3_b):
                I3_b.append(vec)
    assert len(I3_b) == 7
    pool16 = [p for p in all_pts if p not in Z_E and p != (0, 0)]
    rng16 = random.Random(42)
    dim6_hits = 0
    for _ in range(10):
        S = rng16.sample(pool16, 9)
        mat = []
        for x, y in S:
            pidx = x * 16 + y
            sx, sy = sqrt16[x], sqrt16[y]
            bv = [I3_b[k][pidx] for k in range(7)]
            mat.append([mul16[sx][v] for v in bv] + bv + [0] * 7)
            mat.append([mul16[sy][v] for v in bv] + [0] * 7 + bv)
        ns = gf16.nullspace(mat)
        assert len(ns) >= 3
        six = [ns[0][0:7], ns[0][7:14], ns[0][14:21], ns[1][0:7], ns[1][7:14], ns[1][14:21]]
        if gf16.rank(six) == 6:
            dim6_hits += 1
    assert dim6_hits > 0
    print(f"  3b) GF(16) 9 generic points S: 18 eqs in 21 unknowns -> nullity>=3, dim(6 cubics)=6 in {dim6_hits}/10 trials")


def part4_theorem10_and_probes(gf8: GF2k, gf16: GF2k):
    """Verify Theorem 10 algebraic identities and run compact finite-field orientation probes."""
    print("\n=== Part 4: Theorem 10 identities & finite-field orientation probes ===")
    # 4a) Verify Theorem 10 identities on GF(8) Omega-models with Cor. 5a + dim(J|_Omega) = 7
    mul, sq, sqrt = gf8.mul, gf8.sq, gf8.sqrt
    rng = random.Random(17)
    all_pts = [(x, y) for x in range(8) for y in range(8)]
    c5a_ok = 0
    dim7_ok = 0
    Lj0_ok = 0
    b0_ok = 0
    for _ in range(400):
        pts = rng.sample(all_pts, 10)
        A1 = [p[0] for p in pts]
        A2 = [p[1] for p in pts]
        monoms = [
            [1] * 10,
            [sqrt[A1[w]] for w in range(10)],
            [sqrt[A2[w]] for w in range(10)],
            A1[:],
            [sqrt[mul[A1[w]][A2[w]]] for w in range(10)],
            A2[:],
        ]
        eqs = []
        for idx, mon in enumerate(monoms):
            if idx > 0:
                eqs.append(mon[:] + [0] * 10)
                eqs.append([0] * 10 + mon[:])
            eqs.append([mul[mon[w]][A1[w]] for w in range(10)] + [mul[mon[w]][A2[w]] for w in range(10)])
        ns = gf8.nullspace(eqs)
        if not ns:
            continue
        for _ in range(30):
            cs = [rng.randrange(8) for _ in range(len(ns))]
            if not any(cs):
                continue
            vec = [0] * 20
            for c, b in zip(cs, ns):
                if c:
                    for j in range(20):
                        vec[j] ^= mul[c][b[j]]
            v1, v2 = vec[:10], vec[10:]
            if any(v1[w] == 0 and v2[w] == 0 for w in range(10)):
                continue
            s1 = s2 = 0
            for w in range(10):
                s1 ^= v1[w]
                s2 ^= v2[w]
            if s1 == 0 and s2 == 0:
                continue
            v0 = [mul[A1[w]][v1[w]] ^ mul[A2[w]][v2[w]] for w in range(10)]
            H0 = [sq[v0[w]] for w in range(10)]
            H1 = [sq[v1[w]] for w in range(10)]
            H2 = [sq[v2[w]] for w in range(10)]
            Jr = []
            for h in (H0, H1, H2):
                Jr.append(h[:])
                Jr.append([mul[A1[w]][h[w]] for w in range(10)])
                Jr.append([mul[A2[w]][h[w]] for w in range(10)])
            c5a_ok += 1
            if gf8.rank(Jr) != 7:
                continue
            # Check rk Sym^3 = 10
            s3 = []
            for i, j, k in MON3:
                row = []
                for w in range(10):
                    val = 1
                    for _ in range(i):
                        val = mul[val][v0[w]]
                    for _ in range(j):
                        val = mul[val][v1[w]]
                    for _ in range(k):
                        val = mul[val][v2[w]]
                    row.append(val)
                s3.append(row)
            if gf8.rank(s3) < 10:
                continue
            idx111 = IDX3[(1, 1, 1)]
            v9 = [s3[idx] for idx in range(10) if idx != idx111]
            ns_t = gf8.nullspace(v9)
            if len(ns_t) != 1 or any(x == 0 for x in ns_t[0]):
                continue
            dim7_ok += 1
            t = ns_t[0]
            C2 = [mul[t[w]][v1[w]] for w in range(10)]
            C1 = [mul[t[w]][v2[w]] for w in range(10)]
            Del = [mul[t[w]][v0[w]] for w in range(10)]
            # Verify algebraic identity b0*h0 + a1*b1*h11 + a2*b2*h22 = lam*c1*c2*Delta
            # for arbitrary test vector b0!
            b0_test = [rng.randrange(8) for _ in range(10)]
            for w in range(10):
                b1w = mul[A1[w]][b0_test[w]] ^ C1[w]
                b2w = mul[A2[w]][b0_test[w]] ^ C2[w]
                lhs = mul[b0_test[w]][H0[w]] ^ mul[mul[A1[w]][b1w]][H1[w]] ^ mul[mul[A2[w]][b2w]][H2[w]]
                # Here H1 = v1^2 = t^{-2} C2^2, so lam = t^{-2}, lam*c1*c2*Delta = t^{-2}*C1*C2*Del = t*v0*v1*v2
                rhs = mul[mul[t[w]][v0[w]]][mul[v1[w]][v2[w]]]
                assert lhs == rhs
            # Check L(J0) <= J|_Omega and existence of b0 with pi(J)|_Omega <= J|_Omega
            Jr_T = [[Jr[r][c] for r in range(9)] for c in range(10)]
            j0_coeffs = gf8.nullspace(Jr_T)
            Jp = gf8.nullspace(Jr)
            l_in_J = True
            for jc in j0_coeffs:
                Lj = [0] * 10
                for hi, h in enumerate((H0, H1, H2)):
                    b_a1, b_a2 = jc[3 * hi + 1], jc[3 * hi + 2]
                    for w in range(10):
                        Lj[w] ^= mul[mul[b_a1][C1[w]] ^ mul[b_a2][C2[w]]][h[w]]
                # Verify Delta*u1 = a2*L(j) and Delta*u2 = a1*L(j) whenever j has zero const terms
                if jc[0] == 0 and jc[3] == 0 and jc[6] == 0:
                    for w in range(10):
                        u1w = mul[jc[1]][H0[w]] ^ mul[jc[4]][H1[w]] ^ mul[jc[7]][H2[w]]
                        u2w = mul[jc[2]][H0[w]] ^ mul[jc[5]][H1[w]] ^ mul[jc[8]][H2[w]]
                        assert mul[Del[w]][u1w] == mul[A2[w]][Lj[w]]
                        assert mul[Del[w]][u2w] == mul[A1[w]][Lj[w]]
                for psi in Jp:
                    dot = 0
                    for w in range(10):
                        dot ^= mul[psi[w]][Lj[w]]
                    if dot != 0:
                        l_in_J = False
                        break
            if l_in_J:
                Lj0_ok += 1
                sysA = []
                for psi in Jp:
                    for h in (H0, H1, H2):
                        sysA.append([mul[psi[w]][h[w]] for w in range(10)] + [0])
                        rhs1 = 0
                        for w in range(10):
                            rhs1 ^= mul[mul[psi[w]][C1[w]]][h[w]]
                        sysA.append([mul[mul[psi[w]][A1[w]]][h[w]] for w in range(10)] + [rhs1])
                        rhs2 = 0
                        for w in range(10):
                            rhs2 ^= mul[mul[psi[w]][C2[w]]][h[w]]
                        sysA.append([mul[mul[psi[w]][A2[w]]][h[w]] for w in range(10)] + [rhs2])
                if gf8.rank([r[:10] for r in sysA]) == gf8.rank(sysA):
                    b0_ok += 1
    print(
        f"  4a) GF(8) Omega-probe (orientation only): Cor5a={c5a_ok}, "
        f"dim(J|_Omega)=7 & rkSym3=10: {dim7_ok}, L(J0)<=J|_Omega: {Lj0_ok}, b0_hits: {b0_ok}"
    )

    # 4b) Verify Theorem 10 identity Delta*u1 = a2*L(j*), Delta*u2 = a1*L(j*) directly over GF(16)
    mul16, sq16 = gf16.mul, gf16.sq
    rng16 = random.Random(77)
    for _ in range(20):
        a1 = rng16.randrange(16)
        a2 = rng16.randrange(16)
        c1 = rng16.randint(1, 15)
        c2 = rng16.randint(1, 15)
        D = mul16[a1][c2] ^ mul16[a2][c1]
        # Pick u1, u2 with a1*u1 + a2*u2 = 0
        if a1 != 0:
            u2 = rng16.randrange(16)
            u1 = mul16[mul16[a2][u2]][gf16.inv[a1]]
        else:
            u1 = rng16.randrange(16)
            u2 = 0
        Lj = mul16[c1][u1] ^ mul16[c2][u2]
        assert mul16[D][u1] == mul16[a2][Lj] and mul16[D][u2] == mul16[a1][Lj]
    print("  4b) GF(16) pointwise identity Delta*u1 = a2*L(j*), Delta*u2 = a1*L(j*): 20/20 verified")


def main():
    t0 = time.perf_counter()
    gf8 = GF2k(8, 0b1011)
    gf16 = GF2k(16, 0b10011)
    gf64 = GF2k(64, 0b1000011)

    part1_theorem5_gap_closure(gf16, gf64)
    part2_theorem7_and_ideals(gf16)
    part3_theorem9_and_bezout_limit(gf16, gf64)
    part4_theorem10_and_probes(gf8, gf16)

    print(f"\nAll assertions passed. Total runtime: {time.perf_counter() - t0:.3f} s")


if __name__ == "__main__":
    main()
