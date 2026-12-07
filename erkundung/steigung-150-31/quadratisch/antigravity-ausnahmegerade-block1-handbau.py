#!/usr/bin/env python3
"""
Compute Block 1: Hand-Constructed Grad-0 Exceptional-Line Algorithms for <3, 2, m>
Across F_5 (F_{5^4}), F_7 (F_{7^4}), Large Primes (F_10007, F_{10^9+7}), and Char 2 (F_{2^12}).

Pure Python 3 stdlib (`python3 -I -B`), importing `antigravity-empirie-core.py`,
`antigravity-kurzverfahren-kompakt.py`, and `antigravity-ausnahmegerade-diag.py`.

Parts:
  Part 1: Exact target profile (d = d_Omega = 1, g = d_Y = 0) with FP5 Grad-0
          exceptional line carrying IT7 raw span = 4 and rank(AT) = 7:
            - 4 simple Omega-fibers + 4..6 Y-fibers (4Om + 2Y / 3Y)
            - Multiply-occupied Omega-fibers (|B| > b_B = 4) coupled to Strassen
              and HK(3,2,3) (m=3..10, r/m down to 5.10, single connected component;
              dim H_lambda = 1..3 in Char 2!)
            - Verification across F_5, F_7, F_10007, F_{10^9+7}, and F_{2^12}.
  Part 2: Direct algebraic IT10 synthesis of 3 simple Omega-fibers + 6 simple Y-fibers:
            - SPREAD_3Om6Y (m=10, r=59, g=0, d_Y=0, d_Om=5): exact Grad-0 block
              with |B|=b_B=3 simple Omega-fibers, b_Y=8 Y-fibers, IT7=4, AT=7,
              supp_L_rank_AT=7, IT14=6, dim G(S)=6, rank(M3,Mxc)=2, and t_all=1!
            - Active_3Om6Y_Comp (m=8, r=87, d_Y=0, n=1, dim H_lam=1, t_lam=1):
              genuine full <3,2,8> Brent algorithm proving the 3-simple-Omega +
              6-simple-Y Grad-0 block supports t_lam = 1 when g, d_Om are relaxed.
  Part 3: Local IT10 block sweep for (s_Om, s_Y) across F_5, F_7, F_10007, F_{2^12}.
"""

import importlib
import os
import random
import sys
import time

SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
if SCRIPT_DIR not in sys.path:
    sys.path.insert(0, SCRIPT_DIR)

core = importlib.import_module("antigravity-empirie-core")
kompakt = importlib.import_module("antigravity-kurzverfahren-kompakt")
flips = importlib.import_module("antigravity-kurzverfahren-flips")
diag = importlib.import_module("antigravity-ausnahmegerade-diag")


# =============================================================================
# 1. Exact Builders for Part 1 (d = d_Om = 1, g = d_Y = 0, Grad 0, rank(AT) = 7)
# =============================================================================

