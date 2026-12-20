#!/usr/bin/env python3
"""
Exact verification script for antigravity-zweig-28-36-k5:
  - Eliminates all 5 remaining K=5 profiles (IDs 5, 9, 12, 19, 23) of branch
    28/36 (delta=10, g=10, t=5, e=0) via:
      * Satz 1C (vanishing of u_z and normal confinement T_j(A_H, z) in
        N tensor W_j^half for every slack-0 color j at K=t);
      * Satz 2 (intersection bound dim(y^(i)(H, K_i) cap W_i^half) <= sigma_i
        using the F_2 three-summand decomposition Z'_i = V_0 + V_1 + V_2).
  - Directly checks every intermediate subspace identity of Satz 1C and Satz 2
    on four explicit G = H tensor U outer models (m=3 rank-15, m=3 constructZ,
    m=6 Option A with r=(1,1,4), and m=6 Option B with r=(2,1,3) which has a
    nontrivial slack-0 color with k_0=1 and dim(Z_0^ker)=1).
  - Verifies the explicit F_3 counterexample showing that the 3-summand
    equivalence in Satz 2 fails over fields with |F| >= 3.

Python 3.10+, standard library only.
"""

import csv
import importlib.util
from pathlib import Path

HERE = Path(__file__).resolve().parent
PARENT = HERE.parent


def load_module(name: str, path: Path):
    spec = importlib.util.spec_from_file_location(name, str(path))
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


pr = load_module("rand25_pruefer", PARENT / "rand25-normalzeilen-pruefer.py")


def parity(x: int) -> int:
    return x.bit_count() & 1


def dot(x: int, y: int) -> int:
    return parity(x & y)


def rk(vectors) -> int:
    basis = {}
    for x in vectors:
        while x:
            k = x.bit_length() - 1
            if k not in basis:
                basis[k] = x
                break
            x ^= basis[k]
    return len(basis)


def lin_basis(vectors):
    basis = {}
    for x in vectors:
        while x:
            k = x.bit_length() - 1
            if k not in basis:
                basis[k] = x
                break
            x ^= basis[k]
    return sorted(basis.items(), reverse=True)


def in_span(x: int, basis) -> bool:
    for k, v in basis:
        if (x >> k) & 1:
            x ^= v
    return x == 0


def intersect_dim(vecs_a, vecs_b) -> int:
    return rk(vecs_a) + rk(vecs_b) - rk(list(vecs_a) + list(vecs_b))


