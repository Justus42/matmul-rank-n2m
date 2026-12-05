# Außerhalb der Stufen, ungeprüft, kein Status.
#
# Companion script to claudecode-char2-r0-sieben-vplus.md (characteristic 2, <3,2,9>, case A,
# r0 = 7: the statement V_+ != 0 resp. dim P_0 >= 2 via the pair v^1, v^2 with common T).
# Standard library only.
#
# Run (in this directory):   python3 -I -B claudecode-char2-r0-sieben-vplus.py
#
# Part A  identities of the pair structure on random data over GF(2^8) (prose section 2.1):
#         Q(x^2 v^1 + y^2 v^2) = x^2 Q(v^1) + y^2 Q(v^2) + x y Psi^{T^2}(v^1, v^2),
#         Psi^T(v, v') = (x y' + x' y) Psi^T(v^1, v^2), and
#         P_0 = K Psi_1 + span Q(U_0).
# Part B  scalar branch, generic pairs (prose section 3): the system "Q = 0 on U_0" with the
#         constant-freeness [T v^2]_0 = [T^2 v^2]_0 = 0 is K-linear in the coefficients of
#         T^2 v^1, T^2 v^2; Psi^T(v^1, v^2) = 0 becomes K-linear after the Frobenius square.
#         Kernel dimensions of the partial and full systems for random triples E(v^1), E(v^2)
#         with the conditions at p* (and at q for N2 = 2), all normal forms.
# Part C  the same in pair models with S-relations at |S| = 6 (with q) resp. 8 (without q)
#         points (the largest |S| for which random points still admit two vectors).
# Part D  non-scalar branch (prose section 4): the additive system
#         Q(v_a) = Q(v_b) = 0,  Psi^{T^2}(v_a, v_b) + tau Psi^T(v_a, v_b) = 0
#         in y in K^12;  ranks of its quadratic part A and linear part B, and a set of
#         coordinates on which both are invertible (the input of the count in section 4.2).
# Part E  rational solutions over GF(2^8) of the additive system in pair models, for all
#         tau in GF(2^8)^*: values of t_a + t_b on S (in {0, tau^2}), of theta_a + theta_b at q
#         (in {0, tau}) and of lambda_a + lambda_b at p* (in {0, tau^2}); F_2-dimensions of the
#         solution group and of the joint kernel of the characters on S and at p*; number of
#         tau with a solution on which also the character at q equals 1.
# Part F  branch (a) (prose section 4.3): for each pair, the tau-independent descending
#         criterion M_0 = ker B_0 cap (ker A_0)^[1/2], M_{k+1} = {y in M_k : B y, A y^[2] in
#         I_k}, I_k = A(M_k^[2]) cap B(M_k); reports dim M_inf and, if it is non-zero, whether
#         it lies in {T v_a|p* = 0} or {T v_b|p* = 0} or in {theta_a = theta_b}.
# Parts B and C also report, for each non-zero kernel of S_Q, whether T v^1|p* = 0 holds on
#         the whole kernel (the input "J_0|p* != 0" then excludes it).
# Part G  branch (b) (prose section 5): one isotropic direction v_a with
#         Psi^{T^2}(v_a, U_0) = 0 and Q(v_b) = c Psi^T(v_a, v_b) (c = infinity: Psi^T = 0),
#         with the constant-freeness of v^2; the same descending criterion.
#
# Nothing here is an argument.  All parts use random data with fixed seeds; models have a
# smaller S than the actual configuration and do not model the eigen-fibres in P_1, the
# parallelism at p*, ker T, J_0, r_lambda or Omega.

import random
import sys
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


def sq(a):
    return fmul(a, a)


def sum_lin(a, x):
    s = 0
    for ai, xi in zip(a, x):
        s ^= fmul(ai, xi)
    return s


def rnd(rng):
    return rng.randrange(256)


def rnd_nz(rng):
    return rng.randrange(1, 256)


def inv3(M):
    aug = [list(M[r]) + [1 if c == r else 0 for c in range(3)] for r in range(3)]
    R, piv = rref(aug, 6)
    if piv[:3] != [0, 1, 2]:
        return None
    return [row[3:] for row in R]


def vm(v, M):
    # row vector times matrix
    return [sum_lin(v, [M[r][c] for r in range(3)]) for c in range(3)]


def mv(M, v):
    return [sum_lin(M[r], v) for r in range(3)]


def cvec(a, b):
    return [fmul(a[1], b[2]) ^ fmul(a[2], b[1]),
            fmul(a[2], b[0]) ^ fmul(a[0], b[2]),
            fmul(a[0], b[1]) ^ fmul(a[1], b[0])]


def det_vec(a, b, c):
    return sum_lin(a, cvec(b, c))


def combo(rng, basis, n):
    g = [0] * n
    for kv in basis:
        c = rnd(rng)
        g = [x ^ fmul(c, y) for x, y in zip(g, kv)]
    return g


def random_form_through(rng, p):
    for _ in range(50):
        a = [rnd(rng) for _ in range(3)]
        s = sum_lin(a, p)
        for i in range(3):
            if p[i]:
                a[i] ^= fmul(s, finv(p[i]))
                break
        if sum_lin(a, p) == 0 and any(a):
            return a
    return None


def eigenpoints(kind):
    if kind == "diag":
        return {"e0": [1, 0, 0]}
    if kind == "jordan21":
        return {"J": [1, 0, 0], "s": [0, 0, 1]}
    return {"J": [1, 0, 0]}


# ------------------------------------------------------------------------------------------
# a configuration: E*, Q*, p*, chart H = ell_0, ell_1, ell_2 through p*, optional q, points S,
# and a pair of triples (E_0, E_1, E_2) for two vectors of U_0
# ------------------------------------------------------------------------------------------

class Config:
    pass


def mat_from(x):
    return [[x[9 * k + 3 * a + b] for b in range(3)] for a in range(3)] if False else None


def triple_from(x):
    return [[[x[9 * k + 3 * a + b] for b in range(3)] for a in range(3)] for k in range(3)]


def row_Ck_at(k, P, QP, coef=1):
    # linear functional on the 27 entries: coef * C_k(P) = coef * (E_k P) . Q*(P)
    r = [0] * 27
    for a in range(3):
        for b in range(3):
            r[9 * k + 3 * a + b] = fmul(coef, fmul(P[b], QP[a]))
    return r


def radd(r, s):
    return [x ^ y for x, y in zip(r, s)]


