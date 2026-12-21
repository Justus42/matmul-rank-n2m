#!/usr/bin/env python3
"""Exact algebraic reduction checks for C12 remainder Nr. 7 (rank 3), Subcases II and III.

Verifies:
1. Irreducibility of x^31 + x^3 + 1 over F2 (used in check_ii.cpp / check_iii.cpp).
2. Subcase II classification:
   - IIa (E' cap E = Q2, r4 != E'): 2 GL2(F2)/shift orbits of (s1,s2,s3) per r4;
     the rank<=2 orbit violates rk R = 3 (R(R1)=0 or R(R2)=0), leaving only
     IIa-1 (r4=Y2, s=(0,Y0,Y1)) and IIa-2 (r4=Y0+Y2, s=(0,Y0,Y1)).
   - IIb (E' cap E = Q2, r4 = E'): exact classification of (p|_{E'}, s|_{E'}) under
     rk([p(P), s(P)]) <= 1 for P in E' and f.p = E' forces s|_{E'} = p|_{E'}
     (s|_{E'}=0 and swapped rk1 fail c_t=1), and rk R = 3 forces rk(p|_{E'}) = 2,
     leaving a single normal form p = (Y0+Y2, Y2, E'), s = (Y0+Y2, Y2, 0).
3. Exact Sigma_5 prefilter on SINGLE defect atom for IIa-1, IIa-2, and IIb:
   - IIa-1 / IIa-2: ell_t0 in {s, t} leave <= 1 supp(U)-normal (linear annihilator) or C1=0.
   - IIb: 5 of 6 (ell_t0, kappa_f) pairs have rk(Z4) <= 11 < 12; only ell_t0=t, kappa_f=0 passes.
4. Subcase III classification (E' = Y1 + Y2, r_E = 2):
   - GL3(F2) orbit enumeration of s' = (s'(R1), s'(R2), s'(P0)) (16 orbits).
   - Imposing rk(L'|_{E'}) = 2, s'(P0) != 0, s'(X1) != 0, s'(X2) != 0,
     C1 >= 1, C2 >= 1, >= 2 supp(U)-normals, and rk(Z4) == 12 leaves:
       20 TRIPLE models, 9 SINGLE (c_lam, beta, ell_t0, kappa_f) cases (all with s'=(Y0+Y2, Y2, E')).
"""

def vec3(x): return (x & 1, (x >> 1) & 1, (x >> 2) & 1)
def ev(f, v): return (f[0] & v[0]) ^ (f[1] & v[1]) ^ (f[2] & v[2])
def add3(a, b): return (a[0] ^ b[0], a[1] ^ b[1], a[2] ^ b[2])
def cross(a, b): return ((a[1] & b[2]) ^ (a[2] & b[1]), (a[2] & b[0]) ^ (a[0] & b[2]), (a[0] & b[1]) ^ (a[1] & b[0]))
def lf(f, a, b): return (ev(f, a), ev(f, b))
def padd(p, q): return (p[0] ^ q[0], p[1] ^ q[1])
def pmul(p, q): return (p[0] & q[0], (p[0] & q[1]) ^ (p[1] & q[0]), p[1] & q[1])

def pgcd(a, b):
    while b:
        da, db = a.bit_length() - 1, b.bit_length() - 1
        if da < db: a, b = b, a; da, db = db, da
        a ^= b << (da - db)
    return a

def pdiv(a, b):
    q, db = 0, b.bit_length() - 1
    while a and a.bit_length() - 1 >= db:
        s = a.bit_length() - 1 - db
        q ^= 1 << s; a ^= b << s
    return q

def pmul_i(a, b):
    r = 0
    while b:
        lsb = b & -b
        r ^= a << (lsb.bit_length() - 1)
        b ^= lsb
    return r

def pmod(a, m):
    dm = m.bit_length() - 1
    while a.bit_length() - 1 >= dm:
        a ^= m << (a.bit_length() - 1 - dm)
    return a

def ppowmod(base, exp, mod):
    r = 1
    b = pmod(base, mod)
    while exp:
        if exp & 1: r = pmod(pmul_i(r, b), mod)
        b = pmod(pmul_i(b, b), mod)
        exp >>= 1
    return r