# ---------------------------------------------------------------------------
# 1. Exact check of all 24 K=5 profiles from zweig-28-36-pruefer/profile.csv
# ---------------------------------------------------------------------------
def check_k5_profiles():
    print("=== 1. Elimination of all 5 surviving K=5 profiles (IDs 5, 9, 12, 19, 23) ===")
    csv_path = PARENT / "zweig-28-36-pruefer" / "profile.csv"
    with csv_path.open(newline="", encoding="utf-8") as f:
        rows = list(csv.DictReader(f))
    assert len(rows) == 48

    k5_rows = [row for row in rows if int(row["K"]) == 5]
    assert len(k5_rows) == 24

    surv_s1 = []
    for row in k5_rows:
        ix = int(row["ID"])
        prof = eval(row["(r_i,k_i)"])
        slacks = [(13 - r) - (5 + 2 * k) for r, k in prof]
        if min(slacks) >= 0:
            surv_s1.append((ix, prof, slacks))

    assert [x[0] for x in surv_s1] == [5, 9, 12, 19, 23]
    print(f"K=5 profiles total: {len(k5_rows)}; eliminated by adopted Satz 1: {len(k5_rows)-len(surv_s1)}; remaining: {[x[0] for x in surv_s1]}")

    step_a_killed = []
    step_b_killed = []
    for ix, prof, slacks in surv_s1:
        assert sum(slacks) == 1 and slacks.count(0) == 2 and slacks.count(1) == 1
        c0 = slacks.index(1)
        c1, c2 = [j for j in range(3) if j != c0]
        r = [x[0] for x in prof]
        k = [x[1] for x in prof]
        d = [13 - x for x in r]

        # Identity from sigma_{c0} = 1: r_{c0} + 2*k_{c0} == 7
        assert r[c0] + 2 * k[c0] == 7

        # Step A (Satz 1C on slack-0 pair c1, c2): requires dim(R_{c0}/p_{c0}(U)) = r_{c0} + k_{c0} - 5 == 0
        spare_c0 = r[c0] + k[c0] - 5
        # Step B (Satz 2 on slack-1 color c0 + Satz 1C on c1, c2):
        # dim(W_{c0}^half + y^(c0)(H, K_{c0})) >= 5 + 2*k_{c0} - 1 = 4 + 2*k_{c0}
        # <= dim(p_{c1}(U) + p_{c2}(U)) = (5 - k_{c1}) + (5 - k_{c2}) = 5 + k_{c0}
        lhs_b = 4 + 2 * k[c0]
        rhs_b = (5 - k[c1]) + (5 - k[c2])
        assert rhs_b == 5 + k[c0]

        if spare_c0 > 0:
            step_a_killed.append(ix)
            status = f"ELIMINATED by Step A (dim(R_{c0}/p_{c0}(U)) = {spare_c0} > 0)"
        else:
            assert k[c0] == 2 and lhs_b > rhs_b
            step_b_killed.append(ix)
            status = f"ELIMINATED by Step B (LHS={lhs_b} > RHS={rhs_b}, i.e., k_{c0}={k[c0]} > 1)"

        print(f"  ID {ix:2d}: {prof}, d={d}, slacks={slacks}, slack1=c{c0} (r={r[c0]}, k={k[c0]}): {status}")

    assert step_a_killed == [5, 9, 19]
    assert step_b_killed == [12, 23]
    print(f"Summary: Step A eliminates {step_a_killed}; Step B eliminates {step_b_killed}. Remaining K=5 profiles: 0 / 24.")


# ---------------------------------------------------------------------------
# 2. Explicit G = H tensor U models to verify Satz 1C and Satz 2 identities
# ---------------------------------------------------------------------------
def _apply_color_perm_A(a: int, perm) -> int:
    """Apply color permutation perm (where old color c maps to new color perm[c])
    to a 6-bit left form a (3 rows x 2 bits).
    Recall xi_0=(1,0), xi_1=(0,1), xi_2=(1,1).
    Let M be the 2x2 matrix over F_2 with M * xi_c = xi_{perm[c]}.
    For A_new(v) = A_old(M^{-1} v), row_new = row_old * M^{-1} (as covector, i.e., (M^{-1})^T row_old).
    """
    xi = [1, 2, 3]
    # M columns: M * e_0 = xi_{perm[0]}, M * e_1 = xi_{perm[1]}
    m0 = xi[perm[0]]
    m1 = xi[perm[1]]
    # Find M^{-1} (unique 2x2 over F_2 with M^{-1} * m0 = 1, M^{-1} * m1 = 2)
    # Represent 2x2 matrix acting on 2-bit column v by columns (c0, c1):
    def apply_mat(c0, c1, v):
        return (c0 if v & 1 else 0) ^ (c1 if v & 2 else 0)
    inv = None
    for c0 in (1, 2, 3):
        for c1 in (1, 2, 3):
            if c0 != c1 and apply_mat(c0, c1, m0) == 1 and apply_mat(c0, c1, m1) == 2:
                inv = (c0, c1)
                break
    assert inv is not None
    # New linear form f_new(row) = f_old(row * M^{-1}):
    # If old covector is r in {0,1,2,3}, new covector r' satisfies dot(r', v) = dot(r, M^{-1} v)?
    # Wait: Brent is C = A B. Under B' = M B and A' = A M^{-1}, A' B' = A B.
    # For a linear form a(A) = sum_row dot(r_row, A_row), in terms of A' = A M^{-1} (so A = A' M),
    # dot(r_row, A_row) = dot(r_row, A'_row M) = dot(M^T r_row, A'_row)!
    # Check: if r_row = xi_j = j+1 (normal row), then for A' with row A'_row,
    # dot(M^T xi_j, A'_row) = dot(xi_j, A'_row M)? Wait: A_row is a row vector, (A'_row M)_0 = A'_0 m00 + A'_1 m10.
    # Let's simply require: for every 2-bit row v, dot(r_new, v) == dot(r_old, apply_row_M(v)) where
    # A B = (A') (B'), with B' = M B => A = A' M.
    # For a 1x2 row vector v and 2x2 matrix M with columns (m0, m1):
    # (v M) has entry 0 = dot(v, row0(M^T)) = dot(v, col0_of_M_as_vec) = dot(v, m0), entry 1 = dot(v, m1).
    # Wait: check! If v = (v0, v1) and M = [m0, m1] (columns m0, m1):
    # v * M = (v0 * m0_0 + v1 * m0_1, v0 * m1_0 + v1 * m1_1) = (dot(v, m0), dot(v, m1))!
    # Check normal row: for B = xi_c tensor y, B' = (M xi_c) tensor y = xi_{perm[c]} tensor y.
    # For A'_row = v, A_row = v M = (dot(v, m0), dot(v, m1)).
    # Then (A B) = (A_row . xi_c) y = dot(v M, xi_c) y = dot(v, M xi_c) y = dot(v, xi_{perm[c]}) y = A' B'!
    # So r_new must satisfy dot(r_new, v) == dot(r_old, (dot(v, m0) | (dot(v, m1)<<1))) for all v!
    def map_covec(r_old):
        r_new = 0
        for bit, v in ((1, 1), (2, 2)):
            vM = dot(v, m0) | (dot(v, m1) << 1)
            if dot(r_old, vM):
                r_new |= bit
        return r_new

    res = 0
    for row in range(3):
        r_old = (a >> (2 * row)) & 3
        res |= map_covec(r_old) << (2 * row)
    return res


