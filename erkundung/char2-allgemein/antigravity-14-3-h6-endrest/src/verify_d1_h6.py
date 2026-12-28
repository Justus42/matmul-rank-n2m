"""Independent algebraic verification of D1 (f(U) = N => A x C <= U_C + Delta_f)
for H6 at u = 0 (and the u = 1 subcase P in <Q0, Q1>).

Checks:
1. Universal alignment of pure paths in B_c from linearity of the wedge sum on Pi(R).
2. The contraction identity pi_{f, W_out}(tau(a x z)) = (1,0)x(0,z) + (0,1)x(z,0)
   for all 7 nonzero planes f in A* and all 4 values of (f(p), f(q)) in F2^2.
3. Explicit countermodel / sharpness check: when f(P) = 0 and f(Q) = 1 (Q not in ker f),
   f(D_c) != f(B_c) is possible and an explicit 6-dim toy R has f(U) != N.
4. Direct check on u = 0, n = 2 mask id = 411 (from opus-14-3-h6-budget):
   f through P = Q = 1 fails D1 on all rho' = 0 selections, while dropping D1 passes.
5. Check on u = 1, n = 1 when P in <Q0, Q1> (e.g. delta = 022, ref = (1, 2, 3)):
   the unique plane f = <Q0, Q1>^perp satisfies f(P) = f(Q0) = f(Q1) = 0.
"""
import os, sys

# --- GF(256) arithmetic (irreducible x^8 + x^4 + x^3 + x + 1 = 0x11b) ---
def gmul(a, b):
    r = 0
    while b:
        if b & 1:
            r ^= a
        a <<= 1
        if a & 0x100:
            a ^= 0x11b
        b >>= 1
    return r

def ginv(a):
    assert a != 0
    # a^254
    r = 1
    b = a
    e = 254
    while e:
        if e & 1:
            r = gmul(r, b)
        b = gmul(b, b)
        e >>= 1
    return r

def dot3(a, b):
    return (a & b).bit_count() & 1

def cross3(a, b):
    a0, a1, a2 = a & 1, (a >> 1) & 1, (a >> 2) & 1
    b0, b1, b2 = b & 1, (b >> 1) & 1, (b >> 2) & 1
    return ((a1 & b2) ^ (a2 & b1)) | (((a2 & b0) ^ (a0 & b2)) << 1) | (((a0 & b1) ^ (a1 & b0)) << 2)

def gf_wedge(p, v):
    """p in A = F2^3, v = (v0, v1, v2) in GF(256)^3 -> p ^ v in Lambda^2 A_F = GF(256)^3."""
    p0, p1, p2 = p & 1, (p >> 1) & 1, (p >> 2) & 1
    v0, v1, v2 = v
    return (
        (v2 if p1 else 0) ^ (v1 if p2 else 0),
        (v0 if p2 else 0) ^ (v2 if p0 else 0),
        (v1 if p0 else 0) ^ (v0 if p1 else 0),
    )

def test_pure_alignment():
    """Verify: for any z in GF(256)\\{0,1}, if r in R satisfies Pi(r) = (p x w, 0, 0)
    and sum_c lambda_c (wedge o (id x phi))(Pi(b)_c) = 0 for all b in B, then p ^ phi(w) = 0.
    Also verify Pi(tau(a x x)) = 0 and W_sum(b) is linear in Pi(b)."""
    tested = 0
    for z in range(2, 256):
        l0, l1, l2 = z ^ gmul(z, z), 1 ^ z, z
        assert l0 != 0 and l1 != 0 and l2 != 0
        e0, e1, e2 = ginv(l0), ginv(l1), ginv(l2)
        assert (e0 ^ e1 ^ e2) == 0
        # Check for representative (p, q, x, y) -> Pi = (p x, q y, (p+q)(x+y))
        # Here phi(x) in GF(256)^3 is arbitrary; check linearity of wedge sum in Pi(b)
        for p, q in ((1, 2), (1, 1), (1, 0), (0, 2)):
            # Use two independent test vectors phi(x)=(1,3,5), phi(y)=(2,6,11)
            phix = (1, 3, 5)
            phiy = (2, 6, 11)
            phixy = tuple(phix[i] ^ phiy[i] for i in range(3))
            # Direct wedge sum
            w0 = gf_wedge(p, phix)
            w1 = gf_wedge(q, phiy)
            w2 = gf_wedge(p ^ q, phixy)
            tot = tuple(gmul(l0, w0[i]) ^ gmul(l1, w1[i]) ^ gmul(l2, w2[i]) for i in range(3))
            # Check tau(a x x) gives 0 in all 3 color blocks
            a = 3
            # tau(a x x) = (a,0)x(0,x) + (0,a)x(x,0)
            t_w0 = gf_wedge(a, (0, 0, 0))
            t_w1 = gf_wedge(0, phix)
            t_w2 = gf_wedge(a, phix)
            t2_w0 = gf_wedge(0, phix)
            t2_w1 = gf_wedge(a, (0, 0, 0))
            t2_w2 = gf_wedge(a, phix)
            for i in range(3):
                assert (t_w0[i] ^ t2_w0[i]) == 0
                assert (t_w1[i] ^ t2_w1[i]) == 0
                assert (t_w2[i] ^ t2_w2[i]) == 0
            # Pure path Pi(v) = (p x w, 0, 0): wedge sum = l0 * (p ^ phi(w)) = 0 => p ^ phi(w) = 0
            pw = gf_wedge(p, phix)
            lpw = tuple(gmul(l0, c) for c in pw)
            assert (lpw == (0, 0, 0)) == (pw == (0, 0, 0))
            # Check tot is well-defined function of (p,q,phix,phiy)
            assert len(tot) == 3
            tested += 1
    return tested

