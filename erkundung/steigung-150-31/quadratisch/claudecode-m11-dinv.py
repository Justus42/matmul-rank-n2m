# Außerhalb der Stufen, ungeprüft, kein Status.
"""Checks for the derivation of dim D_inv >= 12 (m = 11, distribution (11,14)).

Run:  python3 -I -B claudecode-m11-dinv.py
Standard library only, fixed seeds, exact arithmetic over GF(p).

Notation as in claudecode-m11-dinv.md: T = {t in (F^12)^3 : t x A, t x B in V^3}
(pointwise cross products), H-space H = span{(-B_j x, A_j x) : x in U_max},
K = U_max^3 + n F^12 in (F^12)^3, rho : (T / U_max^3) (x) F^3 -> (F^12)^3 / K,
[t] (x) c -> c x t.  Derived in the report: dim D_inv = 3 u + rk rho, u = dim U_max.
Part A reuses the families of PR 484, part B targets positions with U^(i) larger
than U_max, part C searches random admissible data over GF(3), GF(5), GF(7).
"""
import itertools
import random
import sys
from collections import Counter

P = 2147483647


# ---------------------------------------------------------------- linear algebra
def inv(a):
    return pow(a, P - 2, P)


def rref(M):
    M = [r[:] for r in M]
    piv = []
    r = 0
    ncol = len(M[0]) if M else 0
    for c in range(ncol):
        k = next((i for i in range(r, len(M)) if M[i][c]), None)
        if k is None:
            continue
        M[r], M[k] = M[k], M[r]
        iv = inv(M[r][c])
        M[r] = [x * iv % P for x in M[r]]
        for i in range(len(M)):
            if i != r and M[i][c]:
                f = M[i][c]
                M[i] = [(x - f * y) % P for x, y in zip(M[i], M[r])]
        piv.append(c)
        r += 1
        if r == len(M):
            break
    return M[:r], piv


def rank(rows):
    return len(rref(rows)[0]) if rows else 0


def kernel(M, ncols):
    """Basis of {x : M x = 0}."""
    R, piv = rref(M) if M else ([], [])
    basis = []
    for f in (c for c in range(ncols) if c not in piv):
        x = [0] * ncols
        x[f] = 1
        for row, pc in zip(R, piv):
            x[pc] = (-row[f]) % P
        basis.append(x)
    return basis


def mat_inv(M):
    n = len(M)
    A = [M[i][:] + [int(i == j) for j in range(n)] for i in range(n)]
    R, piv = rref(A)
    if len(R) < n or piv[n - 1] != n - 1:
        return None
    return [row[n:] for row in R]


def det(M):
    M = [r[:] for r in M]
    n = len(M)
    d = 1
    for c in range(n):
        k = next((i for i in range(c, n) if M[i][c]), None)
        if k is None:
            return 0
        if k != c:
            M[c], M[k] = M[k], M[c]
            d = -d
        d = d * M[c][c] % P
        iv = inv(M[c][c])
        for i in range(c + 1, n):
            if M[i][c]:
                f = M[i][c] * iv % P
                M[i] = [(x - f * y) % P for x, y in zip(M[i], M[c])]
    return d % P


def coords(Vb, x):
    """Coordinates of x in the basis Vb (list of vectors), or None."""
    M = [[Vb[j][w] for j in range(len(Vb))] + [x[w]] for w in range(len(x))]
    R, piv = rref(M)
    if len(Vb) in piv:
        return None
    c = [0] * len(Vb)
    for row, pc in zip(R, piv):
        c[pc] = row[-1]
    return c


def cross(a, b):
    return [(a[1] * b[2] - a[2] * b[1]) % P, (a[2] * b[0] - a[0] * b[2]) % P,
            (a[0] * b[1] - a[1] * b[0]) % P]


# ---------------------------------------------------------------- polynomials
def pnorm(a):
    a = [x % P for x in a]
    while a and a[-1] == 0:
        a.pop()
    return a