def make_221_with_al0(al0_2x2, want_rk2, F, rng):
    """Build a rank-4 <2,2,1> block in V_0 (row 2 = 0) with exact count `want_rk2`
    of rank-2 alpha matrices; if `al0_2x2` is given, align the first rank-2 alpha
    to equal `al0_2x2` via a middle GL_2 transform V = alpha_0^{-1} * al0_2x2."""
    for _ in range(2000):
        bs = [[F.rand(rng), F.rand(rng)] for _ in range(4)]
        gs = [[F.rand(rng), F.rand(rng)] for _ in range(4)]
        if any(F.is_zero(b[0]) and F.is_zero(b[1]) for b in bs):
            continue
        if any(F.is_zero(g[0]) and F.is_zero(g[1]) for g in gs):
            continue
        M = [[F.mul(gs[t][i2], bs[t][l2]) for t in range(4)] for i2 in range(2) for l2 in range(2)]
        if core.mat_rank(M, 4, F) < 4:
            continue
        Mi = core.mat_inv(M, F)
        als2 = [[[Mi[t][0], Mi[t][1]], [Mi[t][2], Mi[t][3]]] for t in range(4)]
        rk2_idxs = [
            t for t in range(4)
            if not F.is_zero(F.sub(F.mul(als2[t][0][0], als2[t][1][1]),
                                   F.mul(als2[t][0][1], als2[t][1][0])))
        ]
        if len(rk2_idxs) != want_rk2:
            continue
        if al0_2x2 is not None and rk2_idxs:
            t0 = rk2_idxs[0]
            V = core.mat_mul(core.mat_inv(als2[t0], F), al0_2x2, F)
            Vi = core.mat_inv(V, F)
            als2 = [core.mat_mul(a, V, F) for a in als2]
            bs = [
                [F.add(F.mul(Vi[0][0], b[0]), F.mul(Vi[0][1], b[1])),
                 F.add(F.mul(Vi[1][0], b[0]), F.mul(Vi[1][1], b[1]))]
                for b in bs
            ]
        # Verify all rank-2 alphas are distinct projectively (no duplicate Omega fibers)
        if want_rk2 >= 2:
            seen_f = set()
            ok_dist = True
            for t in rk2_idxs:
                tup = (als2[t][0][0], als2[t][0][1], als2[t][1][0], als2[t][1][1])
                fnz = next(x for x in tup if not F.is_zero(x))
                inv = F.inv(fnz)
                key = tuple(F.key(F.mul(x, inv)) for x in tup)
                if key in seen_f:
                    ok_dist = False
                    break
                seen_f.add(key)
            if not ok_dist:
                continue
        als = [[a[0], a[1], [F.zero, F.zero]] for a in als2]
        bes = [[[bs[t][0]], [bs[t][1]]] for t in range(4)]
        gas = [[[gs[t][0]], [gs[t][1]], [F.zero]] for t in range(4)]
        return 1, als, bes, gas
    raise RuntimeError(f"Failed to construct 221 with want_rk2={want_rk2}")


def make_221_y_col(P, F):
    """Build a rank-4 <2,2,1> column in V_0 consisting purely of 4 rank-1 Y-summands
    on the two Y-fibers given by the columns of P in GL_2(F)."""
    PiT = core.mat_transpose(core.mat_inv(P, F))
    al, be, ga = [], [], []
    z, o = F.zero, F.one
    for i in range(2):
        for l in range(2):
            a2 = [[P[r][i] if ll == l else z for ll in range(2)] for r in range(2)]
            al.append([a2[0], a2[1], [z, z]])
            be.append([[o if l == 0 else z], [o if l == 1 else z]])
            ga.append([[PiT[0][i]], [PiT[1][i]], [z]])
    return 1, al, be, ga


def add_row2_sb(m, al0, be0, ga0, F):
    """Complete a <2,2,m> algorithm in V_0 (row 2 = 0) to <3,2,m> via 2m schoolbook row-2 summands."""
    al = [[r[:] for r in a] for a in al0]
    be = [[r[:] for r in b] for b in be0]
    ga = [[r[:] for r in g] for g in ga0]
    z, o = F.zero, F.one
    for j in range(m):
        for l in range(2):
            al.append([[z, z], [z, z], [o if l == 0 else z, o if l == 1 else z]])
            be.append([[o if (ll == l and jj == j) else z for jj in range(m)] for ll in range(2)])
            ga.append([[o if (ii == 2 and jj == j) else z for jj in range(m)] for ii in range(3)])
    return m, al, be, ga


def build_4om_plus_ycols(n_ycols, F, seed=2026):
    """Build 4 simple Omega-fibers + 2*n_ycols distinct Y-fibers in V_0 (m = 1 + n_ycols, r = 6m)."""
    rng = random.Random(seed)
    alg = make_221_with_al0(None, 4, F, rng)
    # Choose deterministic GL_2 matrices P_j with pairwise distinct column directions in P^1(F)
    used_dirs = set()
    z, o = F.zero, F.one
    # Candidate directions (1, d) and (0, 1)
    cands = []
    if F.char == 2:
        # In GF(2^12), use field elements 1, 2, 3, 4, 5, 6, 7...
        cands = [(o, F.elem(k)) for k in range(20)] + [(z, o)]
    else:
        cands = [(o, F.elem(k)) for k in range(min(F.char if F.char > 0 else 20, 20))] + [(z, o)]
    dir_idx = 0
    for _ in range(n_ycols):
        while dir_idx + 1 < len(cands):
            u1, v1 = cands[dir_idx]
            u2, v2 = cands[dir_idx + 1]
            dir_idx += 2
            P = [[u1, u2], [v1, v2]]
            if not F.is_zero(F.sub(F.mul(P[0][0], P[1][1]), F.mul(P[0][1], P[1][0]))):
                alg = core.direct_sum_algs(alg, make_221_y_col(P, F), F)
                break
    return add_row2_sb(*alg, F)


