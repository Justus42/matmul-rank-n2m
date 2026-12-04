# Außerhalb der Stufen, ungeprüft, kein Status.
#
# Companion script to claudecode-char2-r0-sieben-hebel.md (characteristic 2, <3,2,9>, case A,
# r0 = 7, N2 = 2 and N2 = 1).  Standard library only.
#
# Run (in this directory):   python3 -I -B claudecode-char2-r0-sieben-hebel.py
#
# Part A  control of the order statements for Psi_{Omega,1}, Psi_{Omega,2} (Satz 11 of A3) on a
#         random linear model over GF(2^8): only the evaluation constraints at q and p* that the
#         prose derives are imposed (prose section 1.3); the script checks the lower bounds,
#         the proportionality of the leading parts at q (prose 1.4), the existence of the
#         combination Psi_+ of higher order, the forced divisibility in collinear positions,
#         the tangency of M_q and Phi_{u,q} at p* (prose section 2.2), and how often the bounds are
#         attained in the model.  This is a control, not an argument.
# Part B  value check of the fibre identity behind Satz 11(2) at a 1-dim fibre.
# Part C  counting overview N2 = 2 (prose section 1.6): Bezout numbers at GCD degree d = 0 for
#         the pairs (Psi, Psi), (Psi, M_x), (Psi, Phi_u,x), (Psi, Phi_w,x) and the old pairs of the
#         plan, per position; the candidates of the plan are taken from the plan script itself,
#         loaded from its file (hash checked), so both stay in step.
# Part D  counting overview N2 = 1 (prose section 3).
#
# Lower bounds only: higher orders can only lower the Bezout numbers.  All finite numbers are
# necessary-condition arithmetic, never an argument by themselves.

import hashlib
import importlib.util
import itertools
import math
import os
import random
import time

T0 = time.time()
HERE = os.path.dirname(os.path.abspath(__file__))
PLAN = os.path.join(HERE, "claudecode-char2-r0-sieben-n2-zwei-bauplan.py")
PLAN_SHA = "874d93c012f5bb51ccda303c99bced5bc4f47ff49f783f8ff85f4d651a871704"

with open(PLAN, "rb") as fh:
    got = hashlib.sha256(fh.read()).hexdigest()
if got != PLAN_SHA:
    raise SystemExit("FAIL: plan script changed (sha256 %s)" % got)
spec = importlib.util.spec_from_file_location("bauplan", PLAN)
BP = importlib.util.module_from_spec(spec)
spec.loader.exec_module(BP)

gmul, ginv = BP.gmul, BP.ginv
ORD, J2, J3 = BP.ORD, BP.J2, BP.J3


# ------------------------------------------------------------------------------------------
# GF(2^8) helpers and polynomials in (Z, X, Y): dict {(a, b, c): coef} for Z^a X^b Y^c
# ------------------------------------------------------------------------------------------

def gsqrt(a):
    r = a
    for _ in range(7):
        r = gmul(r, r)
    return r  # a^(2^7) is the square root in GF(2^8)


def dot(u, v):
    s = 0
    for a, b in zip(u, v):
        s ^= gmul(a, b)
    return s


def cross(a, b):
    return (gmul(a[1], b[2]) ^ gmul(a[2], b[1]),
            gmul(a[2], b[0]) ^ gmul(a[0], b[2]),
            gmul(a[0], b[1]) ^ gmul(a[1], b[0]))


def scal(c, v):
    return tuple(gmul(c, x) for x in v)


def vadd(u, v):
    return tuple(a ^ b for a, b in zip(u, v))


def padd(*ps):
    C = {}
    for A in ps:
        for k, v in A.items():
            C[k] = C.get(k, 0) ^ v
            if C[k] == 0:
                del C[k]
    return C


def pscal(c, A):
    return {k: gmul(c, v) for k, v in A.items() if gmul(c, v)}


def pmul(A, B):
    C = {}
    for ka, u in A.items():
        for kb, v in B.items():
            k = tuple(x + y for x, y in zip(ka, kb))
            C[k] = C.get(k, 0) ^ gmul(u, v)
            if C[k] == 0:
                del C[k]
    return C


def lin(l):
    """linear form l0 Z + l1 X + l2 Y as polynomial"""
    out = {}
    for i, c in enumerate(l):
        if c:
            e = [0, 0, 0]
            e[i] = 1
            out[tuple(e)] = c
    return out


def peval(A, p):
    s = 0
    for k, v in A.items():
        t = v
        for base, e in zip(p, k):
            for _ in range(e):
                t = gmul(t, base)
        s ^= t
    return s


def local(A, p):
    """expand A(p + u e_j + w e_k), j < k the indices with ... ; returns dict (du, dw) -> coef.
    p is any representative; the two directions are the standard vectors other than the chart
    index i (p[i] != 0)."""
    i = next(t for t in range(3) if p[t])
    j, k = [t for t in range(3) if t != i]
    # each variable as polynomial in (u, w)
    var = []
    for t in range(3):
        d = {}
        if p[t]:
            d[(0, 0)] = p[t]
        if t == j:
            d[(1, 0)] = 1
        if t == k:
            d[(0, 1)] = 1
        var.append(d)
    out = {}
    for mono, coef in A.items():
        term = {(0, 0): coef}
        for t, e in enumerate(mono):
            for _ in range(e):
                nt = {}
                for (a, b), x in term.items():
                    for (c, d2), y in var[t].items():
                        kk = (a + c, b + d2)
                        nt[kk] = nt.get(kk, 0) ^ gmul(x, y)
                term = {kk: x for kk, x in nt.items() if x}
        for kk, x in term.items():
            out[kk] = out.get(kk, 0) ^ x
            if out[kk] == 0:
                del out[kk]
    return out


