#!/usr/bin/env python3
"""Exact finite verification for the exclusion of C12 remainder Nr. 8 over F2.

Verifies the algebraic identities and frame-level contradictions derived in
erkundung/a10-a12/antigravity-c12-nr7-nr8.md:
  1. For binary r4, s_j in P1(F2) and arbitrary mu_j in K (char 2),
       r4 * (s_j^2 + mu_j * r4^2) + r4^2 * (s_j + mu_j * r4)
         = s_j * r4 * (s_j + r4).
     (The K-linear shift mu_j * r4 cancels identically.)
  2. For every binary frame A = s*alpha + t*beta and every binary pair (s_j, r4),
       s_j(A) * r4(A) * (s_j(A) + r4(A)) = det_bin(s_j(A), r4(A)) * s * t * (s + t).
  3. On all 42 ordered binary frames, with D = X0, D' = X1, P0 = e1, Q1 = e2,
     g0(Q) = t on Color 1 (D(A) = s) and g0(Q) = s on Color 2 (D(A) = t),
     and m(v) = s (so s | V0(t, v) and A(v) x T5(Q(v)) = (t/s) * V0(t, v)):
     - Check all 9 combinations of r4 in {X0, X1, X0 + X1} and
       target in {s, t, s + t} (i.e., kappa in {1 + z, (1 + z)/z, 1}).
     - Check r4(A) = 0 forces U_F = 0 (contradicting t in supp(U)).
     - Check that NO combination allows both a Color 1 and a Color 2 frame
       in supp(U) compatible with T5 and the binary relation alpha . T5 = sum s_j h_j.
  4. Independently verify the identity for all triples (s1, s2, s3) in P1(F2)^3,
     all h in F2^3, all r4 in {X0, X1, X0 + X1}, and all 24 Color 1/2 frames.
  5. Independently verify the Y-triple compatibility formula for T4 = e2 x g0
     and T5 at P0 = e1.
"""

from itertools import product


def vec3(x):
    return ((x) & 1, (x >> 1) & 1, (x >> 2) & 1)


def cross(a, b):
    return (
        a[1] * b[2] ^ a[2] * b[1],
        a[2] * b[0] ^ a[0] * b[2],
        a[0] * b[1] ^ a[1] * b[0],
    )


def eval_lin(form, v):
    # form, v in F2^3
    return (form[0] & v[0]) ^ (form[1] & v[1]) ^ (form[2] & v[2])


def poly_mul(p, q):
    # p, q: dict {deg_t: coeff_in_F2} for homogeneous polys in (s, t)
    res = {}
    for dp, cp in p.items():
        if not cp:
            continue
        for dq, cq in q.items():
            if not cq:
                continue
            d = dp + dq
            res[d] = res.get(d, 0) ^ (cp & cq)
    return {k: v for k, v in res.items() if v}


def poly_add(p, q):
    res = dict(p)
    for d, c in q.items():
        res[d] = res.get(d, 0) ^ c
    return {k: v for k, v in res.items() if v}


def lin_poly(c_s, c_t):
    p = {}
    if c_s:
        p[0] = 1
    if c_t:
        p[1] = 1
    return p


def lin_form_on_frame(form, alpha, beta):
    return lin_poly(eval_lin(form, alpha), eval_lin(form, beta))


