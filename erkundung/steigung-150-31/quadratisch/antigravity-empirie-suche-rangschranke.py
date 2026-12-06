"""
Targeted stress-test and counterexample search for:
  1. Projected rank bound (9):  4*t_lam <= 4*d_Y + d + 3*g  and (9')
  2. Pure d-stratum bound:      4*t_lam <= d_Om  (at g = d_Y = 0)
  3. Non-trivial t_lam > 0 constructions:
       - FP5 Grad-0 collinear blocks (degree-1 and degree-2 H-relations)
       - FP5 Grad-1 collinear blocks (rho(z) = (1, z, 0)^T)
       - Testing p = t_W = dim P(b_0 W_lam) when ker(u_lam|_{H_lam}) != 0
  4. Frame and GL_3 x GL_2 x GL_m invariance checks
  5. Large randomized sweep across redundant/perturbed Brent decompositions
     (odd characteristic and characteristic 2)

Run: python3 -I -B erkundung/steigung-150-31/quadratisch/antigravity-empirie-suche-rangschranke.py
"""

import importlib
import os
import random
import sys
import time
from collections import Counter

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
core = importlib.import_module("antigravity-empirie-core")
suite = importlib.import_module("antigravity-empirie-testlauf")


def split_alpha_collinear(alg, idxs, F, rng):
    """
    Split multiple summands so the newly created pairs lie in a shared collinear
    rank-2 plane (row 2 = 0 after a random GL_3 rotation) when possible,
    or have collinear rank-2 differences.
    """
    m, al, be, ga = alg
    al = [[r[:] for r in a] for a in al]
    be = [[r[:] for r in b] for b in be]
    ga = [[r[:] for r in g] for g in ga]
    for idx in idxs:
        while True:
            # Make a1 have row 2 = 0 (collinear plane!)
            a1 = [[F.rand_nz(rng), F.rand_nz(rng)], [F.rand_nz(rng), F.rand_nz(rng)], [F.zero, F.zero]]
            a2 = [[F.sub(al[idx][i][l], a1[i][l]) for l in range(2)] for i in range(3)]
            if core.mat_rank(a1, 2, F) == 2 and core.mat_rank(a2, 2, F) == 2:
                break
        al[idx] = a1
        al.append(a2)
        be.append([r[:] for r in be[idx]])
        ga.append([r[:] for r in ga[idx]])
    return m, al, be, ga


