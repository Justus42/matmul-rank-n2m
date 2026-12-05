# Außerhalb der Stufen, ungeprüft, kein Status.
#
# Companion script to claudecode-char2-r0-sieben-f2.md (characteristic 2, <3,2,9>, case A,
# r0 = 7, the statement (F2) on the polynomial identity Q(v) = 0).  Standard library only.
#
# Run (in this directory):   python3 -I -B claudecode-char2-r0-sieben-f2.py
#
# Part A  exact dimension statements in the three normal forms of E* (diag(0, 1, mu) with
#         mu = x in GF(2^8), jordan_2+1, jordan_3; exact rank computations, no random data;
#         for diag another mu only rescales the Q*_i by nonzero constants):
#         dim (I*^2)_5, dim (I*^[2])_5, rank of H (x) P_1 -> S_5 and H (x) P_2 -> S_6
#         (h_i -> Q*_i^2), dim (I*^2)_5 cap E with E = ker of the mixed second derivatives
#         (equal to (I*^[2])_5 for diag only; one dimension more for both Jordan forms),
#         and the kernel of the alternating map (prose sections 2.1-2.3).
# Part B  random check over GF(2^8) of the parity criterion (prose (P2)): for random matrices
#         E_0, E_1, E_2 the three subspaces of g' in K^9 defined by
#           (a) F in E, (b) F in (I*^[2])_5, (c) sum_k det(P, g'_k, E_k P) in I*_2
#         coincide and have dimension 6; reconstruction formula (prose (P3)).
#         These are identities in the entries; random instances are a control, not an argument.
# Part C  single-vector construction over GF(2^8) (prose section 5, control only): a triple of
#         cubics with the S-relations at chosen points, the conditions at q and p*, quadrics
#         for Tv and T^2 v with Q(v) = 0 as a polynomial identity, and fibrewise consistency of
#         the chain v -> Tv -> T^2 v at all modelled fibres.  Not modelled: the second vector
#         of U_0, the remaining fibres of P_Y, ker T, J_0, r_lambda, Omega.
# Part D  subcase v = v^2 (prose section 4.4, control only): g_0 = g'_0 = 0; the linear system
#         in (g'_1, g'_2, alpha, beta) (9 symmetry equations, 3 equations f_i(p*) = 0) for
#         generic E_1, E_2 and for E_k p* = 0 (C_k(p*) = 0); for each kernel vector g_1, g_2
#         are recovered and Q(v) = 0 is checked as a polynomial identity.
#
# Nothing here is an argument.  Part A is an exact computation for fixed normal forms;
# Parts B, C and D use random data with fixed seeds.

import random
import time

T0 = time.time()
FAIL = []


def check(cond, msg):
    if not cond:
        FAIL.append(msg)
        print("  VIOLATION:", msg)


# ------------------------------------------------------------------------------------------
# GF(2^8) arithmetic (modulus x^8 + x^4 + x^3 + x + 1); GF(2) is the subfield {0, 1}
# ------------------------------------------------------------------------------------------

# generator 3 = x + 1 (2 is not primitive for 0x11B)
EXP = [0] * 512
LOG = [0] * 256
_x = 1
for _i in range(255):
    EXP[_i] = _x
    LOG[_x] = _i
    # multiply _x by 3 = x + 1
    _y = _x << 1
    if _y & 0x100:
        _y ^= 0x11B
    _x = _y ^ _x
for _i in range(255, 512):
    EXP[_i] = EXP[_i - 255]


def fmul(a, b):
    if a == 0 or b == 0:
        return 0
    return EXP[LOG[a] + LOG[b]]


def finv(a):
    assert a != 0
    return EXP[255 - LOG[a]]


def fsqrt(a):
    # Frobenius inverse: a^(2^7)
    r = a
    for _ in range(7):
        r = fmul(r, r)
    return r


assert all(fmul(fsqrt(a), fsqrt(a)) == a for a in range(256))
assert len(set(EXP[:255])) == 255


# ------------------------------------------------------------------------------------------
# polynomials in (Z, X, Y): dict {(a, b, c): coeff}
# ------------------------------------------------------------------------------------------

def padd(*ps):
    out = {}
    for p in ps:
        for k, c in p.items():
            r = out.get(k, 0) ^ c
            if r:
                out[k] = r
            elif k in out:
                del out[k]
    return out