def build_4om_coupled_strassen(F, seed=2026):
    """Build 1-component coupled <3,2,3> (r=17, r/m=5.67) by sharing I_2 between
    4Om and Strassen(2,2,2) and applying an exact alpha-flip."""
    rng = random.Random(seed)
    I2 = [[F.one, F.zero], [F.zero, F.one]]
    om4 = make_221_with_al0(I2, 4, F, rng)
    _, al_s, be_s, ga_s = core.build_strassen_32m(2, F, apply_gl=False)
    v0_s = [t for t in range(len(al_s)) if F.is_zero(al_s[t][2][0]) and F.is_zero(al_s[t][2][1])]
    st_v0 = (2, [al_s[t] for t in v0_s], [be_s[t] for t in v0_s], [ga_s[t] for t in v0_s])
    m, al, be, ga = core.direct_sum_algs(om4, st_v0, F)
    # Find shared I2 in om4 (0..3) and in st_v0 (4..10)
    idx1 = next(t for t in range(4) if al[t][0] == I2[0] and al[t][1] == I2[1])
    idx2 = next(t for t in range(4, 11) if al[t][0] == I2[0] and al[t][1] == I2[1])
    al, be, ga = kompakt.apply_flip_exact(al, be, ga, "alpha", idx1, idx2, F.one, 0, F, ratio=1)
    return add_row2_sb(m, al, be, ga, F)


def build_4om_coupled_k_hk(k_hk, F, seed=2026, extra_ycol=False):
    """Build 1-component coupled <3,2,1+3*k_hk(+1)> with r = 6 + 15*k_hk (+6):
      k_hk=1 -> m=4,  r=21 (r/m=5.25), |B|=5, b_B=4
      k_hk=2 -> m=7,  r=36 (r/m=5.14), |B|=6, b_B=4
      k_hk=3 -> m=10, r=51 (r/m=5.10), |B|=7, b_B=4
    All k_hk copies of HK(3,2,3) share their V_0 Omega-summand I_2 with 4Om and
    are coupled into a single connected component via exact alpha-flips."""
    rng = random.Random(seed)
    hk = core.build_hk_323(F)
    t_hk = next(
        t for t in range(len(hk[1]))
        if F.is_zero(hk[1][t][2][0]) and F.is_zero(hk[1][t][2][1])
        and core.mat_rank(hk[1][t], 2, F) == 2
    )
    al_sh = [hk[1][t_hk][0][:], hk[1][t_hk][1][:]]
    om4 = add_row2_sb(*make_221_with_al0(al_sh, 4, F, rng), F)
    alg = om4
    hk_offsets = []
    for _ in range(k_hk):
        hk_offsets.append(len(alg[1]))
        alg = core.direct_sum_algs(alg, hk, F)
    if extra_ycol:
        # Add 1 rotated Y-col with 2 new distinct Y-fibers (1, 2) and (1, 3) in V_0!
        P = [[F.one, F.one], [F.elem(2), F.elem(3)]]
        if F.char == 2:
            P = [[F.one, F.one], [F.elem(2), F.elem(4)]]
        ycol_full = add_row2_sb(*make_221_y_col(P, F), F)
        alg = core.direct_sum_algs(alg, ycol_full, F)
    m, al, be, ga = alg
    idx1 = next(t for t in range(4) if al[t] == hk[1][t_hk])
    for off in hk_offsets:
        idx2 = off + t_hk
        al, be, ga = kompakt.apply_flip_exact(al, be, ga, "alpha", idx1, idx2, F.one, 0, F, ratio=1)
    return m, al, be, ga


# =============================================================================
# 2. Direct IT10 Builders for Part 2: 3 Simple Omega + 6 Simple Y in V_0
# =============================================================================

