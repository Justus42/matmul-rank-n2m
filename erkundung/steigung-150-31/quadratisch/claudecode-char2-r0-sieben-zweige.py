# Außerhalb der Stufen, ungeprüft, kein Status.
#
# Companion script to claudecode-char2-r0-sieben-zweige.md (characteristic 2, <3,2,9>, case A,
# r0 = 7, open branches of the lever for N2 = 2 and N2 = 1).  Standard library only.
#
# Run (in this directory):   python3 -I -B claudecode-char2-r0-sieben-zweige.py
#
# Part A  exact identities over GF(2)[t11, t12, t21, t22, f, g, x1, x2, ...] (polynomial
#         identities, checked symbolically): the alternating form B_O for O = T', T'^2, cT' + d,
#         the leading coefficients of Psi_1 .. Psi_4 at q, and the eigenvector equation behind
#         Q(v1 + c v2).
# Part B  control on a random linear model over GF(2^8) (no argument): leading parts at q of
#         Psi_1 .. Psi_4 in the normal forms diag (q ordinary), jordan_2+1 (q = J, weights 1,2)
#         and jordan_3 (q = J, weights 1,3); orders of the combinations in V_+.
# Part C  control on a random linear model over GF(2^8) (no argument): the interpolation on an
#         invariant line L through q and p* (prose section 3): the v2 triple has no further
#         point on L, the v1 triple at most one (prose section 3.1).
# Part D  counting at GCD degree d = 0 (arithmetic of lower bounds, prose sections 2.6, 3.4,
#         4.3 and the table in section 5).
#
# The random parts have fixed seeds.  Nothing here is an argument; Part A checks polynomial
# identities, Parts B and C only show that the prose formulas are consistent with a model in
# which exactly the derived local conditions are imposed.

import itertools
import math
import random
import time

T0 = time.time()
FAIL = []


def check(cond, msg):
    if not cond:
        FAIL.append(msg)
        print("  VIOLATION:", msg)


# ------------------------------------------------------------------------------------------
# Part A: exact identities over GF(2) polynomial rings
# polynomials: dict {exponent tuple: 1} over GF(2) in a fixed list of variables
# ------------------------------------------------------------------------------------------

VARS = ["t11", "t12", "t21", "t22", "f", "g", "x1", "x2", "y1", "y2", "gam"]
NV = len(VARS)


def v(name):
    e = [0] * NV
    e[VARS.index(name)] = 1
    return {tuple(e): 1}


def p_add(*ps):
    out = {}
    for p in ps:
        for k in p:
            if k in out:
                del out[k]
            else:
                out[k] = 1
    return out


def p_mul(p, q):
    out = {}
    for a in p:
        for b in q:
            k = tuple(x + y for x, y in zip(a, b))
            if k in out:
                del out[k]
            else:
                out[k] = 1
    return out


ONE = {tuple([0] * NV): 1}
ZERO = {}


def mat_vec(M, x):
    return [p_add(p_mul(M[0][0], x[0]), p_mul(M[0][1], x[1])),
            p_add(p_mul(M[1][0], x[0]), p_mul(M[1][1], x[1]))]


def mat_mul(M, N):
    return [[p_add(p_mul(M[i][0], N[0][j]), p_mul(M[i][1], N[1][j])) for j in range(2)]
            for i in range(2)]


def iota(x):
    # iota(e1) = f, iota(e2) = g (two independent leading forms)
    return p_add(p_mul(x[0], v("f")), p_mul(x[1], v("g")))


def B(O, x, y):
    return p_add(p_mul(iota(mat_vec(O, x)), iota(y)), p_mul(iota(x), iota(mat_vec(O, y))))


def det(x, y):
    return p_add(p_mul(x[0], y[1]), p_mul(x[1], y[0]))


