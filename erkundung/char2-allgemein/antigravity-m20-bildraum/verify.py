#!/usr/bin/env python3
"""Verify the generalized two-direction image-space test for m = 20, (0,0,0,4,6).

Contents:
  Teil A: Positivtest m = 19 (d_free = 1, W = P_1, dim W = 3).
  Teil B: GL2(F2) x GL3(F2) orbit classification of W <= F2^2 x P1 (dim 4)
          and structural checks (gauge, eps surjectivity, basis independence,
          gauge linearity in N, and (adm(N)+W0)/W0 = oplus_{P not in N} W_P/W0).
  Teil C: Independent verification of the two Orbit-6 rank-22 countermodels
          (CM #1 and CM #2).
  Teil D: Gegenproben (falsified st-condition on m19 W0 and m20 Orbit-6 W0,
          and Orbit-0 truncation to m = 19).
  Teil E: Profile arithmetic check for m = 20, r = 98.

Standard library only; exact F_2 bitmask arithmetic.
"""
import itertools
import sys

MONS = [(0, 0), (1, 1), (2, 2), (0, 1), (0, 2), (1, 2)]


def popcount(x):
    return bin(x).count("1")


def eval_p1(L, x):
    return popcount(L & x) & 1


def eval_q(q, x):
    r = 0
    for m, (i, j) in enumerate(MONS):
        if ((q >> m) & 1) and ((x >> i) & 1) and ((x >> j) & 1):
            r ^= 1
    return r


def bil_q(q, y, x):
    r = 0
    for m, (i, j) in enumerate(MONS):
        if ((q >> m) & 1) and ((y >> i) & 1) and ((x >> j) & 1):
            r ^= 1
    return r


def mul_p1_p1(L1, L2):
    q = 0
    for i in range(3):
        if not ((L1 >> i) & 1):
            continue
        for j in range(3):
            if not ((L2 >> j) & 1):
                continue
            a, b = (i, j) if i <= j else (j, i)
            q ^= 1 << MONS.index((a, b))
    return q


def mul_p1_p2_111(L, q):
    r = 0
    for i in range(3):
        if not ((L >> i) & 1):
            continue
        for m, (j, k) in enumerate(MONS):
            if not ((q >> m) & 1):
                continue
            if tuple(sorted((i, j, k))) == (0, 1, 2):
                r ^= 1
    return r


def rref(rows):
    piv = {}
    for r in rows:
        v = r
        while v:
            p = v.bit_length() - 1
            if p in piv:
                v ^= piv[p]
            else:
                piv[p] = v
                break
    for p in sorted(piv.keys()):
        for q in piv:
            if q > p and ((piv[q] >> p) & 1):
                piv[q] ^= piv[p]
    return [piv[p] for p in sorted(piv.keys(), reverse=True)]


def nullspace(eqs, nvars):
    pivs = {}
    for eq in eqs:
        v = eq
        while v:
            p = v.bit_length() - 1
            if p in pivs:
                v ^= pivs[p]
            else:
                pivs[p] = v
                break
    for p in sorted(pivs.keys()):
        for q in pivs:
            if q > p and ((pivs[q] >> p) & 1):
                pivs[q] ^= pivs[p]
    piv_cols = set(pivs.keys())
    basis = []
    for c in range(nvars):
        if c not in piv_cols:
            vec = 1 << c
            for p, row in pivs.items():
                if (row >> c) & 1:
                    vec |= 1 << p
            basis.append(vec)
    return basis


def gl_mats(n):
    mats = []
    for rows in itertools.product(range(1 << n), repeat=n):
        if len(rref(rows)) == n:
            mats.append(rows)
    return mats


def act_mat23(vec6, g2, g3):
    tmp = [0, 0]
    for a in range(2):
        row = (vec6 >> (3 * a)) & 7
        nr = 0
        for i in range(3):
            if popcount(row & g3[i]) & 1:
                nr |= 1 << i
        tmp[a] = nr
    out = 0
    for a in range(2):
        nr = 0
        for b in range(2):
            if (g2[a] >> b) & 1:
                nr ^= tmp[b]
        out |= nr << (3 * a)
    return out


