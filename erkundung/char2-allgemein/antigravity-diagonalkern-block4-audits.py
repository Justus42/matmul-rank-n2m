#!/usr/bin/env python3
"""
Compute Block 4: Fine Structural Audits in Characteristic 2 (F_{2^12}):
  Part 1: Exact Diagonal Triple-Rank Audit (RREF basis, 100 random nonzero combos,
          and exhaustive 4097-point P^1(D_*) scan on PolyD5) for PolyD3, PolyD5, AltS(1,0).
  Part 2: Exact Flip/Split Perturbations on PolyD3(80+80).
  Part 3: Reproducible Brent-Obstruction Audit (verifying bad > 0 on pure-Omega PolyD3,
          non-alternating full S_2, Alt-2Quad conic d=2, and Alt-4Pts d=2).

Run: python3 -I -B erkundung/char2-allgemein/antigravity-diagonalkern-block4-audits.py
"""

import importlib
import os
import random
import signal
import sys
import time

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.abspath(os.path.join(HERE, "..", ".."))
sys.path.insert(0, HERE)
sys.path.insert(0, os.path.join(REPO, "erkundung/steigung-150-31/quadratisch"))

dg = importlib.import_module("antigravity-diagonalkern-diag")
b2 = importlib.import_module("antigravity-diagonalkern-block2-polynommodul")
kompakt = importlib.import_module("antigravity-kurzverfahren-kompakt")