def make_config(rng, kind, qname, nS):
    """Random configuration. qname None: N2 = 1 (no q).  nS: number of points of S
    (0: no S-relations, generic pair)."""
    while True:
        c = Config()
        c.kind = kind
        mu = rng.randrange(2, 256)
        c.E = estar(kind, mu)
        c.Q = qstar(c.E)
        c.EP = matvecP(c.E)
        p = [rnd(rng) for _ in range(3)]
        if rank([p, mv(c.E, p)], 3) < 2:
            continue
        H = [rnd(rng) for _ in range(3)]
        if sum_lin(H, p) == 0:
            continue
        H = [fmul(finv(sum_lin(H, p)), x) for x in H]
        e1 = random_form_through(rng, p)
        e2 = random_form_through(rng, p)
        if e1 is None or e2 is None or rank([H, e1, e2], 3) < 3:
            continue
        c.p = p
        c.Lmat = [H, e1, e2]
        c.Linv = inv3(c.Lmat)
        c.ells = [lin(H), lin(e1), lin(e2)]
        c.q = None
        if qname is not None:
            q = eigenpoints(kind)[qname]
            hq = sum_lin(H, q)
            if hq == 0:
                continue
            c.q = [fmul(finv(hq), x) for x in q]
            c.s = [fsqrt(sum_lin(c.Lmat[k], c.q)) for k in range(3)]
        c.S = []
        while len(c.S) < nS:
            P = [rnd(rng) for _ in range(3)]
            hP = sum_lin(H, P)
            if hP == 0:
                continue
            P = [fmul(finv(hP), x) for x in P]
            if rank([P, mv(c.E, P)], 3) < 2:
                continue
            c.S.append(P)
        # linear conditions on the 27 entries of a triple
        QP = lambda P: [peval(c.Q[i], P) for i in range(3)]
        base = []
        for k in (1, 2):
            base.append(row_Ck_at(k, p, QP(p)))
        for P in c.S:
            qp = QP(P)
            for k in (1, 2):
                base.append(radd(row_Ck_at(k, P, qp),
                                 row_Ck_at(0, P, qp, fsqrt(sum_lin(c.Lmat[k], P)))))
        if c.q is not None:
            # ((E_k + s_k E_0) q) x q = 0, k = 1, 2
            for k in (1, 2):
                for comp in range(3):
                    r = [0] * 27
                    # component comp of (M q) x q with M = E_k + s_k E_0
                    i1, i2 = (comp + 1) % 3, (comp + 2) % 3
                    for kk, cf in ((k, 1), (0, c.s[k])):
                        for b in range(3):
                            r[9 * kk + 3 * i1 + b] ^= fmul(cf, fmul(c.q[b], c.q[i2]))
                            r[9 * kk + 3 * i2 + b] ^= fmul(cf, fmul(c.q[b], c.q[i1]))
                    base.append(r)
        triv = []
        for k in range(3):
            for M in ([[1, 0, 0], [0, 1, 0], [0, 0, 1]], c.E):
                x = [0] * 27
                for a in range(3):
                    for b in range(3):
                        x[9 * k + 3 * a + b] = M[a][b]
                triv.append(x)
        N1 = nullspace(base, 27)
        N2 = nullspace(base + [row_Ck_at(0, p, QP(p))], 27)
        rt = rank(triv, 27)
        c.eff1 = rank(N1 + triv, 27) - rt
        c.eff2 = rank(N2 + triv, 27) - rt
        if c.eff1 < 2 or c.eff2 < 1:
            continue
        c.N1, c.N2, c.triv, c.base = N1, N2, triv, base
        return c


def sample_pair(rng, c, second_at_pstar=True):
    """E-triples for two vectors: first with C_0(p*) != 0, second with C_0(p*) = 0 (the vector
    v^(2)) if second_at_pstar, otherwise a second general vector."""
    QPp = [peval(c.Q[i], c.p) for i in range(3)]
    for _ in range(50):
        x1 = combo(rng, c.N1, 27)
        x2 = combo(rng, c.N2 if second_at_pstar else c.N1, 27)
        rt = rank(c.triv, 27)
        if rank(c.triv + [x1, x2], 27) - rt < 2:
            continue
        E1, E2 = triple_from(x1), triple_from(x2)
        C1 = [dot(matvecP(E1[k]), c.Q) for k in range(3)]
        C2 = [dot(matvecP(E2[k]), c.Q) for k in range(3)]
        if peval(C1[0], c.p) == 0:
            continue
        if any(peval(C1[0], P) == 0 or peval(C2[0], P) == 0 for P in c.S):
            continue
        if c.q is not None:
            a = cvec(mv(E1[0], c.q), c.q)
            b = cvec(mv(E2[0], c.q), c.q)
            if rank([a, b], 3) < 2:
                continue   # Delta = det(a, b) != 0 mod q (C38 (38.11))
        return E1, E2, C1, C2
    return None


# ------------------------------------------------------------------------------------------
# the parity map, f and phi (coefficients of f_i in the basis ell_k)
# ------------------------------------------------------------------------------------------

def par_values(c, Es, gp, al, be):
    """sum_k g'_k x (E_k P) + alpha x P + beta x E* P as 9 numbers (3 components x 3
    coefficients of the linear form); zero iff (Par) with this (alpha, beta)."""
    out = []
    rows = lambda M: [M[0], M[1], M[2]]
    I3 = [[1, 0, 0], [0, 1, 0], [0, 0, 1]]
    acc = [[0, 0, 0] for _ in range(3)]

    def add_cross(cv, M):
        # cv constant vector, M matrix: (cv x M P)_comp = cv[i1] (MP)[i2] + cv[i2] (MP)[i1]
        for comp in range(3):
            i1, i2 = (comp + 1) % 3, (comp + 2) % 3
            for t in range(3):
                acc[comp][t] ^= fmul(cv[i1], M[i2][t]) ^ fmul(cv[i2], M[i1][t])
    for k in range(3):
        add_cross(gp[k], Es[k])
    add_cross(al, I3)
    add_cross(be, c.E)
    for comp in range(3):
        out += acc[comp]
    return out


def f_forms(c, Es, gp, al, be):
    # f_i = sum_k g'_{k,i} (E_k P)_i + alpha_i P_i + beta_i (E* P)_i, as coefficient vectors
    f = []
    for i in range(3):
        v = [0, 0, 0]
        for k in range(3):
            v = [x ^ fmul(gp[k][i], y) for x, y in zip(v, Es[k][i])]
        v[i] ^= al[i]
        v = [x ^ fmul(be[i], y) for x, y in zip(v, c.E[i])]
        f.append(v)
    return f


def phi_of(c, f):
    # f_i = sum_k phi[k][i] ell_k
    ph = [[0, 0, 0] for _ in range(3)]
    for i in range(3):
        row = vm(f[i], c.Linv)
        for k in range(3):
            ph[k][i] = row[k]
    return ph


def PQ_table(c, C):
    # PQ[k][i] = vec(Q*_i C_k, 5)
    return [[vec(pmul(c.Q[i], C[k]), 5) for i in range(3)] for k in range(3)]


def vadd(a, b):
    return [x ^ y for x, y in zip(a, b)]


def vscale(s, a):
    return [fmul(s, x) for x in a]