def lin_str(L):
    t = [f"x{i}" for i in range(3) if (L >> i) & 1]
    return "+".join(t) if t else "0"


def line_rows_for_basis(d_free, Us, Qs, pa, pb, N, drop_st=False):
    n = len(Qs)
    eqs = []
    for wi, u in enumerate(Us):
        e0 = e1 = e2 = 0
        for j, q in enumerate(Qs):
            qw = (q >> (6 * wi)) & 63
            qa = eval_q(qw, pa)
            qb = eval_q(qw, pb)
            qab = eval_q(qw, pa ^ pb) ^ qa ^ qb
            if qa:
                e0 |= 1 << j
            if qb:
                e1 |= 1 << j
            if qab:
                e2 |= 1 << j
        for al in range(d_free):
            ua = eval_p1(u[al], pa)
            ub = eval_p1(u[al], pb)
            if ua:
                e0 |= 1 << (n + 2 * al)
                e2 |= 1 << (n + 2 * al + 1)
            if ub:
                e1 |= 1 << (n + 2 * al + 1)
                e2 |= 1 << (n + 2 * al)
        eqs.append(e0)
        eqs.append(e1)
        if not drop_st:
            eqs.append(e2)
    ns = nullspace(eqs, n + 2 * d_free)
    rows = []
    for sol in ns:
        eta = sol & ((1 << n) - 1)
        lv = sol >> n
        row = 0
        for j in range(n):
            if (eta >> j) & 1:
                row |= N << (3 * j)
        phi = 0
        for wi, u in enumerate(Us):
            bit = 0
            for j, q in enumerate(Qs):
                if (eta >> j) & 1:
                    bit ^= bil_q((q >> (6 * wi)) & 63, pb, pa)
            for al in range(d_free):
                if eval_p1(u[al], pb) and ((lv >> (2 * al)) & 1):
                    bit ^= 1
            phi |= bit << wi
        rows.append(row | (phi << (3 * n)))
    return rows, ns


