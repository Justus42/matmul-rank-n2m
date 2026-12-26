#!/usr/bin/env python3
"""Independent Python verifier (no shared code with qm_linear6.cpp) for:
  - c=4, h=6, K0=0, dim K1=1 linear sextic models (u=0 plane filter, u=1 (n,u0,u1) filter)
  - Positive control: on Omega, the xi=0 kernel equals {(a1 (x) eta, a0 (x) eta) : eta in L_{a0} cap L_{a1}}
  - Exact cross-check of the 5 surviving u=1, B*>=27 tables and failing samples
  - Exact check of u=0 plane filter on passing and failing witnesses

Usage: python3 -I qm_verify.py [--false-u1-relax]
"""
import sys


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


def gf2_contains(piv, x):
    while x:
        b = x.bit_length() - 1
        if b not in piv:
            return False
        x ^= piv[b]
    return True


def gf2_kernel(rows, nvars):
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


def cross3(a, b):
    a0, a1, a2 = a & 1, (a >> 1) & 1, (a >> 2) & 1
    b0, b1, b2 = b & 1, (b >> 1) & 1, (b >> 2) & 1
    return ((a1 & b2) ^ (a2 & b1)) | (((a2 & b0) ^ (a0 & b2)) << 1) | (((a0 & b1) ^ (a1 & b0)) << 2)


def dot3(a, b):
    return (a & b).bit_count() & 1


def x_col_g(vec18, g):
    return ((vec18 >> g) & 1) | (((vec18 >> (6 + g)) & 1) << 1) | (((vec18 >> (12 + g)) & 1) << 2)


def tensor216(A6, B36):
    out = 0
    for s in range(6):
        if A6 >> s & 1:
            out |= B36 << (36 * s)
    return out


def b_star_of(T):
    all_rows = []
    s = 0
    for p in range(1, 8):
        lp = []
        for tk in T:
            z = 0
            for i in range(3):
                if p >> i & 1:
                    z ^= (tk >> (6 * i)) & 63
            lp.append(z)
            all_rows.append(z)
        s += gf2_rank(lp)
    return 36 - s + gf2_rank(all_rows)


def poly_mul(a, b):
    r = 0
    while b:
        if b & 1:
            r ^= a
        a <<= 1
        b >>= 1
    return r


def det_lin_ok(T, p4=2, p5=1):
    M = [[0] * 3 for _ in range(3)]
    for i in range(3):
        for k in range(3):
            s = 0
            if T[k] >> (i * 6 + 4) & 1:
                s ^= p4
            if T[k] >> (i * 6 + 5) & 1:
                s ^= p5
            M[i][k] = s
    d = (
        poly_mul(M[0][0], poly_mul(M[1][1], M[2][2]) ^ poly_mul(M[1][2], M[2][1]))
        ^ poly_mul(M[0][1], poly_mul(M[1][0], M[2][2]) ^ poly_mul(M[1][2], M[2][0]))
        ^ poly_mul(M[0][2], poly_mul(M[1][0], M[2][1]) ^ poly_mul(M[1][1], M[2][0]))
    )
    return d != 0


def build_all_base_eqs(p4=2, p5=1):
    """Precompute linear equations per left factor A (independent of T)."""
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
                    for q in range(36):
                        b0 = (1 << q) if q < 18 else 0
                        b1 = (1 << (q - 18)) if q >= 18 else 0
                        y0, y1 = x_col_g(b0, g), x_col_g(b1, g)
                        w = cross3(a0, y1) if m == 0 else (cross3(a0, y0) ^ cross3(a1, y1) if m == 1 else cross3(a1, y0))
                        if w >> l & 1:
                            e |= 1 << q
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


BASE_EQS = build_all_base_eqs()


