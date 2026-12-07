#!/usr/bin/env python3
"""
Compute Block 3: Odd-Characteristic Guided Flip, Plus-Step, and Y-Migration
Campaign Over F_5 (F_{5^4}) and F_7 (F_{7^4}) Targeting:
  1. Exact profile d = d_Omega = 1, g = d_Y = 0 with FP5 Grad-0 Ausnahmegerade:
       - 3 simple Omega-fibers + >= 5 Y-fibers in V_0 (checking IT7, AT, IT14)
       - > 3 Omega-fibers (b_B >= 4, 5, 6, 7) or multiply-occupied Omega-fibers (|B| > b_B)
       - Maximizing supp_L_rank_AT (support of dual form L) and moving Y-fibers onto V_0
  2. Odd-characteristic screening for dim H_lambda >= 1 in the pure d-stratum (g = d_Y = 0)
     across all visited flip/plus-step trajectories.

Pure Python 3 stdlib (`python3 -I -B`), importing `antigravity-empirie-core.py`,
`antigravity-kurzverfahren-flips.py`, `antigravity-ausnahmegerade-diag.py`,
`antigravity-ausnahmegerade-block1-handbau.py`, and `antigravity-ausnahmegerade-block2-char2.py`.
"""

from collections import Counter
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


def build_v0_str_sb_full(n_str, n_sb, F):
    """Build (n_str copies of Strassen<2,2,2> + n_sb copies of sb<2,2,1>) in V_0 + row-2 sb."""
    m = 2 * n_str + n_sb
    al, be, ga = [], [], []
    z, o = F.zero, F.one
    _, al_s, be_s, ga_s = core.build_strassen_32m(2, F, apply_gl=False)
    v0_s = [t for t in range(len(al_s)) if F.is_zero(al_s[t][2][0]) and F.is_zero(al_s[t][2][1])]
    for blk in range(n_str):
        col = 2 * blk
        for t in v0_s:
            al.append([r[:] for r in al_s[t]])
            nb = [[z] * m for _ in range(2)]
            ng = [[z] * m for _ in range(3)]
            for l in range(2):
                for c in range(2):
                    nb[l][col + c] = be_s[t][l][c]
            for i in range(2):
                for c in range(2):
                    ng[i][col + c] = ga_s[t][i][c]
            be.append(nb)
            ga.append(ng)
    for s in range(n_sb):
        col = 2 * n_str + s
        for i in range(2):
            for l in range(2):
                a = [[z, z], [z, z], [z, z]]
                a[i][l] = o
                b = [[z] * m for _ in range(2)]
                b[l][col] = o
                g = [[z] * m for _ in range(3)]
                g[i][col] = o
                al.append(a)
                be.append(b)
                ga.append(g)
    return block1.add_row2_sb(m, al, be, ga, F)


def score_v0_move(al, F):
    """Fast heuristic score encouraging many distinct Omega and Y fibers in V_0 and IT7=4."""
    b_om, b_y, sp = block2.fast_v0_stats_F(al, F)
    # Count total Y summands in V_0
    n_v0 = sum(1 for a in al if F.is_zero(a[2][0]) and F.is_zero(a[2][1]))
    return (1 if sp == 4 else 0, min(b_om + b_y, 9), min(b_om, 5), min(b_y, 6), n_v0)