def part_A():
    print("Part A: exact identities over GF(2)[...]")
    T = [[v("t11"), v("t12")], [v("t21"), v("t22")]]   # T e1 = t11 e1 + t21 e2 (columns)
    e1, e2 = [ONE, ZERO], [ZERO, ONE]
    a = [v("x1"), v("x2")]
    b = [v("y1"), v("y2")]
    tr = p_add(v("t11"), v("t22"))
    dt = p_add(p_mul(v("t11"), v("t22")), p_mul(v("t12"), v("t21")))
    B0 = B(T, e1, e2)
    B0_formula = p_add(p_mul(v("t12"), p_mul(v("f"), v("f"))),
                       p_mul(tr, p_mul(v("f"), v("g"))),
                       p_mul(v("t21"), p_mul(v("g"), v("g"))))
    check(B0 == B0_formula, "B_0 formula")
    # alternating and bilinear: B(x, y) = det(x, y) B_0
    check(B(T, a, b) == p_mul(det(a, b), B0), "B(a,b) = det(a,b) B_0")
    check(B(T, a, a) == ZERO, "B alternating")
    # Cayley-Hamilton in char 2 and B_{T^2} = tr(T) B_T
    T2 = mat_mul(T, T)
    CH = [[p_add(T2[i][j], p_mul(tr, T[i][j]), dt if i == j else ZERO) for j in range(2)]
          for i in range(2)]
    check(all(CH[i][j] == ZERO for i in range(2) for j in range(2)), "Cayley-Hamilton")
    check(B(T2, a, b) == p_mul(tr, B(T, a, b)), "B_{T^2} = tr(T) B_T")
    # leading parts at q (prose (Z3)):
    #   [Psi_1] = B(a, b), [Psi_2] = B(b, T b), [Psi_3] = B(a, T a), [Psi_4] = B_{T^2}(a, b)
    # written in the basis (a, b): coefficients det(a,b) * (1, t12', t21', tr)
    Ta, Tb = mat_vec(T, a), mat_vec(T, b)
    lead1 = p_add(p_mul(iota(Ta), iota(b)), p_mul(iota(a), iota(Tb)))
    lead2 = p_add(p_mul(iota(Tb), iota(Tb)), p_mul(iota(mat_vec(T, Tb)), iota(b)))
    lead3 = p_add(p_mul(iota(Ta), iota(Ta)), p_mul(iota(mat_vec(T, Ta)), iota(a)))
    lead4 = p_add(p_mul(iota(mat_vec(T2, b)), iota(a)), p_mul(iota(mat_vec(T2, a)), iota(b)))
    check(lead1 == p_mul(det(a, b), B0), "[Psi_1] = det(a,b) B_0")
    check(lead2 == p_mul(det(b, Tb), B0), "[Psi_2] = det(b,Tb) B_0")
    check(lead3 == p_mul(det(a, Ta), B0), "[Psi_3] = det(a,Ta) B_0")
    check(lead4 == p_mul(tr, p_mul(det(a, b), B0)), "[Psi_4] = tr(T) det(a,b) B_0")
    # Q(v1 + c v2) has leading part B(a + g b, T(a + g b)) with g = sqrt(c);
    # it vanishes iff a + g b is an eigenvector of T: det(x, Tx) = 0
    gam = v("gam")
    x = [p_add(a[0], p_mul(gam, b[0])), p_add(a[1], p_mul(gam, b[1]))]
    Tx = mat_vec(T, x)
    leadQ = p_add(p_mul(iota(Tx), iota(Tx)), p_mul(iota(mat_vec(T, Tx)), iota(x)))
    check(leadQ == p_mul(det(x, Tx), B0), "[Q(v1 + c v2)] = det(x, T x) B_0")
    # in the basis a = e1, b = e2: det(x, Tx) = t12 g^2 + (t11 + t22) g + t21
    xe = [ONE, gam]
    eig = det(xe, mat_vec(T, xe))
    check(eig == p_add(p_mul(v("t12"), p_mul(gam, gam)), p_mul(tr, gam), v("t21")),
          "eigenvector equation t12 g^2 + tr g + t21")
    # (cT + d) has B_{cT+d} = c B_T
    c_, d_ = v("x1"), v("y1")
    O = [[p_add(p_mul(c_, T[0][0]), d_), p_mul(c_, T[0][1])],
         [p_mul(c_, T[1][0]), p_add(p_mul(c_, T[1][1]), d_)]]
    check(B(O, a, b) == p_mul(c_, B(T, a, b)), "B_{cT+d} = c B_T")
    print("  identities checked: 11, violations: %d" % len(FAIL))


