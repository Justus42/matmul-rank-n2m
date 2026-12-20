#!/usr/bin/env python3
"""
Exact verification suite for antigravity-zweig-28-36-k4 (branch 28/36, K <= 4):

  1. Profile and output-profile arithmetic (16 open profiles with K <= 4 and
     149 open canonical output profiles (r_j, k_j, g_j) after adopted Satz 1;
     154 total open output profiles before K=5 elimination).
  2. Approach 1 diagnostic: generalized Step A/B (even with optimistic cap=0 on
     every slack-0 receiver) eliminates 0 / 16 profiles and 0 / 149 output profiles;
     zero-projection bound 2*g_j >= (5 - K) + k_j - sigma_j eliminates 0 / 149.
  3. Approach 2 exclusions:
       - Satz 3 (Slack-0 G_j-Structure Theorem over F_2):
           * g_j <= 3*k_j (h_j <= k_j) whenever sigma_j = 0;
           * F_2 pigeonhole: if sigma_j = 0, k_j = 1, c = t - K = 1, then
             h_j = 1 (g_j = 3) is impossible, forcing g_j = 2 (h_j = 0).
         Eliminates 10 / 149 canonical output profiles (IDs 32, 34, 43, 44).
       - Satz 4A (Field-independent Left-Rank Bound on W_col^(j)):
           rk_left(F_j) <= d_j + g_j - z_j - 1.
         For c = 1, k_j = 0, g_j = 2, d_j = E_j, gives 4 <= 3 (contradiction).
         Eliminates 2 / 149 canonical output profiles (IDs 38, 39 at g_2 = 2).
       - Combined: eliminates 12 / 149 canonical output profiles (137 remaining;
         0 / 16 complete profiles eliminated).
  4. Exact elimination of the minimal miniature case m = 5, t = 2 (all K in {0,1,2}):
       - K = 0: d_j >= E_j = 4 => 2m >= 12 > 10.
       - K = 2: sigma = (0,0,0), impossible by adopted Step A/B.
       - K = 1 (r=(1,2,2), k=(1,0,0), d=(4,3,3), sigma=(0,1,1)):
           * Satz 3 forces g_0 = 2 (killing g_0 in {3, 4});
           * Satz 4A kills (g_1, g_2) in {(2,0), (0,2)};
           * Exact exhaustive enumeration of all 12 unique Color-0 solutions
             (8 with N_Z = 0, 4 with N_Z = 1) x all 6 (lam_1, lam_2) x all
             16 normal-graph pairs (gamma_1, gamma_2) x all 840 bases of F_2^4
             for Color 1 and Color 2 finds 0 extensions for (g_0, g_1, g_2) = (2, 1, 1).
  5. Direct verification of adopted and new theorems on four explicit
     non-degenerate G = H tensor U outer models over F_2:
       - M1 (m=4, t=1, K=0): r_Theta = 1 > 0 and dim N_Z = 2 = 2*r_Theta in Color 0,
         plus nonzero normal graph in Color 1.
       - M2 (m=3, t=1, K=1): constructZ variant with dim N_Z = dim N_1 = 1 > 0
         at sigma_2 = 0.
       - M3 (m=6, t=2, K=2): direct sum of constructZ + permuted M2 with
         sigma_0 = 0, k_0 = 1, dim Z_0^ker = 1, and dim N_Z = 1 > 0 simultaneously.
       - M4 (m=6, t=2, K=1): direct sum of constructZ + m=3 (8/7), testing K < t
         with g_0 = 3 > 2*k_0 = 2, nonzero normal graph, and N_Z != 0.
  6. Explicit F_3 counterexamples pinning down where F_2 is used in Satz 3
     and Satz 4B (while Satz 4A holds over every field).

Python 3.10+, standard library only.
"""

import ast
import csv
import importlib.util
from itertools import product
from pathlib import Path

HERE = Path(__file__).resolve().parent
PARENT = HERE.parent


def load_module(name: str, path: Path):
    spec = importlib.util.spec_from_file_location(name, str(path))
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


pr = load_module("rand25_pruefer", PARENT / "rand25-normalzeilen-pruefer.py")
vk5 = load_module("verify_k5", PARENT / "antigravity-zweig-28-36-k5" / "verify_k5.py")


def dot(x: int, y: int) -> int:
    return (x & y).bit_count() & 1


def rk(vectors) -> int:
    basis = {}
    for x in vectors:
        while x:
            k = x.bit_length() - 1
            if k not in basis:
                basis[k] = x
                break
            x ^= basis[k]
    return len(basis)


def intersect_dim(vecs_a, vecs_b) -> int:
    return rk(vecs_a) + rk(vecs_b) - rk(list(vecs_a) + list(vecs_b))


def canon_out(r, k, g):
    return tuple(sorted(zip(r, k, g)))


