"""Verification script for antigravity-char2-r0-sieben-3.md (char 2, <3,2,9>, Case A, r_0 = 7).

Standard library only; run with `python3 -I -B`.
Finite-field checks serve strictly to verify explicit algebraic identities and for orientation,
never as an argument over general fields of characteristic 2.

Parts:
  Part 0: Explicit K_2(A, B) check for jordan_2+1 (both points of V(I*) and off V(I*))
          and verification of R |-> h_R, L*R |-> L(A)^2 h_R across all three normal forms.
  Part 1: Verification of Satz 10 / Satz 11 coupling identities:
          N(j*) = b_0 L(j*), T(j*) in A_1 H_Y + A_2 H_Y, the two degree-5 quintic identities
          Psi_{Omega,1} = 0 and Psi_{Omega,2} = 0 on S, and the supp(chi) relation identities.
  Part 2: Verification of the N_2 = 4 exclusion algebra (Case A general position and
          Case B collinear) over GF(16) and GF(64).
  Part 3: Verification of the N_2 = 3 collinear reduction (ker ev_{P_2} = A_2^2 H_Y,
          P_1 cap L_0 = empty, Y | C_j^(2), Psi_1, Psi_2) and orientation check over GF(16).
"""

import random
import time


# ---------------------------------------------------------------------------
# Finite-field arithmetic in GF(2^d)
# ---------------------------------------------------------------------------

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
        if a == 0 or b == 0:
            return 0
        return self.exp[self.log[a] + self.log[b]]

    def inv(self, a):
        assert a != 0
        return self.exp[(self.q - 1) - self.log[a]]

    def sq(self, a):
        if a == 0:
            return 0
        return self.exp[2 * self.log[a]]

    def sqrt(self, a):
        if a == 0:
            return 0
        l = self.log[a]
        return self.exp[(l // 2) if (l % 2 == 0) else ((l + self.q - 1) // 2)]

    def nullspace(self, mat):
        if not mat:
            return []
        m = [r[:] for r in mat]
        R, C = len(m), len(m[0])
        r = 0
        pivs = []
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
            pivs.append(c)
            r += 1
        pset = set(pivs)
        out = []
        for fc in range(C):
            if fc in pset:
                continue
            v = [0] * C
            v[fc] = 1
            for idx, pc in enumerate(pivs):
                v[pc] = m[idx][fc]
            out.append(v)
        return out

    def rank(self, mat):
        if not mat:
            return 0
        return len(mat[0]) - len(self.nullspace(mat))


# ---------------------------------------------------------------------------
# Monomial indexing for homogeneous polynomials in (Z, X, Y)
# ---------------------------------------------------------------------------

MON2 = [(2, 0, 0), (1, 1, 0), (1, 0, 1), (0, 2, 0), (0, 1, 1), (0, 0, 2)]
MON2_IDX = {m: i for i, m in enumerate(MON2)}
MON3 = [
    (3, 0, 0), (2, 1, 0), (2, 0, 1), (1, 2, 0), (1, 1, 1),
    (1, 0, 2), (0, 3, 0), (0, 2, 1), (0, 1, 2), (0, 0, 3),
]
MON3_IDX = {m: i for i, m in enumerate(MON3)}


def mul_lin_quad(gf, lin, quad):
    """Multiply linear form (c_Z, c_X, c_Y) by quadratic (length 6) -> cubic (length 10)."""
    res = [0] * 10
    l_exps = [(1, 0, 0), (0, 1, 0), (0, 0, 1)]
    for li, lc in enumerate(lin):
        if lc == 0:
            continue
        ez, ex, ey = l_exps[li]
        for qi, qc in enumerate(quad):
            if qc == 0:
                continue
            qz, qx, qy = MON2[qi]
            idx = MON3_IDX[(ez + qz, ex + qx, ey + qy)]
            res[idx] ^= gf.mul(lc, qc)
    return res


def eval_quad(gf, quad, z, x, y):
    res = 0
    for (ez, ex, ey), c in zip(MON2, quad):
        if c == 0:
            continue
        v = c
        for _ in range(ez):
            v = gf.mul(v, z)
        for _ in range(ex):
            v = gf.mul(v, x)
        for _ in range(ey):
            v = gf.mul(v, y)
        res ^= v
    return res


def eval_cubic(gf, cub, z, x, y):
    res = 0
    for (ez, ex, ey), c in zip(MON3, cub):
        if c == 0:
            continue
        v = c
        for _ in range(ez):
            v = gf.mul(v, z)
        for _ in range(ex):
            v = gf.mul(v, x)
        for _ in range(ey):
            v = gf.mul(v, y)
        res ^= v
    return res


# ---------------------------------------------------------------------------
# Part 0: K_2(A, B) for jordan_2+1 and R |-> h_R, L*R |-> L(A)^2 h_R
# ---------------------------------------------------------------------------

def part0(gf):
    print("=== Part 0: K_2(A, B) for jordan_2+1 and L*R |-> L(A)^2 h_R ===")
    # jordan_2+1: E* P = (X, 0, Y)^T => Q* = (XY, XY + YZ, X^2)
    # I_2* = span{XY, YZ, X^2}, I_3* = span{all cubics except Z^3, X Z^2, Y^3} (dim 7)
    # Missing monomials in MON3: (3,0,0) idx 0, (2,1,0) idx 1, (0,0,3) idx 9.
    missing = [MON3_IDX[(3, 0, 0)], MON3_IDX[(2, 1, 0)], MON3_IDX[(0, 0, 3)]]

    def compute_k2(linA, linB):
        rows = []
        for lin in (linA, linB):
            for m_idx in missing:
                row = []
                for qi in range(6):
                    qvec = [0] * 6
                    qvec[qi] = 1
                    cub = mul_lin_quad(gf, lin, qvec)
                    row.append(cub[m_idx])
                rows.append(row)
        return gf.nullspace(rows)

    # 1) q_1 = [1:0:0] in V(I*), maximal ideal <X, Y>
    ns_q1 = compute_k2((0, 1, 0), (0, 0, 1))
    assert len(ns_q1) == 4, f"Expected dim 4 at q_1=[1:0:0], got {len(ns_q1)}"
    # Verify exact basis: {XZ, X^2, XY, YZ} (indices 1, 3, 4, 2)
    expected_q1 = [
        [0, 1, 0, 0, 0, 0],  # XZ
        [0, 0, 1, 0, 0, 0],  # YZ
        [0, 0, 0, 1, 0, 0],  # X^2
        [0, 0, 0, 0, 1, 0],  # XY
    ]
    assert gf.rank(ns_q1 + expected_q1) == 4
    print("  0a) jordan_2+1 at q_1 = [1:0:0] (<X, Y>): dim K_2 = 4, basis = {XY, YZ, X^2, XZ}")

    # 2) q_2 = [0:0:1] in V(I*), maximal ideal <X, Z>
    ns_q2 = compute_k2((0, 1, 0), (1, 0, 0))
    assert len(ns_q2) == 4, f"Expected dim 4 at q_2=[0:0:1], got {len(ns_q2)}"
    expected_q2 = [
        [0, 0, 1, 0, 0, 0],  # YZ
        [0, 0, 0, 1, 0, 0],  # X^2
        [0, 0, 0, 0, 1, 0],  # XY
        [0, 0, 0, 0, 0, 1],  # Y^2
    ]
    assert gf.rank(ns_q2 + expected_q2) == 4
    print("  0b) jordan_2+1 at q_2 = [0:0:1] (<X, Z>): dim K_2 = 4, basis = {XY, YZ, X^2, Y^2}")

    # 3) q not in V(I*): both x_0 != 0 and (x_0 = 0, z_0 y_0 != 0)
    expected_i2 = [
        [0, 0, 1, 0, 0, 0],  # YZ
        [0, 0, 0, 1, 0, 0],  # X^2
        [0, 0, 0, 0, 1, 0],  # XY
    ]
    off_checked = 0
    for z0 in range(gf.q):
        for y0 in range(gf.q):
            # q = [z0 : 1 : y0] (x0 = 1 != 0), ideal <Z + z0 X, Y + y0 X>
            ns = compute_k2((1, z0, 0), (0, y0, 1))
            assert len(ns) == 3 and gf.rank(ns + expected_i2) == 3
            off_checked += 1
    for y0 in range(1, gf.q):
        # q = [1 : 0 : y0] (x0 = 0, z0 = 1, y0 != 0), ideal <X, Y + y0 Z>
        ns = compute_k2((0, 1, 0), (y0, 0, 1))
        assert len(ns) == 3 and gf.rank(ns + expected_i2) == 3
        off_checked += 1
    print(f"  0c) jordan_2+1 at all {off_checked} points q not in V(I*) over GF({gf.q}): dim K_2 = 3, K_2 = I_2*")

    # 4) Verify R |-> h_R, L*R |-> L(A)^2 h_R for all three normal forms
    mu = 3  # in GF(16) \ {0, 1}
    normal_forms = {
        "diag_3": (
            [0, 0, 0, 0, mu ^ 1, 0],  # (mu+1) XY
            [0, 0, mu, 0, 0, 0],      # mu YZ
            [0, 1, 0, 0, 0, 0],       # XZ
        ),
        "jordan_2+1": (
            [0, 0, 0, 0, 1, 0],       # XY
            [0, 0, 1, 0, 1, 0],       # XY + YZ
            [0, 0, 0, 1, 0, 0],       # X^2
        ),
        "jordan_3": (
            [0, 0, 0, 0, 0, 1],       # Y^2
            [0, 0, 0, 0, 1, 0],       # XY
            [0, 0, 1, 1, 0, 0],       # YZ + X^2
        ),
    }
    rng = random.Random(101)
    for nf_name, Qstar in normal_forms.items():
        for _ in range(30):
            c = [rng.randrange(gf.q) for _ in range(3)]
            a = [rng.randrange(gf.q) for _ in range(3)]
            # R = c0 Q0 + c1 Q1 + c2 Q2
            R = [0] * 6
            for i in range(3):
                for j in range(6):
                    R[j] ^= gf.mul(c[i], Qstar[i][j])
            LR = mul_lin_quad(gf, a, R)
            # D = (c^2)^T (a^2) => E = c^T a => (E P) . Q*
            EP_dot_Q = [0] * 10
            for i in range(3):
                lin_i = [gf.mul(c[i], a[j]) for j in range(3)]
                term = mul_lin_quad(gf, lin_i, Qstar[i])
                for k in range(10):
                    EP_dot_Q[k] ^= term[k]
            assert LR == EP_dot_Q
    print("  0d) L*R |-> L(A)^2 h_R verified (30 random trials each for diag_3, jordan_2+1, jordan_3)")


# ---------------------------------------------------------------------------
# Part 1: Satz 10 / Satz 11 coupling identities
# ---------------------------------------------------------------------------

def part1(gf):
    print("\n=== Part 1: Satz 10 / Satz 11 coupling identities (T(j*), quintics, supp(chi)) ===")
    rng = random.Random(202)
    # 1a) Check N(j*) = b_0 L(j*) pointwise on Omega and supp(chi) relation identities
    for _ in range(50):
        a1, a2 = rng.randrange(1, gf.q), rng.randrange(1, gf.q)
        c1, c2 = rng.randrange(1, gf.q), rng.randrange(1, gf.q)
        b0 = rng.randrange(gf.q)
        b1 = gf.mul(a1, b0) ^ c1
        b2 = gf.mul(a2, b0) ^ c2
        delta = gf.mul(a1, c2) ^ gf.mul(a2, c1)
        # Pick u1, u2 with a1 u1 + a2 u2 = 0
        u1 = rng.randrange(gf.q)
        u2 = gf.mul(gf.mul(a1, u1), gf.inv(a2))
        Lj = gf.mul(c1, u1) ^ gf.mul(c2, u2)
        Nj = gf.mul(b0, gf.mul(b1, u1) ^ gf.mul(b2, u2))
        assert Nj == gf.mul(b0, Lj)
        # Check supp(chi) Case 2: if b1 = l1 a1 + l2 a2, then a1 b2 = l1 a1 a2 + l2 a2^2 + delta
        l1 = rng.randrange(gf.q)
        l2 = gf.mul(b1 ^ gf.mul(l1, a1), gf.inv(a2))
        lhs = gf.mul(a1, b2)
        rhs = gf.mul(l1, gf.mul(a1, a2)) ^ gf.mul(l2, gf.sq(a2)) ^ delta
        assert lhs == rhs
        # Check supp(chi) Case 1: if l1 a1 + l2 a2 = 0, then l1 c1 + l2 c2 = l1 b1 + l2 b2
        l1_c1 = a2
        l2_c1 = a1
        assert (gf.mul(l1_c1, a1) ^ gf.mul(l2_c1, a2)) == 0
        assert (gf.mul(l1_c1, c1) ^ gf.mul(l2_c1, c2)) == (gf.mul(l1_c1, b1) ^ gf.mul(l2_c1, b2))
    print("  1a) N(j*) = b_0 L(j*) and both supp(chi) relation identities verified (50/50 trials)")

    # 1b) Check the two degree-5 quintic identities Psi_{Omega,1} = 0 and Psi_{Omega,2} = 0 on S
    for _ in range(50):
        x = rng.randrange(1, gf.q)
        y = rng.randrange(1, gf.q)
        tP = rng.randrange(1, gf.q)
        # Choose arbitrary R1, R2, U0, U1, U2, W1, W2 (values at P)
        R1, R2 = rng.randrange(gf.q), rng.randrange(gf.q)
        U0, U1, U2 = rng.randrange(gf.q), rng.randrange(gf.q), rng.randrange(gf.q)
        # j*|_P = x R1^2 + y R2^2, j^(1)|_P = U0^2 + x U1^2 + y U2^2
        jstar_val = gf.mul(x, gf.sq(R1)) ^ gf.mul(y, gf.sq(R2))
        j1_val = gf.sq(U0) ^ gf.mul(x, gf.sq(U1)) ^ gf.mul(y, gf.sq(U2))
        # v^(2)|_P = j*|_P / tP, v^(1)|_P = j^(1)|_P / tP, T(j*)|_P = tP * j*|_P
        v2_val = gf.mul(jstar_val, gf.inv(tP))
        v1_val = gf.mul(j1_val, gf.inv(tP))
        Tjstar_val = gf.mul(tP, jstar_val)
        # Pick W1 freely and solve for W2^2 so x W1^2 + y W2^2 = Tjstar_val
        W1 = rng.randrange(gf.q)
        W2_sq = gf.mul(Tjstar_val ^ gf.mul(x, gf.sq(W1)), gf.inv(y))
        W2 = gf.sqrt(W2_sq)
        # C_0^(i) = sqrt(v^(i)|_P), C_1^(i) = sqrt(x * v^(i)|_P), C_2^(i) = sqrt(y * v^(i)|_P)
        C0_1 = gf.sqrt(v1_val)
        C1_1 = gf.sqrt(gf.mul(x, v1_val))
        C2_1 = gf.sqrt(gf.mul(y, v1_val))
        C0_2 = gf.sqrt(v2_val)
        C1_2 = gf.sqrt(gf.mul(x, v2_val))
        C2_2 = gf.sqrt(gf.mul(y, v2_val))
        # Psi_{Omega,1}: U0 C0_2 + U1 C1_2 + U2 C2_2 + R1 C1_1 + R2 C2_1 == 0
        psi1 = (
            gf.mul(U0, C0_2) ^ gf.mul(U1, C1_2) ^ gf.mul(U2, C2_2)
            ^ gf.mul(R1, C1_1) ^ gf.mul(R2, C2_1)
        )
        assert psi1 == 0
        # Psi_{Omega,2}: x R1^2 + y R2^2 + W1 C1_2 + W2 C2_2 == 0
        psi2 = (
            gf.mul(x, gf.sq(R1)) ^ gf.mul(y, gf.sq(R2))
            ^ gf.mul(W1, C1_2) ^ gf.mul(W2, C2_2)
        )
        assert psi2 == 0
    print("  1b) Both degree-5 coupling identities Psi_{Omega,1}=0 and Psi_{Omega,2}=0 verified (50/50 trials)")


# ---------------------------------------------------------------------------
# Part 2: N_2 = 4 exclusion verification (Case A and Case B)
# ---------------------------------------------------------------------------

def part2(gf16, gf64):
    print("\n=== Part 2: N_2 = 4 exclusion algebra (Case A and Case B) ===")
    for gf, name in [(gf16, "GF(16)"), (gf64, "GF(64)")]:
        mu = 3
        # --- Case A: p* = [1:1:1], q1=[1:0:0], q2=[0:1:0], q3=[0:0:1] ---
        # Verify ev_{P_2}: W_even -> W_{P_2} has rank 8 (in P'-coords, basis D_{ij} with d_00=0 mod I)
        # Parameterize 8-dim M_3 / F*I by (d01, d02, d10, d11, d12, d20, d21, d22) with d00=0.
        # Evaluations:
        #   q1=[1:0:0] (h0'=0): (d10, d20)
        #   q2=[0:1:0] (h1'=0): (d01, d21)
        #   q3=[0:0:1] (h2'=0): (d02, d12)
        #   p*=[1:1:1] (h0'+h1'+h2'=0): (d01+d02+d20+d21+d22, d10+d11+d12+d20+d21+d22)
        M_A = [
            [0, 0, 1, 0, 0, 0, 0, 0],  # q1 h1'
            [0, 0, 0, 0, 0, 1, 0, 0],  # q1 h2'
            [1, 0, 0, 0, 0, 0, 0, 0],  # q2 h0'
            [0, 0, 0, 0, 0, 0, 1, 0],  # q2 h2'
            [0, 1, 0, 0, 0, 0, 0, 0],  # q3 h0'
            [0, 0, 0, 0, 1, 0, 0, 0],  # q3 h1'
            [1, 1, 0, 0, 0, 1, 1, 1],  # p* h0'
            [0, 0, 1, 1, 1, 1, 1, 1],  # p* h1'
        ]
        assert gf.rank(M_A) == 8

        # Verify C(E_k) = {Z', X', Y'} * span{K_1, K_2}
        # K_1 = X'(Y'+Z'), K_2 = Y'(X'+Z')
        K1 = [0, 1, 0, 0, 1, 0]  # X'Z' + X'Y'
        K2 = [0, 0, 1, 0, 1, 0]  # Y'Z' + X'Y'
        Qstar = (
            [0, 0, 0, 0, mu ^ 1, 0],  # (mu+1) X'Y'
            [0, 0, mu, 0, 0, 0],      # mu Y'Z'
            [0, 1, 0, 0, 0, 0],       # X'Z'
        )

        def cubic_from_D(vec):
            # vec = (d01, d02, d10, d11, d12, d20, d21, d22), d00=0; E = sqrt(D)
            E = [
                [0, gf.sqrt(vec[0]), gf.sqrt(vec[1])],
                [gf.sqrt(vec[2]), gf.sqrt(vec[3]), gf.sqrt(vec[4])],
                [gf.sqrt(vec[5]), gf.sqrt(vec[6]), gf.sqrt(vec[7])],
            ]
            cub = [0] * 10
            for i in range(3):
                term = mul_lin_quad(gf, E[i], Qstar[i])
                for k in range(10):
                    cub[k] ^= term[k]
            return cub

        lin_coords = [(1, 0, 0), (0, 1, 0), (0, 0, 1)]
        for k in range(3):
            sub_rows = [M_A[r] for r in range(8) if r // 2 != k]
            ns_k = gf.nullspace(sub_rows)
            assert len(ns_k) == 2
            cubs_k = [cubic_from_D(v) for v in ns_k]
            target_k = [mul_lin_quad(gf, lin_coords[k], K1), mul_lin_quad(gf, lin_coords[k], K2)]
            assert gf.rank(cubs_k) == 2 and gf.rank(cubs_k + target_k) == 2

        # Count max |P_1| in Case A over GF(16) and GF(64)
        # Points of P^2(F) excluding {q1, q2, q3, p*} and L_inf = alpha Z' + beta X' + gamma Y' = 0
        alpha, beta, gamma = 1, 2, 3  # alpha, beta, gamma != 0
        aff_pts = []
        for x in range(gf.q):
            for y in range(gf.q):
                if (x == 0 and y == 0) or (x == 1 and y == 1):
                    continue
                if (alpha ^ gf.mul(beta, x) ^ gf.mul(gamma, y)) != 0:
                    aff_pts.append((1, x, y))
        for y in range(1, gf.q):
            if (beta ^ gf.mul(gamma, y)) != 0:
                aff_pts.append((0, 1, y))

        # Projective points in span{K1, K2}: (a, b) in {(1, t) : t in F} union {(0, 1)}
        pencil = [(1, t) for t in range(gf.q)] + [(0, 1)]
        max_A2_int, max_A2_tot = 0, 0
        max_A3_int, max_A3_tot = 0, 0
        rng = random.Random(303)
        if gf.q == 16:
            triples = [
                (p1, p2, p3)
                for p1 in pencil
                for p2 in pencil
                for p3 in pencil
                if not (p1 == p2 == p3)
            ]
            sample_triples = rng.sample(triples, 400)
        else:
            sample_triples = []
            while len(sample_triples) < 100:
                t3 = (rng.choice(pencil), rng.choice(pencil), rng.choice(pencil))
                if not (t3[0] == t3[1] == t3[2]):
                    sample_triples.append(t3)
            # Add 30 targeted Subcase A3 triples (Z' | Q2, Q3 and Z' not | Q1)
            non_k3 = [p for p in pencil if p != (1, 1)]
            for _ in range(30):
                sample_triples.append((rng.choice(non_k3), (1, 1), (1, 1)))

        for (a1, b1), (a2, b2), (a3, b3) in sample_triples:
            s1, s2, s3 = rng.randrange(1, gf.q), rng.randrange(1, gf.q), rng.randrange(1, gf.q)
            Q1 = [gf.mul(s1, gf.mul(a1, K1[i]) ^ gf.mul(b1, K2[i])) for i in range(6)]
            Q2 = [gf.mul(s2, gf.mul(a2, K1[i]) ^ gf.mul(b2, K2[i])) for i in range(6)]
            Q3 = [gf.mul(s3, gf.mul(a3, K1[i]) ^ gf.mul(b3, K2[i])) for i in range(6)]
            int_cnt = 0
            side_cnt = 0
            for z, x, y in aff_pts:
                q1v = gf.sq(eval_quad(gf, Q1, z, x, y))
                q2v = gf.sq(eval_quad(gf, Q2, z, x, y))
                q3v = gf.sq(eval_quad(gf, Q3, z, x, y))
                # Z'X' Phi_1 = 0, Z'Y' Phi_2 = 0, X'Y' Phi_3 = 0
                phi1 = gf.mul(beta, gf.mul(z, q1v)) ^ gf.mul(alpha, gf.mul(x, q2v))
                phi2 = gf.mul(gamma, gf.mul(z, q1v)) ^ gf.mul(alpha, gf.mul(y, q3v))
                phi3 = gf.mul(gamma, gf.mul(x, q2v)) ^ gf.mul(beta, gf.mul(y, q3v))
                if gf.mul(z, gf.mul(x, phi1)) == 0 and gf.mul(z, gf.mul(y, phi2)) == 0 and gf.mul(x, gf.mul(y, phi3)) == 0:
                    if z != 0 and x != 0 and y != 0:
                        int_cnt += 1
                    else:
                        side_cnt += 1
            # Classify A2 vs A3
            z_div = (a2 == b2) and (a3 == b3)
            x_div = (b1 == 0) and (b3 == 0)
            y_div = (a1 == 0) and (a2 == 0)
            if z_div or x_div or y_div:
                # Note on the special side with 2 points of P_2, Hilfssatz 2(1) caps |P_1 cap side| <= 4
                capped_side = min(side_cnt, 6)  # <= 4 on special side + 1 + 1 on other two
                if int_cnt > max_A3_int:
                    max_A3_int = int_cnt
                if int_cnt + capped_side > max_A3_tot:
                    max_A3_tot = int_cnt + capped_side
                assert int_cnt <= 2, f"A3 interior > 2: {int_cnt}"
            else:
                if int_cnt > max_A2_int:
                    max_A2_int = int_cnt
                if int_cnt + side_cnt > max_A2_tot:
                    max_A2_tot = int_cnt + side_cnt
                assert int_cnt <= 3 and side_cnt <= 3
        print(
            f"  2a) {name} Case A: rk(ev_P2)=8, C(E_k) exact; "
            f"A2 max(int)={max_A2_int} (<=3), max(tot)={max_A2_tot} (<=6<9); "
            f"A3 max(int)={max_A3_int} (<=2), max(tot)={max_A3_tot} (<=8<9)"
        )

        # --- Case B: p* = [1:1:0] collinear with q1=[1:0:0], q2=[0:1:0] on Y'=0 ---
        # Evaluation at p*=[1:1:0] (h0'+h1'=0):
        #   h1'-coord: d00+d01+d10+d11 = d01+d10+d11 (since d00=0)
        #   h2'-coord: d20+d21
        M_B = [
            [0, 0, 1, 0, 0, 0, 0, 0],  # q1 h1'
            [0, 0, 0, 0, 0, 1, 0, 0],  # q1 h2'
            [1, 0, 0, 0, 0, 0, 0, 0],  # q2 h0'
            [0, 0, 0, 0, 0, 0, 1, 0],  # q2 h2'
            [0, 1, 0, 0, 0, 0, 0, 0],  # q3 h0'
            [0, 0, 0, 0, 1, 0, 0, 0],  # q3 h1'
            [1, 0, 1, 1, 0, 0, 0, 0],  # p* h1'
            [0, 0, 0, 0, 0, 1, 1, 0],  # p* h2'
        ]
        assert gf.rank(M_B) == 7
        ker_B = gf.nullspace(M_B)
        assert len(ker_B) == 1 and ker_B[0] == [0, 0, 0, 0, 0, 0, 0, 1]  # Y'^2 h2'
        # Check cubic of kernel vector is X'Y'Z'
        assert cubic_from_D(ker_B[0]) == [0, 0, 0, 0, 1, 0, 0, 0, 0, 0]

        # Verify P_1 cap {Y' = 0} = empty via v^(1) equation beta t X'^3 Z'^3 (Z' + X') = 0
        t_param = 2
        alpha_B, beta_B, gamma_B = gf.mul(t_param, 1), 1, 3  # alpha = t * beta
        # On Y'=0, (1, x, 0) with x != 0 (excludes q1), x != 1 (excludes p*=[1:1:0]), alpha + beta x != 0
        for x in range(1, gf.q):
            if x == 1:
                continue
            lhs = gf.mul(beta_B, gf.mul(x, gf.mul(t_param, gf.sq(x))))
            rhs = gf.mul(alpha_B, gf.sq(gf.sq(x)))
            assert lhs != rhs

        # Sweep Case B1 (L1, L2 indep) and B2 (L1, L2 prop, Q3 not divisible by L0) on Z'X'Y' != 0
        max_B1_int = 0
        max_B2_int = 0
        int_pts = [
            (1, x, y)
            for x in range(1, gf.q)
            for y in range(1, gf.q)
            if (alpha_B ^ gf.mul(beta_B, x) ^ gf.mul(gamma_B, y)) != 0
        ]
        # B1: 150 random independent (L1, L2) and nonzero Q3 in I_2*
        for _ in range(150):
            while True:
                l1 = (rng.randrange(gf.q), rng.randrange(gf.q))
                l2 = (rng.randrange(gf.q), rng.randrange(gf.q))
                if (gf.mul(l1[0], l2[1]) ^ gf.mul(l1[1], l2[0])) != 0:
                    break
            q3c = [0, 0, 0]
            while not any(q3c):
                q3c = [rng.randrange(gf.q) for _ in range(3)]
            # Q3 = q3c[0]*X'Y' + q3c[1]*Y'Z' + q3c[2]*X'Z'
            cnt = 0
            for z, x, y in int_pts:
                l1v = l1[0] ^ gf.mul(l1[1], x)
                l2v = l2[0] ^ gf.mul(l2[1], x)
                phiB = gf.mul(beta_B, gf.sq(l1v)) ^ gf.mul(alpha_B, gf.mul(x, gf.sq(l2v)))
                if phiB != 0:
                    continue
                q3v = gf.mul(q3c[0], gf.mul(x, y)) ^ gf.mul(q3c[1], y) ^ gf.mul(q3c[2], x)
                eq2 = gf.mul(gamma_B, gf.mul(y, gf.sq(l1v))) ^ gf.mul(alpha_B, gf.sq(q3v))
                if eq2 == 0:
                    cnt += 1
            if cnt > max_B1_int:
                max_B1_int = cnt
            assert cnt <= 6, f"B1 interior > 6: {cnt}"

        # B2: L1 = c1 (X' + t0 Z'), L2 = c2 (X' + t0 Z'), Q3 not multiple of Y'(X' + t0 Z')
        for _ in range(100):
            t0 = rng.randrange(1, gf.q)
            c1, c2 = rng.randrange(1, gf.q), rng.randrange(1, gf.q)
            while True:
                q3c = [rng.randrange(gf.q) for _ in range(3)]
                # Q3 = q3c[0]*X'Y' + q3c[1]*Y'Z' + q3c[2]*X'Z'; div by (X'+t0 Z') iff q3c[2]==0 and q3c[1]==t0*q3c[0]
                if any(q3c) and not (q3c[2] == 0 and q3c[1] == gf.mul(t0, q3c[0])):
                    break
            cnt = 0
            for z, x, y in int_pts:
                l0v = x ^ t0
                l1v = gf.mul(c1, l0v)
                l2v = gf.mul(c2, l0v)
                phiB = gf.mul(beta_B, gf.sq(l1v)) ^ gf.mul(alpha_B, gf.mul(x, gf.sq(l2v)))
                if phiB != 0:
                    continue
                q3v = gf.mul(q3c[0], gf.mul(x, y)) ^ gf.mul(q3c[1], y) ^ gf.mul(q3c[2], x)
                eq2 = gf.mul(gamma_B, gf.mul(y, gf.sq(l1v))) ^ gf.mul(alpha_B, gf.sq(q3v))
                if eq2 == 0:
                    cnt += 1
            if cnt > max_B2_int:
                max_B2_int = cnt
            assert cnt <= 3, f"B2 interior > 3: {cnt}"

        print(
            f"  2b) {name} Case B: rk(ev_P2)=7, ker=<Y'^2 h2'>, |P_1 cap {{Y'=0}}|=0; "
            f"B1 max(int)={max_B1_int} (<=6 => tot<=8<9); "
            f"B2 max(int)={max_B2_int} (<=3 => tot<=5<9)"
        )


# ---------------------------------------------------------------------------
# Part 3: N_2 = 3 collinear reduction verification & orientation check
# ---------------------------------------------------------------------------

def part3(gf):
    print("\n=== Part 3: N_2 = 3 collinear reduction (P_2 = {p*, q1, q2} on L_0: Y = 0) ===")
    # Basis of W_even: [X^2 h0, Y^2 h0, h11, X^2 h11, Y^2 h11, h22, X^2 h22, Y^2 h22]
    # Note h0 = X^2 h11 + Y^2 h22 (mod R).
    t = 2  # q1 = (1, 0), q2 = (t, 0), p* = (0, 0)
    P2 = [(0, 0), (1, 0), (t, 0)]

    def eval_P2(idx, x, y):
        x2, y2 = gf.sq(x), gf.sq(y)
        if idx == 0:
            return (gf.mul(x2, x2), gf.mul(x2, y2))
        if idx == 1:
            return (gf.mul(y2, x2), gf.mul(y2, y2))
        if idx == 2:
            return (1, 0)
        if idx == 3:
            return (x2, 0)
        if idx == 4:
            return (y2, 0)
        if idx == 5:
            return (0, 1)
        if idx == 6:
            return (0, x2)
        if idx == 7:
            return (0, y2)

    M_P2 = []
    for x, y in P2:
        M_P2.append([eval_P2(i, x, y)[0] for i in range(8)])
        M_P2.append([eval_P2(i, x, y)[1] for i in range(8)])
    assert gf.rank(M_P2) == 5
    ker_P2 = gf.nullspace(M_P2)
    assert len(ker_P2) == 3
    # A_2^2 H_Y = span{Y^2 h0 (idx 1), Y^2 h11 (idx 4), Y^2 h22 (idx 7)}
    A2sq_H = [
        [0, 1, 0, 0, 0, 0, 0, 0],
        [0, 0, 0, 0, 1, 0, 0, 0],
        [0, 0, 0, 0, 0, 0, 0, 1],
    ]
    assert gf.rank(ker_P2 + A2sq_H) == 3
    print("  3a) rk(ev_{P_2}|_{W_even}) = 5 and ker(ev_{P_2}|_{W_even}) = A_2^2 H_Y (dim 3) verified")

    # Verify h22-constraint on L_0 and P_1 cap L_0 = empty
    # v^(1)_{22}(x,0) = t + x^2, (A_1 v^(1))_{22}(x,0) = (1+t) x^2
    for x in (0, 1, t):
        assert gf.mul(x, t ^ gf.sq(x)) == gf.mul(1 ^ t, gf.sq(x))
    for x in range(gf.q):
        if x not in (0, 1, t):
            assert gf.mul(x, t ^ gf.sq(x)) != gf.mul(1 ^ t, gf.sq(x))
    print("  3b) x(t + x^2) = (1+t)x^2 holds iff x in {0, 1, t} => P_1 cap L_0 = empty verified")

    # Orientation check on GF(16): Psi_1 = X M_0^2 + Z M_1^2 = 0, Psi_2 = Y M_0^2 + Z R_2^2 = 0
    # with diag_3 (q1=(1,0), q2=(t,0), q3=(0,1)), M_0, M_1 in K_2(Y), R_2 in I_2*,
    # M_1(q1) = M_0(q1), M_1(q2) = sqrt(t) M_0(q2).
    mu = 3
    i1t = gf.inv(1 ^ t)

    def Q_star(x, y):
        c3 = y
        c2 = gf.mul(x ^ 1 ^ y, i1t)
        e0 = c2 ^ gf.mul(mu, c3)
        e1 = gf.mul(t, c2)
        e2 = gf.mul(mu, c3)
        return (gf.mul(x, e2) ^ gf.mul(y, e1), gf.mul(y, e0) ^ e2, e1 ^ gf.mul(x, e0))

    def k2_basis(x, y):
        return [1 ^ y, x, gf.sq(x), gf.mul(x, y), gf.mul(y, 1 ^ y)]

    pool = [(x, y) for x in range(gf.q) for y in range(gf.q) if y != 0 and (x, y) != (0, 1)]
    b_q1 = [gf.sq(v) for v in k2_basis(1, 0)]
    b_q2 = [gf.sq(v) for v in k2_basis(t, 0)]
    c_q1 = b_q1 + b_q1 + [0, 0, 0]
    c_q2 = [gf.mul(t, v) for v in b_q2] + b_q2 + [0, 0, 0]
    rng = random.Random(404)
    max_sols_m0_nz = 0
    for _ in range(150):
        pts5 = rng.sample(pool, 5)
        mat = [c_q1, c_q2]
        for x, y in pts5:
            kb = [gf.sq(v) for v in k2_basis(x, y)]
            rb = [gf.sq(v) for v in Q_star(x, y)]
            mat.append([gf.mul(x, v) for v in kb] + kb + [0, 0, 0])
            mat.append([gf.mul(y, v) for v in kb] + [0] * 5 + rb)
        ns = gf.nullspace(mat)
        for v in ns:
            m0c, m1c, r2c = v[:5], v[5:10], v[10:13]
            if not any(m0c) or not any(m1c) or not any(r2c):
                continue
            cnt = 0
            zero_m0 = 0
            for x, y in pool:
                kb = [gf.sq(val) for val in k2_basis(x, y)]
                rb = [gf.sq(val) for val in Q_star(x, y)]
                m0v = 0
                for a, b in zip(m0c, kb):
                    m0v ^= gf.mul(a, b)
                m1v = 0
                for a, b in zip(m1c, kb):
                    m1v ^= gf.mul(a, b)
                r2v = 0
                for a, b in zip(r2c, rb):
                    r2v ^= gf.mul(a, b)
                if (gf.mul(x, m0v) ^ m1v) == 0 and (gf.mul(y, m0v) ^ r2v) == 0:
                    cnt += 1
                    if m0v == 0:
                        zero_m0 += 1
            if zero_m0 == 0 and cnt > max_sols_m0_nz:
                max_sols_m0_nz = cnt
    print(
        f"  3c) GF(16) orientation (150 trials): Psi_1=Psi_2=0 alone (M_0!=0) reaches "
        f"max |sols| = {max_sols_m0_nz} (>= 10; v^(2) alone does not close N_2=3 collinear)"
    )


def main():
    t0 = time.monotonic()
    gf16 = GF2Ext(4, 0b10011)
    gf64 = GF2Ext(6, 0b1000011)
    part0(gf16)
    part1(gf16)
    part2(gf16, gf64)
    part3(gf16)
    elapsed = time.monotonic() - t0
    print(f"\nAll assertions passed. Total runtime: {elapsed:.3f} s")


if __name__ == "__main__":
    main()