def _build_3om_6y_core(F, seed=42):
    """Construct the exact 9-summand (3 simple Omega + 6 simple Y) Grad-0 block
    satisfying IT7=4, AT=7, IT8-IT11, IT14=6, g_loc=0, d_Om_loc=1, d_Y_loc=0, t_loc=1."""
    rng = random.Random(seed)
    z, o = F.zero, F.one
    if F.char == 2:
        # Three distinct invertible 2x2 matrices over GF(2^12) with non-affine b0
        alphas_B = [
            [[o, F.elem(2)], [F.elem(4), o]],
            [[o, o], [o, F.elem(2)]],
            [[o, F.elem(4)], [F.elem(2), F.elem(5)]],
        ]
        ys = [(o, F.elem(s)) for s in range(6)]
    else:
        p = F.char
        alphas_B = [
            [[o, F.elem(3)], [F.elem(2), F.elem(2)]],
            [[o, o], [o, F.elem(2)]],
            [[o, F.elem(2)], [F.elem(2), F.elem(5 if p > 5 else 3)]],
        ]
        if p == 5:
            ys = [(z, o)] + [(o, F.elem(s)) for s in range(5)]
        else:
            ys = [(o, F.elem(s)) for s in range(6)]

    k = 6
    N = 9
    f_list = []
    for u, v in ys:
        eqs = [
            [F.add(F.mul(F.neg(v), alphas_B[t][0][0]), F.mul(u, alphas_B[t][1][0])) for t in range(3)],
            [F.add(F.mul(F.neg(v), alphas_B[t][0][1]), F.mul(u, alphas_B[t][1][1])) for t in range(3)],
        ]
        f_list.append(core.nullspace(eqs, 3, F)[0])

    for _attempt in range(200):
        al_Y = []
        for u, v in ys:
            w0, w1 = F.rand_nz(rng), F.rand_nz(rng)
            al_Y.append([[F.mul(u, w0), F.mul(u, w1)], [F.mul(v, w0), F.mul(v, w1)]])
        M, RHS = [], []
        for t in range(3):
            for i in range(2):
                for l1 in range(2):
                    for l2 in range(2):
                        row = [z] * (2 * N)
                        row[2 * t + l2] = alphas_B[t][i][l1]
                        for s in range(k):
                            row[2 * (3 + s) + l2] = F.mul(f_list[s][t], al_Y[s][i][l1])
                        M.append(row)
                        RHS.append([o if (l1 == l2 and t == to and i == io) else z for to in range(3) for io in range(2)])
        aug = [M[r] + [F.neg(RHS[r][c]) for c in range(6)] for r in range(24)]
        ns4 = core.nullspace(aug, 2 * N + 6, F)
        if len(ns4) == 4:
            # Verify raw span == 4
            rows_sp = [[a[0][0], a[0][1], a[1][0], a[1][1]] for a in alphas_B + al_Y]
            if core.mat_rank(rows_sp, 4, F) == 4:
                return alphas_B, al_Y, f_list, ns4
    raise RuntimeError("Failed to find generic w_s with len(ns4) == 4")