def _gadget_copy(m: int, col_map, color_perm):
    """Embed one copy of constructZ (3 columns: col 0 in R_1, cols 1,2 in R_2; u={0,1} in K_0)
    into m columns with color permutation old_c -> color_perm[old_c] and column placement
    old_col -> col_map[old_col].
    """
    bb = [[1, 2, 3, 6, 7], [2, 6], [1]]
    top = [(25, 30), (), ()]
    AA = [[21, 20, 29, 4], [0, 0, 0, 2], [1, 1, 1, 1]]
    NN = [[0, 3, 5, 0, 4], [6, 4], [1]]

    def map_word(w: int) -> int:
        out = 0
        for c in range(3):
            if (w >> c) & 1:
                out |= 1 << col_map[c]
        return out

    Rloc = [0, 0, 0]
    Rloc[color_perm[1]] |= 1 << col_map[0]
    Rloc[color_perm[2]] |= (1 << col_map[1]) | (1 << col_map[2])
    u_vec = map_word(3)

    terms = []
    for j_old in range(3):
        j_new = color_perm[j_old]
        for t_idx, b_old in enumerate(bb[j_old]):
            a_old = sum(1 << l for l in range(4) if (AA[j_old][l] >> t_idx) & 1) | ((j_old + 1) << 4)
            a_new = _apply_color_perm_A(a_old, color_perm)
            assert (a_new >> 4) == j_new + 1
            b_new = pr.right(j_new, map_word(b_old), Rloc, m)
            C_new = (
                sum(u_vec << (slot * m) for slot, v in enumerate(top[j_old]) if (v >> t_idx) & 1)
                | (map_word(NN[j_old][t_idx]) << (2 * m))
            )
            terms.append(pr.Term(j_new, a_new, b_new, C_new))
    return terms, Rloc, u_vec