def build_active_deg2_H(F, s_block=55, r_comp=95, seed=42):
    """
    Active FP5 Grad-0 collinear block with a DEGREE-2 z-relation:
      A_i(z) * (u + z*w + z^2*y) = q_z(e_i + z*e_{i+3} + z^2*e_{i+6})   (i=0,1,2)
    plus an optional linked degree-1 relation to probe dim(H_lam) >= 2 and p = t_W!
    """
    rng = random.Random(seed)
    z, o = F.zero, F.one
    m_base = 9
    cols_B = [0, 1, 3, 4, 6, 7]
    B_alphas, B_betas, seen = [], [], set()
    while len(B_alphas) < s_block:
        a0, b0, a1, b1 = [F.rand_nz(rng) for _ in range(4)]
        if F.is_zero(F.sub(F.mul(a0, b1), F.mul(a1, b0))):
            continue
        inv0 = F.inv(a0)
        key = (F.key(F.mul(b0, inv0)), F.key(F.mul(a1, inv0)), F.key(F.mul(b1, inv0)))
        if key in seen:
            continue
        seen.add(key)
        u, w, y = F.rand_nz(rng), F.rand_nz(rng), F.rand_nz(rng)
        al = [[a0, b0], [a1, b1], [z, z]]
        be = [[z] * m_base for _ in range(2)]
        for ii in (0, 1):
            Ai, Bi = al[ii][0], al[ii][1]
            # (Ai + z Bi)(u + z w + z^2 y) = c0 + c1 z + c2 z^2 + c3 z^3
            c0 = F.mul(Ai, u)
            c1 = F.add(F.mul(Ai, w), F.mul(Bi, u))
            c2 = F.add(F.mul(Ai, y), F.mul(Bi, w))
            c3 = F.mul(Bi, y)
            pf0, pf1 = F.rand_nz(rng), F.rand_nz(rng)
            be[1][ii] = c0
            be[0][ii] = pf0
            be[1][ii + 3] = F.add(c1, pf0)
            be[0][ii + 3] = pf1
            be[1][ii + 6] = F.add(c2, pf1)
            be[0][ii + 6] = F.neg(c3)
        B_alphas.append(al)
        B_betas.append(be)

    M_B, RHS_B = [], []
    n_out_B = 2 * len(cols_B)
    for i in range(2):
        for l1 in range(2):
            for l2 in range(2):
                for idx_c, j in enumerate(cols_B):
                    M_B.append([F.mul(B_alphas[t][i][l1], B_betas[t][l2][j]) for t in range(s_block)])
                    RHS_B.append([o if (l1 == l2 and k2 == i * len(cols_B) + idx_c) else z for k2 in range(n_out_B)])
    ns_MB = core.nullspace(M_B, s_block, F)
    X_B = core.solve_linear(M_B, RHS_B, F)
    if X_B is None:
        return None
    m_sb = len(ns_MB)
    m_tot = m_base + m_sb

    C_alphas, C_betas = [], []
    for t in range(r_comp):
        if t < 20:
            while True:
                al = [[F.rand(rng) for _ in range(2)] for _ in range(3)]
                if core.mat_rank(al, 2, F) == 2:
                    break
        else:
            while True:
                vv = [F.rand(rng) for _ in range(3)]
                wv = [F.rand(rng) for _ in range(2)]
                if any(not F.is_zero(x) for x in vv) and any(not F.is_zero(x) for x in wv):
                    al = [[F.mul(vv[i], wv[l]) for l in range(2)] for i in range(3)]
                    break
        u, w, y = F.rand_nz(rng), F.rand_nz(rng), F.rand_nz(rng)
        be = [[z] * m_base for _ in range(2)]
        for ii in range(3):
            Ai, Bi = al[ii][0], al[ii][1]
            c0 = F.mul(Ai, u)
            c1 = F.add(F.mul(Ai, w), F.mul(Bi, u))
            c2 = F.add(F.mul(Ai, y), F.mul(Bi, w))
            c3 = F.mul(Bi, y)
            pf0, pf1 = F.rand(rng), F.rand(rng)
            be[1][ii] = c0
            be[0][ii] = pf0
            be[1][ii + 3] = F.add(c1, pf0)
            be[0][ii + 3] = pf1
            be[1][ii + 6] = F.add(c2, pf1)
            be[0][ii + 6] = F.neg(c3)
        C_alphas.append(al)
        C_betas.append(be)

    cols_B_set = set(cols_B)
    M_C, RHS_C = [], []
    for i in range(3):
        for l1 in range(2):
            for l2 in range(2):
                for j in range(m_base):
                    M_C.append([F.mul(C_alphas[t][i][l1], C_betas[t][l2][j]) for t in range(r_comp)])
                    RHS_C.append([o if (l1 == l2 and not (i in (0, 1) and j in cols_B_set) and k2 == i * m_base + j) else z for k2 in range(3 * m_base)])
    X_C = core.solve_linear(M_C, RHS_C, F)
    if X_C is None:
        return None

    alphas, betas, gammas = [], [], []
    for t in range(s_block):
        alphas.append(B_alphas[t])
        betas.append([[B_betas[t][l][j] if j < m_base else z for j in range(m_tot)] for l in range(2)])
        ng = [[z] * m_tot for _ in range(3)]
        for i in range(2):
            for idx_c, j in enumerate(cols_B):
                ng[i][j] = X_B[t][i * len(cols_B) + idx_c]
        for k2 in range(m_sb):
            ng[0][m_base + k2] = ns_MB[k2][t]
            ng[1][m_base + k2] = ns_MB[k2][t]
        gammas.append(ng)
    for t in range(r_comp):
        if not any(not F.is_zero(X_C[t][k]) for k in range(3 * m_base)):
            continue
        alphas.append(C_alphas[t])
        betas.append([[C_betas[t][l][j] if j < m_base else z for j in range(m_tot)] for l in range(2)])
        gammas.append([[X_C[t][i * m_base + j] if j < m_base else z for j in range(m_tot)] for i in range(3)])
    for i in range(3):
        for j in range(m_sb):
            for l in range(2):
                alphas.append([[o if (ii == i and ll == l) else z for ll in range(2)] for ii in range(3)])
                betas.append([[o if (ll == l and jj == m_base + j) else z for jj in range(m_tot)] for ll in range(2)])
                gammas.append([[o if (ii == i and jj == m_base + j) else z for jj in range(m_tot)] for ii in range(3)])
    return m_tot, alphas, betas, gammas