def build_model_info(d_free, Us):
    dw = len(Us)
    nbits = 6 * dw
    gauge = []
    for al in range(d_free):
        for i in range(3):
            vec = 0
            for wi, u in enumerate(Us):
                vec |= mul_p1_p1(u[al], 1 << i) << (6 * wi)
            gauge.append(vec)
    gr = rref(gauge)
    gpivs = [(g.bit_length() - 1, g) for g in gr]

    def canon(v):
        for p, g in gpivs:
            if (v >> p) & 1:
                v ^= g
        return v

    eqs_rw = []
    for al in range(d_free):
        for m in range(6):
            eq = 0
            for wi, u in enumerate(Us):
                for i in range(3):
                    if (mul_p1_p1(1 << i, u[al]) >> m) & 1:
                        eq |= 1 << (3 * wi + i)
            eqs_rw.append(eq)
    rw = nullspace(eqs_rw, 3 * dw)

    eqs_by_P = {}
    eval_ranks = [0] * (d_free + 1)
    for P in range(1, 8):
        uP = [sum(eval_p1(u[a], P) << a for a in range(d_free)) for u in Us]
        eval_ranks[len(rref(uP))] += 1
        keqs = [sum(((uP[wi] >> a) & 1) << wi for wi in range(dw)) for a in range(d_free)]
        peqs = []
        for c in nullspace(keqs, dw):
            eq = 0
            for wi in range(dw):
                if (c >> wi) & 1:
                    for m, (i, j) in enumerate(MONS):
                        if ((P >> i) & 1) and ((P >> j) & 1):
                            eq |= 1 << (6 * wi + m)
            peqs.append(eq)
        for g in gr:
            for eq in peqs:
                assert (popcount(g & eq) & 1) == 0
        eqs_by_P[P] = peqs

    all_eqs = [eq for P in range(1, 8) for eq in eqs_by_P[P]]
    rk_eps = len(rref(all_eqs))
    w0 = rref([canon(v) for v in nullspace(all_eqs, nbits)])
    wp = []
    for P in range(1, 8):
        others = [eq for PP in range(1, 8) if PP != P for eq in eqs_by_P[PP]]
        wp.append(rref([canon(v) for v in nullspace(others, nbits)]))

    # Check basis independence and gauge phi-linearity in N
    for q in gr + w0 + [wp[0][0]]:
        for N in range(1, 8):
            pts = [p for p in range(1, 8) if (popcount(p & N) & 1) == 0]
            vals = [tuple(rref(line_rows_for_basis(d_free, Us, [q], pa, pb, N)[0]))
                    for pa, pb in itertools.permutations(pts, 2)]
            assert len(set(vals)) == 1
    for g in gr:
        phis = []
        for N in range(1, 8):
            pts = [p for p in range(1, 8) if (popcount(p & N) & 1) == 0]
            rows, ns = line_rows_for_basis(d_free, Us, [g], pts[0], pts[1], N)
            sol_eta1 = [s for s in ns if s & 1]
            assert sol_eta1
            # extract unique phi for eta=1
            p_set = set()
            for r in rows:
                if r & 7:
                    p_set.add(r >> 3)
            assert len(p_set) == 1
            phis.append(next(iter(p_set)))
        for i in range(7):
            for j in range(7):
                if i != j:
                    assert phis[((i + 1) ^ (j + 1)) - 1] == phis[i] ^ phis[j]

    # Check (adm(N)+W0)/W0 = oplus_{P not in N} (W_P/W0)
    aw = list(w0)
    p_of = [0] * len(w0)
    for P in range(1, 8):
        for v in wp[P - 1]:
            if len(rref(aw + [v])) == len(aw) + 1:
                aw.append(v)
                p_of.append(P)
    assert len(aw) == nbits - len(gr)
    ker_ls = []
    for N in range(1, 8):
        pts = [p for p in range(1, 8) if (popcount(p & N) & 1) == 0]
        _, ns = line_rows_for_basis(d_free, Us, aw, pts[0], pts[1], N)
        n = len(aw)
        ker_ls.append(sum(1 for s in ns if (s & ((1 << n) - 1)) == 0))
        proj = [(s & ((1 << n) - 1)) >> len(w0) for s in ns]
        exp_b = [1 << (j - len(w0)) for j in range(len(w0), n) if (popcount(p_of[j] & N) & 1) != 0]
        assert rref(proj) == rref(exp_b)

    return {
        "dim_G": len(gr),
        "dim_A": nbits - len(gr),
        "rk_eps": rk_eps,
        "sum_ker": sum(len(eqs_by_P[P]) for P in range(1, 8)),
        "dim_W0": len(w0),
        "dim_WP": [len(x) for x in wp],
        "dim_RW": len(rw),
        "eval_ranks": tuple(eval_ranks),
        "ker_ls": ker_ls,
        "w0": w0,
        "wp": wp,
        "gr": gr,
        "rw": rw,
    }