# ---------------------------------------------------------------------------
# 1 & 2 & 3. Profile arithmetic, Approach 1 diagnostic, Approach 2 exclusions
# ---------------------------------------------------------------------------
def check_profiles_and_approaches():
    print("=== 1. Profile and output-profile arithmetic (branch 28/36, K <= 4) ===")
    csv_path = PARENT / "zweig-28-36-pruefer" / "profile.csv"
    with csv_path.open(newline="", encoding="utf-8") as f:
        rows = list(csv.DictReader(f))
    assert len(rows) == 48

    all_canon_out = set()
    s1_all_out = set()
    open_k4 = []

    for row in rows:
        ix = int(row["ID"])
        K = int(row["K"])
        prof = ast.literal_eval(row["(r_i,k_i)"])
        r = [x[0] for x in prof]
        k = [x[1] for x in prof]
        d = [13 - x for x in r]
        sig = [d[j] - (5 + 2 * k[j]) for j in range(3)]
        outs = set()
        for g0 in range(2 * k[0], 11):
            for g1 in range(2 * k[1], 11 - g0):
                g2 = 10 - g0 - g1
                if g2 >= 2 * k[2]:
                    outs.add(canon_out(r, k, (g0, g1, g2)))
        all_canon_out |= outs
        if min(sig) >= 0:
            s1_all_out |= outs
            if K <= 4:
                open_k4.append((ix, K, r, k, d, sig, sorted(outs)))

    assert len(all_canon_out) == 220
    assert len(s1_all_out) == 154
    assert len(open_k4) == 16
    assert [x[0] for x in open_k4] == [
        25, 28, 30, 32, 33, 34, 35, 38, 39, 40, 42, 43, 44, 45, 46, 47
    ]
    tot_k4_out = sum(len(x[6]) for x in open_k4)
    assert tot_k4_out == 149
    print(f"Total canonical output profiles: {len(all_canon_out)}; surviving Satz 1 (all K): {len(s1_all_out)}")
    print(f"Open profiles with K <= 4: {len(open_k4)} (IDs {[x[0] for x in open_k4]}), canonical output profiles: {tot_k4_out}")

    print("\n=== 2. Approach 1 diagnostic (optimistic cap=0 Step A/B + zero-projection bound) ===")
    a1_prof_killed = 0
    a1_out_zp_killed = 0
    for ix, K, r, k, d, sig, outs in open_k4:
        spare = [r[j] + k[j] - 5 for j in range(3)]
        E = [10 - K + k[j] for j in range(3)]
        # Optimistic Step A on any color c0 when another color c1 has sigma=0 and c2 has sigma=0:
        # Even if EVERY slack-0 receiver had cap = 0 (like K=5 Satz 1C):
        # For any sender c1 with sigma_{c1} == 0, y^(c1)(H, K_{c1}) covers R_{c0}/p_{c0}(U) (dim spare_{c0}).
        # Receiver c2 has slack sig[c2]; if sig[c2] == 0 and cap == 0, requires spare[c0] == 0.
        step_a_fail = False
        step_b_fail = False
        for c0 in range(3):
            others = [j for j in range(3) if j != c0]
            if all(sig[j] == 0 for j in others):
                if spare[c0] > 0:
                    step_a_fail = True
                # Step B: 5 + 2*k[c0] - sig[c0] <= E[c0] = 10 - K + k[c0]
                if 5 + 2 * k[c0] - sig[c0] > E[c0]:
                    step_b_fail = True
        if step_a_fail or step_b_fail:
            a1_prof_killed += 1
        # Zero-projection bound: t - 2*g_j - (K - k_j) <= sig_j  <=>  2*g_j >= (5 - K) + k_j - sig_j
        for o in outs:
            if any(2 * gj < (5 - K) + kj - ((13 - rj) - (5 + 2 * kj)) for rj, kj, gj in o):
                a1_out_zp_killed += 1
    assert a1_prof_killed == 0 and a1_out_zp_killed == 0
    print(f"Approach 1 (even with optimistic cap=0 for all slack-0 colors): eliminates {a1_prof_killed} / 16 profiles.")
    print(f"Zero-projection bound (2*g_j >= (5 - K) + k_j - sigma_j): eliminates {a1_out_zp_killed} / 149 output profiles.")

    print("\n=== 3. Approach 2 exclusions (Satz 3 and Satz 4A on 149 open output profiles) ===")
    killed_s3_tot = 0
    killed_s4a_tot = 0
    killed_union_tot = 0
    prof_killed = 0
    for ix, K, r, k, d, sig, outs in open_k4:
        c = 5 - K
        k_s3 = []
        k_s4a = []
        k_u = []
        for o in outs:
            bad_s3 = False
            bad_s4a = False
            for rj, kj, gj in o:
                dj = 13 - rj
                sj = dj - (5 + 2 * kj)
                hj = gj - 2 * kj
                Ej = 10 - K + kj
                if sj == 0:
                    if hj > kj:
                        bad_s3 = True
                    if kj == 1 and c == 1 and hj == 1:
                        bad_s3 = True
                if c == 1 and kj == 0 and gj == 2 and dj == Ej:
                    bad_s4a = True
            if bad_s3:
                k_s3.append(o)
            if bad_s4a:
                k_s4a.append(o)
            if bad_s3 or bad_s4a:
                k_u.append(o)
        killed_s3_tot += len(k_s3)
        killed_s4a_tot += len(k_s4a)
        killed_union_tot += len(k_u)
        if len(k_u) == len(outs):
            prof_killed += 1
        status = f"outs={len(outs):2d}, Satz3=-{len(k_s3)}, Satz4A=-{len(k_s4a)}, left={len(outs) - len(k_u):2d}"
        print(f"  ID {ix:2d} (K={K}) r={r} k={k} sig={sig}: {status}")
        for ko in k_u:
            tag = "Satz3" if ko in k_s3 else "Satz4A"
            print(f"      eliminated ({tag}): {ko}")

    assert killed_s3_tot == 10
    assert killed_s4a_tot == 2
    assert killed_union_tot == 12
    assert prof_killed == 0
    print(f"Summary Approach 2: Satz 3 eliminates {killed_s3_tot}, Satz 4A eliminates {killed_s4a_tot}, "
          f"union eliminates {killed_union_tot} / 149 output profiles (137 remaining); "
          f"complete profiles eliminated: {prof_killed} / 16.")