def run_odd_campaign(p, F_ext, seed, n_restarts=18, n_steps=65):
    Fp = core.PrimeField(p)
    rng = random.Random(seed)
    hk = core.build_hk_323(Fp)
    st2 = core.build_strassen_32m(2, Fp, rng, extra=0, apply_gl=False)
    hk_st2 = core.direct_sum_algs(hk, st2, Fp)
    hk_hk = core.direct_sum_algs(hk, hk, Fp)

    starts = [
        ("Str1+sb1(m3,r17)", build_v0_str_sb_full(1, 1, Fp), True),
        ("Str1+sb2(m4,r23)", build_v0_str_sb_full(1, 2, Fp), True),
        ("4Om+2Y(m3,r18)", block1.build_4om_plus_ycols(2, Fp, seed=2026), True),
        ("4Om+St(m3,r17)", block1.build_4om_coupled_strassen(Fp, seed=2026), False),
        ("4Om+HK(m4,r21)", block1.build_4om_coupled_k_hk(1, Fp, seed=2026), False),
        ("HK(m3,r15)", hk, False),
        ("HK+St2(m5,r26)", hk_st2, False),
        ("HK+HK(m6,r30)", hk_hk, False),
    ]

    print(f"\n--- Odd-Char Guided Campaign over F_{p} (analyzed in {F_ext.name}, seed={seed}) ---", flush=True)
    tot_screened = 0
    tot_prefiltered = 0
    tot_analyzed = 0
    tot_H_hits = 0
    tot_profile = 0
    tot_at7 = 0
    tot_3om5y = 0
    tot_ge5om = 0
    tot_lat_ge5 = 0
    tot_tlam = 0
    distinct_catalog = {}  # key -> [count, tag, diag, n_comps]

    for sname, alg0, v0_mode in starts:
        m, al0, be0, ga0 = alg0
        r_init = len(al0)
        loc_prof = 0
        loc_at7 = 0
        loc_max_bB = 0
        loc_max_AT = 0
        loc_max_LAT = 0
        loc_H = 0

        for restart in range(n_restarts):
            al = [[r[:] for r in a] for a in al0]
            be = [[r[:] for r in b] for b in be0]
            ga = [[r[:] for r in g] for g in ga0]

            # Introduce controlled plus-steps on 2/3 of restarts to cross flip components
            if restart % 3 == 1:
                al, be, ga = block2.plus_step_F(m, al, be, ga, Fp, rng, prefer_v0=True)
            elif restart % 3 == 2:
                al, be, ga = block2.plus_step_F(m, al, be, ga, Fp, rng, prefer_v0=True)
                al, be, ga = block2.plus_step_F(m, al, be, ga, Fp, rng, prefer_v0=True)

            for step in range(n_steps):
                fl = flips_mod.find_flips(al, be, ga, p)
                if not fl:
                    al, be, ga = block2.plus_step_F(m, al, be, ga, Fp, rng, prefer_v0=True)
                    fl = flips_mod.find_flips(al, be, ga, p)
                    if not fl:
                        break

                # Guided selection: sample up to 6 candidate flips, pick highest V_0 score 60% of time
                if rng.random() < 0.60:
                    sample_fl = rng.sample(fl, min(6, len(fl)))
                    best_cand = None
                    best_sc = None
                    for kind, t1, t2, ratio in sample_fl:
                        c = rng.randrange(1, p)
                        wo = rng.randrange(2)
                        al2, be2, ga2 = flips_mod.apply_flip_modp(al, be, ga, kind, t1, t2, ratio, c, p, wo)
                        sc = score_v0_move(al2, Fp)
                        if best_sc is None or sc > best_sc:
                            best_sc = sc
                            best_cand = (al2, be2, ga2)
                    al, be, ga = best_cand
                else:
                    kind, t1, t2, ratio = rng.choice(fl)
                    al, be, ga = flips_mod.apply_flip_modp(
                        al, be, ga, kind, t1, t2, ratio, rng.randrange(1, p), p, rng.randrange(2)
                    )

                al, be, ga = flips_mod.try_reduce_modp(m, al, be, ga, p)
                if len(al) > r_init + 3:
                    break

                if step % 8 == 7 or step == n_steps - 1:
                    tot_screened += 1
                    # Fast odd-char H_lam screen on EVERY checkpoint (for pure-d H_lam >= 1 check)
                    if len(al) <= 6 * m - 2:
                        dh = flips_mod.quick_dim_Hlam(m, al, be, ga, F_ext, rng)
                        if dh is not None and dh > 0:
                            ok, msg = core.verify_brent(m, al, be, ga, Fp)
                            assert ok, msg
                            d_h = diag.analyze_exceptional_line(
                                *core.lift_alg(m, al, be, ga, F_ext), F_ext,
                                random.Random(900000 + restart * 100 + step), check_brent_flag=False
                            )
                            if d_h["core"]["dim_Hlam"] >= 1:
                                tot_H_hits += 1
                                loc_H += 1
                                print("  [ODD H_LAM HIT!!] " + diag.format_diag_summary(f"F{p}:{sname}:R{restart}:S{step}", d_h), flush=True)

                    # Pre-filter (IT7 raw span == 4 and >= 6 distinct V_0 fibers or >= 3 Omega fibers)
                    b_om_v0, b_y_v0, sp_v0 = block2.fast_v0_stats_F(al, Fp)
                    if sp_v0 < 4 or b_om_v0 < 2 or (b_om_v0 + b_y_v0 < 6):
                        continue
                    if len(al) > 6 * m:
                        # Cannot have g = 0 if r > 6m
                        continue
                    tot_prefiltered += 1
                    tot_analyzed += 1
                    try:
                        d = diag.analyze_exceptional_line(
                            *core.lift_alg(m, al, be, ga, F_ext), F_ext,
                            random.Random(50000 + restart * 100 + step),
                            check_brent_flag=False, check_second_dir=False
                        )
                    except AssertionError:
                        continue
                    cr = d["core"]
                    if cr["g"] == 0 and cr["d"] == 1 and cr["d_Om"] == 1 and cr["d_Y"] == 0:
                        tot_profile += 1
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
                        if el is not None and bB >= 5:
                            tot_ge5om += 1
                        if lat_rk >= 5:
                            tot_lat_ge5 += 1
                        if cr["t_lam"] >= 1:
                            tot_tlam += 1

                        n_comps = len(flips_mod.column_components(m, be, ga))
                        key = (
                            p, m, len(al), n_comps == 1,
                            eb["fp5_deg"] if (eb and eb["collinear"]) else -1,
                            bB, szB, bY, at_rk, lat_rk, it14, cr["dim_Hlam"], cr["t_lam"],
                        )
                        tag = f"block3:F_{p}:{sname}:seed={seed}:R={restart}:S={step}"
                        if key not in distinct_catalog:
                            ok, msg = core.verify_brent(m, al, be, ga, Fp)
                            assert ok, f"Brent failed for {tag}: {msg}"
                            distinct_catalog[key] = [1, tag, d, n_comps]
                            if (el is not None and (el["rank_AT"] == 7 or bB >= 3 or lat_rk >= 5)) or cr["t_lam"] >= 1:
                                print(f"  [NEW comps={n_comps}] " + diag.format_diag_summary(tag, d), flush=True)
                        else:
                            distinct_catalog[key][0] += 1

        print(
            f"  {sname:18s}: prof={loc_prof:3d}, exc_AT7={loc_at7:3d}, max_bB={loc_max_bB}, "
            f"max_exc_AT={loc_max_AT}, max_L_AT={loc_max_LAT}, odd_H_hits={loc_H}",
            flush=True,
        )

    print(
        f"  TOTAL F_{p}: screened={tot_screened}, prefiltered={tot_prefiltered}, analyzed={tot_analyzed}, "
        f"profile(d=dO=1,g=dY=0)={tot_profile}, exc_AT7={tot_at7}, 3Om+>=5Y={tot_3om5y}, "
        f"bB>=5={tot_ge5om}, L_AT>=5={tot_lat_ge5}, odd_H>=1={tot_H_hits}, t_lam>=1={tot_tlam}",
        flush=True,
    )
    return distinct_catalog


