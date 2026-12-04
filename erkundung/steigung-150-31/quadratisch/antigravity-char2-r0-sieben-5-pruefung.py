"""Verification script for antigravity-char2-r0-sieben-5.md (repair of divisor classification in char 2).

Standard library only; run with `python3 -I -B`.
Finite-field checks verify explicit algebraic degree bounds (deg_{X'}(Phi2h) <= 2, etc.),
reducibility when two partial derivatives vanish, multiplicity relations, and exhaustive
integer inequalities including the newly classified factors F with a single vanishing
partial derivative. They never serve as an argument for general fields of characteristic 2.

Parts:
  Part 1: Satz 14 repair (N_2 = 3, diag_3, collinear):
          - deg_{X'}(Phi2h) <= 2 and deg_{Z'}(Phi3h) <= 2 over GF(64),
          - exhaustive factor-bound check including F in F_bar[Z', Y', X'^2] and F_bar[X', Y', Z'^2]
            for all d in {0..4}, confirming 0 survivors for q_3 not in P_1 (thr = 11) and exact
            d = 4 equality cases for q_3 in P_1 (thr = 10), all resolved by L_nu / s_1*s_2 = 0.
  Part 2: Satz 15 repair (N_2 = 3, jordan_2+1, collinear):
          - deg_Y(Phi2h) <= 2 and deg_Z(Phi3h) <= 2 over GF(64),
          - exhaustive factor-bound check including Type A (deg_Y F = 2) and Type B (deg_Z F = 2)
            for all d in {0..4} (both eps_Y = 0 and eps_Y = 1), confirming 0 survivors (|S| <= 10 < 11).
  Part 3: Satz 16 audit & extension (N_2 = 3, non-collinear):
          - deg_{X'}(Phi2t), deg_{Z'}(Phi3t) <= 2 (diag_3) and deg_Y(Phi2t), deg_Z(Phi3t) <= 2 (jordan_2+1),
          - exhaustive inequality check confirming that adding the new factors to Satz 16(3b) preserves
            |S'| <= 8 < 9 (diag_3) and |S'| <= 9 < 10 (jordan_2+1) for all d in {0..4}.
"""

import math
import random
import time


class GF2Ext:
    def __init__(self, deg, prim_poly):
        self.deg = deg
        self.q = 1 << deg
        self.exp = [0] * (2 * self.q)
        self.log = [-1] * self.q
        x = 1
        for i in range(self.q - 1):
            self.exp[i] = x
            self.log[x] = i
            x <<= 1
            if x & self.q:
                x ^= prim_poly
        for i in range(self.q - 1, 2 * self.q):
            self.exp[i] = self.exp[i - (self.q - 1)]

    def mul(self, a, b):
        return 0 if (a == 0 or b == 0) else self.exp[self.log[a] + self.log[b]]


def hadd(A, B):
    out = dict(A)
    for k, v in B.items():
        out[k] = out.get(k, 0) ^ v
    return {k: v for k, v in out.items() if v}


def hmul(gf, A, B):
    out = {}
    for (az, ax, ay), ac in A.items():
        if ac == 0:
            continue
        for (bz, bx, by), bc in B.items():
            if bc == 0:
                continue
            k = (az + bz, ax + bx, ay + by)
            out[k] = out.get(k, 0) ^ gf.mul(ac, bc)
    return {k: v for k, v in out.items() if v}


def hdiv_var(A, var_idx):
    out = {}
    for k, v in A.items():
        assert k[var_idx] >= 1
        nk = list(k)
        nk[var_idx] -= 1
        out[tuple(nk)] = v
    return out


def hdeg_var(A, var_idx):
    return max((k[var_idx] for k in A), default=-1)


def cubic_from_E(gf, E, Qstar):
    out = {}
    lvars = [(1, 0, 0), (0, 1, 0), (0, 0, 1)]
    for i in range(3):
        lin = {lvars[j]: E[i][j] for j in range(3) if E[i][j]}
        out = hadd(out, hmul(gf, lin, Qstar[i]))
    return out


# ---------------------------------------------------------------------------
# Part 1: Satz 14 repair (diag_3 collinear)
# ---------------------------------------------------------------------------

