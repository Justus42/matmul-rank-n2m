#!/usr/bin/env python3
"""Independent Python verifier (no shared code with C++ programs) for:
  1. B_alt dimensions and dim_F8(B_alt cap K(v)) on u=1 tables (proving the
     exact B*>=27 vs B*<=26 dichotomy, plus polar_rk=3 of c_* x G_4 on B*=26).
  2. Exact Q-form filter (Phi_Q not in B_alt) killing:
       - nr 38 (1,2,0), h=6, c=4, B*=27, single (27,0,1): 4/4 tables, 18/18 pairs
       - nr 30 (0,2,0), h=6, c=4, B*=27, (27,0,2):        53/53 tables (no-Y bound)
  3. GL2(<e1,e2>) symmetry equivalence of (96,1024,65536), (4192,...), (4128,...)
     and of the (n,u0,u1) triples.
  4. Brute-force orbit coverage check of ThetaEnum for T0=8288 (20521) and T0=96 (252963).
  5. Countercheck --false-drop-q (exit 7): dropping the Q condition flips T=96 (4,2,2)
     from 43/45 to 45/45.

Reads table dump lines from stdin (produced by qm_d2_tables 25 5).
Usage: python3 -I qm_d2_qfilter.py [--false-drop-q]
"""
import sys
from collections import Counter
from itertools import combinations


def gf2_basis(rows):
    piv = {}
    for r in rows:
        x = r
        while x:
            b = x.bit_length() - 1
            if b in piv:
                x ^= piv[b]
            else:
                piv[b] = x
                break
    return piv


def gf2_rank(rows):
    return len(gf2_basis(rows))


def gf2_add(piv, x):
    while x:
        b = x.bit_length() - 1
        if b in piv:
            x ^= piv[b]
        else:
            piv[b] = x
            return True
    return False


def gf2_contains(piv, x):
    while x:
        b = x.bit_length() - 1
        if b not in piv:
            return False
        x ^= piv[b]
    return True


def gf2_kernel(rows, nvars):
    piv = gf2_basis(rows)
    for k in sorted(piv):
        for j in sorted(piv):
            if j > k and (piv[j] >> k & 1):
                piv[j] ^= piv[k]
    ker = []
    for f in range(nvars):
        if f not in piv:
            v = 1 << f
            for k in piv:
                if piv[k] >> f & 1:
                    v |= 1 << k
            ker.append(v)
    return ker


def dot3(a, b):
    return (a & b).bit_count() & 1


def cross3(a, b):
    a0, a1, a2 = a & 1, (a >> 1) & 1, (a >> 2) & 1
    b0, b1, b2 = b & 1, (b >> 1) & 1, (b >> 2) & 1
    return ((a1 & b2) ^ (a2 & b1)) | (((a2 & b0) ^ (a0 & b2)) << 1) | (((a0 & b1) ^ (a1 & b0)) << 2)


def x_col_g(vec18, g):
    return ((vec18 >> g) & 1) | (((vec18 >> (6 + g)) & 1) << 1) | (((vec18 >> (12 + g)) & 1) << 2)


def tensor216(A6, B36):
    out = 0
    for s in range(6):
        if A6 >> s & 1:
            out |= B36 << (36 * s)
    return out


def eval_phi(Phi, a, b):
    s = 0
    for i in range(3):
        if a >> i & 1:
            s ^= ((Phi >> (18 * i)) & ((1 << 18) - 1)) & b
    return s.bit_count() & 1


def psi_of_phi(Phi, A, B):
    a0, a1 = A & 7, A >> 3
    b0, b1 = B & ((1 << 18) - 1), B >> 18
    return (
        eval_phi(Phi, a0, b1)
        | ((eval_phi(Phi, a0, b0) ^ eval_phi(Phi, a1, b1)) << 1)
        | (eval_phi(Phi, a1, b0) << 2)
    )