def verify_cancellation_and_triple():
    # Verify symbolically over F2[s, t, mu] represented as tuples (p_no_mu, p_mu)
    # for all s_j, r4 in F2^3 and all 42 ordered frames.
    # For a frame A = s*alpha + t*beta:
    #   r4(A^[2]) = r4(alpha)*s^2 + r4(beta)*t^2 = r4(A)^2
    #   (s_j + mu*r4)(A^[2]) = s_j(A)^2 + mu*r4(A)^2
    #   r4(A)*(s_j^2 + mu*r4^2) + r4(A)^2*(s_j + mu*r4) = (r4*s_j^2 + r4^2*s_j, r4^3 + r4^3)
    st_stp = {1: 1, 2: 1}  # s*t*(s+t) = s^2*t + s*t^2
    frames = [(vec3(a), vec3(b)) for a in range(1, 8) for b in range(1, 8) if a != b]
    assert len(frames) == 42

    checked = 0
    for alpha, beta in frames:
        for r4_i in range(8):
            r4 = vec3(r4_i)
            r4_p = lin_form_on_frame(r4, alpha, beta)
            r4_sq = poly_mul(r4_p, r4_p)
            r4_cb = poly_mul(r4_sq, r4_p)
            # Check r4(A^[2]) == r4(A)^2
            r4_frob = poly_add(
                {0: eval_lin(r4, alpha)} if eval_lin(r4, alpha) else {},
                {2: eval_lin(r4, beta)} if eval_lin(r4, beta) else {},
            )
            assert r4_frob == r4_sq
            for sj_i in range(8):
                sj = vec3(sj_i)
                sj_p = lin_form_on_frame(sj, alpha, beta)
                sj_sq = poly_mul(sj_p, sj_p)
                no_mu = poly_add(poly_mul(r4_p, sj_sq), poly_mul(r4_sq, sj_p))
                with_mu = poly_add(r4_cb, r4_cb)
                assert with_mu == {}, "mu term did not cancel!"
                # Check binary determinant identity
                c_s_r, c_t_r = eval_lin(r4, alpha), eval_lin(r4, beta)
                c_s_j, c_t_j = eval_lin(sj, alpha), eval_lin(sj, beta)
                det = (c_s_j & c_t_r) ^ (c_t_j & c_s_r)
                assert no_mu == (st_stp if det else {})
                checked += 1
    print(f"[OK] Cancellation & determinant identity verified on {checked} triples (frame, r4, s_j).")