def pmul(p, q):
    out = {}
    for a, ca in p.items():
        for b, cb in q.items():
            k = (a[0] + b[0], a[1] + b[1], a[2] + b[2])
            r = out.get(k, 0) ^ fmul(ca, cb)
            if r:
                out[k] = r
            elif k in out:
                del out[k]
    return out


def pscale(c, p):
    if c == 0:
        return {}
    return {k: fmul(c, v) for k, v in p.items()}


def lin(a):
    # linear form a0 Z + a1 X + a2 Y
    out = {}
    for i, c in enumerate(a):
        if c:
            e = [0, 0, 0]
            e[i] = 1
            out[tuple(e)] = c
    return out


def peval(p, pt):
    s = 0
    for (a, b, c), co in p.items():
        t = co
        for e, x in ((a, pt[0]), (b, pt[1]), (c, pt[2])):
            for _ in range(e):
                t = fmul(t, x)
        s ^= t
    return s


def pderiv(p, i):
    out = {}
    for k, c in p.items():
        if k[i] % 2 == 1:
            kk = list(k)
            kk[i] -= 1
            out[tuple(kk)] = c
    return out


def monomials(d):
    return [(a, b, d - a - b) for a in range(d + 1) for b in range(d + 1 - a)]


def vec(p, d):
    return [p.get(m, 0) for m in monomials(d)]


ZV = lin([1, 0, 0])
XV = lin([0, 1, 0])
YV = lin([0, 0, 1])
PV = [ZV, XV, YV]


def matvecP(E):
    # E P as a vector of linear forms
    return [lin(E[i]) for i in range(3)]


def cross(u, w):
    # cross product of vectors of polynomials (char 2: no signs)
    return [padd(pmul(u[1], w[2]), pmul(u[2], w[1])),
            padd(pmul(u[2], w[0]), pmul(u[0], w[2])),
            padd(pmul(u[0], w[1]), pmul(u[1], w[0]))]


def dot(u, w):
    return padd(*[pmul(u[i], w[i]) for i in range(3)])


def const(c):
    return {(0, 0, 0): c} if c else {}


def det3(u, w, z):
    return dot(u, cross(w, z))


# ------------------------------------------------------------------------------------------
# linear algebra over GF(2^8)
# ------------------------------------------------------------------------------------------

def rref(rows, ncols):
    rows = [list(r) for r in rows]
    piv = []
    r = 0
    for c in range(ncols):
        p = None
        for i in range(r, len(rows)):
            if rows[i][c]:
                p = i
                break
        if p is None:
            continue
        rows[r], rows[p] = rows[p], rows[r]
        iv = finv(rows[r][c])
        rows[r] = [fmul(iv, x) for x in rows[r]]
        for i in range(len(rows)):
            if i != r and rows[i][c]:
                f = rows[i][c]
                rows[i] = [x ^ fmul(f, y) for x, y in zip(rows[i], rows[r])]
        piv.append(c)
        r += 1
        if r == len(rows):
            break
    return rows[:r], piv


def rank(rows, ncols):
    if not rows:
        return 0
    return len(rref(rows, ncols)[1])


def nullspace(rows, ncols):
    # vectors x with rows . x = 0
    if not rows:
        basis = []
        for j in range(ncols):
            e = [0] * ncols
            e[j] = 1
            basis.append(e)
        return basis
    R, piv = rref(rows, ncols)
    free = [c for c in range(ncols) if c not in piv]
    basis = []
    for f in free:
        x = [0] * ncols
        x[f] = 1
        for i, pc in enumerate(piv):
            x[pc] = R[i][f]  # char 2: minus = plus
        basis.append(x)
    return basis


def span_equal(A, B, n):
    ra, rb = rank(A, n), rank(B, n)
    return ra == rb and rank(A + B, n) == ra


# ------------------------------------------------------------------------------------------
# normal forms of E*  (P = (Z, X, Y))
# ------------------------------------------------------------------------------------------

def estar(kind, mu=None):
    if kind == "diag":
        return [[0, 0, 0], [0, 1, 0], [0, 0, mu]]
    if kind == "jordan21":
        return [[0, 1, 0], [0, 0, 0], [0, 0, 1]]      # E* P = (X, 0, Y)
    if kind == "jordan3":
        return [[0, 1, 0], [0, 0, 1], [0, 0, 0]]      # E* P = (X, Y, 0)
    raise ValueError


def qstar(E):
    return cross(PV, matvecP(E))


def poly_space(polys, d):
    return [vec(p, d) for p in polys]


def lin_forms():
    return [ZV, XV, YV]