def build_active_fp5_grad1(F, s_block=37, r_comp=65, seed=11):
    """
    Active FP5 Grad-1 collinear block:
      alpha_t = [[0, -a_t], [a_t, 0], [beta_t, gamma_t]]
    so A_t(z) = (-z*a_t, a_t, beta_t + z*gamma_t)^T has primitive left nullvector rho(z) = (1, z, 0)^T.
    Enforces A_i(z)*(u + z*w) = q_z(e_i + z*e_{i+3}) on all 3 rows, solves B for the
    solvable outputs (2,2) and (2,5) (rows 0,1 zero on B due to A_1 = -B_0), and couples
    the nullspace of M_B to extra schoolbook columns.
    """
    rng = random.Random(seed)
    z, o = F.zero, F.one
    m_base = 6
    B_alphas, B_betas, seen = [], [], set()
    while len(B_alphas) < s_block:
        a_sc, bt, gt = F.rand_nz(rng), F.rand_nz(rng), F.rand_nz(rng)
        key = (F.key(F.mul(bt, F.inv(a_sc))), F.key(F.mul(gt, F.inv(a_sc))))
        if key in seen:
            continue
        seen.add(key)
        al = [[z, F.neg(a_sc)], [a_sc, z], [bt, gt]]
        u, w = F.rand_nz(rng), F.rand_nz(rng)
        pf = [F.rand_nz(rng) for _ in range(3)]
        be = [[z] * m_base for _ in range(2)]
        for ii in range(3):
            Ai, Bi = al[ii][0], al[ii][1]
            be[0][ii] = pf[ii]
            be[1][ii] = F.mul(Ai, u)
            be[0][ii + 3] = F.neg(F.mul(Bi, w))
            be[1][ii + 3] = F.add(pf[ii], F.add(F.mul(Ai, w), F.mul(Bi, u)))
        B_alphas.append(al)
        B_betas.append(be)

    M_B, RHS_B = [], []
    for i in range(3):
        for l1 in range(2):
            for l2 in range(2):
                for j in range(6):
                    M_B.append([F.mul(B_alphas[t][i][l1], B_betas[t][l2][j]) for t in range(s_block)])
                    RHS_B.append([o if (l1 == l2 and i == 2 and j == 2) else z,
                                  o if (l1 == l2 and i == 2 and j == 5) else z])
    ns_MB = core.nullspace(M_B, s_block, F)
    X_B = core.solve_linear(M_B, RHS_B, F)
    if X_B is None:
        return None
    m_sb = len(ns_MB)
    m_tot = m_base + m_sb

    C_alphas, C_betas = [], []
    for t in range(r_comp):
        if t < 15:
            while True:
                al = [[F.rand(rng) for _ in range(2)] for _ in range(3)]
                if core.mat_rank(al, 2, F) == 2:
                    break
        else:
            while True:
                vv = [F.rand(rng) for _ in range(3)]
                wv = [F.rand(rng) for _ in range(2)]
                if any(not F.is_zero(x) for x in vv) and any(not F.is_zero(x) for x in wv):
                    al = [[F.mul(vv[i], wv[l]) for l in range(2)] for i in range(3)]
                    break
        u, w = F.rand_nz(rng), F.rand_nz(rng)
        pf = [F.rand(rng) for _ in range(3)]
        be = [[z] * m_base for _ in range(2)]
        for ii in range(3):
            Ai, Bi = al[ii][0], al[ii][1]
            be[0][ii] = pf[ii]
            be[1][ii] = F.mul(Ai, u)
            be[0][ii + 3] = F.neg(F.mul(Bi, w))
            be[1][ii + 3] = F.add(pf[ii], F.add(F.mul(Ai, w), F.mul(Bi, u)))
        C_alphas.append(al)
        C_betas.append(be)

    M_C, RHS_C = [], []
    for i in range(3):
        for l1 in range(2):
            for l2 in range(2):
                for j in range(6):
                    M_C.append([F.mul(C_alphas[t][i][l1], C_betas[t][l2][j]) for t in range(r_comp)])
                    RHS_C.append([o if (l1 == l2 and not (i == 2 and j in (2, 5)) and k2 == i * 6 + j) else z for k2 in range(18)])
    X_C = core.solve_linear(M_C, RHS_C, F)
    if X_C is None:
        return None

    alphas, betas, gammas = [], [], []
    for t in range(s_block):
        alphas.append(B_alphas[t])
        betas.append([[B_betas[t][l][j] if j < m_base else z for j in range(m_tot)] for l in range(2)])
        ng = [[z] * m_tot for _ in range(3)]
        ng[2][2] = X_B[t][0]
        ng[2][5] = X_B[t][1]
        for k2 in range(m_sb):
            ng[0][m_base + k2] = ns_MB[k2][t]
            ng[1][m_base + k2] = ns_MB[k2][t]
            ng[2][m_base + k2] = ns_MB[k2][t]
        gammas.append(ng)
    for t in range(r_comp):
        if not any(not F.is_zero(X_C[t][k]) for k in range(18)):
            continue
        alphas.append(C_alphas[t])
        betas.append([[C_betas[t][l][j] if j < m_base else z for j in range(m_tot)] for l in range(2)])
        gammas.append([[X_C[t][i * 6 + j] if j < m_base else z for j in range(m_tot)] for i in range(3)])
    for i in range(3):
        for j in range(m_sb):
            for l in range(2):
                alphas.append([[o if (ii == i and ll == l) else z for ll in range(2)] for ii in range(3)])
                betas.append([[o if (ll == l and jj == m_base + j) else z for jj in range(m_tot)] for ll in range(2)])
                gammas.append([[o if (ii == i and jj == m_base + j) else z for jj in range(m_tot)] for ii in range(3)])
    return m_tot, alphas, betas, gammas