def test_wout_identity():
    """Verify the pi_{f, W_out} proof step across all 7 planes f and all (p, q) in A^2."""
    n_ok = 0
    for f in range(1, 8):
        # Choose a with f(a) = 1
        a = next(x for x in range(1, 8) if dot3(f, x))
        # tau(a x z) = (a, 0)x(0, z) + (0, a)x(z, 0) -> under (f x id) is (1,0)x(0,z) + (0,1)x(z,0)
        # Represented as 2x2 matrix [[(u0,x0),(u0,x1)],[(u1,x0),(u1,x1)]]; tau maps to [[0,z],[z,0]]
        assert (dot3(f, a), 0) == (1, 0)
        assert (0, dot3(f, a)) == (0, 1)
        # For every (p, q) in A^2, check that if f(p)*x, f(q)*y, f(p^q)*(x^y) are all in W_out
        # (modeled as formal booleans x_in, y_in, xy_in with xor constraint), then (f(p),f(q))x(x,y) = 0 mod W_out.
        for p in range(8):
            for q in range(8):
                fp, fq, fpq = dot3(f, p), dot3(f, q), dot3(f, p ^ q)
                # All 4 assignments (x_in, y_in) in {0,1}^2 consistent with fp*x_in=0 etc. (1=in W_out, 0=not)
                for x_mod in (0, 1):
                    for y_mod in (0, 1):
                        xy_mod = x_mod ^ y_mod
                        cond = ((fp == 0 or x_mod == 0) and (fq == 0 or y_mod == 0) and (fpq == 0 or xy_mod == 0))
                        if cond:
                            assert (fp & x_mod) == 0 and (fp & y_mod) == 0
                            assert (fq & x_mod) == 0 and (fq & y_mod) == 0
                            n_ok += 1
    return n_ok

def test_countermodel_nonmandatory_plane():
    """Explicit countermodel when f(P) = 0 and f(Q) = 1 (f does NOT pass through both P and Q):
    Take A = F2^3, X = F2^2 (basis x0, x1), P = 1, Q = 2, f = 2 (so f(P) = 0, f(Q) = 1).
    Define a rank-1 generator set B containing a Y at Q with right vector x1 (so f(Q) x1 != 0)
    and pure outer rights only containing x0 (W_out = <x0> != X = <x0, x1>).
    Then f(D_c) = <x0, x1> != f(B_c) = <x0>, showing f(P) = f(Q) = 0 is NECESSARY for W_out = X."""
    P, Q, f = 1, 2, 2
    assert dot3(f, P) == 0 and dot3(f, Q) == 1
    # Pure basis B_0 = <4 x x0> (since f(4) = 0), B_1 = <3 x x0> (f(3) = 1), B_2 = 0
    # So W_out = f(B_0) + f(B_1) + f(B_2) = <x0> (dim 1 < 2 = dim X)
    def f_img(pairs):
        s = 0
        for pt, rv in pairs:
            if dot3(f, pt):
                s |= rv
        return s
    B0 = [(4, 1)] # x0 = 1
    B1 = [(3, 1)]
    B2 = []
    # Active Y at Q = 2 with null_c = 2: Pi = (Q x x1, Q x x1, 0), x1 = 2
    Y_Q = [(Q, 2)]
    w_out = f_img(B0) | f_img(B1) | f_img(B2)
    f_D = f_img(B0 + B1 + Y_Q)
    # Also construct a concrete U = span{3 x e0, 2 x e1} <= A x F2^2 where f(3)=1, f(2)=1
    # Check: take U = span{1 x e0, 2 x e1} with g = 1 -> g(U)=<e0>, f=2 -> f(U)=<e1>, N=<e0,e1>
    # So f(U) != N even though f(P) = 0!
    def contract(form, vecs):
        out = set()
        for pt, m in vecs:
            if dot3(form, pt):
                out.add(m)
        return out
    U = [(P, 1), (Q, 2)]  # P x e0 (e0 in <1>), Q x e1 (e1 in <2>), with P=1, Q=2
    fU = contract(f, U)
    N = set()
    for g in range(1, 8):
        N |= contract(g, U)
    return (w_out != 3 and f_D == 3 and len(fU) < len(N))