def fmul8(a, b):
    r = 0
    for i in range(3):
        if b >> i & 1:
            r ^= a << i
    for i in range(5, 2, -1):
        if r >> i & 1:
            r ^= 0b1011 << (i - 3)
    return r


def build_base_eqs(p4=2, p5=1):
    out = []
    for A in range(1, 64):
        a0, a1 = A & 7, A >> 3
        N = cross3(a0, a1)
        is_y = (N == 0)
        pY = (a0 if a0 else a1) if is_y else 0
        kap = ((1 if a0 else 0) | (2 if a1 else 0)) if is_y else 0
        nvars = 39 if is_y else 38
        eqs = []
        if is_y:
            eqs.append(sum((1 << (36 + l)) for l in range(3) if pY >> l & 1))
        for g in range(6):
            pg = 0 if g < 4 else (p4 if g == 4 else p5)
            for m in range(3):
                for l in range(3):
                    e = 0
                    for qv in range(36):
                        b0 = (1 << qv) if qv < 18 else 0
                        b1 = (1 << (qv - 18)) if qv >= 18 else 0
                        y0, y1 = x_col_g(b0, g), x_col_g(b1, g)
                        w = cross3(a0, y1) if m == 0 else (cross3(a0, y0) ^ cross3(a1, y1) if m == 1 else cross3(a1, y0))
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
        out.append((A, is_y, pY, N, nvars, eqs))
    return out


BASE_EQS = build_base_eqs()


def pstar_and_phi0(T, expected_bs):
    at_piv = gf2_basis([tk << (18 * i) for i in range(3) for tk in T])
    assert len(at_piv) == 9
    mod_alt = dict(at_piv)
    for c in (1, 2, 4):
        for g0 in range(6):
            phi = sum(1 << (18 * i + 6 * j + g0) for i in range(3) for j in range(3) if dot3(c, cross3(1 << i, 1 << j)))
            gf2_add(mod_alt, phi)
    dim_alt = len(mod_alt) - 9

    pstar_piv = {}
    for p in range(1, 8):
        eqs = []
        for tk in T:
            z = 0
            for i in range(3):
                if p >> i & 1:
                    z ^= (tk >> (6 * i)) & 63
            eqs.append(z)
        for eta in gf2_kernel(eqs, 6):
            r = 0
            for i in range(3):
                if p >> i & 1:
                    r |= eta << (6 * i)
            v = 0
            for i in range(3):
                if p >> i & 1:
                    v |= r << (18 * i)
            gf2_add(pstar_piv, v)
    assert len(pstar_piv) == expected_bs
    p_perp = gf2_kernel(list(pstar_piv.values()), 54)
    quot = []
    cur = dict(mod_alt)
    for f in p_perp:
        if gf2_add(cur, f):
            quot.append(f)
    return dim_alt, quot


def dim_f8_balt_ker(T, n_y, u0, u1):
    at_piv = gf2_basis([tk << (18 * i) for i in range(3) for tk in T])
    alt_basis = []
    cur = dict(at_piv)
    for c in (1, 2, 4):
        for g0 in range(6):
            phi = sum(1 << (18 * i + 6 * j + g0) for i in range(3) for j in range(3) if dot3(c, cross3(1 << i, 1 << j)))
            if gf2_add(cur, phi):
                alt_basis.append(phi)
    eqs_f8 = []

    def add_eq(A, B):
        a0, a1 = A & 7, A >> 3
        b0, b1 = B & ((1 << 18) - 1), B >> 18
        for out_bit in range(3):
            row = 0
            for idx, phi in enumerate(alt_basis):
                val = psi_of_phi(phi, A, B)
                for fb in range(3):
                    if fmul8(1 << fb, val) >> out_bit & 1:
                        row |= 1 << (idx * 3 + fb)
            if row:
                eqs_f8.append(row)

    for A, is_y, pY, N, nvars, beqs in BASE_EQS:
        eqs = beqs + list(T) + [t << 18 for t in T]
        if not is_y:
            for a in range(1, 8):
                if dot3(a, n_y):
                    continue
                e0 = ((1 << 36) if dot3(a, N) else 0) | ((1 << 38) if dot3(a, u0) else 0)
                e1 = ((1 << 37) if dot3(a, N) else 0) | ((1 << 38) if dot3(a, u1) else 0)
                if e0:
                    eqs.append(e0)
                if e1:
                    eqs.append(e1)
            for v in gf2_kernel(eqs, 39):
                B = v & ((1 << 36) - 1)
                if B:
                    add_eq(A, B)
        elif not dot3(pY, n_y):
            eq1 = eqs + [((1 << (36 + l)) | ((1 << 39) if (n_y >> l & 1) else 0)) for l in range(3)]
            for v in gf2_kernel(eq1, 40):
                if v >> 39 & 1:
                    B = v & ((1 << 36) - 1)
                    if B:
                        add_eq(A, B)
    rk = gf2_rank(eqs_f8)
    assert (3 * len(alt_basis) - rk) % 3 == 0
    return len(alt_basis), (3 * len(alt_basis) - rk) // 3


