"""
Systematic empirical test suite for bilinear decompositions of <3, 2, m>
in the common moving SC/FE frame.

Tests across all required families:
  Block 1: Exact Q(z) runs (char 0) - HK(3,2,3), Strassen(3,2,m), direct sums,
           GL basis changes, and pure-d-stratum alpha-split
  Block 2: Active t_lam > 0 example (antigravity-rangschranke.md §3) over F_5/F_{5^4},
           F_10007, F_1000000007, F_{2^12}, GL transforms, block-size & multi-H variants
  Block 3: Moving decompositions from antigravity-gegenlesung-ecke.md Anhang C
           over large prime fields and characteristic 2 (F_{2^8}, F_{2^12})
  Block 4: Direct sums (block decompositions for larger m) with and without GL mixing
  Block 5: Random admissible basis changes, extra summands beyond r_min
           (splits, canceling pairs/triples, random valid algorithms, pure-d-stratum)
  Block 6: Koszul-active polynomial-chain algorithms (n > 0, s > 0, i > 0, h1 > 0, h2 > 0)
           over odd characteristic and characteristic 2

Run: python3 -I -B erkundung/steigung-150-31/quadratisch/antigravity-empirie-testlauf.py
"""

import importlib
import os
import random
import sys
import time
from collections import Counter

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
core = importlib.import_module("antigravity-empirie-core")


# =============================================================================
# Additional Construction Helpers
# =============================================================================

def split_alpha(alg, idx, F, rng):
    """Split summand idx as alpha = alpha_1 + alpha_2 with both rank 2."""
    m, al, be, ga = alg
    al = [[r[:] for r in a] for a in al]
    be = [[r[:] for r in b] for b in be]
    ga = [[r[:] for r in g] for g in ga]
    while True:
        a1 = [[F.rand(rng) for _ in range(2)] for _ in range(3)]
        a2 = [[F.sub(al[idx][i][l], a1[i][l]) for l in range(2)] for i in range(3)]
        if core.mat_rank(a1, 2, F) == 2 and core.mat_rank(a2, 2, F) == 2:
            break
    al[idx] = a1
    al.append(a2)
    be.append([r[:] for r in be[idx]])
    ga.append([r[:] for r in ga[idx]])
    return m, al, be, ga


def split_beta(alg, idx, F, rng):
    """Split summand idx as beta = beta_1 + beta_2."""
    m, al, be, ga = alg
    al = [[r[:] for r in a] for a in al]
    be = [[r[:] for r in b] for b in be]
    ga = [[r[:] for r in g] for g in ga]
    b1 = [[F.rand(rng) for _ in range(m)] for _ in range(2)]
    b2 = [[F.sub(be[idx][l][j], b1[l][j]) for j in range(m)] for l in range(2)]
    be[idx] = b1
    be.append(b2)
    al.append([r[:] for r in al[idx]])
    ga.append([r[:] for r in ga[idx]])
    return m, al, be, ga


def split_gamma(alg, idx, F, rng):
    """Split summand idx as gamma = gamma_1 + gamma_2."""
    m, al, be, ga = alg
    al = [[r[:] for r in a] for a in al]
    be = [[r[:] for r in b] for b in be]
    ga = [[r[:] for r in g] for g in ga]
    g1 = [[F.rand(rng) for _ in range(m)] for _ in range(3)]
    g2 = [[F.sub(ga[idx][i][j], g1[i][j]) for j in range(m)] for i in range(3)]
    ga[idx] = g1
    ga.append(g2)
    al.append([r[:] for r in al[idx]])
    be.append([r[:] for r in be[idx]])
    return m, al, be, ga