# ---------------------------------------------------------------------------
# 4. Exact elimination of the miniature case m = 5, t = 2 (all K in {0, 1, 2})
# ---------------------------------------------------------------------------
def check_miniature_m5_t2():
    print("\n=== 4. Exact elimination of miniature case m = 5, t = 2 (all K in {0, 1, 2}) ===")
    # K = 0: E_j = 2t - K + k_j = 4 for all j => sum d_j >= 12 > 10 = 2m.
    assert 3 * 4 > 2 * 5
    print("  K = 0: d_j >= E_j = 4 => sum d_j >= 12 > 10 = 2m. IMPOSSIBLE.")
    # K = 2: sum(t + 2k_j) = 6 + 4 = 10 = 2m => sigma = (0, 0, 0).
    # Adopted Step A/B (at K = t with two slack-0 colors) forces k_j <= sigma_j = 0 for all j, contradicting K = 2.
    print("  K = 2: sigma = (0, 0, 0), adopted Step A/B forces k_j <= 0 for all j != K = 2. IMPOSSIBLE.")

    # K = 1: sum(t + 2k_j) = 8, sum sigma_j = 2, and d_j >= E_j = 3 + k_j.
    # Up to permutation, k = (1, 0, 0), d_0 >= 4, d_1 >= 3, d_2 >= 3 with sum d_j = 10
    # uniquely forces d = (4, 3, 3), r = (1, 2, 2), sigma = (0, 1, 1), E = (4, 3, 3).
    # Output profiles (g_0, g_1, g_2) with g_0 >= 2, g_1 >= 0, g_2 >= 0, sum g_j = 4:
    #   (4,0,0), (3,1,0), (3,0,1), (2,2,0), (2,0,2), (2,1,1).
    # - Satz 3 on color 0 (sigma_0=0, k_0=1, c=1) kills g_0 = 4 (h_0=2 > k_0) and g_0 = 3 (h_0=1, F_2 pigeonhole),
    #   forcing g_0 = 2 (h_0 = 0) and dim pi_{G_0}(H tensor u*) = 1.
    # - Satz 4A on color 1 or 2 (c=1, k_j=0, g_j=2, d_j=E_j=3) kills (2,2,0) and (2,0,2).
    # - Remaining unique output profile: (g_0, g_1, g_2) = (2, 1, 1).
    print("  K = 1: unique profile r=(1,2,2), k=(1,0,0), d=(4,3,3), sigma=(0,1,1).")
    print("    Satz 3 forces g_0 = 2 (killing g_0 in {3, 4}); Satz 4A kills (2,2,0) and (2,0,2).")
    print("    Exhaustive exact test of remaining output profile (g_0, g_1, g_2) = (2, 1, 1):")

    m = 5
    R = [0b00001, 0b00110, 0b11000]
    u0 = 0b01010   # cols 1, 3 (K_0)
    us = 0b10101   # cols 0, 2, 4 (L)
    E0 = u0
    E1 = u0 << m
    u0_b = 1 ^ 4
    ws_b = 2 ^ 8

    def n4_to_n5(n4: int) -> int:
        return (
            (2 if n4 & 1 else 0)
            | (4 if n4 & 2 else 0)
            | (8 if n4 & 4 else 0)
            | (16 if n4 & 8 else 0)
        )

    def make_J0(terms6):
        piv = {}
        for i, (_, _, v) in enumerate(terms6):
            msk = 1 << i
            x = v
            while x:
                p = x.bit_length() - 1
                if p not in piv:
                    piv[p] = (x, msk)
                    break
                px, pm = piv[p]
                x ^= px
                msk ^= pm
        if len(piv) < 6:
            return None

        def coords(v):
            msk = 0
            while v:
                p = v.bit_length() - 1
                px, pm = piv[p]
                v ^= px
                msk ^= pm
            return msk

        c_cols = [coords(1 << k) for k in range(4)]
        J0 = []
        for i, (vc, wc, v) in enumerate(terms6):
            aH = (
                (wc & 1)
                | ((1 if vc in (2, 3) else 0) << 1)
                | (((wc >> 1) & 1) << 2)
                | ((1 if vc in (1, 3) else 0) << 3)
            )
            zt = sum((1 << (k + 1)) for k in range(4) if (c_cols[k] >> i) & 1)
            out_H = (E0 if v & 16 else 0) | (E1 if v & 32 else 0)
            J0.append(pr.Term(0, (1 << 4) | aH, pr.right(0, zt, R, m), out_H | (n4_to_n5(v & 15) << (2 * m))))

        for A, exp_u0 in [(1, E0), (2, 0), (4, E1), (8, 0)]:
            if pr.evaluate(J0, A, u0) != exp_u0:
                return None
        maskH = (1 << (2 * m)) - 1
        for A, B, expH in [
            (1, u0 << m, 0), (2, u0 << m, E0), (4, u0 << m, 0), (8, u0 << m, E1),
            (1, us, E1), (2, us, 0), (4, us, E1), (8, us, 0),
            (1, us << m, 0), (2, us << m, E1), (4, us << m, 0), (8, us << m, E1),
        ]:
            if (pr.evaluate(J0, A, B) & maskH) != expH:
                return None
        return J0

    # Up to GL_2(F_2) acting on H (single orbit of size 6 on (G_0^(a)=0, pi_{G_0}(H*u*))),
    # fix G_0^(0)=0, G_0^(1)=span{(e0+e1)*u0}, G_0^(2)=span{e1*u0}, pi_{G_0}(e0*u*)=pi_{G_0}(e1*u*)=e1*u0.
    # Enumerate ALL Color 0 solutions:
    #   Case A (|I_0|=4, N_Z=0): subcase r=0 and subcase r!=0;
    #   Case B (|I_0|=3, N_Z=1): all 5 shapes for (V_0, V_1, V_2).
    I0_base = [(0, 1, 16), (0, 2, 32), (0, 0, u0_b ^ 48)]
    J0_list = []
    seen = set()

    def add_J0(tag, J0):
        if J0 is None:
            return
        sig = tuple(sorted((t.left, t.right, t.out) for t in J0))
        if sig not in seen:
            seen.add(sig)
            J0_list.append((tag, J0))

    # Case A1 (r = 0):
    for w3 in range(4):
        for msk in range(8):
            c3 = ws_b ^ (16 if msk & 1 else 0) ^ (32 if msk & 2 else 0) ^ (u0_b if msk & 4 else 0)
            for ws1 in range(4):
                for ws2 in range(4):
                    for n1 in range(16):
                        for n2 in range(16):
                            add_J0("A1", make_J0(I0_base + [(0, w3, c3), (2, ws1, 48 ^ n1), (3, ws2, 32 ^ n2)]))
    # Case A2 (r != 0): verify 0 solutions on X'_0:
    cnt_a2 = 0
    for msk in range(8):
        r_vec = ws_b ^ (16 if msk & 1 else 0) ^ (32 if msk & 2 else 0) ^ (u0_b if msk & 4 else 0)
        b0 = (msk >> 2) & 1
        b1 = (msk & 1) ^ b0
        b2 = ((msk >> 1) & 1) ^ b0
        b3 = 1 ^ (msk & 1) ^ ((msk >> 1) & 1) ^ b0
        aw0 = ((16 ^ r_vec) if b1 else 0) ^ (r_vec if b3 else 0)
        aw1 = ((32 ^ r_vec) if b2 else 0) ^ (r_vec if b3 else 0)
        if (aw0 & 48) == 32 and (aw1 & 48) == 32:
            cnt_a2 += 1
    assert cnt_a2 == 0

    # Case B (|I_0|=3, N_Z=1, all 5 shapes):
    for name, v_h in [
        ("B-S0", [(1, 0), (2, 48), (3, 32)]),
        ("B-S1a", [(2, 48), (2, 0), (3, 32)]),
        ("B-S1b", [(2, 48), (2, 48), (3, 32)]),
        ("B-S2a", [(2, 48), (3, 32), (3, 0)]),
        ("B-S2b", [(2, 48), (3, 32), (3, 32)]),
    ]:
        (v0, h0), (v1, h1), (v2, h2) = v_h
        for n0 in range(16):
            if n0 in (0, u0_b):
                continue
            s1 = {0, u0_b, n0, n0 ^ u0_b}
            for n1 in range(16):
                if n1 in s1:
                    continue
                s2 = s1 | {x ^ n1 for x in s1}
                for n2 in range(16):
                    if n2 in s2:
                        continue
                    vecs = [16, 32, u0_b ^ 48, h0 ^ n0, h1 ^ n1, h2 ^ n2]
                    piv = {}
                    for i, v in enumerate(vecs):
                        msk = 1 << i
                        x = v
                        while x:
                            p = x.bit_length() - 1
                            if p not in piv:
                                piv[p] = (x, msk)
                                break
                            px, pm = piv[p]
                            x ^= px
                            msk ^= pm

                    def coords(v):
                        msk = 0
                        while v:
                            p = v.bit_length() - 1
                            px, pm = piv[p]
                            v ^= px
                            msk ^= pm
                        return msk

                    c1, c2, c3, c4 = coords(1), coords(2), coords(4), coords(8)
                    mv0 = sum(1 << (3 + i) for i, (vc, _) in enumerate(v_h) if vc in (2, 3))
                    mv1 = sum(1 << (3 + i) for i, (vc, _) in enumerate(v_h) if vc in (1, 3))

                    def He(om, c):
                        mm = om & c
                        r_v = 0
                        for i in range(6):
                            if (mm >> i) & 1:
                                r_v ^= vecs[i]
                        return r_v & 48

                    if (
                        He(mv0, c1) != 16 or He(mv1, c1) != 32
                        or He(mv0, c2) != 32 or He(mv1, c2) != 32
                        or He(mv0, c4) != 32 or He(mv1, c4) != 32
                    ):
                        continue
                    for w0b in range(8):
                        mw0 = 1 | (w0b << 3)
                        if not (He(mw0, c1) == 0 and He(mw0, c3) == 16 and He(mw0, c2) == 0 and He(mw0, c4) == 32):
                            continue
                        for w1b in range(8):
                            mw1 = 2 | (w1b << 3)
                            if not (He(mw1, c1) == 0 and He(mw1, c3) == 32 and He(mw1, c2) == 0 and He(mw1, c4) == 32):
                                continue
                            terms = I0_base + [
                                (v_h[i][0], ((w0b >> i) & 1) | (((w1b >> i) & 1) << 1), vecs[3 + i])
                                for i in range(3)
                            ]
                            add_J0(name, make_J0(terms))

    n_A = sum(1 for t, _ in J0_list if t == "A1")
    n_B = len(J0_list) - n_A
    assert len(J0_list) == 12 and n_A == 8 and n_B == 4

    # Enumerate all 840 unordered bases of F_2^4 for Color 1 (4 terms) and Color 2 (4 terms):
    bases4 = []
    for a in range(1, 16):
        for b in range(a + 1, 16):
            ab = a ^ b
            for c_v in range(b + 1, 16):
                if c_v == ab:
                    continue
                sp3 = {0, a, b, ab, c_v, a ^ c_v, b ^ c_v, ab ^ c_v}
                for d_v in range(c_v + 1, 16):
                    if d_v not in sp3:
                        bases4.append((a, b, c_v, d_v))
    assert len(bases4) == 840

    def build_color_table(z_triple):
        tables = []
        for bas in bases4:
            mp = {}
            for msk in range(16):
                v = (
                    (bas[0] if msk & 1 else 0)
                    ^ (bas[1] if msk & 2 else 0)
                    ^ (bas[2] if msk & 4 else 0)
                    ^ (bas[3] if msk & 8 else 0)
                )
                mp[v] = msk
            cz = [mp[z] for z in z_triple]
            tbl = {}
            for op in range(16):
                key = 0
                c0_bits = 0
                for idx in range(3):
                    m_act = op & cz[idx]
                    out = (
                        (bas[0] if m_act & 1 else 0)
                        ^ (bas[1] if m_act & 2 else 0)
                        ^ (bas[2] if m_act & 4 else 0)
                        ^ (bas[3] if m_act & 8 else 0)
                    )
                    key |= (out >> 1) << (3 * idx)
                    c0_bits |= (out & 1) << idx
                tbl.setdefault(key, set()).add(c0_bits)
            tables.append(tbl)
        return tables

    tbl1 = build_color_table((2, 1, 5))
    tbl2 = build_color_table((2, 1, 4))

    def h_bit(lam, ab, idx):
        if idx == 0:
            return 0
        if idx == 1:
            return (lam & 1) if ab == 0 else (((lam >> 1) & 1) if ab == 2 else 0)
        return (lam & 1) if ab == 1 else (((lam >> 1) & 1) if ab == 3 else 0)

    c1_hits = 0
    c2_hits = 0
    both_hits = 0
    for tag, J0 in J0_list:
        j0_n = [[(pr.evaluate(J0, 1 << ab, B) >> (2 * m)) for B in (u0 << m, us, us << m)] for ab in range(4)]
        for lam1 in (1, 2, 3):
            for lam2 in (1, 2, 3):
                if lam1 == lam2:
                    continue
                for g2n in range(4):
                    keys1 = [
                        sum(
                            ((((j0_n[ab][idx] >> 3) & 3) ^ (g2n if h_bit(lam2, ab, idx) else 0)) | (h_bit(lam1, ab, idx) << 2))
                            << (3 * idx)
                            for idx in range(3)
                        )
                        for ab in range(4)
                    ]
                    m1 = [t for t in tbl1 if all(k in t for k in keys1)]
                    if m1:
                        c1_hits += 1
                    for g1n in range(4):
                        keys2 = [
                            sum(
                                ((((j0_n[ab][idx] >> 1) & 3) ^ (g1n if h_bit(lam1, ab, idx) else 0)) | (h_bit(lam2, ab, idx) << 2))
                                << (3 * idx)
                                for idx in range(3)
                            )
                            for ab in range(4)
                        ]
                        m2 = [t for t in tbl2 if all(k in t for k in keys2)]
                        if m2:
                            c2_hits += 1
                        if m1 and m2:
                            both_hits += 1

    assert both_hits == 0
    print(f"    Unique Color-0 solutions (up to GL_2(F_2)): {len(J0_list)} (Case A: {n_A}, Case B: {n_B}).")
    print(f"    Color-1 feasible tuples: {c1_hits}; Color-2 feasible tuples: {c2_hits}; joint (Color 1 & Color 2): {both_hits}.")
    print("    => NO outer model exists for m = 5, t = 2 (any K in {0, 1, 2}).")