# ------------------------------------------------------------------------------------------
# GF(2^8) arithmetic and polynomials in (Z, X, Y)
# ------------------------------------------------------------------------------------------

EXP = [0] * 512
LOG = [0] * 256
_x = 1
for _i in range(255):
    EXP[_i] = _x
    LOG[_x] = _i
    _x <<= 1
    if _x & 0x100:
        _x ^= 0x11D
for _i in range(255, 512):
    EXP[_i] = EXP[_i - 255]


def gmul(a, b):
    if a == 0 or b == 0:
        return 0
    return EXP[LOG[a] + LOG[b]]


def ginv(a):
    return EXP[255 - LOG[a]]


def gsqrt(a):
    r = a
    for _ in range(7):
        r = gmul(r, r)
    return r


def padd(*ps):
    out = {}
    for p in ps:
        for k, c in p.items():
            out[k] = out.get(k, 0) ^ c
            if out[k] == 0:
                del out[k]
    return out


def pscal(c, p):
    return {k: gmul(c, x) for k, x in p.items() if gmul(c, x)}


def pmul(p, q):
    out = {}
    for ka, a in p.items():
        for kb, b in q.items():
            k = (ka[0] + kb[0], ka[1] + kb[1], ka[2] + kb[2])
            out[k] = out.get(k, 0) ^ gmul(a, b)
            if out[k] == 0:
                del out[k]
    return out


def lin(l):
    out = {}
    for i, c in enumerate(l):
        if c:
            e = [0, 0, 0]
            e[i] = 1
            out[tuple(e)] = c
    return out


def peval(p, pt):
    s = 0
    for (a, b, c), x in p.items():
        t = x
        for base, e in ((pt[0], a), (pt[1], b), (pt[2], c)):
            for _ in range(e):
                t = gmul(t, base)
        s ^= t
    return s


def rnd_nz(rnd):
    return rnd.randrange(1, 256)


def mat_poly_vec(E):
    """E P as a vector of linear forms, P = (Z, X, Y)"""
    return [lin(E[i]) for i in range(3)]


def cubic(E, Q):
    EP = mat_poly_vec(E)
    return padd(*[pmul(EP[i], Q[i]) for i in range(3)])


def quadric(c, Q):
    return padd(*[pscal(c[i], Q[i]) for i in range(3)])


def Qstar(Es):
    P = [lin((1, 0, 0)), lin((0, 1, 0)), lin((0, 0, 1))]
    EP = mat_poly_vec(Es)
    return [padd(pmul(P[1], EP[2]), pmul(P[2], EP[1])),
            padd(pmul(P[2], EP[0]), pmul(P[0], EP[2])),
            padd(pmul(P[0], EP[1]), pmul(P[1], EP[0]))]


NF_DIAG, NF_J2, NF_J3 = "diag", "jordan2+1", "jordan3"


def normal_form(nf, rnd):
    if nf == NF_DIAG:
        lam = rnd.randrange(2, 256)
        return [[0, 0, 0], [0, 1, 0], [0, 0, lam]], 1
    if nf == NF_J2:
        return [[0, 1, 0], [0, 0, 0], [0, 0, 1]], 2    # E*P = (X, 0, Y), q = J = [1:0:0]
    return [[0, 1, 0], [0, 0, 1], [0, 0, 0]], 3        # E*P = (X, Y, 0), q = J = [1:0:0]