def build_spread_3om_6y(F, n_strassen=4, seed=42):
    """Embed the 9-summand (3 simple Omega + 6 simple Y) Grad-0 block across
    m = 2*n_strassen + 2 columns, complemented by n_strassen Strassen blocks +
    1 rank-1 output + row-2 schoolbook:
      n_strassen=3 -> m=8,  r=48 (g=0, d_Y=0, d_Om=5, rho_J=0, t_all=0)
      n_strassen=4 -> m=10, r=59 (g=0, d_Y=0, d_Om=5, rho_J=1, t_all=1!)
    Achieves NF=Grad0(bB=3,|B|=3,tau=1), IT7=4, AT=7, supp_L_rank_AT=7, IT14=6,
    dim G(S)=6, rank(M3,Mxc)=2."""
    rng = random.Random(seed + 1000)
    z, o = F.zero, F.one
    alphas_B, al_Y, f_list, ns4 = _build_3om_6y_core(F, seed=seed)
    N = 9
    m = 2 * n_strassen + 2

    # Spread the 4 column solutions across all m columns via a generic 4 x m matrix R
    for _ in range(50):
        R = [[F.rand_nz(rng) for _ in range(m)] for _ in range(4)]
        ns_m = []
        for j in range(m):
            vec = [z] * (2 * N + 6)
            for a in range(4):
                c = R[a][j]
                for idx in range(2 * N + 6):
                    vec[idx] = F.add(vec[idx], F.mul(c, ns4[a][idx]))
            ns_m.append(vec)
        L_rows = []
        for t in range(3):
            row = [z] * (2 * m)
            for j in range(m):
                targ = ns_m[j][2 * N:]
                row[0 * m + j] = targ[2 * t + 0]
                row[1 * m + j] = targ[2 * t + 1]
            L_rows.append(row)
        if core.mat_rank(L_rows, 2 * m, F) != 3:
            continue
        rem_pairs = []
        for blk in range(n_strassen):
            c1, c2 = 2 * blk, 2 * blk + 1
            rem_pairs.extend([(0, c1), (0, c2), (1, c1), (1, c2)])
        extra_pair = None
        for i0 in range(2):
            for j0 in (2 * n_strassen, 2 * n_strassen + 1):
                test = L_rows + [[o if idx == i * m + j else z for idx in range(2 * m)]
                                 for (i, j) in rem_pairs + [(i0, j0)]]
                if core.mat_rank(test, 2 * m, F) == 2 * m:
                    extra_pair = (i0, j0)
                    break
            if extra_pair:
                break
        if extra_pair is not None:
            break
    assert extra_pair is not None
    rem_pairs.append(extra_pair)
    full_L = L_rows + [[o if idx == i * m + j else z for idx in range(2 * m)] for (i, j) in rem_pairs]
    inv_L = core.mat_inv(full_L, F)

    al, be, ga = [], [], []
    gam_B = [[[inv_L[i * m + j][t] for j in range(m)] for i in range(2)] + [[z] * m] for t in range(3)]
    for idx in range(N):
        a2 = alphas_B[idx] if idx < 3 else al_Y[idx - 3]
        al.append([a2[0][:], a2[1][:], [z, z]])
        be.append([[ns_m[j][2 * idx + l] for j in range(m)] for l in range(2)])
        if idx < 3:
            ga.append([r[:] for r in gam_B[idx]])
        else:
            s = idx - 3
            gmat = [[z] * m for _ in range(3)]
            for t in range(3):
                ft = f_list[s][t]
                for i in range(2):
                    for j in range(m):
                        gmat[i][j] = F.add(gmat[i][j], F.mul(ft, gam_B[t][i][j]))
            ga.append(gmat)

    _, al_s, be_s, ga_s = core.build_strassen_32m(2, F, apply_gl=False)
    v0_s = [t for t in range(len(al_s)) if F.is_zero(al_s[t][2][0]) and F.is_zero(al_s[t][2][1])]
    for blk in range(n_strassen):
        c1, c2 = 2 * blk, 2 * blk + 1
        gam_blk = [[[inv_L[i * m + j][3 + 4 * blk + q] for j in range(m)] for i in range(2)] + [[z] * m]
                   for q in range(4)]
        for t in v0_s:
            al.append([r[:] for r in al_s[t]])
            b_mat = [[z] * m for _ in range(2)]
            for l in range(2):
                b_mat[l][c1] = be_s[t][l][0]
                b_mat[l][c2] = be_s[t][l][1]
            g_mat = [[z] * m for _ in range(3)]
            for ii in range(2):
                for cc in range(2):
                    coeff = ga_s[t][ii][cc]
                    if not F.is_zero(coeff):
                        gr = gam_blk[ii * 2 + cc]
                        for i in range(2):
                            for j in range(m):
                                g_mat[i][j] = F.add(g_mat[i][j], F.mul(coeff, gr[i][j]))
            be.append(b_mat)
            ga.append(g_mat)

    i0, j0 = extra_pair
    gam_ex = [[inv_L[i * m + j][3 + 4 * n_strassen] for j in range(m)] for i in range(2)] + [[z] * m]
    for l in range(2):
        a3 = [[z, z], [z, z], [z, z]]
        a3[i0][l] = o
        b_mat = [[z] * m for _ in range(2)]
        b_mat[l][j0] = o
        al.append(a3)
        be.append(b_mat)
        ga.append([r[:] for r in gam_ex])

    return add_row2_sb(m, al, be, ga, F)