def part_A():
    print("Part A: exact dimensions in the normal forms")
    for kind in ("diag", "jordan21", "jordan3"):
        # diag(0,1,mu): Q* = ((mu+1)XY, mu YZ, XZ); another mu rescales the Q*_i only.
        E = estar(kind, mu=2)
        Q = qstar(E)
        L = lin_forms()
        quads = [pmul(a, b) for i, a in enumerate(L) for b in L[i:]]
        I2sq5 = [pmul(l, pmul(Q[i], Q[j])) for l in L for i in range(3) for j in range(i, 3)]
        Ifr5 = [pmul(l, pmul(Q[i], Q[i])) for l in L for i in range(3)]
        d_I2sq5 = rank(poly_space(I2sq5, 5), 21)
        d_Ifr5 = rank(poly_space(Ifr5, 5), 21)
        Ifr6 = [pmul(qd, pmul(Q[i], Q[i])) for qd in quads for i in range(3)]
        d_Ifr6 = rank(poly_space(Ifr6, 6), 28)
        print("  %-9s dim (I*^2)_5 = %d, dim (I*^[2])_5 = %d (= rank of H(x)P_1 -> S_5, 9 "
              "columns), rank H(x)P_2 -> S_6 = %d (18 columns)" % (kind, d_I2sq5, d_Ifr5, d_Ifr6))
        check(d_I2sq5 == 12, kind + ": dim (I*^2)_5 = 12")
        check(d_Ifr5 == 9, kind + ": H(x)P_1 -> S_5 injective")
        check(d_Ifr6 == 16, kind + ": kernel of H(x)P_2 -> S_6 two-dimensional")
        # kernel contains R and w*: R = sum X_i^2 h_i, w* = sum (E* P)_i^2 h_i
        EP = matvecP(E)
        r_img = padd(*[pmul(pmul(PV[i], PV[i]), pmul(Q[i], Q[i])) for i in range(3)])
        w_img = padd(*[pmul(pmul(EP[i], EP[i]), pmul(Q[i], Q[i])) for i in range(3)])
        check(r_img == {} and w_img == {}, kind + ": R and w* in the kernel")
        # E = common kernel of the mixed second derivatives (frame independent)
        mixed = []
        mons = monomials(5)
        for m in mons:
            p = {m: 1}
            row = []
            for (i, j) in ((1, 2), (0, 2), (0, 1)):
                row += vec(pderiv(pderiv(p, i), j), 3)
            mixed.append(row)
        # columns of 'mixed' are monomials; we need the map S_5 -> S_3^3, as a matrix
        Mmap = [[mixed[c][r] for c in range(21)] for r in range(30)]
        Ebasis = nullspace(Mmap, 21)
        check(len(Ebasis) == 18, kind + ": dim E = 18")
        # (I*^2)_5 cap E: dimension
        A = rref(poly_space(I2sq5, 5), 21)[0]
        inter = len(A) + len(Ebasis) - rank(A + Ebasis, 21)
        contained = rank(poly_space(Ifr5, 5) + Ebasis, 21) == len(Ebasis)
        print("            dim E = %d, dim (I*^2)_5 cap E = %d, (I*^[2])_5 in E: %s"
              % (len(Ebasis), inter, contained))
        # equality holds for diag; for the Jordan forms E is one dimension larger (reported)
        check(contained and inter == (9 if kind == "diag" else 10), kind + ": (I*^2)_5 cap E")
        # alternating map: sum_{i<j} A_ij Q_i Q_j mod (I*^[2])_5, A_ij linear forms (9 dims)
        cols = []
        for (i, j) in ((0, 1), (0, 2), (1, 2)):
            for l in L:
                cols.append(pmul(l, pmul(Q[i], Q[j])))
        # kernel modulo (I*^[2])_5: solve sum x_c col_c in span(Ifr5)
        base = poly_space(Ifr5, 5)
        Bm = [vec(c, 5) for c in cols] + base
        ker = nullspace([[Bm[c][r] for c in range(len(Bm))] for r in range(21)], len(Bm))
        kerA = [k[:9] for k in ker]
        dk = rank(kerA, 9)
        # A_0 = { alpha x P + beta x E* P } as alternating matrices -> coefficient vectors
        A0 = []
        for which in range(6):
            a = [0, 0, 0]
            a[which % 3] = 1
            u = [const(x) for x in a]
            w = cross(u, PV if which < 3 else EP)
            # w = (A_12, A_02, A_01) as vector of linear forms; order of cols: (01),(02),(12)
            entries = [w[2], w[1], w[0]]
            row = []
            for e in entries:
                row += [e.get((1, 0, 0), 0), e.get((0, 1, 0), 0), e.get((0, 0, 1), 0)]
            A0.append(row)
        same = span_equal(kerA, A0, 9)
        print("            kernel of the alternating map: dim %d, equals {alpha x P + beta x E*P}:"
              " %s" % (dk, same))
        check(dk == 6 and same, kind + ": kernel of the alternating map is A_0")