# ---------------------------------------------------------------------------
# 5. Four explicit non-degenerate outer models (r_Theta > 0, N_Z != 0 at sigma=0,
#    K < t with g_j > 2k_j and nonzero normal graph)
# ---------------------------------------------------------------------------
def verify_brent_outer(m: int, L, R, U):
    assert sum(x.bit_count() for x in R) == m and (R[0] | R[1] | R[2]) == (1 << m) - 1
    for l in range(6):
        A = 1 << l
        if l >= 4:
            for b in range(2 * m):
                assert pr.evaluate(L, A, 1 << b) == pr.brent(A, 1 << b, m)
        for u in U:
            for B in (u, u << m):
                assert pr.evaluate(L, A, B) == pr.brent(A, B, m)


def build_model_M1():
    """m=4, t=1, K=0, r=(1,2,1), d=(3,2,3), g=(1,1,0), sigma=(2,1,2):
    r_Theta = 1 > 0 and dim N_Z = 2 = 2*r_Theta in Color 0; nonzero normal graph in Color 1."""
    m = 4
    R = [0b0001, 0b1010, 0b0100]
    U = [0b0111]
    u = U[0]
    J0 = [
        pr.Term(0, 0b010000, pr.right(0, 0b0100, R, m), u | (0b0100 << 8)),
        pr.Term(0, 0b010011, pr.right(0, 0b1100, R, m), u | (0b0000 << 8)),
        pr.Term(0, 0b011000, pr.right(0, 0b1010, R, m), u | (0b1000 << 8)),
        pr.Term(0, 0b011010, pr.right(0, 0b0010, R, m), u | (0b1010 << 8)),
    ]
    J1 = [
        pr.Term(1, 0b101000, 0b00010001, (u << 4) | (0b0010 << 8)),
        pr.Term(1, 0b100000, 0b01000000, (u << 4) | (0b0111 << 8)),
        pr.Term(1, 0b101100, 0b01010001, (u << 4) | (0b0011 << 8)),
    ]
    J2 = [
        pr.Term(2, 0b111100, 0b00000001, 0b0011 << 8),
        pr.Term(2, 0b110000, 0b10100001, 0b1000 << 8),
        pr.Term(2, 0b110010, 0b00100001, 0b1010 << 8),
    ]
    L = J0 + J1 + J2
    verify_brent_outer(m, L, R, U)
    return m, L, R, U