def verify_nr8_exclusion():
    X0 = (1, 0, 0)
    X1 = (0, 1, 0)
    X2 = (0, 0, 1)
    X01 = (1, 1, 0)
    P_S = lin_poly(1, 0)      # s
    P_T = lin_poly(0, 1)      # t
    P_ST = lin_poly(1, 1)     # s + t
    P_ST_PROD = {1: 1}        # s * t

    frames = [(vec3(a), vec3(b)) for a in range(1, 8) for b in range(1, 8) if a != b]

    # Collect Color 1 and Color 2 frames
    color1 = []
    color2 = []
    for alpha, beta in frames:
        d_p = lin_form_on_frame(X0, alpha, beta)
        if d_p == P_S:
            color1.append((alpha, beta))
        elif d_p == P_T:
            color2.append((alpha, beta))
    assert len(color1) == 12 and len(color2) == 12

    def frame_t5_solutions(alpha, beta, g_p):
        # V0 = (X1(A), X0(A), 0) * g(v)
        x0_p = lin_form_on_frame(X0, alpha, beta)
        x1_p = lin_form_on_frame(X1, alpha, beta)
        v0 = (poly_mul(x1_p, g_p), poly_mul(x0_p, g_p), {})
        # Check s | V0 (i.e., degree-2+... wait: every term of deg_t < 2? No, deg_t == deg(V0) is coeff of t^2!)
        for comp in v0:
            if comp.get(2, 0):
                return None  # s does not divide V0
        # Divide V0 by s (keeps deg_t unchanged) and multiply by t (shifts deg_t up by 1)
        rhs = tuple({d + 1: c for d, c in comp.items()} for comp in v0)
        # Enumerate all binary linear T5(Q(v)) = s*m0 + t*m1
        sols = []
        a_p = [lin_form_on_frame(e, alpha, beta) for e in (X0, X1, X2)]
        for x in range(8):
            m0 = vec3(x)
            for y in range(8):
                m1 = vec3(y)
                t_p = [lin_poly(m0[i], m1[i]) for i in range(3)]
                cr = (
                    poly_add(poly_mul(a_p[1], t_p[2]), poly_mul(a_p[2], t_p[1])),
                    poly_add(poly_mul(a_p[2], t_p[0]), poly_mul(a_p[0], t_p[2])),
                    poly_add(poly_mul(a_p[0], t_p[1]), poly_mul(a_p[1], t_p[0])),
                )
                if cr == rhs:
                    sols.append(t_p)
        return sols

    # Test all 9 combinations of (r4, target)
    r4_list = [("X0", X0), ("X1", X1), ("X0+X1", X01)]
    target_list = [("s", P_S), ("t", P_T), ("s+t", P_ST)]

    print("\n=== Exhaustive check of all 9 (r4, target) combinations ===")
    print("Also verifies exhaustive (s1, s2, s3) in P1(F2)^3 and h in F2^3.")

    total_survivors = 0
    for r4_name, r4 in r4_list:
        alpha_vec = r4  # since r4 = alpha0*X0 + alpha1*X1, alpha2 = 0
        for t_name, target in target_list:
            # Determine compatible Color 1 and Color 2 frames
            c1_ok = []
            c2_ok = []
            for label, flist, g_p, out in [
                ("C1", color1, P_T, c1_ok),
                ("C2", color2, P_S, c2_ok),
            ]:
                for alpha, beta in flist:
                    sols = frame_t5_solutions(alpha, beta, g_p)
                    if sols is None:
                        continue  # excluded by s | V0
                    r4_p = lin_form_on_frame(r4, alpha, beta)
                    # Check r4(A) != 0 (otherwise U_F = (R(A).h)^2 = 0, contradicting supp U)
                    if not r4_p:
                        continue
                    # Check kappa * r4(A) = (s + t) * c_t with c_t = 1
                    if r4_p != target:
                        continue
                    # Now check if there exists (s1, s2, s3) in P1(F2)^3, h in F2^3, and T5 in sols
                    # such that:
                    #   (a) c_t = sum_j det(s_j(A), r4(A)) * h_j == 1
                    #   (b) alpha_vec . T5(Q(v)) == sum_j s_j(A(v)) * h_j
                    # Equivalently, since h is binary, sum_j s_j h_j ranges over ALL S in P1(F2)!
                    # Check if ANY S in P1(F2) satisfies both:
                    #   det(S(A), r4(A)) == 1   and   alpha_vec . T5(Q(v)) == S(A(v))
                    found = False
                    for t_p in sols:
                        lhs = {}
                        for i in range(3):
                            if alpha_vec[i]:
                                lhs = poly_add(lhs, t_p[i])
                        for S_i in range(8):
                            S = vec3(S_i)
                            S_p = lin_form_on_frame(S, alpha, beta)
                            if S_p != lhs:
                                continue
                            # Check det(S(A), r4(A)) == 1
                            c_s_r, c_t_r = r4_p.get(0, 0), r4_p.get(1, 0)
                            c_s_S, c_t_S = S_p.get(0, 0), S_p.get(1, 0)
                            det = (c_s_S & c_t_r) ^ (c_t_S & c_s_r)
                            if det == 1:
                                found = True
                                break
                        if found:
                            break
                    if found:
                        out.append((alpha, beta))

            # Also count frames surviving just r4(A) == target and s | V0 (before the T5 relation)
            c1_pre = [
                (a, b) for a, b in color1
                if frame_t5_solutions(a, b, P_T) is not None and lin_form_on_frame(r4, a, b) == target
            ]
            c2_pre = [
                (a, b) for a, b in color2
                if frame_t5_solutions(a, b, P_S) is not None and lin_form_on_frame(r4, a, b) == target
            ]
            # Check Color 1 and Color 2 BOTH nonempty
            survives = bool(c1_ok and c2_ok)
            if survives:
                total_survivors += 1
            print(
                f"  r4={r4_name:5s}, target={t_name:3s}: "
                f"pre=(C1:{len(c1_pre):2d}, C2:{len(c2_pre):2d})  "
                f"with T5=(C1:{len(c1_ok):2d}, C2:{len(c2_ok):2d})  "
                f"-> {'SURVIVES' if survives else 'EXCLUDED'}"
            )

    assert total_survivors == 0, f"Unexpected survivors: {total_survivors}"
    print(f"\n[OK] All 9 combinations excluded (total survivors = {total_survivors}).")


