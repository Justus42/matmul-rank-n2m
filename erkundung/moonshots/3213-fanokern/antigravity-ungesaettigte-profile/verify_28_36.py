#!/usr/bin/env python3
"""
Verification script for antigravity-ungesaettigte-profile:
  - Approach 1: Half-slice dimension bound d_j >= 5 + 2*k_j (r_j + 2*k_j <= 8)
    and Slack-0 rigidity in branch 28/36 (delta=10, g=10, t=5, e=0).
  - Approach 2: Exact inner-row slice rank dim(S_H) = 26, Shitov dual-code
    weight bounds on S_H^perp, and explicit 4xStrassen obstruction check.

Only uses Python standard library and reads the existing verifier files in
this directory's parent for cross-checks.
"""

import csv
import importlib.util
from itertools import product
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
# 1. All 48 (r_i, k_i) profiles and 220 (r_i, k_i, g_i) output profiles
# ---------------------------------------------------------------------------
def bpartition(n: int):
    for i in range(n + 1):
        for j in range(n - i + 1):
            yield i, j, n - i - j


def enumerate_profiles():
    profs = set()
    for r in bpartition(13):
        for k in product(range(6), repeat=3):
            if 2 <= sum(k) <= 5 and all(5 - b <= a <= 13 - 3 * b for a, b in zip(r, k)):
                profs.add(tuple(sorted(zip(r, k))))
    return sorted(profs, key=lambda x: (-sum(k for _, k in x), max(r for r, _ in x), x))