def build_model_M2():
    """m=3, t=1, K=1, r=(0,1,2), k=(1,0,0), g=(2,0,0), sigma=(0,1,0):
    constructZ variant with dim N_Z = dim N_1 = 1 > 0 at sigma_2 = 0."""
    m = 3
    OZ, R, U = pr.constructZ(3, 1, [])
    J0_old = [t for t in OZ if t.j == 0]
    J1 = [t for t in OZ if t.j == 1]
    J2_old = [t for t in OZ if t.j == 2]
    # Change J2 left_H from 1111 (in I_2) to 0111 (in S_1 of Color 2: dot(A0=3)=0, dot(A1=12)=1):
    J2_new = [pr.Term(2, (3 << 4) | 0b0111, J2_old[0].right, J2_old[0].out)]
    # Flip col-0 normal bit in J0 outputs and recompute exact right forms:
    found = None
    for mask_c0 in range(32):
        outs = [J0_old[i].out ^ ((1 << 6) if (mask_c0 >> i) & 1 else 0) for i in range(5)]
        piv = {}
        for i, v in enumerate(outs):
            msk = 1 << i
            x = v
            while x:
                p = x.bit_length() - 1
                if p not in piv:
                    piv[p] = (x, msk)
                    break
                px, pm = piv[p]
                x ^= px
                msk ^= pm
        if len(piv) < 5:
            continue
        coords = []
        ok_inv = True
        for col in range(3):
            w = 1 << (6 + col)
            msk = 0
            while w:
                p = w.bit_length() - 1
                if p not in piv:
                    ok_inv = False
                    break
                px, pm = piv[p]
                w ^= px
                msk ^= pm
            if not ok_inv:
                break
            coords.append(msk)
        if not ok_inv:
            continue
        J0_new = []
        for i in range(5):
            zt = sum((1 << col) for col in range(3) if (coords[col] >> i) & 1)
            J0_new.append(pr.Term(0, J0_old[i].left, pr.right(0, zt, R, m), outs[i]))
        L = J0_new + J1 + J2_new
        ok = True
        for ab in range(4):
            A = 1 << ab
            for B in (U[0], U[0] << m):
                if pr.evaluate(L, A, B) != pr.brent(A, B, m):
                    ok = False
                    break
            if not ok:
                break
        if ok:
            found = L
            break
    assert found is not None
    verify_brent_outer(m, found, R, U)
    return m, found, R, U