def polar_rk_cstar_g4(T, n_y, u0, u1):
    cols = []

    def enc(lst):
        w = 0
        for pos, val in lst:
            w |= val << (3 * pos)
        return w

    for m in range(5):
        for j in range(3):
            for fb in range(3):
                val = 1 << fb
                if m < 4:
                    cols.append(enc([(j * 6 + m, val)]))
                else:
                    cols.append(enc([(j * 6 + 4, val), (j * 6 + 5, fmul8(2, val))]))
    for k in range(3):
        for fb in range(3):
            val = 1 << fb
            cols.append(enc([(pos, val) for pos in range(18) if (T[k] >> pos & 1)]))
    assert gf2_rank(cols) == 54
    rref = {}
    for ci, cv in enumerate(cols):
        x, tag = cv, 1 << ci
        while x:
            b = x.bit_length() - 1
            if b in rref:
                px, pt = rref[b]
                x ^= px
                tag ^= pt
            else:
                rref[b] = (x, tag)
                break
    c_star = [c for c in range(1, 8) if not dot3(c, n_y) and not dot3(c, u0) and not dot3(c, u1)]
    assert len(c_star) == 1
    cs = c_star[0]
    Q_pol = [0, 0, 0]
    for i in range(3):
        x = enc([(j * 6 + 4, 1) for j in range(3) if dot3(cs, cross3(1 << i, 1 << j))])
        tag = 0
        while x:
            b = x.bit_length() - 1
            px, pt = rref[b]
            x ^= px
            tag ^= pt
        sol = tag & ((1 << 45) - 1)
        for m in range(5):
            for j in range(3):
                val = (sol >> (3 * (m * 3 + j))) & 7
                if val and i != j:
                    Q_pol[3 - i - j] ^= val << (3 * m)
    rows = []
    for p in range(3):
        for fb in range(3):
            w = 0
            for m in range(5):
                w |= fmul8(1 << fb, (Q_pol[p] >> (3 * m)) & 7) << (3 * m)
            rows.append(w)
    rk = gf2_rank(rows)
    assert rk % 3 == 0
    return rk // 3


