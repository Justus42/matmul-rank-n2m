#!/usr/bin/env python3
"""
Compute Block 4:
  Part A: Pure V_0-Internal Flip & Plus-Step Search in <2, 2, m> Embedded into <3, 2, m>
          Over F_5 (-> F_{5^4}), F_7 (-> F_{7^4}), and F_4 (-> F_{2^12}).
          Keeping all r_0 summands strictly inside the fixed Grad-0 plane V_0 = span(e_1, e_2)
          enables dense mixing of Omega- and Y-fibers on V_0 to search specifically for:
            (i)   3 simple Omega-fibers + >= 5 Y-fibers in d = d_Om = 1, g = d_Y = 0,
            (ii)  b_B >= 5 distinct Omega-fibers in the exceptional block B,
            (iii) supp_L_rank_AT >= 5 (up to 7) in d = d_Om = 1, g = d_Y = 0,
            (iv)  coupling any standout V_0-block with HK(3,2,3) in Char 2 (dim H_lam >= 1).
  Part B: Exact IT14 Boundary Verification: Local & Global (3 simple Omega + s_Y simple Y)
          Constructions for s_Y in {4, 5, 6} Across F_5, F_7, F_10007, F_{10^9+7}, F_{2^12}.

Pure Python 3 stdlib (`python3 -I -B`).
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
flips_mod = importlib.import_module("antigravity-kurzverfahren-flips")
diag = importlib.import_module("antigravity-ausnahmegerade-diag")
block1 = importlib.import_module("antigravity-ausnahmegerade-block1-handbau")
block2 = importlib.import_module("antigravity-ausnahmegerade-block2-char2")


# =============================================================================
# 1. Pure <2, 2, m> Primitives (All Summands Stay Strictly Inside V_0)
# =============================================================================

def verify_brent_22m(m, alphas2, betas, gammas2, F):
    """Exact Brent verification for <2, 2, m>: alpha is 2x2, beta is 2xm, gamma is 2xm."""
    r = len(alphas2)
    for i in range(2):
        for l1 in range(2):
            for l2 in range(2):
                for j1 in range(m):
                    for i2 in range(2):
                        for j2 in range(m):
                            acc = F.zero
                            for t in range(r):
                                a = alphas2[t][i][l1]
                                if F.is_zero(a):
                                    continue
                                b = betas[t][l2][j1]
                                if F.is_zero(b):
                                    continue
                                g = gammas2[t][i2][j2]
                                if F.is_zero(g):
                                    continue
                                acc = F.add(acc, F.mul(F.mul(a, b), g))
                            want = F.one if (i == i2 and l1 == l2 and j1 == j2) else F.zero
                            if acc != want:
                                return False, f"mismatch at ({i},{l1},{l2},{j1},{i2},{j2})"
    return True, "OK"


def embed_22m_to_32m(m, alphas2, betas, gammas2, F):
    """Embed a <2, 2, m> algorithm into rows 0, 1 of <3, 2, m> and add 2m row-2 schoolbook summands."""
    z = F.zero
    al3 = [[a[0][:], a[1][:], [z, z]] for a in alphas2]
    be3 = [[row[:] for row in b] for b in betas]
    ga3 = [[g[0][:], g[1][:], [z] * m] for g in gammas2]
    return block1.add_row2_sb(m, al3, be3, ga3, F)


def strassen_222(F):
    """Standard Strassen <2, 2, 2> (rank 7, 1 Omega + 6 Y in V_0) over any field F."""
    o, z, mo = F.one, F.zero, F.neg(F.one)
    al = [
        [[o, z], [z, o]],
        [[z, z], [o, o]],
        [[o, z], [z, z]],
        [[z, z], [z, o]],
        [[o, o], [z, z]],
        [[mo, z], [o, z]],
        [[z, o], [z, mo]],
    ]
    be = [
        [[o, z], [z, o]],
        [[o, z], [z, z]],
        [[z, o], [z, mo]],
        [[mo, z], [o, z]],
        [[z, z], [z, o]],
        [[o, o], [z, z]],
        [[z, z], [o, o]],
    ]
    ga = [
        [[o, z], [z, o]],
        [[z, z], [o, mo]],
        [[z, o], [z, o]],
        [[o, z], [o, z]],
        [[mo, o], [z, z]],
        [[z, z], [z, o]],
        [[o, z], [z, z]],
    ]
    return 2, al, be, ga


def naive_22m(m, F):
    """Schoolbook <2, 2, m> (rank 4m, all Y-summands in V_0)."""
    o, z = F.one, F.zero
    al, be, ga = [], [], []
    for i in range(2):
        for l in range(2):
            for j in range(m):
                al.append([[o if (ii == i and ll == l) else z for ll in range(2)] for ii in range(2)])
                be.append([[o if (ll == l and jj == j) else z for jj in range(m)] for ll in range(2)])
                ga.append([[o if (ii == i and jj == j) else z for jj in range(m)] for ii in range(2)])
    return m, al, be, ga


def direct_sum_22m(alg1, alg2, F):
    m1, a1, b1, g1 = alg1
    m2, a2, b2, g2 = alg2
    z = F.zero
    m = m1 + m2
    al = [[r[:] for r in a] for a in a1] + [[r[:] for r in a] for a in a2]
    be = [[r[:] + [z] * m2 for r in b] for b in b1] + [[[z] * m1 + r[:] for r in b] for b in b2]
    ga = [[r[:] + [z] * m2 for r in g] for g in g1] + [[[z] * m1 + r[:] for r in g] for g in g2]
    return m, al, be, ga


def make_4om_221(F, rng):
    """Extract the pure <2, 2, 1> 4-Omega block (rank 4, all 4 alphas rank-2 and distinct)."""
    _, al3, be3, ga3 = block1.make_221_with_al0(None, 4, F, rng)
    al2 = [[a[0][:], a[1][:]] for a in al3]
    ga2 = [[g[0][:], g[1][:]] for g in ga3]
    return 1, al2, be3, ga2


def v0_stats_22m(alphas2, F):
    """Exact counts (b_om, n_om, b_y, n_y, raw_span) for a <2, 2, m> algorithm."""
    om_keys = set()
    y_keys = set()
    n_om = 0
    n_y = 0
    vecs = []
    for a in alphas2:
        det = F.sub(F.mul(a[0][0], a[1][1]), F.mul(a[0][1], a[1][0]))
        v = [a[0][0], a[0][1], a[1][0], a[1][1]]
        vecs.append(v)
        if not F.is_zero(det):
            n_om += 1
            fnz = next(x for x in v if not F.is_zero(x))
            inv = F.inv(fnz)
            om_keys.add(tuple(F.key(F.mul(x, inv)) for x in v))
        else:
            n_y += 1
            c0 = (a[0][0], a[1][0])
            c1 = (a[0][1], a[1][1])
            col = c0 if (not F.is_zero(c0[0]) or not F.is_zero(c0[1])) else c1
            fnz = col[0] if not F.is_zero(col[0]) else col[1]
            inv = F.inv(fnz)
            y_keys.add((F.key(F.mul(col[0], inv)), F.key(F.mul(col[1], inv))))
    sp = core.mat_rank(vecs, 4, F) if vecs else 0
    return len(om_keys), n_om, len(y_keys), n_y, sp


def try_reduce_22m(m, al, be, ga, F):
    """Reduce zero summands and proportional factor-pairs inside <2, 2, m>."""
    al = [[r[:] for r in a] for a in al]
    be = [[r[:] for r in b] for b in be]
    ga = [[r[:] for r in g] for g in ga]
    while True:
        r = len(al)
        keep = [
            t for t in range(r)
            if not (block2.vec_is_zero_F(block2.flatten_mat(al[t]), F)
                    or block2.vec_is_zero_F(block2.flatten_mat(be[t]), F)
                    or block2.vec_is_zero_F(block2.flatten_mat(ga[t]), F))
        ]
        if len(keep) < r:
            al = [al[t] for t in keep]
            be = [be[t] for t in keep]
            ga = [ga[t] for t in keep]
            continue
        merged = False
        for mode in range(3):
            for t1 in range(r):
                for t2 in range(t1 + 1, r):
                    if mode == 0:
                        ca = block2.vec_proportional_F(block2.flatten_mat(al[t1]), block2.flatten_mat(al[t2]), F)
                        cb = block2.vec_proportional_F(block2.flatten_mat(be[t1]), block2.flatten_mat(be[t2]), F)
                        if ca is not None and cb is not None:
                            scale = F.mul(ca, cb)
                            for i in range(2):
                                for j in range(m):
                                    ga[t2][i][j] = F.add(ga[t2][i][j], F.mul(scale, ga[t1][i][j]))
                            al.pop(t1); be.pop(t1); ga.pop(t1)
                            merged = True
                            break
                    elif mode == 1:
                        ca = block2.vec_proportional_F(block2.flatten_mat(al[t1]), block2.flatten_mat(al[t2]), F)
                        cg = block2.vec_proportional_F(block2.flatten_mat(ga[t1]), block2.flatten_mat(ga[t2]), F)
                        if ca is not None and cg is not None:
                            scale = F.mul(ca, cg)
                            for i in range(2):
                                for j in range(m):
                                    be[t2][i][j] = F.add(be[t2][i][j], F.mul(scale, be[t1][i][j]))
                            al.pop(t1); be.pop(t1); ga.pop(t1)
                            merged = True
                            break
                    else:
                        cb = block2.vec_proportional_F(block2.flatten_mat(be[t1]), block2.flatten_mat(be[t2]), F)
                        cg = block2.vec_proportional_F(block2.flatten_mat(ga[t1]), block2.flatten_mat(ga[t2]), F)
                        if cb is not None and cg is not None:
                            scale = F.mul(cb, cg)
                            for i in range(2):
                                for j in range(2):
                                    al[t2][i][j] = F.add(al[t2][i][j], F.mul(scale, al[t1][i][j]))
                            al.pop(t1); be.pop(t1); ga.pop(t1)
                            merged = True
                            break
                if merged:
                    break
            if merged:
                break
        if not merged:
            break
    return al, be, ga


def plus_step_22m(al, be, ga, F, rng):
    """Exact rank-increasing plus-step inside <2, 2, m> (keeps all summands in V_0)."""
    r = len(al)
    if r < 2:
        return None
    t1, t2 = rng.sample(range(r), 2)
    c = F.rand_nz(rng) if hasattr(F, "rand_nz") else F.elem(rng.randrange(1, F.char))
    al2 = [[row[:] for row in a] for a in al]
    be2 = [[row[:] for row in b] for b in be]
    ga2 = [[row[:] for row in g] for g in ga]
    kind = rng.randrange(3)
    if kind == 0:
        a_new = [[F.add(al2[t1][i][j], F.mul(c, al2[t2][i][j])) for j in range(2)] for i in range(2)]
        if block2.vec_is_zero_F(block2.flatten_mat(a_new), F):
            return None
        b_new = [[be2[t1][i][j] for j in range(len(be2[t1][i]))] for i in range(2)]
        g_new = [[ga2[t1][i][j] for j in range(len(ga2[t1][i]))] for i in range(2)]
        al2[t1] = [[F.neg(F.mul(c, al2[t2][i][j])) for j in range(2)] for i in range(2)]
        al2.append(a_new); be2.append(b_new); ga2.append(g_new)
    elif kind == 1:
        m = len(be2[t1][0])
        b_new = [[F.add(be2[t1][i][j], F.mul(c, be2[t2][i][j])) for j in range(m)] for i in range(2)]
        if block2.vec_is_zero_F(block2.flatten_mat(b_new), F):
            return None
        a_new = [[al2[t1][i][j] for j in range(2)] for i in range(2)]
        g_new = [[ga2[t1][i][j] for j in range(m)] for i in range(2)]
        be2[t1] = [[F.neg(F.mul(c, be2[t2][i][j])) for j in range(m)] for i in range(2)]
        al2.append(a_new); be2.append(b_new); ga2.append(g_new)
    else:
        m = len(ga2[t1][0])
        g_new = [[F.add(ga2[t1][i][j], F.mul(c, ga2[t2][i][j])) for j in range(m)] for i in range(2)]
        if block2.vec_is_zero_F(block2.flatten_mat(g_new), F):
            return None
        a_new = [[al2[t1][i][j] for j in range(2)] for i in range(2)]
        b_new = [[be2[t1][i][j] for j in range(m)] for i in range(2)]
        ga2[t1] = [[F.neg(F.mul(c, ga2[t2][i][j])) for j in range(m)] for i in range(2)]
        al2.append(a_new); be2.append(b_new); ga2.append(g_new)
    return al2, be2, ga2


def score_22m(alphas2, F, mode):
    b_om, n_om, b_y, n_y, sp = v0_stats_22m(alphas2, F)
    if mode == "3om_many_y":
        # Aim specifically for exactly 3 simple Omega-fibers + many Y-fibers
        om_pen = -abs(b_om - 3) * 10 - abs(n_om - 3) * 6
        return (sp == 4, om_pen + 4 * b_y + n_y, b_y)
    elif mode == "many_om":
        # Aim for >= 5 distinct Omega-fibers (or high b_om + b_y)
        return (sp == 4, 6 * b_om + 2 * b_y + n_om, b_om)
    else:
        # Balanced long line
        return (sp == 4, 4 * b_om + 4 * b_y, b_om)


def run_v0_internal_campaign(fname, F_base, F_ext, seed, n_restarts=16, n_steps=80):
    rng = random.Random(seed)
    print(f"\n--- Part A: Pure V_0-Internal <2, 2, m> Campaign over {fname} (analyzed in {F_ext.name}, seed={seed}) ---", flush=True)

    # Build pure <2, 2, m> seeds
    s_st = strassen_222(F_base)
    s_4om = make_4om_221(F_base, random.Random(seed + 1))
    s_4om_st = direct_sum_22m(s_4om, s_st, F_base)
    s_2st = direct_sum_22m(s_st, s_st, F_base)
    s_4om_2st = direct_sum_22m(s_4om, s_2st, F_base)
    s_naive2 = naive_22m(2, F_base)
    s_naive3 = naive_22m(3, F_base)

    # Couple 4Om + St via an alpha-flip on I_2 right away so flips immediately exist across blocks
    al0_I2 = [[F_base.one, F_base.zero], [F_base.zero, F_base.one]]
    _, a4_3, b4_3, g4_3 = block1.make_221_with_al0(al0_I2, 4, F_base, random.Random(seed + 2))
    s_4om_I2 = (1, [[a[0][:], a[1][:]] for a in a4_3], b4_3, [[g[0][:], g[1][:]] for g in g4_3])
    s_4om_st_coup = direct_sum_22m(s_4om_I2, s_st, F_base)
    # Apply 1 exact alpha-flip coupling 4Om_I2 and St(2,2,2)
    fl_init = [f for f in block2.find_flips_F(s_4om_st_coup[1], s_4om_st_coup[2], s_4om_st_coup[3], F_base)
               if f[0] == "alpha" and f[1] < 4 and f[2] >= 4]
    if fl_init:
        kind, t1, t2, ratio = fl_init[0]
        al_c, be_c, ga_c = block2.apply_flip_F(s_4om_st_coup[1], s_4om_st_coup[2], s_4om_st_coup[3], kind, t1, t2, ratio, F_base.one, F_base, 0)
        s_4om_st_coup = (3, al_c, be_c, ga_c)

    seeds = [
        ("St2+plus(m2,r0=8)", s_st, True, 8, "many_om"),
        ("Naive2(m2,r0=8)", s_naive2, False, 8, "many_om"),
        ("4Om+St(m3,r0=11)", s_4om_st_coup, False, 12, "many_om"),
        ("4Om+St_3Y(m3,r0=11)", s_4om_st_coup, False, 12, "3om_many_y"),
        ("Naive3(m3,r0=12)", s_naive3, False, 12, "3om_many_y"),
        ("2St+plus(m4,r0=15)", s_2st, True, 16, "3om_many_y"),
        ("4Om+2St(m5,r0=18)", s_4om_2st, False, 19, "many_om"),
    ]

    catalog = {}
    standouts = []
    tot_screened = 0
    tot_analyzed = 0
    tot_prof = 0
    tot_at7 = 0
    tot_3om5y = 0
    tot_ge5om = 0
    tot_lat_ge5 = 0
    tot_tlam = 0

    for sname, seed_alg, init_plus, max_r0, mode in seeds:
        m, al_s, be_s, ga_s = seed_alg
        loc_prof = 0
        loc_at7 = 0
        loc_max_bB = 0
        loc_max_AT = 0
        loc_max_LAT = 0
        loc_3om5y = 0

        for restart in range(n_restarts):
            al = [[r[:] for r in a] for a in al_s]
            be = [[r[:] for r in b] for b in be_s]
            ga = [[r[:] for r in g] for g in ga_s]

            if init_plus:
                res_p = plus_step_22m(al, be, ga, F_base, rng)
                if res_p is not None:
                    al, be, ga = res_p

            for step in range(n_steps):
                fl = block2.find_flips_F(al, be, ga, F_base)
                if not fl or (len(al) < max_r0 and rng.random() < 0.08):
                    res_p = plus_step_22m(al, be, ga, F_base, rng)
                    if res_p is not None:
                        al, be, ga = res_p
                        fl = block2.find_flips_F(al, be, ga, F_base)
                    if not fl:
                        break

                if rng.random() < 0.65:
                    sample_fl = rng.sample(fl, min(8, len(fl)))
                    best_cand = None
                    best_sc = None
                    for kind, t1, t2, ratio in sample_fl:
                        c = F_base.rand_nz(rng) if hasattr(F_base, "rand_nz") else F_base.elem(rng.randrange(1, F_base.char))
                        wo = rng.randrange(2)
                        al2, be2, ga2 = block2.apply_flip_F(al, be, ga, kind, t1, t2, ratio, c, F_base, wo)
                        sc = score_22m(al2, F_base, mode)
                        if best_sc is None or sc > best_sc:
                            best_sc = sc
                            best_cand = (al2, be2, ga2)
                    al, be, ga = best_cand
                else:
                    kind, t1, t2, ratio = rng.choice(fl)
                    c = F_base.rand_nz(rng) if hasattr(F_base, "rand_nz") else F_base.elem(rng.randrange(1, F_base.char))
                    al, be, ga = block2.apply_flip_F(al, be, ga, kind, t1, t2, ratio, c, F_base, rng.randrange(2))

                al, be, ga = try_reduce_22m(m, al, be, ga, F_base)
                if len(al) > max_r0:
                    break

                if step % 6 == 5 or step == n_steps - 1:
                    tot_screened += 1
                    b_om, n_om, b_y, n_y, sp = v0_stats_22m(al, F_base)
                    # Pre-filter: IT7 raw span == 4 and >= 3 Omega fibers and total >= 7 distinct fibers on V_0
                    if sp < 4 or b_om < 3 or (b_om + b_y < 7):
                        continue
                    if len(al) > 4 * m:
                        # r = len(al) + 2m > 6m => g > 0 impossible to have g = 0
                        continue
                    tot_analyzed += 1
                    alg3 = embed_22m_to_32m(m, al, be, ga, F_base)
                    alg_e = alg3 if F_base is F_ext else core.lift_alg(*alg3, F_ext)
                    try:
                        d = diag.analyze_exceptional_line(
                            *alg_e, F_ext,
                            random.Random(70000 + restart * 100 + step),
                            check_brent_flag=False, check_second_dir=False
                        )
                    except AssertionError:
                        continue

                    cr = d["core"]
                    if cr["g"] == 0 and cr["d"] == 1 and cr["d_Om"] == 1 and cr["d_Y"] == 0:
                        tot_prof += 1
                        loc_prof += 1
                        el = d["exc_line"]
                        bl = d["best_grad0_line"]
                        eb = d["exc_blocks"][0] if d["exc_blocks"] else None
                        bB = eb["b_B"] if eb else 0
                        szB = eb["size_B"] if eb else 0
                        bY = el["b_y"] if el else (bl["b_y"] if bl else 0)
                        at_rk = el["rank_AT"] if el else (bl["rank_AT"] if bl else 0)
                        lat_rk = el["dual"]["supp_L_rank_AT"] if el else 0
                        it14 = el["coupling_sum"] if el else None

                        if bB > loc_max_bB:
                            loc_max_bB = bB
                        if el is not None and el["rank_AT"] > loc_max_AT:
                            loc_max_AT = el["rank_AT"]
                        if lat_rk > loc_max_LAT:
                            loc_max_LAT = lat_rk
                        if el is not None and el["rank_AT"] == 7:
                            tot_at7 += 1
                            loc_at7 += 1
                        if el is not None and bB == 3 and szB == 3 and bY >= 5:
                            tot_3om5y += 1
                            loc_3om5y += 1
                        if el is not None and bB >= 5:
                            tot_ge5om += 1
                        if lat_rk >= 5:
                            tot_lat_ge5 += 1
                        if cr["t_lam"] >= 1:
                            tot_tlam += 1

                        key = (
                            fname, m, len(al) + 2 * m,
                            eb["fp5_deg"] if (eb and eb["collinear"]) else -1,
                            bB, szB, bY, at_rk, lat_rk, it14, cr["dim_Hlam"], cr["t_lam"],
                        )
                        tag = f"block4A:{fname}:{sname}:seed={seed}:R={restart}:S={step}"
                        if key not in catalog:
                            ok, msg = verify_brent_22m(m, al, be, ga, F_base)
                            assert ok, f"22m Brent failed for {tag}: {msg}"
                            ok3, msg3 = core.verify_brent(*alg3, F_base)
                            assert ok3, f"32m Brent failed for {tag}: {msg3}"
                            # Verify second generic direction too for every new catalog entry
                            d_full = diag.analyze_exceptional_line(
                                *alg_e, F_ext,
                                random.Random(88000 + restart * 100 + step),
                                check_brent_flag=False, check_second_dir=True
                            )
                            catalog[key] = [1, tag, d_full]
                            if (el is not None and (bB >= 5 or lat_rk >= 5 or (bB == 3 and szB == 3 and bY >= 5))) or cr["t_lam"] >= 1:
                                print("  [STANDOUT!!] " + diag.format_diag_summary(tag, d_full), flush=True)
                                standouts.append((tag, (m, [[r[:] for r in a] for a in al], [[r[:] for r in b] for b in be], [[r[:] for r in g] for g in ga]), d_full))
                            elif el is not None and el["rank_AT"] == 7:
                                print("  [NEW AT=7]   " + diag.format_diag_summary(tag, d_full), flush=True)
                        else:
                            catalog[key][0] += 1

        print(
            f"  {sname:20s}: prof={loc_prof:3d}, exc_AT7={loc_at7:3d}, max_bB={loc_max_bB}, "
            f"max_exc_AT={loc_max_AT}, max_L_AT={loc_max_LAT}, 3Om+>=5Y={loc_3om5y}",
            flush=True,
        )

    print(
        f"  TOTAL {fname}: screened={tot_screened}, analyzed={tot_analyzed}, prof(d=dO=1,g=dY=0)={tot_prof}, "
        f"exc_AT7={tot_at7}, 3Om+>=5Y={tot_3om5y}, bB>=5={tot_ge5om}, L_AT>=5={tot_lat_ge5}, t_lam>=1={tot_tlam}",
        flush=True,
    )
    return catalog, standouts


def couple_22m_with_hk_char2(alg22m, F4, F212, rng):
    """Take a standout <2, 2, m1> block over F_4, embed into <3, 2, m1>, and couple with HK(3,2,3)
    (m_total = m1 + 3) via an alpha-flip on a shared Omega-fiber if possible (or direct sum)."""
    m1, al2, be2, ga2 = alg22m
    alg3_a = embed_22m_to_32m(m1, al2, be2, ga2, F4)
    # Build HK(3,2,3) over F_4
    hk = core.lift_alg(*core.hopcroft_kerr_323(core.PrimeField(2)), F4)
    # Find a rank-2 alpha in alg3_a (row 2 == 0) and a rank-2 alpha in hk (row 2 == 0) to align via GL_2
    # Simpler: align hk's first rank-2 V_0 alpha (if any) or apply GL_3 to hk so its first rank-2 alpha matches alg3_a's first Omega
    om_a = [t for t in range(len(al2)) if not F4.is_zero(F4.sub(F4.mul(al2[t][0][0], al2[t][1][1]), F4.mul(al2[t][0][1], al2[t][1][0])))]
    ds = core.direct_sum_algs(alg3_a, hk, F4)
    if om_a:
        # Align HK's first rank-2 alpha to alg3_a's first rank-2 alpha via left/right GL on HK
        t_a = om_a[0]
        target_al = alg3_a[1][t_a]  # 3x2, row 2 == 0, rank 2
        hk_om = [t for t in range(len(hk[1])) if core.mat_rank(hk[1][t], 2, F4) == 2]
        if hk_om:
            A_src = hk[1][hk_om[0]]
            # Find U in GL_3(F4) such that U * A_src == target_al (both 3x2 rank 2!)
            # Extend columns of A_src and target_al to bases of F4^3
            def extend_basis(M32):
                cols = [[M32[i][0] for i in range(3)], [M32[i][1] for i in range(3)]]
                for e in ([F4.one, F4.zero, F4.zero], [F4.zero, F4.one, F4.zero], [F4.zero, F4.zero, F4.one]):
                    mat = [[cols[0][i], cols[1][i], e[i]] for i in range(3)]
                    if core.mat_rank(mat, 3, F4) == 3:
                        return mat
                raise RuntimeError("basis extend failed")
            B_src = extend_basis(A_src)
            B_tgt = extend_basis(target_al)
            U = core.mat_mul(B_tgt, core.mat_inv(B_src, F4), F4)
            UiT = core.mat_transpose(core.mat_inv(U, F4))
            hk_rot = (
                hk[0],
                [core.mat_mul(U, a, F4) for a in hk[1]],
                hk[2],
                [core.mat_mul(UiT, g, F4) for g in hk[3]],
            )
            ds = core.direct_sum_algs(alg3_a, hk_rot, F4)
            # Apply 1 alpha-flip coupling t_a and len(alg3_a[1]) + hk_om[0]
            t_b = len(alg3_a[1]) + hk_om[0]
            al_c, be_c, ga_c = block2.apply_flip_F(ds[1], ds[2], ds[3], "alpha", t_a, t_b, F4.one, F4.one, F4, 0)
            ds = (ds[0], al_c, be_c, ga_c)
    ok, msg = core.verify_brent(*ds, F4)
    assert ok, f"Coupled HK Brent failed: {msg}"
    d = diag.analyze_exceptional_line(*ds, F212, random.Random(54321), check_brent_flag=False, check_second_dir=True)
    return ds, d


# =============================================================================
# 2. Part B: Exact IT14 Boundary Verification (s_Y = 4, 5, 6) & SPREAD_3Om5Y
# =============================================================================

def _build_3om_sy_core(s_Y, F, seed=42):
    """Exact IT10 core with 3 simple Omega-fibers + s_Y simple Y-fibers (N = 3 + s_Y)
    on V_0 with 3 outputs. Returns (alphas_B, al_Y, f_list, ns_list) where:
      - s_Y = 4 -> len(ns_list) = 0 (overdetermined: 20 cols, rank 20 -> 0 solutions!)
      - s_Y = 5 -> len(ns_list) = 2 (minimal IT14=5 case: 8 summands for 3 outputs!)
      - s_Y = 6 -> len(ns_list) = 4 (9 summands for 3 outputs, as in Block 1)."""
    rng = random.Random(seed)
    z, o = F.zero, F.one
    if F.char == 2:
        alphas_B = [
            [[o, F.elem(2)], [F.elem(4), o]],
            [[o, o], [o, F.elem(2)]],
            [[o, F.elem(4)], [F.elem(2), F.elem(5)]],
        ]
        ys = [(o, F.elem(s)) for s in range(s_Y)]
    else:
        p = F.char
        alphas_B = [
            [[o, F.elem(3)], [F.elem(2), F.elem(2)]],
            [[o, o], [o, F.elem(2)]],
            [[o, F.elem(2)], [F.elem(2), F.elem(5 if p > 5 else 3)]],
        ]
        if p == 5 and s_Y >= 6:
            ys = [(z, o)] + [(o, F.elem(s)) for s in range(5)]
        else:
            ys = [(o, F.elem(s)) for s in range(s_Y)]

    N = 3 + s_Y
    f_list = []
    for u, v in ys:
        eqs = [
            [F.add(F.mul(F.neg(v), alphas_B[t][0][0]), F.mul(u, alphas_B[t][1][0])) for t in range(3)],
            [F.add(F.mul(F.neg(v), alphas_B[t][0][1]), F.mul(u, alphas_B[t][1][1])) for t in range(3)],
        ]
        f_list.append(core.nullspace(eqs, 3, F)[0])

    want_dim = max(0, 2 * s_Y - 8)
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
                        for s in range(s_Y):
                            row[2 * (3 + s) + l2] = F.mul(f_list[s][t], al_Y[s][i][l1])
                        M.append(row)
                        RHS.append([o if (l1 == l2 and t == to and i == io) else z for to in range(3) for io in range(2)])
        aug = [M[r] + [F.neg(RHS[r][c]) for c in range(6)] for r in range(24)]
        ns = core.nullspace(aug, 2 * N + 6, F)
        if len(ns) == want_dim:
            rows_sp = [[a[0][0], a[0][1], a[1][0], a[1][1]] for a in alphas_B + al_Y]
            if core.mat_rank(rows_sp, 4, F) == 4:
                return alphas_B, al_Y, f_list, ns
    raise RuntimeError(f"Failed _build_3om_sy_core for s_Y={s_Y}")


def build_spread_3om_5y(F, n_strassen=3, seed=42):
    """Embed the 8-summand (3 simple Omega + 5 simple Y) Grad-0 IT10 block across
    m = 2*n_strassen + 2 columns, complemented by n_strassen Strassen blocks +
    1 rank-1 output + row-2 schoolbook:
      n_strassen=2 -> m=6, r=36 (g=0, d_Y=0, d_Om=4)
      n_strassen=3 -> m=8, r=47 (g=0, d_Y=0, d_Om=4, rho_J=1)."""
    rng = random.Random(seed + 1000)
    z, o = F.zero, F.one
    alphas_B, al_Y, f_list, ns2 = _build_3om_sy_core(5, F, seed=seed)
    N = 8
    m = 2 * n_strassen + 2

    extra_pair = None
    for _ in range(80):
        R = [[F.rand_nz(rng) for _ in range(m)] for _ in range(2)]
        ns_m = []
        for j in range(m):
            vec = [z] * (2 * N + 6)
            for a in range(2):
                c = R[a][j]
                for idx in range(2 * N + 6):
                    vec[idx] = F.add(vec[idx], F.mul(c, ns2[a][idx]))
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
    assert extra_pair is not None, "Failed to find non-singular completion for SPREAD_3Om5Y"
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

    return block1.add_row2_sb(m, al, be, ga, F)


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
    F4 = block2.GF4SubfieldIn2_12(F212)

    print("=" * 165)
    print("COMPUTE BLOCK 4 / PART A: PURE V_0-INTERNAL <2,2,m> FLIP/PLUS-STEP CAMPAIGN (F_5, F_7, F_4 -> F_{2^12})")
    print("=" * 165)

    cat_f5, st_f5 = run_v0_internal_campaign("F_5", F5, F5_4, seed=4501, n_restarts=18, n_steps=85)
    cat_f7, st_f7 = run_v0_internal_campaign("F_7", F7, F7_4, seed=4701, n_restarts=18, n_steps=85)
    cat_f4, st_f4 = run_v0_internal_campaign("F_4", F4, F212, seed=4401, n_restarts=18, n_steps=85)

    if st_f4:
        print("\n" + "=" * 165)
        print("PART A2: COUPLING STANDOUT F_4 V_0-BLOCKS WITH HK(3,2,3) (dim H_lam >= 1 TEST)")
        print("=" * 165)
        for tag, alg22m, _ in st_f4[:8]:
            ds, d_hk = couple_22m_with_hk_char2(alg22m, F4, F212, random.Random(4499))
            n_comps = len(flips_mod.column_components(ds[0], ds[2], ds[3]))
            print(f"  [HK-COUP comps={n_comps}] " + diag.format_diag_summary(tag + "+HK", d_hk), flush=True)

    print("\n" + "=" * 165)
    print("COMPUTE BLOCK 4 / PART B: EXACT IT14 BOUNDARY (s_Y = 4 vs 5 vs 6) AND SPREAD_3Om5Y ACROSS 5 FIELDS")
    print("=" * 165)
    for fname, Fb, Fe in [
        ("F_5", F5, F5_4),
        ("F_7", F7, F7_4),
        ("F_10007", F10007, F10007),
        ("F_1e9+7", F1e97, F1e97),
        ("F_{2^12}", F212, F212),
    ]:
        # Verify exact nullspace dimensions for s_Y = 4, 5, 6
        dims = {}
        for s_y in (4, 5, 6):
            _, _, _, ns = _build_3om_sy_core(s_y, Fb, seed=42)
            dims[s_y] = len(ns)
        print(f"  IT10 core nullspace dim({fname}): s_Y=4 -> {dims[4]} (overdetermined), s_Y=5 -> {dims[5]}, s_Y=6 -> {dims[6]}", flush=True)
        for n_st in (2, 3):
            alg = build_spread_3om_5y(Fb, n_strassen=n_st, seed=42)
            ok, msg = core.verify_brent(*alg, Fb)
            assert ok, f"Brent failed for SPREAD_3Om5Y({fname}, nSt={n_st}): {msg}"
            alg_e = alg if Fb is Fe else core.lift_alg(*alg, Fe)
            d = diag.analyze_exceptional_line(*alg_e, Fe, random.Random(101), check_brent_flag=False, check_second_dir=True)
            cr = d["core"]
            el = d["exc_line"]
            print(
                "  " + diag.format_diag_summary(f"SPREAD_3Om5Y(nSt={n_st}):{fname}", d)
                + f" | t_all={cr['t_all']} rkM={el['dual']['rank_M3_Mxc']} dimGS={el['dual']['dim_G_S']} | block4B:spread3Om5Y:{fname}:nSt={n_st}:seed=42",
                flush=True,
            )

    print("\n" + "=" * 165)
    print("CATALOG OF ALL DISTINCT (d=d_Om=1, g=d_Y=0) PROFILES FOUND IN BLOCK 4 / PART A (V_0-INTERNAL)")
    print("=" * 165)
    merged = {}
    merged.update(cat_f5)
    merged.update(cat_f7)
    merged.update(cat_f4)
    for key in sorted(merged.keys(), key=lambda k: (-k[11], -k[8], -k[7], -k[4], -k[6], k[0], k[1], k[2])):
        cnt, tag, d = merged[key]
        print(f"  cnt={cnt:3d} " + diag.format_diag_summary(tag, d))

    print(f"\nBlock 4 complete: distinct_profiles={len(merged)}, standouts={len(st_f5)+len(st_f7)+len(st_f4)}, elapsed={time.time()-t0:.2f}s")


if __name__ == "__main__":
    main()