def embed_model(m_src: int, L_src, R_src, U_src, m_dst: int, col_map, color_perm):
    """Embed a smaller outer model into m_dst columns with color permutation."""
    def map_word(w: int) -> int:
        out = 0
        for c in range(m_src):
            if (w >> c) & 1:
                out |= 1 << col_map[c]
        return out

    R_dst = [0, 0, 0]
    for j_old in range(3):
        R_dst[color_perm[j_old]] |= map_word(R_src[j_old])
    U_dst = [map_word(u) for u in U_src]
    L_dst = []
    for t in L_src:
        j_new = color_perm[t.j]
        a_new = vk5._apply_color_perm_A(t.left, color_perm)
        assert (a_new >> 4) == j_new + 1
        # Map right form (extract Y_old z-word via dot with basis cols):
        # Better: map lower m_src bits and upper m_src bits under color_perm on B!
        # Since B' = M B (with M*xi_old = xi_{perm[old]}), wait: right form is linear in B,
        # so simply re-extract z_old from normal-row identity? Actually, pr.right(j, z, R, m)
        # gives the exact right form from z_old in Y_{j_old}:
        # Extract z_old: col c in Y_{j_old} has bit 1 in z_old iff dot(t.right, pr.beta(j_old, 1<<c, m_src))?
        # Even simpler: extract beta_t(e_c) directly from normal-row evaluation!
        # On A_N = (j_old+1)<<4, t.right on B = xi_{j_old} tensor e_c gives beta_t(e_c)!
        # Let's extract z_old directly from pr.right invertibility:
        z_old = 0
        for c in range(m_src):
            if (R_src[t.j] >> c) & 1:
                continue
            # Check if pr.right(t.j, 1<<c, R_src, m_src) matches t.right on column c:
            mask_c = (1 << c) | (1 << (c + m_src))
            if t.right & mask_c:
                z_old |= 1 << c
        assert pr.right(t.j, z_old, R_src, m_src) == t.right
        b_new = pr.right(j_new, map_word(z_old), R_dst, m_dst)
        # Map output (H rows 0, 1 unchanged! Because A' = A M^{-1}, B' = M B => C' = A' B' = A B = C!):
        m_mask = (1 << m_src) - 1
        c0 = map_word(t.out & m_mask)
        c1 = map_word((t.out >> m_src) & m_mask)
        c2 = map_word((t.out >> (2 * m_src)) & m_mask)
        out_new = c0 | (c1 << m_dst) | (c2 << (2 * m_dst))
        L_dst.append(pr.Term(j_new, a_new, b_new, out_new))
    return L_dst, R_dst, U_dst


def build_model_M3():
    """m=6, t=2, K=2, r=(2,1,3), k=(1,1,0), g=(2,2,0), sigma=(0,1,1):
    direct sum of constructZ (cols 0,1,2) + permuted M2 (cols 3,4,5, perm (1,2,0)).
    Color 0 has sigma_0 = 0, k_0 = 1, dim Z_0^ker = 1, AND dim N_Z = 1 > 0 simultaneously!"""
    m = 6
    L0_src, R0_src, U0_src = pr.constructZ(3, 1, [])
    _, L1_src, R1_src, U1_src = build_model_M2()
    L0, R0, U0 = embed_model(3, L0_src, R0_src, U0_src, m, [0, 1, 2], (0, 1, 2))
    L1, R1, U1 = embed_model(3, L1_src, R1_src, U1_src, m, [3, 4, 5], (1, 2, 0))
    L = L0 + L1
    R = [a | b for a, b in zip(R0, R1)]
    U = U0 + U1
    verify_brent_outer(m, L, R, U)
    return m, L, R, U


def build_model_M4():
    """m=6, t=2, K=1, r=(1,2,3), k=(1,0,0), g=(3,1,0), sigma=(1,2,1):
    direct sum of constructZ (cols 0,1,2) + m=3 (8/7) (cols 3,4,5).
    Tests K < t (c=1), g_0 = 3 > 2*k_0 = 2, nonzero normal graph (Color 1), and N_Z != 0."""
    m = 6
    L0_src, R0_src, U0_src = pr.constructZ(3, 1, [])
    L1_src, R1_src, U1_src = pr.construct(3, 1, [])
    L0, R0, U0 = embed_model(3, L0_src, R0_src, U0_src, m, [0, 1, 2], (0, 1, 2))
    L1, R1, U1 = embed_model(3, L1_src, R1_src, U1_src, m, [3, 4, 5], (0, 1, 2))
    L = L0 + L1
    R = [a | b for a, b in zip(R0, R1)]
    U = U0 + U1
    verify_brent_outer(m, L, R, U)
    return m, L, R, U


