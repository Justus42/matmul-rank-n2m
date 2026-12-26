#!/usr/bin/env python3
"""Test Satz R / R4 (with exact Gamma condition O0^Gamma = ker(r | O0)) on all
21 surviving (T, n, u0, u1) pairs for:
  nr 38: 15.10 (1,2,0), B=27, eps=1, u=1, l0=1, h=6, c=4, K0=0, dim K1=1.

For a fixed (T, n, u0, u1):
  - Y_g0: all Y products with g=0 (so b0, b1 in p (x) L_p); eps(Y_g0) <= (P*)^3.
  - Y_gn: all Y products with g=n and p.n=0.
  - Y_max = Y_g0 + Y_gn (exact superset of actual Y).
  - O0^Gamma = {o in O0 : r(o) = 0} (exact codimension-1 Gamma subspace; note
    u0 != 0 mod n on all 21 pairs, so r_t is uniquely determined on O0!).
  - Exact Satz R inequality:
      45 <= dim(Y0_tau + W0) + dim(E_Y cap eps(O0^Gamma)).
    For (P_b, T_b, S_b) = (27, 0, 1): dim(E_Y / (E_Y cap (P*)^3)) <= 1,
      and Sigma is injective on E_Y cap (P*)^3 = P0, so:
        Dmax + S0 + 1 >= 45.
    For (P_b, T_b, S_b) = (26, 1, 0): dim(E_Y / (E_Y cap (P*)^3)) <= 2,
      and Sigma is injective on E_Y cap (P*)^3, so:
        Dmax + S0 + 2 >= 45.

Usage: python3 -I qm_u1_r4.py [--false-r4-44]
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import qm_verify as q


def eps_vec(A6, B36):
    """Evaluate (A, B) at the 3 binary colors v in {(1,0),(0,1),(1,1)}."""
    a0, a1 = A6 & 7, A6 >> 3
    b0 = B36 & ((1 << 18) - 1)
    b1 = B36 >> 18
    out = 0
    for c, (v0, v1) in enumerate(((1, 0), (0, 1), (1, 1))):
        l = (a0 if v0 else 0) ^ (a1 if v1 else 0)
        r = (b0 if v1 else 0) ^ (b1 if v0 else 0)
        if l and r:
            block = 0
            for i in range(3):
                if l >> i & 1:
                    block |= r << (18 * i)
            out |= block << (54 * c)
    return out


def sigma_of_eps(e162):
    m = (1 << 54) - 1
    return (e162 & m) ^ ((e162 >> 54) & m) ^ ((e162 >> 108) & m)


def gf2_add(piv, x):
    while x:
        b = x.bit_length() - 1
        if b in piv:
            x ^= piv[b]
        else:
            piv[b] = x
            return True
    return False


def intersect_bases(rowsA, rowsB):
    all_rows = rowsA + rowsB
    if not all_rows:
        return []
    width = max(x.bit_length() for x in all_rows)
    piv = {}
    inter = []
    for a in rowsA:
        gf2_add(piv, (a << width) | a)
    for b in rowsB:
        v = b << width
        while v:
            k = v.bit_length() - 1
            if k in piv:
                v ^= piv[k]
            else:
                piv[k] = v
                break
        else:
            continue
        if v and (v >> width) == 0:
            inter.append(v)
    return inter


def build_type_eqs(T, A, p4=2, p5=1):
    a0, a1 = A & 7, A >> 3
    N = q.cross3(a0, a1)
    is_y = (N == 0)
    eqs = list(T) + [t << 18 for t in T]
    if is_y:
        pY = a0 if a0 else a1
        kap = (1 if a0 else 0) | (2 if a1 else 0)
        nvars = 39
        eqs.append(sum((1 << (36 + l)) for l in range(3) if pY >> l & 1))
    else:
        pY = 0
        kap = 0
        nvars = 38
    for g in range(6):
        pg = 0 if g < 4 else (p4 if g == 4 else p5)
        for m in range(3):
            for l in range(3):
                e = 0
                for qv in range(36):
                    b0 = (1 << qv) if qv < 18 else 0
                    b1 = (1 << (qv - 18)) if qv >= 18 else 0
                    y0, y1 = q.x_col_g(b0, g), q.x_col_g(b1, g)
                    w = q.cross3(a0, y1) if m == 0 else (q.cross3(a0, y0) ^ q.cross3(a1, y1) if m == 1 else q.cross3(a1, y0))
                    if w >> l & 1:
                        e |= 1 << qv
                if pg:
                    if not is_y:
                        if N >> l & 1:
                            if m == 0 and (pg & 1):
                                e |= 1 << 36
                            if m == 1:
                                if pg & 2:
                                    e |= 1 << 36
                                if pg & 1:
                                    e |= 1 << 37
                            if m == 2 and (pg & 2):
                                e |= 1 << 37
                    else:
                        cp = (
                            (m == 0 and (pg & 1) and (kap & 1))
                            or (m == 1 and (((pg & 1) and (kap & 2)) ^ ((pg & 2) and (kap & 1))))
                            or (m == 2 and (pg & 2) and (kap & 2))
                        )
                        if cp:
                            e |= 1 << (36 + l)
                if e:
                    eqs.append(e)
    return eqs, nvars, is_y, pY, N


def build_eps_tau(prod_piv):
    e_piv = {}
    w_piv = {}
    zpiv = {}
    m36 = (1 << 36) - 1
    m18 = (1 << 18) - 1
    for t in prod_piv.values():
        e = 0
        for s in range(6):
            B = (t >> (36 * s)) & m36
            if B:
                e ^= eps_vec(1 << s, B)
        gf2_add(e_piv, e)
        v = (e << 216) | t
        while v:
            k = v.bit_length() - 1
            if k in zpiv:
                v ^= zpiv[k]
            else:
                zpiv[k] = v
                break
    for z in zpiv.values():
        if (z >> 216) == 0:
            t = z & ((1 << 216) - 1)
            w54 = 0
            for i in range(3):
                w54 |= ((t >> (36 * i)) & m18) << (18 * i)
            gf2_add(w_piv, w54)
    assert len(e_piv) + len(w_piv) == len(prod_piv)
    return e_piv, w_piv


def analyze_pair(T, n_y, u0, u1):
    pstar_piv = {}
    for p in range(1, 8):
        eqs = []
        for tk in T:
            z = 0
            for i in range(3):
                if p >> i & 1:
                    z ^= (tk >> (6 * i)) & 63
            eqs.append(z)
        for eta in q.gf2_kernel(eqs, 6):
            r = sum((eta << (6 * i)) for i in range(3) if p >> i & 1)
            gf2_add(pstar_piv, sum((r << (18 * i)) for i in range(3) if p >> i & 1))
    pstar3_piv = q.gf2_basis([pv << (54 * c) for pv in pstar_piv.values() for c in range(3)])

    o0_r = {}  # bit 216 = r_t
    y0_piv = {}
    yn_piv = {}

    for A in range(1, 64):
        eqs, nvars, is_y, pY, N = build_type_eqs(T, A)
        if not is_y:
            nv = 39
            for a in range(1, 8):
                if q.dot3(a, n_y):
                    continue
                e0 = ((1 << 36) if q.dot3(a, N) else 0) | ((1 << 38) if q.dot3(a, u0) else 0)
                e1 = ((1 << 37) if q.dot3(a, N) else 0) | ((1 << 38) if q.dot3(a, u1) else 0)
                if e0:
                    eqs.append(e0)
                if e1:
                    eqs.append(e1)
            for v in q.gf2_kernel(eqs, nv):
                B = v & ((1 << 36) - 1)
                rb = (v >> 38) & 1
                if B:
                    gf2_add(o0_r, (rb << 216) | q.tensor216(A, B))
        else:
            for v in q.gf2_kernel(eqs + [1 << 36, 1 << 37, 1 << 38], nvars):
                B = v & ((1 << 36) - 1)
                if B:
                    gf2_add(y0_piv, q.tensor216(A, B))
            if not q.dot3(pY, n_y):
                eq1 = eqs + [((1 << (36 + l)) | ((1 << 39) if (n_y >> l & 1) else 0)) for l in range(3)]
                for v in q.gf2_kernel(eq1, 40):
                    if v >> 39 & 1:
                        B = v & ((1 << 36) - 1)
                        if B:
                            gf2_add(yn_piv, q.tensor216(A, B))

    assert not q.gf2_contains(o0_r, 1 << 216), "r not a functional on O0"
    gam_piv = {}
    rb_vec = next((v for v in o0_r.values() if (v >> 216) & 1), None)
    for v in o0_r.values():
        if (v >> 216) & 1:
            if v != rb_vec:
                gf2_add(gam_piv, v ^ rb_vec)
        else:
            gf2_add(gam_piv, v)
    assert len(gam_piv) == len(o0_r) - 1

    e0_piv, w0_piv = build_eps_tau(gam_piv)
    ymax_piv = dict(y0_piv)
    for v in yn_piv.values():
        gf2_add(ymax_piv, v)
    _, y0tau_piv = build_eps_tau(ymax_piv)

    dmax_piv = dict(y0tau_piv)
    for v in w0_piv.values():
        gf2_add(dmax_piv, v)

    e0_cap_p3 = intersect_bases(list(e0_piv.values()), list(pstar3_piv.values()))
    s0_piv = {}
    for e in e0_cap_p3:
        gf2_add(s0_piv, sigma_of_eps(e))

    return {
        "o0": len(o0_r),
        "gam": len(gam_piv),
        "e0": len(e0_piv),
        "w0": len(w0_piv),
        "y0": len(y0_piv),
        "yn": len(yn_piv),
        "y0tau": len(y0tau_piv),
        "dmax": len(dmax_piv),
        "s0": len(s0_piv),
    }


def main():
    false_44 = "--false-r4-44" in sys.argv
    thr = 44 if false_44 else 45
    pairs = [
        ((32, 1024, 65536), 2, 4, 4),
        ((32, 1024, 65536), 4, 2, 2),
        ((32, 1024, 65536), 6, 2, 2),
        ((96, 1024, 65536), 4, 2, 0),
        ((96, 1024, 65536), 4, 2, 2),
        ((96, 1024, 65536), 6, 2, 0),
        ((96, 1024, 65536), 6, 2, 2),
        ((4192, 1024, 65536), 2, 4, 0),
        ((4192, 1024, 65536), 2, 4, 4),
        ((4192, 1024, 65536), 4, 2, 0),
        ((4192, 1024, 65536), 4, 2, 2),
        ((4128, 1024, 65536), 2, 4, 0),
        ((4128, 1024, 65536), 2, 4, 4),
        ((4128, 1024, 65536), 6, 2, 0),
        ((4128, 1024, 65536), 6, 2, 2),
        ((8288, 1024, 65536), 2, 4, 0),
        ((8288, 1024, 65536), 2, 4, 4),
        ((8288, 1024, 65536), 4, 2, 0),
        ((8288, 1024, 65536), 4, 2, 2),
        ((8288, 1024, 65536), 6, 2, 0),
        ((8288, 1024, 65536), 6, 2, 2),
    ]
    kill_t = 0
    kill_s = 0
    for T, n, u0, u1 in pairs:
        res = analyze_pair(T, n, u0, u1)
        bs = q.b_star_of(T)
        bt = res["dmax"] + res["s0"] + 2
        bsg = res["dmax"] + res["s0"] + 1
        if bt < thr:
            kill_t += 1
        if bsg < thr:
            kill_s += 1
        print(
            f"B*={bs} T={T} (n,u0,u1)=({n},{u0},{u1}) "
            f"o0={res['o0']} gam={res['gam']} w0={res['w0']} "
            f"y0={res['y0']} yn={res['yn']} y0tau={res['y0tau']} "
            f"Dmax={res['dmax']} S0={res['s0']} single={bsg} triple={bt}"
        )
    print(f"SUMMARY thr={thr} total={len(pairs)} kill_single={kill_s} kill_triple={kill_t}")
    if false_44:
        assert kill_t == 0 and kill_s == 6
        print("COUNTERCHECK_FALSE_R4_44 OK")
        sys.exit(7)


if __name__ == "__main__":
    main()