def check_profiles():
    print("=== 1. Branch 28/36 profiles: Theorem 1 (d_j >= 5 + 2*k_j) ===")
    profs = enumerate_profiles()
    assert len(profs) == 48

    # Cross-check exact order and entries against zweig-28-36-pruefer/profile.csv
    csv_path = PARENT / "zweig-28-36-pruefer" / "profile.csv"
    with csv_path.open(newline="", encoding="utf-8") as f:
        rows = list(csv.DictReader(f))
    assert len(rows) == 48
    for ix, (prof, row) in enumerate(zip(profs, rows)):
        assert int(row["ID"]) == ix
        assert eval(row["(r_i,k_i)"]) == prof
        assert int(row["K"]) == sum(k for _, k in prof)

    by_K = {K: {"total": 0, "killed": 0, "surv": 0} for K in (5, 4, 3, 2)}
    killed_list = []
    surv_list = []
    for ix, prof in enumerate(profs):
        K = sum(k for _, k in prof)
        slacks = [(13 - r) - (5 + 2 * k) for r, k in prof]
        by_K[K]["total"] += 1
        if min(slacks) < 0:
            by_K[K]["killed"] += 1
            killed_list.append((ix, prof, K, slacks))
        else:
            by_K[K]["surv"] += 1
            surv_list.append((ix, prof, K, slacks))

    print(f"Verified 48/48 profiles match {csv_path.relative_to(PARENT)}.")
    for K in (5, 4, 3, 2):
        s = by_K[K]
        print(f"  K={K}: total={s['total']:2d}, eliminated={s['killed']:2d}, surviving={s['surv']:2d}")
    print(f"  TOTAL: total=48, eliminated={len(killed_list)}, surviving={len(surv_list)}")
    assert len(killed_list) == 27 and len(surv_list) == 21
    assert by_K[5]["killed"] == 19 and by_K[5]["surv"] == 5
    assert by_K[4]["killed"] == 7 and by_K[4]["surv"] == 9
    assert by_K[3]["killed"] == 1 and by_K[3]["surv"] == 5
    assert by_K[2]["killed"] == 0 and by_K[2]["surv"] == 2
    # IDs 0..4 (exhaustively tested in zweig-28-36) are all eliminated:
    assert all(ix in {x[0] for x in killed_list} for ix in range(5))

    print("\nEliminated profiles (27):")
    for ix, prof, K, slacks in killed_list:
        print(f"  ID {ix:2d} (K={K}): {prof}, d={[13-r for r,_ in prof]}, slacks={slacks}")

    print("\nSurviving profiles (21):")
    for ix, prof, K, slacks in surv_list:
        print(f"  ID {ix:2d} (K={K}): {prof}, d={[13-r for r,_ in prof]}, slacks={slacks}")

    # Output profiles (r_j, k_j, g_j) with sum g_j = 10, g_j >= 2*k_j
    out_profs = set()
    out_killed = set()
    for prof in profs:
        r = [x[0] for x in prof]
        k = [x[1] for x in prof]
        for g0 in range(2 * k[0], 11):
            for g1 in range(2 * k[1], 11 - g0):
                g2 = 10 - g0 - g1
                if g2 >= 2 * k[2]:
                    triple = tuple(sorted(zip(r, k, (g0, g1, g2))))
                    out_profs.add(triple)
                    if any(13 - ri < 5 + 2 * ki for ri, ki, _ in triple):
                        out_killed.add(triple)
    assert len(out_profs) == 220 and len(out_killed) == 66
    print(f"\nOutput profiles (r_j, k_j, g_j): total={len(out_profs)}, eliminated={len(out_killed)}, surviving={len(out_profs)-len(out_killed)}")

    # Slack-0 rigidity check on the 5 surviving K=5 profiles
    print("\n=== 2. Slack-0 rigidity check on the 5 surviving K=5 profiles ===")
    for ix, prof, K, slacks in surv_list:
        if K != 5:
            continue
        assert sum(slacks) == 1 and slacks.count(0) == 2 and slacks.count(1) == 1
        r = [x[0] for x in prof]
        k = [x[1] for x in prof]
        s0 = [j for j in range(3) if slacks[j] == 0]
        print(f"  ID {ix:2d}: {prof}, slacks={slacks}, slack-0 colors={s0}")
        for i, j in ((s0[0], s0[1]), (s0[1], s0[0])):
            kk = 3 - i - j
            need = r[kk] + k[kk] - 5  # dim(R_kk / p_kk(U)), since color i has slack 0
            sj_max = (2 * (5 - k[j])) // 3
            cap = 2 * min(k[i], sj_max)
            tag = "TIGHT" if need == cap else ("KILL" if need > cap else "ok")
            print(f"    sender i={i} (k_i={k[i]}) -> receiver j={j} (k_j={k[j]}, s_j<={sj_max}) in R_{kk}: dim(R_{kk}/p(U))={need} <= cap={cap} [{tag}]")

    # Toy shared-helper model m=5, t=2, r=(1,1,3), k=(1,1,0)
    print("\n  Toy shared-helper test: m=5, t=2, r=(1,1,3), k=(1,1,0), d=(4,4,2):")
    t_toy, r_toy, k_toy = 2, (1, 1, 3), (1, 1, 0)
    slacks_toy = [(5 - r_toy[j]) - (t_toy + 2 * k_toy[j]) for j in range(3)]
    assert slacks_toy == [0, 0, 0]
    need_toy = r_toy[2] + k_toy[2] - t_toy  # 3 + 0 - 2 = 1
    s1_max = (2 * (t_toy - k_toy[1])) // 3  # floor(2/3) = 0
    cap_toy = 2 * min(k_toy[0], s1_max)     # 0
    assert need_toy == 1 and cap_toy == 0 and need_toy > cap_toy
    print(f"    slacks={slacks_toy}, sender i=0 -> receiver j=1 in R_2: need={need_toy} > cap={cap_toy} [ELIMINATED by Theorem 1B]")