def ordinary_order(A, p):
    L = local(A, p)
    return min(a + b for (a, b) in L) if L else 99


def part(L, deg):
    return {k: v for k, v in L.items() if sum(k) == deg}


def weighted_local(A, kind):
    """at J = [1:0:0]: dict (x, y) -> coef with y = Y (J2) or y = T = Y + X^2 (J3)"""
    if kind == J2:
        out = {}
        for (a, b, c), v in A.items():
            out[(b, c)] = out.get((b, c), 0) ^ v
            if out[(b, c)] == 0:
                del out[(b, c)]
        return out
    return BP.subst_T(A)


def wts(kind):
    return (1, 2) if kind == J2 else (1, 3)


def order_at(A, p, kind):
    if kind == ORD:
        return ordinary_order(A, p)
    W = weighted_local(A, kind)
    wx, wy = wts(kind)
    return min(wx * a + wy * b for (a, b) in W) if W else 99


def leading(A, p, kind, o):
    if kind == ORD:
        return part(local(A, p), o)
    W = weighted_local(A, kind)
    wx, wy = wts(kind)
    return {k: v for k, v in W.items() if wx * k[0] + wy * k[1] == o}


def proportional_combination(P1, P2):
    """return c with P2 + c P1 = 0 (P1 != 0), or None"""
    if not P1:
        return None
    m = next(iter(P1))
    c = gmul(P2.get(m, 0), ginv(P1[m]))
    if padd(P2, pscal(c, P1)):
        return "no"
    return c


def solve3(Mrows, rhs):
    """solve M a = rhs over GF(2^8), M 3x3 list of rows"""
    A = [list(r) + [b] for r, b in zip(Mrows, rhs)]
    n = 3
    for col in range(n):
        piv = next((r for r in range(col, n) if A[r][col]), None)
        if piv is None:
            return None
        A[col], A[piv] = A[piv], A[col]
        inv = ginv(A[col][col])
        A[col] = [gmul(inv, x) for x in A[col]]
        for r in range(n):
            if r != col and A[r][col]:
                f = A[r][col]
                A[r] = [x ^ gmul(f, y) for x, y in zip(A[r], A[col])]
    return [A[r][n] for r in range(n)]


# ------------------------------------------------------------------------------------------
# Part A: random linear model
# ------------------------------------------------------------------------------------------

E0, E1, E2 = (1, 0, 0), (0, 1, 0), (0, 0, 1)
BASE = {ORD: 1, J2: 2, J3: 3}


def normal_form(name, rnd):
    if name == "diag":
        mu = rnd.randrange(2, 256)
        Es = [[0, 0, 0], [0, 1, 0], [0, 0, mu]]
        eig = {"q1": (E0, ORD), "q2": (E1, ORD), "q3": (E2, ORD)}
    elif name == "j21":
        Es = [[0, 1, 0], [0, 0, 0], [0, 0, 1]]  # E* P = (X, 0, Y)
        eig = {"J": (E0, J2), "s": (E2, ORD)}
    else:
        Es = [[0, 1, 0], [0, 0, 1], [0, 0, 0]]  # E* P = (X, Y, 0)
        eig = {"J": (E0, J3)}
    P = (lin((1, 0, 0)), lin((0, 1, 0)), lin((0, 0, 1)))
    EP = tuple(padd(*[pscal(Es[i][j], P[j]) for j in range(3)]) for i in range(3))
    # Q* = P x E*P
    Q = (padd(pmul(P[1], EP[2]), pmul(P[2], EP[1])),
         padd(pmul(P[2], EP[0]), pmul(P[0], EP[2])),
         padd(pmul(P[0], EP[1]), pmul(P[1], EP[0])))
    return Q, eig


def cubic_of(E, Q):
    P = (lin((1, 0, 0)), lin((0, 1, 0)), lin((0, 0, 1)))
    out = {}
    for i in range(3):
        row = padd(*[pscal(E[i][j], P[j]) for j in range(3)])
        out = padd(out, pmul(row, Q[i]))
    return out


def quadric_of(c, Q):
    return padd(*[pscal(c[i], Q[i]) for i in range(3)])


def Ev(E, v):
    return tuple(dot(E[i], v) for i in range(3))


def rnd_vec(rnd, nonzero=False):
    while True:
        v = tuple(rnd.randrange(256) for _ in range(3))
        if any(v) and (not nonzero or all(v)):
            return v


def make_point(lage, q, rnd):
    """p* in normal-form coordinates for a position tag"""
    while True:
        a, b = rnd.randrange(1, 256), rnd.randrange(1, 256)
        if lage == "gen":
            p = (1, a, b)
        elif lage == "Z0":      # on Z = 0
            p = (0, a, b)
        elif lage == "Y0":      # on Y = 0
            p = (1, a, 0)
        elif lage == "X0":      # on X = 0
            p = (1, 0, b)
        else:
            raise ValueError(lage)
        if p != q:
            return p