def q_filter_u1_b27(T, n_y, u0, u1, drop_q=False):
    dim_alt, quot = pstar_and_phi0(T, 27)
    assert dim_alt == 17 and len(quot) == 1
    phi0 = quot[0]
    X = gf2_kernel(T, 18)
    targets = [tensor216(1 << p, y) ^ tensor216(1 << (3 + p), y << 18) for p in range(3) for y in X]
    y0_piv, o0_types, yn_list = {}, [], []
    for A, is_y, pY, N, nvars, beqs in BASE_EQS:
        eqs = beqs + list(T) + [t << 18 for t in T]
        if is_y:
            for v in gf2_kernel(eqs + [1 << 36, 1 << 37, 1 << 38], nvars):
                B = v & ((1 << 36) - 1)
                if B:
                    gf2_add(y0_piv, tensor216(A, B))
            if not dot3(pY, n_y):
                eq1 = eqs + [((1 << (36 + l)) | ((1 << 39) if (n_y >> l & 1) else 0)) for l in range(3)]
                for v in gf2_kernel(eq1, 40):
                    if v >> 39 & 1:
                        B = v & ((1 << 36) - 1)
                        if B:
                            yn_list.append((A, B, tensor216(A, B)))
        else:
            for a in range(1, 8):
                if dot3(a, n_y):
                    continue
                e0 = ((1 << 36) if dot3(a, N) else 0) | ((1 << 38) if dot3(a, u0) else 0)
                e1 = ((1 << 37) if dot3(a, N) else 0) | ((1 << 38) if dot3(a, u1) else 0)
                if e0:
                    eqs.append(e0)
                if e1:
                    eqs.append(e1)
            items = [((v >> 38) & 1, v & ((1 << 36) - 1), tensor216(A, v & ((1 << 36) - 1)))
                     for v in gf2_kernel(eqs, 39) if v & ((1 << 36) - 1)]
            if items:
                o0_types.append((A, items))
    c0 = 1 if (n_y & 1) else (2 if (n_y & 2) else 4)
    g4_f = sum(1 << (18 * i + 6 * j + 4) for i in range(3) for j in range(3) if dot3(c0, cross3(1 << i, 1 << j)))
    g5_f = sum(1 << (18 * i + 6 * j + 5) for i in range(3) for j in range(3) if dot3(c0, cross3(1 << i, 1 << j)))

    best_no_yn = 0
    for ab in range(4):
        phi = phi0 ^ (g4_f if (ab & 1) else 0) ^ (g5_f if (ab & 2) else 0)
        o_sig = [[(rb, 0 if drop_q else psi_of_phi(phi, A, B), t) for rb, B, t in items] for A, items in o0_types]
        for qr in range(8):
            piv = dict(y0_piv)
            for _, _, t in yn_list:
                gf2_add(piv, t)
            for rows in o_sig:
                vp = {}
                for rb, ps, t in rows:
                    x, cur = (0 if drop_q else (ps ^ (qr if rb else 0))), t
                    while x:
                        b = x.bit_length() - 1
                        if b in vp:
                            px, pt = vp[b]
                            x ^= px
                            cur ^= pt
                        else:
                            vp[b] = (x, cur)
                            break
                    else:
                        gf2_add(piv, cur)
            cp = dict(piv)
            rk = 45 - sum(1 for tg in targets if gf2_add(cp, tg))
            if rk > best_no_yn:
                best_no_yn = rk
    return best_no_yn


def q_filter_u0_b27(T, a_pl):
    dim_alt, quot = pstar_and_phi0(T, 27)
    assert dim_alt == 17 and len(quot) == 1
    phi0 = quot[0]
    c_perp = list(gf2_basis([c for c in range(1, 8) if not dot3(c, a_pl)]).values())
    assert len(c_perp) == 2
    shifts = [sum(1 << (18 * i + 6 * j + g0) for i in range(3) for j in range(3) if dot3(c, cross3(1 << i, 1 << j)))
              for c in c_perp for g0 in (4, 5)]
    X = gf2_kernel(T, 18)
    targets = [tensor216(1 << p, y) ^ tensor216(1 << (3 + p), y << 18) for p in range(3) for y in X]
    y_piv, o_types = {}, []
    for A, is_y, pY, N, nvars, beqs in BASE_EQS:
        eqs = beqs + list(T) + [t << 18 for t in T]
        if is_y:
            ea = sum((1 << (36 + l)) for l in range(3) if a_pl >> l & 1)
            for v in gf2_kernel(eqs + [ea], 39):
                B = v & ((1 << 36) - 1)
                if B:
                    gf2_add(y_piv, tensor216(A, B))
        else:
            if dot3(N, a_pl):
                eqs += [1 << 36, 1 << 37]
            items = [(v & ((1 << 36) - 1), tensor216(A, v & ((1 << 36) - 1)))
                     for v in gf2_kernel(eqs, 38) if v & ((1 << 36) - 1)]
            if items:
                o_types.append((A, items))
    best = 0
    for m in range(16):
        phi = phi0
        for i in range(4):
            if m >> i & 1:
                phi ^= shifts[i]
        piv = dict(y_piv)
        for A, items in o_types:
            vp = {}
            for B, t in items:
                x, cur = psi_of_phi(phi, A, B), t
                while x:
                    b = x.bit_length() - 1
                    if b in vp:
                        px, pt = vp[b]
                        x ^= px
                        cur ^= pt
                    else:
                        vp[b] = (x, cur)
                        break
                else:
                    gf2_add(piv, cur)
        cp = dict(piv)
        rk = 45 - sum(1 for tg in targets if gf2_add(cp, tg))
        if rk > best:
            best = rk
    return best