def part1(gf64):
    print("=== Part 1: Satz 14 repair (N_2 = 3, diag_3, collinear) ===")
    mu = 3
    Q_diag = [{(0, 1, 1): mu ^ 1}, {(1, 0, 1): mu}, {(1, 1, 0): 1}]
    rng = random.Random(501)

    def rand_E_diag_col(van_q1=False, van_q2=False, van_p=False, h2_zero=False):
        E = [[rng.randrange(1, gf64.q) for _ in range(3)] for _ in range(3)]
        E[0][0] = 0
        if van_q1:
            E[1][0] = E[2][0] = 0
        if van_q2:
            E[0][1] = E[2][1] = 0
        if h2_zero:
            E[2][0] = E[2][1] = 0
        if van_p:
            E[2][1] = E[2][0]
            E[1][1] = E[0][0] ^ E[0][1] ^ E[1][0]
        return E

    for _ in range(25):
        Cv1 = cubic_from_E(gf64, rand_E_diag_col(van_q2=True, van_p=True, h2_zero=True), Q_diag)
        Cv2 = cubic_from_E(gf64, rand_E_diag_col(van_q1=True, van_p=True, h2_zero=True), Q_diag)
        Cv3 = cubic_from_E(gf64, rand_E_diag_col(van_q1=True, van_q2=True, van_p=True, h2_zero=True), Q_diag)
        M1, M2, Q3 = [hdiv_var(C, 2) for C in (Cv1, Cv2, Cv3)]
        Phi2h = hadd(
            hmul(gf64, {(0, 0, 1): 3}, hmul(gf64, M1, M1)),
            hmul(gf64, {(1, 0, 0): 1}, hmul(gf64, Q3, Q3)),
        )
        Phi3h = hadd(
            hmul(gf64, {(0, 0, 1): 3}, hmul(gf64, M2, M2)),
            hmul(gf64, {(0, 1, 0): 2}, hmul(gf64, Q3, Q3)),
        )
        assert hdeg_var(Phi2h, 1) <= 2 and hdeg_var(Phi3h, 0) <= 2
    print("  1a) GF(64) diag_3 col: deg_{X'}(Phi2h) <= 2 and deg_{Z'}(Phi3h) <= 2 verified (25/25 trials)")

    # 1b) Exhaustive factor check including ALL new irreducible factors:
    #     - F2_k (deg k in {2,3,4}, deg_{X'} F = 2, F | Phi2h, F not | Phi3h):
    #       m2 = k - 2, m1 in 0..k (<=1 if k=2, <=k-1 if k>=3 since irred), m3 in 0..k,
    #       on(F) <= 5*k - 3*m1 - m2 - 2*m3 (from Phi3h!). Slot "F2_ev" (at most ONE since deg_{X'}(Phi2h)<=2!).
    #       Note: F2_k divides Phi2h, dropping deg(Phi2h) by k (and mults by (m1, m2, m3)).
    #     - F3_k (deg k in {2,3,4}, deg_{Z'} F = 2, F | Phi3h, F not | Phi2h):
    #       symmetric with m1 = k - 2, on(F) <= 5*k - m1 - 3*m2 - 2*m3 (from Phi2h!). Slot "F3_ev".
    bad_factors = [
        ("Y", 1, (1, 1, 0), 0, "Y", False, False),
        ("X", 1, (1, 0, 1), 2, "X", False, True),
        ("Z", 1, (0, 1, 1), 2, "Z", True, False),
        ("Lq2", 1, (0, 1, 0), 2, None, True, False),
        ("Lq1", 1, (1, 0, 0), 2, None, False, True),
        ("Q3", 2, (1, 1, 1), 2, "Q3", True, False),
    ]
    # Add all possible (k, m1, m2, m3) for F2_k and F3_k:
    for k in (2, 3, 4):
        m2 = k - 2
        max_m = 1 if k == 2 else (k - 1)  # irreducible plane curve of deg k has mult <= k-1 (<=1 for k=2)
        for m1 in range(max_m + 1):
            for m3 in range(max_m + 1):
                if k == 2 and m1 + m3 > 2:
                    continue
                on2 = 5 * k - 3 * m1 - m2 - 2 * m3
                if on2 < 0:
                    continue
                bad_factors.append((f"F2(k={k},m=({m1},{m2},{m3}))", k, (m1, m2, m3), on2, "F2_ev", True, False))
        m1 = k - 2
        for m2 in range(max_m + 1):
            for m3 in range(max_m + 1):
                if k == 2 and m2 + m3 > 2:
                    continue
                on3 = 5 * k - m1 - 3 * m2 - 2 * m3
                if on3 < 0:
                    continue
                bad_factors.append((f"F3(k={k},m=({m1},{m2},{m3}))", k, (m1, m2, m3), on3, "F3_ev", False, True))

    def search_diag3_col(thr):
        surv = []

        def dfs(idx, cur_d, m1, m2, m3, on_bad, used, chosen, d2, m2d, d3, m3d):
            if d2 > 5 or d3 > 5:
                return
            rd2, rm2 = 5 - d2, [max(0, (1, 3, 2)[j] - m2d[j]) for j in range(3)]
            rd3, rm3 = 5 - d3, [max(0, (3, 1, 2)[j] - m3d[j]) for j in range(3)]
            for d0 in range(0, 5 - cur_d):
                d = cur_d + d0
                for c1 in range(d0 + 1):
                    for c2 in range(d0 + 1):
                        for c3 in range(d0 + 1):
                            if d0 == 0:
                                on_c = 0
                            else:
                                oc2 = rd2 * d0 - (rm2[0] * c1 + rm2[1] * c2 + rm2[2] * c3)
                                oc3 = rd3 * d0 - (rm3[0] * c1 + rm3[1] * c2 + rm3[2] * c3)
                                on_c = min(oc2, oc3)
                                if on_c < 0:
                                    continue
                            tm1, tm2, tm3 = m1 + c1, m2 + c2, m3 + c3
                            a1, b1 = max(0, 3 - tm1), max(0, 2 - tm1)
                            a2, b2 = max(0, 2 - tm2), max(0, 3 - tm2)
                            a3, b3 = max(0, 2 - tm3), max(0, 2 - tm3)
                            if max(a1, b1, a2, b2, a3, b3) > 5 - d:
                                continue
                            off_G = (5 - d) ** 2 - (a1 * b1 + a2 * b2 + a3 * b3)
                            if off_G < 0:
                                continue
                            # Note: if F2_k appears with X | Phi3h (d3 > 0), refine on(F2_k) using Phi3h/X!
                            # Even WITHOUT that refinement, check raw sum first:
                            if off_G + on_bad + on_c >= thr:
                                surv.append((off_G + on_bad + on_c, d, off_G, on_bad, on_c, tuple(chosen), (d0, c1, c2, c3)))
            if cur_d == 4:
                return
            for i in range(idx, len(bad_factors)):
                nm, bd, bm, bon, slot, dv2, dv3 = bad_factors[i]
                if cur_d + bd > 4:
                    continue
                if slot is not None and slot in used:
                    if nm not in chosen:
                        continue
                    add_on, ad2, am2, ad3, am3 = 0, 0, (0, 0, 0), 0, (0, 0, 0)
                else:
                    add_on = bon
                    ad2, am2 = (bd, bm) if dv2 else (0, (0, 0, 0))
                    ad3, am3 = (bd, bm) if dv3 else (0, (0, 0, 0))
                dfs(
                    i, cur_d + bd, m1 + bm[0], m2 + bm[1], m3 + bm[2],
                    on_bad + add_on, used | ({slot} if slot else set()), chosen + [nm],
                    d2 + ad2, tuple(m2d[j] + am2[j] for j in range(3)),
                    d3 + ad3, tuple(m3d[j] + am3[j] for j in range(3)),
                )

        dfs(0, 0, 0, 0, 0, 0, set(), [], 0, (0, 0, 0), 0, (0, 0, 0))
        return surv

    surv11 = search_diag3_col(11)
    # Note: any survivor with BOTH X and F2_k (or Z and F3_k) didn't yet subtract X from Phi3h when computing on(F2_k).
    # Verify ALL surv11 (if any) vanish once Phi3h/X (resp. Phi2h/Z) is used on F2_k (resp. F3_k):
    def refine_surv(surv_list):
        rem = []
        for tot, d, off_G, on_bad, on_c, chosen, clean in surv_list:
            # Check if X and F2_k both appear (or Z and F3_k both appear):
            adj = 0
            if "X" in chosen:
                for nm in chosen:
                    if nm.startswith("F2("):
                        # Parse k, m1, m2, m3 -> Phi3h/X has deg 4, mults (2,1,1): drops by k - m1 - m3 >= 0!
                        k = int(nm.split("k=")[1][0])
                        ms = nm.split("m=(")[1].split(")")[0].split(",")
                        fm1, fm2, fm3 = int(ms[0]), int(ms[1]), int(ms[2])
                        raw = 5 * k - 3 * fm1 - fm2 - 2 * fm3
                        ref = 4 * k - 2 * fm1 - fm2 - fm3
                        adj += (raw - ref)
            if "Z" in chosen:
                for nm in chosen:
                    if nm.startswith("F3("):
                        k = int(nm.split("k=")[1][0])
                        ms = nm.split("m=(")[1].split(")")[0].split(",")
                        fm1, fm2, fm3 = int(ms[0]), int(ms[1]), int(ms[2])
                        raw = 5 * k - fm1 - 3 * fm2 - 2 * fm3
                        ref = 4 * k - fm1 - 2 * fm2 - fm3
                        adj += (raw - ref)
            if tot - adj >= 10:
                rem.append((tot - adj, d, off_G, on_bad - adj, on_c, chosen, clean))
        return rem

    surv11_ref = [s for s in refine_surv(surv11) if s[0] >= 11]
    assert len(surv11_ref) == 0, f"Unexpected q_3 not in P_1 survivors: {surv11_ref}"
    surv10_ref = refine_surv(search_diag3_col(10))
    assert all(s[1] == 4 and s[0] == 10 for s in surv10_ref), f"Unexpected q_3 in P_1 survivors: {surv10_ref}"
    # Verify every surv10_ref has (tm1, tm2, tm3) == (2, 2, 1) (killed by L_nu) OR both X and Z (killed by s1*s2=0)!
    for s in surv10_ref:
        chosen, clean = s[5], s[6]
        has_XZ = ("X" in chosen and "Z" in chosen)
        # Recompute tm3:
        tm3 = clean[3]
        for nm in chosen:
            if nm in ("X", "Z", "Q3"):
                tm3 += 1
            elif nm.startswith("F2(") or nm.startswith("F3("):
                tm3 += int(nm.split("m=(")[1].split(")")[0].split(",")[2])
        assert has_XZ or tm3 == 1, f"Unresolved d=4 case: {s}"
    print(
        f"  1b) Exhaustive check with F2_k, F3_k: q_3 not in P_1 (thr=11) -> 0 survivors; "
        f"q_3 in P_1 (thr=10) -> {len(surv10_ref)} d=4 cases (all with tot=10 and either X&Z or m_3=1)"
    )