def audit_triple_ranks(label, alg, F, seed=7, n_samples=100):
    m, alphas, betas, gammas = alg
    r = len(alphas)
    rng = random.Random(seed)
    while True:
        G = [[F.rand(rng) for _ in range(3)] for _ in range(3)]
        if dg.mat_rank(G, 3, F) != 3:
            continue
        z = F.rand_nz(rng)
        tA = [dg.mat_mul(G, al, F) for al in alphas]
        D = [F.add(tA[t][0][0], F.mul(z, tA[t][0][1])) for t in range(r)]
        if not any(F.is_zero(x) for x in D):
            break
    Dinv = [F.inv(x) for x in D]
    a1 = [F.mul(F.add(tA[t][1][0], F.mul(z, tA[t][1][1])), Dinv[t]) for t in range(r)]
    a2 = [F.mul(F.add(tA[t][2][0], F.mul(z, tA[t][2][1])), Dinv[t]) for t in range(r)]
    b0 = [F.mul(tA[t][0][1], Dinv[t]) for t in range(r)]
    b1 = [F.mul(tA[t][1][1], Dinv[t]) for t in range(r)]
    b2_v = [F.mul(tA[t][2][1], Dinv[t]) for t in range(r)]
    c1 = [F.sub(b1[t], F.mul(a1[t], b0[t])) for t in range(r)]
    c2 = [F.sub(b2_v[t], F.mul(a2[t], b0[t])) for t in range(r)]
    Omega = [t for t in range(r) if not (F.is_zero(c1[t]) and F.is_zero(c2[t]))]
    zero_r = [F.zero] * r

    pcol = [[betas[t][0][j] for t in range(r)] for j in range(m)]
    qcol = [[betas[t][1][j] for t in range(r)] for j in range(m)]
    qzcol = [[F.sub(qcol[j][t], F.mul(z, pcol[j][t])) for t in range(r)] for j in range(m)]
    qp, qp_pivs = dg.rref([qzcol[j] + pcol[j] for j in range(m)], 2 * r, F, stop_col=r)
    pi_rows = [row[r:] for row in qp]

    def pi(vec):
        return dg.combine_rows([vec[pc] for pc in qp_pivs], pi_rows, r, F)

    H_basis = dg._inner_step(qzcol, a1, a2, r, F)
    n = len(H_basis)
    psi_cols = [[F.add(pi(h)[t], F.mul(b0[t], h[t])) for t in Omega] for h in H_basis]
    psi_mat = [[psi_cols[j][i] for j in range(n)] for i in range(len(Omega))]
    E_basis = [dg.combine_rows(ec, H_basis, r, F) for ec in dg.nullspace(psi_mat, n, F)]
    N_dim = len(E_basis)

    def u_dir(h, ai, ci):
        pih = pi(h)
        piah = pi(dg.vmul(ai, h, F))
        return [F.add(F.sub(piah[idx], F.mul(ai[idx], pih[idx])), F.mul(ci[idx], h[idx])) for idx in range(r)]

    def u_on_j(j):
        p0, p1, p2 = pi(j[0]), pi(j[1]), pi(j[2])
        return [F.sub(
            F.add(p0[idx], F.add(F.mul(a1[idx], p1[idx]), F.mul(a2[idx], p2[idx]))),
            F.add(F.mul(b0[idx], j[0][idx]), F.add(F.mul(b1[idx], j[1][idx]), F.mul(b2_v[idx], j[2][idx]))),
        ) for idx in range(r)]

    a1sq, a2sq = dg.vmul(a1, a1, F), dg.vmul(a2, a2, F)
    cond = []
    for col in range(3 * N_dim):
        blk, kk = divmod(col, N_dim)
        hs = [zero_r, zero_r, zero_r]
        hs[blk] = E_basis[kk]
        rel = dg.vadd(hs[0], dg.vadd(dg.vmul(a1sq, hs[1], F), dg.vmul(a2sq, hs[2], F), F), F)
        u1h = [u_dir(hs[1], a1, c1)[t] for t in Omega]
        u2h = [u_dir(hs[2], a2, c2)[t] for t in Omega]
        uj = u_on_j([hs[0], dg.vmul(a1, hs[1], F), dg.vmul(a2, hs[2], F)])
        cond.append(rel + u1h + u2h + uj)
    dstar = dg.nullspace([[cond[col][row_i] for col in range(3 * N_dim)] for row_i in range(len(cond[0]))],
                         3 * N_dim, F)
    dim_d = len(dstar)

    # Measure triple rank directly in E_basis coordinates (3 x N_dim), exact & fast!
    basis_rks = {1: 0, 2: 0, 3: 0}
    for dv in dstar:
        rk_t = dg.mat_rank([dv[0:N_dim], dv[N_dim:2 * N_dim], dv[2 * N_dim:3 * N_dim]], N_dim, F)
        basis_rks[rk_t] += 1

    rand_rks = {1: 0, 2: 0, 3: 0}
    rng_s = random.Random(2026)
    for _ in range(n_samples):
        coeffs = [F.rand(rng_s) for _ in range(dim_d)]
        if not any(coeffs):
            coeffs[0] = F.one
        comb_v = dg.combine_rows(coeffs, dstar, 3 * N_dim, F)
        rk_t = dg.mat_rank([comb_v[0:N_dim], comb_v[N_dim:2 * N_dim], comb_v[2 * N_dim:3 * N_dim]], N_dim, F)
        rand_rks[rk_t] += 1

    extra = ""
    if dim_d == 2:
        rk1_pts = rk2_pts = 0
        A0, A1, A2 = dstar[0][0:N_dim], dstar[0][N_dim:2 * N_dim], dstar[0][2 * N_dim:3 * N_dim]
        B0, B1, B2 = dstar[1][0:N_dim], dstar[1][N_dim:2 * N_dim], dstar[1][2 * N_dim:3 * N_dim]
        rk_inf = dg.mat_rank([A0, A1, A2], N_dim, F)
        if rk_inf == 2:
            rk2_pts += 1
        elif rk_inf == 1:
            rk1_pts += 1
        for c_val in range(F.size):
            r0 = [F.add(F.mul(c_val, A0[k]), B0[k]) for k in range(N_dim)]
            r1 = [F.add(F.mul(c_val, A1[k]), B1[k]) for k in range(N_dim)]
            r2 = [F.add(F.mul(c_val, A2[k]), B2[k]) for k in range(N_dim)]
            rk_c = dg.mat_rank([r0, r1, r2], N_dim, F)
            if rk_c == 2:
                rk2_pts += 1
            elif rk_c == 1:
                rk1_pts += 1
        extra = f" | exhaustive P^1(D_*) ({F.size+1} pts): rk1={rk1_pts}, rk2={rk2_pts}, rk3={F.size+1-rk1_pts-rk2_pts}"

    print(f"  TripleAudit {label:16s} | dim D_*={dim_d:2d} | basis_rk=({basis_rks[1]},{basis_rks[2]},{basis_rks[3]}) "
          f"| rand{n_samples}_rk=({rand_rks[1]},{rand_rks[2]},{rand_rks[3]}){extra}", flush=True)


