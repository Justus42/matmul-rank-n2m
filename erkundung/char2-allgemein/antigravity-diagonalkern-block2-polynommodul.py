#!/usr/bin/env python3
"""
Compute Block 2: Polynomial-Module and Alternating-Phi Bi-Degree Constructions
in Characteristic 2 (Achieving B > 0, N >= 2, s > 0, K_2 != 0, delta_T > 0,
and Nonzero B-Part delta_B > 0) + Odd-Characteristic Critical-Regime Controls.

Covers:
  Part 1: Odd-degree homogeneous polynomial modules PolyD(D) for D = 1, 3, 5
          over GF(2^12), GF(2^16), and F_10007 (including minimal-rank PolyD3).
  Part 2: Alternating-phi bi-degree family AltS(a, b) for (0,0), (1,0), and
          full AltS_2(even) over GF(2^12) and GF(2^16).
  Part 3: Direct sums & couplings with PolyD3 (PolyD3+HK, PolyD3+4Om+2Y, 2*PolyD3).
  Part 4: Odd-characteristic controls in the critical regime (EvenDeg2_Sym,
          PolyD3 over F_10007, OddQuadS1 with B=3, N=9, s=3, K_2=3, delta_T=0).

Run: python3 -I -B erkundung/char2-allgemein/antigravity-diagonalkern-block2-polynommodul.py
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
core = importlib.import_module("antigravity-empirie-core")
b1 = importlib.import_module("antigravity-ausnahmegerade-block1-handbau")


# =============================================================================
# Polynomial & Monomial Helpers
# =============================================================================

def poly_mul_gen(p, q, F):
    out = [F.zero] * (len(p) + len(q) - 1)
    for i, a in enumerate(p):
        if not F.is_zero(a):
            for j, b in enumerate(q):
                if not F.is_zero(b):
                    out[i + j] = F.add(out[i + j], F.mul(a, b))
    return out


def poly_pow_gen(p, e, F):
    res = [F.one]
    for _ in range(e):
        res = poly_mul_gen(res, p, F)
    return res


def gen_monoms_3(d):
    return [(a, b, d - a - b) for a in range(d + 1) for b in range(d + 1 - a)]


def eval_mon3(mo, vec, F):
    res = F.one
    for val, e in zip(vec, mo):
        if e:
            res = F.mul(res, F.pow(val, e))
    return res


def solve_gammas_exact(m, alphas, betas, F):
    r = len(alphas)
    M_AB = [[F.mul(alphas[t][i1][l1], betas[t][l2][j1]) for t in range(r)]
            for i1 in range(3) for l1 in range(2) for l2 in range(2) for j1 in range(m)]
    Y_mat = [[F.one if (l1 == l2 and i1 == i2 and j1 == j2) else F.zero
              for i2 in range(3) for j2 in range(m)]
             for i1 in range(3) for l1 in range(2) for l2 in range(2) for j1 in range(m)]
    X = dg.solve_linear(M_AB, Y_mat, F)
    if X is None:
        return None
    return [[[X[t][i2 * m + j2] for j2 in range(m)] for i2 in range(3)] for t in range(r)]


# =============================================================================
# Construction 1: Odd-Degree Homogeneous Polynomial Modules PolyD(D)
# =============================================================================

def build_poly_module(deg_D, F, r_om, r_y, seed=42):
    """Build odd-degree homogeneous polynomial module PolyD(deg_D) in any field F.
    Drops identically zero z^(2j), z^(2j+1) columns (relevant for D >= 5 in char 2)."""
    assert deg_D % 2 == 1
    ell = (deg_D - 1) // 2
    rng = random.Random(seed)
    monoms = gen_monoms_3(deg_D)

    probe_al = [[F.rand_nz(rng) for _ in range(2)] for _ in range(3)]
    active_cols = []
    for d0, d1, d2 in monoms:
        poly = poly_mul_gen(
            poly_mul_gen(poly_pow_gen(probe_al[0], d0, F), poly_pow_gen(probe_al[1], d1, F), F),
            poly_pow_gen(probe_al[2], d2, F), F,
        )
        for j in range(ell + 1):
            if not (F.is_zero(poly[2 * j]) and F.is_zero(poly[2 * j + 1])):
                active_cols.append((d0, d1, d2, j))

    m = len(active_cols)
    r = r_om + r_y
    alphas = []
    betas = [[[F.zero] * m for _ in range(2)] for _ in range(r)]

    for t in range(r_om):
        while True:
            al = [[F.rand_nz(rng) for _ in range(2)] for _ in range(3)]
            if dg.mat_rank(al, 2, F) == 2:
                break
        alphas.append(al)
        gt = F.rand_nz(rng)
        cache = {}
        for col, (d0, d1, d2, j) in enumerate(active_cols):
            key = (d0, d1, d2)
            if key not in cache:
                cache[key] = poly_mul_gen(
                    poly_mul_gen(poly_pow_gen(al[0], d0, F), poly_pow_gen(al[1], d1, F), F),
                    poly_pow_gen(al[2], d2, F), F,
                )
            poly = cache[key]
            betas[t][1][col] = F.mul(gt, poly[2 * j])
            betas[t][0][col] = F.neg(F.mul(gt, poly[2 * j + 1]))

    for t in range(r_om, r):
        v = [F.rand_nz(rng) for _ in range(3)]
        w = [F.rand_nz(rng) for _ in range(2)]
        al = [[F.mul(v[i], w[l]) for l in range(2)] for i in range(3)]
        alphas.append(al)
        gp = [F.rand_nz(rng) for _ in range(deg_D + 1)]
        for col, (d0, d1, d2, j) in enumerate(active_cols):
            sc = F.mul(F.mul(F.pow(v[0], d0), F.pow(v[1], d1)), F.pow(v[2], d2))
            betas[t][1][col] = F.mul(sc, gp[2 * j])
            betas[t][0][col] = F.neg(F.mul(sc, gp[2 * j + 1]))

    gammas = solve_gammas_exact(m, alphas, betas, F)
    assert gammas is not None, f"Brent solve failed for PolyD({deg_D}) with r_om={r_om}, r_y={r_y}"
    return m, alphas, betas, gammas


# =============================================================================
# Construction 2: Alternating-Phi Bi-Degree Family AltS(a, b) in Char 2
# =============================================================================

def build_alts_bideg(a_deg, b_deg, F, r_om, r_y, seed=42):
    """Build single bi-degree alternating-phi module AltS(a_deg, b_deg) in char 2.
    G = Sym^{a_deg}(x) (x) Sym^{b_deg}(y), dim t = C(a+2,2)*C(b+2,2).
    V = [Sym^{a+1}(x) (x) Sym^b(y)] (+) [Sym^a(x) (x) Sym^{b+1}(y)], dim N.
    On Y:
      bi-degree (a+1, b) uses phi = v^(2*alpha) * u^beta * (g0 + z*g1)
      bi-degree (a, b+1) uses phi = u^alpha * v^(2*beta) * (g2 + z*g3)
    Columns: 3*N (for V * A_r) + 2*t (for G * A_0 A_1 A_2).
    """
    assert F.char2
    rng = random.Random(seed)
    mon_g = [(ma, mb) for ma in gen_monoms_3(a_deg) for mb in gen_monoms_3(b_deg)]
    mon_x = [(ma, mb) for ma in gen_monoms_3(a_deg + 1) for mb in gen_monoms_3(b_deg)]
    mon_y = [(ma, mb) for ma in gen_monoms_3(a_deg) for mb in gen_monoms_3(b_deg + 1)]

    m = 3 * (len(mon_x) + len(mon_y)) + 2 * len(mon_g)
    r = r_om + r_y
    alphas = []
    betas = [[[0] * m for _ in range(2)] for _ in range(r)]

    for t in range(r_om):
        while True:
            al = [[F.rand_nz(rng) for _ in range(2)] for _ in range(3)]
            if dg.mat_rank(al, 2, F) == 2:
                break
        alphas.append(al)
        x = [F.mul(al[i][0], al[i][0]) for i in range(3)]
        y = [F.mul(al[i][1], al[i][1]) for i in range(3)]
        gt = F.rand_nz(rng)
        col = 0
        for ma, mb in mon_x:
            val = F.mul(gt, F.mul(eval_mon3(ma, x, F), eval_mon3(mb, y, F)))
            for rr in range(3):
                betas[t][1][col] = F.mul(val, al[rr][0])
                betas[t][0][col] = F.mul(val, al[rr][1])
                col += 1
        for ma, mb in mon_y:
            val = F.mul(gt, F.mul(eval_mon3(ma, x, F), eval_mon3(mb, y, F)))
            for rr in range(3):
                betas[t][1][col] = F.mul(val, al[rr][0])
                betas[t][0][col] = F.mul(val, al[rr][1])
                col += 1
        A012 = poly_mul_gen(poly_mul_gen(al[0], al[1], F), al[2], F)
        for ma, mb in mon_g:
            val = F.mul(gt, F.mul(eval_mon3(ma, x, F), eval_mon3(mb, y, F)))
            betas[t][1][col] = F.mul(val, A012[0])
            betas[t][0][col] = F.mul(val, A012[1])
            col += 1
            betas[t][1][col] = F.mul(val, A012[2])
            betas[t][0][col] = F.mul(val, A012[3])
            col += 1

    for t in range(r_om, r):
        v = [F.rand_nz(rng) for _ in range(3)]
        w = [F.rand_nz(rng) for _ in range(2)]
        al = [[F.mul(v[i], w[l]) for l in range(2)] for i in range(3)]
        alphas.append(al)
        v2 = [F.mul(v[i], v[i]) for i in range(3)]
        u = [F.rand_nz(rng) for _ in range(3)]
        g0, g1, g2, g3 = [F.rand_nz(rng) for _ in range(4)]
        col = 0
        for ma, mb in mon_x:
            val = F.mul(eval_mon3(ma, v2, F), eval_mon3(mb, u, F))
            for rr in range(3):
                vr = F.mul(val, v[rr])
                betas[t][1][col] = F.mul(vr, g0)
                betas[t][0][col] = F.mul(vr, g1)
                col += 1
        for ma, mb in mon_y:
            val = F.mul(eval_mon3(ma, u, F), eval_mon3(mb, v2, F))
            for rr in range(3):
                vr = F.mul(val, v[rr])
                betas[t][1][col] = F.mul(vr, g2)
                betas[t][0][col] = F.mul(vr, g3)
                col += 1
        v012 = F.mul(F.mul(v[0], v[1]), v[2])
        for ma, mb in mon_g:
            val0 = F.mul(F.mul(eval_mon3(ma, v2, F), eval_mon3(mb, u, F)), v012)
            val1 = F.mul(F.mul(eval_mon3(ma, u, F), eval_mon3(mb, v2, F)), v012)
            betas[t][1][col] = F.mul(val0, g0)
            betas[t][0][col] = F.mul(val0, g1)
            col += 1
            betas[t][1][col] = F.mul(val1, g2)
            betas[t][0][col] = F.mul(val1, g3)
            col += 1

    gammas = solve_gammas_exact(m, alphas, betas, F)
    assert gammas is not None, f"Brent solve failed for AltS({a_deg},{b_deg}) with r={r}"
    return m, alphas, betas, gammas


def build_alts2_full(F, r_om, r_y, seed=42):
    """Full degree-2 alternating-phi S_2(even) retaining b=2 monomials (m=69)."""
    assert F.char2
    rng = random.Random(seed)
    mon_b0 = [(ma, (0, 0, 0)) for ma in gen_monoms_3(2)]
    mon_b1 = [(ma, mb) for ma in gen_monoms_3(1) for mb in gen_monoms_3(1)]
    mon_b2 = [((0, 0, 0), mb) for mb in gen_monoms_3(2)]
    mon_g = [(ma, (0, 0, 0)) for ma in gen_monoms_3(1)]

    m = 3 * (len(mon_b0) + len(mon_b1) + len(mon_b2)) + 2 * len(mon_g)  # 69
    r = r_om + r_y
    alphas = []
    betas = [[[0] * m for _ in range(2)] for _ in range(r)]

    for t in range(r_om):
        while True:
            al = [[F.rand_nz(rng) for _ in range(2)] for _ in range(3)]
            if dg.mat_rank(al, 2, F) == 2:
                break
        alphas.append(al)
        x = [F.mul(al[i][0], al[i][0]) for i in range(3)]
        y = [F.mul(al[i][1], al[i][1]) for i in range(3)]
        gt = F.rand_nz(rng)
        col = 0
        for grp in (mon_b0, mon_b1, mon_b2):
            for ma, mb in grp:
                val = F.mul(gt, F.mul(eval_mon3(ma, x, F), eval_mon3(mb, y, F)))
                for rr in range(3):
                    betas[t][1][col] = F.mul(val, al[rr][0])
                    betas[t][0][col] = F.mul(val, al[rr][1])
                    col += 1
        A012 = poly_mul_gen(poly_mul_gen(al[0], al[1], F), al[2], F)
        for ma, mb in mon_g:
            val = F.mul(gt, eval_mon3(ma, x, F))
            betas[t][1][col] = F.mul(val, A012[0])
            betas[t][0][col] = F.mul(val, A012[1])
            col += 1
            betas[t][1][col] = F.mul(val, A012[2])
            betas[t][0][col] = F.mul(val, A012[3])
            col += 1

    for t in range(r_om, r):
        v = [F.rand_nz(rng) for _ in range(3)]
        w = [F.rand_nz(rng) for _ in range(2)]
        al = [[F.mul(v[i], w[l]) for l in range(2)] for i in range(3)]
        alphas.append(al)
        v2 = [F.mul(v[i], v[i]) for i in range(3)]
        u = [F.rand_nz(rng) for _ in range(3)]
        g0, g1, g2, g3, g4, g5 = [F.rand_nz(rng) for _ in range(6)]
        col = 0
        for ma, _ in mon_b0:
            val = eval_mon3(ma, v2, F)
            for rr in range(3):
                vr = F.mul(val, v[rr])
                betas[t][1][col] = F.mul(vr, g0)
                betas[t][0][col] = F.mul(vr, g1)
                col += 1
        for ma, mb in mon_b1:
            val = F.mul(eval_mon3(ma, u, F), eval_mon3(mb, v2, F))
            for rr in range(3):
                vr = F.mul(val, v[rr])
                betas[t][1][col] = F.mul(vr, g2)
                betas[t][0][col] = F.mul(vr, g3)
                col += 1
        for _, mb in mon_b2:
            val = eval_mon3(mb, u, F)
            for rr in range(3):
                vr = F.mul(val, v[rr])
                betas[t][1][col] = F.mul(vr, g4)
                betas[t][0][col] = F.mul(vr, g5)
                col += 1
        v012 = F.mul(F.mul(v[0], v[1]), v[2])
        for ma, _ in mon_g:
            val0 = F.mul(eval_mon3(ma, v2, F), v012)
            val1 = F.mul(eval_mon3(ma, u, F), v012)
            betas[t][1][col] = F.mul(val0, g0)
            betas[t][0][col] = F.mul(val0, g1)
            col += 1
            betas[t][1][col] = F.mul(val1, g2)
            betas[t][0][col] = F.mul(val1, g3)
            col += 1

    gammas = solve_gammas_exact(m, alphas, betas, F)
    assert gammas is not None
    return m, alphas, betas, gammas


# =============================================================================
# Construction 3: Odd-Characteristic Critical-Regime Controls
# =============================================================================

def build_even_deg2_sym(F, r_om=80, r_y=80, seed=42):
    """Degree-2 symmetric-pair module (m=12) working in both char 2 and odd char."""
    rng = random.Random(seed)
    pairs = [(i, k) for i in range(3) for k in range(i, 3)]
    m = 2 * len(pairs)
    r = r_om + r_y
    alphas = []
    betas = [[[F.zero] * m for _ in range(2)] for _ in range(r)]
    for t in range(r_om):
        while True:
            al = [[F.rand_nz(rng) for _ in range(2)] for _ in range(3)]
            if dg.mat_rank(al, 2, F) == 2:
                break
        alphas.append(al)
        gt = F.rand_nz(rng)
        col = 0
        for i, k in pairs:
            for l in range(2):
                betas[t][1][col] = F.mul(gt, F.mul(al[i][0], al[k][l]))
                betas[t][0][col] = F.neg(F.mul(gt, F.mul(al[i][1], al[k][l])))
                col += 1
    for t in range(r_om, r):
        v = [F.rand_nz(rng) for _ in range(3)]
        w = [F.rand_nz(rng) for _ in range(2)]
        al = [[F.mul(v[i], w[l]) for l in range(2)] for i in range(3)]
        alphas.append(al)
        g0, g1, g2 = F.rand_nz(rng), F.rand_nz(rng), F.rand_nz(rng)
        col = 0
        for i, k in pairs:
            vivk = F.mul(v[i], v[k])
            hik = F.rand_nz(rng)
            betas[t][1][col] = F.mul(vivk, g0)
            betas[t][0][col] = F.mul(vivk, hik)
            col += 1
            betas[t][1][col] = F.mul(vivk, F.add(g1, hik))
            betas[t][0][col] = F.neg(F.mul(vivk, g2))
            col += 1
    gammas = solve_gammas_exact(m, alphas, betas, F)
    assert gammas is not None
    return m, alphas, betas, gammas


def build_odd_quad_s1(F, r_om=150, r_y=150, seed=42):
    """Odd-char critical-regime algorithm (m=29, r=300): B=3, N=9, s=3, K_2=3, delta_T=0."""
    assert not F.char2
    rng = random.Random(seed)
    m = 29
    r = r_om + r_y
    inv2 = F.inv(F.elem(2))
    alphas = []
    betas = [[[F.zero] * m for _ in range(2)] for _ in range(r)]

    for t in range(r_om):
        while True:
            al = [[F.rand_nz(rng) for _ in range(2)] for _ in range(3)]
            if dg.mat_rank(al, 2, F) == 2:
                break
        alphas.append(al)
        gt = F.rand_nz(rng)
        col = 0
        for i in range(3):
            vals = [F.mul(al[i][0], al[i][0]), F.mul(al[i][0], al[i][1]), F.mul(al[i][1], al[i][1])]
            for kind in range(3):
                val = F.mul(gt, vals[kind])
                for rr in range(3):
                    betas[t][1][col] = F.mul(val, al[rr][0])
                    betas[t][0][col] = F.neg(F.mul(val, al[rr][1]))
                    col += 1
        A012 = poly_mul_gen(poly_mul_gen(al[0], al[1], F), al[2], F)
        betas[t][1][col] = F.mul(gt, A012[0])
        betas[t][0][col] = F.neg(F.mul(gt, A012[1]))
        col += 1
        betas[t][1][col] = F.mul(gt, A012[2])
        betas[t][0][col] = F.neg(F.mul(gt, A012[3]))
        col += 1

    for t in range(r_om, r):
        v = [F.rand_nz(rng) for _ in range(3)]
        w = [F.rand_nz(rng) for _ in range(2)]
        al = [[F.mul(v[i], w[l]) for l in range(2)] for i in range(3)]
        alphas.append(al)
        g0, g1, g2, g3 = [F.rand_nz(rng) for _ in range(4)]
        col = 0
        for i in range(3):
            v2i = F.mul(v[i], v[i])
            h1, h2 = F.rand_nz(rng), F.rand_nz(rng)
            q_k = [g0, F.mul(inv2, F.add(g1, h1)), F.add(g2, h2)]
            p_k = [h1, F.mul(inv2, h2), F.neg(g3)]
            for kind in range(3):
                for rr in range(3):
                    sc = F.mul(v2i, v[rr])
                    betas[t][1][col] = F.mul(sc, q_k[kind])
                    betas[t][0][col] = F.mul(sc, p_k[kind])
                    col += 1
        v012 = F.mul(F.mul(v[0], v[1]), v[2])
        betas[t][1][col] = F.mul(v012, g0)
        betas[t][0][col] = F.neg(F.mul(v012, g1))
        col += 1
        betas[t][1][col] = F.mul(v012, g2)
        betas[t][0][col] = F.neg(F.mul(v012, g3))
        col += 1

    gammas = solve_gammas_exact(m, alphas, betas, F)
    assert gammas is not None
    return m, alphas, betas, gammas


# =============================================================================
# Runner with 2-Seed Frame Stability Check
# =============================================================================

def run_case(label, alg, F, repro_tag, summary_list, check_second_seed=True):
    t1 = time.time()
    res = dg.analyze_diagonalkern(*alg, F, seed=7, check_brent=True, check_fe_poly=True)
    if check_second_seed:
        res2 = dg.analyze_diagonalkern(*alg, F, seed=29, check_brent=False, check_fe_poly=False)
        for key in ("n", "s", "v", "B", "N", "t", "t_E", "h*", "g", "d", "e", "nu",
                    "dim_K2", "delta_T", "delta_T_koszul", "delta_T_diag",
                    "delta_B_W", "delta_B_H", "delta_B_psi"):
            assert res[key] == res2[key], f"Frame-seed mismatch on {label} key={key}: {res[key]} vs {res2[key]}"
    dt = time.time() - t1
    print(f"{dg.format_diag_line(label, res)} | {repro_tag} ({dt:.1f}s)", flush=True)
    if res["delta_T"] > 0 or res["dim_K2"] > 0:
        print(f"    detail: g={res['g']} d={res['d']}(Om={res['d_Om']},Y={res['d_Y']}) e={res['e']} "
              f"qY={res['q_Y']} EE_Om={res['EE_Om']} null_W_alt={res['null_W_alt']} "
              f"kerD={res['dim_ker_D']} koszG={res['koszul_in_kerG']} "
              f"e0z={res['diag_e0_zero']} e1z={res['diag_e1_zero']} e2z={res['diag_e2_zero']} "
              f"k35a={res['k35a_ok']} ratio(dT/N={res['delta_T']/res['N'] if res['N'] else 0:.3f}, "
              f"dT/(2v+h*)={res['delta_T']/(2*res['v']+res['h*']) if (2*res['v']+res['h*']) else 0:.3f})",
              flush=True)
    summary_list.append((label, res, repro_tag))
    return res


def main():
    signal.alarm(1700)
    t0 = time.time()
    F212 = dg.FastGF2Ext(12, 0x1053)
    F216 = dg.FastGF2Ext(16, 0x1002D)
    Fp = dg.FastPrimeField(10007)
    summary = []

    print("=" * 190)
    print("COMPUTE BLOCK 2 / PART 1: ODD-DEGREE HOMOGENEOUS POLYNOMIAL MODULES PolyD(D)")
    print("=" * 190, flush=True)

    for F in (F212, F216):
        run_case("PolyD1(20+20)", build_poly_module(1, F, 20, 20, seed=42),
                 F, f"block2:PolyD1:20+20:s42:{F.name}", summary)

    for F in (F212, F216, Fp):
        run_case("PolyD3(100+100)", build_poly_module(3, F, 100, 100, seed=42),
                 F, f"block2:PolyD3:100+100:s42:{F.name}", summary)

    # Near-minimal Brent rank for PolyD3 (rank(M_AB) = 156; check r_om=80, r_y=80 => r=160)
    run_case("PolyD3(80+80) min-r", build_poly_module(3, F212, 80, 80, seed=42),
             F212, "block2:PolyD3:80+80:s42:F_{2^12}", summary)

    # Degree 5: genuine rank-3 diagonal triples!
    run_case("PolyD5(240+240)", build_poly_module(5, F212, 240, 240, seed=42),
             F212, "block2:PolyD5:240+240:s42:F_{2^12}", summary)

    print("\n" + "=" * 190)
    print("COMPUTE BLOCK 2 / PART 2: ALTERNATING-PHI BI-DEGREE FAMILY AltS(a, b) IN CHAR 2")
    print("=" * 190, flush=True)

    for F in (F212, F216):
        run_case("AltS(0,0)", build_alts_bideg(0, 0, F, 100, 100, seed=42),
                 F, f"block2:AltS(0,0):100+100:s42:{F.name}", summary)

    for F in (F212, F216):
        run_case("AltS(1,0)", build_alts_bideg(1, 0, F, 210, 210, seed=42),
                 F, f"block2:AltS(1,0):210+210:s42:{F.name}", summary)

    run_case("AltS_2(even) full", build_alts2_full(F212, 280, 280, seed=42),
             F212, "block2:AltS2full:280+280:s42:F_{2^12}", summary)

    print("\n" + "=" * 190)
    print("COMPUTE BLOCK 2 / PART 3: DIRECT SUMS & COUPLINGS WITH PolyD3 IN CHAR 2")
    print("=" * 190, flush=True)

    p3 = build_poly_module(3, F212, 100, 100, seed=42)
    hk = core.build_hk_323(F212)
    om4 = b1.build_4om_plus_ycols(2, F212, seed=2026)
    run_case("PolyD3 + HK", core.direct_sum_algs(p3, hk, F212),
             F212, "block2:PolyD3+HK:F_{2^12}", summary)
    run_case("PolyD3 + 4Om+2Y", core.direct_sum_algs(p3, om4, F212),
             F212, "block2:PolyD3+4Om2Y:F_{2^12}", summary)
    p3_b = build_poly_module(3, F212, 100, 100, seed=99)
    run_case("PolyD3 + PolyD3 (2x)", core.direct_sum_algs(p3, p3_b, F212),
             F212, "block2:2xPolyD3:s42+s99:F_{2^12}", summary)

    print("\n" + "=" * 190)
    print("COMPUTE BLOCK 2 / PART 4: ODD-CHARACTERISTIC CRITICAL-REGIME CONTROLS (F_10007)")
    print("=" * 190, flush=True)

    for F in (F212, Fp):
        run_case("EvenDeg2_Sym", build_even_deg2_sym(F, 80, 80, seed=42),
                 F, f"block2:EvenDeg2:80+80:s42:{F.name}", summary)

    run_case("OddQuadS1 (crit ctrl)", build_odd_quad_s1(Fp, 150, 150, seed=42),
             Fp, "block2:OddQuadS1:150+150:s42:F_10007", summary)

    print("\n" + "=" * 190)
    viols = [x for x in summary if not (x[1]["ok_2v"] and x[1]["ok_hv"] and x[1]["ok_N"]
                                        and x[1]["ok_d"] and x[1]["ok_2vh"])]
    ctrl_bad = [x for x in summary if not (x[1]["ok_DIM"] and x[1]["ok_Q19"] and x[1]["ok_coupling"]
                                           and x[1]["ok_K2_bound"] and x[1]["ok_known"]
                                           and x[1]["ok_B_bounds"] and x[1]["ok_char2_split"]
                                           and x[1]["ok_odd_zero"])]
    crit = [(lbl, r["field"], r["B"], r["N"], r["s"], r["dim_K2"], r["delta_T"], r["delta_B_H"])
            for lbl, r, _ in summary if r["B"] > 0 and r["N"] >= 2 and r["dim_K2"] > 0]
    print(f"BLOCK 2 SUMMARY: total={len(summary)}, ineq_viols={len(viols)}, ctrl_bad={len(ctrl_bad)}, "
          f"elapsed={time.time() - t0:.2f}s")
    print(f"  Critical-regime (B>0, N>=2, K2>0) cases: {len(crit)}")
    for item in crit:
        print(f"    {item}")


if __name__ == "__main__":
    main()