def build_table_cache(T):
    """Independent per-table cache of (aux_tag, tensor216) for each left factor A."""
    X = gf2_kernel(T, 18)
    assert len(X) == 15
    targets = [tensor216(1 << p, y) ^ tensor216(1 << (3 + p), y << 18) for p in range(3) for y in X]
    zero_piv = {}
    caches = []
    for A, is_y, pY, N, nvars, base_eqs in BASE_EQS:
        eqs = base_eqs + list(T) + [t << 18 for t in T]
        ker = gf2_kernel(eqs, nvars)
        aux_piv = {}
        for v in ker:
            a = v >> 36
            cur = v
            while a:
                b = a.bit_length() - 1
                if b in aux_piv:
                    pa, pv = aux_piv[b]
                    a ^= pa
                    cur ^= pv
                else:
                    aux_piv[b] = (a, cur)
                    break
            else:
                B = cur & ((1 << 36) - 1)
                if B:
                    t = tensor216(A, B)
                    while t:
                        bb = t.bit_length() - 1
                        if bb in zero_piv:
                            t ^= zero_piv[bb]
                        else:
                            zero_piv[bb] = t
                            break
        items = [(pa, tensor216(A, pv & ((1 << 36) - 1))) for pa, pv in aux_piv.values()]
        caches.append((is_y, pY, N, items))
    return zero_piv, caches, targets


def eval_cache(zero_piv, caches, targets, filter_mode="univ", plane_a=0, n_y=0, u0=0, u1=0, relax_u1_y=False):
    piv = dict(zero_piv)

    def add(v):
        while v:
            b = v.bit_length() - 1
            if b in piv:
                v ^= piv[b]
            else:
                piv[b] = v
                return True
        return False

    for is_y, pY, N, items in caches:
        r = len(items)
        if not r:
            continue
        if filter_mode == "univ":
            for _, t in items:
                add(t)
        elif filter_mode == "u0":
            if not is_y:
                if not dot3(N, plane_a):
                    for _, t in items:
                        add(t)
            else:
                for m in range(1, 1 << r):
                    g = 0
                    t = 0
                    for i, (pa, pt) in enumerate(items):
                        if m >> i & 1:
                            g ^= pa
                            t ^= pt
                    if not dot3(g, plane_a):
                        add(t)
        elif filter_mode == "u1":
            if not is_y:
                for m in range(1, 1 << r):
                    xi = 0
                    t = 0
                    for i, (pa, pt) in enumerate(items):
                        if m >> i & 1:
                            xi ^= pa
                            t ^= pt
                    v0 = N if (xi & 1) else 0
                    v1 = N if (xi & 2) else 0
                    ok0 = (v0 in (0, n_y)) and (v1 in (0, n_y))
                    ok1 = ((v0 ^ u0) in (0, n_y)) and ((v1 ^ u1) in (0, n_y))
                    if ok0 or ok1:
                        add(t)
            else:
                if relax_u1_y:
                    for _, t in items:
                        add(t)
                elif not dot3(pY, n_y):
                    for m in range(1, 1 << r):
                        g = 0
                        t = 0
                        for i, (pa, pt) in enumerate(items):
                            if m >> i & 1:
                                g ^= pa
                                t ^= pt
                        if g == n_y:
                            add(t)

    grow = 0
    for tg in targets:
        if not gf2_contains(piv, tg):
            add(tg)
            grow += 1
    return 45 - grow