def local_at_q(p, nf):
    """local expansion at q = [1:0:0] (Z = 1): dict (i, j) -> coef in (x, y) or (x, T),
    and weights"""
    out = {}
    for (a, b, c), x in p.items():
        out[(b, c)] = out.get((b, c), 0) ^ x
        if out[(b, c)] == 0:
            del out[(b, c)]
    if nf != NF_J3:
        return out, (1, 1) if nf == NF_DIAG else (1, 2)
    # Y = T + X^2 at Z = 1
    res = {}
    for (b, c), x in out.items():
        # (T + X^2)^c = sum binom(c, i) T^i X^{2(c-i)}, binom mod 2
        for i in range(c + 1):
            if math.comb(c, i) % 2:
                k = (b + 2 * (c - i), i)
                res[k] = res.get(k, 0) ^ x
                if res[k] == 0:
                    del res[k]
    return res, (1, 3)


def worder(p, nf):
    L, w = local_at_q(p, nf)
    return min((w[0] * i + w[1] * j for (i, j) in L), default=99)


def wlead(p, nf, o):
    L, w = local_at_q(p, nf)
    return {k: x for k, x in L.items() if w[0] * k[0] + w[1] * k[1] == o}


def lpadd(*ps):
    out = {}
    for p in ps:
        for k, c in p.items():
            out[k] = out.get(k, 0) ^ c
            if out[k] == 0:
                del out[k]
    return out


def lpmul(p, q):
    out = {}
    for ka, a in p.items():
        for kb, b in q.items():
            k = (ka[0] + kb[0], ka[1] + kb[1])
            out[k] = out.get(k, 0) ^ gmul(a, b)
            if out[k] == 0:
                del out[k]
    return out


def lpscal(c, p):
    return {k: gmul(c, x) for k, x in p.items() if gmul(c, x)}


# ------------------------------------------------------------------------------------------
# Part B: leading parts of Psi_1 .. Psi_4 at q
# ------------------------------------------------------------------------------------------

def t_apply(T, x):
    return (gmul(T[0][0], x[0]) ^ gmul(T[0][1], x[1]), gmul(T[1][0], x[0]) ^ gmul(T[1][1], x[1]))


def gdet(x, y):
    return gmul(x[0], y[1]) ^ gmul(x[1], y[0])


def lift(r0, x):
    return (r0, x[0], x[1])


def rnd_E_with_col0(rnd, col0):
    E = [[rnd.randrange(256) for _ in range(3)] for _ in range(3)]
    for i in range(3):
        E[i][0] = col0[i]
    return E