def model_instance(nf, qname, lage, rnd, with_q=True, fibre=None):
    """with_q = False: N2 = 1 model (q is then only a label, no constraint at q);
    fibre = name of an ordinary eigenpoint e that is a 1-dim fibre (P1), with random fibre
    direction n = sqrt(nu), n . e = 0, and T acting on W_e as a scalar t."""
    Q, eig = normal_form(nf, rnd)
    q, qkind = eig[qname]
    p = make_point(lage, q, rnd)
    # line at infinity H (= the constant 1 of the affine coordinates), nonzero at q and p*
    while True:
        H = rnd_vec(rnd)
        if dot(H, q) and dot(H, p) and all(dot(H, e[0]) for e in eig.values()):
            break
    qh = scal(ginv(dot(H, q)), q)
    ph = scal(ginv(dot(H, p)), p)
    if peval(Q[0], ph) == 0 and peval(Q[1], ph) == 0 and peval(Q[2], ph) == 0:
        return None  # p* would be an eigenpoint
    # basis l0 = H, l1, l2 through p*
    while True:
        l1 = cross(rnd_vec(rnd), ph)
        l2 = cross(rnd_vec(rnd), ph)
        if solve3([H, l1, l2], [1, 0, 0]) is not None and dot(l1, qh) and dot(l2, qh):
            break
    ell = [H, l1, l2]
    s = [gsqrt(dot(l, qh)) for l in ell]  # s0 = 1
    # psi: psi(q) = 0, psi(p*) = 1, used to adjust E p* without touching E q
    while True:
        psi = cross(qh, rnd_vec(rnd))
        if dot(psi, ph):
            psi = scal(ginv(dot(psi, ph)), psi)
            break
    Qp = tuple(peval(Q[i], ph) for i in range(3))

    def fix_at_p(E):
        """add r psi^T so that C_E(p*) = 0"""
        val = dot(Ev(E, ph), Qp)
        if val == 0:
            return E
        while True:
            r = rnd_vec(rnd)
            g = dot(r, Qp)
            if g:
                break
        t = gmul(val, ginv(g))
        return [[E[i][j] ^ gmul(gmul(t, r[i]), psi[j]) for j in range(3)] for i in range(3)]

    def set_q(E, target):
        """add (target - E q) H^T so that E q = target exactly"""
        d = vadd(target, Ev(E, qh))
        return [[E[i][j] ^ gmul(d[i], H[j]) for j in range(3)] for i in range(3)]

    Es = {}
    for i in (1, 2):
        E0m = [[rnd.randrange(256) for _ in range(3)] for _ in range(3)]
        if i == 2:
            E0m = fix_at_p(set_q(E0m, Ev(E0m, qh)))
        base = Ev(E0m, qh)
        Es[(i, 0)] = E0m
        for k in (1, 2):
            Em = [[rnd.randrange(256) for _ in range(3)] for _ in range(3)]
            if with_q:
                Em = set_q(Em, scal(s[k], base))
            Em = fix_at_p(Em)  # all u-cubics vanish at p*; w-cubics for l_k(p*) = 0, k = 1, 2
            Es[(i, k)] = Em
    # sanity: q-constraints kept after the p*-fix (psi(q) = 0)
    if with_q:
        for i in (1, 2):
            for k in (1, 2):
                assert Ev(Es[(i, k)], qh) == scal(s[k], Ev(Es[(i, 0)], qh))
    # 1-dim fibre at an eigenpoint e: n . (E_k e) = sqrt(l_k(e)) n . (E_0 e); adjust with r phi^T,
    # phi(q) = phi(p*) = 0, phi(e) = 1, so the constraints at q and p* stay untouched
    tau = None
    if fibre is not None:
        e = eig[fibre][0]
        eh = scal(ginv(dot(H, e)), e)
        se = [gsqrt(dot(l, eh)) for l in ell]
        while True:
            n = cross(eh, rnd_vec(rnd))
            if dot(n, qh) and any(n):
                break
        tval = rnd.randrange(1, 256)
        st = gsqrt(tval)
        phi = cross(qh, ph)
        phi = scal(ginv(dot(phi, eh)), phi)
        while True:
            rr = rnd_vec(rnd)
            if dot(n, rr):
                break
        for i in (1, 2):
            tgt0 = dot(n, Ev(Es[(i, 0)], eh))
            for k in (1, 2):
                Em = Es[(i, k)]
                cur = dot(n, Ev(Em, eh))
                beta = gmul(cur ^ gmul(se[k], tgt0), ginv(dot(n, rr)))
                Es[(i, k)] = [[Em[a][b] ^ gmul(gmul(beta, rr[a]), phi[b]) for b in range(3)] for a in range(3)]
                assert dot(n, Ev(Es[(i, k)], eh)) == gmul(se[k], tgt0)
    C = {key: cubic_of(E, Q) for key, E in Es.items()}
    # T' on F^3 / q in the coordinates of the two standard vectors other than q
    idx = [t for t in range(3) if q[t] == 0] if sum(1 for t in q if t) == 1 else None
    assert idx is not None and len(idx) == 2
    Tm = [[rnd.randrange(256) for _ in range(2)] for _ in range(2)]

    def red(v):
        return (v[idx[0]], v[idx[1]])

    def appT(x):
        return (gmul(Tm[0][0], x[0]) ^ gmul(Tm[0][1], x[1]), gmul(Tm[1][0], x[0]) ^ gmul(Tm[1][1], x[1]))

    def lift(x, rest):
        v = list(rest)
        v[idx[0]], v[idx[1]] = x
        return tuple(v)

    a = red(Ev(Es[(1, 0)], qh))
    b = red(Ev(Es[(2, 0)], qh))
    Ta, Tb, TTb = appT(a), appT(b), appT(appT(b))
    # quadrics: U0 + s1 U1 + s2 U2 = T a (mod q); s1 R1 + s2 R2 = T b; s1 W1 + s2 W2 = T^2 b
    cU = [rnd_vec(rnd) for _ in range(3)]
    cR = [None, rnd_vec(rnd), rnd_vec(rnd)]
    cW = [None, rnd_vec(rnd), rnd_vec(rnd)]
    if with_q:
        acc = vadd(scal(s[1], cU[1]), scal(s[2], cU[2]))
        cU[0] = lift(tuple(x ^ y for x, y in zip(Ta, red(acc))), cU[0])
        acc = scal(s[2], cR[2])
        cR[1] = lift(tuple(gmul(ginv(s[1]), x ^ y) for x, y in zip(Tb, red(acc))), cR[1])
        acc = scal(s[2], cW[2])
        cW[1] = lift(tuple(gmul(ginv(s[1]), x ^ y) for x, y in zip(TTb, red(acc))), cW[1])
    if fibre is not None:
        # fibre relations at e (sqrt picture): j1|_e = t v1|_e, j*|_e = t v2|_e, T(j*)|_e = t j*|_e;
        # corrections by multiples of q (no effect modulo q)
        nq = dot(n, qh)

        def sig(cs, ks):
            acc = 0
            for k in ks:
                acc ^= gmul(se[k], dot(n, cs[k]))
            return acc

        tg = gmul(st, dot(n, Ev(Es[(1, 0)], eh)))
        beta = gmul(sig(cU, (0, 1, 2)) ^ tg, ginv(gmul(se[0], nq)))
        cU[0] = vadd(cU[0], scal(beta, qh))
        tg = gmul(st, dot(n, Ev(Es[(2, 0)], eh)))
        beta = gmul(sig(cR, (1, 2)) ^ tg, ginv(gmul(se[2], nq)))
        cR[2] = vadd(cR[2], scal(beta, qh))
        tg = gmul(st, sig(cR, (1, 2)))
        beta = gmul(sig(cW, (1, 2)) ^ tg, ginv(gmul(se[2], nq)))
        cW[2] = vadd(cW[2], scal(beta, qh))
        # tangent direction tau at e: iota_e(x)(tau) = n . x, iota_e(x) = linear part of x . Q* at e
        others = [t_ for t_ in range(3) if e[t_] == 0]
        rows, rhs = [], []
        for t_ in others:
            x = [0, 0, 0]
            x[t_] = 1
            lp = part(local(quadric_of(tuple(x), Q), eh), 1)
            rows.append((lp.get((1, 0), 0), lp.get((0, 1), 0)))
            rhs.append(n[t_])
        det = gmul(rows[0][0], rows[1][1]) ^ gmul(rows[0][1], rows[1][0])
        if det:
            di = ginv(det)
            tau = (gmul(di, gmul(rhs[0], rows[1][1]) ^ gmul(rhs[1], rows[0][1])),
                   gmul(di, gmul(rows[0][0], rhs[1]) ^ gmul(rows[1][0], rhs[0])))
    U = [quadric_of(c, Q) for c in cU]
    R = [None] + [quadric_of(c, Q) for c in cR[1:]]
    W = [None] + [quadric_of(c, Q) for c in cW[1:]]
    Psi1 = padd(*[pmul(U[k], C[(2, k)]) for k in range(3)],
                *[pmul(R[k], C[(1, k)]) for k in (1, 2)])
    Psi2 = padd(*[pmul(lin(ell[k]), pmul(R[k], R[k])) for k in (1, 2)],
                *[pmul(W[k], C[(2, k)]) for k in (1, 2)])

    def Cform(i, F):
        """C_{F(A) v^(i)} by semilinearity: F = sum a_k l_k  ->  sum sqrt(a_k) C_k"""
        acoef = solve3([[ell[0][j], ell[1][j], ell[2][j]] for j in range(3)], list(F))
        return padd(*[pscal(gsqrt(acoef[k]), C[(i, k)]) for k in range(3)])

    # M_q, Phi_{u,q}, Phi_{w,q} with F, G through q; M_x for a general x
    F = cross(qh, rnd_vec(rnd))
    G = cross(qh, rnd_vec(rnd))
    uF, uG, wF, wG = Cform(2, F), Cform(2, G), Cform(1, F), Cform(1, G)
    Mq = padd(pmul(uF, wG), pmul(uG, wF))
    Phuq = padd(pmul(lin(G), pmul(uF, uF)), pmul(lin(F), pmul(uG, uG)))
    Phwq = padd(pmul(lin(G), pmul(wF, wF)), pmul(lin(F), pmul(wG, wG)))
    x = rnd_vec(rnd, nonzero=True)
    Fx, Gx = cross(x, rnd_vec(rnd)), cross(x, rnd_vec(rnd))
    Mx = padd(pmul(Cform(2, Fx), Cform(1, Gx)), pmul(Cform(2, Gx), Cform(1, Fx)))
    Phux = padd(pmul(lin(Gx), pmul(Cform(2, Fx), Cform(2, Fx))),
                pmul(lin(Fx), pmul(Cform(2, Gx), Cform(2, Gx))))
    return dict(Q=Q, eig=eig, q=q, qkind=qkind, qname=qname, p=ph, Psi1=Psi1, Psi2=Psi2,
                tau=tau, e=(eig[fibre][0] if fibre else None),
                Mq=Mq, Phuq=Phuq, Phwq=Phwq, Mx=Mx, Phux=Phux, U=U, R=R, W=W, ell=ell, qh=qh)