def pmod(a, m):
    a = pnorm(a)
    m = pnorm(m)
    il = inv(m[-1])
    while len(a) >= len(m):
        f = a[-1] * il % P
        s = len(a) - len(m)
        for j, y in enumerate(m):
            a[s + j] = (a[s + j] - f * y) % P
        a = pnorm(a)
    return a


def pmulmod(a, b, m):
    r = [0] * (len(a) + len(b) - 1) if a and b else []
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            r[i + j] = (r[i + j] + x * y) % P
    return pmod(r, m)


def ppowmod(base, e, m):
    r = [1]
    b = pmod(base, m)
    while e:
        if e & 1:
            r = pmulmod(r, b, m)
        b = pmulmod(b, b, m)
        e >>= 1
    return r


def pgcd(a, b):
    a, b = pnorm(a), pnorm(b)
    while b:
        a, b = b, pmod(a, b)
    return a


def find_root(f, rng):
    """A root of f in GF(p), or None (Cantor-Zassenhaus on gcd(f, x^p - x))."""
    f = pnorm(f)
    if len(f) < 2:
        return None
    xp = ppowmod([0, 1], P, f)
    g = pgcd(f, pnorm([(xp[i] if i < len(xp) else 0) - (1 if i == 1 else 0)
                       for i in range(max(len(xp), 2))]))
    if len(g) < 2:
        return None
    while len(g) > 2:
        a = rng.randrange(P)
        h = ppowmod([a, 1], (P - 1) // 2, g)
        h = pnorm([(h[i] if i < len(h) else 0) - (1 if i == 0 else 0)
                   for i in range(max(len(h), 1))])
        h = pgcd(g, h)
        if 1 < len(h) < len(g):
            g = h
    return (-g[0]) * inv(g[1]) % P


# ---------------------------------------------------------------- point families
def gen_k2(rng):
    """k = 2: kappa, u arbitrary; dim K'U_H <= 6 automatically."""
    return ([[rng.randrange(P) for _ in range(2)] for _ in range(12)],
            [[rng.randrange(P) for _ in range(3)] for _ in range(12)])


def gen_k3_one(rng):
    """k = 3, one bilinear relation kappa^T M u = 0 at every site."""
    M = [[rng.randrange(P) for _ in range(3)] for _ in range(3)]
    kap, u = [], []
    for _ in range(12):
        x = [rng.randrange(P) for _ in range(3)]
        a = [sum(x[j] * M[j][l] for j in range(3)) % P for l in range(3)]
        kap.append(x)
        u.append(cross(a, [rng.randrange(P) for _ in range(3)]))
    return kap, u


def gen_k3_two(rng):
    """k = 3, two bilinear relations; u^w = (M1^T kappa) x (M2^T kappa)."""
    M1 = [[rng.randrange(P) for _ in range(3)] for _ in range(3)]
    M2 = [[rng.randrange(P) for _ in range(3)] for _ in range(3)]
    kap, u = [], []
    for _ in range(12):
        x = [rng.randrange(P) for _ in range(3)]
        a = [sum(x[j] * M1[j][l] for j in range(3)) % P for l in range(3)]
        b = [sum(x[j] * M2[j][l] for j in range(3)) % P for l in range(3)]
        kap.append(x)
        u.append(cross(a, b))
    return kap, u


def gen_k4(rng):
    """k = 4, four bilinear relations kappa^T M_j u = 0 (j = 1..4).
    For u on a random line, det[M_1 u .. M_4 u] is a quartic; a GF(p)-root
    gives u, and kappa spans the left kernel of [M_1 u .. M_4 u]."""
    Ms = [[[rng.randrange(P) for _ in range(3)] for _ in range(4)] for _ in range(4)]

    def N(uu):
        cols = [[sum(Mj[r][l] * uu[l] for l in range(3)) % P for r in range(4)] for Mj in Ms]
        return [[cols[j][r] for j in range(4)] for r in range(4)]

    kap, u = [], []
    guard = 0
    while len(kap) < 12:
        guard += 1
        if guard > 400:
            return None
        u0 = [rng.randrange(P) for _ in range(3)]
        u1 = [rng.randrange(P) for _ in range(3)]
        vals = [det(N([(u0[l] + s * u1[l]) % P for l in range(3)])) for s in range(5)]
        Vi = mat_inv([[pow(s, j, P) for j in range(5)] for s in range(5)])
        coef = [sum(Vi[j][s] * vals[s] for s in range(5)) % P for j in range(5)]
        s0 = find_root(coef, rng)
        if s0 is None:
            continue
        uu = [(u0[l] + s0 * u1[l]) % P for l in range(3)]
        Nm = N(uu)
        ker = kernel([[Nm[r][c] for r in range(4)] for c in range(4)], 4)  # N^T x = 0
        if len(ker) != 1:
            continue
        kap.append(ker[0])
        u.append(uu)
    return kap, u


def gen_curve(rng, d, e, k):
    """Rational curve model with random site weights: kappa^w = mu_w * (values of a
    random k-dim subspace of polynomials of degree <= d at t_w), u^w = lambda_w *
    (values of a random 3-dim subspace of degree <= e).  K'U_H lies in the weighted
    polynomials of degree <= d + e, of dimension d + e + 1 <= 8."""
    ts = rng.sample(range(1, P), 12)
    Ck = [[rng.randrange(P) for _ in range(d + 1)] for _ in range(k)]
    Cu = [[rng.randrange(P) for _ in range(e + 1)] for _ in range(3)]
    kap, u = [], []
    for t in ts:
        mu, la = rng.randrange(1, P), rng.randrange(1, P)
        pk = [pow(t, j, P) for j in range(d + 1)]
        pu = [pow(t, j, P) for j in range(e + 1)]
        kap.append([mu * sum(c * x for c, x in zip(row, pk)) % P for row in Ck])
        u.append([la * sum(c * x for c, x in zip(row, pu)) % P for row in Cu])
    return kap, u


def gen_groups(rng, k, groups):
    """Sites in groups with a common direction kappa_g (up to site weights) and
    u^w in a fixed r_g-dimensional subspace; dim K'U_H <= sum r_g."""
    kap, u = [], []
    for size, r in groups:
        kg = [rng.randrange(P) for _ in range(k)]
        S = [[rng.randrange(P) for _ in range(3)] for _ in range(r)]
        for _ in range(size):
            mu = rng.randrange(1, P)
            c = [rng.randrange(P) for _ in range(r)]
            kap.append([mu * x % P for x in kg])
            u.append([sum(c[a] * S[a][l] for a in range(r)) % P for l in range(3)])
    return kap, u


def build(kap, u, rng):
    """From points (kappa^w, u^w): A, B, U_H basis, V basis, dim W."""
    k = len(kap[0])
    while True:
        G = [[rng.randrange(P) for _ in range(k)] for _ in range(6)]
        if rank(G) == k:
            break
    AB = [[sum(G[r][j] * kap[w][j] for j in range(k)) % P for w in range(12)] for r in range(6)]
    A, B = AB[:3], AB[3:]
    U = [[u[w][l] for w in range(12)] for l in range(3)]
    W = [[kap[w][j] * u[w][l] % P for w in range(12)] for j in range(k) for l in range(3)]
    Wb, _ = rref(W)
    if len(Wb) > 8:
        return None
    Vb = [r[:] for r in Wb]
    while rank(Vb) < 8:
        Vb.append([rng.randrange(P) for _ in range(12)])
    Vb, _ = rref(Vb)
    return A, B, U, Vb, len(Wb)


# ---------------------------------------------------------------- checks and measurement
def normals(A, B):
    return [[(A[1][w] * B[2][w] - A[2][w] * B[1][w]) % P for w in range(12)],
            [(A[2][w] * B[0][w] - A[0][w] * B[2][w]) % P for w in range(12)],
            [(A[0][w] * B[1][w] - A[1][w] * B[0][w]) % P for w in range(12)]]


def pair_matrix(A, B, Vb):
    L = [[0] * 24 for _ in range(24)]
    for i in range(3):
        for c in range(8):
            for w in range(12):
                L[w][8 * i + c] = A[i][w] * Vb[c][w] % P
                L[12 + w][8 * i + c] = B[i][w] * Vb[c][w] % P
    return L


def u_max(A, B, Vb, skip=None):
    """Basis of {x in F^12 : A_j x, B_j x in V for all j != skip}."""
    C = kernel(Vb, 12)
    mults = [A[j] for j in range(3) if j != skip] + [B[j] for j in range(3) if j != skip]
    rows = [[c[w] * m[w] % P for w in range(12)] for m in mults for c in C]
    return kernel(rows, 12)


def check(A, B, U, Vb):
    """The hypotheses of (A9.10), each tested explicitly.  Returns (ok, reason, Linv)."""
    n = normals(A, B)
    if any(all(n[i][w] == 0 for i in range(3)) for w in range(12)):
        return False, 'Paar abhaengig', None
    if rank(Vb) != 8:
        return False, 'dim V != 8', None
    if rank(U) != 3:
        return False, 'dim U_H != 3', None
    for l in range(3):
        for m in A + B:
            if coords(Vb, [m[w] * U[l][w] % P for w in range(12)]) is None:
                return False, 'A_i U_H, B_i U_H nicht in V', None
    if rank([[n[i][w] * U[l][w] % P for w in range(12)] for i in range(3) for l in range(3)]) != 9:
        return False, 'n_i u_l abhaengig', None
    Li = mat_inv(pair_matrix(A, B, Vb))
    if Li is None:
        return False, 'L nicht bijektiv', None
    return True, 'zulaessig', Li




# ---------------------------------------------------------------- new: the space T and the map rho
def set_field(p):
    global P
    P = p


def cross_vec(t, X):
    """Pointwise cross product of t = (t_0,t_1,t_2) and X = (X_0,X_1,X_2), vectors in F^12."""
    return [[(t[1][w] * X[2][w] - t[2][w] * X[1][w]) % P for w in range(12)],
            [(t[2][w] * X[0][w] - t[0][w] * X[2][w]) % P for w in range(12)],
            [(t[0][w] * X[1][w] - t[1][w] * X[0][w]) % P for w in range(12)]]


def split36(v):
    return [v[0:12], v[12:24], v[24:36]]


def space_T(A, B, Vb):
    """Basis of T = {t in (F^12)^3 : t x A in V^3 and t x B in V^3}, vectors of length 36."""
    C = kernel(Vb, 12)                 # basis of V^perp
    rows = []
    for X in (A, B):
        # (t x X)_0 = t_1 X_2 - t_2 X_1, (t x X)_1 = t_2 X_0 - t_0 X_2, (t x X)_2 = t_0 X_1 - t_1 X_0
        pat = [((1, 2, 1), (2, 1, -1)), ((2, 0, 1), (0, 2, -1)), ((0, 1, 1), (1, 0, -1))]
        for comp in pat:
            for z in C:
                row = [0] * 36
                for (ti, xi, sg) in comp:
                    for w in range(12):
                        row[12 * ti + w] = (row[12 * ti + w] + sg * z[w] * X[xi][w]) % P
                rows.append(row)
    return kernel(rows, 36)


def ndot(n, t3):
    return [(n[0][w] * t3[0][w] + n[1][w] * t3[1][w] + n[2][w] * t3[2][w]) % P for w in range(12)]


def ecross(i, t3):
    """e_i x t for t = (t_0,t_1,t_2)."""
    z = [0] * 12
    neg = lambda v: [(-x) % P for x in v]
    if i == 0:
        return [z, neg(t3[2]), t3[1]]
    if i == 1:
        return [t3[2], z, neg(t3[0])]
    return [neg(t3[1]), t3[0], z]


def ccross(c, t3):
    out = [[0] * 12 for _ in range(3)]
    for i in range(3):
        if c[i]:
            e = ecross(i, t3)
            for j in range(3):
                out[j] = [(x + c[i] * y) % P for x, y in zip(out[j], e[j])]
    return out


def flat(t3):
    return t3[0] + t3[1] + t3[2]


def analyse(A, B, U, Vb, Li, rng):
    """All quantities of the report for one admissible instance."""
    n = normals(A, B)
    res = {}
    # kappa criterion: the twelve products n_j zeta_k (zeta_k basis of V^perp)
    C = kernel(Vb, 12)
    res['kappa'] = rank([[n[j][w] * z[w] % P for w in range(12)] for j in range(3) for z in C])
    # D_inv from L^{-1}
    inv_pairs = [[Li[8 * i + c][t] for c in range(8)] + [Li[8 * i + c][12 + t] for c in range(8)]
                 for t in range(12) for i in range(3)]
    Dinv_rows, _ = rref(inv_pairs)
    d = len(Dinv_rows)
    res['d'] = d
    # T, n-dot bijective, rows of t x H span D_inv
    Tb = space_T(A, B, Vb)
    res['dimT'] = len(Tb)
    res['ndot'] = rank([ndot(n, split36(t)) for t in Tb])
    rows_T = []
    for t in Tb:
        t3 = split36(t)
        gB = cross_vec(t3, B)
        hA = cross_vec(t3, A)
        for i in range(3):
            a = coords(Vb, [(-x) % P for x in gB[i]])
            b = coords(Vb, hA[i])
            rows_T.append(a + b)
    res['rowsT_eq_Dinv'] = (rank(rows_T) == d and rank(rows_T + Dinv_rows) == d)
    # images of Theta_i (rows with index i), pairwise sums, H(i,U) cap im Theta_i
    im = [rows_T[i::3] for i in range(3)]
    res['rkTheta'] = tuple(rank(im[i]) for i in range(3))
    res['pairs'] = tuple(rank(im[i] + im[j]) for i, j in ((0, 1), (0, 2), (1, 2)))
    # U_max, H-space
    Um = u_max(A, B, Vb)
    u = len(Um)
    res['u'] = u
    Hs = []
    for x in Um:
        for j in range(3):
            Hs.append(coords(Vb, [(-B[j][w] * x[w]) % P for w in range(12)]) +
                      coords(Vb, [A[j][w] * x[w] % P for w in range(12)]))
    res['dimH'] = rank(Hs)
    Hi = [Hs[j::3] for j in range(3)]
    res['HcapTheta'] = tuple(rank(Hi[i]) + rank(im[i]) - rank(Hi[i] + im[i]) for i in range(3))
    res['HinPair'] = all(rank(im[i] + im[j] + Hi[k]) == rank(im[i] + im[j]) and
                         rank(im[i] + Hi[k]) == rank(im[i])
                         for i, j, k in ((0, 1, 2), (0, 2, 1), (1, 2, 0)))
    res['H_in_D'] = (rank(Hs + Dinv_rows) == d)
    res['D_eq_H'] = (res['dimH'] == d and res['H_in_D'])
    # K = U^3 + n F^12 in (F^12)^3, and rho
    U3 = []
    for x in Um:
        for j in range(3):
            v = [[0] * 12 for _ in range(3)]
            v[j] = x[:]
            U3.append(flat(v))
    nF = []
    for w in range(12):
        nF.append(flat([[n[j][ww] if ww == w else 0 for ww in range(12)] for j in range(3)]))
    K = U3 + nF
    rK = rank(K)
    res['dimK'] = rK
    img = [flat(ecross(i, split36(t))) for t in Tb for i in range(3)]
    rho = rank(K + img) - rK
    res['rho'] = rho
    res['formula'] = (d == 3 * u + rho)
    # per-direction injectivity (L_c) for c = e_0, e_1, e_2 and one random c
    target = 12 - 3 * u
    lc = []
    cs = [[1, 0, 0], [0, 1, 0], [0, 0, 1], [rng.randrange(P) for _ in range(3)]]
    for c in cs:
        im = [flat(ccross(c, split36(t))) for t in Tb]
        lc.append(rank(K + im) - rK)
    res['Lc'] = tuple(x == target for x in lc)
    # single-t criterion: e_0 x t, e_1 x t, e_2 x t independent modulo K.
    # Small fields: all GF(p)-rational classes of T / U^3; large fields: random t.
    comp, base = [], U3[:]
    for t in Tb:
        if rank(base + [t]) > len(base):
            base.append(t)
            comp.append(t)
    if P <= 7:
        cands = [cf for cf in itertools.product(range(P), repeat=len(comp)) if any(cf)]
    else:
        cands = [[rng.randrange(P) for _ in comp] for _ in range(4)]
    best = 0
    for coef in cands:
        t = [sum(cf * tb[k] for cf, tb in zip(coef, comp)) % P for k in range(36)]
        best = max(best, rank(K + [flat(ecross(i, split36(t))) for i in range(3)]) - rK)
        if best == 3:
            break
    res['single_t'] = best
    res['zeros'] = sum(1 for j in range(3) for w in range(12) if n[j][w] == 0)
    res['Ui'] = tuple(len(u_max(A, B, Vb, skip=i)) for i in range(3))
    res['nozero'] = tuple(all(n[i][w] for w in range(12)) for i in range(3))
    return res


# ---------------------------------------------------------------- targeted special positions
def gen_pi(rng, degs, e=2, full=7):
    """Curve model with prescribed degrees of A_0,A_1,A_2,B_0,B_1,B_2, U = weighted P_e,
    V = weighted P_full.  Low degrees of A_1,A_2,B_1,B_2 make U^(0) larger than U_max."""
    ts = rng.sample(range(1, P), 12)
    mu = [rng.randrange(1, P) for _ in ts]
    la = [rng.randrange(1, P) for _ in ts]

    def ev(c, t):
        return sum(x * pow(t, j, P) for j, x in enumerate(c)) % P
    polys = [[rng.randrange(P) for _ in range(dg + 1)] for dg in degs]
    AB = [[mu[w] * ev(c, t) % P for w, t in enumerate(ts)] for c in polys]
    Cu = [[rng.randrange(P) for _ in range(e + 1)] for _ in range(3)]
    U = [[la[w] * ev(c, t) % P for w, t in enumerate(ts)] for c in Cu]
    Vb, _ = rref([[mu[w] * la[w] * pow(t, j, P) % P for w, t in enumerate(ts)] for j in range(full + 1)])
    return AB[:3], AB[3:], U, Vb


def proj_points(k):
    pts = []
    for v in itertools.product(range(P), repeat=k):
        nz = [x for x in v if x]
        if nz and nz[0] == 1:
            pts.append(list(v))
    return pts


def gen_section(rng, k, PK):
    """Small field: L = span of 4..8 random Segre points (sometimes plus random vectors),
    all GF(p)-rational Segre points of L are enumerated, twelve of them with random weights."""
    m = rng.randint(4, 8)
    gens = []
    for _ in range(m):
        a = [rng.randrange(P) for _ in range(k)]
        b = [rng.randrange(P) for _ in range(3)]
        gens.append([a[j] * b[l] % P for j in range(k) for l in range(3)])
    while rank(gens) < 8 and rng.random() < 0.3:
        gens.append([rng.randrange(P) for _ in range(3 * k)])
    R, _ = rref(gens)
    if len(R) > 8:
        return None
    ann = kernel(R, 3 * k)
    pts = []
    for kap in PK[k]:
        M = [[sum(f[3 * j + l] * kap[j] for j in range(k)) % P for l in range(3)] for f in ann]
        ker = kernel(M, 3) if M else [[1, 0, 0], [0, 1, 0], [0, 0, 1]]
        if not ker:
            continue
        for cs in itertools.product(range(P), repeat=len(ker)):
            if any(cs):
                pts.append((kap, [sum(c * kv[l] for c, kv in zip(cs, ker)) % P for l in range(3)]))
    if not pts:
        return None
    sel = rng.sample(range(len(pts)), 12) if len(pts) >= 12 else [rng.randrange(len(pts)) for _ in range(12)]
    kap, u = [], []
    for s in sel:
        a, b = pts[s]
        mu, la = rng.randrange(1, P), rng.randrange(1, P)
        kap.append([mu * x % P for x in a])
        u.append([la * x % P for x in b])
    return kap, u


# ---------------------------------------------------------------- driver
def record(stats, res):
    key = (res['u'], res['d'], res['rho'])
    stats['dist'][key] += 1
    flags = stats['flags']
    flags['kappa=12' if res['kappa'] == 12 else 'kappa<12'] += 1
    flags['dim T=12, n.t bijektiv' if (res['dimT'] == 12 and res['ndot'] == 12) else 'T FEHLER'] += 1
    flags['Zeilen von T = D_inv' if res['rowsT_eq_Dinv'] else 'Zeilen FEHLER'] += 1
    flags['dim H = 3u' if res['dimH'] == 3 * res['u'] else 'dim H FEHLER'] += 1
    flags['H in D_inv' if res['H_in_D'] else 'H FEHLER'] += 1
    flags['dim K = 3u+12' if res['dimK'] == 3 * res['u'] + 12 else 'K FEHLER'] += 1
    flags['d = 3u + rk rho' if res['formula'] else 'Formel FEHLER'] += 1
    flags['H(k,U) in im Theta_i fuer i != k' if res['HinPair'] else 'H(k,U) FEHLER'] += 1
    for i in range(3):
        if res['nozero'][i]:
            flags['rk Theta_i = 12 - dim U^(i) (n_i ohne Null)' if res['rkTheta'][i] == 12 - res['Ui'][i]
                  else 'rk Theta FEHLER'] += 1
    stats['pairs'][(res['u'], res['pairs'], res['HcapTheta'])] += 1
    if res['u'] == 4:
        flags['u=4: D_inv = H' if res['D_eq_H'] else 'u=4: D_inv != H'] += 1
    if res['u'] == 3:
        stats['lc'][res['Lc']] += 1
        stats['single'][res['single_t']] += 1
        stats['ui'][res['Ui']] += 1
        stats['lowrho'][(res['rho'], res['Ui'], res['zeros'])] += 1
    if res['d'] <= 11:
        stats['small'] += 1


def new_stats():
    return {'dist': Counter(), 'flags': Counter(), 'lc': Counter(), 'single': Counter(),
            'ui': Counter(), 'lowrho': Counter(), 'pairs': Counter(), 'reasons': Counter(), 'small': 0}


def report(name, st):
    print()
    print(name)
    print('  Versuche:', dict(st['reasons']))
    for key in sorted(st['dist']):
        print('  dim U_max=%d dim D_inv=%d rk rho=%d : %d' % (key + (st['dist'][key],)))
    print('  Kontrollen:', dict(st['flags']))
    print('  (u, dim(im Theta_i + im Theta_j) fuer 01,02,12, dim(H(i,U) cap im Theta_i)):',
          dict(sorted(st['pairs'].items())))
    if st['lc']:
        print('  u=3, (L_c) fuer c=e_0,e_1,e_2,zufaellig:', dict(st['lc']))
        print('  u=3, Einzel-t-Rang:', dict(st['single']))
        print('  u=3, dim U^(i):', dict(st['ui']))
        print('  u=3, (rk rho, dim U^(i), Nullkoordinaten der n_j):', dict(sorted(st['lowrho'].items())))
    print('  dim D_inv <= 11:', st['small'])


def run_points(name, gen, seed, target, maxtry):
    rng = random.Random(seed)
    st = new_stats()
    acc = 0
    for _ in range(maxtry):
        if acc >= target:
            break
        pts = gen(rng)
        if pts is None:
            st['reasons']['keine Punkte'] += 1
            continue
        b = build(pts[0], pts[1], rng)
        if b is None:
            st['reasons']["dim K'U_H > 8"] += 1
            continue
        A, B, U, Vb, _ = b
        ok, why, Li = check(A, B, U, Vb)
        st['reasons'][why] += 1
        if not ok:
            continue
        acc += 1
        record(st, analyse(A, B, U, Vb, Li, rng))
    report(name, st)
    return st


def run_pi(name, degs, seed, target):
    rng = random.Random(seed)
    st = new_stats()
    for _ in range(target):
        A, B, U, Vb = gen_pi(rng, degs)
        ok, why, Li = check(A, B, U, Vb)
        st['reasons'][why] += 1
        if ok:
            record(st, analyse(A, B, U, Vb, Li, rng))
    report(name, st)
    return st


def main():
    total_small = 0
    allk = Counter()
    set_field(2147483647)
    print('Teil A: Familien aus PR 484, p =', P)
    fams = [
        ('G2', lambda r: gen_k2(r)), ('G3a', lambda r: gen_k3_one(r)), ('G3b', lambda r: gen_k3_two(r)),
        ('G4', lambda r: gen_k4(r)), ('R526', lambda r: gen_curve(r, 5, 2, 6)),
        ('R525', lambda r: gen_curve(r, 5, 2, 5)), ('R435', lambda r: gen_curve(r, 4, 3, 5)),
        ('R425', lambda r: gen_curve(r, 4, 2, 5)), ('R434', lambda r: gen_curve(r, 4, 3, 4)),
        ('R324', lambda r: gen_curve(r, 3, 2, 4)), ('R162', lambda r: gen_curve(r, 1, 6, 2)),
    ]
    for fi, (name, gen) in enumerate(fams):
        st = run_points(name, gen, 5000 + fi, 25, 40)
        total_small += st['small']
        allk.update(st['dist'])
    print()
    print('Teil B: gezielte Sonderlagen mit U^(i) groesser als U_max, p =', P)
    for fi, degs in enumerate([(5, 4, 4, 5, 4, 4), (5, 3, 4, 5, 4, 3), (4, 4, 4, 5, 4, 4), (5, 4, 3, 5, 3, 4)]):
        st = run_pi('Grade (A_0,A_1,A_2,B_0,B_1,B_2) = %s' % (degs,), degs, 6000 + fi, 25)
        total_small += st['small']
        allk.update(st['dist'])
    print()
    print('Teil C: Zufallsschnitte der Segre-Varietaet ueber kleinen Koerpern')
    for p, iters in ((3, 6000), (5, 3000), (7, 900)):
        set_field(p)
        PK = {k: proj_points(k) for k in range(2, 7) if P ** k <= 120000}
        ks = sorted(PK)
        st = run_points('GF(%d), k in %s' % (p, ks), lambda r: gen_section(r, r.choice(ks), PK),
                        7000 + p, iters, iters)
        total_small += st['small']
        allk.update(st['dist'])
    print()
    print('Gesamt (dim U_max, dim D_inv, rk rho):', dict(sorted(allk.items())))
    print('Instanzen mit dim D_inv <= 11:', total_small)
    return 1 if total_small else 0


if __name__ == '__main__':
    sys.exit(main())