def flip_perturbation_poly_d3(F):
    m, al, be, ga = b2.build_poly_module(3, F, 80, 80, seed=42)
    rng = random.Random(101)
    for label, idx_split in [("PolyD3 + split/flip(Om0)", 0), ("PolyD3 + split/flip(Y0)", 80)]:
        al2 = [[row[:] for row in a] for a in al]
        be2 = [[row[:] for row in b] for b in be]
        ga2 = [[row[:] for row in g] for g in ga]
        ga_a = [[F.rand_nz(rng) for _ in range(m)] for _ in range(3)]
        ga_b = [[F.sub(ga2[idx_split][i][j], ga_a[i][j]) for j in range(m)] for i in range(3)]
        ga2[idx_split] = ga_a
        al2.append([row[:] for row in al[idx_split]])
        be2.append([row[:] for row in be[idx_split]])
        ga2.append(ga_b)
        al2, be2, ga2 = kompakt.apply_flip_exact(al2, be2, ga2, "alpha", idx_split, len(al), F.elem(7), 0, F, ratio=1)
        res = dg.analyze_diagonalkern(m, al2, be2, ga2, F, seed=7, check_brent=True)
        print(f"  {dg.format_diag_line(label, res)} | g={res['g']} e={res['e']}", flush=True)


def count_bad_brent(m, alphas, betas, F):
    r = len(alphas)
    M_AB = [[F.mul(alphas[t][i1][l1], betas[t][l2][j1]) for t in range(r)]
            for i1 in range(3) for l1 in range(2) for l2 in range(2) for j1 in range(m)]
    M_T = [[M_AB[row][t] for row in range(len(M_AB))] for t in range(r)]
    ln = dg.nullspace(M_T, len(M_AB), F)
    bad = 0
    for vec in ln:
        for i1 in range(3):
            for j1 in range(m):
                if F.add(vec[((i1 * 2 + 0) * 2 + 0) * m + j1], vec[((i1 * 2 + 1) * 2 + 1) * m + j1]) != F.zero:
                    bad += 1
                    break
            else:
                continue
            break
    return len(M_AB), len(ln), bad


