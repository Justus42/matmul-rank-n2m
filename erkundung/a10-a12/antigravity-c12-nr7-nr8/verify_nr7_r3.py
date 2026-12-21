#!/usr/bin/env python3
"""Exact finite checks for C12 remainder Nr. 7 (rank 3) over F2.

Coordinates on the outer space A = F2^3:
  E = Y0,  A = Y1,  P0 = (0, 1, 0),  Q1 = (0, 0, 1),  Q2 = (0, 1, 1).
Here E = {Y0 = 0} = {P0, Q1, Q2}, and U_F = E * j0 = E' * k, f = A * j0,
with j0 binary supported on {P0, Q1}, and S_Y having defect 1 at P0.

Using the exact same H0 / D_rel / (T4 = Q1 x j0, T5) reduction as Nr. 8:
  - H0 = ker(Lambda : H -> K) is binary of dimension 3 (T1, T2, T3 : W -> F2^3),
    with u = w = 0 on H0 and 9 independent forms in W*.
  - dim D_rel = 5, D_rel = H0 + <T4, T5>, m(s, t) = s, x2^(5)(s, t) = t,
    so s | V0 (on Color 1: beta = Q1), and A(v) x T5(Q(v)) = (t/s) * V0(t, v).
  - h4 = T5 + z * T4 + sum_{j=1}^3 mu_j * T_j.

The binary linear dependence of T5 = (t0, t1, t2) splits into three subcases:
  - Subcase I:  alpha . Q1 = 0 and (j0 in H0*P1 or c_g = 0).
                Identical equation to Nr. 8 -> EXCLUDED.
  - Subcase II: j0 in H0*P1 and alpha . Q1 = 1.
                alpha = r4 = (a0, a1, 1), r_j = s_j + mu_j*r4 + z*p_j,
                j0 = sum_j p_j*h_j, alpha . T5 = sum_j s_j*h_j.
                Verify: kappa = 1 + z uniquely; frame counts on supp(U) and Type 0.
                Also verify the binary-k0 projection when P0 in {E' = 0}.
                Also verify the Y-point constraints on p = (p1, p2, p3) for all 6 E' != E.
  - Subcase III: j0 not in H0*P1 and (alpha . Q1, c_g) != (0, 0).
                gamma = z*(alpha . Q1) + c_g != 0,
                gamma * j0 = (alpha . a) * h4 + sum_j (s_j + mu_j*(alpha . a)) * h_j.
                Verify the binary-k0 frame counts when P0 in {E' = 0}.
"""

from itertools import product


def vec3(x):
    return ((x) & 1, (x >> 1) & 1, (x >> 2) & 1)


def ev(f, v):
    return (f[0] & v[0]) ^ (f[1] & v[1]) ^ (f[2] & v[2])


def cross(a, b):
    return (
        a[1] * b[2] ^ a[2] * b[1],
        a[2] * b[0] ^ a[0] * b[2],
        a[0] * b[1] ^ a[1] * b[0],
    )


def poly_mul(p, q):
    r = {}
    for dp, cp in p.items():
        if not cp:
            continue
        for dq, cq in q.items():
            if not cq:
                continue
            r[dp + dq] = r.get(dp + dq, 0) ^ 1
    return {k: v for k, v in r.items() if v}


def poly_add(p, q):
    r = dict(p)
    for d, c in q.items():
        r[d] = r.get(d, 0) ^ c
    return {k: v for k, v in r.items() if v}


def lp(cs, ct):
    p = {}
    if cs:
        p[0] = 1
    if ct:
        p[1] = 1
    return p


def lf(f, a, b):
    return lp(ev(f, a), ev(f, b))


def bdet(p, q):
    return (p.get(0, 0) & q.get(1, 0)) ^ (p.get(1, 0) & q.get(0, 0))


def p_int(p):
    return sum(1 << d for d, c in p.items() if c)


def p_gcd(a, b):
    while b:
        da, db = a.bit_length() - 1, b.bit_length() - 1
        if da < db:
            a, b = b, a
            da, db = db, da
        a ^= b << (da - db)
    return a