def psi_from(coef, PQ):
    # sum_{k,i} coef[k][i] PQ[k][i]
    out = [0] * 21
    for k in range(3):
        for i in range(3):
            if coef[k][i]:
                out = vadd(out, vscale(coef[k][i], PQ[k][i]))
    return out


def unpack(z):
    V = [z[0:3], z[3:6], z[6:9]]
    a1, b1 = z[9:12], z[12:15]
    W = [[0, 0, 0], z[15:18], z[18:21]]
    a2, b2 = z[21:24], z[24:27]
    return V, a1, b1, W, a2, b2


def scalar_blocks(c, E1, E2, PQ1, PQ2, z):
    """All blocks of the scalar-D system for the pair (v^1, v^2) at the unknown z, linear in z:
    par1, par2 (9 each), r0 (3: [T v^2]_0 = 0), psi4 (21: Psi^{T^2}(v^1, v^2) = 0) and
    psi1 (21: Frobenius square of Psi^T(v^1, v^2) = 0, written with squared coefficients)."""
    V, a1, b1, W, a2, b2 = unpack(z)
    bl = {}
    bl["par1"] = par_values(c, E1, V, a1, b1)
    bl["par2"] = par_values(c, E2, W, a2, b2)
    ph1 = phi_of(c, f_forms(c, E1, V, a1, b1))
    ph2 = phi_of(c, f_forms(c, E2, W, a2, b2))
    bl["r0"] = list(ph2[0])
    bl["psi4"] = vadd(psi_from(V, PQ2), psi_from(W, PQ1))
    # Psi_1 = sum u_{k,i} PQ2[k][i] + r_{k,i} PQ1[k][i] with u = sqrt(ph1), r = sqrt(ph2);
    # its Frobenius square has coefficients sum ph1 PQ2^2 + ph2 PQ1^2.
    sq2 = [[[sq(x) for x in PQ2[k][i]] for i in range(3)] for k in range(3)]
    sq1 = [[[sq(x) for x in PQ1[k][i]] for i in range(3)] for k in range(3)]
    bl["psi1"] = vadd(psi_from(ph1, sq2), psi_from(ph2, sq1))
    return bl


def scalar_matrix(c, E1, E2, PQ1, PQ2):
    cols = []
    for j in range(27):
        z = [0] * 27
        z[j] = 1
        cols.append(scalar_blocks(c, E1, E2, PQ1, PQ2, z))
    names = ["par1", "par2", "r0", "psi4", "psi1"]
    mats = {}
    for nm in names:
        n = len(cols[0][nm])
        mats[nm] = [[cols[j][nm][r] for j in range(27)] for r in range(n)]
    return mats


def kernel_dim(mats, names):
    rows = []
    for nm in names:
        rows += mats[nm]
    return 27 - rank(rows, 27), rows

# ------------------------------------------------------------------------------------------
# non-scalar D with two eigen-directions v_a, v_b: additive system
#   Q(v_a) = Q(v_b) = 0,   Psi^{T^2}(v_a, v_b) + tau Psi^T(v_a, v_b) = 0
# unknowns y in K^12: T^2 v_a = sum_j y_j^2 Par_a[j], T^2 v_b likewise, and then
# [T v]_k = sqrt(phi) = sum_j y_j sqrt(phi(Par[j])).
# ------------------------------------------------------------------------------------------

def par_basis(c, Es):
    cols = []
    for j in range(15):
        z = [0] * 15
        z[j] = 1
        cols.append(par_values(c, Es, [z[0:3], z[3:6], z[6:9]], z[9:12], z[12:15]))
    rows = [[cols[j][r] for j in range(15)] for r in range(9)]
    ker = nullspace(rows, 15)
    out = []
    for z in ker:
        gp = [z[0:3], z[3:6], z[6:9]]
        ph = phi_of(c, f_forms(c, Es, gp, z[9:12], z[12:15]))
        out.append((gp, ph))
    return out


def sqrt_mat(M):
    return [[fsqrt(x) for x in row] for row in M]


def additive_data(c, Ea, Eb, Ca, Cb):
    PQa, PQb = PQ_table(c, Ca), PQ_table(c, Cb)
    Ba, Bb = par_basis(c, Ea), par_basis(c, Eb)
    if len(Ba) != 6 or len(Bb) != 6:
        return None
    Acols, Bcols = [], []
    for gp, ph in Ba:
        Acols.append(psi_from(gp, PQb))
        Bcols.append(psi_from(sqrt_mat(ph), PQb))
    for gp, ph in Bb:
        Acols.append(psi_from(gp, PQa))
        Bcols.append(psi_from(sqrt_mat(ph), PQa))
    d = Config()
    d.PQa, d.PQb, d.Ba, d.Bb = PQa, PQb, Ba, Bb
    d.A = [[Acols[j][r] for j in range(12)] for r in range(21)]
    d.B = [[Bcols[j][r] for j in range(12)] for r in range(21)]
    # constant-freeness of the v^2-direction: E(v^2) = x E_a + y E_b with C_0(v^2)(p*) = 0;
    # [T v^2]_0 = x [T v_a]_0 + y [T v_b]_0 (linear in y), [T^2 v^2]_0 likewise (in y^[2])
    xa, xb = peval(Cb[0], c.p), peval(Ca[0], c.p)
    d.B0 = [[0] * 12 for _ in range(3)]
    d.A0 = [[0] * 12 for _ in range(3)]
    for j, (gp, ph) in enumerate(Ba + Bb):
        w = xa if j < 6 else xb
        for i in range(3):
            d.B0[i][j] = fmul(w, fsqrt(ph[0][i]))
            d.A0[i][j] = fmul(w, gp[0][i])
    d.rA = rank(d.A, 12)
    d.rB = rank(d.B, 12)
    d.rAB = rank([ra + rb for ra, rb in zip(d.A, d.B)], 24)
    return d


def square_system(d):
    # pick 12 rows where A is invertible; M = A_s^{-1} B_s
    R, piv = rref([[d.A[r][j] for r in range(21)] for j in range(12)], 21)
    rows = piv  # pivot columns of A^T = independent rows of A
    if len(rows) != 12:
        return None
    As = [d.A[r] for r in rows]
    Bs = [d.B[r] for r in rows]
    aug = [As[r] + Bs[r] for r in range(12)]
    R2, piv2 = rref(aug, 24)
    if piv2 != list(range(12)):
        return None
    return [row[12:] for row in R2]   # M with A_s M = B_s


def gf2_kernel(cols, nbits):
    # kernel of the F_2-linear map given by its columns (ints of nbits bits)
    pivots = {}      # pivot bit -> (vector, combination)
    ker = []
    for t, v in enumerate(cols):
        comb = 1 << t
        while v:
            hb = v.bit_length() - 1
            if hb in pivots:
                pv, pc = pivots[hb]
                v ^= pv
                comb ^= pc
            else:
                pivots[hb] = (v, comb)
                break
        if v == 0:
            ker.append(comb)
    return ker