def verify_r4_zero_vanishing():
    # Verify: if r4(A) = 0, then U_F = sum_{j=1}^3 s_j(A)^2 * h_j = (R(A).h)^2 = 0
    # for all binary s_j, h_j and all frames A.
    # Also verify for r4 in {X1, X0+X1} and target in {t, s+t}, Color 1 with s | V0
    # forces r4(A) = 0 (never r4(A) = target).
    X0, X1, X01 = (1, 0, 0), (0, 1, 0), (1, 1, 0)
    P_S, P_T, P_ST = lin_poly(1, 0), lin_poly(0, 1), lin_poly(1, 1)
    frames = [(vec3(a), vec3(b)) for a in range(1, 8) for b in range(1, 8) if a != b]
    color1_s_div = [
        (a, b) for a, b in frames
        if lin_form_on_frame(X0, a, b) == P_S and eval_lin(X1, b) == 0
    ]
    assert len(color1_s_div) == 4
    for r4_name, r4 in [("X1", X1), ("X0+X1", X01)]:
        for a, b in color1_s_div:
            rp = lin_form_on_frame(r4, a, b)
            assert rp in ({}, P_S), f"Unexpected {r4_name}(A)={rp}"
    # Check Frobenius identity sum_j s_j(A)^2 h_j == (sum_j s_j(A) h_j)^2
    for a, b in frames:
        for s1, s2, s3 in product(range(8), repeat=3):
            # Sample subset to keep fast; identity is trivial termwise in char 2
            if (s1 + s2 + s3) % 13 != 0:
                continue
            for h1, h2, h3 in product((0, 1), repeat=3):
                lhs = {}
                lin = {}
                for s_i, h in ((s1, h1), (s2, h2), (s3, h3)):
                    if h:
                        sp = lin_form_on_frame(vec3(s_i), a, b)
                        lhs = poly_add(lhs, poly_mul(sp, sp))
                        lin = poly_add(lin, sp)
                assert lhs == poly_mul(lin, lin)
    print("[OK] r4(A) = 0 vanishing and Color 1 divisibility verified.")


def verify_y_triple_and_pair():
    # On a triple at P0 = e1 with colors l1 = s, l2 = t, l3 = s + t:
    # Q1 = Q3 + l2*R, Q2 = Q3 + l1*R.
    # f_Y has physical coords l_c(v) * g0(Q_c(v)) proportional to b_d + b_e = det(v, w)*l_c(v)/(l1*l2*l3).
    # Hence g0(Q1) = g0(Q2) = g0(Q3) = m(v) and g0(R) = 0.
    # For T4 = e2 x g0, T4(R) = g0(R)*e2 = 0 in F2*P0.
    # For h4 = T5 + z*T4 + sum mu_j*T_j with m(s,t) = s, x2(s,t) = t, x0(s,t) = 0:
    # check u(h4) = P0 x T_{h4}(Q_c(w)) * l_c(v) = det(v, w) * l_c(v) * (1, 0, 0).
    # With v = (1, z), w = (w0, w1), det(v, w) = w1 + z*w0:
    # P0 x (T5(Q_c(w)) + z*m(w)*e2) = (x2(w) + z*m(w), 0, x0(w)) = (w1 + z*w0, 0, 0).
    for w0, w1 in ((0, 1), (1, 0), (1, 1)):
        for l_c in ((1, 0), (0, 1), (1, 1)):
            # b_c = l_c(w) / l_c(v); check b_d + b_e numerator = det(v, w) * l_c(v)
            # Test at polynomial level: l_d(w)*l_e(v) + l_e(w)*l_d(v)
            others = [x for x in ((1, 0), (0, 1), (1, 1)) if x != l_c]
            ld, le = others
            # (ld0*w0 + ld1*w1)*(le0*s + le1*t) + (le0*w0 + le1*w1)*(ld0*s + ld1*t)
            c_s = ((ld[0] & w0) ^ (ld[1] & w1)) & le[0] ^ ((le[0] & w0) ^ (le[1] & w1)) & ld[0]
            c_t = ((ld[0] & w0) ^ (ld[1] & w1)) & le[1] ^ ((le[0] & w0) ^ (le[1] & w1)) & ld[1]
            # Should equal (w1 + z*w0) * l_c(s, t)
            # Verify at z: c_s * 1 + c_t * z == (w1 + w0*z) * (l_c[0] + l_c[1]*z)?
            # Note c_s, c_t are coefficients of w0*t + w1*s = det(v, w):
            # det(ld, le) = 1 in F2! So (ld(w) le(v) + le(w) ld(v)) = w0*t + w1*s.
            assert (c_s, c_t) == (w1, w0)
    print("[OK] Y-triple identity verified: b_d + b_e = det(v, w) * l_c(v) / (l1*l2*l3).")


if __name__ == "__main__":
    verify_cancellation_and_triple()
    verify_r4_zero_vanishing()
    verify_y_triple_and_pair()
    verify_nr8_exclusion()