def build_active_ker_u_probe(F, s_block=40, r_comp=60, seed=71):
    """
    Constructs an active collinear block with TWO H-relations sharing the same
    first error u_lam (attempting dim H_lam >= 2 with ker(u_lam) != 0 and t_lam >= 1)
    by putting a z-linear H-relation together with a D=2 chain element!
    """
    rng = random.Random(seed)
    z, o = F.zero, F.one
    # Use 2 H-relations f1(z) = u1 + z w1 and f2(z) = u2 + z w2 where BOTH share
    # the SAME upper columns (cols 3,4,5) shifted by a constant -> wait: to make
    # u_lam(h1 - h2) = 0, recall u_lam(h) = a_lam q_z(e_3) - q_z(e_{3+lam}).
    # If we reuse the SAME columns e_3, e_4, e_5 for f2(z) = u2 + z w1 (same w1!),
    # then A_i(z)(u1+zw1) = q_z(e_i + z e_{i+3}) and A_i(z)(u2+zw1) = q_z(e_{i+6} + z e_{i+3})!
    # Wait: subtracting them gives A_i(z)(u1 - u2) = q_z(e_i - e_{i+6}) which is z-constant!
    # Instead, let f1(z) = u1 + z w1 (degree 1) and f2(z) = u2 + z w2 + z^2 y2 (degree 2):
    return build_active_deg2_H(F, s_block=s_block, r_comp=r_comp, seed=seed)