def p_div(a, b):
    q, db = 0, b.bit_length() - 1
    while a and a.bit_length() - 1 >= db:
        s = a.bit_length() - 1 - db
        q ^= 1 << s
        a ^= b << s
    return q


def ratio(num, den):
    if num == 0:
        return (0, 1)
    g = p_gcd(num, den)
    return (p_div(num, g), p_div(den, g))


Y0, Y1, Y2 = (1, 0, 0), (0, 1, 0), (0, 0, 1)
P0, Q1, Q2 = (0, 1, 0), (0, 0, 1), (0, 1, 1)
PS, PT, PST = lp(1, 0), lp(0, 1), lp(1, 1)
FRAMES = [(vec3(a), vec3(b)) for a in range(1, 8) for b in range(1, 8) if a != b]
E_PRIME_LIST = [
    ("Y1 (Q1)", (0, 1, 0)),
    ("Y0+Y1 (Q1)", (1, 1, 0)),
    ("Y2 (P0)", (0, 0, 1)),
    ("Y0+Y2 (P0)", (1, 0, 1)),
    ("Y1+Y2 (Q2)", (0, 1, 1)),
    ("Y0+Y1+Y2 (Q2)", (1, 1, 1)),
]


def t5_sols(a, b, g_p):
    y0p, y1p = lf(Y0, a, b), lf(Y1, a, b)
    v0 = (poly_mul(y1p, g_p), poly_mul(y0p, g_p), {})
    if any(c.get(2, 0) for c in v0):
        return None
    rhs = tuple({d + 1: c for d, c in comp.items()} for comp in v0)
    ap = [lf(e, a, b) for e in (Y0, Y1, Y2)]
    out = []
    for x in range(8):
        m0 = vec3(x)
        for y in range(8):
            m1 = vec3(y)
            tp = [lp(m0[i], m1[i]) for i in range(3)]
            cr = (
                poly_add(poly_mul(ap[1], tp[2]), poly_mul(ap[2], tp[1])),
                poly_add(poly_mul(ap[2], tp[0]), poly_mul(ap[0], tp[2])),
                poly_add(poly_mul(ap[0], tp[1]), poly_mul(ap[1], tp[0])),
            )
            if cr == rhs:
                out.append(tp)
    return out


def verify_subcase_ii_cancellation():
    # Verify: r4*(s_j^2 + mu*r4^2 + z*p_j^2) + r4^2*(s_j + mu*r4 + z*p_j)
    #       = det(s_j(A), r4(A))*s*t*(s+t) + z*det(p_j(A), r4(A))*s*t*(s+t).
    # In particular, mu cancels identically!
    st_stp = {1: 1, 2: 1}
    checked = 0
    for a, b in FRAMES:
        for r4_i in (4, 5, 6, 7):  # alpha.Q1 = 1
            r4 = vec3(r4_i)
            r4p = lf(r4, a, b)
            r4sq = poly_mul(r4p, r4p)
            r4cb = poly_mul(r4sq, r4p)
            assert poly_add(r4cb, r4cb) == {}
            for pj_i in range(8):
                pjp = lf(vec3(pj_i), a, b)
                pjsq = poly_mul(pjp, pjp)
                z_part = poly_add(poly_mul(r4p, pjsq), poly_mul(r4sq, pjp))
                assert z_part == (st_stp if bdet(pjp, r4p) else {})
                checked += 1
    print(f"[OK] Subcase II Frobenius cancellation verified on {checked} triples (frame, r4, p_j).")