MODEL_CASES = [
    # (normal form, q, position of p*, collinear line through q and p* or None)
    ("diag", "q1", "gen", None),
    ("diag", "q1", "Z0", None),          # opposite side q2 q3
    ("diag", "q1", "Y0", "Y"),           # side q1 q2 (collinear)
    ("j21", "J", "gen", None),
    ("j21", "J", "X0", "X"),             # line J s
    ("j21", "J", "Y0", "Y"),             # tangent at J
    ("j21", "s", "gen", None),
    ("j21", "s", "X0", "X"),             # line J s (collinear for q = s)
    ("j21", "s", "Y0", None),            # tangent at J, opposite to s
    ("j3", "J", "gen", None),
    ("j3", "J", "Y0", "Y"),              # tangent at J
]


def part_A(trials=40):
    rnd = random.Random(20261204)
    print("Part A: random linear model over GF(2^8), %d instances per case" % trials)
    bad = 0
    for nf, qn, lg, coll in MODEL_CASES:
        stats = {}

        def note(key, val):
            stats.setdefault(key, {}).setdefault(val, 0)
            stats[key][val] += 1

        done = 0
        while done < trials:
            inst = model_instance(nf, qn, lg, rnd)
            if inst is None:
                continue
            done += 1
            q, qk, p = inst["q"], inst["qkind"], inst["p"]
            base = {ORD: 1, J2: 2, J3: 3}[qk]
            P1, P2 = inst["Psi1"], inst["Psi2"]
            o1, o2 = order_at(P1, q, qk), order_at(P2, q, qk)
            note("ord_q Psi1", o1)
            note("ord_q Psi2", o2)
            if min(o1, o2) < 2 * base:
                bad += 1
            # proportional leading parts and Psi_+
            L1 = leading(P1, q, qk, 2 * base)
            L2 = leading(P2, q, qk, 2 * base)
            c = proportional_combination(L1, L2)
            if c == "no":
                bad += 1
                note("leading parts proportional", False)
                continue
            note("leading parts proportional", True)
            Pp = P1 if c is None else padd(P2, pscal(c, P1))
            op = order_at(Pp, q, qk)
            note("ord_q Psi_+", op)
            if op < 2 * base + 1:
                bad += 1
            # other eigenpoints
            for nm, (e, kind) in inst["eig"].items():
                if e == q:
                    continue
                b2 = {ORD: 1, J2: 2, J3: 3}[kind]
                for tag, P in (("Psi1", P1), ("Psi2", P2), ("Psi_+", Pp)):
                    oo = order_at(P, e, kind)
                    note("ord_%s %s" % (nm, tag), oo)
                    if oo < 2 * b2:
                        bad += 1
            # p*
            for tag, P in (("Psi1", P1), ("Psi2", P2), ("Psi_+", Pp)):
                oo = ordinary_order(P, p)
                note("ord_p* %s" % tag, oo)
                if oo < 1:
                    bad += 1
            # building blocks at q and p* (U0 order at q: evaluation T a, generic)
            for tag, Pq in (("U0", inst["U"][0]), ("R1", inst["R"][1]), ("W1", inst["W"][1])):
                note("ord_q %s" % tag, order_at(Pq, q, qk))
                note("ord_p* %s" % tag, ordinary_order(Pq, p))
            # M_q, Phi_u,q, Phi_w,q, M_x, Phi_u,x
            Mq, Phu, Phw, Mx, Phux = inst["Mq"], inst["Phuq"], inst["Phwq"], inst["Mx"], inst["Phux"]
            for tag, P, need in (("M_q", Mq, 4 * base if qk == ORD else None),
                                 ("Phi_u,q", Phu, None), ("M_x", Mx, None), ("Phi_u,x", Phux, None)):
                oo = order_at(P, q, qk)
                note("ord_q %s" % tag, oo)
                if need is not None and oo < need:
                    bad += 1
            if qk == ORD:
                # x != q: order >= 3 at q (cancellation of the quadratic parts)
                if order_at(Mx, q, qk) < 3 or order_at(Phux, q, qk) < 3:
                    bad += 1
            oP = ordinary_order(Phw, p)
            note("ord_p* Phi_w,q", oP)
            if oP < 1:
                bad += 1
            # tangency at p*: quadratic part of Phi_u,q = kappa * (linear part of M_q)^2
            if coll is None:
                lm = part(local(Mq, p), 1)
                qp = part(local(Phu, p), 2)
                sq = {(2 * a, 2 * b): gmul(v, v) for (a, b), v in lm.items()}
                if lm:
                    cc = proportional_combination(sq, qp)
                    ok = cc not in ("no",)
                    note("tangency M_q/Phi_u,q at p*", ok)
                    if not ok:
                        bad += 1
                    note("ord_p* M_q", ordinary_order(Mq, p))
                    note("ord_p* Phi_u,q", ordinary_order(Phu, p))
            # collinear: forced divisibility of Psi_+ by the line
            if coll is not None:
                # divisibility: f vanishes identically on the line?
                # check f|_L == 0 by evaluating at random points of the line
                zero = all(peval(Pp, vadd(scal(rnd.randrange(256), q), scal(rnd.randrange(256), p))) == 0
                           for _ in range(12))
                note("line divides Psi_+", zero)
                if not zero:
                    bad += 1
                zero1 = all(peval(P1, vadd(scal(rnd.randrange(256), q), scal(rnd.randrange(256), p))) == 0
                            for _ in range(12))
                note("line divides Psi1", zero1)
        print("  case %s, q = %s, p* %s%s" % (nf, qn, lg, (", collinear line " + coll) if coll else ""))
        for key in sorted(stats):
            print("     %-34s %s" % (key, dict(sorted(stats[key].items(), key=lambda t: str(t[0])))))
    print("Part A violations of the derived lower bounds / identities: %d" % bad)
    if bad:
        raise SystemExit("FAIL in part A")