def add_canceling_pairs(alg, n_pairs, F, rng, rank2_only=False, rank1_only=False):
    """Append n_pairs canceling pairs (alpha, beta, gamma) + (alpha, beta, -gamma)."""
    m, al, be, ga = alg
    al = [[r[:] for r in a] for a in al]
    be = [[r[:] for r in b] for b in be]
    ga = [[r[:] for r in g] for g in ga]
    for _ in range(n_pairs):
        while True:
            if rank1_only:
                vv = [F.rand(rng) for _ in range(3)]
                wv = [F.rand(rng) for _ in range(2)]
                if any(not F.is_zero(x) for x in vv) and any(not F.is_zero(x) for x in wv):
                    Ar = [[F.mul(vv[i], wv[l]) for l in range(2)] for i in range(3)]
                    break
            else:
                Ar = [[F.rand(rng) for _ in range(2)] for _ in range(3)]
                rk = core.mat_rank(Ar, 2, F)
                if (rank2_only and rk == 2) or (not rank2_only and rk >= 1):
                    break
        Br = [[F.rand(rng) for _ in range(m)] for _ in range(2)]
        Cr = [[F.rand(rng) for _ in range(m)] for _ in range(3)]
        al.append(Ar); be.append(Br); ga.append(Cr)
        al.append([r[:] for r in Ar]); be.append([r[:] for r in Br])
        ga.append([[F.neg(x) for x in r] for r in Cr])
    return m, al, be, ga


def add_collinear_zero_triple(alg, F, rng):
    """Append a 3-summand collinear rank-2 zero-tensor block sum_t alpha_t x beta x gamma_t = 0."""
    m, al, be, ga = alg
    al = [[r[:] for r in a] for a in al]
    be = [[r[:] for r in b] for b in be]
    ga = [[r[:] for r in g] for g in ga]
    # 3 distinct rank-2 alphas with row 2 zero, summing to 0, shared beta and gamma
    while True:
        a1 = [[F.rand_nz(rng), F.rand_nz(rng)], [F.rand_nz(rng), F.rand_nz(rng)], [F.zero, F.zero]]
        a2 = [[F.rand_nz(rng), F.rand_nz(rng)], [F.rand_nz(rng), F.rand_nz(rng)], [F.zero, F.zero]]
        a3 = [[F.neg(F.add(a1[i][l], a2[i][l])) for l in range(2)] for i in range(3)]
        if core.mat_rank(a1, 2, F) == 2 and core.mat_rank(a2, 2, F) == 2 and core.mat_rank(a3, 2, F) == 2:
            break
    Br = [[F.rand(rng) for _ in range(m)] for _ in range(2)]
    Cr = [[F.rand(rng) for _ in range(m)] for _ in range(3)]
    for A_loc in (a1, a2, a3):
        al.append(A_loc)
        be.append([r[:] for r in Br])
        ga.append([r[:] for r in Cr])
    return m, al, be, ga


def build_random_valid(m, r, F, rng, frac_rk2=0.7):
    """Build a random valid <3,2,m> decomposition of length r (for r >= 12*m)."""
    n_rk2 = int(r * frac_rk2)
    for _ in range(10):
        alphas, betas = [], []
        for t in range(r):
            if t < n_rk2:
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
            be = [[F.rand(rng) for _ in range(m)] for _ in range(2)]
            alphas.append(al)
            betas.append(be)
        M_AB = [[F.mul(alphas[t][i1][l1], betas[t][l2][j1]) for t in range(r)]
                for i1 in range(3) for l1 in range(2) for l2 in range(2) for j1 in range(m)]
        Y_mat = [[F.one if (l1 == l2 and i1 == i2 and j1 == j2) else F.zero
                  for i2 in range(3) for j2 in range(m)]
                 for i1 in range(3) for l1 in range(2) for l2 in range(2) for j1 in range(m)]
        X = core.solve_linear(M_AB, Y_mat, F)
        if X is not None:
            gammas = [[[X[t][i2 * m + j2] for j2 in range(m)] for i2 in range(3)] for t in range(r)]
            # Add a tiny random kernel combination if r > 12*m so all summands remain active
            if r > 12 * m:
                ns = core.nullspace(M_AB, r, F)
                for kv in ns:
                    for i2 in range(3):
                        for j2 in range(m):
                            c = F.rand_nz(rng)
                            for t in range(r):
                                if not F.is_zero(kv[t]):
                                    gammas[t][i2][j2] = F.add(gammas[t][i2][j2], F.mul(c, kv[t]))
            return m, alphas, betas, gammas
    return None