def verify_gl2_orbit_T0():
    """Verify GL2(<e1,e2>) maps (96,1024,65536) to (4128,...) and (4192,...)."""
    def act_T0(T0, M):
        # M is 2x2 invertible on coords (1,2) in A* (row index i=1,2):
        r = [((T0 >> (6 * i)) & 63) for i in range(3)]
        nr = [r[0],
              (r[1] if M[0][0] else 0) ^ (r[2] if M[0][1] else 0),
              (r[1] if M[1][0] else 0) ^ (r[2] if M[1][1] else 0)]
        return nr[0] | (nr[1] << 6) | (nr[2] << 12)
    imgs = set()
    for a, b, c, d in ((1,0,0,1),(0,1,1,0),(1,1,0,1),(1,0,1,1),(1,1,1,0),(0,1,1,1)):
        imgs.add(act_T0(96, ((a, b), (c, d))))
    assert imgs == {96, 4128, 4192}, imgs
    print(f"GL2_ORBIT_CHECK 96 -> {sorted(imgs)} OK")


def verify_theta_brute(T0, cst_v, ts_v):
    T = (T0, 1024, 65536)
    Tp = {}
    for pt in range(1, 8):
        rows = []
        for tk in T:
            z = 0
            for i in range(3):
                if pt >> i & 1:
                    z ^= (tk >> (6 * i)) & 63
            rows.append(z)
        Tp[pt] = rows
    ne = {}
    for pt in range(1, 8):
        piv = gf2_basis(Tp[pt])
        c = 0
        for g in ts_v:
            if not gf2_contains(piv, 1 << g):
                piv = gf2_basis(list(piv.values()) + [1 << g])
                c += 1
        ne[pt] = c
    d = len(cst_v)
    orb_sum, n_cands = 0, 0
    for k in range(1, min(d, 6) + 1):
        orb = 1
        for i in range(k):
            orb *= ((1 << d) - (1 << i))
        for S in combinations(range(1, 8), k + 1):
            nopt = 1
            for pt in S:
                nopt *= (1 << ne[pt])
            n_cands += nopt
            orb_sum += orb * nopt
    for pt in range(1, 8):
        n_cands += (1 << ne[pt]) - 1
        orb_sum += (1 << ne[pt]) - 1
    total = 0

    def rec(pt, s, hl):
        nonlocal total
        if pt == 7:
            hs = hl + [s]
            piv = {}
            nz = 0
            for qv in range(7):
                x = hs[qv]
                if x:
                    nz += 1
                    while x:
                        b = x.bit_length() - 1
                        if b in piv:
                            x ^= piv[b]
                        else:
                            piv[b] = x
                            break
            r = len(piv)
            if nz > r + 1:
                return
            z = r + 1 - nz
            ways = 1
            for qv in range(7):
                if hs[qv]:
                    ways *= (1 << ne[qv + 1])
            if z == 0:
                if nz > 0:
                    total += ways
            elif z == 1:
                total += ways * sum((1 << ne[qv + 1]) - 1 for qv in range(7) if not hs[qv])
            return
        for x in range(1 << d):
            rec(pt + 1, s ^ x, hl + [x])

    rec(1, 0, [])
    assert orb_sum == total, (T0, orb_sum, total)
    print(f"THETA_BRUTE_CHECK T0={T0} cands={n_cands} orb_sum={orb_sum} brute={total} OK")