def check_all_theorems_on_model(name: str, m: int, L, R, U):
    """Verify adopted Satz 1, 1B, 1C, 2 AND new theorems (Zero-Graph-Leakage on K_i,
    Zero-Projection Bound, Satz 3, Satz 4A, Satz 4B) directly on an explicit model."""
    t_dim = len(U)
    mask_H = (1 << (2 * m)) - 1
    lam_orth = [2, 1, 3]
    print(f"\n--- Model {name}: m={m}, t={t_dim}, r={[x.bit_count() for x in R]} ---")

    U_span = [0]
    for u in U:
        U_span += [v ^ u for v in U_span]
    K_bases = []
    for j in range(3):
        kb = []
        for v in U_span:
            if v and (v & R[j]) == 0 and rk(kb + [v]) > len(kb):
                kb.append(v)
        K_bases.append(kb)
    K_tot = sum(len(kb) for kb in K_bases)

    # Check Zero Normal-Graph Leakage on K_i: for every i, u in K_i, A_H in L_H, B in {u, u<<m},
    # groups j != i must have zero H-output and normal output strictly inside Y_j (zero in R_j)!
    for i in range(3):
        for u in K_bases[i]:
            for ab in range(4):
                A = 1 << ab
                for B in (u, u << m):
                    for j in range(3):
                        if j == i:
                            continue
                        J_j = [x for x in L if x.j == j]
                        out = pr.evaluate(J_j, A, B)
                        assert (out & mask_H) == 0, "Non-i group must have zero H-output on K_i"
                        assert ((out >> (2 * m)) & R[j]) == 0, "Zero normal-graph leakage into R_j on K_i"

    for j in range(3):
        J_all = [x for x in L if x.j == j]
        d_j = m - R[j].bit_count()
        g_j = rk(x.out & mask_H for x in J_all)
        k_j = len(K_bases[j])
        sigma_j = d_j - (t_dim + 2 * k_j)
        assert len(J_all) == d_j + g_j and rk(x.out for x in J_all) == len(J_all)
        has_norm_graph = any(((x.out >> (2 * m)) & R[j]) != 0 for x in J_all)

        # Compute A0, A1 spanning L_H^(j)
        A0 = lam_orth[j]
        A1 = lam_orth[j] << 2
        I_j = [x for x in J_all if dot(x.left, A0) == 0 and dot(x.left, A1) == 0]
        S0 = [x for x in J_all if dot(x.left, A0) == 1 and dot(x.left, A1) == 0]
        S1 = [x for x in J_all if dot(x.left, A0) == 0 and dot(x.left, A1) == 1]
        S2 = [x for x in J_all if dot(x.left, A0) == 1 and dot(x.left, A1) == 1]
        Z_outs = [x.out for x in S0 + S1 + S2]
        NY_outs = [(1 << col) << (2 * m) for col in range(m) if not ((R[j] >> col) & 1)]
        dim_NZ = intersect_dim(Z_outs, NY_outs)
        n0 = intersect_dim([x.out for x in S0], NY_outs)
        n1 = intersect_dim([x.out for x in S1], NY_outs)
        n2 = intersect_dim([x.out for x in S2], NY_outs)

        # Compute r_Theta via pi_X
        all_outs = [x.out for x in J_all]
        idx_I = {id(x) for x in I_j}
        piv = {}
        for idx, v in enumerate(all_outs):
            msk = 1 << idx
            x_v = v
            while x_v:
                p = x_v.bit_length() - 1
                if p not in piv:
                    piv[p] = (x_v, msk)
                    break
                px, pm = piv[p]
                x_v ^= px
                msk ^= pm

        def pi_X_H(w: int) -> int:
            msk = 0
            while w:
                p = w.bit_length() - 1
                px, pm = piv[p]
                w ^= px
                msk ^= pm
            res = 0
            for idx, x in enumerate(J_all):
                if ((msk >> idx) & 1) and id(x) in idx_I:
                    res ^= x.out
            return res & mask_H

        W_half = [u & ~R[j] for u in U]
        r_theta = rk(pi_X_H(w << (2 * m)) for w in W_half)
        assert r_theta <= sigma_j
        assert n0 + n1 + n2 + 2 * r_theta <= dim_NZ

        # Zero-Projection Bound: U_j^0 = {u in U : pi_{G_j}(H * u) = 0}
        # Test each u in U_span by evaluating Group j on L_H x {u, u<<m}:
        u0_vecs = []
        for u in U_span:
            if all((pr.evaluate(J_all, 1 << ab, B) & mask_H) == 0 for ab in range(4) for B in (u, u << m)):
                u0_vecs.append(u)
        dim_Uj0 = rk(u0_vecs)
        assert dim_Uj0 - (K_tot - k_j) <= sigma_j

        # Satz 3 checks when sigma_j == 0:
        if sigma_j == 0:
            assert n0 + n1 + n2 == dim_NZ, "Satz 1B(2): N_Z = N_0 + N_1 + N_2 direct"
            g0 = rk(x.out & mask_H for x in S0)
            g1 = rk(x.out & mask_H for x in S1)
            g2 = rk(x.out & mask_H for x in S2)
            assert g0 + g1 + g2 == g_j
            assert g0 <= k_j and g1 <= k_j and g2 <= k_j
            assert g_j <= 3 * k_j
            if K_tot == t_dim:
                i_c, k_c = [c for c in range(3) if c != j]
                Z_ker = [u & R[k_c] for u in K_bases[i_c]] + [u & R[i_c] for u in K_bases[k_c]]
                W_half_b = vk5.lin_basis(W_half)
                for z_k in Z_ker:
                    for ab in range(4):
                        ov = pr.evaluate(J_all, 1 << ab, pr.beta(j, z_k, m))
                        assert (ov & mask_H) == 0
                        assert vk5.in_span(ov >> (2 * m), W_half_b), "Satz 1C confinement failed"

        # Satz 4A & 4B checks: compute Z_j^all, rk_left(F_j), dim W_col^(j), and rank-1 span in S_j!
        Y_cols = [c for c in range(m) if not ((R[j] >> c) & 1)]
        # Represent each F_j(., z) as a tuple of 4 H-outputs (A = 1, 2, 4, 8):
        # Encode into an integer of 4 * 2m bits:
        def F_vec(z_word: int) -> int:
            val = 0
            for ab in range(4):
                h_out = pr.evaluate(J_all, 1 << ab, pr.beta(j, z_word, m)) & mask_H
                val |= h_out << (ab * 2 * m)
            return val

        F_basis_vals = [F_vec(1 << c) for c in Y_cols]
        dim_Sj = rk(F_basis_vals)
        z_j = d_j - dim_Sj
        r_col = d_j + g_j - z_j

        # Verify rk_left(F_j) <= r_col - 1 (when g_j > 0; if g_j == 0, rk_left = 0 and r_col = 0):
        # Compute rk_left(F_j): rank of 4 vectors (F_j(1<<ab, e_c))_{c in Y_cols}:
        left_vecs = []
        for ab in range(4):
            lv = 0
            for idx_c, c in enumerate(Y_cols):
                h_out = pr.evaluate(J_all, 1 << ab, pr.beta(j, 1 << c, m)) & mask_H
                lv |= h_out << (idx_c * 2 * m)
            left_vecs.append(lv)
        rk_left = rk(left_vecs)
        if g_j > 0:
            assert rk_left <= r_col - 1, f"Satz 4A failed: rk_left={rk_left} > r_col-1={r_col-1}"
        else:
            assert rk_left == 0 and r_col == 0

        # Verify Satz 4B: rank-1 elements of S_j span dim >= r_col - (2^{g_j} - 1):
        # Enumerate all z in Y_j (small: d_j <= 5 -> <= 32 vectors!) and collect F_vec(z) with dim F_j(L_H, z) == 1:
        rk1_vecs = []
        for msk in range(1, 1 << d_j):
            zw = sum((1 << Y_cols[i]) for i in range(d_j) if (msk >> i) & 1)
            hs = [pr.evaluate(J_all, 1 << ab, pr.beta(j, zw, m)) & mask_H for ab in range(4)]
            if rk(hs) == 1:
                rk1_vecs.append(F_vec(zw))
        dim_rk1_span = rk(rk1_vecs)
        bound_4b = max(0, r_col - ((1 << g_j) - 1))
        assert dim_rk1_span >= bound_4b, f"Satz 4B failed: {dim_rk1_span} < {bound_4b}"

        print(
            f"  color {j}: d={d_j}, g={g_j}, k={k_j}, sig={sigma_j}, dim_NZ={dim_NZ}, "
            f"r_Theta={r_theta}, norm_graph={has_norm_graph}, dim_Uj0={dim_Uj0}, "
            f"z_all={z_j}, r_col={r_col}, rk_left={rk_left}<={max(0, r_col - 1)}, "
            f"rk1_span={dim_rk1_span}>={bound_4b}"
        )


