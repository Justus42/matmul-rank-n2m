#!/usr/bin/env python3
"""
Compute Block 1: Measurement of delta_T on All Assignment Start Points (Ziel 2)
and Odd-Characteristic Controls (Ziel 4).

Covers:
  1. HK(3,2,3) in char 2 (GF(2^12), GF(2^16)) and odd char (F_10007):
     base, copies (2*HK, 3*HK), coupled copies via exact alpha-flips, splits,
     redundant pairs, and pure-d flip-walk algorithms from antigravity-kurzverfahren-tlambda.md.
  2. 4Om + k*HK (k = 1, 2, 3) and 4Om + HK + Y, 4Om + St, 4Om + 2Y from
     antigravity-ausnahmegerade.md (in GF(2^12), GF(2^16), and F_10007).
  3. Kurzverfahren active families (Active(3,2,15), Active_deg2_H, Active_FP5_g1,
     SPREAD_3Om6Y, Active_3Om6Y_Comp, ApolarSwap champion) and coupled combinations
     Active_3Om6Y + k*HK (k = 2, 3) reaching B > 0 and N >= 2 simultaneously.

Run: python3 -I -B erkundung/char2-allgemein/antigravity-diagonalkern-block1-startpunkte.py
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
suche = importlib.import_module("antigravity-empirie-suche-rangschranke")
kompakt = importlib.import_module("antigravity-kurzverfahren-kompakt")
flips = importlib.import_module("antigravity-kurzverfahren-flips")
b1 = importlib.import_module("antigravity-ausnahmegerade-block1-handbau")


def build_k_hk(k, F, coupled=False):
    """Build k copies of HK(3,2,3); if coupled=True, couple via exact alpha-flips on shared Omega fiber."""
    hk = core.build_hk_323(F)
    t_hk = next(
        t for t in range(len(hk[1]))
        if F.is_zero(hk[1][t][2][0]) and F.is_zero(hk[1][t][2][1])
        and dg.mat_rank(hk[1][t], 2, F) == 2
    )
    alg = hk
    offsets = [0]
    for _ in range(k - 1):
        offsets.append(len(alg[1]))
        alg = core.direct_sum_algs(alg, hk, F)
    m, al, be, ga = alg
    if coupled and k >= 2:
        for idx_k in range(1, k):
            al, be, ga = kompakt.apply_flip_exact(
                al, be, ga, "alpha", offsets[0] + t_hk, offsets[idx_k] + t_hk, F.one, 0, F, ratio=1
            )
    return m, al, be, ga


def add_redundant_pairs(alg, n_pairs, F, seed=101):
    m, al, be, ga = alg
    al = [[r[:] for r in a] for a in al]
    be = [[r[:] for r in b] for b in be]
    ga = [[r[:] for r in g] for g in ga]
    rng = random.Random(seed)
    for _ in range(n_pairs):
        while True:
            ar = [[F.rand(rng) for _ in range(2)] for _ in range(3)]
            if dg.mat_rank(ar, 2, F) == 2:
                break
        br = [[F.rand_nz(rng) for _ in range(m)] for _ in range(2)]
        gr = [[F.rand_nz(rng) for _ in range(m)] for _ in range(3)]
        al.append(ar)
        be.append(br)
        ga.append(gr)
        al.append([row[:] for row in ar])
        be.append([row[:] for row in br])
        ga.append([[F.neg(x) for x in row] for row in gr])
    return m, al, be, ga


def build_active_plus_k_hk(k, F, seed=42):
    """Direct sum of Active_3Om6Y_Comp (B=1, N=0) with k coupled copies of HK(3,2,3) (N=k),
    then add a shared-fiber flip or keep clean to achieve B > 0 and N >= 2."""
    act = b1.build_active_3om_6y_full(F, seed=seed)
    khk = build_k_hk(k, F, coupled=(k >= 2))
    return core.direct_sum_algs(act, khk, F)


def reproduce_tlambda_f2_walk(start_name, target_R, target_S, F_dst):
    """Deterministically reproduce a specific coupled pure-d flip-walk checkpoint from
    antigravity-kurzverfahren-flips.py (Part 1, F_2, seed=1503)."""
    F2 = core.PrimeField(2)
    hk = core.build_hk_323(F2)
    st2 = core.build_strassen_32m(2, F2, apply_gl=False)
    if start_name == "HK+St2":
        init = core.direct_sum_algs(hk, st2, F2)
        start_idx = 2
    elif start_name == "HK+HK":
        init = core.direct_sum_algs(hk, hk, F2)
        start_idx = 3
    elif start_name == "HK2+St2":
        init = core.direct_sum_algs(core.direct_sum_algs(hk, hk, F2), st2, F2)
        start_idx = 6
    else:
        raise ValueError(start_name)
    # Match flips.py seeding: rng = random.Random(seed + start_idx * 100 + restart)
    rng = random.Random(1503 + start_idx * 100 + target_R)
    m, al, be, ga = init
    al = [[r[:] for r in a] for a in al]
    be = [[r[:] for r in b] for b in be]
    ga = [[r[:] for r in g] for g in ga]
    n_plus = target_R % 3
    for _ in range(n_plus):
        al, be, ga = flips.plus_step_modp(m, al, be, ga, 2, rng)
    for step in range(target_S):
        fl_list = flips.find_flips(al, be, ga, 2)
        if not fl_list:
            break
        kind, t1, t2, ratio = rng.choice(fl_list)
        wo = rng.randrange(2)
        al, be, ga = flips.apply_flip_modp(al, be, ga, kind, t1, t2, ratio, 1, 2, wo=wo)
        al, be, ga = flips.try_reduce_modp(m, al, be, ga, 2)
    return core.lift_alg(m, al, be, ga, F_dst)


def main():
    signal.alarm(30 * 60)
    t0 = time.time()
    F212 = dg.FastGF2Ext(12, 0x1053)
    F216 = dg.FastGF2Ext(16, 0x1002D)
    Fp = dg.FastPrimeField(10007)

    results = []
    violations = []

    def run_case(label, alg, F, repro_tag, seeds=(7, 31)):
        ok_b, msg_b = dg.verify_brent(*alg, F)
        assert ok_b, f"Brent failed for {label}: {msg_b}"
        res0 = dg.analyze_diagonalkern(*alg, F, seed=seeds[0], check_brent=False)
        # Cross-check generic stability on second seed
        res1 = dg.analyze_diagonalkern(*alg, F, seed=seeds[1], check_brent=False)
        for key in ("n", "s", "v", "B", "N", "t", "h*", "d", "dim_K2", "delta_T", "delta_B_H"):
            assert res0[key] == res1[key], f"Seed mismatch on {label} key={key}: {res0[key]} vs {res1[key]}"
        line = dg.format_diag_line(label, res0) + f" | {repro_tag}"
        print(line, flush=True)
        results.append((label, F.name, res0, repro_tag))
        if not (res0["ok_2v"] and res0["ok_hv"] and res0["ok_N"] and res0["ok_d"] and res0["ok_2vh"]):
            violations.append((label, F.name, res0))

    print("=" * 190)
    print("COMPUTE BLOCK 1 / PART 1: HK(3,2,3) COPIES, COUPLINGS, REDUNDANCY & FLIP-WALKS (CHAR 2 vs ODD CHAR)")
    print("=" * 190, flush=True)
    for F in (F212, F216, Fp):
        run_case("HK(3,2,3)", core.build_hk_323(F), F, f"block1:HK:{F.name}")
        run_case("2*HK (direct sum)", build_k_hk(2, F, coupled=False), F, f"block1:2HK_ds:{F.name}")
        run_case("3*HK (direct sum)", build_k_hk(3, F, coupled=False), F, f"block1:3HK_ds:{F.name}")
        run_case("2*HK (alpha-coupled)", build_k_hk(2, F, coupled=True), F, f"block1:2HK_coup:{F.name}")
        run_case("3*HK (alpha-coupled)", build_k_hk(3, F, coupled=True), F, f"block1:3HK_coup:{F.name}")
        run_case("2*HK+2pairs", add_redundant_pairs(build_k_hk(2, F, True), 2, F, seed=202), F, f"block1:2HK_2p:{F.name}")

    # Pure-d coupled flip-walk checkpoints from antigravity-kurzverfahren-tlambda.md (char 2)
    for label, sname, rr, ss in [
        ("Walk:HK+St2(R0,S10)", "HK+St2", 0, 10),
        ("Walk:HK+HK(R5,S0)", "HK+HK", 5, 0),
        ("Walk:HK2+St2(R0,S20)", "HK2+St2", 0, 20),
    ]:
        alg_w = reproduce_tlambda_f2_walk(sname, rr, ss, F212)
        run_case(label, alg_w, F212, f"tlambda:F_2:{sname}:seed=1503:R={rr}:S={ss}")

    print("\n" + "=" * 190)
    print("COMPUTE BLOCK 1 / PART 2: 4Om + k*HK FAMILY (antigravity-ausnahmegerade.md, CHAR 2 vs ODD CHAR)")
    print("=" * 190, flush=True)
    for F in (F212, F216, Fp):
        run_case("4Om+2Y", b1.build_4om_plus_ycols(2, F, seed=2026), F, f"block1:4Om+2Y:{F.name}")
        run_case("4Om+St(coup)", b1.build_4om_coupled_strassen(F, seed=2026), F, f"block1:4Om+St:{F.name}")
        run_case("4Om+HK(coup)", b1.build_4om_coupled_k_hk(1, F, seed=2026), F, f"block1:4Om+HK:{F.name}")
        run_case("4Om+HK+Y(coup)", b1.build_4om_coupled_k_hk(1, F, seed=2026, extra_ycol=True), F, f"block1:4Om+HK+Y:{F.name}")
        run_case("4Om+2HK(coup)", b1.build_4om_coupled_k_hk(2, F, seed=2026), F, f"block1:4Om+2HK:{F.name}")
        run_case("4Om+3HK(coup)", b1.build_4om_coupled_k_hk(3, F, seed=2026), F, f"block1:4Om+3HK:{F.name}")

    print("\n" + "=" * 190)
    print("COMPUTE BLOCK 1 / PART 3: KURZVERFAHREN ACTIVE FAMILIES & B>0, N>=2 COMBINATIONS (CHAR 2 vs ODD CHAR)")
    print("=" * 190, flush=True)
    for F in (F212, Fp):
        run_case("SPREAD_3Om6Y(nSt=4)", b1.build_spread_3om_6y(F, n_strassen=4, seed=42), F, f"block1:spread3Om6Y:{F.name}")
        run_case("Active_3Om6Y_Comp", b1.build_active_3om_6y_full(F, seed=42), F, f"block1:active3Om6Y:{F.name}")
        run_case("Active(3,2,15)", core.build_active_tlam_alg(F, seed=2026), F, f"block1:Active15:{F.name}")
        run_case("Active_FP5_grad1", suche.build_active_fp5_grad1(F, s_block=37, r_comp=65, seed=11), F, f"block1:ActiveGrad1:{F.name}")
        run_case("Active_3Om6Y + 2HK", build_active_plus_k_hk(2, F, seed=42), F, f"block1:Act3Om6Y+2HK:{F.name}")
        run_case("Active_3Om6Y + 3HK", build_active_plus_k_hk(3, F, seed=42), F, f"block1:Act3Om6Y+3HK:{F.name}")

    # Odd-char champion from antigravity-kurzverfahren-tlambda.md
    alg_raw = kompakt.build_apolar_int((3, 3, 3, 2), kompakt.PTS_C12_RK1_6_PLUS, kompakt.PTS_C12_RK1_6_MINUS, Fp)
    if len(alg_raw) == 2:
        alg_raw = alg_raw[0]
    alg_champ = kompakt.apply_universal_dY0_sb_flips(*alg_raw, 1, Fp)
    run_case("ApolarSwap C12+dY0", alg_champ, Fp, "tlambda:ApolarSwap_C12_rk1_6+3step:F_10007")

    print("\n" + "=" * 190)
    print(f"BLOCK 1 SUMMARY: total={len(results)}, any_ineq_viol={len(violations)}, elapsed={time.time()-t0:.2f}s")
    max_K2 = max(r[2]["dim_K2"] for r in results)
    max_dT = max(r[2]["delta_T"] for r in results)
    max_BN = [(r[0], r[1], r[2]["B"], r[2]["N"], r[2]["dim_K2"], r[2]["delta_T"])
              for r in results if r[2]["B"] > 0 and r[2]["N"] >= 2]
    print(f"  max dim_K2 = {max_K2}, max delta_T = {max_dT}, cases with (B>0, N>=2): {len(max_BN)}")
    for item in max_BN:
        print("   ", item)
    signal.alarm(0)


if __name__ == "__main__":
    main()