def value_at_direction(Lpart, tau):
    v = 0
    for (a, b), c in Lpart.items():
        t = c
        for _ in range(a):
            t = gmul(t, tau[0])
        for _ in range(b):
            t = gmul(t, tau[1])
        v ^= t
    return v


def part_A2(trials=40):
    """tangent rule H4 at an ordinary eigenpoint e in P1, and the N2 = 1 model (no q)."""
    rnd = random.Random(4122026)
    print("Part A2: tangent rule H4 at an eigenpoint in P1; N2 = 1 model")
    bad = 0
    for with_q, nf, qn, fib in ((True, "diag", "q1", "q2"), (False, "diag", "q1", "q2"),
                                (True, "j21", "J", "s"), (False, "j21", "J", "s")):
        stats = {}
        done = 0
        while done < trials:
            inst = model_instance(nf, qn, "gen", rnd, with_q=with_q, fibre=fib)
            if inst is None or inst["tau"] is None:
                continue
            done += 1
            e, tau = inst["e"], inst["tau"]
            for tag in ("Psi1", "Psi2", "Mq", "Phuq", "Mx", "Phux"):
                P = inst[tag]
                o = ordinary_order(P, e)
                if o == 99:
                    continue
                # all six have the lower bound 2 at e; the rule: the degree-2 part vanishes at tau
                lead = part(local(P, e), 2)
                val = value_at_direction(lead, tau) if o >= 2 else 1
                key = "%s: order %s, degree-2 part vanishes at tau" % (tag, o if o <= 2 else ">2")
                stats[(key, val == 0)] = stats.get((key, val == 0), 0) + 1
                if val != 0:
                    bad += 1
            if not with_q:
                # N2 = 1: Psi1, Psi2 not proportional, orders at the eigenpoints and p*
                P1, P2 = inst["Psi1"], inst["Psi2"]
                prop = proportional_combination(P1, P2)
                stats[("Psi1, Psi2 proportional", prop not in ("no",))] = \
                    stats.get(("Psi1, Psi2 proportional", prop not in ("no",)), 0) + 1
                for nm, (ev, kind) in inst["eig"].items():
                    for tag, P in (("Psi1", P1), ("Psi2", P2)):
                        o = order_at(P, ev, kind)
                        stats[("ord_%s %s" % (nm, tag), o)] = stats.get(("ord_%s %s" % (nm, tag), o), 0) + 1
                        if o < 2 * BASE[kind]:
                            bad += 1
        print("  %s, %s, fibre eigenpoint %s:" % (nf, "N2 = 2 (q = %s)" % qn if with_q else "N2 = 1", fib))
        for key in sorted(stats, key=str):
            print("     %-62s %d" % (key, stats[key]))
    print("Part A2 violations: %d" % bad)
    if bad:
        raise SystemExit("FAIL in part A2")