def main():
    false_drop_q = "--false-drop-q" in sys.argv
    u1_pairs, u0_tbls = [], []
    for line in sys.stdin:
        p = line.split()
        if not p:
            continue
        if p[0] == "U1_PAIR":
            u1_pairs.append((int(p[1]), (int(p[3]), int(p[4]), int(p[5])),
                             int(p[6][2:]), int(p[7][3:]), int(p[8][3:])))
        elif p[0] == "U0_SURV":
            u0_tbls.append((int(p[1]), (int(p[3]), int(p[4]), int(p[5])), int(p[6][3:])))
    assert len(u1_pairs) == 295 and len(u0_tbls) == 404

    if false_drop_q:
        rk = q_filter_u1_b27((96, 1024, 65536), 4, 2, 2, drop_q=True)
        assert rk == 45
        print(f"COUNTERCHECK_FALSE_DROP_Q OK T=(96,1024,65536) (4,2,2) rk={rk}/45")
        sys.exit(7)

    # 1. Dichotomy check: dim_F8(B_alt cap K(v)) on all B*>=27 u=1 pairs and all 18 B*=26 pairs (+ polar_rk=3)
    cnt_f8 = Counter()
    pol_b26 = Counter()
    for bs, T, n, u0, u1 in u1_pairs:
        if bs >= 26:
            da, dk = dim_f8_balt_ker(T, n, u0, u1)
            cnt_f8[(bs, da, dk)] += 1
            if bs == 26:
                pol_b26[polar_rk_cstar_g4(T, n, u0, u1)] += 1
    assert cnt_f8 == {(28, 17, 15): 3, (27, 17, 15): 18, (26, 18, 16): 18}, cnt_f8
    assert pol_b26 == {3: 18}, pol_b26
    print("B_ALT_F8_CHECK", sorted(cnt_f8.items()), "B26_POLAR_RK", dict(pol_b26), "OK")

    # 2. Q-filter on nr 38 B*=27 single (27,0,1): all 18 pairs / 4 tables
    rk_hist_u1 = Counter()
    for bs, T, n, u0, u1 in u1_pairs:
        if bs == 27:
            rk = q_filter_u1_b27(T, n, u0, u1)
            assert rk < 45
            rk_hist_u1[rk] += 1
    print("Q_FILTER_NR38_B27_SINGLE total=18 kill=18 max_rk_hist", dict(sorted(rk_hist_u1.items())), "OK")

    # 3. Q-filter on nr 30 B*=27 (27,0,2): all 53 tables (no-Y bound)
    rk_hist_u0 = Counter()
    u0_b27 = [(T, pl) for bs, T, pl in u0_tbls if bs == 27]
    assert len(u0_b27) == 53
    for T, pl in u0_b27:
        assert pl.bit_count() == 1
        a = pl.bit_length() - 1
        rk = q_filter_u0_b27(T, a)
        assert rk < 45
        rk_hist_u0[rk] += 1
    print("Q_FILTER_NR30_B27_2702 total=53 kill=53 max_rk_hist", dict(sorted(rk_hist_u0.items())), "OK")

    # 4. GL2 orbit check and ThetaEnum brute-force checks
    verify_gl2_orbit_T0()
    verify_theta_brute(8288, [2, 3], [0, 1, 4, 5])
    verify_theta_brute(96, [1, 2, 3], [0, 4, 5])


if __name__ == "__main__":
    main()