def build_active_multiH(F, K=2, s_block=74, r_comp=120, seed=7):
    """Active collinear block with K independent z-linear H-relations (yields t_lam = K)."""
    rng = random.Random(seed)
    z, o = F.zero, F.one
    m_base = 6 * K
    cols_B = [6 * k + c for k in range(K) for c in (0, 1, 3, 4)]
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
        al = [[a0, b0], [a1, b1], [z, z]]
        be = [[z] * m_base for _ in range(2)]
        for k in range(K):
            u, w, pf0, pf1 = [F.rand_nz(rng) for _ in range(4)]
            for ii, pf in [(0, pf0), (1, pf1)]:
                Ai, Bi = al[ii][0], al[ii][1]
                be[0][6 * k + ii] = pf
                be[1][6 * k + ii] = F.mul(Ai, u)
                be[0][6 * k + ii + 3] = F.neg(F.mul(Bi, w))
                be[1][6 * k + ii + 3] = F.add(pf, F.add(F.mul(Ai, w), F.mul(Bi, u)))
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
        be = [[z] * m_base for _ in range(2)]
        for k in range(K):
            u, w = F.rand_nz(rng), F.rand_nz(rng)
            pf = [F.rand(rng) for _ in range(3)]
            for i in range(3):
                Ai, Bi = al[i][0], al[i][1]
                be[0][6 * k + i] = pf[i]
                be[1][6 * k + i] = F.mul(Ai, u)
                be[0][6 * k + i + 3] = F.neg(F.mul(Bi, w))
                be[1][6 * k + i + 3] = F.add(pf[i], F.add(F.mul(Ai, w), F.mul(Bi, u)))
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


def build_monom_chain(monoms, F, rng, deg_f=1, extra_r=10, all_rk2=False, r_override=None):
    """Build a valid Brent decomposition whose J_z contains the prescribed monomial span."""
    D_max = max(a0 + a1 + a2 for a0, a1, a2 in monoms)
    D_tot = D_max + deg_f
    m = len(monoms) * D_tot
    r = r_override if r_override is not None else (12 * m + extra_r)
    alphas = []
    for t in range(r):
        if all_rk2 or t < r * 2 // 3:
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
        alphas.append(al)

    def poly_mul(p1, p2):
        out = [F.zero] * (len(p1) + len(p2) - 1)
        for i, a in enumerate(p1):
            if not F.is_zero(a):
                for j, b in enumerate(p2):
                    if not F.is_zero(b):
                        out[i + j] = F.add(out[i + j], F.mul(a, b))
        return out

    betas = [[[F.zero] * m for _ in range(2)] for _ in range(r)]
    for t in range(r):
        A_lin = [[alphas[t][i][0], alphas[t][i][1]] for i in range(3)]
        f_poly = [F.rand_nz(rng) for _ in range(deg_f + 1)]
        col = 0
        for a0, a1, a2 in monoms:
            poly = f_poly[:]
            for _ in range(a0):
                poly = poly_mul(poly, A_lin[0])
            for _ in range(a1):
                poly = poly_mul(poly, A_lin[1])
            for _ in range(a2):
                poly = poly_mul(poly, A_lin[2])
            poly = poly + [F.zero] * (D_tot + 1 - len(poly))
            p_free = [F.rand(rng) for _ in range(D_tot - 1)]
            betas[t][1][col] = poly[0]
            for k in range(D_tot - 1):
                betas[t][0][col + k] = p_free[k]
                betas[t][1][col + k + 1] = F.add(poly[k + 1], p_free[k])
            betas[t][0][col + D_tot - 1] = F.neg(poly[D_tot])
            col += D_tot

    M_AB = [[F.mul(alphas[t][i1][l1], betas[t][l2][j1]) for t in range(r)]
            for i1 in range(3) for l1 in range(2) for l2 in range(2) for j1 in range(m)]
    Y_mat = [[F.one if (l1 == l2 and i1 == i2 and j1 == j2) else F.zero
              for i2 in range(3) for j2 in range(m)]
             for i1 in range(3) for l1 in range(2) for l2 in range(2) for j1 in range(m)]
    X = core.solve_linear(M_AB, Y_mat, F)
    if X is None:
        return None
    gammas = [[[X[t][i2 * m + j2] for j2 in range(m)] for i2 in range(3)] for t in range(r)]
    keep = [t for t in range(r) if any(not F.is_zero(gammas[t][i][j]) for i in range(3) for j in range(m))]
    return m, [alphas[t] for t in keep], [betas[t] for t in keep], [gammas[t] for t in keep]


# =============================================================================
# Main Execution
# =============================================================================