def verify_subcase_ii_frames():
    print("\n=== Subcase II: j0 in H0*P1, alpha.Q1 = 1 ===")
    for a0, a1 in product((0, 1), repeat=2):
        r4 = (a0, a1, 1)
        c1_keys, c2_keys = {}, {}
        for label, g_p, out in [("C1", PT, c1_keys), ("C2", PS, c2_keys)]:
            for a, b in FRAMES:
                ep = lf(Y0, a, b)
                if (label == "C1" and ep != PS) or (label == "C2" and ep != PT):
                    continue
                sols = t5_sols(a, b, g_p)
                if sols is None:
                    continue
                rp = lf(r4, a, b)
                at5 = {}
                for i in range(3):
                    if r4[i]:
                        at5 = poly_add(at5, sols[0][i])
                ct = bdet(at5, rp)
                dt = bdet(g_p, rp)
                # Verify invariance across both T5 solutions
                at5_2 = {}
                for i in range(3):
                    if r4[i]:
                        at5_2 = poly_add(at5_2, sols[1][i])
                assert bdet(at5_2, rp) == ct
                if not rp:
                    assert ct == 0 and dt == 0
                    key = "r4=0"
                else:
                    key = ratio(ct ^ (dt << 1), p_int(rp))
                out.setdefault(key, []).append((a, b, rp))
        common = [k for k in (set(c1_keys) & set(c2_keys)) if k != "r4=0"]
        assert common == [(1, 1)], f"Unexpected common keys: {common}"
        c1_ok = c1_keys[(1, 1)]
        c2_ok = c2_keys[(1, 1)]
        c2_zero = c2_keys.get("r4=0", [])
        # Type 0 frames with g != 0 and c_t = d_t = 0
        t0_ok = []
        for a, b in FRAMES:
            if lf(Y0, a, b) != {}:
                continue
            rp = lf(r4, a, b)
            for g in (1, 2, 3):
                gp = lp(g & 1, (g >> 1) & 1)
                sols = t5_sols(a, b, gp)
                if sols is None:
                    continue
                at5 = {}
                for i in range(3):
                    if r4[i]:
                        at5 = poly_add(at5, sols[0][i])
                if bdet(at5, rp) == 0 and bdet(gp, rp) == 0:
                    t0_ok.append((a, b, g))
        ns = {cross(a, b) for a, b, _ in c1_ok + c2_ok + c2_zero}
        print(
            f"  r4={r4}: kappa/(1+z)=1 unique; "
            f"C1={len(c1_ok)}, C2(r4=s+t)={len(c2_ok)}, C2(r4=0)={len(c2_zero)}, "
            f"Type0(g!=0)={len(t0_ok)}, supp(U)-normals={len(ns)}"
        )


def verify_subcase_ii_y_p_restriction():
    # In Subcase II, j0 = sum_{j=1}^3 p_j(a) h_j vanishes at the 5 Fano points outside {P0, Q1}.
    # The 3 non-exceptions among them are Q2 and the 2 points R1, R2 in {E'=0} \ {E=0}.
    # At every non-exception P outside {P0, Q1}, D_P = R(P)^perp, so p(P) in K * R(P).
    # Since p4 = 0, if r4(P) != 0 then p(P) = 0 (exact binary zero!).
    # Check how many of {Q2, R1, R2} have r4(P) != 0 for every (E', r4) pair.
    print("\n=== Subcase II: forced binary zeros of p = (p1, p2, p3) on {Q2, R1, R2} ===")
    all_pts = [vec3(i) for i in range(1, 8)]
    for ep_name, Ep in E_PRIME_LIST:
        r_pts = [p for p in all_pts if ev(Ep, p) == 0 and ev(Y0, p) != 0]
        assert len(r_pts) == 2
        check_pts = [Q2] + r_pts
        for a0, a1 in product((0, 1), repeat=2):
            r4 = (a0, a1, 1)
            zeros = [p for p in check_pts if ev(r4, p) != 0]
            # Also check if a binary rank-1 p (vanishing on a line M) can vanish at all `zeros`
            # without vanishing at P0 or Q1:
            if len(zeros) == 2:
                # unique line through the two zeros
                z0, z1 = zeros
                z2 = tuple(x ^ y for x, y in zip(z0, z1))
                # check if z2 in {P0, Q1}
                hits_pq = z2 in (P0, Q1)
                if hits_pq:
                    tag = f"line hits {z2} -> p(P)=0 impossible for rk(p)<=1 (forces rk(p)=0? no, forces p({zeros[0]})=p({zeros[1]})=0 impossible unless M contains z2!)"
                else:
                    # must be E' itself when E' cap E = Q2
                    tag = f"unique line through zeros has 3rd pt {z2} (M = E'? {z2 == Q2 or z2 in r_pts})"
            else:
                tag = f"{len(zeros)} forced zeros"
            print(f"  E'={ep_name:13s}, r4={r4}: |forced zeros|={len(zeros)} at {zeros} ({tag})")


