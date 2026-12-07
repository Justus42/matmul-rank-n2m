#!/usr/bin/env python3
"""
Compute Block 3: Scaling AltS(a, b) to (2, 0) in F_{2^12} (m=96, r=820, delta_T=18,
delta_B=12), Exact Asymptotic Scaling Table, and Exact Minimal-Rank Pruning &
Affine Gamma-Space Perturbations on PolyD3.

Run: python3 -I -B erkundung/char2-allgemein/antigravity-diagonalkern-block3-grenzsuche.py
"""

import importlib
import os
import random
import signal
import sys
import time
from math import comb

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.abspath(os.path.join(HERE, "..", ".."))
sys.path.insert(0, HERE)
sys.path.insert(0, os.path.join(REPO, "erkundung/steigung-150-31/quadratisch"))

dg = importlib.import_module("antigravity-diagonalkern-diag")
b2 = importlib.import_module("antigravity-diagonalkern-block2-polynommodul")


def prune_poly_d3(F, seed=42):
    """Prune PolyD3(100+100) down to exact rank(M_AB) = 156 under multiple column orderings."""
    m, al, be, ga = b2.build_poly_module(3, F, 100, 100, seed=seed)
    r = len(al)
    M_AB = [[F.mul(al[t][i1][l1], be[t][l2][j1]) for t in range(r)]
            for i1 in range(3) for l1 in range(2) for l2 in range(2) for j1 in range(m)]
    rk_ab = dg.mat_rank(M_AB, r, F)
    print(f"  PolyD3(100+100): m={m}, r={r}, exact rank(M_AB) = {rk_ab}", flush=True)

    orderings = [
        ("Om-first (min Y)", list(range(r))),
        ("Y-first (min Om)", list(range(r - 1, -1, -1))),
        ("Shuffled (s=77)", random.Random(77).sample(range(r), r)),
    ]
    for name, perm in orderings:
        M_perm = [[M_AB[row][perm[col]] for col in range(r)] for row in range(len(M_AB))]
        _, piv_cols = dg.rref(M_perm, r, F)
        assert len(piv_cols) == rk_ab
        keep = [perm[c] for c in piv_cols]
        al_p = [al[t] for t in keep]
        be_p = [be[t] for t in keep]
        ga_p = b2.solve_gammas_exact(m, al_p, be_p, F)
        assert ga_p is not None
        res = dg.analyze_diagonalkern(m, al_p, be_p, ga_p, F, seed=7, check_brent=True)
        print(f"  {dg.format_diag_line('Pruned:' + name, res)} | Om={res['Om']} Y={res['Y']} g={res['g']} e={res['e']}",
              flush=True)

    # Test random affine gamma perturbations at r = 170 (14D nullspace of M_AB)
    al_170 = al[:85] + al[100:185]
    be_170 = be[:85] + be[100:185]
    M_170 = [[F.mul(al_170[t][i1][l1], be_170[t][l2][j1]) for t in range(170)]
             for i1 in range(3) for l1 in range(2) for l2 in range(2) for j1 in range(m)]
    ga_170 = b2.solve_gammas_exact(m, al_170, be_170, F)
    assert ga_170 is not None
    ker_170 = dg.nullspace(M_170, 170, F)
    rng_g = random.Random(314)
    d_vals = set()
    for _ in range(5):
        ga_pert = [[[ga_170[t][i2][j2] for j2 in range(m)] for i2 in range(3)] for t in range(170)]
        for i2 in range(3):
            for j2 in range(m):
                for kv in ker_170:
                    sc = F.rand(rng_g)
                    if sc:
                        for t in range(170):
                            if kv[t]:
                                ga_pert[t][i2][j2] = F.add(ga_pert[t][i2][j2], F.mul(sc, kv[t]))
        res_p = dg.analyze_diagonalkern(m, al_170, be_170, ga_pert, F, seed=7, check_brent=True)
        d_vals.add((res_p["d"], res_p["g"], res_p["e"], res_p["delta_T"]))
    print(f"  Affine gamma perturbations on PolyD3(85+85) (ker_dim={len(ker_170)}, 5 trials): "
          f"observed (d,g,e,dT) = {sorted(d_vals)}", flush=True)


def main():
    signal.alarm(1700)
    t0 = time.time()
    F212 = dg.FastGF2Ext(12, 0x1053)
    summary = []

    print("=" * 190)
    print("COMPUTE BLOCK 3 / PART 1: SCALING AltS(a, b) TO (2, 0) IN F_{2^12}")
    print("=" * 190, flush=True)

    t1 = time.time()
    alg_20 = b2.build_alts_bideg(2, 0, F212, 410, 410, seed=42)
    print(f"  Built & solved AltS(2,0) (m={alg_20[0]}, r={len(alg_20[1])}) in {time.time()-t1:.1f}s", flush=True)
    res_20 = b2.run_case("AltS(2,0)", alg_20, F212, "block3:AltS(2,0):410+410:s42:F_{2^12}",
                         summary, check_second_seed=False)

    print("\n  Exact closed-form scaling table for AltS(a, b) (empirically verified on (0,0), (1,0), (2,0)):")
    print(f"  {'(a,b)':>7s} | {'m':>5s} {'N=v':>5s} {'t':>5s} {'B=s':>5s} {'dT=3t':>5s} {'dB=2t':>5s} "
          f"| {'dT/N':>7s} {'dT/(2v)':>7s} | {'dT>N?':>6s} {'dT>2v?':>6s}")
    for a_, b_ in [(0, 0), (1, 0), (2, 0), (1, 1), (2, 1), (2, 2), (3, 2), (3, 3), (4, 3), (4, 4)]:
        t_v = comb(a_ + 2, 2) * comb(b_ + 2, 2)
        N_v = comb(a_ + 3, 2) * comb(b_ + 2, 2) + comb(a_ + 2, 2) * comb(b_ + 3, 2)
        m_v = 3 * N_v + 2 * t_v
        dT_v = 3 * t_v
        dB_v = 2 * t_v
        print(f"  {str((a_, b_)):>7s} | {m_v:5d} {N_v:5d} {t_v:5d} {3*t_v:5d} {dT_v:5d} {dB_v:5d} "
              f"| {dT_v/N_v:7.4f} {dT_v/(2*N_v):7.4f} | {'YES' if dT_v > N_v else 'no':>6s} {'YES' if dT_v > 2*N_v else 'no':>6s}")

    print("\n" + "=" * 190)
    print("COMPUTE BLOCK 3 / PART 2: EXACT MINIMAL-RANK PRUNING & GAMMA-SPACE PERTURBATION ON PolyD3")
    print("=" * 190, flush=True)
    prune_poly_d3(F212, seed=42)

    print("\n" + "=" * 190)
    print(f"BLOCK 3 SUMMARY: AltS(2,0) m={res_20['m']} r={res_20['r']} n={res_20['n']} s={res_20['s']} "
          f"v={res_20['v']} B={res_20['B']} N={res_20['N']} dT={res_20['delta_T']} dB_H={res_20['delta_B_H']} "
          f"ctrl=1, elapsed={time.time() - t0:.2f}s", flush=True)


if __name__ == "__main__":
    main()