def check_xi0_formula(T):
    """Positive control: on all 42 Omega types, verify the xi=0 solution space
    equals {(a1 (x) eta, a0 (x) eta) : eta in L_{a0} cap L_{a1}}."""
    L = {}
    for p in range(1, 8):
        eqs = []
        for tk in T:
            z = 0
            for i in range(3):
                if p >> i & 1:
                    z ^= (tk >> (6 * i)) & 63
            eqs.append(z)
        ker = gf2_kernel(eqs, 6)
        s = set()
        for m in range(1 << len(ker)):
            v = 0
            for i, b in enumerate(ker):
                if m >> i & 1:
                    v ^= b
            s.add(v)
        L[p] = s

    def pack(a, eta):
        return sum((eta << (6 * i)) for i in range(3) if a >> i & 1)

    for A, is_y, _, _, nvars, base_eqs in BASE_EQS:
        if is_y:
            continue
        a0, a1 = A & 7, A >> 3
        eqs = base_eqs + list(T) + [t << 18 for t in T] + [1 << 36, 1 << 37]
        got = gf2_basis([v & ((1 << 36) - 1) for v in gf2_kernel(eqs, nvars)])
        exp = gf2_basis([pack(a1, eta) | (pack(a0, eta) << 18) for eta in (L[a0] & L[a1])])
        assert len(got) == len(exp), (T, A, len(got), len(exp))
        for k in exp.values():
            assert gf2_contains(got, k)


def main():
    false_relax = "--false-u1-relax" in sys.argv
    u1_survivors = [
        (32, 1024, 65536),
        (96, 1024, 65536),
        (4192, 1024, 65536),
        (4128, 1024, 65536),
        (8288, 1024, 65536),
    ]
    u1_failed_samples = [
        (16, 1153, 65536),
        (16, 1153, 65665),
        (16529, 1024, 65536),
        (17, 5378, 65858),
        (48, 2048, 65536),
    ]

    for T in u1_survivors:
        assert det_lin_ok(T)
        check_xi0_formula(T)
    print(f"XI0_FORMULA_OK tables={len(u1_survivors)}")

    for T in u1_survivors:
        bs = b_star_of(T)
        zp, ca, tg = build_table_cache(T)
        d_univ = eval_cache(zp, ca, tg, "univ")
        assert d_univ == 45
        cnt = 0
        for n in range(1, 8):
            piv = n.bit_length() - 1
            bits = [i for i in range(3) if i != piv]
            reps = [((m & 1) << bits[0]) | (((m >> 1) & 1) << bits[1]) for m in range(4)]
            for u0 in reps:
                for u1 in reps:
                    if eval_cache(zp, ca, tg, "u1", n_y=n, u0=u0, u1=u1) == 45:
                        cnt += 1
        assert cnt > 0
        print(f"VERIFY_U1_PASS B*={bs} T={T} u1_pairs={cnt}")

    for T in u1_failed_samples:
        bs = b_star_of(T)
        assert det_lin_ok(T)
        zp, ca, tg = build_table_cache(T)
        d_univ = eval_cache(zp, ca, tg, "univ")
        n_ok = 0
        for n in range(1, 8):
            piv = n.bit_length() - 1
            bits = [i for i in range(3) if i != piv]
            reps = [((m & 1) << bits[0]) | (((m >> 1) & 1) << bits[1]) for m in range(4)]
            for u0 in reps:
                for u1 in reps:
                    if eval_cache(zp, ca, tg, "u1", n_y=n, u0=u0, u1=u1, relax_u1_y=false_relax) == 45:
                        n_ok += 1
        print(f"VERIFY_U1_FAIL_SAMPLE B*={bs} T={T} univ={d_univ} u1_ok={n_ok}")
        if not false_relax:
            assert n_ok == 0

    zp1, ca1, tg1 = build_table_cache((16, 1153, 65665))
    pl_pass = sum(1 << a for a in range(1, 8) if eval_cache(zp1, ca1, tg1, "u0", plane_a=a) == 45)
    zp2, ca2, tg2 = build_table_cache((48, 2048, 65536))
    pl_fail = sum(1 << a for a in range(1, 8) if eval_cache(zp2, ca2, tg2, "u0", plane_a=a) == 45)
    assert pl_pass == 64 and pl_fail == 0
    print(f"VERIFY_U0_PLANES pass_mask={pl_pass} fail_mask={pl_fail}")

    if false_relax:
        print("COUNTERCHECK_U1_RELAX_Y done")
        sys.exit(7)


if __name__ == "__main__":
    main()