def model_q(nf, rnd, scalar=False):
    Es, bq = normal_form(nf, rnd)
    Q = Qstar(Es)
    # linear forms: l0(q) = 1, l1, l2 arbitrary (their zeros at p* do not matter at q)
    l = [[1, rnd.randrange(256), rnd.randrange(256)],
         [rnd.randrange(256) for _ in range(3)], [rnd.randrange(256) for _ in range(3)]]
    s = [gsqrt(li[0]) for li in l]              # q = (1, 0, 0): l_k(q) = l_k[0]
    while True:
        a = (rnd.randrange(256), rnd.randrange(256))
        b = (rnd.randrange(256), rnd.randrange(256))
        if gdet(a, b):
            break
    if scalar:
        th = rnd_nz(rnd)
        T = [[th, 0], [0, th]]
    else:
        T = [[rnd.randrange(256) for _ in range(2)] for _ in range(2)]
    Ta, Tb = t_apply(T, a), t_apply(T, b)
    TTa, TTb = t_apply(T, Ta), t_apply(T, Tb)
    C1 = [cubic(rnd_E_with_col0(rnd, lift(rnd.randrange(256), (gmul(s[k], a[0]), gmul(s[k], a[1])))), Q)
          for k in range(3)]
    C2 = [cubic(rnd_E_with_col0(rnd, lift(rnd.randrange(256), (gmul(s[k], b[0]), gmul(s[k], b[1])))), Q)
          for k in range(3)]

    def quad_family(target, ks):
        """coefficient vectors c_k (k in ks) with sum s_k c_k = target mod q"""
        cs = {}
        free = ks[:-1]
        last = ks[-1]
        acc = list(target)
        for k in free:
            c = (rnd.randrange(256), rnd.randrange(256), rnd.randrange(256))
            cs[k] = c
            acc[0] ^= gmul(s[k], c[1])
            acc[1] ^= gmul(s[k], c[2])
        inv = ginv(s[last])
        cs[last] = (rnd.randrange(256), gmul(inv, acc[0]), gmul(inv, acc[1]))
        return {k: quadric(c, Q) for k, c in cs.items()}

    if s[2] == 0 or s[1] == 0:
        return None
    U = quad_family(Ta, [1, 2, 0])
    R = quad_family(Tb, [1, 2])
    W = quad_family(TTb, [1, 2])
    V = quad_family(TTa, [1, 2, 0])
    L = [lin(li) for li in l]
    psi1 = padd(*[pmul(U[k], C2[k]) for k in range(3)], *[pmul(R[k], C1[k]) for k in (1, 2)])
    psi2 = padd(*[pmul(L[k], pmul(R[k], R[k])) for k in (1, 2)],
                *[pmul(W[k], C2[k]) for k in (1, 2)])
    psi3 = padd(*[pmul(L[k], pmul(U[k], U[k])) for k in range(3)],
                *[pmul(V[k], C1[k]) for k in range(3)])
    psi4 = padd(*[pmul(W[k], C1[k]) for k in (1, 2)], *[pmul(V[k], C2[k]) for k in range(3)])
    # B_0 from iota(e1), iota(e2)
    f = wlead(Q[1], nf, bq)
    g = wlead(Q[2], nf, bq)
    B0 = lpadd(lpscal(T[0][1], lpmul(f, f)), lpscal(T[0][0] ^ T[1][1], lpmul(f, g)),
               lpscal(T[1][0], lpmul(g, g)))
    D = gdet(a, b)
    coef = [D, gdet(b, Tb), gdet(a, Ta), gmul(T[0][0] ^ T[1][1], D)]
    return dict(bq=bq, psis=[psi1, psi2, psi3, psi4], B0=B0, coef=coef, scalar=scalar)


def part_B(trials=30):
    print("Part B: leading parts of Psi_1..Psi_4 at q (random linear model, control)")
    rnd = random.Random(20261205)
    for nf in (NF_DIAG, NF_J2, NF_J3):
        for scalar in (False, True):
            n = ok_lead = ok_plus = 0
            exact = 0
            while n < trials:
                m = model_q(nf, rnd, scalar)
                if m is None:
                    continue
                n += 1
                bq = m["bq"]
                good = True
                for P, c in zip(m["psis"], m["coef"]):
                    o = worder(P, nf)
                    check(o >= 2 * bq, "%s ord_q Psi >= 2b" % nf)
                    lead = wlead(P, nf, 2 * bq)
                    if lead != lpscal(c, m["B0"]):
                        good = False
                ok_lead += good
                check(good, "%s leading parts = coef * B_0" % nf)
                # V_+ elements: coef_1 Psi_i + coef_i Psi_1 (i = 2, 3, 4)
                P1, c1 = m["psis"][0], m["coef"][0]
                allp = True
                for P, c in zip(m["psis"][1:], m["coef"][1:]):
                    comb = padd(pscal(c, P1), pscal(c1, P))
                    if comb and worder(comb, nf) < 2 * bq + 1:
                        allp = False
                    if comb and worder(comb, nf) == 2 * bq + 1:
                        exact += 1
                if scalar:
                    for P in m["psis"]:
                        if P and worder(P, nf) < 2 * bq + 1:
                            allp = False
                ok_plus += allp
                check(allp, "%s V_+ order >= 2b+1" % nf)
            print("  %-10s T' %-9s: %d instances, leading parts as in (Z3): %d, "
                  "V_+ order >= 2b+1: %d (exactly 2b+1 in %d of %d combinations)"
                  % (nf, "scalar" if scalar else "nonscalar", n, ok_lead, ok_plus, exact, 3 * n))