def build_active_3om_6y_full(F, seed=42):
    """Complete the exact 9-summand (3 simple Omega + 6 simple Y) Grad-0 block to a
    full <3,2,8> algorithm preserving its degree-3 active H-relation (n=1, d_Y=0, t_lam=1)."""
    rng = random.Random(seed + 2000)
    z, o = F.zero, F.one
    alphas_B, al_Y, f_list, ns = _build_3om_6y_core(F, seed=seed)
    N = 9
    all_al = alphas_B + al_Y

    # Solve for degree-3 polynomial (xi(z), eta(z)) in F[z]^4 with A1(z)*q_z(xi) = A0(z)*q_z(eta)
    deg = 3
    nvars = 8 * (deg + 1)
    eqs = []
    for i in range(N):
        A0, B0 = all_al[i][0][0], all_al[i][0][1]
        A1, B1 = all_al[i][1][0], all_al[i][1][1]
        for pow_z in range(deg + 3):
            row = [z] * nvars
            for j in range(4):
                pj, qj = ns[j][2 * i + 0], ns[j][2 * i + 1]
                c1 = [F.mul(A1, qj), F.sub(F.mul(B1, qj), F.mul(A1, pj)), F.neg(F.mul(B1, pj))]
                c0 = [F.mul(A0, qj), F.sub(F.mul(B0, qj), F.mul(A0, pj)), F.neg(F.mul(B0, pj))]
                for a in range(deg + 1):
                    dp = pow_z - a
                    if 0 <= dp <= 2:
                        row[j * (deg + 1) + a] = F.add(row[j * (deg + 1) + a], c1[dp])
                        row[4 * (deg + 1) + j * (deg + 1) + a] = F.sub(
                            row[4 * (deg + 1) + j * (deg + 1) + a], c0[dp]
                        )
            eqs.append(row)
    pns = core.nullspace(eqs, nvars, F)
    assert len(pns) >= 1

    m = 8
    L_rows = []
    for t in range(3):
        row = [z] * 24
        for j in range(4):
            targ = ns[j][2 * N:]
            row[0 * 8 + j] = targ[2 * t + 0]
            row[1 * 8 + j] = targ[2 * t + 1]
        L_rows.append(row)
    piv_set = set(core.rref(L_rows, 24, F)[1])
    rem_idx = [idx for idx in range(24) if idx not in piv_set]
    full_L = L_rows + [[o if c == idx else z for c in range(24)] for idx in rem_idx]
    inv_L = core.mat_inv(full_L, F)

    X_C = None
    C_pool = None
    for _trial in range(15):
        sol_p = [z] * nvars
        for bv in pns:
            cc = F.rand_nz(rng)
            for i in range(nvars):
                sol_p[i] = F.add(sol_p[i], F.mul(cc, bv[i]))
        xi_poly = [[sol_p[j * (deg + 1) + a] for a in range(deg + 1)] for j in range(4)]
        eta_poly = [[sol_p[4 * (deg + 1) + j * (deg + 1) + a] for a in range(deg + 1)] for j in range(4)]

        def sample_comp(al_c):
            eq = []
            for i_row, poly in [(0, xi_poly), (1, eta_poly)]:
                Ai, Bi = al_c[i_row][0], al_c[i_row][1]
                for pz in range(5):
                    row = [z] * 12
                    if pz <= 3:
                        row[8 + pz] = F.add(row[8 + pz], Ai)
                    if pz >= 1:
                        row[8 + pz - 1] = F.add(row[8 + pz - 1], Bi)
                    for j in range(4):
                        if pz <= 3:
                            row[4 + j] = F.sub(row[4 + j], poly[j][pz])
                        if pz >= 1:
                            row[0 + j] = F.add(row[0 + j], poly[j][pz - 1])
                    eq.append(row)
            ns_c = core.nullspace(eq, 12, F)
            if not ns_c:
                return None
            vec = [z] * 12
            for bv in ns_c:
                cc = F.rand_nz(rng)
                for idx in range(12):
                    vec[idx] = F.add(vec[idx], F.mul(cc, bv[idx]))
            p03, q03, f03 = vec[:4], vec[4:8], vec[8:12]
            A2, B2 = al_c[2][0], al_c[2][1]
            c_poly = [z] * 5
            for a in range(4):
                c_poly[a] = F.add(c_poly[a], F.mul(A2, f03[a]))
                c_poly[a + 1] = F.add(c_poly[a + 1], F.mul(B2, f03[a]))
            p4, p5, p6 = F.rand(rng), F.rand(rng), F.rand(rng)
            p7 = F.neg(c_poly[4])
            q4 = c_poly[0]
            q5 = F.add(c_poly[1], p4)
            q6 = F.add(c_poly[2], p5)
            q7 = F.add(c_poly[3], p6)
            return al_c, [p03 + [p4, p5, p6, p7], q03 + [q4, q5, q6, q7]]

        C_pool = []
        for t in range(140):
            if t < 50:
                while True:
                    al_c = [[F.rand(rng) for _ in range(2)] for _ in range(3)]
                    if core.mat_rank(al_c, 2, F) == 2:
                        break
            else:
                while True:
                    u = [F.rand(rng) for _ in range(3)]
                    v = [F.rand(rng) for _ in range(2)]
                    if any(not F.is_zero(x) for x in u) and any(not F.is_zero(x) for x in v):
                        al_c = [[F.mul(u[i], v[l]) for l in range(2)] for i in range(3)]
                        break
            res = sample_comp(al_c)
            if res is not None:
                C_pool.append(res)

        M_C = [[F.mul(C_pool[t][0][i][l1], C_pool[t][1][l2][j]) for t in range(len(C_pool))]
               for i in range(3) for l1 in range(2) for l2 in range(2) for j in range(m)]
        RHS_C = [[o if (l1 == l2 and (i * 8 + j) == idx) else z for idx in rem_idx]
                 for i in range(3) for l1 in range(2) for l2 in range(2) for j in range(m)]
        X_C = core.solve_linear(M_C, RHS_C, F)
        if X_C is not None:
            break
    assert X_C is not None

    al_all, be_all, ga_all = [], [], []
    gam_B = [[[inv_L[i * 8 + j][t] for j in range(8)] for i in range(3)] for t in range(3)]
    for idx in range(N):
        a2 = all_al[idx]
        al_all.append([a2[0][:], a2[1][:], [z, z]])
        be_all.append([[ns[j][2 * idx + l] if j < 4 else z for j in range(8)] for l in range(2)])
        if idx < 3:
            ga_all.append([r[:] for r in gam_B[idx]])
        else:
            s = idx - 3
            gmat = [[z] * 8 for _ in range(3)]
            for t in range(3):
                ft = f_list[s][t]
                for i in range(3):
                    for j in range(8):
                        gmat[i][j] = F.add(gmat[i][j], F.mul(ft, gam_B[t][i][j]))
            ga_all.append(gmat)

    gam_rem = [[[inv_L[i * 8 + j][3 + q] for j in range(8)] for i in range(3)] for q in range(21)]
    for t in range(len(C_pool)):
        if not any(not F.is_zero(X_C[t][q]) for q in range(21)):
            continue
        al_all.append(C_pool[t][0])
        be_all.append(C_pool[t][1])
        gmat = [[z] * 8 for _ in range(3)]
        for q in range(21):
            cq = X_C[t][q]
            if not F.is_zero(cq):
                for i in range(3):
                    for j in range(8):
                        gmat[i][j] = F.add(gmat[i][j], F.mul(cq, gam_rem[q][i][j]))
        ga_all.append(gmat)
    return m, al_all, be_all, ga_all