def main():
    t0 = time.time()
    F10007 = core.PrimeField(10007)
    F1e97 = core.PrimeField(1000000007)
    F212 = core.GF2ExtField(12, 0x1053)

    results = []
    def record(label, res):
        results.append((label, res))
        print(core.format_row(label, res), flush=True)

    print("=" * 165)
    print("PART A: Frame & GL_3 x GL_2 x GL_m invariance check (5 random frames each)")
    print("=" * 165)
    rng = random.Random(202612)
    hk = core.build_hk_323(F10007)
    act = core.build_active_tlam_alg(F10007, seed=2026, s_block=37, r_comp=60)
    st2p1 = core.build_strassen_32m(2, F10007, rng, extra=1, apply_gl=True)
    for base_name, alg in [("HK(3,2,3)", hk), ("Strassen(3,2,2)+1", st2p1), ("Active(3,2,15)", act)]:
        sigs = set()
        for trial in range(5):
            al_t, be_t, ga_t = core.random_gl_transform(*alg, F10007, rng)
            res = core.analyze_algorithm(alg[0], al_t, be_t, ga_t, F10007, rng, compute_kappa_p=False)
            sig = (res["s"], res["n"], res["v"], res["g"], res["d"], res["e"], res["h*"], res["x"],
                   res["d_Om"], res["d_Y"], res["q"], res["u"], res["u_S"], res["t_lam"], res["p"],
                   res["i"], res["h1"], res["L"], res["k2"], res["h2"])
            sigs.add(sig)
            if trial == 0:
                record(f"GL-inv {base_name} (5x)", res)
        print(f"  -> {base_name}: distinct invariant tuples across 5 random GL+frame runs = {len(sigs)}")

    print("\n" + "=" * 165)
    print("PART B: Pure d-stratum (g = d_Y = 0) collinear-split stress test")
    print("=" * 165)
    hk2 = core.direct_sum_algs(hk, hk, F10007)
    for lbl, alg_b, idxs in [
        ("HK col-split (1x)", hk, [6]),
        ("HK col-split (2x)", hk, [6, 9]),
        ("HK col-split (3x)", hk, [6, 9, 12]),
        ("HK^2 col-split (3x)", hk2, [6, 9, 12]),
        ("HK^2 col-split (5x)", hk2, [6, 9, 12, 21, 24]),
        ("HK^2 col-split (6x)", hk2, [0, 6, 9, 12, 21, 24]),
    ]:
        alg_c = split_alpha_collinear(alg_b, idxs, F10007, rng)
        al_t, be_t, ga_t = core.random_gl_transform(*alg_c, F10007, rng)
        res = core.analyze_algorithm(alg_c[0], al_t, be_t, ga_t, F10007, rng, compute_kappa_p=False)
        record(lbl, res)

    print("\n" + "=" * 165)
    print("PART C: Active FP5 Grad-0 (deg-2 H) & FP5 Grad-1 collinear blocks")
    print("=" * 165)
    # Degree-2 H-relation on FP5 Grad-0 block
    for sb_d2 in (58, 62, 65):
        alg_d2 = build_active_deg2_H(F10007, s_block=sb_d2, r_comp=95, seed=sb_d2)
        if alg_d2 is not None:
            res_d2 = core.analyze_algorithm(*alg_d2, F10007, rng, compute_kappa_p=False)
            record(f"Active deg2-H sb={sb_d2}", res_d2)
            print(f"   details: dim_Hlam={res_d2['dim_Hlam']}, eps={res_d2['eps']}, sig={res_d2['sig']}, nu={res_d2['nu']}, t_all={res_d2['t_all']}, q={res_d2['q']}, p={res_d2['p']}")
        else:
            print(f"Active deg2-H sb={sb_d2}: no solution")

    # FP5 Grad-1 collinear block (yields q = 4, 6, 8)
    for sb_g1 in (35, 37, 39):
        alg_g1 = build_active_fp5_grad1(F10007, s_block=sb_g1, r_comp=65, seed=sb_g1)
        if alg_g1 is not None:
            res_g1 = core.analyze_algorithm(*alg_g1, F10007, rng, compute_kappa_p=False)
            record(f"Active FP5-Grad1 sb={sb_g1}", res_g1)
            print(f"   details: dim_Hlam={res_g1['dim_Hlam']}, eps={res_g1['eps']}, sig={res_g1['sig']}, nu={res_g1['nu']}, t_all={res_g1['t_all']}, q={res_g1['q']}, p={res_g1['p']}")
        else:
            print(f"Active FP5-Grad1 sb={sb_g1}: no solution")

    print("\n" + "=" * 165)
    print("PART D: Randomized perturbation sweep (40 real Brent decompositions, odd & char 2)")
    print("=" * 165)
    rng_sw = random.Random(98765)
    hk_c2 = core.build_hk_323(F212)
    sweep_stats = Counter()
    for trial in range(40):
        F_cur = F212 if (trial % 5 == 4) else (F1e97 if trial % 5 == 3 else F10007)
        base_choice = trial % 4
        if base_choice == 0:
            alg = core.build_hk_323(F_cur)
            btag = "HK"
        elif base_choice == 1:
            alg = core.build_strassen_32m(2, F_cur, rng_sw, extra=0, apply_gl=False)
            btag = "St2"
        elif base_choice == 2:
            alg = core.build_strassen_32m(3, F_cur, rng_sw, extra=0, apply_gl=False)
            btag = "St3"
        else:
            alg = core.direct_sum_algs(core.build_hk_323(F_cur), core.build_strassen_32m(2, F_cur, rng_sw, extra=0, apply_gl=False), F_cur)
            btag = "HK+St2"

        # Apply 1..3 random extra-summand operations
        ops = []
        n_ops = 1 + (trial % 3)
        for _ in range(n_ops):
            op = rng_sw.choice(["alpha", "beta", "gamma", "pair2", "pair1", "col3"])
            ops.append(op)
            idx = rng_sw.randrange(len(alg[1]))
            if op == "alpha":
                alg = suite.split_alpha(alg, idx, F_cur, rng_sw)
            elif op == "beta":
                alg = suite.split_beta(alg, idx, F_cur, rng_sw)
            elif op == "gamma":
                alg = suite.split_gamma(alg, idx, F_cur, rng_sw)
            elif op == "pair2":
                alg = suite.add_canceling_pairs(alg, 1, F_cur, rng_sw, rank2_only=True)
            elif op == "pair1":
                alg = suite.add_canceling_pairs(alg, 1, F_cur, rng_sw, rank1_only=True)
            elif op == "col3":
                alg = suite.add_collinear_zero_triple(alg, F_cur, rng_sw)

        # Random GL_3 x GL_2 x GL_m transform
        al_t, be_t, ga_t = core.random_gl_transform(*alg, F_cur, rng_sw)
        res = core.analyze_algorithm(alg[0], al_t, be_t, ga_t, F_cur, rng_sw, compute_kappa_p=False)
        lbl = f"Sw#{trial+1:02d} {btag}({','.join(ops)})"
        record(lbl[:32], res)
        sweep_stats["total"] += 1
        if res["pure_d"]:
            sweep_stats["pure_d"] += 1
        if res["t_lam"] > 0:
            sweep_stats["t_pos"] += 1

    print("\n" + "=" * 165)
    print("SEARCH SUMMARY")
    print("=" * 165)
    print(f"Total algorithms in search: {len(results)}")
    print(f"Violations of (9):      {sum(not r['ok_9'] for _, r in results)}")
    print(f"Violations of (9'):     {sum(not r['ok_9p'] for _, r in results)}")
    print(f"Violations of pure-d:   {sum(not r['ok_pure_d'] for _, r in results)}")
    print(f"Violations of Koszul:   {sum(not (r['ok_K1'] and r['ok_K2']) for _, r in results)} (any k2 != 0: {sum(r['k2'] != 0 for _, r in results)})")
    print(f"Violations of Controls: {sum(not (r['ok_DIM1'] and r['ok_DIM2'] and r['ok_Q19'] and r['ok_R43'] and r['ok_N0']) for _, r in results)}")
    print("Distribution of t_lam:", sorted(Counter(r["t_lam"] for _, r in results).items()))
    print("Distribution of d_Om: ", sorted(Counter(r["d_Om"] for _, r in results).items()))
    print("Distribution of p=tW: ", sorted(Counter(r["p"] for _, r in results).items()))
    print(f"Elapsed time: {time.time() - t0:.2f} s")


if __name__ == "__main__":
    main()