# ------------------------------------------------------------------------------------------
# Part C: interpolation on an invariant line L through q and p* (diag, L = q q2)
# ------------------------------------------------------------------------------------------

def part_C(trials=40):
    print("Part C: points on L = q q2 (diag, collinear) solving the S relations (control)")
    rnd = random.Random(4242)
    stats = {"v2, n_L b != 0": [], "v1, n_L a != 0": [], "v2, n_L b = 0 (L | C^(2))": []}
    for t in range(trials):
        lam = rnd.randrange(2, 256)
        Es = [[0, 0, 0], [0, 1, 0], [0, 0, lam]]
        Q = Qstar(Es)
        p = rnd_nz(rnd)
        pstar = (1, p, 0)                 # on L: third coordinate 0; q = (1,0,0), q2 = (0,1,0)
        # l0 with l0(q) = 1 and l0(p*) != 0; l1, l2 independent, both vanishing at p*
        while True:
            l0 = [1, rnd.randrange(256), rnd.randrange(256)]
            if peval(lin(l0), pstar):
                break
        r1 = rnd_nz(rnd)
        l1 = [gmul(p, r1), r1, rnd.randrange(256)]   # l1(p*) = p r1 + p r1 = 0, l1(q) != 0
        l2 = [0, 0, rnd_nz(rnd)]                      # l2(p*) = 0
        l = [l0, l1, l2]
        s = [gsqrt(li[0]) for li in l]
        if s[1] == 0:
            continue
        def triple(vec, vanish_ks, nonzero0):
            out = []
            for k in range(3):
                col0 = (rnd.randrange(256), gmul(s[k], vec[0]), gmul(s[k], vec[1]))
                E = rnd_E_with_col0(rnd, col0)
                if k in vanish_ks:
                    # (E p*)_2 = E[2][0] + p E[2][1] = 0 makes C(p*) = 0 (Q*(p*) ~ e2)
                    E[2][1] = gmul(E[2][0], ginv(p))
                else:
                    if nonzero0:
                        while (E[2][0] ^ gmul(p, E[2][1])) == 0:
                            E[2][1] = rnd.randrange(256)
                out.append(cubic(E, Q))
            return out

        def solutions(C):
            sols = []
            for x in range(256):
                P = (1, x, 0)
                if x == 0 or x == p:
                    continue          # q and p*
                l0v = peval(lin(l0), P)
                if l0v == 0:
                    continue
                c0 = peval(C[0], P)
                good = True
                for k in (1, 2):
                    ck = peval(C[k], P)
                    if gmul(l0v, gmul(ck, ck)) != gmul(peval(lin(l[k]), P), gmul(c0, c0)):
                        good = False
                        break
                if good:
                    sols.append(x)
            return sols

        b = (rnd.randrange(256), rnd_nz(rnd))     # n_L b = b_2 != 0
        a = (rnd.randrange(256), rnd_nz(rnd))
        stats["v2, n_L b != 0"].append(len(solutions(triple(b, (0, 1, 2), False))))
        stats["v1, n_L a != 0"].append(len(solutions(triple(a, (1, 2), True))))
        b0 = (rnd_nz(rnd), 0)                     # n_L b = 0
        C = triple(b0, (0, 1, 2), False)
        divisible = all(peval(Ck, (1, x, 0)) == 0 for Ck in C for x in range(256))
        stats["v2, n_L b = 0 (L | C^(2))"].append(1 if divisible else 0)
    for key, vals in stats.items():
        print("  %-28s instances %d, values %s" % (key, len(vals), sorted(set(vals))))
    check(max(stats["v2, n_L b != 0"]) == 0, "v2 triple: no further point on L")
    check(max(stats["v1, n_L a != 0"]) <= 1, "v1 triple: at most one further point on L")
    check(min(stats["v2, n_L b = 0 (L | C^(2))"]) == 1, "n_L b = 0 forces L | C^(2)_k")