# =============================================================================
# 3. Main Driver
# =============================================================================

def main():
    t0 = time.time()
    F5 = core.PrimeField(5)
    F5_4 = core.GF5_4Field()
    F7 = core.PrimeField(7)
    F7_4 = diag.GF7_4Field()
    F10007 = core.PrimeField(10007)
    F1e97 = core.PrimeField(1000000007)
    F212 = core.GF2ExtField(12, 0x1053)

    field_configs = [
        ("F_5", F5, F5_4),
        ("F_7", F7, F7_4),
        ("F_10007", F10007, F10007),
        ("F_1e9+7", F1e97, F1e97),
        ("F_{2^12}", F212, F212),
    ]

    print("=" * 165)
    print("COMPUTE BLOCK 1 / PART 1: EXACT PROFILE d = d_Om = 1, g = d_Y = 0, FP5 GRAD 0, IT7 = 4, RANK(AT) = 7")
    print("=" * 165)

    total_checked = 0
    viol_9 = 0
    for fname, Fb, Fe in field_configs:
        builders = [
            (f"4Om+2Y:{fname}", lambda F=Fb: build_4om_plus_ycols(2, F, seed=2026), f"block1:4Om+2Y:{fname}:seed=2026"),
            (f"4Om+3Y:{fname}", lambda F=Fb: build_4om_plus_ycols(3, F, seed=2026), f"block1:4Om+3Y:{fname}:seed=2026"),
            (f"4Om+St(coup):{fname}", lambda F=Fb: build_4om_coupled_strassen(F, seed=2026), f"block1:4Om+St:{fname}:seed=2026"),
            (f"4Om+HK(coup):{fname}", lambda F=Fb: build_4om_coupled_k_hk(1, F, seed=2026), f"block1:4Om+HK:{fname}:seed=2026"),
            (f"4Om+HK+Y(coup):{fname}", lambda F=Fb: build_4om_coupled_k_hk(1, F, seed=2026, extra_ycol=True), f"block1:4Om+HK+Y:{fname}:seed=2026"),
            (f"4Om+2HK(coup):{fname}", lambda F=Fb: build_4om_coupled_k_hk(2, F, seed=2026), f"block1:4Om+2HK:{fname}:seed=2026"),
            (f"4Om+3HK(coup):{fname}", lambda F=Fb: build_4om_coupled_k_hk(3, F, seed=2026), f"block1:4Om+3HK:{fname}:seed=2026"),
        ]
        for label, bfn, tag in builders:
            alg = bfn()
            ok, msg = core.verify_brent(*alg, Fb)
            assert ok, f"Brent failed for {label}: {msg}"
            n_comps = len(flips.column_components(alg[0], alg[2], alg[3]))
            alg_e = alg if Fb is Fe else core.lift_alg(*alg, Fe)
            d = diag.analyze_exceptional_line(*alg_e, Fe, random.Random(2026), check_brent_flag=False)
            cr = d["core"]
            total_checked += 1
            if not cr["ok_9"]:
                viol_9 += 1
            print(f"[comps={n_comps}] " + diag.format_diag_summary(label, d) + f" | {tag}", flush=True)

    print("\n" + "=" * 165)
    print("COMPUTE BLOCK 1 / PART 2: DIRECT IT10 3-SIMPLE-OMEGA + 6-SIMPLE-Y CONSTRUCTIONS (SPREAD g=0 & ACTIVE t_lam=1)")
    print("=" * 165)
    for fname, Fb, Fe in [("F_5", F5, F5_4), ("F_7", F7, F7_4), ("F_10007", F10007, F10007), ("F_1e9+7", F1e97, F1e97), ("F_{2^12}", F212, F212)]:
        for n_st in (3, 4):
            alg = build_spread_3om_6y(Fb, n_strassen=n_st, seed=42)
            ok, msg = core.verify_brent(*alg, Fb)
            assert ok, msg
            alg_e = alg if Fb is Fe else core.lift_alg(*alg, Fe)
            d = diag.analyze_exceptional_line(*alg_e, Fe, random.Random(101), check_brent_flag=False)
            cr = d["core"]
            total_checked += 1
            if not cr["ok_9"]:
                viol_9 += 1
            el = d["exc_line"]
            print(
                diag.format_diag_summary(f"SPREAD_3Om6Y(nSt={n_st}):{fname}", d)
                + f" | t_all={cr['t_all']} rkM={el['dual']['rank_M3_Mxc']} dimGS={el['dual']['dim_G_S']} | block1:spread3Om6Y:{fname}:nSt={n_st}:seed=42",
                flush=True,
            )

    for fname, Fb, Fe in [("F_5", F5, F5_4), ("F_7", F7, F7_4), ("F_10007", F10007, F10007), ("F_1e9+7", F1e97, F1e97), ("F_{2^12}", F212, F212)]:
        alg = None
        used_seed = None
        for sd in range(42, 55):
            try:
                alg = build_active_3om_6y_full(Fb, seed=sd)
                used_seed = sd
                break
            except AssertionError:
                continue
        assert alg is not None, f"Active_3Om6Y failed for {fname}"
        ok, msg = core.verify_brent(*alg, Fb)
        assert ok, msg
        alg_e = alg if Fb is Fe else core.lift_alg(*alg, Fe)
        res = core.analyze_algorithm(*alg_e, Fe, random.Random(99), compute_kappa_p=False, check_second_dir=True)
        total_checked += 1
        if not res["ok_9"]:
            viol_9 += 1
        print(core.format_row(f"Active_3Om6Y_Comp:{fname}", res) + f" | block1:active3Om6Y:{fname}:seed={used_seed}", flush=True)

    print(f"\nBlock 1 complete: total_checked={total_checked}, violations_of_(9)={viol_9}, elapsed={time.time()-t0:.2f}s")


if __name__ == "__main__":
    main()