# ---------------------------------------------------------------------------
# 2. Direct verification of intermediate subspace identities on explicit models
# ---------------------------------------------------------------------------
def build_m6_two_gadgets():
    """Two disjoint copies of constructZ (for K_0 and K_1) at m=6, t=2."""
    m = 6
    R = [1 << 3, 1 << 0, (1 << 1) | (1 << 2) | (1 << 4) | (1 << 5)]
    U = [(1 << 0) | (1 << 1), (1 << 3) | (1 << 4)]
    bb = [[1, 2, 3, 6, 7], [2, 6], [1]]
    top = [(25, 30), (), ()]
    AA = [[21, 20, 29, 4], [0, 0, 0, 2], [1, 1, 1, 1]]
    NN = [[0, 3, 5, 0, 4], [6, 4], [1]]

    def swap_A(a: int) -> int:
        res = 0
        for row in range(3):
            b0 = (a >> (2 * row)) & 1
            b1 = (a >> (2 * row + 1)) & 1
            res |= (b1 << (2 * row)) | (b0 << (2 * row + 1))
        return res

    L = []
    R0loc = [0, 1 << 0, 6 << 0]
    for j in range(3):
        for t_idx, b in enumerate(bb[j]):
            a = sum(1 << l for l in range(4) if (AA[j][l] >> t_idx) & 1) | ((j + 1) << 4)
            C = sum((3 << 0) << (slot * m) for slot, v in enumerate(top[j]) if (v >> t_idx) & 1) | (NN[j][t_idx] << (2 * m))
            L.append(pr.Term(j, a, pr.right(j, b, R0loc, m), C))
    R1loc = [1 << 3, 0, 6 << 3]
    for j in range(3):
        j2 = 1 - j if j < 2 else 2
        for t_idx, b in enumerate(bb[j]):
            a = swap_A(sum(1 << l for l in range(4) if (AA[j][l] >> t_idx) & 1) | ((j + 1) << 4))
            C = sum((3 << 3) << (slot * m) for slot, v in enumerate(top[j]) if (v >> t_idx) & 1) | (NN[j][t_idx] << (3 + 2 * m))
            L.append(pr.Term(j2, a, pr.right(j2, b << 3, R1loc, m), C))

    # Verify full Brent on L_N x B and L_H x (F2^2 tensor U)
    for l in range(6):
        A = 1 << l
        if l >= 4:
            for b in range(2 * m):
                assert pr.evaluate(L, A, 1 << b) == pr.brent(A, 1 << b, m)
        for u in U:
            for B in (u, u << m):
                assert pr.evaluate(L, A, B) == pr.brent(A, B, m)
    return L, R, U