def main():
    t0 = time.time()
    F5_4 = core.GF5_4Field()
    F7_4 = diag.GF7_4Field()

    print("=" * 165)
    print("COMPUTE BLOCK 3: ODD-CHARACTERISTIC GUIDED FLIP + PLUS-STEP + Y-MIGRATION CAMPAIGN OVER F_5 AND F_7")
    print("=" * 165)

    cat_f5 = run_odd_campaign(5, F5_4, seed=3501, n_restarts=18, n_steps=65)
    cat_f7 = run_odd_campaign(7, F7_4, seed=3701, n_restarts=18, n_steps=65)

    print("\n" + "=" * 165)
    print("CATALOG OF ALL DISTINCT (d=d_Om=1, g=d_Y=0) PROFILES FOUND IN BLOCK 3 (F_5 & F_7)")
    print("=" * 165)
    merged = {}
    merged.update(cat_f5)
    merged.update(cat_f7)
    for key in sorted(merged.keys(), key=lambda k: (-k[12], -k[8], -k[9], -k[5], -k[7], k[1], k[2])):
        cnt, tag, d, n_comps = merged[key]
        print(f"  cnt={cnt:3d} [comps={n_comps}] " + diag.format_diag_summary(tag, d))

    print(f"\nBlock 3 complete: distinct_profiles={len(merged)}, elapsed={time.time()-t0:.2f}s")


if __name__ == "__main__":
    main()