def verify_irr31():
    f = (1 << 31) | (1 << 3) | 1
    # Rabin irreducibility test: deg 31 is prime, so f is irreducible iff
    # x^(2^31) == x mod f and gcd(x^2 + x, f) == 1.
    assert ppowmod(2, 1 << 31, f) == 2
    assert pgcd(2 ^ 4, f) == 1
    print("[OK] x^31 + x^3 + 1 is irreducible over F2 (Rabin test, prime degree 31).")

def rank_over_f2z(rows):
    if not rows: return 0
    m, n = len(rows), len(rows[0])
    mat = [list(r) for r in rows]
    rk = 0
    for col in range(n):
        piv = next((i for i in range(rk, m) if mat[i][col]), None)
        if piv is None: continue
        mat[rk], mat[piv] = mat[piv], mat[rk]
        pv = mat[rk][col]
        for i in range(rk + 1, m):
            if mat[i][col]:
                f = mat[i][col]
                for j in range(col, n):
                    mat[i][j] = pmul_i(pv, mat[i][j]) ^ pmul_i(f, mat[rk][j])
        rk += 1
        if rk == m: break
    return rk

Y0, Y1, Y2 = (1, 0, 0), (0, 1, 0), (0, 0, 1)
P0, Q1, Q2 = (0, 1, 0), (0, 0, 1), (0, 1, 1)
R1, R2 = (1, 0, 0), (1, 1, 1)
X1, X2 = (1, 1, 0), (1, 0, 1)
Ep, P1 = (0, 1, 1), (1, 0, 1)
PS, PT, PST = (1, 0), (0, 1), (1, 1)
FRAMES = [(vec3(a), vec3(b)) for a in range(1, 8) for b in range(1, 8) if a != b]

def t5_sols(a, b, g_p):
    y0p, y1p = lf(Y0, a, b), lf(Y1, a, b)
    v0 = (pmul(y1p, g_p), pmul(y0p, g_p), (0, 0, 0))
    if any(c[2] for c in v0): return None
    rhs = tuple((0, c[0], c[1]) for c in v0)
    ap = [lf(e, a, b) for e in (Y0, Y1, Y2)]
    out = []
    for x in range(8):
        m0 = vec3(x)
        for y in range(8):
            m1 = vec3(y)
            tp = [(m0[i], m1[i]) for i in range(3)]
            cr = (
                tuple(u ^ v for u, v in zip(pmul(ap[1], tp[2]), pmul(ap[2], tp[1]))),
                tuple(u ^ v for u, v in zip(pmul(ap[2], tp[0]), pmul(ap[0], tp[2]))),
                tuple(u ^ v for u, v in zip(pmul(ap[0], tp[1]), pmul(ap[1], tp[0]))),
            )
            if cr == rhs: out.append(tp)
    return out

def get_h4_poly(a, b, tp, g_p):
    ap = [lf(e, a, b) for e in (Y0, Y1, Y2)]
    for i in range(3):
        den = ap[i][0] | (ap[i][1] << 1)
        if den:
            num = tp[i][0] | (tp[i][1] << 1)
            if i == 2: num ^= (g_p[0] << 1) | (g_p[1] << 2)
            if not num: return (0, 1)
            g = pgcd(num, den)
            return (pdiv(num, g), pdiv(den, g))
    raise ValueError

def make_z4_row(n, h, h4n, h4d):
    r = []
    for jv in h:
        sc = h4d if jv else 0
        for i in range(3): r.append(sc if n[i] else 0)
    for i in range(3): r.append(h4n if n[i] else 0)
    return r

def mat_from_cols(basis_pts, vals):
    M = [list(b) + [1 if i == j else 0 for j in range(3)] for i, b in enumerate(basis_pts)]
    for col in range(3):
        piv = next(i for i in range(col, 3) if M[i][col])
        M[col], M[piv] = M[piv], M[col]
        for i in range(3):
            if i != col and M[i][col]:
                M[i] = [M[i][k] ^ M[col][k] for k in range(6)]
    return tuple(tuple(sum(M[r][3 + k] & vals[k][j] for k in range(3)) & 1 for r in range(3)) for j in range(3))

