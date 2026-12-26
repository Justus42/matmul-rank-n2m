#!/usr/bin/env python3
"""Audit of the 18 Qm rows of <3,2,15> over F_2 (k_H = 15, l0 >= 1, D >= 2).

Reads ../chatgpt-m15-theta/rows.json directly, recomputes all derived
parameters, syzygy bounds, Y-block decompositions (P_b, T_b, S_b), and
checks prerequisites for the 14.3 and m=15 tools.

Usage: python3 -I qm_audit.py [--false-f14]
"""
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROWS_JSON = os.path.join(HERE, "..", "..", "chatgpt-m15-theta", "rows.json")


def griesmer(k, d):
    total = 0
    cur = d
    for _ in range(k):
        total += cur
        cur = (cur + 1) // 2
    return total


def max_kappa0(delta_bm, d=9):
    """Largest k0 such that code of dim >= k0 - delta_bm does not violate Griesmer(dim, d)."""
    best = delta_bm
    for k0 in range(delta_bm + 1, 30):
        dim = k0 - delta_bm
        if griesmer(dim, d) <= k0:
            best = k0
        else:
            break
    return best


def main():
    false_f14 = "--false-f14" in sys.argv
    with open(ROWS_JSON, "r", encoding="utf-8") as fh:
        rows = json.load(fh)

    assert len(rows) == 51, f"Expected 51 rows, got {len(rows)}"

    # Lemma S bounds for m=15, r=74 under (IH_15): R2(k) >= 5k (3<=k<=14), R2(1)=6, R2(2)=11
    f13 = 74 - 3 * 13 - 11  # 24
    f14 = 74 - 3 * 14 - 6   # 26
    if false_f14:
        f14 = 27  # intentionally falsified counter-check

    # Syzygy bounds j(B) <= [0, 0, 1, 3, 4][b] + e (e = 2 - d)
    j_base = [0, 0, 1, 3, 4]

    qm = []
    for idx, r in enumerate(rows):
        if r["kh"] == 15 and r["l0"] >= 1 and r["D"] >= 2:
            qm.append((idx, r))

    assert len(qm) == 18, f"Expected 18 Qm rows, got {len(qm)}"

    # Sort by epsilon, l0, D, u, idx
    qm.sort(key=lambda pair: (pair[1]["eps"], pair[1]["l0"], pair[1]["D"], pair[1]["u"], pair[0]))

    print(f"QM_COUNT {len(qm)} (15.9={sum(1 for _,r in qm if r['profile']=='15.9')}, "
          f"15.10={sum(1 for _,r in qm if r['profile']=='15.10')})")
    print(f"LEMMA_S f13={f13} f14={f14} false_f14={int(false_f14)}")

    # Griesmer / Satz D table for beta - m = 10, 11, 12
    print("GRIESMER_TABLE:")
    for delta in (10, 11, 12):
        mk = max_kappa0(delta, 9)
        print(f"  delta={delta} max_kappa0={mk} g(mk-delta+1,9)={griesmer(mk-delta+1,9)}>{mk+1}")

    # Verify every row's parameters and print structured register table
    w_x_count = 0
    d2_h6_count = 0
    direct_ey_count = 0
    total_bts = 0

    print("QM_ROWS:")
    for idx, r in qm:
        prof = r["profile"]
        d = 1 if prof == "15.9" else 2
        e = 2 - d
        u, do, q = r["u"], r["do"], r["q"]
        D = do + q
        l0 = D - u
        B = 29 - d - q
        eps = 2 * d - u - do + q
        y = 58 - u - D
        omega = 16 + u + D
        dim_w_omega = 16 + D
        dim_cy = 29 + d - u - do
        dim_p0 = 29 - D
        dim_ey = 29 - u
        ey_rel = d - do  # = dim_p0 - B = dim_cy - dim_ey

        assert D == r["D"] and l0 == r["l0"] and B == r["b"] and eps == r["eps"]
        assert y == 2 * B + eps
        assert y + omega == 74
        assert dim_p0 - B == ey_rel
        assert dim_cy - dim_ey == ey_rel
        assert dim_ey == y - dim_p0

        # Syzygy bounds
        ju = j_base[u] + (e if u >= 1 else 0)
        jl = j_base[D] + (e if D >= 1 else 0)
        k0_max = ju
        k1_max = jl + ju
        h_max = 5 + k1_max
        c_min = max(0, 5 - k1_max)
        assert k0_max == r["K0max"], (idx, k0_max, r["K0max"])
        assert k1_max == r["K1max"], (idx, k1_max, r["K1max"])
        assert h_max == r["hmax"], (idx, h_max, r["hmax"])
        assert c_min == r["cmin"], (idx, c_min, r["cmin"])

        # Y-block decompositions (P_b, T_b, S_b)
        bts = [(B - tb, tb, eps - tb) for tb in range(eps + 1) if B - tb >= 0]
        total_bts += len(bts)

        # Prerequisite checks
        w_p0_full = dim_p0 > f14
        w_p0_lb = 15 if w_p0_full else (14 if dim_p0 > f13 else 13)
        if w_p0_full:
            w_x_count += 1
        if d == 2 and D == 2 and k0_max == 0 and k1_max == 1:
            d2_h6_count += 1
        if ey_rel == 0:
            direct_ey_count += 1

        # Satz D parameter (if pure groups direct and P = P0, here relaxed by s_P in [l0, 2*l0])
        delta_b = B - 15
        sp_min, sp_max = l0, 2 * l0

        print(
            f"  nr={idx:2d} {prof} (u,do,q)=({u},{do},{q}) D={D} l0={l0} "
            f"B={B} eps={eps} y={y} om={omega} dimP0={dim_p0} dimEY={dim_ey} "
            f"ey_rel={ey_rel} K0<={k0_max} K1<={k1_max} h<={h_max} c>={c_min} "
            f"W_P0>={w_p0_lb} W_X={int(w_p0_full)} P=P0:0 sP=[{sp_min},{sp_max}] "
            f"Bm15={delta_b} bts={len(bts)}"
        )

    print(f"SUMMARY w_p0_full={w_x_count} d2_h6_linear={d2_h6_count} direct_ey={direct_ey_count} total_bts={total_bts}")

    # Verify exact block decomposition counts for the smallest 6 D=2 rows of 15.10
    print("D2_BLOCK_TYPES:")
    for idx, r in qm:
        if r["profile"] == "15.10" and r["D"] == 2:
            B, eps = r["b"], r["eps"]
            bts = [(B - tb, tb, eps - tb) for tb in range(eps + 1)]
            print(f"  nr={idx:2d} ({r['u']},{r['do']},{r['q']}) B={B} eps={eps}: {bts}")

    # Verify K0/K1 bounds for D=2 rows
    if false_f14:
        print("COUNTERCHECK_FALSE_F14 w_p0_full_changed", w_x_count)
        assert w_x_count == 0
        sys.exit(7)


if __name__ == "__main__":
    main()