def additive_solutions(M, tau):
    # y in K^12 with y^[2] + tau M y = 0 (K = GF(2^8)), as an F_2-kernel
    cols = []
    for j in range(12):
        for b in range(8):
            e = 1 << b
            img = [fmul(tau, fmul(M[r][j], e)) for r in range(12)]
            img[j] ^= sq(e)
            v = 0
            for r in range(12):
                v |= img[r] << (8 * r)
            cols.append(v)
    ker = gf2_kernel(cols, 96)
    sols = []
    for comb in ker:
        y = [0] * 12
        for t in range(96):
            if comb >> t & 1:
                y[t // 8] ^= 1 << (t % 8)
        sols.append(y)
    return sols


def assemble(d, y):
    # T^2 v_a, T v_a, T^2 v_b, T v_b as coefficient triples
    def part(basis, ys):
        V = [[0, 0, 0] for _ in range(3)]
        U = [[0, 0, 0] for _ in range(3)]
        for (gp, ph), yj in zip(basis, ys):
            for k in range(3):
                for i in range(3):
                    V[k][i] ^= fmul(sq(yj), gp[k][i])
                    U[k][i] ^= fmul(yj, fsqrt(ph[k][i]))
        return V, U
    Va, Ua = part(d.Ba, y[:6])
    Vb, Ub = part(d.Bb, y[6:])
    return Va, Ua, Vb, Ub


def rep_poly(c, G):
    out = {}
    for k in range(3):
        Gk = padd(*[pscale(G[k][i], c.Q[i]) for i in range(3)])
        out = padd(out, pmul(c.ells[k], pmul(Gk, Gk)))
    return out


def Fpoly(c, G, C):
    out = {}
    for k in range(3):
        Gk = padd(*[pscale(G[k][i], c.Q[i]) for i in range(3)])
        out = padd(out, pmul(Gk, C[k]))
    return out


def additive_kernel(d, tau, cf=False):
    # F_2-kernel of y -> A y^[2] + tau B y on K^12, in coordinates of independent rows;
    # with cf also B_0 y = 0 and A_0 y^[2] = 0 (constant-freeness of the v^2-direction)
    AB = [ra + rb for ra, rb in zip(d.A, d.B)]
    R, piv = rref([[AB[r][j] for r in range(21)] for j in range(24)], 21)
    rows = [(d.A[r], d.B[r], tau) for r in piv]
    if cf:
        rows += [([0] * 12, d.B0[i], 1) for i in range(3)]
        rows += [(d.A0[i], [0] * 12, 0) for i in range(3)]
    cols = []
    for j in range(12):
        for b in range(8):
            e = 1 << b
            v = 0
            for t, (ra, rb, tt) in enumerate(rows):
                val = fmul(ra[j], sq(e)) ^ fmul(tt, fmul(rb[j], e))
                v |= val << (8 * t)
            cols.append(v)
    ker = gf2_kernel(cols, 8 * len(rows))
    sols = []
    for comb in ker:
        y = [0] * 12
        for t in range(96):
            if comb >> t & 1:
                y[t // 8] ^= 1 << (t % 8)
        sols.append(y)
    return sols


def theta_at_q(c, E0, U, V):
    # x = E_0 q, y = sum s_k U_k, y' = sum s_k V_k  (mod K q); return theta with y = theta x,
    # and whether y' = theta^2 x
    x = cvec(mv(E0, c.q), c.q)
    y = [0, 0, 0]
    yy = [0, 0, 0]
    for k in range(3):
        y = vadd(y, vscale(c.s[k], cvec(U[k], c.q)))
        yy = vadd(yy, vscale(c.s[k], cvec(V[k], c.q)))
    j = max(range(3), key=lambda i: x[i] != 0)
    th = fmul(y[j], finv(x[j]))
    ok = (vscale(th, x) == y) and (vscale(sq(th), x) == yy)
    return th, ok


def check_solution(c, d, Ea, Eb, Ca, Cb, y, tau):
    Va, Ua, Vb, Ub = assemble(d, y)
    r = {}
    Qa = padd(rep_poly(c, Ua), Fpoly(c, Va, Ca))
    Qb = padd(rep_poly(c, Ub), Fpoly(c, Vb, Cb))
    P4 = padd(Fpoly(c, Va, Cb), Fpoly(c, Vb, Ca))
    P1 = padd(Fpoly(c, Ua, Cb), Fpoly(c, Ub, Ca))
    r["identities"] = (Qa == {} and Qb == {} and padd(P4, pscale(tau, P1)) == {})
    r["nondeg"] = any(any(row) for row in Ua) and any(any(row) for row in Ub)
    r["psi1"] = (P1 != {})
    if c.q is not None:
        tha, oka = theta_at_q(c, Ea[0], Ua, Va)
        thb, okb = theta_at_q(c, Eb[0], Ub, Vb)
        r["q_eigen"] = oka and okb
        r["distinct"] = (tha != thb)
        r["tau"] = (tau == tha ^ thb)
    split = [0, 0, 0]   # t_a = t_b, t_a + t_b = tau^2, other
    rTa, rTb = rep_poly(c, Ua), rep_poly(c, Ub)
    for P in c.S:
        ca, cb = peval(Ca[0], P), peval(Cb[0], P)
        ta = fmul(peval(rTa, P), finv(sq(ca)))
        tb = fmul(peval(rTb, P), finv(sq(cb)))
        if ta == tb:
            split[0] += 1
        elif ta ^ tb == sq(tau):
            split[1] += 1
        else:
            split[2] += 1
    r["split"] = split
    return r


def char_bits(c, d, Ca, Cb, y):
    Va, Ua, Vb, Ub = assemble(d, y)
    rTa, rTb = rep_poly(c, Ua), rep_poly(c, Ub)
    bits = 0
    for n, P in enumerate(c.S):
        ca, cb = peval(Ca[0], P), peval(Cb[0], P)
        ta = fmul(peval(rTa, P), finv(sq(ca)))
        tb = fmul(peval(rTb, P), finv(sq(cb)))
        if ta != tb:
            bits |= 1 << n
    return bits


def joint_kernel(c, d, Ca, Cb, sols):
    # F_2-combinations of sols on which all S-characters vanish
    cols = [char_bits(c, d, Ca, Cb, y) for y in sols]
    combs = gf2_kernel(cols, len(c.S))
    out = []
    for comb in combs:
        y = [0] * 12
        for t, ys in enumerate(sols):
            if comb >> t & 1:
                y = vadd(y, ys)
        out.append(y)
    return out


def lam_char(c, d, Ca, Cb, y, tau):
    # p*: lambda_v = phi*(Tv) / phi*(v) = [Tv]_0(p*)^2 / C_0(v)(p*)^2; value of
    # (lambda_a + lambda_b) / tau^2, expected in {0, 1}
    Va, Ua, Vb, Ub = assemble(d, y)
    pa, pb = peval(Ca[0], c.p), peval(Cb[0], c.p)
    Ga = sum_lin(Ua[0], [peval(c.Q[i], c.p) for i in range(3)])
    Gb = sum_lin(Ub[0], [peval(c.Q[i], c.p) for i in range(3)])
    la = fmul(sq(Ga), finv(sq(pa)))
    lb = fmul(sq(Gb), finv(sq(pb)))
    return fmul(la ^ lb, finv(sq(tau)))


def delta_char(c, d, Ea, Eb, y, tau):
    Va, Ua, Vb, Ub = assemble(d, y)
    tha, _ = theta_at_q(c, Ea[0], Ua, Va)
    thb, _ = theta_at_q(c, Eb[0], Ub, Vb)
    return fmul(tha ^ thb, finv(tau))


def common_invertible_coords(d):
    # 10 (with q) resp. 12 (without q) of the 12 coordinates y_j on which A and B both
    # have full rank
    r = d.rA
    from itertools import combinations
    for drop in combinations(range(12), 12 - r):
        cols = [j for j in range(12) if j not in drop]
        if rank([[d.A[i][j] for j in cols] for i in range(21)], len(cols)) == r and \
                rank([[d.B[i][j] for j in cols] for i in range(21)], len(cols)) == r:
            return cols
    return None


# ------------------------------------------------------------------------------------------
# Part A
# ------------------------------------------------------------------------------------------

def rand_mat(rng):
    return [[rnd(rng) for _ in range(3)] for _ in range(3)]


def lin_comb_mats(x, M1, y, M2):
    return [[fmul(x, a) ^ fmul(y, b) for a, b in zip(r1, r2)] for r1, r2 in zip(M1, M2)]


def part_A():
    print("Part A: identities of the pair structure (random data over GF(2^8))")
    rng = random.Random(1001)
    ok_quad = ok_alt = ok_span = 0
    n = 20
    for _ in range(n):
        c = make_config(rng, rng.choice(["diag", "jordan21", "jordan3"]), None, 0)
        E1 = [rand_mat(rng) for _ in range(3)]
        E2 = [rand_mat(rng) for _ in range(3)]
        U1, U2, V1, V2 = (rand_mat(rng) for _ in range(4))
        C = lambda Es: [dot(matvecP(Es[k]), c.Q) for k in range(3)]

        def data(x, y):
            # v = x^2 v^1 + y^2 v^2: E(v) = x E^1 + y E^2, [Tv]_k = x U^1_k + y U^2_k, ...
            Es = [lin_comb_mats(x, E1[k], y, E2[k]) for k in range(3)]
            return C(Es), lin_comb_mats(x, U1, y, U2), lin_comb_mats(x, V1, y, V2)

        def Qv(x, y):
            Cv, U, V = data(x, y)
            return padd(rep_poly(c, U), Fpoly(c, V, Cv))

        def PsiT(x, y, x2, y2):
            Cv, U, V = data(x, y)
            Cw, Uw, Vw = data(x2, y2)
            return padd(Fpoly(c, U, Cw), Fpoly(c, Uw, Cv))
        C1, C2 = C(E1), C(E2)
        Q1, Q2 = Qv(1, 0), Qv(0, 1)
        P4 = padd(Fpoly(c, V1, C2), Fpoly(c, V2, C1))
        P1 = padd(Fpoly(c, U1, C2), Fpoly(c, U2, C1))
        x, y = rnd(rng), rnd(rng)
        if Qv(x, y) == padd(pscale(sq(x), Q1), pscale(sq(y), Q2), pscale(fmul(x, y), P4)):
            ok_quad += 1
        x2, y2 = rnd(rng), rnd(rng)
        if PsiT(x, y, x2, y2) == pscale(fmul(x, y2) ^ fmul(x2, y), P1) and \
                PsiT(x, y, x, y) == {}:
            ok_alt += 1
        Qs = [vec(Qv(rnd(rng), rnd(rng)), 5) for _ in range(4)]
        P0 = [vec(p, 5) for p in (P1, Q2, Q1, P4)]
        if span_equal(Qs + [vec(P1, 5)], P0, 21):
            ok_span += 1
    print("  instances %d: quadratic expansion %d, alternating form %d, P_0 = K Psi_1 + "
          "span Q(U_0) %d" % (n, ok_quad, ok_alt, ok_span))
    check(ok_quad == n and ok_alt == n and ok_span == n, "pair identities")


# ------------------------------------------------------------------------------------------
# Parts B and C: scalar branch
# ------------------------------------------------------------------------------------------

SYSTEMS = [
    ("W (Par2 + r0)", ["par2", "r0"]),
    ("Q=0 on U0 without r0", ["par1", "par2", "psi4"]),
    ("Q=0 on U0 (S_Q)", ["par1", "par2", "r0", "psi4"]),
    ("Q(v1)=Q(v2)=0, Psi1=0", ["par1", "par2", "r0", "psi1"]),
    ("full scalar D", ["par1", "par2", "r0", "psi4", "psi1"]),
]

VARIANTS = [("diag", "e0"), ("jordan21", "J"), ("jordan21", "s"), ("jordan3", "J"),
            ("diag", None), ("jordan21", None), ("jordan3", None)]


def tv1_pstar_rows(c, E1):
    # K-linear rows in z whose vanishing means T v^1|_{p*} = 0: the Frobenius square of
    # [T v^1]_0 x p* is phi^1_0 x p*^[2], and phi^1 is K-linear in z
    p2 = [sq(x) for x in c.p]
    cols = []
    for j in range(27):
        z = [0] * 27
        z[j] = 1
        V, a1, b1, W, a2, b2 = unpack(z)
        ph1 = phi_of(c, f_forms(c, E1, V, a1, b1))
        cols.append(cvec(ph1[0], p2))
    return [[cols[j][r] for j in range(27)] for r in range(3)]


def scalar_run(rng, kind, qn, nS, n):
    hist = [dict() for _ in SYSTEMS]
    killed = {}
    effs = set()
    done = 0
    while done < n:
        c = make_config(rng, kind, qn, nS)
        pr = sample_pair(rng, c)
        if pr is None:
            continue
        effs.add((c.eff1, c.eff2))
        E1, E2, C1, C2 = pr
        M = scalar_matrix(c, E1, E2, PQ_table(c, C1), PQ_table(c, C2))
        for t, (_, names) in enumerate(SYSTEMS):
            kd, rows = kernel_dim(M, names)
            # the W-system leaves V, alpha^1, beta^1 (15 unknowns) free
            if t == 0:
                kd -= 15
            hist[t][kd] = hist[t].get(kd, 0) + 1
            if t == 2 and kd:
                # Q = 0 on U_0: does every solution have T v^1|_{p*} = 0 ?
                ker = nullspace(rows, 27)
                tp = tv1_pstar_rows(c, E1)
                dead = all(not any(apply(tp, z)) for z in ker)
                killed[dead] = killed.get(dead, 0) + 1
        done += 1
    return hist, effs, killed


def fmt_kill(k):
    return "%d of %d" % (k.get(True, 0), k.get(True, 0) + k.get(False, 0))


def fmt_hist(h):
    return "{" + ", ".join("%d: %d" % kv for kv in sorted(h.items())) + "}"


def part_B():
    print("Part B: scalar branch, generic pairs (kernel dimension: number of instances)")
    rng = random.Random(2002)
    n = 20
    for kind, qn in VARIANTS:
        hist, _, killed = scalar_run(rng, kind, qn, 0, n)
        print("  %-8s q=%-4s" % (kind, qn if qn else "-") +
              "; ".join("%s %s" % (nm, fmt_hist(h)) for (nm, _), h in zip(SYSTEMS, hist)) +
              "; nonzero kernels of S_Q with T v^1|p* = 0 on the whole kernel: %s" %
              fmt_kill(killed))
        check(killed.get(False, 0) == 0, "scalar branch generic " + kind + str(qn))


def part_C():
    print("Part C: scalar branch in pair models with S-relations")
    rng = random.Random(3003)
    for kind, qn in VARIANTS:
        nS = 6 if qn else 8
        n = 150 if qn else 40
        hist, effs, killed = scalar_run(rng, kind, qn, nS, n)
        print("  %-8s q=%-4s |S|=%d, %d models, eff(U_0), eff(v^2-type) %s; " % (
            kind, qn if qn else "-", nS, n, sorted(effs)) +
            "; ".join("%s %s" % (nm, fmt_hist(h)) for (nm, _), h in zip(SYSTEMS, hist)) +
            "; nonzero kernels of S_Q with T v^1|p* = 0 on the whole kernel: %s" %
            fmt_kill(killed))
        check(killed.get(False, 0) == 0, "scalar branch models " + kind + str(qn))


# ------------------------------------------------------------------------------------------
# Part D: ranks of the additive system
# ------------------------------------------------------------------------------------------

RES_D = {}


def fmt_st(st):
    return "{" + ", ".join("%s: %d" % ("(" + ", ".join(
        ("yes" if x is True else "no" if x is False else str(x)) for x in k) + ")", v)
        for k, v in sorted(st.items(), key=lambda kv: -kv[1])) + "}"


def part_D():
    print("Part D: non-scalar branch, ranks of A (quadratic part) and B (linear part)")
    rng = random.Random(4004)
    for kind, qn in VARIANTS:
        for nS in (0, 6 if qn else 8):
            st = {}
            n = 8
            for _ in range(n):
                c = make_config(rng, kind, qn, nS)
                pr = sample_pair(rng, c, second_at_pstar=False)
                Ea, Eb, Ca, Cb = pr
                d = additive_data(c, Ea, Eb, Ca, Cb)
                cols = common_invertible_coords(d)
                rB0 = rank(d.B + d.B0, 12)
                rA0 = rank(d.A + d.A0, 12)
                key = (d.rA, d.rB, d.rAB, cols is not None, rB0, rA0)
                st[key] = st.get(key, 0) + 1
            print("  %-8s q=%-4s |S|=%d (rank A, rank B, rank [A|B], common invertible "
                  "coordinates, rank [B; B_0], rank [A; A_0]): %s"
                  % (kind, qn if qn else "-", nS, fmt_st(st)))
            exp = 10 if qn else 12
            RES_D[(kind, qn, nS)] = (st, n)
            check(sum(v for k, v in st.items() if k[0] == exp) == n, "rank A " + kind + str(qn))


# ------------------------------------------------------------------------------------------
# Part E: rational solutions and characters
# ------------------------------------------------------------------------------------------

def combos_of(sols, combs):
    out = []
    for comb in combs:
        y = [0] * 12
        for t, ys in enumerate(sols):
            if comb >> t & 1:
                y = vadd(y, ys)
        out.append(y)
    return out


def part_E():
    print("Part E: rational solutions over GF(2^8) of the additive system in pair models "
          "(F_2-dimension: number of tau)")
    rng = random.Random(5005)
    for kind, qn, nS in (("diag", "e0", 6), ("jordan21", "J", 6), ("jordan3", "J", 6),
                         ("diag", None, 8), ("jordan3", None, 8), ("diag", "e0", 0),
                         ("diag", None, 0)):
        c = make_config(rng, kind, qn, nS)
        Ea, Eb, Ca, Cb = sample_pair(rng, c, second_at_pstar=False)
        d = additive_data(c, Ea, Eb, Ca, Cb)
        dimG, dimJ, dimCF = {}, {}, {}
        vals_ok = True
        ident_ok = True
        tau_good = 0
        for tau in range(1, 256):
            sols = additive_kernel(d, tau)
            dimG[len(sols)] = dimG.get(len(sols), 0) + 1
            for y in sols:
                r = check_solution(c, d, Ea, Eb, Ca, Cb, y, tau)
                ident_ok &= r["identities"] and r.get("q_eigen", True)
                vals_ok &= (r["split"][2] == 0)
                vals_ok &= lam_char(c, d, Ca, Cb, y, tau) in (0, 1)
                if c.q is not None:
                    vals_ok &= delta_char(c, d, Ea, Eb, y, tau) in (0, 1)
            # joint kernel of the S-characters and the p*-character
            cols = []
            for y in sols:
                b = char_bits(c, d, Ca, Cb, y)
                if lam_char(c, d, Ca, Cb, y, tau):
                    b |= 1 << len(c.S)
                cols.append(b)
            jk = combos_of(sols, gf2_kernel(cols, len(c.S) + 1))
            dimJ[len(jk)] = dimJ.get(len(jk), 0) + 1
            if c.q is None:
                if any(check_solution(c, d, Ea, Eb, Ca, Cb, y, tau)["nondeg"] for y in jk):
                    tau_good += 1
            else:
                if any(delta_char(c, d, Ea, Eb, y, tau) == 1 for y in jk):
                    tau_good += 1
            # with the constant-freeness of the v^2-direction
            cf = additive_kernel(d, tau, cf=True)
            dimCF[len(cf)] = dimCF.get(len(cf), 0) + 1
        print("  %-8s q=%-4s |S|=%d: G_tau(K) %s; characters take values in {0,1} %s; "
              "identities on all solutions %s; joint kernel of the characters on S and at p* "
              "%s; tau with a solution there and character 1 at q (N2 = 2) resp. "
              "nondegenerate (N2 = 1): %d of 255; with constant-freeness of v^2: %s"
              % (kind, qn if qn else "-", nS, fmt_hist(dimG), vals_ok, ident_ok,
                 fmt_hist(dimJ), tau_good, fmt_hist(dimCF)))
        check(vals_ok and ident_ok, "characters " + kind + str(qn))


# ------------------------------------------------------------------------------------------
# Parts F and G: tau-independent K-linear criteria (exact for each given pair)
# ------------------------------------------------------------------------------------------

def frob_sqrt_space(basis):
    return [[fsqrt(x) for x in v] for v in basis]


def reduce_basis(vs, n):
    return rref(vs, n)[0] if vs else []


def intersect(U, V, n):
    if not U or not V:
        return []
    m = len(U)
    cols = U + V
    ker = nullspace([[cols[c][r] for c in range(len(cols))] for r in range(n)], len(cols))
    out = []
    for kv in ker:
        w = [0] * n
        for a, u in zip(kv[:m], U):
            w = vadd(w, vscale(a, u))
        out.append(w)
    return reduce_basis(out, n)


def apply(M, v):
    return [sum_lin(row, v) for row in M]


def descending(A, B, L, n):
    """Solutions y in span L of A y^[2] = tau B y with tau != 0 (any tau in the algebraic
    closure) lie in every M_k: M_0 = L, I_k = A(M_k^[2]) cap B(M_k),
    M_{k+1} = {y in M_k : B y in I_k} cap {y in M_k : A y^[2] in I_k}."""
    nr = len(A)
    M = reduce_basis(L, n)
    dims = [len(M)]
    while M:
        BM = [apply(B, m) for m in M]
        AM = [apply(A, [sq(x) for x in m]) for m in M]
        I = intersect(BM, AM, nr)

        def pre(images, twisted):
            m = len(images)
            cols = images + I
            ker = nullspace([[cols[c][r] for c in range(len(cols))] for r in range(nr)],
                            len(cols))
            cs = [kv[:m] for kv in ker]
            return frob_sqrt_space(cs) if twisted else cs
        cc = intersect(pre(BM, False), pre(AM, True), len(M))
        newM = []
        for cv in cc:
            w = [0] * n
            for a, mvv in zip(cv, M):
                w = vadd(w, vscale(a, mvv))
            newM.append(w)
        newM = reduce_basis(newM, n)
        dims.append(len(newM))
        stop = len(newM) == len(M)
        M = newM
        if stop:
            break
    return dims, M


def tp_rows(c, ph_list, sel):
    # rows of the K-linear map y -> (phi(y)_0 x p*^[2]) (Frobenius square of [Tv]_0 x p*),
    # for the y-coordinates listed in sel (index into ph_list); zero iff T v|_{p*} = 0
    p2 = [sq(x) for x in c.p]
    rows = [[0] * len(ph_list) for _ in range(3)]
    for j in sel:
        cv = cvec(ph_list[j][0], p2)
        for r in range(3):
            rows[r][j] = cv[r]
    return rows


def within(M, rows, n, twisted):
    # all y in M satisfy rows . (y or y^[2]) = 0
    for m in M:
        v = [sq(x) for x in m] if twisted else m
        if any(apply(rows, v)):
            return False
    return True


def theta_equal_on(c, d, Ea, Eb, S):
    """Every y in span S has Sum_k s_k [T v_a]_k = lam a and Sum_k s_k [T v_b]_k = lam b
    (mod K q) with one lam: then theta_a = theta_b for every solution in S, and the
    character at q is 0 (T' scalar), so S holds no solution of the non-scalar branch."""
    a = cvec(mv(Ea[0], c.q), c.q)
    b = cvec(mv(Eb[0], c.q), c.q)
    m = len(S)
    rows = [[0] * (m + 1) for _ in range(6)]
    for t, y in enumerate(S):
        Va, Ua, Vb, Ub = assemble(d, y)
        pa = [0, 0, 0]
        pb = [0, 0, 0]
        for k in range(3):
            pa = vadd(pa, vscale(c.s[k], cvec(Ua[k], c.q)))
            pb = vadd(pb, vscale(c.s[k], cvec(Ub[k], c.q)))
        for r in range(3):
            rows[r][t] = pa[r]
            rows[3 + r][t] = pb[r]
    for r in range(3):
        rows[r][m] = a[r]
        rows[3 + r][m] = b[r]
    ker = nullspace(rows, m + 1)
    return rank([kv[:m] for kv in ker], m) == m if ker else False


def part_F():
    print("Part F: branch (a), two isotropic directions v_a, v_b, tau-independent criterion "
          "(exact for each pair, all tau != 0 in the algebraic closure; tau = infinity: "
          "Psi^T = 0)")
    rng = random.Random(6006)
    for kind, qn in VARIANTS:
        for nS in (0, 6 if qn else 8):
            for vb_is_v2 in (False, True):
                st = {}
                n = 6
                for _ in range(n):
                    c = make_config(rng, kind, qn, nS)
                    pr = sample_pair(rng, c, second_at_pstar=vb_is_v2)
                    if pr is None:
                        continue
                    Ea, Eb, Ca, Cb = pr
                    d = additive_data(c, Ea, Eb, Ca, Cb)
                    L = intersect(nullspace(d.B0, 12), frob_sqrt_space(nullspace(d.A0, 12)),
                                  12)
                    dims, M = descending(d.A, d.B, L, 12)
                    Minf = intersect(L, nullspace(d.B, 12), 12)   # tau = infinity
                    # T v|_{p*} = 0 for v_a (and for v_b unless v_b = v^2)
                    phs = [ph for _, ph in d.Ba] + [ph for _, ph in d.Bb]
                    rows_a = tp_rows(c, phs, range(6))
                    rows_b = tp_rows(c, phs, range(6, 12))
                    def p_dead(S):
                        if not S:
                            return "-"
                        # y -> sum_j y_j^2 (phi_j[0] x p*^[2]) is the Frobenius square of
                        # [T v]_0 x p*; it vanishes on S iff it vanishes on a basis of S
                        dead = within(S, rows_a, 12, True) or \
                            (not vb_is_v2 and within(S, rows_b, 12, True))
                        if dead:
                            return "Tv|p*=0"
                        if c.q is not None and theta_equal_on(c, d, Ea, Eb, S):
                            return "theta_a=theta_b"
                        return "OPEN"
                    key = (len(L), len(M), p_dead(M), len(Minf), p_dead(Minf))
                    st[key] = st.get(key, 0) + 1
                RES_F[(kind, qn, nS, vb_is_v2)] = st
                print("  %-8s q=%-4s |S|=%d v_b=%s (dim L, dim M_inf, M_inf in {Tv|p* = 0}, "
                      "dim (L cap ker B), same): %s"
                      % (kind, qn if qn else "-", nS, "v^2" if vb_is_v2 else "gen",
                         fmt_st(st)))
                check(all("OPEN" not in k for k in st), "branch (a) " + kind + str(qn))


RES_F = {}


def part_G():
    print("Part G: branch (b), one isotropic direction v_a, Psi^{T^2}(v_a, U_0) = 0, "
          "Q(v_b) = c Psi^T(v_a, v_b) (c = infinity: Psi^T = 0), with the constant-freeness of "
          "v^2 and T v|_{p*} != 0 off K v^2")
    rng = random.Random(7007)
    for kind, qn in VARIANTS:
        for nS in (0, 6 if qn else 8):
            for va_is_v2 in (False, True):
                st = {}
                n = 6
                for _ in range(n):
                    c = make_config(rng, kind, qn, nS)
                    pr = sample_pair(rng, c, second_at_pstar=True)
                    if pr is None:
                        continue
                    E1, E2, C1, C2 = pr
                    if va_is_v2:
                        Ea, Ca, Eb, Cb = E2, C2, E1, C1
                    else:
                        Ea, Ca, Eb, Cb = E1, C1, E2, C2
                    st_key = branch_b(c, Ea, Ca, Eb, Cb, va_is_v2)
                    st[st_key] = st.get(st_key, 0) + 1
                RES_G[(kind, qn, nS, va_is_v2)] = st
                print("  %-8s q=%-4s |S|=%d v_a=%s (dim of the x_a-space, dim M_inf, "
                      "M_inf killed, dim ker B', ker B' killed): %s"
                      % (kind, qn if qn else "-", nS, "v^2" if va_is_v2 else "gen",
                         fmt_st(st)))
                check(all("OPEN" not in k for k in st), "branch (b) " + kind + str(qn))


RES_G = {}


def branch_b(c, Ea, Ca, Eb, Cb, va_is_v2):
    """v_a isotropic (Par), v_b = the other basis vector (v^2 if not va_is_v2, else a general
    vector).  Step 1 (K-linear): Psi^{T^2}(v_a, v_b) = 0 with [T^2 v^2]_0 = 0.  Step 2:
    Q(v_b) = c Psi^T(v_a, v_b), i.e. A' z^[2] = c B' z in z = (U_b, w)."""
    PQa, PQb = PQ_table(c, Ca), PQ_table(c, Cb)
    Ba = par_basis(c, Ea)
    # step 1: unknowns x (Par-coordinates of T^2 v_a; with x_0-part 0 if v_a = v^2) and V_b
    kb = (1, 2) if not va_is_v2 else (0, 1, 2)          # free k of V_b
    cols = [psi_from(gp, PQb) for gp, _ in Ba]
    for k in kb:
        for i in range(3):
            G = [[0, 0, 0] for _ in range(3)]
            G[k][i] = 1
            cols.append(psi_from(G, PQa))
    rows = [[cols[j][r] for j in range(len(cols))] for r in range(21)]
    if va_is_v2:
        # [T^2 v_a]_0 = 0: sum_j x_j gp_j[0] = 0
        for i in range(3):
            rows.append([Ba[j][0][0][i] for j in range(6)] + [0] * (len(cols) - 6))
    ker = nullspace(rows, len(cols))
    ker = [kv for kv in ker]
    X = reduce_basis([kv[:6] for kv in ker], 6)
    if not X:
        return (0, 0, "-", 0, "-")
    # express each basis vector of X with its V_b (kernel is a graph over its x-part when
    # the x-part map is injective; otherwise keep all kernel vectors)
    data = []
    for kv in ker:
        xs = kv[:6]
        Vb = [[0, 0, 0] for _ in range(3)]
        for t, k in enumerate(kb):
            for i in range(3):
                Vb[k][i] = kv[6 + 3 * t + i]
        Va = [[0, 0, 0] for _ in range(3)]
        ph = [[0, 0, 0] for _ in range(3)]
        for j in range(6):
            gp, pj = Ba[j]
            for k in range(3):
                for i in range(3):
                    Va[k][i] ^= fmul(xs[j], gp[k][i])
                    ph[k][i] ^= fmul(xs[j], pj[k][i])
        data.append((Va, Vb, ph))
    d = len(data)
    # step 2: z = (U_b (free k: 1,2 if v_b = v^2 else 0,1,2), w_1..w_d); y_a = sum w_i sqrt(.)
    ku = (1, 2) if not va_is_v2 else (0, 1, 2)
    nU = 3 * len(ku)
    n = nU + d
    Acols, Bcols = [], []
    for k in ku:
        for i in range(3):
            Acols.append(vec(pmul(c.ells[k], pmul(c.Q[i], c.Q[i])), 5))   # rep(U_b), in U^2
            G = [[0, 0, 0] for _ in range(3)]
            G[k][i] = 1
            Bcols.append(psi_from(G, PQa))                                # F(U_b, C_a)
    for Va, Vb, ph in data:
        Acols.append(psi_from(Vb, PQb))                 # F(T^2 v_b, C_b), in w^2
        Bcols.append(psi_from(sqrt_mat(ph), PQb))       # F(T v_a, C_b), in w
    A = [[Acols[j][r] for j in range(n)] for r in range(21)]
    B = [[Bcols[j][r] for j in range(n)] for r in range(21)]
    Lfull = [[1 if t == j else 0 for t in range(n)] for j in range(n)]
    if va_is_v2:
        # [T v_a]_0 = 0: sum_i w_i sqrt(ph_i)[0] = 0 (K-linear in w)
        r0 = [[0] * nU + [fsqrt(data[t][2][0][i]) for t in range(d)] for i in range(3)]
        Lfull = nullspace(r0, n)
    dims, M = descending(A, B, Lfull, n)
    KB = intersect(Lfull, nullspace(B, n), n)

    def killed(S):
        if not S:
            return "-"
        # w = 0 on S, or T v_a|_{p*} = 0 on S (v_a general), or T v_b|_{p*} = 0 (v_b general)
        if all(not any(s[nU:]) for s in S):
            return "w=0"
        if not va_is_v2:
            rows_a = []
            p2 = [sq(x) for x in c.p]
            for r in range(3):
                row = [0] * n
                for t in range(d):
                    row[nU + t] = cvec(data[t][2][0], p2)[r]
                rows_a.append(row)
            if within(S, rows_a, n, True):
                return "Tv_a|p*=0"
        else:
            # v_b general: T v_b|_{p*} = 0 iff U_b0 x p* = 0 (K-linear in U_b)
            rows_b = []
            for r in range(3):
                row = [0] * n
                for i in range(3):
                    e = [0, 0, 0]
                    e[i] = 1
                    row[i] = cvec(e, c.p)[r]
                rows_b.append(row)
            if within(S, rows_b, n, False):
                return "Tv_b|p*=0"
        return "OPEN"
    return (d, len(M), killed(M), len(KB), killed(KB))


def main():
    part_A()
    part_B()
    part_C()
    part_D()
    part_E()
    part_F()
    part_G()
    print("violations: %d" % len(FAIL))
    print("runtime: %.1f s" % (time.time() - T0))
    sys.exit(1 if FAIL else 0)


if __name__ == "__main__":
    main()