def audit_brent_obstructions(F):
    rng = random.Random(42)

    # 1. Pure-Omega PolyD3 (r_Y = 0)
    monoms = b2.gen_monoms_3(3)
    m1 = 20
    al1, be1 = [], [[[0] * m1 for _ in range(2)] for _ in range(220)]
    for t in range(220):
        while True:
            al = [[F.rand_nz(rng) for _ in range(2)] for _ in range(3)]
            if dg.mat_rank(al, 2, F) == 2:
                break
        al1.append(al)
        gt = F.rand_nz(rng)
        col = 0
        for d0, d1, d2 in monoms:
            poly = b2.poly_mul_gen(
                b2.poly_mul_gen(b2.poly_pow_gen(al[0], d0, F), b2.poly_pow_gen(al[1], d1, F), F),
                b2.poly_pow_gen(al[2], d2, F), F,
            )
            be1[t][1][col] = F.mul(gt, poly[0])
            be1[t][0][col] = F.mul(gt, poly[1])
            col += 1
            be1[t][1][col] = F.mul(gt, poly[2])
            be1[t][0][col] = F.mul(gt, poly[3])
            col += 1
    rows, ln, bad = count_bad_brent(m1, al1, be1, F)
    print(f"  Obstruction 1 [PolyD3 pure-Omega, r_Y=0]      : m={m1:2d} r=220 rows={rows:3d} left_null={ln:3d} bad={bad:3d}", flush=True)

    # 2. Full unconstrained S_2 WITHOUT alternating phi (D_ij|_Y = 0)
    def gen6(d):
        out = []
        def rec(rem, idx, cur):
            if idx == 5:
                out.append(tuple(cur + [rem]))
                return
            for val in range(rem + 1):
                rec(rem - val, idx + 1, cur + [val])
        rec(d, 0, [])
        return out

    def eval6(mo, x, y):
        res = 1
        for val, e in ((x[0], mo[0]), (x[1], mo[1]), (x[2], mo[2]), (y[0], mo[3]), (y[1], mo[4]), (y[2], mo[5])):
            if e:
                res = F.mul(res, F.pow(val, e))
        return res

    mon2, mon1 = gen6(2), gen6(1)
    m2 = 3 * len(mon2) + 2 * len(mon1)  # 75
    r_om2, r_y2 = 320, 320
    al2, be2 = [], [[[0] * m2 for _ in range(2)] for _ in range(r_om2 + r_y2)]
    for t in range(r_om2):
        while True:
            al = [[F.rand_nz(rng) for _ in range(2)] for _ in range(3)]
            if dg.mat_rank(al, 2, F) == 2:
                break
        al2.append(al)
        x = [F.mul(al[i][0], al[i][0]) for i in range(3)]
        y = [F.mul(al[i][1], al[i][1]) for i in range(3)]
        gt = F.rand_nz(rng)
        col = 0
        for mo in mon2:
            val = F.mul(gt, eval6(mo, x, y))
            for rr in range(3):
                be2[t][1][col] = F.mul(val, al[rr][0])
                be2[t][0][col] = F.mul(val, al[rr][1])
                col += 1
        A012 = b2.poly_mul_gen(b2.poly_mul_gen(al[0], al[1], F), al[2], F)
        for mo in mon1:
            val = F.mul(gt, eval6(mo, x, y))
            be2[t][1][col] = F.mul(val, A012[0])
            be2[t][0][col] = F.mul(val, A012[1])
            col += 1
            be2[t][1][col] = F.mul(val, A012[2])
            be2[t][0][col] = F.mul(val, A012[3])
            col += 1
    for t in range(r_om2, r_om2 + r_y2):
        v = [F.rand_nz(rng) for _ in range(3)]
        w = [F.rand_nz(rng) for _ in range(2)]
        al2.append([[F.mul(v[i], w[l]) for l in range(2)] for i in range(3)])
        v2 = [F.mul(v[i], v[i]) for i in range(3)]
        gp = [F.rand_nz(rng) for _ in range(8)]
        col = 0
        for mo in mon2:
            b = mo[3] + mo[4] + mo[5]
            val = eval6(mo, v2, v2)
            for rr in range(3):
                vr = F.mul(val, v[rr])
                be2[t][1][col] = F.mul(vr, gp[2 * b])
                be2[t][0][col] = F.mul(vr, gp[2 * b + 1])
                col += 1
        v012 = F.mul(F.mul(v[0], v[1]), v[2])
        for mo in mon1:
            b = mo[3] + mo[4] + mo[5]
            val = F.mul(eval6(mo, v2, v2), v012)
            be2[t][1][col] = F.mul(val, gp[2 * b])
            be2[t][0][col] = F.mul(val, gp[2 * b + 1])
            col += 1
            be2[t][1][col] = F.mul(val, gp[2 * b + 2])
            be2[t][0][col] = F.mul(val, gp[2 * b + 3])
            col += 1
    rows, ln, bad = count_bad_brent(m2, al2, be2, F)
    print(f"  Obstruction 2 [Full S_2 non-alt, D_ij|_Y=0]   : m={m2:2d} r=640 rows={rows:3d} left_null={ln:3d} bad={bad:3d}", flush=True)

    # 3. Alt-2Quad conic at d=2
    def sample_conic_pt():
        while True:
            t_p = F.rand_nz(rng)
            if t_p != 1:
                lam = F.rand_nz(rng)
                return [F.mul(lam, F.mul(t_p, t_p ^ 1)), F.mul(lam, t_p ^ 1), F.mul(lam, t_p)]

    mon_x = [(ma, (0, 0, 0)) for ma in b2.gen_monoms_3(2) if ma != (0, 1, 1)]
    mon_y = [(ma, mb) for ma in b2.gen_monoms_3(1) for mb in b2.gen_monoms_3(1)]
    mon_g = [(ma, (0, 0, 0)) for ma in b2.gen_monoms_3(1)]
    m3 = 3 * (len(mon_x) + len(mon_y)) + 2 * len(mon_g)  # 48
    r_om3, r_y3 = 220, 220
    al3, be3 = [], [[[0] * m3 for _ in range(2)] for _ in range(r_om3 + r_y3)]
    for t in range(r_om3):
        while True:
            x, y = sample_conic_pt(), sample_conic_pt()
            al = [[F.sqrt(x[i]), F.sqrt(y[i])] for i in range(3)]
            if dg.mat_rank(al, 2, F) == 2:
                break
        al3.append(al)
        gt = F.rand_nz(rng)
        col = 0
        for grp in (mon_x, mon_y):
            for ma, mb in grp:
                val = F.mul(gt, F.mul(b2.eval_mon3(ma, x, F), b2.eval_mon3(mb, y, F)))
                for rr in range(3):
                    be3[t][1][col] = F.mul(val, al[rr][0])
                    be3[t][0][col] = F.mul(val, al[rr][1])
                    col += 1
        A012 = b2.poly_mul_gen(b2.poly_mul_gen(al[0], al[1], F), al[2], F)
        for ma, _ in mon_g:
            val = F.mul(gt, b2.eval_mon3(ma, x, F))
            be3[t][1][col] = F.mul(val, A012[0])
            be3[t][0][col] = F.mul(val, A012[1])
            col += 1
            be3[t][1][col] = F.mul(val, A012[2])
            be3[t][0][col] = F.mul(val, A012[3])
            col += 1
    for t in range(r_om3, r_om3 + r_y3):
        v2, u = sample_conic_pt(), sample_conic_pt()
        v = [F.sqrt(v2[i]) for i in range(3)]
        w = [F.rand_nz(rng), F.rand_nz(rng)]
        al3.append([[F.mul(v[i], w[l]) for l in range(2)] for i in range(3)])
        g0, g1, g2, g3 = [F.rand_nz(rng) for _ in range(4)]
        col = 0
        for ma, _ in mon_x:
            val = b2.eval_mon3(ma, v2, F)
            for rr in range(3):
                vr = F.mul(val, v[rr])
                be3[t][1][col] = F.mul(vr, g0)
                be3[t][0][col] = F.mul(vr, g1)
                col += 1
        for ma, mb in mon_y:
            val = F.mul(b2.eval_mon3(ma, u, F), b2.eval_mon3(mb, v2, F))
            for rr in range(3):
                vr = F.mul(val, v[rr])
                be3[t][1][col] = F.mul(vr, g2)
                be3[t][0][col] = F.mul(vr, g3)
                col += 1
        v012 = F.mul(F.mul(v[0], v[1]), v[2])
        for ma, _ in mon_g:
            val0 = F.mul(b2.eval_mon3(ma, v2, F), v012)
            val1 = F.mul(b2.eval_mon3(ma, u, F), v012)
            be3[t][1][col] = F.mul(val0, g0)
            be3[t][0][col] = F.mul(val0, g1)
            col += 1
            be3[t][1][col] = F.mul(val1, g2)
            be3[t][0][col] = F.mul(val1, g3)
            col += 1
    rows, ln, bad = count_bad_brent(m3, al3, be3, F)
    print(f"  Obstruction 3 [Alt-2Quad conic, d=2]          : m={m3:2d} r=440 rows={rows:3d} left_null={ln:3d} bad={bad:3d}", flush=True)

    # 4. Alt-4Pts at d=2 (4 general points in P^2)
    P4 = [[1, 0, 0], [0, 1, 0], [0, 0, 1], [1, 1, 1]]
    mon_x4 = [(2, 0, 0), (0, 2, 0), (0, 0, 2), (1, 1, 0)]  # 4 independent on P4
    m4 = 3 * (len(mon_x4) + len(mon_y)) + 2 * len(mon_g)  # 45
    r_om4, r_y4 = 210, 210
    al4, be4 = [], [[[0] * m4 for _ in range(2)] for _ in range(r_om4 + r_y4)]
    for t in range(r_om4):
        while True:
            i_p, j_p = rng.randrange(4), rng.randrange(4)
            lam, mu = F.rand_nz(rng), F.rand_nz(rng)
            al = [[F.mul(lam, P4[i_p][k]), F.mul(mu, P4[j_p][k])] for k in range(3)]
            if dg.mat_rank(al, 2, F) == 2:
                break
        al4.append(al)
        x = [F.mul(al[k][0], al[k][0]) for k in range(3)]
        y = [F.mul(al[k][1], al[k][1]) for k in range(3)]
        gt = F.rand_nz(rng)
        col = 0
        for ma in mon_x4:
            val = F.mul(gt, b2.eval_mon3(ma, x, F))
            for rr in range(3):
                be4[t][1][col] = F.mul(val, al[rr][0])
                be4[t][0][col] = F.mul(val, al[rr][1])
                col += 1
        for ma, mb in mon_y:
            val = F.mul(gt, F.mul(b2.eval_mon3(ma, x, F), b2.eval_mon3(mb, y, F)))
            for rr in range(3):
                be4[t][1][col] = F.mul(val, al[rr][0])
                be4[t][0][col] = F.mul(val, al[rr][1])
                col += 1
        A012 = b2.poly_mul_gen(b2.poly_mul_gen(al[0], al[1], F), al[2], F)
        for ma, _ in mon_g:
            val = F.mul(gt, b2.eval_mon3(ma, x, F))
            be4[t][1][col] = F.mul(val, A012[0])
            be4[t][0][col] = F.mul(val, A012[1])
            col += 1
            be4[t][1][col] = F.mul(val, A012[2])
            be4[t][0][col] = F.mul(val, A012[3])
            col += 1
    for t in range(r_om4, r_om4 + r_y4):
        i_p, j_p = rng.randrange(4), rng.randrange(4)
        lam, mu = F.rand_nz(rng), F.rand_nz(rng)
        v = [F.mul(lam, P4[i_p][k]) for k in range(3)]
        w = [F.rand_nz(rng), F.rand_nz(rng)]
        al4.append([[F.mul(v[k], w[l]) for l in range(2)] for k in range(3)])
        v2 = [F.mul(v[k], v[k]) for k in range(3)]
        u = [F.mul(F.mul(mu, mu), P4[j_p][k]) for k in range(3)]
        g0, g1, g2, g3 = [F.rand_nz(rng) for _ in range(4)]
        col = 0
        for ma in mon_x4:
            val = b2.eval_mon3(ma, v2, F)
            for rr in range(3):
                vr = F.mul(val, v[rr])
                be4[t][1][col] = F.mul(vr, g0)
                be4[t][0][col] = F.mul(vr, g1)
                col += 1
        for ma, mb in mon_y:
            val = F.mul(b2.eval_mon3(ma, u, F), b2.eval_mon3(mb, v2, F))
            for rr in range(3):
                vr = F.mul(val, v[rr])
                be4[t][1][col] = F.mul(vr, g2)
                be4[t][0][col] = F.mul(vr, g3)
                col += 1
        v012 = F.mul(F.mul(v[0], v[1]), v[2])
        for ma, _ in mon_g:
            val0 = F.mul(b2.eval_mon3(ma, v2, F), v012)
            val1 = F.mul(b2.eval_mon3(ma, u, F), v012)
            be4[t][1][col] = F.mul(val0, g0)
            be4[t][0][col] = F.mul(val0, g1)
            col += 1
            be4[t][1][col] = F.mul(val1, g2)
            be4[t][0][col] = F.mul(val1, g3)
            col += 1
    rows, ln, bad = count_bad_brent(m4, al4, be4, F)
    print(f"  Obstruction 4 [Alt-4Pts, d=2]                 : m={m4:2d} r=420 rows={rows:3d} left_null={ln:3d} bad={bad:3d}", flush=True)