def main():
    print("== Teil A: Positivtest m = 19 (d_free = 1, W = P_1, dim W = 3) ==")
    info19 = build_model_info(1, [(1,), (2,), (4,)])
    print(f"dim_G={info19['dim_G']} dim_A={info19['dim_A']} sum_ker={info19['sum_ker']} "
          f"rk_eps={info19['rk_eps']} dim_W0={info19['dim_W0']} dim_WP={info19['dim_WP']} "
          f"dim_RW={info19['dim_RW']} ker_l={info19['ker_ls']}")
    print("Basisunabhaengigkeit, Eichlinearitaet in N und (adm(N)+W0)/W0: OK")
    # Verify W_0 and W_P1 ranks
    r_w0 = len(rref([r for N in range(1, 8)
                     for r in line_rows_for_basis(1, [(1,), (2,), (4,)], info19["w0"],
                                                  *[p for p in range(1, 8) if (popcount(p & N) & 1) == 0][:2], N)[0]]))
    r_wp1 = len(rref([r for N in range(1, 8)
                      for r in line_rows_for_basis(1, [(1,), (2,), (4,)], info19["wp"][0],
                                                   *[p for p in range(1, 8) if (popcount(p & N) & 1) == 0][:2], N)[0]]))
    print(f"aug_rk(W0)={r_w0}/6  aug_rk(W_P1)={r_wp1}/12")
    assert r_w0 == 0 and r_wp1 == 8

    print("\n== Teil B: GL2(F2) x GL3(F2)-Bahnen von W <= F2^2 x P1 (dim 4) ==")
    GL2 = gl_mats(2)
    GL3 = gl_mats(3)
    all_sub2 = {tuple(rref([v1, v2])) for v1 in range(1, 64) for v2 in range(v1 + 1, 64)}
    assert len(all_sub2) == 651
    seen = set()
    orbits = []
    for s in sorted(all_sub2):
        if s in seen:
            continue
        orb = {tuple(rref([act_mat23(v, g2, g3) for v in s])) for g2 in GL2 for g3 in GL3}
        seen |= orb
        W_all = [w for w in range(64) if all((popcount(w & v) & 1) == 0 for v in s)]
        W_b = rref(W_all)
        Us = [(w & 7, (w >> 3) & 7) for w in W_b]
        orbits.append((len(orb), s, Us))
    assert len(orbits) == 7
    assert sum(sz for sz, _, _ in orbits) == 651
    print(f"GL2={len(GL2)} GL3={len(GL3)} Unterraeume={len(all_sub2)} Bahnen={len(orbits)}")
    orbit_infos = []
    for idx, (sz, s, Us) in enumerate(orbits):
        info = build_model_info(2, Us)
        orbit_infos.append((sz, s, Us, info))
        w_str = ", ".join(f"({lin_str(a)},{lin_str(b)})" for a, b in Us)
        p_str = ", ".join(f"({lin_str(v & 7)},{lin_str((v >> 3) & 7)})" for v in s)
        print(f"Orbit {idx}: Groesse={sz:3d} Stab={1008//sz:3d} W_perp=[{p_str}]")
        print(f"  W=[{w_str}]")
        print(f"  dim_G={info['dim_G']} dim_A={info['dim_A']} sum_ker={info['sum_ker']} "
              f"rk_eps={info['rk_eps']} dim_W0={info['dim_W0']} dim_WP={info['dim_WP']} "
              f"dim_RW={info['dim_RW']} eval_rk(0,1,2)={info['eval_ranks']} ker_l={info['ker_ls']}")

    print("\n== Teil C: Gegenmodelle CM #1 und CM #2 in Orbit 6 (Rang 22/22) ==")
    Us6 = orbit_infos[6][2]
    assert Us6 == [(0, 4), (1, 2), (4, 1), (2, 0)]
    CMs = [
        ("CM #1", [0x24024, 0xcc0, 0x2b9, 0x880, 0x4000e0, 0x820], [0, 0, 1, 3, 5, 7]),
        ("CM #2", [0x242b0, 0xc30, 0x440440, 0xa28, 0x24000, 0xa80], [0, 0, 1, 3, 5, 7]),
    ]
    for name, Qs, roles in CMs:
        assert len(rref(Qs)) == 6
        t_vals = {}
        for nu, (q, role) in enumerate(zip(Qs, roles)):
            for P in range(1, 8):
                if P == role:
                    continue
                eqs = []
                for wi, (u0, u1) in enumerate(Us6):
                    e = (eval_q((q >> (6 * wi)) & 63, P) << 2) | eval_p1(u0, P) | (eval_p1(u1, P) << 1)
                    eqs.append(e)
                sols = [sol & 3 for sol in nullspace(eqs, 3) if (sol >> 2) & 1]
                assert len(sols) == 1
                t_vals[(nu, P)] = (sols[0] & 1, (sols[0] >> 1) & 1)
        # Verify S/HP2 image has rank 2 in H / (oplus K_P) = span{Q0, Q1}
        e_vecs = {}
        for alpha in range(2):
            for i in range(3):
                v0 = v1 = 0
                for P in range(1, 8):
                    if (P >> i) & 1:
                        v0 ^= t_vals[(0, P)][alpha]
                        v1 ^= t_vals[(1, P)][alpha]
                e_vecs[(i, alpha)] = (v0, v1)
        for wi, (u0, u1) in enumerate(Us6):
            r0 = r1 = 0
            for i in range(3):
                if (u0 >> i) & 1:
                    r0 ^= e_vecs[(i, 0)][0]
                    r1 ^= e_vecs[(i, 0)][1]
                if (u1 >> i) & 1:
                    r0 ^= e_vecs[(i, 1)][0]
                    r1 ^= e_vecs[(i, 1)][1]
            assert (r0, r1) == (0, 0)
        rk_s_hp2 = len(rref([v[0] | (v[1] << 1) for v in e_vecs.values()]))
        assert rk_s_hp2 == 2
        # Check line rows on all 7 lines x all 6 ordered bases, plus formal polynomial identity
        all_rows = []
        line_counts = []
        for N in range(1, 8):
            pts = [p for p in range(1, 8) if (popcount(p & N) & 1) == 0]
            seen_b = None
            for pa, pb in itertools.permutations(pts, 2):
                rows, ns = line_rows_for_basis(2, Us6, Qs, pa, pb, N)
                for sol in ns:
                    eta = sol & 63
                    lv = sol >> 6
                    assert eta != 0
                    la0, lb0, la1, lb1 = lv & 1, (lv >> 1) & 1, (lv >> 2) & 1, (lv >> 3) & 1
                    for wi, (u0, u1) in enumerate(Us6):
                        qw = 0
                        for j, q in enumerate(Qs):
                            if (eta >> j) & 1:
                                qw ^= (q >> (6 * wi)) & 63
                        for s, t in ((1, 0), (0, 1), (1, 1)):
                            pt = (pa if s else 0) ^ (pb if t else 0)
                            lhs = eval_q(qw, pt)
                            rhs = (eval_p1(u0, pt) & ((s & la0) ^ (t & lb0))) ^ (eval_p1(u1, pt) & ((s & la1) ^ (t & lb1)))
                            assert lhs == rhs
                key = tuple(rref(rows))
                if seen_b is None:
                    seen_b = key
                else:
                    assert seen_b == key
            line_counts.append(len(seen_b))
            all_rows.extend(seen_b)
        ark = len(rref(all_rows))
        nrk = len(rref([r & ((1 << 18) - 1) for r in all_rows]))
        # Gauge shift check
        g0 = 0
        for wi, (u0, u1) in enumerate(Us6):
            g0 |= mul_p1_p1(u0, 1) << (6 * wi)
        Qs_shift = list(Qs)
        Qs_shift[0] ^= g0
        rows_s = []
        for N in range(1, 8):
            pts = [p for p in range(1, 8) if (popcount(p & N) & 1) == 0]
            rows_s.extend(line_rows_for_basis(2, Us6, Qs_shift, pts[0], pts[1], N)[0])
        ark_s = len(rref(rows_s))
        assert ark == 22 and ark_s == 22 and nrk == 18
        print(f"{name}: dim_B=6 roles={roles} rk(S/HP2)={rk_s_hp2}/2 "
              f"Zeilen_je_Gerade={line_counts} Zeilen={len(all_rows)} "
              f"Koszul_N={nrk}/18 aug_rk={ark}/22 Eichungsverschoben={ark_s}/22")
        print(f"  e(i,0)={[e_vecs[(i,0)] for i in range(3)]} e(i,1)={[e_vecs[(i,1)] for i in range(3)]}")

    print("\n== Teil D: Gegenproben ==")
    # Gegenprobe 1: intentionally falsified line condition (drop st-coefficient)
    # On m = 19, W_0 alone jumps from rk = 0 to > 0 (and loses basis independence).
    w0_19 = info19["w0"]
    bad_rows = []
    basis_mismatch = 0
    for N in range(1, 8):
        pts = [p for p in range(1, 8) if (popcount(p & N) & 1) == 0]
        seen_b = None
        for pa, pb in itertools.permutations(pts, 2):
            rows, _ = line_rows_for_basis(1, [(1,), (2,), (4,)], w0_19, pa, pb, N, drop_st=True)
            k = tuple(rref(rows))
            if seen_b is None:
                seen_b = k
            elif seen_b != k:
                basis_mismatch += 1
        bad_rows.extend(seen_b)
    bad_rk = len(rref(bad_rows))
    print(f"Gegenprobe 1 (m19 W0 ohne st-Koeffizient): aug_rk={bad_rk}/6 (echt: 0/6), Basisabweichungen={basis_mismatch}")
    assert bad_rk > 0 or basis_mismatch > 0

    # Gegenprobe 2: Orbit-0 truncation to m = 19
    Us0 = orbit_infos[0][2]
    assert Us0 == [(0, 4), (0, 2), (0, 1), (4, 0)]
    # Sample image basis in Orbit 0 built from W0 and W_P1, W_P4
    sample_o0 = [orbit_infos[0][3]["w0"][0], orbit_infos[0][3]["wp"][0][0],
                 orbit_infos[0][3]["wp"][3][0], orbit_infos[0][3]["wp"][4][0],
                 orbit_infos[0][3]["wp"][5][0], orbit_infos[0][3]["wp"][6][0]]
    sample_o0 = rref(sample_o0)
    rows_o0 = []
    rows_19 = []
    for N in range(1, 8):
        pts = [p for p in range(1, 8) if (popcount(p & N) & 1) == 0]
        rows_o0.extend(line_rows_for_basis(2, Us0, sample_o0, pts[0], pts[1], N)[0])
        proj_q = [q & ((1 << 18) - 1) for q in sample_o0]
        rows_19.extend(line_rows_for_basis(1, [(4,), (2,), (1,)], proj_q, pts[0], pts[1], N)[0])
    n_cols_n = 3 * len(sample_o0)
    mask_proj = (1 << (n_cols_n + 3)) - 1
    proj_o0 = rref([r & mask_proj for r in rows_o0])
    span_19 = rref(rows_19)
    # Check inclusion: every row of proj_o0 lies in span_19
    for r in proj_o0:
        assert len(rref(span_19 + [r])) == len(span_19)
    print(f"Gegenprobe 2 (Orbit-0-Projektion auf m19): dim_B={len(sample_o0)} "
          f"rk(Orbit0)={len(rref(rows_o0))} rk(Proj21)={len(proj_o0)} <= rk(m19)={len(span_19)}")

    # Gegenprobe 3: falsified Orbit-6 condition (drop st on CM#1 check vs true on non-admissible W0)
    w0_6 = orbit_infos[6][3]["w0"]
    rows_w0_6_ok = []
    rows_w0_6_bad = []
    for N in range(1, 8):
        pts = [p for p in range(1, 8) if (popcount(p & N) & 1) == 0]
        rows_w0_6_ok.extend(line_rows_for_basis(2, Us6, w0_6, pts[0], pts[1], N)[0])
        rows_w0_6_bad.extend(line_rows_for_basis(2, Us6, w0_6, pts[0], pts[1], N, drop_st=True)[0])
    rk_ok = len(rref(rows_w0_6_ok))
    rk_bad = len(rref(rows_w0_6_bad))
    print(f"Gegenprobe 3 (Orbit-6 W0 mit/ohne st-Koeffizient): mit_st={rk_ok}/16 ohne_st={rk_bad}/16")
    assert rk_ok == 12 and rk_bad > 12

    print("\n== Teil E: Profilarithmetik m = 20, r = 98 (k = 2) ==")
    m, k, g, d, e, h, n = 20, 2, 0, 0, 0, 4, 6
    assert m - 8 * k == 2 * g + 3 * d + 3 * e + h
    assert n == 3 * k + g + d + e
    dimS = 2 * m - k - g
    dimJ = m
    dimHP1 = 3 * n
    dimHP2 = 6 * n
    dimC = 3 * m + g + d
    dimJ30 = 3 * m - dimS
    print(f"m={m} r={5*m-k} k={k} profil={(g,d,e,h,n)}: dimJ={dimJ} dimHP1={dimHP1} "
          f"dim(J/HP1)={dimJ-dimHP1} dimHP2={dimHP2} dimS={dimS} dim(S/HP2)={dimS-dimHP2} "
          f"dimC={dimC} |Omega|=dimJ30={dimJ30} |Y|={5*m-k-dimJ30} dim(J30/Koszul)={dimJ30-3*n}")
    assert (dimJ - dimHP1, dimS - dimHP2, dimJ30, dimJ30 - 3 * n) == (2, 2, 22, 4)

    print("\nERGEBNIS: OK")
    return 0


if __name__ == "__main__":
    sys.exit(main())
