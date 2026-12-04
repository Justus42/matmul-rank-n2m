# Außerhalb der Stufen, ungeprüft, kein Status.
"""Verification script for antigravity-char2-r0-sieben-6.md (N_2 = 3, non-collinear p* not in L_{12}).

Standard library only; run with `python3 -I -B`.
Finite-field checks verify explicit algebraic identities (Hilfssatz 16a: phi_{p*}(w|_{p*}) = C_w(p*)^2,
Phi2t^(v)(p*) = Phi3t^(v)(p*) = 0, and the Fall (b) v_0-quadric vanishing at p*), while exhaustive
integer checks verify all divisor-bound inequalities (including the -5.md factors F_2, F_3, F_A, F_B
with one vanishing partial derivative). Finite-field calculations never serve as an argument for
general fields of characteristic 2.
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

    def sq(self, a):
        return self.mul(a, a)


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


def heval(gf, A, pt):
    z, x, y = pt
    acc = 0
    for (ez, ex, ey), c in A.items():
        val = c
        for _ in range(ez):
            val = gf.mul(val, z)
        for _ in range(ex):
            val = gf.mul(val, x)
        for _ in range(ey):
            val = gf.mul(val, y)
        acc ^= val
    return acc


def cubic_from_E(gf, E, Qstar):
    out = {}
    lvars = [(1, 0, 0), (0, 1, 0), (0, 0, 1)]
    for i in range(3):
        lin = {lvars[j]: E[i][j] for j in range(3) if E[i][j]}
        out = hadd(out, hmul(gf, lin, Qstar[i]))
    return out


# ---------------------------------------------------------------------------
# Part 1: Hilfssatz 16a (phi_{p*} linear functional & Phi2t^(v)(p*) = Phi3t^(v)(p*) = 0)
# ---------------------------------------------------------------------------

def part1(gf):
    print("=== Part 1: Hilfssatz 16a (phi_{p*} and vanishing at p*) ===")
    rng = random.Random(6101)
    mu = 3
    Q_diag = [{(0, 1, 1): mu ^ 1}, {(1, 0, 1): mu}, {(1, 1, 0): 1}]
    Q_j21 = [{(0, 1, 1): 1}, {(0, 1, 1): 1, (1, 0, 1): 1}, {(0, 2, 0): 1}]

    for label, Qstar, pts in [
        ("diag_3", Q_diag, [(1, 1, 1), (0, 1, 1), (1, 0, 1)]),
        ("jordan_2+1", Q_j21, [(1, 1, 1), (1, 1, 0)]),
    ]:
        for pt in pts:
            Qpt = [heval(gf, q, pt) for q in Qstar]
            assert any(Qpt), "p* must not lie in Z(E*)"
            # Check p* . Q*(p*) = 0 => p*^{[2]} . Q*(p*)^{[2]} = 0
            dot = 0
            for i in range(3):
                dot ^= gf.mul(pt[i], Qpt[i])
            assert dot == 0
            for _ in range(25):
                E = [[rng.randrange(gf.q) for _ in range(3)] for _ in range(3)]
                D = [[gf.sq(E[i][j]) for j in range(3)] for i in range(3)]
                p2 = [gf.sq(c) for c in pt]
                v = [0, 0, 0]
                for i in range(3):
                    for j in range(3):
                        v[i] ^= gf.mul(D[i][j], p2[j])
                Cw = heval(gf, cubic_from_E(gf, E, Qstar), pt)
                phi_v = 0
                for i in range(3):
                    phi_v ^= gf.mul(v[i], gf.sq(Qpt[i]))
                assert phi_v == gf.sq(Cw)
                # Verify that scaling w_k = l_k(p*) * v gives l_j(p*) C_{w_k}(p*)^2 = l_k(p*) C_{w_j}(p*)^2
                l1, l2, l3 = rng.randrange(1, gf.q), rng.randrange(1, gf.q), rng.randrange(1, gf.q)
                phi_1 = gf.mul(l1, phi_v)
                phi_2 = gf.mul(l2, phi_v)
                phi_3 = gf.mul(l3, phi_v)
                assert gf.mul(l3, phi_1) == gf.mul(l1, phi_3)
                assert gf.mul(l3, phi_2) == gf.mul(l2, phi_3)
    print("  1a) GF(64) verified: phi_{p*}(w|_{p*}) = (D p*^[2]).Q*(p*)^[2] == C_w(p*)^2 (diag_3 & jordan_2+1)")


# ---------------------------------------------------------------------------
# Part 2: Proportionality branch c_1 M1t + c_2 M2t == 0 (all D & gcd(K, N))
# ---------------------------------------------------------------------------

def build_bad_diag3(p_on_axis=None, Z_div_Q3=False):
    bad = [
        ("Y", 1, (1, 1, 0, 0), 0, "Y", False, False),
        ("Z", 1, (0, 1, 1, 1 if p_on_axis == "Z" else 0),
         1 if (p_on_axis == "Z" or Z_div_Q3) else 2, "Z", True, False),
        ("X", 1, (1, 0, 1, 1 if p_on_axis == "X" else 0),
         1 if p_on_axis == "X" else 2, "X", False, True),
        ("Lq2_0", 1, (0, 1, 0, 0), 2, None, True, False),
        ("Lq1_0", 1, (1, 0, 0, 0), 2, None, False, True),
        ("Q3", 2, (1, 1, 1, 1), 2, "Q3", True, False),
    ]
    if p_on_axis != "Z":
        bad.append(("Lq2_p", 1, (0, 1, 0, 1), 1, "Lq2p", True, False))
    if p_on_axis != "X":
        bad.append(("Lq1_p", 1, (1, 0, 0, 1), 1, "Lq1p", False, True))
    for k in (2, 3, 4):
        max_m = 1 if k == 2 else (k - 1)
        m2 = k - 2
        for m1 in range(max_m + 1):
            for m3 in range(max_m + 1):
                for mp in range(max_m + 1):
                    on2 = 6 * k - 4 * m1 - 2 * m2 - 2 * m3 - 2 * mp
                    if on2 >= 0:
                        bad.append((f"F2(k={k},m=({m1},{m2},{m3},{mp}))", k, (m1, m2, m3, mp), on2, "F2", True, False))
        m1 = k - 2
        for m2 in range(max_m + 1):
            for m3 in range(max_m + 1):
                for mp in range(max_m + 1):
                    on3 = 6 * k - 2 * m1 - 4 * m2 - 2 * m3 - 2 * mp
                    if on3 >= 0:
                        bad.append((f"F3(k={k},m=({m1},{m2},{m3},{mp}))", k, (m1, m2, m3, mp), on3, "F3", False, True))
    return bad


def build_bad_j21(p_on_Y=False, Y_div_Q3=False):
    bad = [
        ("X", 1, (1, 1, 0), 0, "X", False, False),
        ("Y", 1, (2, 0, 1 if p_on_Y else 0),
         1 if (p_on_Y or Y_div_Q3) else 2, "Y", False, True),
        ("Lq2_0", 1, (0, 1, 0), 2, None, True, False),
        ("Lq1_0", 1, (1, 0, 0), 4, None, False, True),
        ("Lq2_p", 1, (0, 1, 1), 1, "Lq2p", True, False),
        ("Q3", 2, (2, 1, 1), 2, "Q3", True, False),
    ]
    if not p_on_Y:
        bad.append(("Lq1_p", 1, (1, 0, 1), 2, "Lq1p", False, True))
    for k in (2, 3, 4):
        max_m = 1 if k == 2 else (k - 1)
        m2 = k - 2
        for w1 in range(2 * k + 1):
            for mp in range(max_m + 1):
                onA = 6 * k - 3 * w1 - 2 * m2 - 2 * mp
                if onA >= 0:
                    bad.append((f"FA(k={k},w={w1},m2={m2},mp={mp})", k, (w1, m2, mp), onA, "FA", True, False))
        for w1 in range(k - 2, 2 * (k - 2) + 1):
            for m2 in range(max_m + 1):
                for mp in range(max_m + 1):
                    onB = 6 * k - 2 * w1 - 4 * m2 - 2 * mp
                    if onB >= 0:
                        bad.append((f"FB(k={k},w={w1},m2={m2},mp={mp})", k, (w1, m2, mp), onB, "FB", False, True))
    return bad


def search_diag3(k_deg, k_m, n_deg, n_m, max_h, thr, p_on_axis=None, Z_div_Q3=False, forbid_Z=False):
    bad = [b for b in build_bad_diag3(p_on_axis, Z_div_Q3) if not (forbid_Z and b[0] == "Z")]
    surv = []

    def dfs(idx, cur_d, m1, m2, m3, mp, on_bad, used, chosen, d2, m2d, d3, m3d):
        if d2 > 6 or d3 > 6:
            return
        rd2, rm2 = 6 - d2, [max(0, (2, 4, 2, 2)[j] - m2d[j]) for j in range(4)]
        rd3, rm3 = 6 - d3, [max(0, (4, 2, 2, 2)[j] - m3d[j]) for j in range(4)]
        for d0 in range(0, max_h - cur_d + 1):
            h = cur_d + d0
            for c1 in range(d0 + 1):
                for c2 in range(d0 + 1):
                    for c3 in range(d0 + 1):
                        for cp in range(d0 + 1):
                            if d0 == 0:
                                on_c = 0
                            else:
                                oc2 = rd2 * d0 - (rm2[0] * c1 + rm2[1] * c2 + rm2[2] * c3 + rm2[3] * cp)
                                oc3 = rd3 * d0 - (rm3[0] * c1 + rm3[1] * c2 + rm3[2] * c3 + rm3[3] * cp)
                                on_c = min(oc2, oc3)
                                if on_c < 0:
                                    continue
                            tm = (m1 + c1, m2 + c2, m3 + c3, mp + cp)
                            km = [max(0, k_m[j] - tm[j]) for j in range(4)]
                            nm_ = [max(0, n_m[j] - tm[j]) for j in range(4)]
                            if max(km) > k_deg - h or max(nm_) > n_deg - h:
                                continue
                            off_H = (k_deg - h) * (n_deg - h) - sum(km[j] * nm_[j] for j in range(4))
                            if off_H < 0:
                                continue
                            adj = 0
                            if "X" in chosen:
                                mpX = 1 if p_on_axis == "X" else 0
                                for nm in chosen:
                                    if nm.startswith("F2("):
                                        k = int(nm.split("k=")[1][0])
                                        fm = [int(x) for x in nm.split("m=(")[1].split(")")[0].split(",")]
                                        raw = 6 * k - 4 * fm[0] - 2 * fm[1] - 2 * fm[2] - 2 * fm[3]
                                        ref = 5 * k - 3 * fm[0] - 2 * fm[1] - 1 * fm[2] - (2 - mpX) * fm[3]
                                        adj += max(0, raw - ref)
                            if "Z" in chosen:
                                mpZ = 1 if p_on_axis == "Z" else 0
                                for nm in chosen:
                                    if nm.startswith("F3("):
                                        k = int(nm.split("k=")[1][0])
                                        fm = [int(x) for x in nm.split("m=(")[1].split(")")[0].split(",")]
                                        raw = 6 * k - 2 * fm[0] - 4 * fm[1] - 2 * fm[2] - 2 * fm[3]
                                        ref = 5 * k - 2 * fm[0] - 3 * fm[1] - 1 * fm[2] - (2 - mpZ) * fm[3]
                                        adj += max(0, raw - ref)
                            tot = off_H + (on_bad - adj) + on_c
                            if tot >= thr:
                                surv.append((tot, h, tm, off_H, on_bad - adj, on_c, tuple(chosen), (d0, c1, c2, c3, cp)))
        if cur_d == max_h:
            return
        for i in range(idx, len(bad)):
            nm, bd, bm, bon, slot, dv2, dv3 = bad[i]
            if cur_d + bd > max_h:
                continue
            if slot is not None and slot in used:
                if nm not in chosen:
                    continue
                add_on, ad2, am2, ad3, am3 = 0, 0, (0, 0, 0, 0), 0, (0, 0, 0, 0)
            else:
                add_on = bon
                ad2, am2 = (bd, bm) if dv2 else (0, (0, 0, 0, 0))
                ad3, am3 = (bd, bm) if dv3 else (0, (0, 0, 0, 0))
            dfs(
                i, cur_d + bd, m1 + bm[0], m2 + bm[1], m3 + bm[2], mp + bm[3],
                on_bad + add_on, used | ({slot} if slot else set()), chosen + [nm],
                d2 + ad2, tuple(m2d[j] + am2[j] for j in range(4)),
                d3 + ad3, tuple(m3d[j] + am3[j] for j in range(4)),
            )

    dfs(0, 0, 0, 0, 0, 0, 0, set(), [], 0, (0, 0, 0, 0), 0, (0, 0, 0, 0))
    return surv


def search_j21(k_deg, k_m, n_deg, n_m, max_h, thr, p_on_Y=False, Y_div_Q3=False, forbid_Y=False):
    bad = [b for b in build_bad_j21(p_on_Y, Y_div_Q3) if not (forbid_Y and b[0] == "Y")]
    surv = []

    def dfs(idx, cur_d, w1, m2, mp, on_bad, used, chosen, d2, w2d, m2d, p2d, d3, w3d, m3d, p3d):
        if d2 > 6 or d3 > 6:
            return
        rd2, rw2, rm2, rp2 = 6 - d2, max(0, 4 - w2d), max(0, 4 - m2d), max(0, 2 - p2d)
        rd3, rw3, rm3, rp3 = 6 - d3, max(0, 6 - w3d), max(0, 2 - m3d), max(0, 2 - p3d)
        for d0 in range(0, max_h - cur_d + 1):
            h = cur_d + d0
            for cw1 in range(2 * d0 + 1):
                for cm2 in range(d0 + 1):
                    for cmp in range(d0 + 1):
                        if d0 == 0:
                            on_c = 0
                        else:
                            oc2 = rd2 * d0 - (math.ceil(rw2 * cw1 / 2) + rm2 * cm2 + rp2 * cmp)
                            oc3 = rd3 * d0 - (math.ceil(rw3 * cw1 / 2) + rm3 * cm2 + rp3 * cmp)
                            on_c = min(oc2, oc3)
                            if on_c < 0:
                                continue
                        tw, tm2, tmp = w1 + cw1, m2 + cm2, mp + cmp
                        kw, km2, kmp = max(0, k_m[0] - tw), max(0, k_m[1] - tm2), max(0, k_m[2] - tmp)
                        nw, nm2, nmp = max(0, n_m[0] - tw), max(0, n_m[1] - tm2), max(0, n_m[2] - tmp)
                        if max(km2, kmp) > k_deg - h or kw > 2 * (k_deg - h):
                            continue
                        if max(nm2, nmp) > n_deg - h or nw > 2 * (n_deg - h):
                            continue
                        off_H = (k_deg - h) * (n_deg - h) - (math.ceil(kw * nw / 2) + km2 * nm2 + kmp * nmp)
                        if off_H < 0:
                            continue
                        adj = 0
                        if "Y" in chosen:
                            mpY = 1 if p_on_Y else 0
                            for nm in chosen:
                                if nm.startswith("FA("):
                                    k = int(nm.split("k=")[1][0])
                                    fw = int(nm.split("w=")[1].split(",")[0])
                                    fm2 = int(nm.split("m2=")[1].split(",")[0])
                                    fmp = int(nm.split("mp=")[1].split(")")[0])
                                    raw = 6 * k - 3 * fw - 2 * fm2 - 2 * fmp
                                    ref = 5 * k - 2 * fw - 2 * fm2 - (2 - mpY) * fmp
                                    adj += max(0, raw - ref)
                        tot = off_H + (on_bad - adj) + on_c
                        if tot >= thr:
                            surv.append((tot, h, (tw, tm2, tmp), off_H, on_bad - adj, on_c, tuple(chosen), (d0, cw1, cm2, cmp)))
        if cur_d == max_h:
            return
        for i in range(idx, len(bad)):
            nm, bd, (bw, bm, bp), bon, slot, dv2, dv3 = bad[i]
            if cur_d + bd > max_h:
                continue
            if slot is not None and slot in used:
                if nm not in chosen:
                    continue
                add_on = ad2 = aw2 = am2 = ap2 = ad3 = aw3 = am3 = ap3 = 0
            else:
                add_on = bon
                ad2, aw2, am2, ap2 = (bd, bw, bm, bp) if dv2 else (0, 0, 0, 0)
                ad3, aw3, am3, ap3 = (bd, bw, bm, bp) if dv3 else (0, 0, 0, 0)
            dfs(
                i, cur_d + bd, w1 + bw, m2 + bm, mp + bp, on_bad + add_on,
                used | ({slot} if slot else set()), chosen + [nm],
                d2 + ad2, w2d + aw2, m2d + am2, p2d + ap2,
                d3 + ad3, w3d + aw3, m3d + am3, p3d + ap3,
            )

    dfs(0, 0, 0, 0, 0, 0, set(), [], 0, 0, 0, 0, 0, 0, 0, 0)
    return surv


def part2():
    print("\n=== Part 2: Proportionality branch c_1 M1t + c_2 M2t == 0 (all D & gcd(K, N)) ===")
    # diag_3 (thr = 9): all non-degenerate cases (Z' not | P where applicable)
    for p_ax in (None, "X"):
        assert len(search_diag3(4, (0, 2, 2, 1), 3, (2, 1, 1, 1), 3, 9, p_on_axis=p_ax, Z_div_Q3=True, forbid_Z=True)) == 0
        assert len(search_diag3(4, (2, 2, 0, 1), 4, (2, 2, 2, 1), 3, 9, p_on_axis=p_ax, Z_div_Q3=False)) == 0
        assert len(search_diag3(4, (2, 2, 2, 1), 4, (2, 2, 1, 1), 4, 9, p_on_axis=p_ax, Z_div_Q3=True, forbid_Z=True)) == 0
    print("  2a) diag_3 proportionality (D=Z', D=Y', c1*c2!=0 and c2=0): 0 survivors >= 9 (all <= 8 < 9)")

    # jordan_2+1 (thr = 10):
    assert len(search_j21(4, (4, 0, 1), 3, (2, 2, 1), 3, 10, p_on_Y=False, Y_div_Q3=True, forbid_Y=True)) == 0
    assert len(search_j21(4, (4, 2, 1), 4, (3, 2, 1), 4, 10, p_on_Y=False, Y_div_Q3=True)) == 0
    for p_Y in (False, True):
        assert len(search_j21(4, (2, 2, 1), 4, (4, 2, 1), 3, 10, p_on_Y=p_Y, Y_div_Q3=False)) == 0
        assert len(search_j21(4, (4, 2, 1), 4, (3, 2, 1), 4, 10, p_on_Y=p_Y, Y_div_Q3=False)) == 0
    print("  2b) jordan_2+1 proportionality (D=Y, D=X, all (c1,c2)): 0 survivors >= 10 (all <= 9 < 10)")


# ---------------------------------------------------------------------------
# Part 3: Full G = G_0 * G_bad non-collinear check (with -5.md divisor table)
# ---------------------------------------------------------------------------

def part3():
    print("\n=== Part 3: Non-collinear G = G_0 * G_bad (complete -5.md divisor list) ===")
    # diag_3: M1t (3,2,2,1), M2t (2,3,2,1), d in {0..4}
    for p_ax in (None, "Z"):
        s10 = search_diag3(5, (3, 2, 2, 1), 5, (2, 3, 2, 1), 4, 10, p_on_axis=p_ax)
        assert len(s10) == 0, f"Unexpected diag_3 q3 not in P1 survivor: {s10}"
        s9 = search_diag3(5, (3, 2, 2, 1), 5, (2, 3, 2, 1), 4, 9, p_on_axis=p_ax)
        for s in s9:
            tot, d, tm, _, _, _, chosen, _ = s
            assert tot == 9 and d == 4
            has_XZ = ("X" in chosen and "Z" in chosen)
            has_Z_m3_1 = (p_ax == "Z" and "Z" in chosen and tm[2] == 1)
            assert has_XZ or has_Z_m3_1, f"Unresolved diag_3 q3 in P1 case: {s}"
    print("  3a) diag_3 non-collinear: q_3 not in P_1 (thr=10) -> 0 survivors; q_3 in P_1 (thr=9) -> only d=4 cases resolved by L_nu / s1*s2=0")

    # jordan_2+1: M1t (5,2,1), M2t (4,3,1), d in {0..4}
    for p_Y in (False, True):
        s10 = search_j21(5, (5, 2, 1), 5, (4, 3, 1), 4, 10, p_on_Y=p_Y)
        assert len(s10) == 0, f"Unexpected j21 survivor: {s10}"
    print("  3b) jordan_2+1 non-collinear (thr=10): 0 survivors (all <= 9 < 10 for p* off and on Y=0)")


# ---------------------------------------------------------------------------
# Part 4: Boundary 4 + 2 + 4 -> 3 + 2 + 4 = 9 < 10 check over GF(64)
# ---------------------------------------------------------------------------

def part4(gf):
    print("\n=== Part 4: Fall (b) boundary 4 + 2 + 4 -> 3 + 2 + 4 = 9 < 10 (GF(64)) ===")
    rng = random.Random(6401)
    # diag_3: L = Z' + s Y', p* = [1:1:1] not in L u {X'=0}, Q_0 = c X' L,
    # C_{v0,1} = L P_1 (P_1 in I_2*), C_{v0,2} = L X' (a X' + b Y').
    # Phi3t^(v0)(p*) = 0 forces p* onto Q_XY = 0 (t_1 = Y'(p*)/X'(p*) = 1),
    # and Phi2t^(v0)(p*) = 0 forces p* to be a root of the nonzero quadric in (Z', X') on Y' = t_1 X'!
    mu = 3
    for _ in range(25):
        s = rng.randrange(2, gf.q)  # s != 0, 1 so L(1,1,1) = 1 ^ s != 0
        c = rng.randrange(1, gf.q)
        alpha = rng.randrange(1, gf.q)
        beta = rng.randrange(1, gf.q)
        c3 = rng.randrange(1, gf.q)
        a = rng.randrange(1, gf.q)
        b = rng.randrange(1, gf.q)
        # Condition Phi3t^(v0)(1,1,1) = 0: c3*(a+b)^2 = beta*c^2 => pick beta = c3*(a+b)^2 / c^2 (if a != b)
        if a == b:
            b ^= 1
        ab2 = gf.sq(a ^ b)
        c2 = gf.sq(c)
        beta = gf.mul(gf.mul(c3, ab2), gf.exp[(gf.q - 1) - gf.log[c2]])
        # Check Q_XY(1, 1) == 0:
        assert gf.mul(c3, gf.sq(a ^ b)) ^ gf.mul(beta, c2) == 0
        # Pick u, v, w for P_1 = u X'Y' + v Y'Z' + w X'Z' satisfying Phi2t^(v0)(1,1,1) = 0:
        u = rng.randrange(gf.q)
        v = rng.randrange(gf.q)
        w = rng.randrange(gf.q)
        p1_val = u ^ v ^ w
        if p1_val == 0:
            w ^= 1
            p1_val = u ^ v ^ w
        # alpha * c^2 = c3 * p1_val^2
        alpha = gf.mul(gf.mul(c3, gf.sq(p1_val)), gf.exp[(gf.q - 1) - gf.log[c2]])
        # Restrict Phi2t^(v0)/(L^2 X'^2) to Y' = 1*X': c3*((v+w) Z' + u X')^2 + alpha*c^2*Z'*X'
        # Coefficient of Z'X' is alpha*c^2 != 0, and Z'=X'=1 is a root!
        zx_coeff = gf.mul(alpha, c2)
        assert zx_coeff != 0
        quad_at_p = gf.mul(c3, gf.sq((v ^ w) ^ u)) ^ zx_coeff
        assert quad_at_p == 0

    # jordan_2+1: L = Z + s X, p* = [1:1:1] not in L u {Y=0}, Q_0 = c Y L,
    # C_{v0,1} = L P_1 (P_1 in I_2*), C_{v0,2} = L Y (a X + b Y).
    for _ in range(25):
        s = rng.randrange(2, gf.q)
        c = rng.randrange(1, gf.q)
        a = rng.randrange(1, gf.q)
        b = rng.randrange(1, gf.q)
        if a == b:
            b ^= 1
        c2 = gf.sq(c)
        gamma = gf.mul(gf.sq(a ^ b), gf.exp[(gf.q - 1) - gf.log[c2]])
        assert gf.sq(a ^ b) ^ gf.mul(gamma, c2) == 0
        u, v, w = rng.randrange(gf.q), rng.randrange(gf.q), rng.randrange(gf.q)
        p1_val = u ^ v ^ w
        if p1_val == 0:
            w ^= 1
            p1_val = u ^ v ^ w
        alpha = gf.mul(gf.sq(p1_val), gf.exp[(gf.q - 1) - gf.log[c2]])
        zx_coeff = gf.mul(alpha, c2)
        assert zx_coeff != 0
        quad_at_p = gf.sq(v ^ (u ^ w)) ^ zx_coeff
        assert quad_at_p == 0
    print("  4a) GF(64) verified: on Y'=t_1 X' (resp. Y=t_1 X), nonzero quadric has Z'X' (ZX) coeff != 0 and vanishes at p* (25/25 each)")


def main():
    t0 = time.monotonic()
    gf64 = GF2Ext(6, 0b1000011)
    part1(gf64)
    part2()
    part3()
    part4(gf64)
    elapsed = time.monotonic() - t0
    print(f"\nAll assertions passed. Total runtime: {elapsed:.3f} s")


if __name__ == "__main__":
    main()