def main():
    signal.alarm(1700)
    t0 = time.time()
    F212 = dg.FastGF2Ext(12, 0x1053)

    print("=" * 190)
    print("COMPUTE BLOCK 4 / PART 1: EXACT DIAGONAL TRIPLE-RANK AUDIT (BASIS, 100 RANDOM COMBOS, EXHAUSTIVE P^1)")
    print("=" * 190, flush=True)
    audit_triple_ranks("PolyD3", b2.build_poly_module(3, F212, 100, 100, seed=42), F212, seed=7)
    audit_triple_ranks("PolyD5", b2.build_poly_module(5, F212, 240, 240, seed=42), F212, seed=7)
    audit_triple_ranks("AltS(1,0)", b2.build_alts_bideg(1, 0, F212, 210, 210, seed=42), F212, seed=7)

    print("\n" + "=" * 190)
    print("COMPUTE BLOCK 4 / PART 2: EXACT SPLIT/FLIP PERTURBATIONS ON PolyD3(80+80)")
    print("=" * 190, flush=True)
    flip_perturbation_poly_d3(F212)

    print("\n" + "=" * 190)
    print("COMPUTE BLOCK 4 / PART 3: REPRODUCIBLE BRENT-OBSTRUCTION AUDIT (F_{2^12})")
    print("=" * 190, flush=True)
    audit_brent_obstructions(F212)

    print("\n" + "=" * 190)
    print(f"BLOCK 4 SUMMARY: completed cleanly in {time.time() - t0:.2f}s", flush=True)


if __name__ == "__main__":
    main()