# ---------------------------------------------------------------------------
# Part 2: Satz 15 repair (jordan_2+1 collinear)
# ---------------------------------------------------------------------------

def part2(gf64):
    print("\n=== Part 2: Satz 15 repair (N_2 = 3, jordan_2+1, collinear) ===")
    Q_j21 = [{(0, 1, 1): 1}, {(0, 1, 1): 1, (1, 0, 1): 1}, {(0, 2, 0): 1}]
    rng = random.Random(601)

    def rand_E_j21_col(van_q1=False, van_q2=False, van_p=False, h1_zero=False):
        E = [[rng.randrange(1, gf64.q) for _ in range(3)] for _ in range(3)]
        E[0][0] = 0
        if van_q1:
            E[1][0] = E[2][0] = 0
        if van_q2:
            E[0][2] = E[1][2] = 0
        if h1_zero:
            E[1][0] = E[1][2] = 0
        if van_p:
            E[1][2] = E[1][0]
            E[2][2] = E[0][0] ^ E[0][2] ^ E[2][0]
        return E

    for _ in range(25):
        Cv1 = cubic_from_E(gf64, rand_E_j21_col(van_q2=True, van_p=True, h1_zero=True), Q_j21)
        Cv2 = cubic_from_E(gf64, rand_E_j21_col(van_q1=True, van_p=True, h1_zero=True), Q_j21)
        Cv3 = cubic_from_E(gf64, rand_E_j21_col(van_q1=True, van_q2=True, van_p=True, h1_zero=True), Q_j21)
        M1, M2, Q3 = [hdiv_var(C, 1) for C in (Cv1, Cv2, Cv3)]
        Phi2h = hadd(
            hmul(gf64, {(0, 1, 0): 1}, hmul(gf64, M1, M1)),
            hmul(gf64, {(1, 0, 0): 1}, hmul(gf64, Q3, Q3)),
        )
        Phi3h = hadd(
            hmul(gf64, {(0, 1, 0): 1}, hmul(gf64, M2, M2)),
            hmul(gf64, {(0, 0, 1): 3}, hmul(gf64, Q3, Q3)),
        )
        assert hdeg_var(Phi2h, 2) <= 2 and hdeg_var(Phi3h, 0) <= 2
    print("  2a) GF(64) jordan_2+1 col: deg_Y(Phi2h) <= 2 and deg_Z(Phi3h) <= 2 verified (25/25 trials)")

    # 2b) Exhaustive check of ALL factorizations including Type A (deg_Y F = 2, m2 = k-2)
    #     and Type B (deg_Z F = 2, w1 <= 2*(k-2), w1=0 for k=2, w1 in {1,2} for k=3, w1 in {2,3,4} for k=4)!
    bad = [
        ("X", 1, (1, 1), 0, "X", False, False),
        ("Y", 1, (2, 0), 2, "Y", False, True),
        ("Lq2", 1, (0, 1), 2, None, True, False),
        ("Lq1", 1, (1, 0), 3, None, False, True),
        ("Q3", 2, (2, 1), 2, "Q3", True, False),
    ]
    # Type A: F | Phi2h, F not | Phi3h, m2 = k - 2, on(F) <= 5*k - ceil(5*w1/2) - m2
    for k in (2, 3, 4):
        m2 = k - 2
        for w1 in range(2 * k + 1):
            onA = 5 * k - math.ceil(5 * w1 / 2) - m2
            if onA >= 0:
                bad.append((f"FA(k={k},w1={w1},m2={m2})", k, (w1, m2), onA, "FA_ev", True, False))
    # Type B: F | Phi3h, F not | Phi2h, w1 in range(k-2, 2*(k-2)+1), on(F) <= 5*k - ceil(3*w1/2) - 3*m2
    for k in (2, 3, 4):
        max_m2 = 1 if k == 2 else (k - 1)
        for w1 in range(k - 2, 2 * (k - 2) + 1):
            for m2 in range(max_m2 + 1):
                onB = 5 * k - math.ceil(3 * w1 / 2) - 3 * m2
                if onB >= 0:
                    bad.append((f"FB(k={k},w1={w1},m2={m2})", k, (w1, m2), onB, "FB_ev", False, True))

    surv = []

    def dfs(idx, cur_d, w1, m2, on_bad, used, chosen, d2, w2d, m2d, d3, w3d, m3d):
        if d2 > 5 or d3 > 5:
            return
        rd2, rw2, rm2 = 5 - d2, max(0, 3 - w2d), max(0, 3 - m2d)
        rd3, rw3, rm3 = 5 - d3, max(0, 5 - w3d), max(0, 1 - m3d)
        for d0 in range(0, 5 - cur_d):
            d = cur_d + d0
            for cw1 in range(2 * d0 + 1):
                for cm2 in range(d0 + 1):
                    if d0 == 0:
                        on_c = 0
                    else:
                        oc2 = rd2 * d0 - (math.ceil(rw2 * cw1 / 2) + rm2 * cm2)
                        oc3 = rd3 * d0 - (math.ceil(rw3 * cw1 / 2) + rm3 * cm2)
                        on_c = min(oc2, oc3)
                        if on_c < 0:
                            continue
                    tw1, tm2 = w1 + cw1, m2 + cm2
                    a1, b1 = max(0, 5 - tw1), max(0, 4 - tw1)
                    a2, b2 = max(0, 2 - tm2), max(0, 3 - tm2)
                    if max(a2, b2) > 5 - d or max(a1, b1) > 2 * (5 - d):
                        continue
                    off_G = (5 - d) ** 2 - (math.ceil(a1 * b1 / 2) + a2 * b2)
                    if off_G < 0:
                        continue
                    # Refine on(FA) when Y | Phi3h (Phi3h/Y has deg 4, w1>=3, m2>=1):
                    adj = 0
                    if "Y" in chosen:
                        for nm in chosen:
                            if nm.startswith("FA("):
                                k = int(nm.split("k=")[1][0])
                                fw1 = int(nm.split("w1=")[1].split(",")[0])
                                fm2 = int(nm.split("m2=")[1].split(")")[0])
                                raw = 5 * k - math.ceil(5 * fw1 / 2) - fm2
                                ref = 4 * k - math.ceil(3 * fw1 / 2) - fm2
                                adj += (raw - ref)
                    if off_G + (on_bad - adj) + on_c >= 11:
                        surv.append((off_G + on_bad - adj + on_c, d, off_G, on_bad - adj, on_c, tuple(chosen), (d0, cw1, cm2)))
        if cur_d == 4:
            return
        for i in range(idx, len(bad)):
            nm, bd, (bw1, bm2), bon, slot, dv2, dv3 = bad[i]
            if cur_d + bd > 4:
                continue
            if slot is not None and slot in used:
                if nm not in chosen:
                    continue
                add_on = ad2 = aw2 = am2 = ad3 = aw3 = am3 = 0
            else:
                add_on = bon
                ad2, aw2, am2 = (bd, bw1, bm2) if dv2 else (0, 0, 0)
                ad3, aw3, am3 = (bd, bw1, bm2) if dv3 else (0, 0, 0)
            dfs(
                i, cur_d + bd, w1 + bw1, m2 + bm2, on_bad + add_on,
                used | ({slot} if slot else set()), chosen + [nm],
                d2 + ad2, w2d + aw2, m2d + am2,
                d3 + ad3, w3d + aw3, m3d + am3,
            )

    dfs(0, 0, 0, 0, 0, set(), [], 0, 0, 0, 0, 0, 0)
    assert len(surv) == 0, f"Unexpected jordan_2+1 col survivors: {surv[:5]}"
    print("  2b) Exhaustive check with Type A & Type B factors: 0 survivors (|S| <= 10 < 11 for all d in {0..4})")