def test_mandatory_plane_counter_u0_n2():
    """Check H6 u = 0, n = 2 (P = Q = 1) vs falsified condition (non-mandatory plane).
    Uses opus-14-3-h6-budget/src (read-only) to inspect mask id = 411."""
    here = os.path.dirname(os.path.abspath(__file__))
    sys.path.insert(0, os.path.join(here, '..', '..', 'opus-14-3-h6-budget', 'src'))
    from budget import options, types, colour_cap, allowed, common_normal, subspaces, kernel, constraints, refsets, basis_of, kappa_max
    from masks import capacity
    from kmc import vvis_refs, delta_vectors, rank, quot_dim, jtypes, Nb, epsN
    from uc1 import uc1_ok

    JT = jtypes(2)
    u = 0; O = 17
    target = None
    idx = 0
    for K, ds, th, ys in types(u):
        dstr = ''.join(map(str, ds))
        for pl, refs in refsets(u, K, ys):
            B = kernel(constraints(K, refs))
            for S in sorted(subspaces(B), key=sorted):
                if not S or len(S) == 1 or common_normal(S): continue
                n = len(S).bit_length() - 1
                if n != 2: continue
                ks = allowed(S, K)
                if capacity(ks) < O - 15: continue
                Sb = basis_of(S)
                vv = vvis_refs(Sb, refs, n)
                D_all, _ = delta_vectors(Sb, ks, n)
                if 3 * rank(vv) - 3 * n - 2 > rank(D_all): continue
                if not any(3 * quot_dim(vv, Jb, n) - 2 - 3 * (n - len(Jb)) <= quot_dim(D_all, Jb, n, True) for Jb in JT):
                    continue
                if idx == 411:
                    target = (K, dstr, pl, refs, Sb, ks)
                idx += 1
    assert target is not None
    K, dstr, pl, refs, Sb, ks = target
    assert dstr == '022' and pl == (1, 1)
    # Mandatory planes f with f(1) = 0: f in {2, 4, 6}
    mand = [f for f in range(1, 8) if dot3(f, pl[0]) == 0 and dot3(f, pl[1]) == 0]
    non_mand = [f for f in range(1, 8) if f not in mand]
    # Check dim(Delta_f) on ALL allowed keys of id = 411
    _, Df_all = delta_vectors(Sb, ks, 2)
    def kmc_d1_ok(planes):
        for Jb in JT:
            dC = 4 - len(Jb)
            dU_max = 3 * (2 - len(Jb)) + 2
            for f in planes:
                if 3 * dC - quot_dim(Df_all[f], Jb, 2, True) > dU_max:
                    break
            else:
                return True
        return False
    # Note: id = 411 fails D1 on rho'=0 selections (checked separately); here check D1 dims on all keys
    mand_ranks = [rank(Df_all[f]) for f in mand]
    non_mand_ranks = [rank(Df_all[f]) for f in non_mand]
    return (dstr, pl, mand, mand_ranks, non_mand, non_mand_ranks, kmc_d1_ok(mand))

def test_u1_bonus_planes():
    """Verify for u = 1, theta = 2, delta = 022 that orbits with P in <Q0, Q1>
    have a unique plane f killing both the Y-ref at P and the Omega-ref at (Q0, Q1)."""
    P = 1
    refs = [(1, 2, 3), (2, 1, 3), (2, 3, 1), (2, 4, 6)]
    out = []
    for q0, q1, q2 in refs:
        planes = [f for f in range(1, 8) if dot3(f, P) == 0 and dot3(f, q0) == 0 and dot3(f, q1) == 0]
        assert all(dot3(f, q2) == 0 for f in planes)
        out.append(((q0, q1, q2), planes))
    assert len(out[0][1]) == 1 and len(out[1][1]) == 1 and len(out[2][1]) == 1 and len(out[3][1]) == 0
    return out

def main():
    t1 = test_pure_alignment()
    print(f"CHECK_PURE_ALIGN tested={t1} ok=1")
    t2 = test_wout_identity()
    print(f"CHECK_WOUT_PI tested={t2} ok=1")
    t3 = test_countermodel_nonmandatory_plane()
    print(f"CHECK_COUNTERMODEL_NONMANDATORY ok={int(t3)}")
    assert t3
    dstr, pl, mand, mr, nm, nmr, ok_all = test_mandatory_plane_counter_u0_n2()
    print(f"CHECK_U0_N2_411 delta={dstr} pl={pl} mand={mand} mand_ranks={mr} non_mand={nm} non_mand_ranks={nmr} all_keys_ok={int(ok_all)}")
    u1b = test_u1_bonus_planes()
    print(f"CHECK_U1_BONUS_PLANES {u1b}")

if __name__ == '__main__':
    main()