def verify_binary_k0_table():
    # When P0 in {E' = 0}, k is guaranteed binary (k = k0 in W*):
    #   Z_{E'} = {z in W* : z(Q_t(v)) = 0 for all P not in {E'=0}}.
    #   Since z -> E'*z injects into U (dim 1, K35a), dim Z_{E'} <= 1 and k in (Z_{E'})_K.
    # For binary k0, E(A)*j0(Q) = E'(A)*k0(Q) = s*t on supp(U) (and 0 outside).
    # In particular, E'(A) in {s, t} on every frame of supp(U).
    print("\n=== Binary k0 projection: supp(U) frames with E(A), E'(A) in {s, t} and s | A(A) on C1 ===")
    for ep_name, Ep in E_PRIME_LIST:
        p0_on = (ev(Ep, P0) == 0)
        c1 = [
            (a, b) for a, b in FRAMES
            if lf(Y0, a, b) == PS and ev(Y1, b) == 0 and lf(Ep, a, b) in (PS, PT)
        ]
        c2 = [
            (a, b) for a, b in FRAMES
            if lf(Y0, a, b) == PT and lf(Ep, a, b) in (PS, PT)
        ]
        ns = {cross(a, b) for a, b in c1 + c2}
        # Count with Case B r4 = (a0, a1, 1) and kappa = 1+z
        cb_str = []
        for a0, a1 in product((0, 1), repeat=2):
            r4 = (a0, a1, 1)
            c1r = [f for f in c1 if lf(r4, *f) == PST]
            c2r = [f for f in c2 if lf(r4, *f) in ({}, PST)]
            cb_str.append(f"({a0}{a1}1):{len(c1r)}+{len(c2r)}")
        print(
            f"  E'={ep_name:13s} (P0 in E': {str(p0_on):5s}): "
            f"C1={len(c1)}, C2={len(c2)}, normals={len(ns)} | "
            f"CaseB: {', '.join(cb_str)}"
        )


def verify_subcase_iii_summary():
    # In Subcase III, alpha . T5 = sum s_j h_j + c_g j0 with (alpha.Q1, c_g) != (0, 0).
    # For c_g = 1, alpha.Q1 = 0, gamma = 1, so j0 = alpha.T5 + sum s_j h_j.
    # Check that on every Color 1 and Color 2 frame (with s | A(A) on C1),
    # there EXISTS S in P1(F2) with alpha . T5(Q(v)) + S(A(v)) == g(v).
    print("\n=== Subcase III (c_g=1, alpha.Q1=0): local frame compatibility of j0 = alpha.T5 + S(A) ===")
    for name, alpha in [("Y0", Y0), ("Y1", Y1), ("Y0+Y1", (1, 1, 0))]:
        c1_ok, c2_ok = 0, 0
        for label, g_p in [("C1", PT), ("C2", PS)]:
            for a, b in FRAMES:
                ep = lf(Y0, a, b)
                if (label == "C1" and ep != PS) or (label == "C2" and ep != PT):
                    continue
                sols = t5_sols(a, b, g_p)
                if sols is None:
                    continue
                ok = False
                for tp in sols:
                    at5 = {}
                    for i in range(3):
                        if alpha[i]:
                            at5 = poly_add(at5, tp[i])
                    need = poly_add(at5, g_p)
                    for si in range(8):
                        if lf(vec3(si), a, b) == need:
                            ok = True
                            break
                    if ok:
                        break
                if ok:
                    if label == "C1":
                        c1_ok += 1
                    else:
                        c2_ok += 1
        print(f"  alpha={name:5s}: C1={c1_ok}/4, C2={c2_ok}/12")


if __name__ == "__main__":
    verify_subcase_ii_cancellation()
    verify_subcase_ii_frames()
    verify_subcase_ii_y_p_restriction()
    verify_binary_k0_table()
    verify_subcase_iii_summary()