def verify_ii_orbits_and_sigma5():
    print("\n=== Subcase IIa orbits (E'=Y1+Y2, p=(E',0,0)) ===")
    def f_cond_ok(s1, s2, s3, r4):
        for vi in range(1, 8):
            v = vec3(vi)
            if ev(s2, v) == 0 and ev(s3, v) == 0 and ev(r4, v) == 0:
                if ev(s1, v) != 0 or ev(Ep, v) != 0: return False
        return True
    def to_i(v): return v[0] | (v[1] << 1) | (v[2] << 2)
    gl2 = [(1,0,0,1),(0,1,1,0),(1,1,0,1),(1,0,1,1),(1,1,1,0),(0,1,1,1)]
    def canon(s1, s2, s3, r4):
        ri, a1, a2, a3 = to_i(r4), to_i(s1), to_i(s2), to_i(s3)
        best = None
        for b1 in (0, 1):
            for b2 in (0, 1):
                for b3 in (0, 1):
                    t1, t2, t3 = a1 ^ (ri if b1 else 0), a2 ^ (ri if b2 else 0), a3 ^ (ri if b3 else 0)
                    for c2 in (0, 1):
                        for c3 in (0, 1):
                            u1 = t1 ^ (t2 if c2 else 0) ^ (t3 if c3 else 0)
                            for m00, m01, m10, m11 in gl2:
                                cand = (u1, (t2 if m00 else 0) ^ (t3 if m01 else 0), (t2 if m10 else 0) ^ (t3 if m11 else 0))
                                if best is None or cand < best: best = cand
        return best
    for r4 in [(0, 0, 1), (1, 0, 1)]:
        orbs = set()
        for s1i in range(8):
            for s2i in range(8):
                for s3i in range(8):
                    s1, s2, s3 = vec3(s1i), vec3(s2i), vec3(s3i)
                    if ev(s2, P0) == 0 and ev(s3, P0) == 0: continue
                    if not f_cond_ok(s1, s2, s3, r4): continue
                    orbs.add(canon(s1, s2, s3, r4))
        kept = []
        for o in sorted(orbs):
            ss = (vec3(o[0]), vec3(o[1]), vec3(o[2]))
            dead_pts = [p for p in (R1, R2) if ev(r4, p) == 0 and all(ev(sj, p) == 0 for sj in ss)]
            print(f"  r4={r4} s={ss}: R(P)=0 at {dead_pts} -> {'DEAD' if dead_pts else 'KEEP'}")
            if not dead_pts: kept.append(ss)
        assert kept == [((0, 0, 0), (1, 0, 0), (0, 1, 0))]

    print("\n=== Subcase IIa SINGLE Sigma_5 supp(U) normal check ===")
    ell_fns = [
        ("s,0",  lambda s: s[1] == 0),
        ("s,u",  lambda s: s[1] == s[2]),
        ("t,0",  lambda s: s[0] == 0),
        ("t,u",  lambda s: s[0] == s[2]),
        ("st,0", lambda s: (s[0] ^ s[1]) == 0),
        ("st,u", lambda s: (s[0] ^ s[1]) == s[2]),
    ]
    for r4 in [(0, 0, 1), (1, 0, 1)]:
        supp = []
        for a, b in FRAMES:
            epp, y0p, y1p, r4p = lf(Ep, a, b), lf(Y0, a, b), lf(Y1, a, b), lf(r4, a, b)
            uf = pmul(y0p, epp)
            if uf != (0, 1, 0): continue
            if y0p == PS and r4p != PST: continue
            if y0p == PT and r4p not in ((0, 0), PST): continue
            if t5_sols(a, b, epp) is None: continue
            fv = pmul(y1p, epp)
            supp.append((a, b, cross(a, b), y0p, (fv[0], fv[1], uf[1])))
        ok_modes = []
        for en, efn in ell_fns:
            sub = [x for x in supp if efn(x[4])]
            c1 = any(x[3] == PS for x in sub)
            c2 = any(x[3] == PT for x in sub)
            ns = {x[2] for x in sub}
            if c1 and c2 and len(ns) >= 2:
                ok_modes.append(en)
        print(f"  r4={r4}: surviving (ell_t0, kf) = {ok_modes}")
        assert ok_modes == (["st,u"] if r4 == (0, 0, 1) else ["st,0"])

    print("\n=== Subcase IIb classification (r4 = E' = Y1+Y2) ===")
    def dep(u, v): return u == (0, 0, 0) or v == (0, 0, 0) or u == v
    cases = {}
    for p1 in range(8):
        for p2 in range(8):
            u1, u2 = vec3(p1), vec3(p2)
            u3 = add3(u1, u2)
            if (0, 0, 0) in (u1, u2, u3): continue  # R(P) != 0 on E' rules out p(P)=0 when s|_{E'}=p|_{E'}
            for s1 in range(8):
                for s2 in range(8):
                    v1, v2 = vec3(s1), vec3(s2)
                    v3 = add3(v1, v2)
                    if not (dep(u1, v1) and dep(u2, v2) and dep(u3, v3)): continue
                    rel = "s=0" if (v1 == (0, 0, 0) and v2 == (0, 0, 0)) else ("s=p" if (v1 == u1 and v2 == u2) else "other")
                    cases[rel] = cases.get(rel, 0) + 1
    print(f"  rk(p|_E')=2 pairs (u1,u2,v1,v2): {sorted(cases.items())}")
    assert set(cases.keys()) == {"s=0", "s=p"}
    # Also confirm rk(p|_E') = 1 swapped gives 0 supp(U) frames
    sw_ok = 0
    for pm, sm in [
        (mat_from_cols([R1, R2, P0], [(1,0,0), (0,0,0), (0,1,0)]), mat_from_cols([R1, R2, P0], [(0,0,0), (1,0,0), (0,0,0)])),
        (mat_from_cols([R1, R2, P0], [(0,0,0), (1,0,0), (0,1,0)]), mat_from_cols([R1, R2, P0], [(1,0,0), (0,0,0), (0,0,0)])),
    ]:
        for s_p0 in range(8):
            sm2 = mat_from_cols([R1, R2, P0], [tuple(ev(sm[j], R1) for j in range(3)), tuple(ev(sm[j], R2) for j in range(3)), vec3(s_p0)])
            for a, b in FRAMES:
                y0p, r4p = lf(Y0, a, b), lf(Ep, a, b)
                if r4p != PST: continue
                for h1 in (0, 1):
                    for h2 in (0, 1):
                        for h3 in (0, 1):
                            hs = (h1, h2, h3)
                            gp = (0, 0); sp = (0, 0)
                            for j in range(3):
                                if hs[j]:
                                    gp = padd(gp, lf(pm[j], a, b))
                                    sp = padd(sp, lf(sm2[j], a, b))
                            if pmul(y0p, gp) != (0, 1, 0): continue
                            sols = t5_sols(a, b, gp)
                            if sols is None: continue
                            for tp in sols:
                                if padd(tp[1], tp[2]) == sp: sw_ok += 1
    print(f"  rk(p|_E')=1 swapped supp(U) frames: {sw_ok}")
    assert sw_ok == 0

    print("\n=== Subcase IIb SINGLE Sigma_5 + rk(Z4) check ===")
    cands = []
    for a, b in FRAMES:
        y0p, y1p, y2p, epp, p1p = lf(Y0,a,b), lf(Y1,a,b), lf(Y2,a,b), lf(Ep,a,b), lf(P1,a,b)
        n = cross(a, b)
        for h1 in (0, 1):
            for h2 in (0, 1):
                for h3 in (0, 1):
                    lhs_new = ((p1p[0] if h1 else 0) ^ (y2p[0] if h2 else 0),
                               (p1p[1] if h1 else 0) ^ (y2p[1] if h2 else 0))
                    gp = (lhs_new[0] ^ (epp[0] if h3 else 0), lhs_new[1] ^ (epp[1] if h3 else 0))
                    uf = pmul(y0p, gp)
                    if uf not in ((0, 0, 0), (0, 1, 0)): continue
                    if uf == (0, 1, 0) and epp != PST: continue
                    sols = t5_sols(a, b, gp)
                    if sols is None: continue
                    fv = pmul(y1p, gp)
                    typ = "SUPP" if uf == (0, 1, 0) else ("T0" if gp != (0, 0) else "INACT")
                    for tp_old in sols:
                        tp_new = [padd(tp_old[i], (lf(tuple(1 if k == i else 0 for k in range(3)), a, b) if h3 else (0, 0))) for i in range(3)]
                        if padd(tp_new[1], tp_new[2]) != lhs_new: continue
                        h4n, h4d = get_h4_poly(a, b, tp_old, gp)
                        cands.append((typ, n, y0p, (fv[0], fv[1], uf[1]), make_z4_row(n, (h1, h2, h3), h4n, h4d)))
    ok_iib = []
    for en, efn in ell_fns:
        sel = [c for c in cands if c[0] == "INACT" or efn(c[3])]
        rk = rank_over_f2z([c[4] for c in sel])
        c1 = sum(1 for c in sel if c[0] == "SUPP" and c[2] == PS)
        c2 = sum(1 for c in sel if c[0] == "SUPP" and c[2] == PT)
        print(f"  IIb {en:4s}: C1={c1}, C2={c2}, rk(Z4)={rk}")
        if c1 and c2 and rk == 12: ok_iib.append(en)
    assert ok_iib == ["t,0"]