def build_m6_model(option: str):
    """Build two-gadget m=6, t=2, K=2 models:
      - option='A': r=(1,1,4), d=(5,5,2), k=(1,1,0), slacks=(1,1,0)
      - option='B': r=(2,1,3), d=(4,5,3), k=(1,1,0), slacks=(0,1,1)
        (nontrivial slack-0 color 0 with k_0=1 and dim(Z_0^ker)=1!)
    """
    m = 6
    # Copy 0: K_0 gadget, R_1={0}, R_2={1,2}
    L0, R0, u0 = _gadget_copy(m, [0, 1, 2], (0, 1, 2))
    if option == "A":
        # Copy 1: K_1 gadget, R_0={3}, R_2={4,5}  (perm: 0->1, 1->0, 2->2)
        L1, R1, u1 = _gadget_copy(m, [3, 4, 5], (1, 0, 2))
    elif option == "B":
        # Copy 1: K_1 gadget, R_2={3}, R_0={4,5}  (perm: 0->1, 1->2, 2->0)
        L1, R1, u1 = _gadget_copy(m, [3, 4, 5], (1, 2, 0))
    else:
        raise ValueError(option)

    L = L0 + L1
    R = [x | y for x, y in zip(R0, R1)]
    U = [u0, u1]
    assert sum(x.bit_count() for x in R) == m and (R[0] | R[1] | R[2]) == (1 << m) - 1
    # Verify Brent on L_N x B and L_H x (F2^2 tensor U)
    for l in range(6):
        A = 1 << l
        if l >= 4:
            for b in range(2 * m):
                assert pr.evaluate(L, A, 1 << b) == pr.brent(A, 1 << b, m)
        for u in U:
            for B in (u, u << m):
                assert pr.evaluate(L, A, B) == pr.brent(A, B, m)
    return L, R, U