# ------------------------------------------------------------------------------------------
# Part B: value identity of Satz 11(2) at a 1-dim fibre P
# ------------------------------------------------------------------------------------------

def part_B(trials=2000):
    rnd = random.Random(7)
    bad = 0
    for _ in range(trials):
        ell = [rnd.randrange(1, 256) for _ in range(3)]  # values l_k(P), H(P) = 1
        c1, c2, t = rnd.randrange(1, 256), rnd.randrange(1, 256), rnd.randrange(1, 256)
        # cubic values forced by C_{l(A)v}(P)^2 = l(P) C_v(P)^2
        C1 = [gmul(gsqrt(l), c1) for l in ell]
        C2 = [gmul(gsqrt(l), c2) for l in ell]

        def quad_vals(target):
            # values X_k with sum l_k X_k^2 = target; X_0 solved
            X = [0] + [rnd.randrange(256) for _ in range(2)]
            acc = 0
            for k in (1, 2):
                acc ^= gmul(ell[k], gmul(X[k], X[k]))
            X[0] = gsqrt(gmul(acc ^ target, ginv(ell[0])))
            return X

        U = quad_vals(gmul(t, gmul(c1, c1)))           # j1|_P = t v1|_P
        R = quad_vals(gmul(t, gmul(c2, c2)))           # j*|_P = t v2|_P
        thetaR = 0
        for k in range(3):
            thetaR ^= gmul(ell[k], gmul(R[k], R[k]))
        Wv = quad_vals(gmul(t, thetaR))                # T(j*)|_P = t j*|_P
        psi1 = 0
        for k in range(3):
            psi1 ^= gmul(U[k], C2[k]) ^ gmul(R[k], C1[k])
        psi2 = thetaR
        for k in range(3):
            psi2 ^= gmul(Wv[k], C2[k])
        if psi1 or psi2:
            bad += 1
    print("Part B: value identity of Satz 11(2) at a 1-dim fibre, %d instances, violations %d" % (trials, bad))
    if bad:
        raise SystemExit("FAIL in part B")


# ------------------------------------------------------------------------------------------
# Part C: counting overview N2 = 2
# ------------------------------------------------------------------------------------------

def restricted_line_order(kind, w, Lw):
    """lower bound for the order of f|_L at a special point of kind `kind`, f of (weighted)
    order >= w, L a line through the point with (weighted) order Lw there"""
    if kind == ORD:
        return w
    if kind == J2:
        return math.ceil(w / 2) if Lw == 1 else w   # L = X (parameter Y, weight 2) / L = Y
    # J3: tangent Y = T + X^2 (weight 2): X^a T^b -> X^(a+2b); transversal line: -> order a+b
    return w - w // 3 if Lw == 2 else math.ceil(w / 3)