def main():
    t_start = time.time()
    all_results = []

    def record(label, res):
        all_results.append((label, res))
        print(core.format_row(label, res), flush=True)

    Fqz = core.RatQField()
    F5 = core.PrimeField(5)
    F54 = core.GF5_4Field()
    F10007 = core.PrimeField(10007)
    F1e97 = core.PrimeField(1000000007)
    F256 = core.GF2ExtField(8, 0x11B)      # x^8 + x^4 + x^3 + x + 1
    F212 = core.GF2ExtField(12, 0x1053)    # x^12 + x^6 + x^4 + x + 1

    print("=" * 165)
    print("BLOCK 1: Exact Q(z) runs (Characteristic 0)")
    print("=" * 165)
    hk_q = core.build_hk_323(Fqz)
    record("HK(3,2,3)", core.analyze_algorithm(*hk_q, Fqz))

    # GL basis changes over Q(z)
    U3_q1 = [[Fqz.elem(x) for x in r] for r in [[1, 2, -1], [0, 1, 3], [2, -1, 1]]]
    V2_q1 = [[Fqz.elem(x) for x in r] for r in [[2, 1], [1, 1]]]
    W3_q1 = [[Fqz.elem(x) for x in r] for r in [[1, 1, 0], [0, 1, 2], [1, 0, 1]]]
    al_t, be_t, ga_t = core.apply_gl_transform(*hk_q, U3_q1, V2_q1, W3_q1, Fqz)
    record("HK(3,2,3) GL-change #1", core.analyze_algorithm(3, al_t, be_t, ga_t, Fqz))

    U3_q2 = [[Fqz.elem(x) for x in r] for r in [[2, 1, 3], [1, -2, 1], [0, 1, 2]]]
    V2_q2 = [[Fqz.elem(x) for x in r] for r in [[1, -2], [3, 1]]]
    W3_q2 = [[Fqz.elem(x) for x in r] for r in [[2, 0, 1], [1, 1, -1], [0, 2, 1]]]
    al_t, be_t, ga_t = core.apply_gl_transform(*hk_q, U3_q2, V2_q2, W3_q2, Fqz)
    record("HK(3,2,3) GL-change #2", core.analyze_algorithm(3, al_t, be_t, ga_t, Fqz))

    # Alpha-split of HK(3,2,3) over Q(z) -> pure d-stratum (g=0, dY=0, dO=1)
    m_hk, al_hk, be_hk, ga_hk = hk_q
    al_sp = [[r[:] for r in a] for a in al_hk]
    be_sp = [[r[:] for r in b] for b in be_hk]
    ga_sp = [[r[:] for r in g] for g in ga_hk]
    a1_q = [[Fqz.elem(x) for x in r] for r in [[1, 2], [3, -1], [2, 1]]]
    a2_q = [[Fqz.sub(al_sp[6][i][l], a1_q[i][l]) for l in range(2)] for i in range(3)]
    al_sp[6] = a1_q; al_sp.append(a2_q)
    be_sp.append([r[:] for r in be_sp[6]]); ga_sp.append([r[:] for r in ga_sp[6]])
    record("HK(3,2,3) alpha-split Q(z)", core.analyze_algorithm(3, al_sp, be_sp, ga_sp, Fqz))

    # Strassen(3,2,m) over Q(z)
    for m_s in (2, 3, 4):
        st_q = core.build_strassen_32m(m_s, Fqz, apply_gl=False)
        record(f"Strassen(3,2,{m_s})", core.analyze_algorithm(*st_q, Fqz))

    # Direct sums over Q(z)
    hk2_q = core.direct_sum_algs(hk_q, hk_q, Fqz)
    record("HK(3,2,3) + HK(3,2,3)", core.analyze_algorithm(*hk2_q, Fqz))

    st2_q = core.build_strassen_32m(2, Fqz, apply_gl=False)
    hk_st_q = core.direct_sum_algs(hk_q, st2_q, Fqz)
    record("HK(3,2,3) + Strassen(3,2,2)", core.analyze_algorithm(*hk_st_q, Fqz))

    print("\n" + "=" * 165)
    print("BLOCK 2: Active t_lam > 0 example (antigravity-rangschranke.md §3) and variants")
    print("=" * 165)
    # Original over F_5 with generic frame in F_{5^4}
    alg_f5 = core.build_active_tlam_alg(F5, seed=1, s_block=37, r_comp=60)
    alg_f54 = core.lift_alg(*alg_f5, F54)
    record("Active(3,2,15) F_5/F_{5^4}", core.analyze_algorithm(*alg_f54, F54, random.Random(101)))

    # Over F_10007 and F_1000000007
    alg_a1 = core.build_active_tlam_alg(F10007, seed=2026, s_block=37, r_comp=60)
    record("Active(3,2,15) F_10007", core.analyze_algorithm(*alg_a1, F10007, random.Random(19)))

    alg_a2 = core.build_active_tlam_alg(F1e97, seed=2026, s_block=37, r_comp=60)
    record("Active(3,2,15) F_1e9+7", core.analyze_algorithm(*alg_a2, F1e97, random.Random(19)))

    # GL transforms of Active(3,2,15)
    rng_gl = random.Random(314)
    for k_gl in range(1, 4):
        al_t, be_t, ga_t = core.random_gl_transform(*alg_a1, F10007, rng_gl)
        record(f"Active(3,2,15) GL #{k_gl}", core.analyze_algorithm(alg_a1[0], al_t, be_t, ga_t, F10007, rng_gl))

    # Block-size variants (sb=29, 33, 38, 40)
    for sb in (29, 33, 38, 40):
        alg_sb = core.build_active_tlam_alg(F10007, seed=2026, s_block=sb, r_comp=60)
        record(f"Active sb={sb} (m={alg_sb[0]})", core.analyze_algorithm(*alg_sb, F10007, random.Random(sb + 100)))

    # Multi-H active block (K=2 -> t_lam = 2!)
    alg_k2 = build_active_multiH(F10007, K=2, s_block=74, r_comp=120, seed=7)
    record("Active multi-H K=2 (sb=74)", core.analyze_algorithm(*alg_k2, F10007, random.Random(77), compute_kappa_p=False))

    # Active(3,2,15) in Characteristic 2 (F_{2^12})
    alg_a_c2 = core.build_active_tlam_alg(F212, seed=2026, s_block=37, r_comp=60)
    record("Active(3,2,15) char 2 F_{2^12}", core.analyze_algorithm(*alg_a_c2, F212, random.Random(19)))

    print("\n" + "=" * 165)
    print("BLOCK 3: Moving decompositions from antigravity-gegenlesung-ecke.md Anhang C (odd & char 2)")
    print("=" * 165)
    rng3 = random.Random(12345)
    for F_cur, tag in [(F10007, "F_10007"), (F1e97, "F_1e9+7"), (F256, "F_{2^8}"), (F212, "F_{2^12}")]:
        hk_f = core.build_hk_323(F_cur)
        record(f"HK(3,2,3) {tag}", core.analyze_algorithm(*hk_f, F_cur, rng3))
        m_list = (2, 3, 4) if tag in ("F_1e9+7", "F_{2^8}") else (2, 3, 4, 5, 6)
        for m_s in m_list:
            for ex in (0, 1) if m_s >= 4 else (0, 1, 2):
                alg_st = core.build_strassen_32m(m_s, F_cur, rng3, extra=ex, apply_gl=True)
                record(f"Strassen(3,2,{m_s})+{ex} {tag}", core.analyze_algorithm(*alg_st, F_cur, rng3))

    print("\n" + "=" * 165)
    print("BLOCK 4: Direct sums (block decompositions for larger m, with/without GL mixing)")
    print("=" * 165)
    rng4 = random.Random(4444)
    hk_p = core.build_hk_323(F10007)
    st2_p = core.build_strassen_32m(2, F10007, rng4, extra=0, apply_gl=True)
    st2p1_p = core.build_strassen_32m(2, F10007, rng4, extra=1, apply_gl=True)

    # HK^{\oplus k} for k = 2, 3, 4
    cur = hk_p
    for k_rep in (2, 3, 4):
        cur = core.direct_sum_algs(cur, hk_p, F10007)
        record(f"HK^{k_rep} (m={cur[0]})", core.analyze_algorithm(*cur, F10007, rng4))
        al_t, be_t, ga_t = core.random_gl_transform(*cur, F10007, rng4)
        record(f"HK^{k_rep} + GL (m={cur[0]})", core.analyze_algorithm(cur[0], al_t, be_t, ga_t, F10007, rng4))

    # Mixed direct sums
    for lbl, a_pair in [
        ("HK + Strassen(2)", (hk_p, st2_p)),
        ("HK + Strassen(2)+1", (hk_p, st2p1_p)),
        ("HK + Active(15)", (hk_p, alg_a1)),
        ("Strassen(2) + Active(15)", (st2_p, alg_a1)),
    ]:
        ds = core.direct_sum_algs(a_pair[0], a_pair[1], F10007)
        record(lbl, core.analyze_algorithm(*ds, F10007, rng4, compute_kappa_p=(len(ds[1]) <= 180)))

    # Active(15) + Active(15) -> t_lam = 2!
    ds_aa = core.direct_sum_algs(alg_a1, alg_a1, F10007)
    al_t, be_t, ga_t = core.random_gl_transform(*ds_aa, F10007, rng4)
    record("Active(15)+Active(15)+GL", core.analyze_algorithm(ds_aa[0], al_t, be_t, ga_t, F10007, rng4, compute_kappa_p=False))

    # Char 2 direct sums over F_{2^12}
    hk_c2 = core.build_hk_323(F212)
    st2_c2 = core.build_strassen_32m(2, F212, rng4, extra=0, apply_gl=True)
    record("HK + HK (char 2)", core.analyze_algorithm(*core.direct_sum_algs(hk_c2, hk_c2, F212), F212, rng4))
    record("HK + Strassen(2) (char 2)", core.analyze_algorithm(*core.direct_sum_algs(hk_c2, st2_c2, F212), F212, rng4))
    record("Strassen(2)+Active(15) c2", core.analyze_algorithm(*core.direct_sum_algs(st2_c2, alg_a_c2, F212), F212, rng4, compute_kappa_p=False))

    print("\n" + "=" * 165)
    print("BLOCK 5: Random GL changes, extra summands beyond r_min, and pure d-stratum")
    print("=" * 165)
    rng5 = random.Random(5555)
    # Splits of HK(3,2,3) -> pure d-stratum!
    record("HK + 1 alpha-split (rk2)", core.analyze_algorithm(*split_alpha(hk_p, 6, F10007, rng5), F10007, rng5))
    record("HK + 1 alpha-split (rk1)", core.analyze_algorithm(*split_alpha(hk_p, 0, F10007, rng5), F10007, rng5))
    hk_2a = split_alpha(split_alpha(hk_p, 0, F10007, rng5), 1, F10007, rng5)
    record("HK + 2 alpha-splits", core.analyze_algorithm(*hk_2a, F10007, rng5))
    hk_3a = split_alpha(hk_2a, 2, F10007, rng5)
    record("HK + 3 alpha-splits", core.analyze_algorithm(*hk_3a, F10007, rng5))
    record("HK + 1 beta-split", core.analyze_algorithm(*split_beta(hk_p, 6, F10007, rng5), F10007, rng5))
    record("HK + 1 gamma-split", core.analyze_algorithm(*split_gamma(hk_p, 6, F10007, rng5), F10007, rng5))

    # Splits of Strassen(3,2,2) and Strassen(3,2,4)
    st4_p = core.build_strassen_32m(4, F10007, rng5, extra=0, apply_gl=True)
    record("Strassen(2) + 1 alpha-split", core.analyze_algorithm(*split_alpha(st2_p, 0, F10007, rng5), F10007, rng5))
    st4_2a = split_alpha(split_alpha(st4_p, 0, F10007, rng5), 1, F10007, rng5)
    record("Strassen(4) + 2 alpha-splits", core.analyze_algorithm(*st4_2a, F10007, rng5))

    # Canceling pairs and collinear zero-tensor triples added to HK
    record("HK + 1 rk2-pair", core.analyze_algorithm(*add_canceling_pairs(hk_p, 1, F10007, rng5, rank2_only=True), F10007, rng5))
    record("HK + 2 rk2-pairs", core.analyze_algorithm(*add_canceling_pairs(hk_p, 2, F10007, rng5, rank2_only=True), F10007, rng5))
    record("HK + 1 rk1-pair", core.analyze_algorithm(*add_canceling_pairs(hk_p, 1, F10007, rng5, rank1_only=True), F10007, rng5))
    record("HK + collinear zero-triple", core.analyze_algorithm(*add_collinear_zero_triple(hk_p, F10007, rng5), F10007, rng5))
    record("HK + 2 col. zero-triples", core.analyze_algorithm(*add_collinear_zero_triple(add_collinear_zero_triple(hk_p, F10007, rng5), F10007, rng5), F10007, rng5))

    # Char 2 splits and pairs
    record("HK + 1 alpha-split (c2)", core.analyze_algorithm(*split_alpha(hk_c2, 6, F212, rng5), F212, rng5))
    record("HK + col. zero-triple (c2)", core.analyze_algorithm(*add_collinear_zero_triple(hk_c2, F212, rng5), F212, rng5))

    # Random valid redundant algorithms beyond r_min
    for m_r, r_r, frac, F_cur, tag in [
        (2, 24, 1.0, F10007, "F_10007"),
        (2, 28, 0.7, F10007, "F_10007"),
        (3, 36, 1.0, F10007, "F_10007"),
        (3, 40, 0.5, F10007, "F_10007"),
        (4, 52, 0.75, F10007, "F_10007"),
        (2, 24, 1.0, F212, "F_{2^12}"),
        (3, 38, 0.6, F212, "F_{2^12}"),
    ]:
        alg_rv = build_random_valid(m_r, r_r, F_cur, rng5, frac_rk2=frac)
        record(f"Rand({m_r},r={r_r},rk2={int(frac*100)}%) {tag}", core.analyze_algorithm(*alg_rv, F_cur, rng5))

    print("\n" + "=" * 165)
    print("BLOCK 6: Koszul-active polynomial-chain algorithms (n, s, i, h1, h2 > 0)")
    print("=" * 165)
    rng6 = random.Random(6666)
    mon_d1 = [(1, 0, 0), (0, 1, 0), (0, 0, 1)]
    mon_d2 = [(2, 0, 0), (1, 1, 0), (1, 0, 1), (0, 2, 0), (0, 1, 1), (0, 0, 2)]
    mon_d2_drop = [(2, 0, 0), (1, 1, 0), (1, 0, 1), (0, 2, 0), (0, 1, 1)]
    mon_d3 = [(a0, a1, 3 - a0 - a1) for a0 in range(4) for a1 in range(4 - a0)]

    for F_cur, tag in [(F10007, "F_10007"), (F212, "F_{2^12}")]:
        alg_d1 = build_monom_chain(mon_d1, F_cur, rng6, deg_f=1, extra_r=6)
        record(f"PolyChain D=1 {tag}", core.analyze_algorithm(*alg_d1, F_cur, rng6, compute_kappa_p=False))
        alg_d2 = build_monom_chain(mon_d2, F_cur, rng6, deg_f=1, extra_r=6)
        record(f"PolyChain D=2 {tag}", core.analyze_algorithm(*alg_d2, F_cur, rng6, compute_kappa_p=False))
        alg_d2d = build_monom_chain(mon_d2_drop, F_cur, rng6, deg_f=1, extra_r=6)
        record(f"PolyChain D=2-a2^2 {tag}", core.analyze_algorithm(*alg_d2d, F_cur, rng6, compute_kappa_p=False))

    # Full D=3 over F_10007 (m=40, gives n=6, s=3, v=3, i=1, dim_HP1=10, L=15!)
    alg_d3 = build_monom_chain(mon_d3, F10007, rng6, deg_f=1, r_override=390)
    if alg_d3 is not None:
        record("PolyChain D=3 (i=1) F_10007", core.analyze_algorithm(*alg_d3, F10007, rng6, compute_kappa_p=False, check_second_dir=False))

    # =========================================================================
    # Summary Statistics
    # =========================================================================
    print("\n" + "=" * 165)
    print("SUMMARY")
    print("=" * 165)
    n_tot = len(all_results)
    odd_res = [(l, r) for l, r in all_results if r["char"] != 2]
    c2_res = [(l, r) for l, r in all_results if r["char"] == 2]
    pure_d_res = [(l, r) for l, r in all_results if r["pure_d"]]
    pure_d_pos = [(l, r) for l, r in pure_d_res if r["d_Om"] > 0]
    tpos_res = [(l, r) for l, r in all_results if r["t_lam"] > 0]

    print(f"Total algorithms verified (full Brent + SC + FE): {n_tot} (odd/char0: {len(odd_res)}, char 2: {len(c2_res)})")
    print(f"Violations of (9):      {sum(not r['ok_9'] for _, r in all_results)}")
    print(f"Violations of (9'):     {sum(not r['ok_9p'] for _, r in all_results)}")
    print(f"Violations of pure-d:   {sum(not r['ok_pure_d'] for _, r in all_results)} (tested {len(pure_d_res)} pure-d, {len(pure_d_pos)} with d_Om > 0)")
    print(f"Violations of Koszul 1: {sum(not r['ok_K1'] for _, r in all_results)} (h1 < 0: {sum(r['h1'] < 0 for _, r in all_results)})")
    print(f"Violations of Koszul 2: {sum(not r['ok_K2'] for _, r in all_results)} (k2 < 0: {sum(r['k2'] < 0 for _, r in all_results)}, h2 < 0: {sum(r['h2'] < 0 for _, r in all_results)}, k2 > 0: {sum(r['k2'] > 0 for _, r in all_results)})")
    print(f"Violations of DIM1:     {sum(not r['ok_DIM1'] for _, r in all_results)}")
    print(f"Violations of DIM2:     {sum(not r['ok_DIM2'] for _, r in all_results)}")
    print(f"Violations of Q19:      {sum(not r['ok_Q19'] for _, r in all_results)}")
    print(f"Violations of R43:      {sum(not r['ok_R43'] for _, r in all_results)}")
    print(f"Violations of (N0):     {sum(not r['ok_N0'] for _, r in all_results)}")
    print(f"Odd-char L4 / 7a / 7b:  L4_bad={sum(not r['ok_L4'] for _, r in odd_res)}, p>tL={sum(not r['ok_p_le_t'] for _, r in odd_res)}, 7a_bad={sum(not r['ok_7a'] for _, r in odd_res)}, 7b_bad={sum(not r['ok_7b'] for _, r in odd_res)}")
    print(f"Char-2   L4 / 7a / 7b:  L4_bad={sum(not r['ok_L4'] for _, r in c2_res)}, p>tL={sum(not r['ok_p_le_t'] for _, r in c2_res)}, 7a_bad={sum(not r['ok_7a'] for _, r in c2_res)}, 7b_bad={sum(not r['ok_7b'] for _, r in c2_res)}")

    print("\nDistribution of t_lam:", sorted(Counter(r["t_lam"] for _, r in all_results).items()))
    print("Distribution of d_Om: ", sorted(Counter(r["d_Om"] for _, r in all_results).items()))
    print("Distribution of q:    ", sorted(Counter(r["q"] for _, r in all_results).items()))

    # Tightest cases for (9) overall, with d > 0, and with t_lam > 0
    s9_all = sorted(all_results, key=lambda lr: (lr[1]["slack_9"], -lr[1]["t_lam"]))
    print("\nTightest cases for (9) (overall):")
    for l, r in s9_all[:6]:
        print(f"  {l:32s} ({r['field']:8s}): 4*tL={4*r['t_lam']} <= 4*dY+d+3*g={4*r['d_Y']+r['d']+3*r['g']} (slack={r['slack_9']}, dO={r['d_Om']}, dY={r['d_Y']}, g={r['g']})")
    s9_dpos = sorted([(l, r) for l, r in all_results if r["d"] > 0], key=lambda lr: (lr[1]["slack_9"], -lr[1]["t_lam"]))
    print("Tightest cases for (9) with d > 0:")
    for l, r in s9_dpos[:6]:
        print(f"  {l:32s} ({r['field']:8s}): 4*tL={4*r['t_lam']} <= 4*dY+d+3*g={4*r['d_Y']+r['d']+3*r['g']} (slack={r['slack_9']}, dO={r['d_Om']}, dY={r['d_Y']}, g={r['g']})")
    if tpos_res:
        s9_tpos = sorted(tpos_res, key=lambda lr: (lr[1]["slack_9"], lr[1]["slack_9"] / max(1, lr[1]["t_lam"])))
        print("Tightest cases for (9) with t_lam > 0:")
        for l, r in s9_tpos[:6]:
            print(f"  {l:32s} ({r['field']:8s}): 4*tL={4*r['t_lam']} <= 4*dY+d+3*g={4*r['d_Y']+r['d']+3*r['g']} (slack={r['slack_9']}, dO={r['d_Om']}, dY={r['d_Y']}, g={r['g']}, q={r['q']}, t_all={r['t_all']})")

    print(f"\nElapsed time: {time.time() - t_start:.2f} s")


if __name__ == "__main__":
    main()