# ------------------------------------------------------------------------------------------
# Part B: parity criterion for random data over GF(2^8)
# ------------------------------------------------------------------------------------------

def rnd(rng):
    return rng.randrange(256)


def rnd_nz(rng):
    return rng.randrange(1, 256)


def rand_mat(rng):
    return [[rnd(rng) for _ in range(3)] for _ in range(3)]


def F_of(gp, Es, Q):
    # F = sum_k (g'_k . Q*) ((E_k P) . Q*)
    out = {}
    for k in range(3):
        G = padd(*[pscale(gp[k][i], Q[i]) for i in range(3)])
        C = dot(matvecP(Es[k]), Q)
        out = padd(out, pmul(G, C))
    return out


def quad_of(gp, Es):
    out = {}
    for k in range(3):
        out = padd(out, det3(PV, [const(x) for x in gp[k]], matvecP(Es[k])))
    return out


def unit_gp(j):
    gp = [[0, 0, 0] for _ in range(3)]
    gp[j // 3][j % 3] = 1
    return gp


def condition_rows(Es, Q, which):
    # rows of the linear map g' (9 coords) -> obstruction space
    images = []
    for j in range(9):
        gp = unit_gp(j)
        if which == "E":
            F = F_of(gp, Es, Q)
            row = []
            for (a, b) in ((1, 2), (0, 2), (0, 1)):
                row += vec(pderiv(pderiv(F, a), b), 3)
            images.append(row)
        elif which == "Ifr":
            images.append(vec(F_of(gp, Es, Q), 5))
        elif which == "quad":
            images.append(vec(quad_of(gp, Es), 2))
    return images


def kernel_modulo(images, sub, n):
    # g' with image in span(sub): solve sum x_j img_j + sum y_s sub_s = 0
    m = len(images)
    cols = images + sub
    ker = nullspace([[cols[c][r] for c in range(len(cols))] for r in range(n)], len(cols))
    return [k[:m] for k in ker]


def reconstruct(gp, Es, E, Q):
    # find alpha, beta with sum_k g'_k x E_k P = alpha x P + beta x E* P, then f_i
    V = {}
    Vv = [dict() for _ in range(3)]
    for k in range(3):
        c = cross([const(x) for x in gp[k]], matvecP(Es[k]))
        Vv = [padd(Vv[i], c[i]) for i in range(3)]
    EP = matvecP(E)
    cols = []
    for which in range(6):
        a = [0, 0, 0]
        a[which % 3] = 1
        cols.append(cross([const(x) for x in a], PV if which < 3 else EP))

    def flat(w):
        out = []
        for i in range(3):
            out += [w[i].get((1, 0, 0), 0), w[i].get((0, 1, 0), 0), w[i].get((0, 0, 1), 0)]
        return out
    target = flat(Vv)
    M = [flat(c) for c in cols]
    # solve sum x_c M_c = target
    aug = [[M[c][r] for c in range(6)] + [target[r]] for r in range(9)]
    R, piv = rref(aug, 7)
    if 6 in piv:
        return None
    x = [0] * 6
    for i, pc in enumerate(piv):
        x[pc] = R[i][6]
    alpha, beta = x[:3], x[3:]
    f = []
    for i in range(3):
        Nii = {}
        for k in range(3):
            Nii = padd(Nii, pscale(gp[k][i], lin(Es[k][i])))
        fi = padd(Nii, pscale(alpha[i], PV[i]), pscale(beta[i], EP[i]))
        f.append(fi)
    return alpha, beta, f


def part_B():
    print("Part B: parity criterion, random data over GF(2^8) (control)")
    rng = random.Random(20261205)
    for kind in ("diag", "jordan21", "jordan3"):
        ok_eq, ok_dim, ok_rec, n = 0, 0, 0, 25
        for _ in range(n):
            mu = rng.randrange(2, 256)
            E = estar(kind, mu)
            Q = qstar(E)
            Es = [rand_mat(rng) for _ in range(3)]
            imgE = condition_rows(Es, Q, "E")
            KE = nullspace([[imgE[c][r] for c in range(9)] for r in range(30)], 9)
            imgF = condition_rows(Es, Q, "Ifr")
            Ifr5 = [vec(pmul(l, pmul(Q[i], Q[i])), 5) for l in lin_forms() for i in range(3)]
            KF = kernel_modulo(imgF, Ifr5, 21)
            imgQ = condition_rows(Es, Q, "quad")
            I2 = [vec(Q[i], 2) for i in range(3)]
            KQ = kernel_modulo(imgQ, I2, 6)
            # (b) = (c) always; (a) contains them, with equality for diag only (Part A)
            if span_equal(KF, KQ, 9) and rank(KE + KF, 9) == rank(KE, 9) and \
                    (kind != "diag" or span_equal(KE, KF, 9)):
                ok_eq += 1
            if rank(KF, 9) == 6:
                ok_dim += 1
            # reconstruction on a random element of the common kernel
            coeffs = [rnd(rng) for _ in KF]
            g = [0] * 9
            for c, kv in zip(coeffs, KF):
                g = [x ^ fmul(c, y) for x, y in zip(g, kv)]
            gp = [g[0:3], g[3:6], g[6:9]]
            rec = reconstruct(gp, Es, E, Q)
            if rec is not None:
                F = F_of(gp, Es, Q)
                G = padd(*[pmul(rec[2][i], pmul(Q[i], Q[i])) for i in range(3)])
                if F == G:
                    ok_rec += 1
        print("  %-9s instances %d: (b) = (c) and (a) contains them %d, dimension 6 %d, "
              "reconstruction F = sum f_i Q*_i^2 %d" % (kind, n, ok_eq, ok_dim, ok_rec))
        check(ok_eq == n and ok_dim == n and ok_rec == n, kind + ": parity criterion")


# ------------------------------------------------------------------------------------------
# Part C: single-vector construction (diag, q = e_1 two-dimensional fibre; and without q)
# ------------------------------------------------------------------------------------------

def solve_triple(E, Q, H, ells, pstar, Spts, qpt):
    # unknowns: entries of E_0, E_1, E_2 (27); cubic C_k = (E_k P) . Q*
    # conditions are linear in the entries
    def cubic_unit(j):
        Es = [[[0] * 3 for _ in range(3)] for _ in range(3)]
        Es[j // 9][(j % 9) // 3][j % 3] = 1
        return Es

    rows_images = []
    units = [cubic_unit(j) for j in range(27)]
    cubics = []
    for Es in units:
        cubics.append([dot(matvecP(Es[k]), Q) for k in range(3)])

    def cond_vector(Cs):
        out = []
        for P in Spts:
            c0 = peval(Cs[0], P)
            for k in (1, 2):
                out.append(peval(Cs[k], P) ^ fmul(fsqrt(peval(ells[k], P)), c0))
        for k in (1, 2):
            out.append(peval(Cs[k], pstar))
        if qpt is not None:
            for k in (1, 2):
                sk = fsqrt(peval(ells[k], qpt))
                Dk = padd(Cs[k], pscale(sk, Cs[0]))
                for i in range(3):
                    out.append(peval(pderiv(Dk, i), qpt))
        return out
    imgs = [cond_vector(Cs) for Cs in cubics]
    n = len(imgs[0])
    ker = nullspace([[imgs[c][r] for c in range(27)] for r in range(n)], 27)
    # trivial directions: E_k in span{I, E*}
    triv = []
    for k in range(3):
        for M in ([[1, 0, 0], [0, 1, 0], [0, 0, 1]], E):
            x = [0] * 27
            for a in range(3):
                for b in range(3):
                    x[9 * k + 3 * a + b] = M[a][b]
            triv.append(x)
    eff = rank(ker + triv, 27) - rank(triv, 27)
    return ker, triv, eff


def part_C():
    print("Part C: single-vector construction over GF(2^8) (control, prose section 5)")
    rng = random.Random(77)
    results = {"with q": [0, 0], "without q": [0, 0]}
    for variant, nS in (("with q", 7), ("without q", 9)):
        trials = 0
        built = 0
        attempts = 0
        while built < 10 and attempts < 60:
            attempts += 1
            mu = rng.randrange(2, 256)
            E = estar("diag", mu)
            Q = qstar(E)
            # chart H and p*, ell_1, ell_2 with ell_k(p*) = 0
            H = [rnd_nz(rng) for _ in range(3)]
            p = [rnd(rng), rnd(rng), rnd(rng)]
            hp = sum_lin(H, p)
            if hp == 0:
                continue
            p = [fmul(finv(hp), x) for x in p]
            # ells: two independent forms vanishing at p
            e1 = random_form_through(rng, p)
            e2 = random_form_through(rng, p)
            if e1 is None or e2 is None:
                continue
            ells = [lin(H), lin(e1), lin(e2)]
            if rank([H, e1, e2], 3) < 3:
                continue
            # p* must not be an eigenpoint: E* p not parallel to p
            Ep = [sum_lin(E[i], p) for i in range(3)]
            if rank([p, Ep], 3) < 2:
                continue
            qpt = None
            if variant == "with q":
                q = [0, 1, 0]
                hq = sum_lin(H, q)
                if hq == 0:
                    continue
                qpt = [fmul(finv(hq), x) for x in q]
            Spts = []
            while len(Spts) < nS:
                P = [rnd(rng) for _ in range(3)]
                hP = sum_lin(H, P)
                if hP == 0:
                    continue
                P = [fmul(finv(hP), x) for x in P]
                EPp = [sum_lin(E[i], P) for i in range(3)]
                if rank([P, EPp], 3) < 2:
                    continue
                Spts.append(P)
            trials += 1
            ker, triv, eff = solve_triple(E, Q, H, ells, p, Spts, qpt)
            if eff != 1:
                continue
            # pick a nontrivial solution
            sol = None
            for kv in ker:
                if rank(triv + [kv], 27) > rank(triv, 27):
                    sol = kv
                    break
            Es = [[sol[9 * k + 3 * a:9 * k + 3 * a + 3] for a in range(3)] for k in range(3)]
            C = [dot(matvecP(Es[k]), Q) for k in range(3)]
            if peval(C[0], p) == 0:
                continue   # want a v^(1)-type vector with phi*(v) != 0
            if any(peval(C[0], P) == 0 for P in Spts):
                continue   # want v|_P != 0 on the modelled fibres of S
            # space of g' with the parity condition
            imgQ = condition_rows(Es, Q, "quad")
            I2 = [vec(Q[i], 2) for i in range(3)]
            KQ = kernel_modulo(imgQ, I2, 6)
            if rank(KQ, 9) != 6:
                continue
            # search a g' in KQ with the p*-parallelism det(g_0, g'_0, p) = 0
            found = None
            for _try in range(20):
                a = combo(rng, KQ)
                b = combo(rng, KQ)
                for t in range(256):
                    g = [x ^ fmul(t, y) for x, y in zip(a, b)]
                    gp = [g[0:3], g[3:6], g[6:9]]
                    if all(x == 0 for x in g):
                        continue
                    rec = reconstruct(gp, Es, E, Q)
                    if rec is None:
                        continue
                    gk = tq_from_f(rec[2], ells)
                    if gk is None:
                        continue
                    if det_vec(gk[0], gp[0], p) == 0 and \
                            verify_chain(E, Q, ells, p, Spts, qpt, Es, C, gp, gk):
                        found = (gp, gk)
                        break
                if found:
                    break
            if not found:
                continue
            gp, gk = found
            built += 1
            results[variant][0] += 1
            results[variant][1] += verify_chain(E, Q, ells, p, Spts, qpt, Es, C, gp, gk)
        results[variant].append(attempts)
        results[variant].insert(2, None)
        print("  %-9s |S| = %d: models built %d (attempts %d), each with Q(v) = 0 identically "
              "and the chain v -> Tv -> T^2 v consistent on all modelled fibres: %d"
              % (variant, nS, results[variant][0], results[variant][3], results[variant][1]))
        check(results[variant][0] >= 5 and results[variant][1] == results[variant][0],
              "single-vector construction " + variant)


def sum_lin(a, x):
    s = 0
    for ai, xi in zip(a, x):
        s ^= fmul(ai, xi)
    return s


def random_form_through(rng, p):
    for _ in range(50):
        a = [rnd(rng) for _ in range(3)]
        # adjust first nonzero coordinate of p to make a.p = 0
        s = sum_lin(a, p)
        for i in range(3):
            if p[i]:
                a[i] ^= fmul(s, finv(p[i]))
                break
        if sum_lin(a, p) == 0 and any(a):
            return a
    return None


def combo(rng, basis):
    g = [0] * 9
    for kv in basis:
        c = rnd(rng)
        g = [x ^ fmul(c, y) for x, y in zip(g, kv)]
    return g


def tq_from_f(f, ells):
    # write f_i = sum_k gamma_{k,i} ell_k ; g_k = sqrt(gamma_k)
    L = [[e.get((1, 0, 0), 0), e.get((0, 1, 0), 0), e.get((0, 0, 1), 0)] for e in ells]
    gk = [[0, 0, 0] for _ in range(3)]
    for i in range(3):
        t = [f[i].get((1, 0, 0), 0), f[i].get((0, 1, 0), 0), f[i].get((0, 0, 1), 0)]
        aug = [[L[k][r] for k in range(3)] + [t[r]] for r in range(3)]
        R, piv = rref(aug, 4)
        if 3 in piv or len(piv) < 3:
            return None
        for row, pc in zip(R, piv):
            gk[pc][i] = fsqrt(row[3])
    return gk


def det_vec(a, b, c):
    return sum_lin(a, [fmul(b[1], c[2]) ^ fmul(b[2], c[1]),
                       fmul(b[2], c[0]) ^ fmul(b[0], c[2]),
                       fmul(b[0], c[1]) ^ fmul(b[1], c[0])])


def rep_of(gk, ells, Q):
    out = {}
    for k in range(3):
        G = padd(*[pscale(gk[k][i], Q[i]) for i in range(3)])
        out = padd(out, pmul(ells[k], pmul(G, G)))
    return out


def verify_chain(E, Q, ells, p, Spts, qpt, Es, C, gp, gk):
    ok = True
    F = {}
    for k in range(3):
        G = padd(*[pscale(gp[k][i], Q[i]) for i in range(3)])
        F = padd(F, pmul(G, C[k]))
    repT = rep_of(gk, ells, Q)
    repT2 = rep_of(gp, ells, Q)
    Qv = padd(repT, F)
    ok &= (Qv == {})                               # Q(v) = 0 identically
    ok &= (repT != {} and repT2 != {})             # Tv, T^2 v nonzero
    for P in Spts:                                 # fibres in S: common scalar t_P != 0
        c0 = peval(C[0], P)
        if c0 == 0:
            ok = False
            continue
        tP = fmul(peval(repT, P), finv(fmul(c0, c0)))
        ok &= (tP != 0)
        ok &= (peval(repT2, P) == fmul(fmul(tP, tP), fmul(c0, c0)))
    # p*: (Tv), (T^2 v) parallel in K^3 / K p, order-0 relation phi*(Tv)^2 = phi*(T^2v) phi*(v)
    ok &= (det_vec(gk[0], gp[0], p) == 0)
    Gt0 = padd(*[pscale(gk[0][i], Q[i]) for i in range(3)])
    Gtt0 = padd(*[pscale(gp[0][i], Q[i]) for i in range(3)])
    a = peval(Gt0, p)
    b = peval(Gtt0, p)
    c = peval(C[0], p)
    ok &= (fmul(fmul(a, a), fmul(a, a)) == fmul(fmul(b, b), fmul(c, c)))
    # q: v_q, (Tv)_q, (T^2 v)_q pairwise parallel in K^3 / K q
    if qpt is not None:
        x = [sum_lin(Es[0][i], qpt) for i in range(3)]
        y = [0, 0, 0]
        yy = [0, 0, 0]
        for k in range(3):
            sk = fsqrt(peval(ells[k], qpt))
            y = [u ^ fmul(sk, w) for u, w in zip(y, gk[k])]
            yy = [u ^ fmul(sk, w) for u, w in zip(yy, gp[k])]
        ok &= (rank([x, qpt], 3) == 2)             # v_q != 0
        ok &= (det_vec(x, y, qpt) == 0 and det_vec(x, yy, qpt) == 0)
    return 1 if ok else 0


# ------------------------------------------------------------------------------------------
# Part D: subcase v = v^2
# ------------------------------------------------------------------------------------------

def mat_kill(rng, p):
    # random 3x3 matrix M with M p = 0
    j = next(i for i in range(3) if p[i])
    M = rand_mat(rng)
    for r in range(3):
        s = sum_lin(M[r], p)
        M[r][j] ^= fmul(s, finv(p[j]))
    return M


def v2_system(E, E1, E2, p):
    # unknowns x = (g'_1, g'_2, alpha, beta) in K^12; returns the 12 x 12 matrix
    EP = matvecP(E)
    Es = [None, E1, E2]
    cols = []
    for j in range(12):
        x = [0] * 12
        x[j] = 1
        N = v2_matrix(x, Es, EP)
        img = []
        for (a, b) in ((0, 1), (0, 2), (1, 2)):
            s = padd(N[a][b], N[b][a])
            img += [s.get((1, 0, 0), 0), s.get((0, 1, 0), 0), s.get((0, 0, 1), 0)]
        for a in range(3):
            img.append(peval(N[a][a], p))
        cols.append(img)
    return [[cols[c][r] for c in range(12)] for r in range(12)]


def v2_matrix(x, Es, EP):
    g1, g2, al, be = x[0:3], x[3:6], x[6:9], x[9:12]
    N = [[{} for _ in range(3)] for _ in range(3)]
    for k, g in ((1, g1), (2, g2)):
        EkP = matvecP(Es[k])
        for a in range(3):
            for b in range(3):
                N[a][b] = padd(N[a][b], pscale(g[a], EkP[b]))
    for a in range(3):
        for b in range(3):
            N[a][b] = padd(N[a][b], pscale(al[a], PV[b]), pscale(be[a], EP[b]))
    return N


def v2_identity(E, Q, Es, p, ells, x):
    # f_i = diagonal entries; g_k from f_i = sum_k g_{k,i}^2 ell_k; check g_0 = 0 and Q(v) = 0
    EP = matvecP(E)
    N = v2_matrix(x, Es, EP)
    f = [N[i][i] for i in range(3)]
    gk = tq_from_f(f, ells)
    if gk is None or any(gk[0]):
        return False
    gp = [[0, 0, 0], x[0:3], x[3:6]]
    F = {}
    for k in (1, 2):
        G = padd(*[pscale(gp[k][i], Q[i]) for i in range(3)])
        Ck = padd(*[pmul(matvecP(Es[k])[i], Q[i]) for i in range(3)])
        F = padd(F, pmul(G, Ck))
    return padd(rep_of(gk, ells, Q), F) == {}


def part_D():
    print("Part D: subcase v = v^2 (g_0 = g'_0 = 0), control only")
    rng = random.Random(4242)
    for kind in ("diag", "jordan21", "jordan3"):
        stats = {"generic": {}, "Ekp=0": {}}
        good = 0
        for t in range(30):
            E = estar(kind, rnd_nz(rng) if kind == "diag" else None)
            if kind == "diag" and E[2][2] in (0, 1):
                continue
            Q = qstar(E)
            Hf = [rnd_nz(rng) for _ in range(3)]
            p = [rnd(rng) for _ in range(3)]
            hp = sum_lin(Hf, p)
            if hp == 0:
                continue
            p = [fmul(finv(hp), c) for c in p]
            if not any(peval(Q[i], p) for i in range(3)):
                continue
            e1 = random_form_through(rng, p)
            e2 = random_form_through(rng, p)
            if e1 is None or e2 is None or rank([Hf, e1, e2], 3) < 3:
                continue
            ells = [lin(Hf), lin(e1), lin(e2)]
            for mode in ("generic", "Ekp=0"):
                if mode == "generic":
                    E1, E2 = rand_mat(rng), rand_mat(rng)
                else:
                    E1, E2 = mat_kill(rng, p), mat_kill(rng, p)
                ker = nullspace(v2_system(E, E1, E2, p), 12)
                d = len(ker)
                stats[mode][d] = stats[mode].get(d, 0) + 1
                for x in ker:
                    if not v2_identity(E, Q, [None, E1, E2], p, ells, x):
                        check(False, kind + ": Part D kernel vector without Q(v) = 0")
                    elif mode == "Ekp=0" and any(x[0:6]):
                        good += 1
        print("  %-9s kernel dimensions: generic E_1, E_2 %s; E_k p* = 0 %s; kernel vectors "
              "with g' != 0 and Q(v) = 0 verified: %d"
              % (kind, dict(sorted(stats["generic"].items())),
                 dict(sorted(stats["Ekp=0"].items())), good))
        check(good >= 5, kind + ": Part D solutions with g' != 0")


def main():
    part_A()
    part_B()
    part_C()
    part_D()
    print("violations: %d" % len(FAIL))
    print("runtime %.1f s" % (time.time() - T0))
    if FAIL:
        raise SystemExit(1)


if __name__ == "__main__":
    main()