def psi_candidates(lg, q):
    """Psi (= Psi_1, every element of the pencil) and Psi_+ (one element, one more at q)."""
    pts = lg["pts"]
    out = []
    for name, extra in (("Psi", 0), ("Psi_+", 1)):
        o = {}
        for x, kind in pts.items():
            if x == "p":
                o[x] = 1
            else:
                o[x] = 2 * BASE[kind] + (extra if x == q else 0)
        deg, red = 5, False
        if lg["L"] is not None:
            Lo = lg["forms"][lg["L"]]
            on = [x for x in pts if Lo.get(x, 0) > 0]
            tot = sum(restricted_line_order(pts[x], o[x], Lo[x]) for x in on)
            if tot > deg:
                o = {x: max(0, o[x] - Lo.get(x, 0)) for x in o}
                deg, red = 4, True
        out.append((name + ("/L" if red else ""), deg, o, red))
    return out


def classify(nm):
    if nm.startswith("Psi"):
        return "Psi"
    if nm.startswith("M_"):
        return "M"
    if nm.startswith("Phi_u"):
        return "Phi_u"
    return "Phi_w"


def best_pairs(lg, cands, h4_points=()):
    """best d = 0 value per pair class; h4_points: ordinary eigenpoints in P1 where the tangent
    rule (prose 1.7) adds 1 to the local intersection of every pair (non-collinear only)."""
    res = {}
    for A, B in itertools.combinations(cands, 2):
        if A[0] == B[0]:
            continue
        v, red = BP.bez(lg, A, B)
        v += lg["bL"] if red else 0
        v -= len(h4_points)
        key = tuple(sorted((classify(A[0]), classify(B[0]))))
        if key not in res or v < res[key][0]:
            res[key] = (v, A[0], B[0])
    return res


def part_C():
    print()
    print("Part C: N2 = 2, d = 0 Bezout values (lower-bound orders, pencil rule at q, collinear")
    print("        division of Psi_+), best pair per class; margin = allowed - value")
    rows = []
    for lg in BP.lagen():
        q = lg["q"]
        cands = BP.candidates(lg) + psi_candidates(lg, q)
        nP1 = 13 - lg["S"]
        res = best_pairs(lg, cands)
        old = min(v for k, v in res.items() if "Psi" not in k)
        new = min(v for k, v in res.items() if "Psi" in k)
        # tangent rule H4 (prose 1.7) at ordinary eigenpoints in P1, non-collinear positions only
        h4 = None
        if lg["L"] is None:
            res4 = best_pairs(lg, cands, h4_points=h4_points(lg, q, nP1))
            h4 = min(v for k, v in res4.items() if "Psi" in k)
        wtd = forced_divisions(lg, cands)
        h3 = None
        if lg["L"] is not None:
            # prose 1.5: Psi_1|_L has all its 5 zeros at the special points of L, so S meets L
            # only if L divides the whole pencil; in the branch "L does not divide Psi_1": bL = 0
            Lo = lg["forms"][lg["L"]]
            psi1 = [c for c in cands if c[0] == "Psi"][0]
            on = [x for x in lg["pts"] if Lo.get(x, 0) > 0]
            tot = sum(restricted_line_order(lg["pts"][x], psi1[2][x], Lo[x]) for x in on)
            assert tot == psi1[1], (lg["name"], tot)
            lg0 = dict(lg, bL=0)
            res3 = best_pairs(lg0, cands)
            h3 = min(v for k, v in res3.items() if "Psi" in k)
        rows.append((lg, old, new, res, h4 if h4 is not None else h3, wtd))
        print("  %-62s |S|=%2d allowed %2d" % (lg["name"], lg["S"], lg["allowed"]))
        for key in sorted(res):
            v, a, b = res[key]
            print("      %-16s %3d  (%s x %s)" % ("/".join(key), v, a, b))
        print("      best old %d, best with Psi %d, margin old %+d, margin new %+d%s" % (
            old[0], new[0], lg["allowed"] - old[0], lg["allowed"] - new[0],
            "" if h4 is None else ", with tangent rule H4: %d (%+d)" % (h4[0], lg["allowed"] - h4[0])))
        if h3 is not None:
            print("      collinear, S on L excluded by Psi_1 (bL = 0): %d (%s x %s), margin %+d" % (
                h3[0], h3[1], h3[2], lg["allowed"] - h3[0]))
        print("      forced divisions by lines through two special points: %s" % (wtd if wtd else "none"))
    print()
    print("summary N2 = 2 (Lage | |S| | allowed | old best | Psi best (pair) | margin | H4 resp. bL = 0):")
    worst = None
    for lg, old, new, res, h4, wtd in rows:
        m = lg["allowed"] - new[0]
        worst = m if worst is None else min(worst, m)
        print("  %-62s %2d %2d %3d %3d %-22s %+d %s" % (
            lg["name"], lg["S"], lg["allowed"], old[0], new[0], "%s x %s" % (new[1], new[2]), m,
            "" if h4 is None else "%d (%+d)" % (h4[0], lg["allowed"] - h4[0])))
    print("smallest margin with Psi at d = 0 (N2 = 2): %+d" % worst)
    return rows


# ------------------------------------------------------------------------------------------
# Part D: counting overview N2 = 1
# ------------------------------------------------------------------------------------------