def verify_satz1c_and_satz2_on_model(name: str, m: int, L, R, U):
    """Directly verify every subspace claim of Satz 1C and Satz 2 on an explicit G = H*U model."""
    t_dim = len(U)
    mask_H = (1 << (2 * m)) - 1
    lam_orth = [2, 1, 3]
    print(f"\n--- Model: {name} (m={m}, t={t_dim}, r={[x.bit_count() for x in R]}) ---")

    U_span = [0]
    for u in U:
        U_span += [v ^ u for v in U_span]
    K_bases = []
    for j in range(3):
        kv = [u for u in U_span if u and (u & R[j]) == 0]
        # extract basis of K_j
        kb = []
        for v in kv:
            if rk(kb + [v]) > len(kb):
                kb.append(v)
        K_bases.append(kb)
    K_tot = sum(len(kb) for kb in K_bases)

    for j in range(3):
        J_all = [x for x in L if x.j == j]
        d_j = m - R[j].bit_count()
        g_j = rk(x.out & mask_H for x in J_all)
        k_j = len(K_bases[j])
        sigma_j = d_j - (t_dim + 2 * k_j)
        assert len(J_all) == d_j + g_j and rk(x.out for x in J_all) == len(J_all)

        A0 = lam_orth[j]         # A_H * xi_j = 0, A_H * xi_i = e_0
        A1 = lam_orth[j] << 2    # A_H * xi_j = 0, A_H * xi_i = e_1
        I_j = [x for x in J_all if dot(x.left, A0) == 0 and dot(x.left, A1) == 0]
        T_m_I = [x for x in J_all if x not in I_j]
        S0 = [x for x in T_m_I if dot(x.left, A0) == 1 and dot(x.left, A1) == 0]
        S1 = [x for x in T_m_I if dot(x.left, A0) == 0 and dot(x.left, A1) == 1]
        S2 = [x for x in T_m_I if dot(x.left, A0) == 1 and dot(x.left, A1) == 1]

        X_outs = [x.out for x in I_j]
        Z_outs = [x.out for x in T_m_I]
        V0 = [x.out for x in S0]
        V1 = [x.out for x in S1]
        V2 = [x.out for x in S2]
        NY_outs = [(1 << col) << (2 * m) for col in range(m) if not ((R[j] >> col) & 1)]

        dim_NZ = intersect_dim(Z_outs, NY_outs)
        n0 = intersect_dim(V0, NY_outs)
        n1 = intersect_dim(V1, NY_outs)
        n2 = intersect_dim(V2, NY_outs)
        assert dim_NZ == d_j - len(I_j)

        # Build projection pi_{X'} and Theta = pi_H o pi_{X'} on W_j using basis {c_t}
        # Represent each basis vector c_t -> index idx; solve linear coordinates in {c_t}.
        all_outs = [x.out for x in J_all]
        idx_I = {id(x) for x in I_j}
        idx_S = [{id(x) for x in S} for S in (S0, S1, S2)]

        # Precompute linear solver for expressing any w in W_j in basis all_outs
        piv = {}
        for idx, v in enumerate(all_outs):
            mask = 1 << idx
            while v:
                p = v.bit_length() - 1
                if p not in piv:
                    piv[p] = (v, mask)
                    break
                pv, pm = piv[p]
                v ^= pv
                mask ^= pm

        def coords(w: int) -> int:
            m_out = 0
            while w:
                p = w.bit_length() - 1
                pv, pm = piv[p]
                w ^= pv
                m_out ^= pm
            return m_out

        def pi_X(w: int) -> int:
            c = coords(w)
            res = 0
            for idx, x in enumerate(J_all):
                if ((c >> idx) & 1) and id(x) in idx_I:
                    res ^= x.out
            return res

        def b_part(w: int, a_idx: int) -> int:
            c = coords(w)
            res = 0
            for idx, x in enumerate(J_all):
                if ((c >> idx) & 1) and id(x) in idx_S[a_idx]:
                    res ^= x.out
            return res

        # Check Satz 2 on W_j^half = {u & ~R[j] : u in U}
        W_half = [u & ~R[j] for u in U]
        assert rk(W_half) == t_dim
        theta_vals = [pi_X(w << (2 * m)) & mask_H for w in W_half]
        r_theta = rk(theta_vals)
        assert r_theta <= sigma_j

        # Check direct sum (N_0 + N_1 + N_2) + Phi_0(Q) + Phi_1(Q) subset N_Z
        # Find complement Q to W_0 = ker(Theta|_{W_half}) inside W_half
        Q_vecs = []
        th_seen = []
        for w, tv in zip(W_half, theta_vals):
            if rk(th_seen + [tv]) > len(th_seen):
                th_seen.append(tv)
                Q_vecs.append(w)
        assert len(Q_vecs) == r_theta
        phi0_Q = [pr.evaluate(J_all, A0, pr.beta(j, q, m)) for q in Q_vecs]
        phi1_Q = [pr.evaluate(J_all, A1, pr.beta(j, q, m)) for q in Q_vecs]
        assert rk(phi0_Q) == r_theta and rk(phi1_Q) == r_theta
        assert n0 + n1 + n2 + 2 * r_theta <= dim_NZ

        # Check y^(j)(H, K_j) cap W_j^half <= sigma_j
        i_other = (j + 1) % 3
        y_vecs = []
        for u in K_bases[j]:
            p_i_u = u & R[i_other]
            for A_mat in (A0, A1):
                out_vec = pr.evaluate(J_all, A_mat, pr.beta(j, p_i_u, m))
                # Normal part is y^(j)_{v,u} in Y_j
                y_norm = out_vec >> (2 * m)
                assert (y_norm & R[j]) == 0
                y_vecs.append(y_norm)
                # Verify Theta(e_2 tensor y_norm) == v tensor u (non-zero, matches H-part of out_vec)
                assert (pi_X(y_norm << (2 * m)) & mask_H) == (out_vec & mask_H)
        assert rk(y_vecs) == 2 * k_j
        inter_dim = intersect_dim(y_vecs, W_half)
        assert inter_dim <= r_theta <= sigma_j

        # Check Satz 1C if sigma_j == 0 and K_tot == t_dim
        s1c_msg = ""
        if sigma_j == 0 and K_tot == t_dim:
            i_c, k_c = [c for c in range(3) if c != j]
            Z_ker = [u & R[k_c] for u in K_bases[i_c]] + [u & R[i_c] for u in K_bases[k_c]]
            assert rk(Z_ker) == t_dim - k_j
            W_half_basis = lin_basis(W_half)
            for z in Z_ker:
                for a_bit in range(4):
                    out_vec = pr.evaluate(J_all, 1 << a_bit, pr.beta(j, z, m))
                    assert (out_vec & mask_H) == 0, "Z_j^ker must have zero H-output"
                    y_norm = out_vec >> (2 * m)
                    assert in_span(y_norm, W_half_basis), "Satz 1C: normal output must lie in W_j^half"
            s1c_msg = f" [Satz 1C verified on dim(Z_ker)={len(Z_ker)}]"

        print(f"  color {j}: d={d_j}, k={k_j}, sigma={sigma_j}, r_Theta={r_theta}, "
              f"dim(y cap W_half)={inter_dim}, n0+n1+n2+2r={n0+n1+n2+2*r_theta}<={dim_NZ}{s1c_msg}")