def check_nondegenerate_models():
    print("\n=== 5. Non-degenerate outer model control checks (M1, M2, M3, M4) ===")
    m1, L1, R1, U1 = build_model_M1()
    check_all_theorems_on_model("M1 [r_Theta=1, dim_NZ=2, norm_graph]", m1, L1, R1, U1)

    m2, L2, R2, U2 = build_model_M2()
    check_all_theorems_on_model("M2 [sigma_2=0 with dim_NZ=1]", m2, L2, R2, U2)

    m3, L3, R3, U3 = build_model_M3()
    check_all_theorems_on_model("M3 [sigma_0=0, k_0=1, Z_0^ker!=0, dim_NZ=1]", m3, L3, R3, U3)

    m4, L4, R4, U4 = build_model_M4()
    check_all_theorems_on_model("M4 [K=1 < t=2, g_0=3 > 2k_0, norm_graph, N_Z!=0]", m4, L4, R4, U4)


# ---------------------------------------------------------------------------
# 6. Explicit F_3 counterexamples for Satz 3 (Claim 3.5) and Satz 4B
# ---------------------------------------------------------------------------
def check_f3_controls():
    print("\n=== 6. Explicit F_3 control checks (where F_2 is genuinely needed) ===")
    # (a) Satz 3 Claim 3.5: over F_3, K_j = F_3 has 3 distinct elements (0, 1, 2), so
    #     alpha_0(u*)=0, alpha_1(u*)=1, alpha_2(u*)=2 are pairwise distinct, achieving s_0=s_1=s_2=1!
    a0, a1, a2 = 0, 1, 2
    assert len({a0, a1, a2}) == 3
    print("  (a) Satz 3 Claim 3.5: over F_3, K_j = F_3 admits 3 pairwise distinct scalars (0, 1, 2),")
    print("      so alpha_1 != alpha_2, alpha_0 != alpha_2, alpha_0 != alpha_1 is solvable over F_3.")

    # (b) Satz 4B: over F_3, 4 rank-1 matrices (1, alpha_t) tensor h_t in F_3^4 tensor F_3^2
    #     with pairwise non-proportional h = [(1,0),(0,1),(1,1),(1,2)] (left-rank 3)
    #     produce a 2-dim space S = ker(H) containing ZERO rank-1 matrices (impossible over F_2 where 4 > 3)!
    h = [(1, 0), (0, 1), (1, 1), (1, 2)]
    b0 = [2, 2, 1, 0]
    b1 = [2, 1, 0, 1]
    alphas = [(1, 0, 0, 0), (0, 1, 0, 0), (0, 0, 1, 0)]
    V = [[h[t]] + [(alphas[a][t] * h[t][0] % 3, alphas[a][t] * h[t][1] % 3) for a in range(3)] for t in range(4)]

    def mat_rk_f3(M):
        c0 = tuple(M[r][0] for r in range(len(M)))
        c1 = tuple(M[r][1] for r in range(len(M)))
        if c0 == (0,) * len(M) and c1 == (0,) * len(M):
            return 0
        if c0 == (0,) * len(M) or c1 == (0,) * len(M):
            return 1
        for lam in (1, 2):
            if all((c0[r] * lam) % 3 == c1[r] for r in range(len(M))):
                return 1
        return 2

    ranks = set()
    for x, y in product(range(3), repeat=2):
        if x == 0 and y == 0:
            continue
        c = [(x * b0[t] + y * b1[t]) % 3 for t in range(4)]
        M = [[sum(c[t] * V[t][r][col] for t in range(4)) % 3 for col in range(2)] for r in range(4)]
        assert M[0] == [0, 0]
        ranks.add(mat_rk_f3(M))
    assert ranks == {2}
    print(f"  (b) Satz 4B: over F_3, 4 rank-1 matrices with h={h} (left-rank 3) produce a 2-dim")
    print(f"      space S in {{0}} x F_3^3 tensor F_3^2 with ALL 8 nonzero matrices of rank {ranks} (zero rank-1 matrices).")
    print("  (c) Satz 4A (rk_left(F_j) <= r_col - 1) holds over EVERY field (since Lambda(1,...,1) = 0).")


def main():
    check_profiles_and_approaches()
    check_miniature_m5_t2()
    check_nondegenerate_models()
    check_f3_controls()
    print("\nALL CHECKS PASSED.")


if __name__ == "__main__":
    main()