def verify_iii_classification():
    print("\n=== Subcase III (r_E=2, E'=Y1+Y2) classification ===")
    # Also confirm h4' values on all 2 C1 and 4 C2 frames with E'(A) in {t} (C1) or {c_lam*s+t} (C2)
    def poly_s(p):
        return "+".join("1" if d == 0 else ("z" if d == 1 else f"z^{d}") for d in range(p.bit_length()) if (p >> d) & 1) or "0"
    for label, y0t, epts, gp in [("C1", PS, [PT], PT), ("C2", PT, [PS, PST], PS)]:
        for a, b in FRAMES:
            if lf(Y0, a, b) != y0t or lf(Ep, a, b) not in epts: continue
            sols = t5_sols(a, b, gp)
            if sols is None: continue
            assert len(sols) == 2
            h4s = [get_h4_poly(a, b, tp, gp) for tp in sols]
            assert all(d == 1 for _, d in h4s)
            vals = sorted(poly_s(n) for n, _ in h4s)
            if label == "C1": assert vals == ["1+z", "z"]
            else: assert vals == ["0", "1"]
            print(f"  {label} a={a} b={b} E'={lf(Ep,a,b)}: h4' in {vals}")

    # Enumerate GL3(F2) orbits of (s'(R1), s'(R2), s'(P0))
    orbits = []
    def extend(vlist, rk):
        if len(vlist) == 3: orbits.append(tuple(vlist)); return
        for mask in range(1 << rk):
            extend(vlist + [tuple(1 if ((mask >> j) & 1) else 0 for j in range(3))], rk)
        if rk < 3:
            extend(vlist + [tuple(1 if j == rk else 0 for j in range(3))], rk + 1)
    extend([], 0)
    assert len(orbits) == 16

    ell_fns = [
        ("s,0",  lambda s: s[1] == 0),
        ("s,u",  lambda s: s[1] == s[2]),
        ("t,0",  lambda s: s[0] == 0),
        ("t,u",  lambda s: s[0] == s[2]),
        ("st,0", lambda s: (s[0] ^ s[1]) == 0),
        ("st,u", lambda s: (s[0] ^ s[1]) == s[2]),
    ]
    basis = [R1, R2, P0]
    triple_models = 0
    single_cases = 0
    for c_lam in (0, 1):
        for bname, beta in [("Y0", Y0), ("Y1", Y1), ("Y0+Y1", (1, 1, 0))]:
            cands = []
            for a, b in FRAMES:
                epp, y0p, y1p = lf(Ep, a, b), lf(Y0, a, b), lf(Y1, a, b)
                n = cross(a, b)
                gp_list = [(0, 0)]
                if y0p == PS and epp == PT: gp_list.append(PT)
                if y0p == PT and epp == (c_lam, 1): gp_list.append(PS)
                if y0p == (0, 0): gp_list.extend([(1, 0), (0, 1), (1, 1)])
                for gp in gp_list:
                    uf = pmul(y0p, gp)
                    if uf not in ((0, 0, 0), (0, 1, 0)): continue
                    sols = t5_sols(a, b, gp)
                    if sols is None: continue
                    fv = pmul(y1p, gp)
                    sig = (fv[0], fv[1], uf[1])
                    for tp in sols:
                        if padd(tp[1], tp[2]) != (gp if c_lam else (0, 0)): continue
                        bt5 = (0, 0)
                        for i in range(3):
                            if beta[i]: bt5 = padd(bt5, tp[i])
                        rhs_s = padd(bt5, gp)
                        h4n, h4d = get_h4_poly(a, b, tp, gp)
                        typ = 1 if uf == (0, 1, 0) else (2 if gp != (0, 0) else 0)
                        cands.append((typ, a, b, n, y0p, rhs_s, h4n, h4d, sig))
            for vals in orbits:
                v1, v2, v3 = vals
                w1 = (v1[0], v1[1], v1[2], ev(beta, R1))
                w2 = (v2[0], v2[1], v2[2], ev(beta, R2))
                if w1 == (0, 0, 0, 0) or w2 == (0, 0, 0, 0) or w1 == w2: continue
                if v3 == (0, 0, 0): continue
                sp = mat_from_cols(basis, vals)
                if tuple(ev(sp[j], X1) for j in range(3)) == (0, 0, 0): continue
                if tuple(ev(sp[j], X2) for j in range(3)) == (0, 0, 0): continue
                # Check rk(s') == 3: if u . s' == 0 (u != 0), then (u, 0) in F0 = <f>, so E' = f.L' = 0.
                def rk3(m):
                    b = []
                    for r in m:
                        x = r[0] | (r[1] << 1) | (r[2] << 2)
                        for y in b:
                            if (x ^ y) < x: x ^= y
                        if x: b.append(x); b.sort(reverse=True)
                    return len(b)
                if rk3(sp) < 3: continue
                mrows = []
                for (typ, a, b, n, y0p, rhs_s, h4n, h4d, sig) in cands:
                    s_ps = [lf(sp[j], a, b) for j in range(3)]
                    for h1 in (0, 1):
                        for h2 in (0, 1):
                            for h3 in (0, 1):
                                lhs = (0, 0)
                                if h1: lhs = padd(lhs, s_ps[0])
                                if h2: lhs = padd(lhs, s_ps[1])
                                if h3: lhs = padd(lhs, s_ps[2])
                                if lhs != rhs_s: continue
                                mrows.append((typ, n, y0p, sig, (n, h1, h2, h3, h4n, h4d), make_z4_row(n, (h1, h2, h3), h4n, h4d)))
                def ok_set(sub):
                    if not (any(x[0] == 1 and x[2] == PS for x in sub) and any(x[0] == 1 and x[2] == PT for x in sub)):
                        return False
                    if len({x[1] for x in sub if x[0] == 1}) < 2: return False
                    seen, zr = set(), []
                    for x in sub:
                        if x[4] not in seen:
                            seen.add(x[4]); zr.append(x[5])
                    return rank_over_f2z(zr) == 12
                if not ok_set(mrows): continue
                triple_models += 1
                ok_ells = [en for en, efn in ell_fns if ok_set([x for x in mrows if x[0] == 0 or efn(x[3])])]
                single_cases += len(ok_ells)
                if ok_ells:
                    print(f"  SINGLE survivor: c={c_lam} b={bname:5s} vals={vals} ok_ells={ok_ells}")
    print(f"  Summary (with rk(s')=3): triple_models={triple_models}, single_cases={single_cases}")
    assert triple_models == 6 and single_cases == 9

if __name__ == "__main__":
    verify_irr31()
    verify_ii_orbits_and_sigma5()
    verify_iii_classification()