# ---------------------------------------------------------------------------
# 3. Explicit F_3 counterexample to the 3-summand equivalence in Satz 2
# ---------------------------------------------------------------------------
def check_f3_counterexample():
    print("\n=== 3. F_3 counterexample to the 3-summand equivalence of Satz 2 ===")
    # Ambient space Z'_i = V_0 + V_1 + V_2 + V_3 = F_3^4 (directions v0, v1, v0+v1, v0-v1).
    # Phi_0(b0,b1,b2,b3) = (b0, 0, b2, b3), Phi_1(b0,b1,b2,b3) = (0, b1, b2, -b3).
    # Take N_Z = span{(1,0,1,1), (0,0,1,2)} in F_3^4 (dim 2).
    N_Z = set()
    for c1 in range(3):
        for c2 in range(3):
            v = ((c1) % 3, 0, (c1 + c2) % 3, (c1 + 2 * c2) % 3)
            N_Z.add(v)
    assert len(N_Z) == 9  # dim 2 over F_3

    # Verify N_a = N_Z cap V_a == {0} for all a in {0,1,2,3}:
    for a in range(4):
        N_a = [v for v in N_Z if all(v[idx] == 0 for idx in range(4) if idx != a)]
        assert N_a == [(0, 0, 0, 0)]

    b = (1, 0, 1, 1)
    phi0_b = (b[0], 0, b[2], b[3])
    phi1_b = (0, b[1], b[2], (-b[3]) % 3)
    assert b in N_Z and phi0_b in N_Z and phi1_b in N_Z
    print("  Verified over F_3: N_Z = span{(1,0,1,1), (0,0,1,2)} has N_0=N_1=N_2=N_3={0},")
    print(f"  yet b={b} satisfies Phi_0(b)={phi0_b} in N_Z, Phi_1(b)={phi1_b} in N_Z, and b in N_Z.")


def main():
    check_k5_profiles()

    print("\n=== 2. Direct verification of Satz 1C and Satz 2 on explicit G = H*U models ===")
    O3, R3, U3 = pr.construct(3, 1, [])
    verify_satz1c_and_satz2_on_model("m=3 full rank-15 (8/7)", 3, O3, R3, U3)

    OZ3, RZ3, UZ3 = pr.constructZ(3, 1, [])
    verify_satz1c_and_satz2_on_model("m=3 constructZ gadget", 3, OZ3, RZ3, UZ3)

    LA, RA, UA = build_m6_model("A")
    verify_satz1c_and_satz2_on_model("m=6 Option A r=(1,1,4), k=(1,1,0)", 6, LA, RA, UA)

    LB, RB, UB = build_m6_model("B")
    verify_satz1c_and_satz2_on_model("m=6 Option B r=(2,1,3), k=(1,1,0) [slack-0 with Z_0^ker != 0]", 6, LB, RB, UB)

    check_f3_counterexample()
    print("\nALL CHECKS PASSED.")


if __name__ == "__main__":
    main()