def lagen_n2_one():
    o = ORD
    L = []
    for k in range(4):
        pts = {"q1": o, "q2": o, "q3": o, "p": o}
        f = {"Z'": {"q2": 1, "q3": 1}, "X'": {"q1": 1, "q3": 1}, "Y'": {"q1": 1, "q2": 1}, "N": {},
             "Lp1": {"p": 1, "q1": 1}, "Lp2": {"p": 1, "q2": 1}, "Lp3": {"p": 1, "q3": 1}}
        L.append(dict(name="N2=1 diag, p* allgemein, %d Eigenpunkte in P1" % k, pts=pts, q=None,
                      forms=f, L=None, S=15 - k, allowed=14 - k, bL=0, nP1=k))
        f = {"Z'": {"q2": 1, "q3": 1, "p": 1}, "X'": {"q1": 1, "q3": 1}, "Y'": {"q1": 1, "q2": 1}, "N": {},
             "Lp1": {"p": 1, "q1": 1}}
        L.append(dict(name="N2=1 diag, p* auf Seite q2-q3, %d Eigenpunkte in P1" % k, pts=pts, q=None,
                      forms=f, L=None, S=15 - k, allowed=14 - k, bL=0, nP1=k))
    for k in range(3):
        pts = {"J": J2, "s": o, "p": o}
        for tag, f in (("allgemein", {"X": {"J": 1, "s": 1}, "Y": {"J": 2}, "Z": {"s": 1}, "N": {},
                                      "LpJ": {"J": 1, "p": 1}, "Lps": {"s": 1, "p": 1}}),
                       ("auf X (J-s)", {"X": {"J": 1, "s": 1, "p": 1}, "Y": {"J": 2}, "Z": {"s": 1}, "N": {}}),
                       ("auf Y (Tangente)", {"X": {"J": 1, "s": 1}, "Y": {"J": 2, "p": 1}, "Z": {"s": 1}, "N": {},
                                             "Lps": {"s": 1, "p": 1}})):
            L.append(dict(name="N2=1 jordan2+1, p* %s, %d Eigenpunkte in P1" % (tag, k), pts=pts, q=None,
                          forms=f, L=None, S=15 - k, allowed=14 - k, bL=0, nP1=k))
    for k in range(2):
        pts = {"J": J3, "p": o}
        for tag, f in (("allgemein", {"X": {"J": 1}, "Y": {"J": 2}, "N": {}, "LpJ": {"J": 1, "p": 1}}),
                       ("auf Y (Tangente)", {"X": {"J": 1}, "Y": {"J": 2, "p": 1}, "N": {}})):
            L.append(dict(name="N2=1 jordan3, p* %s, %d Eigenpunkte in P1" % (tag, k), pts=pts, q=None,
                          forms=f, L=None, S=15 - k, allowed=14 - k, bL=0, nP1=k))
    return L


def forced_divisions(lg, cands, skip=None):
    """candidates forced to be divisible by a line through two or more special points
    (sum of restricted orders > degree).  A pair whose two members are both forced to be
    divisible by the same line is not coprime, so its d = 0 value would be void."""
    hits = []
    for Fn, fo in lg["forms"].items():
        if Fn == skip:
            continue
        on = [x for x in lg["pts"] if fo.get(x, 0) > 0]
        if len(on) < 2:
            continue
        for nm, deg, o, red in cands:
            tot = sum(restricted_line_order(lg["pts"][x], o[x], fo[x]) for x in on)
            if tot > deg:
                hits.append((Fn, nm))
    return hits


def h4_points(lg, q, k):
    """worst case for the tangent rule: the k eigenpoints in P1 are taken weighted first
    (no rule there); the rule is used only at ordinary eigenpoints."""
    ordin = [x for x, kd in lg["pts"].items() if x not in (q, "p") and kd == ORD]
    weighted = [x for x, kd in lg["pts"].items() if x not in (q, "p") and kd != ORD]
    return ordin[:max(0, k - len(weighted))]


def part_D():
    print()
    print("Part D: N2 = 1 (no eigenpoint in P2), d = 0 Bezout values, best pair per class")
    worst = worst4 = None
    for lg in lagen_n2_one():
        cands = BP.candidates(lg)
        for nm in ("Psi1", "Psi2"):
            cands.append((nm, 5, {x: (1 if x == "p" else 2 * BASE[k]) for x, k in lg["pts"].items()}, False))
        hits = forced_divisions(lg, cands)
        res = best_pairs(lg, cands)
        old = min(v for k, v in res.items() if "Psi" not in k)
        new = min(v for k, v in res.items() if "Psi" in k)
        k = lg["nP1"]
        res4 = best_pairs(lg, cands, h4_points=h4_points(lg, None, k))
        h4 = min(v for kk, v in res4.items() if "Psi" in kk)
        m = lg["allowed"] - new[0]
        worst = m if worst is None else min(worst, m)
        m4 = lg["allowed"] - h4[0]
        worst4 = m4 if worst4 is None else min(worst4, m4)
        print("  %-58s |S|=%2d allowed %2d old %2d Psi %2d (%s x %s) margin %+d%s%s" % (
            lg["name"], lg["S"], lg["allowed"], old[0], new[0], new[1], new[2], m,
            "" if h4 is None else ", H4: %d (%+d)" % (h4[0], lg["allowed"] - h4[0]),
            "" if not hits else ", forced divisions %s" % hits))
    print("smallest margin with Psi at d = 0 (N2 = 1, without H4): %+d" % worst)
    print("smallest margin with Psi at d = 0 (N2 = 1, with H4): %+d" % worst4)


def main():
    part_A()
    part_A2()
    part_B()
    part_C()
    part_D()
    print("runtime %.1f s" % (time.time() - T0))


if __name__ == "__main__":
    main()