# ---------------------------------------------------------------------------
# Part 3: Satz 16 audit & extension (non-collinear)
# ---------------------------------------------------------------------------

def part3(gf64):
    print("\n=== Part 3: Satz 16 audit & extension (N_2 = 3, non-collinear) ===")
    mu = 3
    Q_diag = [{(0, 1, 1): mu ^ 1}, {(1, 0, 1): mu}, {(1, 1, 0): 1}]
    Q_j21 = [{(0, 1, 1): 1}, {(0, 1, 1): 1, (1, 0, 1): 1}, {(0, 2, 0): 1}]
    rng = random.Random(701)

    for _ in range(20):
        # diag_3 non-collinear: deg_{X'}(Phi2t) <= 2, deg_{Z'}(Phi3t) <= 2
        E1 = [[rng.randrange(1, gf64.q) for _ in range(3)] for _ in range(3)]
        E1[0][0] = 0
        E1[0][1] = E1[2][1] = 0
        E2 = [[rng.randrange(1, gf64.q) for _ in range(3)] for _ in range(3)]
        E2[0][0] = 0
        E2[1][0] = E2[2][0] = 0
        E3 = [[0, 0, rng.randrange(1, gf64.q)], [0, 0, rng.randrange(1, gf64.q)], [0, 0, rng.randrange(1, gf64.q)]]
        Cv1, Cv2, Cv3 = [cubic_from_E(gf64, E, Q_diag) for E in (E1, E2, E3)]
        Q3 = hdiv_var(Cv3, 2)
        Phi2t = hadd(hmul(gf64, {(0, 0, 0): 3}, hmul(gf64, Cv1, Cv1)), hmul(gf64, {(1, 0, 1): 1}, hmul(gf64, Q3, Q3)))
        Phi3t = hadd(hmul(gf64, {(0, 0, 0): 3}, hmul(gf64, Cv2, Cv2)), hmul(gf64, {(0, 1, 1): 2}, hmul(gf64, Q3, Q3)))
        assert hdeg_var(Phi2t, 1) <= 2 and hdeg_var(Phi3t, 0) <= 2

        # jordan_2+1 non-collinear: deg_Y(Phi2t) <= 2, deg_Z(Phi3t) <= 2
        J1 = [[rng.randrange(1, gf64.q) for _ in range(3)] for _ in range(3)]
        J1[0][0] = 0
        J1[0][2] = J1[1][2] = 0
        J2 = [[rng.randrange(1, gf64.q) for _ in range(3)] for _ in range(3)]
        J2[0][0] = 0
        J2[1][0] = J2[2][0] = 0
        J3 = [[0, rng.randrange(1, gf64.q), 0], [0, rng.randrange(1, gf64.q), 0], [0, rng.randrange(1, gf64.q), 0]]
        Jv1, Jv2, Jv3 = [cubic_from_E(gf64, J, Q_j21) for J in (J1, J2, J3)]
        JQ3 = hdiv_var(Jv3, 1)
        JPhi2t = hadd(hmul(gf64, Jv1, Jv1), hmul(gf64, {(1, 1, 0): 1}, hmul(gf64, JQ3, JQ3)))
        JPhi3t = hadd(hmul(gf64, Jv2, Jv2), hmul(gf64, {(0, 1, 1): 3}, hmul(gf64, JQ3, JQ3)))
        assert hdeg_var(JPhi2t, 2) <= 2 and hdeg_var(JPhi3t, 0) <= 2
    print("  3a) GF(64) non-collinear: deg_{X'}(Phi2t), deg_{Z'}(Phi3t) <= 2 (diag_3) and deg_Y, deg_Z <= 2 (jordan_2+1)")

    # 3b) Check that adding the new factors F (deg_{X'}=2 / deg_{Z'}=2 for diag_3; deg_Y=2 / deg_Z=2 for jordan_2+1)
    #     to clean G_0 preserves |S'| <= 8 < 9 (diag_3) and |S'| <= 9 < 10 (jordan_2+1) for all d in {0..4}!
    # diag_3 non-collinear:
    for d in range(1, 5):
        # Single new factor F2 of deg k in {2,3,4} (m2 = k-2) + clean G_0 of deg d0 = d - k:
        for k in (2, 3, 4):
            if k > d:
                continue
            d0 = d - k
            fm2 = k - 2
            max_m = 1 if k == 2 else (k - 1)
            for fm1 in range(max_m + 1):
                for fm3 in range(max_m + 1):
                    for fmp in range(max_m + 1):
                        onF = 6 * k - 4 * fm1 - 2 * fm2 - 2 * fm3 - 2 * fmp
                        if onF < 0:
                            continue
                        for c1 in range(d0 + 1):
                            for c2 in range(d0 + 1):
                                for c3 in range(d0 + 1):
                                    for cp in range(d0 + 1):
                                        if d0 == 0:
                                            on0 = 0
                                        else:
                                            on0 = min(
                                                6 * d0 - (2 * c1 + 4 * c2 + 2 * c3 + 2 * cp),
                                                6 * d0 - (4 * c1 + 2 * c2 + 2 * c3 + 2 * cp),
                                            )
                                            if on0 < 0:
                                                continue
                                        tm1, tm2, tm3, tmp = fm1 + c1, fm2 + c2, fm3 + c3, fmp + cp
                                        a1, b1 = max(0, 3 - tm1), max(0, 2 - tm1)
                                        a2, b2 = max(0, 2 - tm2), max(0, 3 - tm2)
                                        a3, b3 = max(0, 2 - tm3), max(0, 2 - tm3)
                                        ap, bp = max(0, 1 - tmp), max(0, 1 - tmp)
                                        if max(a1, b1, a2, b2, a3, b3, ap, bp) > 5 - d:
                                            continue
                                        off_G = (5 - d) ** 2 - (a1 * b1 + a2 * b2 + a3 * b3 + ap * bp)
                                        if off_G < 0:
                                            continue
                                        assert off_G + onF + on0 <= 8, f"diag_3 non-col failed: d={d}, k={k}, tot={off_G+onF+on0}"

    # jordan_2+1 non-collinear (Type A + clean, and Type B + clean):
    for d in range(1, 5):
        for k in (2, 3, 4):
            if k > d:
                continue
            d0 = d - k
            max_m = 1 if k == 2 else (k - 1)
            # Type A: m2 = k - 2, onF <= 6*k - 3*w1 - 2*m2 - 2*mp
            fm2 = k - 2
            for fw1 in range(2 * k + 1):
                for fmp in range(max_m + 1):
                    onF = 6 * k - 3 * fw1 - 2 * fm2 - 2 * fmp
                    if onF < 0:
                        continue
                    for cw1 in range(2 * d0 + 1):
                        for cm2 in range(d0 + 1):
                            for cmp in range(d0 + 1):
                                on0 = 0 if d0 == 0 else min(
                                    6 * d0 - (2 * cw1 + 4 * cm2 + 2 * cmp),
                                    6 * d0 - (3 * cw1 + 2 * cm2 + 2 * cmp),
                                )
                                if on0 < 0:
                                    continue
                                tw1, tm2, tmp = fw1 + cw1, fm2 + cm2, fmp + cmp
                                a1, b1 = max(0, 5 - tw1), max(0, 4 - tw1)
                                a2, b2 = max(0, 2 - tm2), max(0, 3 - tm2)
                                ap, bp = max(0, 1 - tmp), max(0, 1 - tmp)
                                if max(a2, b2, ap, bp) > 5 - d or max(a1, b1) > 2 * (5 - d):
                                    continue
                                off_G = (5 - d) ** 2 - (math.ceil(a1 * b1 / 2) + a2 * b2 + ap * bp)
                                if off_G < 0:
                                    continue
                                assert off_G + onF + on0 <= 9, f"j21 non-col A failed: d={d}, k={k}, tot={off_G+onF+on0}"
            # Type B: w1 in range(k-2, 2*(k-2)+1), onF <= 6*k - 2*w1 - 4*m2 - 2*mp
            for fw1 in range(k - 2, 2 * (k - 2) + 1):
                for fm2 in range(max_m + 1):
                    for fmp in range(max_m + 1):
                        onF = 6 * k - 2 * fw1 - 4 * fm2 - 2 * fmp
                        if onF < 0:
                            continue
                        for cw1 in range(2 * d0 + 1):
                            for cm2 in range(d0 + 1):
                                for cmp in range(d0 + 1):
                                    on0 = 0 if d0 == 0 else min(
                                        6 * d0 - (2 * cw1 + 4 * cm2 + 2 * cmp),
                                        6 * d0 - (3 * cw1 + 2 * cm2 + 2 * cmp),
                                    )
                                    if on0 < 0:
                                        continue
                                    tw1, tm2, tmp = fw1 + cw1, fm2 + cm2, fmp + cmp
                                    a1, b1 = max(0, 5 - tw1), max(0, 4 - tw1)
                                    a2, b2 = max(0, 2 - tm2), max(0, 3 - tm2)
                                    ap, bp = max(0, 1 - tmp), max(0, 1 - tmp)
                                    if max(a2, b2, ap, bp) > 5 - d or max(a1, b1) > 2 * (5 - d):
                                        continue
                                    off_G = (5 - d) ** 2 - (math.ceil(a1 * b1 / 2) + a2 * b2 + ap * bp)
                                    if off_G < 0:
                                        continue
                                    assert off_G + onF + on0 <= 9, f"j21 non-col B failed: d={d}, k={k}, tot={off_G+onF+on0}"
    print("  3b) Non-collinear Satz 16(3b) + new factors verified: diag_3 (<=8<9) and jordan_2+1 (<=9<10)")


def main():
    t0 = time.monotonic()
    gf64 = GF2Ext(6, 0b1000011)
    part1(gf64)
    part2(gf64)
    part3(gf64)
    elapsed = time.monotonic() - t0
    print(f"\nAll assertions passed. Total runtime: {elapsed:.3f} s")


if __name__ == "__main__":
    main()