# ------------------------------------------------------------------------------------------
# Part D: counting at d = 0
# ------------------------------------------------------------------------------------------

def inter(a, b, r, h4=False):
    """lower bound for the local intersection number; r = 1 ordinary, r = 2, 3 weighted"""
    ab = a * b + (1 if h4 else 0)
    return -(-ab // r)


# positions: points (name, r), orders of M_q, Psi' (V_+ element), Psi_1, eigenpoints that may lie
# in P1, the line L with its (weighted) order at each point (None = not collinear), max k
POS = [
    ("diag, p* allgemein", [("q", 1), ("q2", 1), ("q3", 1), ("p*", 1)],
     (4, 2, 2, 1), (3, 2, 2, 1), (2, 2, 2, 1), ["q2", "q3"], None, 2),
    ("diag, Gegenseite", [("q", 1), ("q2", 1), ("q3", 1), ("p*", 1)],
     (4, 2, 2, 1), (3, 2, 2, 1), (2, 2, 2, 1), ["q2", "q3"], None, 2),
    ("diag, kollinear L = q q2", [("q", 1), ("q2", 1), ("q3", 1), ("p*", 1)],
     (4, 2, 2, 1), (3, 2, 2, 1), (2, 2, 2, 1), ["q2", "q3"], (1, 1, 0, 1), 2),
    ("j2+1, q = J, allgemein", [("J", 2), ("s", 1), ("p*", 1)],
     (6, 2, 1), (5, 2, 1), (4, 2, 1), ["s"], None, 1),
    ("j2+1, q = J, p* auf X", [("J", 2), ("s", 1), ("p*", 1)],
     (6, 2, 1), (5, 2, 1), (4, 2, 1), ["s"], (1, 1, 1), 1),
    ("j2+1, q = J, p* auf Y", [("J", 2), ("s", 1), ("p*", 1)],
     (6, 2, 1), (5, 2, 1), (4, 2, 1), ["s"], (2, 0, 1), 1),
    ("j2+1, q = s, allgemein", [("s", 1), ("J", 2), ("p*", 1)],
     (4, 4, 1), (3, 4, 1), (2, 4, 1), ["J"], None, 1),
    ("j2+1, q = s, Gegenseite Y", [("s", 1), ("J", 2), ("p*", 1)],
     (4, 4, 1), (3, 4, 1), (2, 4, 1), ["J"], None, 1),
    ("j2+1, q = s, p* auf X", [("s", 1), ("J", 2), ("p*", 1)],
     (4, 4, 1), (3, 4, 1), (2, 4, 1), ["J"], (1, 1, 1), 1),
    ("j3, allgemein", [("J", 3), ("p*", 1)], (8, 1), (7, 1), (6, 1), [], None, 0),
    ("j3, p* auf Y", [("J", 3), ("p*", 1)], (8, 1), (7, 1), (6, 1), [], (2, 1), 0),
]


def bound(pts, d1, o1, d2, o2, Lord, inP1, h4):
    """Bezout bound on S off L for the pair (o1, o2); Lord = None (no division) or orders of L;
    inP1 = eigenpoints in P1; h4 = apply the tangent rule at those of them that are off L"""
    if Lord is not None:
        d1, d2 = d1 - 1, d2 - 1
        o1 = tuple(x - y for x, y in zip(o1, Lord))
        o2 = tuple(x - y for x, y in zip(o2, Lord))
    tot = d1 * d2
    for i, (nm, r) in enumerate(pts):
        use = h4 and nm in inP1 and (Lord is None or Lord[i] == 0)
        tot -= inter(o1[i], o2[i], r, use)
    return tot


def worst_subsets(cands, k):
    return [list(c) for c in itertools.combinations(cands, k)]


def part_D():
    print("Part D: counting at d = 0, N2 = 2 (allowed bound 12 - k)")
    rows = []
    for (nm, pts, oM, oP, o1, cands, Lord, kmax) in POS:
        for k in range(kmax + 1):
            allowed = 12 - k
            res = {}
            for label, h4 in (("ohne H4", False), ("mit H4", True)):
                worst = None
                for sub in worst_subsets(cands, k):
                    bP = bound(pts, 6, oM, 5, oP, Lord, sub, h4)
                    if worst is None or bP > worst:
                        worst = bP
                res[label] = worst
            # b_L: 0 outside the sub-branch Sigma_L, at most 1 inside (prose section 3.1)
            if Lord is None:
                m0 = allowed - res["ohne H4"]
                m1 = allowed - res["mit H4"]
                line = "%-28s k=%d  M_q x Psi'   S-Schranke %2d / mit H4 %2d   Rand %+d / %+d" % (
                    nm, k, res["ohne H4"], res["mit H4"], m0, m1)
                rows.append((nm, k, m1, m1))
            else:
                m0 = allowed - (res["mit H4"] + 0)
                m1 = allowed - (res["mit H4"] + 1)
                line = ("%-28s k=%d  M_q/L x Psi'/L |S\\L| <= %2d (ohne H4 %2d)   "
                        "Rand b_L=0: %+d, b_L<=1: %+d" % (nm, k, res["mit H4"], res["ohne H4"],
                                                         m0, m1))
                rows.append((nm, k, m0, m1))
            print("  " + line)
    print("  kleinster Rand N2 = 2 (b_L <= 1, H4 abseits von L): %+d" % min(r[3] for r in rows))
    check(min(r[3] for r in rows) >= 1, "N2 = 2 margins >= 1")

    print("Part D2: Rueckfall im Zweig D (nur Psi_1, nichtskalares T'), nicht kollineare Lagen")
    for (nm, pts, oM, oP, o1, cands, Lord, kmax) in POS:
        if Lord is not None:
            continue
        out = []
        for k in range(kmax + 1):
            allowed = 12 - k
            w0 = max(bound(pts, 6, oM, 5, o1, None, sub, False) for sub in worst_subsets(cands, k))
            w1 = max(bound(pts, 6, oM, 5, o1, None, sub, True) for sub in worst_subsets(cands, k))
            out.append("k=%d: %d (%+d), mit H4 %d (%+d)" % (k, w0, allowed - w0, w1, allowed - w1))
        print("  %-28s M_q x Psi_1: %s" % (nm, "; ".join(out)))

    print("Part D3: N2 = 1, Paar aus zwei unabhaengigen Elementen von P_0 (allowed 14 - k)")
    N1 = [("diag", [("e1", 1), ("e2", 1), ("e3", 1), ("p*", 1)], (2, 2, 2, 1),
           ["e1", "e2", "e3"]),
          ("j2+1", [("J", 2), ("s", 1), ("p*", 1)], (4, 2, 1), ["J", "s"]),
          ("j3", [("J", 3), ("p*", 1)], (6, 1), ["J"])]
    for nm, pts, o, cands in N1:
        out = []
        for k in range(len(cands) + 1):
            allowed = 14 - k
            w0 = max(bound(pts, 5, o, 5, o, None, sub, False) for sub in worst_subsets(cands, k))
            w1 = max(bound(pts, 5, o, 5, o, None, sub, True) for sub in worst_subsets(cands, k))
            # only ordinary eigenpoints with H4 (as in H): J excluded
            w2 = max(bound(pts, 5, o, 5, o, None, [e for e in sub if e != "J"], True)
                     for sub in worst_subsets(cands, k))
            out.append("k=%d: %+d / H4 gew. %+d / H4 nur gewoehnlich %+d"
                       % (k, allowed - w0, allowed - w1, allowed - w2))
            check(allowed - w1 >= 2, "N2 = 1 margin with weighted H4")
        print("  %-5s %s" % (nm, "; ".join(out)))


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