def verify_theorems_on_model(name: str, m: int, L, R, U, exact_G_eq_HU: bool = True):
    t_dim = len(U)
    mask_H = (1 << (2 * m)) - 1
    print(f"\n--- Model: {name} (m={m}, t={t_dim}, |L|={len(L)}, G=H*U:{exact_G_eq_HU}) ---")

    # Basis of {A_H : A_H * xi_j = 0} for each color j:
    # A_H has rows 0 (bits 0,1) and 1 (bits 2,3). xi_j = j+1 in {1,2,3}.
    # Vector lam_j orthogonal to xi_j: xi_0=(1,0)->lam=(0,1)=2; xi_1=(0,1)->lam=(1,0)=1; xi_2=(1,1)->lam=(1,1)=3.
    lam_orth = [2, 1, 3]
    K_dims = []
    for j in range(3):
        J_all = [x for x in L if x.j == j]
        d_j = m - R[j].bit_count()
        g_j = rk(x.out & mask_H for x in J_all)
        assert len(J_all) == d_j + g_j
        assert rk(x.out for x in J_all) == len(J_all)

        # Kernel K_j = {u in span(U) : u & R[j] == 0}
        U_span = [0]
        for u in U:
            U_span += [v ^ u for v in U_span]
        K_vecs = [u for u in U_span if u and (u & R[j]) == 0]
        k_j = rk(K_vecs)
        K_dims.append(k_j)

        A0 = lam_orth[j]         # row 0 = lam_j, row 1 = 0
        A1 = lam_orth[j] << 2    # row 0 = 0, row 1 = lam_j

        # Partition T_j into I_j and S_0, S_1, S_2
        I_j = [x for x in J_all if dot(x.left, A0) == 0 and dot(x.left, A1) == 0]
        T_minus_I = [x for x in J_all if x not in I_j]
        S0 = [x for x in T_minus_I if dot(x.left, A0) == 1 and dot(x.left, A1) == 0]
        S1 = [x for x in T_minus_I if dot(x.left, A0) == 0 and dot(x.left, A1) == 1]
        S2 = [x for x in T_minus_I if dot(x.left, A0) == 1 and dot(x.left, A1) == 1]
        assert len(S0) + len(S1) + len(S2) == len(T_minus_I)

        X_outs = [x.out for x in I_j]
        Z_outs = [x.out for x in T_minus_I]
        NY_outs = [(1 << col) << (2 * m) for col in range(m) if not ((R[j] >> col) & 1)]
        assert len(NY_outs) == d_j

        dim_piH_X = rk(v & mask_H for v in X_outs)
        dim_piH_Z = rk(v & mask_H for v in Z_outs)
        dim_NX = intersect_dim(X_outs, NY_outs)
        dim_NZ = intersect_dim(Z_outs, NY_outs)

        # Claim 2, 3, 4 checks:
        assert dim_piH_X >= 2 * k_j
        assert dim_NX == len(I_j) - dim_piH_X
        assert dim_NZ == len(T_minus_I) - dim_piH_Z
        if exact_G_eq_HU:
            assert dim_piH_Z == g_j
            assert dim_NZ == d_j - len(I_j)
        else:
            assert dim_piH_Z >= 2 * k_j

        # Check W_j^half = {p_i(u) + p_k(u) : u in U} = {u & ~R[j] : u in U}
        W_half = [u & ~R[j] for u in U]
        assert rk(W_half) == t_dim

        # Check Z_j^half = {z in Y_j : T_j^H(A0, z) == 0 and T_j^H(A1, z) == 0}
        Y_cols = [1 << col for col in range(m) if not ((R[j] >> col) & 1)]
        # Build linear map z -> (T_j^H(A0, z), T_j^H(A1, z))
        cols_img = []
        for y in Y_cols:
            B_y = pr.beta(j, y, m)
            h0 = pr.evaluate(J_all, A0, B_y) & mask_H
            h1 = pr.evaluate(J_all, A1, B_y) & mask_H
            cols_img.append(h0 | (h1 << (2 * m)))
        ker_masks = pr.lin_kernel(cols_img)
        Z_half = []
        for km in ker_masks:
            z = 0
            for idx, y in enumerate(Y_cols):
                if (km >> idx) & 1:
                    z ^= y
            Z_half.append(z)
        assert rk(Z_half) == len(Z_half)
        # Verify W_half subset Z_half
        Z_half_basis = lin_basis(Z_half)
        for w in W_half:
            assert in_span(w, Z_half_basis)

        # Verify Theorem 1: dim(Z_half) + dim(pi_H(X')) <= d_j + (g_j - dim_piH_Z),
        # which simplifies to dim(Z_half) + dim(pi_H(X')) <= d_j when G = H tensor U.
        assert len(Z_half) + dim_piH_X <= d_j + (g_j - dim_piH_Z)
        if exact_G_eq_HU:
            assert len(Z_half) + dim_piH_X <= d_j
            assert t_dim + 2 * k_j <= d_j

        slack = d_j - (t_dim + 2 * k_j)
        extra_msg = ""
        if exact_G_eq_HU and slack == 0 and g_j == 2 * k_j:
            # Verify Theorem 1B (Slack-0 rigidity) identities:
            V0 = [x.out for x in S0]
            V1 = [x.out for x in S1]
            V2 = [x.out for x in S2]
            n0 = intersect_dim(V0, NY_outs)
            n1 = intersect_dim(V1, NY_outs)
            n2 = intersect_dim(V2, NY_outs)
            assert n0 + n1 + n2 == dim_NZ
            q0 = rk(v & mask_H for v in V0)
            q1 = rk(v & mask_H for v in V1)
            q2 = rk(v & mask_H for v in V2)
            assert q0 + q1 + q2 == g_j
            assert dim_NX + dim_NZ == t_dim
            extra_msg = f" [slack=0 verified: N_Z={n0}+{n1}+{n2}, G_j={q0}+{q1}+{q2}]"

        print(f"  color {j}: d={d_j}, g={g_j}, k={k_j}, |I|={len(I_j)}, dim(Z_half)={len(Z_half)}, dim(piH X')={dim_piH_X}, slack={slack}{extra_msg}")

    # Verify Theorem 2A (dim S_H = 2*m) and S_N relation on W = complement of U
    W = []
    for b in range(m):
        v = 1 << b
        if rk(U + W + [v]) > len(U + W):
            W.append(v)
    e = 2 * len(W)
    def slices(outs):
        res = []
        for o in outs:
            x = 0
            for a in range(4):
                for b in range(e):
                    B = W[b % len(W)] << (m * (b // len(W)))
                    c = pr.brent(1 << a, B, m) ^ pr.evaluate(L, 1 << a, B)
                    x |= ((c >> o) & 1) << (e * a + b)
            res.append(x)
        return res
    SH = slices(range(2 * m))
    SN = slices(range(2 * m, 3 * m))
    rk_SH = rk(SH)
    rk_SN = rk(SN)
    rk_Sall = rk(SH + SN)
    assert rk_SH == 2 * m
    print(f"  Residual slices: dim(S_H)={rk_SH}/{2*m} (exact!), dim(S_N)={rk_SN}/{m}, dim(S_H+S_N)={rk_Sall}/{3*m}, dim(S_N/(S_N cap S_H))={rk_Sall - rk_SH}")


# ---------------------------------------------------------------------------
# 3. Approach 2: Shitov dual-code weight bounds & 4xStrassen check
# ---------------------------------------------------------------------------
def check_approach2_inner():
    print("\n=== 4. Approach 2: Inner residual tensor <2,2,8>, Shitov bounds, and 4xStrassen ===")
    # Shitov bound for quotient of <2,2,8> by g' dims (with t' <= g'//2):
    # 2 * r_rem >= 7*8 - 3*g' - t' = 56 - 3*g' - g'//2
    for m_prime in range(1, 7):
        # For a 1-dim dual codeword of weight w = m_prime: g' <= w - 1
        g1 = m_prime - 1
        rhs1 = 56 - 3 * g1 - (g1 // 2)
        lhs1 = 2 * (28 - m_prime)
        ok1 = lhs1 >= rhs1
        # For a 2-dim dual code with union support size m_prime: g' <= m_prime - 2
        if m_prime >= 2:
            g2 = m_prime - 2
            rhs2 = 56 - 3 * g2 - (g2 // 2)
            lhs2 = 2 * (28 - m_prime)
            ok2 = lhs2 >= rhs2
        else:
            ok2 = False
        print(f"  m'={m_prime}: 1-dim (g'<={g1}) 2*(28-m')={lhs1} vs {rhs1} -> {'ok' if ok1 else 'IMPOSSIBLE'}; "
              f"2-dim (g'<={max(0, m_prime-2)}) {lhs1} vs {rhs2 if m_prime>=2 else '-'} -> {'ok' if ok2 else 'IMPOSSIBLE'}")
    # Verify sharp thresholds: 1-dim min weight >= 3, 2-dim min support >= 5
    assert 2 * (28 - 2) < 56 - 3 * 1 - 0  # weight 2 impossible
    assert 2 * (28 - 3) >= 56 - 3 * 2 - 1  # weight 3 allowed
    assert 2 * (28 - 4) < 56 - 3 * 2 - 1  # support 4 impossible
    assert 2 * (28 - 5) >= 56 - 3 * 3 - 1  # support 5 allowed

    # Build exact 4xStrassen decomposition of <2,2,8> over F_2:
    # Single Strassen for <2,2,2> over F_2:
    # A bits: a00=1, a01=2, a10=4, a11=8
    # B bits (2x2): b00=1, b01=2, b10=4, b11=8
    # C bits (2x2): c00=1, c01=2, c10=4, c11=8
    strassen_terms = [
        (1 | 8, 1 | 8, 1 | 8),       # P1 = (a00+a11)(b00+b11) -> c00, c11
        (4 | 8, 1,     4 | 8),       # P2 = (a10+a11)b00       -> c10, c11
        (1,     2 | 8, 2 | 8),       # P3 = a00(b01+b11)       -> c01, c11
        (8,     4 | 1, 1 | 4),       # P4 = a11(b10+b00)       -> c00, c10
        (1 | 2, 8,     1 | 2),       # P5 = (a00+a01)b11       -> c00, c01
        (4 | 1, 1 | 2, 8),           # P6 = (a10+a00)(b00+b01) -> c11
        (2 | 8, 4 | 8, 1),           # P7 = (a01+a11)(b10+b11) -> c00
    ]
    # Verify single Strassen computes <2,2,2> over F_2
    for a in range(4):
        for b in range(4):
            A = 1 << a
            B = 1 << b
            got = 0
            for al, be, co in strassen_terms:
                if dot(al, A) and dot(be, B):
                    got ^= co
            # expected AB for 2x2:
            b0, b1 = B & 3, B >> 2
            exp = ((b0 if A & 1 else 0) ^ (b1 if A & 2 else 0)) | (((b0 if A & 4 else 0) ^ (b1 if A & 8 else 0)) << 2)
            assert got == exp

    # Build 4xStrassen output matrix (16 slices x 28 terms)
    # In block r in {0,1,2,3}, outputs are 4*r + {0,1,2,3}, terms are 7*r + {0..6}.
    slices_28 = []
    for block in range(4):
        for out_bit in range(4):
            row = 0
            for t_idx, (_, _, co) in enumerate(strassen_terms):
                if (co >> out_bit) & 1:
                    row |= 1 << (7 * block + t_idx)
            slices_28.append(row)
    assert rk(slices_28) == 16

    # Dual code (Sigma_<2,2,8>)^perp in F_2^28 (dimension 12):
    # Each block has 3 dual codewords of weights 3,3,3,4,4,4,7 (min weight 3).
    dual_block = pr.lin_kernel([
        sum(((slices_28[o] >> s) & 1) << o for o in range(4))
        for s in range(7)
    ])
    assert len(dual_block) == 3
    block_code = [0]
    for v in dual_block:
        block_code += [x ^ v for x in block_code]
    weights = sorted(x.bit_count() for x in block_code if x)
    print(f"  Single Strassen [7,3] dual code nonzero weights: {weights}")
    assert weights == [3, 3, 3, 4, 4, 4, 7]

    # Pick two weight-3 dual codewords from blocks 0 and 1 to define a codim-2 subspace S_H:
    w3 = next(x for x in block_code if x.bit_count() == 3)
    psi1 = w3
    psi2 = w3 << 7
    assert all(dot(psi1, row) == 0 and dot(psi2, row) == 0 for row in slices_28)
    union_supp = (psi1 | psi2).bit_count()
    in_SH = 28 - union_supp
    print(f"  4xStrassen example S_H = ker(psi1) cap ker(psi2) (dim 26, Sigma subset S_H):")
    print(f"    nonzero dual weights = ({psi1.bit_count()}, {psi2.bit_count()}, {(psi1^psi2).bit_count()}), "
          f"union support = {union_supp}, basis terms in S_H = {in_SH}/28")
    assert union_supp == 6 and in_SH == 22


def main():
    check_profiles()

    print("\n=== 3. Subspace-identity verification on explicit outer models ===")
    O3, R3, U3 = pr.construct(3, 1, [])
    verify_theorems_on_model("m=3 full rank-15 (8/7)", 3, O3, R3, U3)

    OZ3, RZ3, UZ3 = pr.constructZ(3, 1, [])
    verify_theorems_on_model("m=3 constructZ gadget (slack 0 in colors 0,2)", 3, OZ3, RZ3, UZ3)

    L6, R6, U6 = build_m6_two_gadgets()
    verify_theorems_on_model("m=6 two disjoint gadgets r=(1,1,4), k=(1,1,0)", 6, L6, R6, U6)

    for k, extra, label in [
        (4, [1, 2, 4], "m=13 partial (37,4)"),
        (3, [1, 2, 4, 5, 7, 8], "m=13 partial (38,3)"),
        (4, [1, 2, 4, 5], "m=13 partial (38,4)"),
    ]:
        L13, R13, U13 = pr.constructZ(13, k, extra)
        verify_theorems_on_model(label, 13, L13, R13, U13, exact_G_eq_HU=False)

    check_approach2_inner()
    print("\nALL CHECKS PASSED.")


if __name__ == "__main__":
    main()
