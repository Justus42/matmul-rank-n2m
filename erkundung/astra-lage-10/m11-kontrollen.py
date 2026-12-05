# Außerhalb der Stufen, ungeprüft, kein Status.
"""Computer checks on rk rho at m = 11 (conic bound and the map J_{c,d}).

Run from the repository root:  python3 -B erkundung/astra-lage-10/m11-kontrollen.py
Standard library only, fixed seeds, exact arithmetic over Q (fractions), GF(p)
and GF(2^k).  No floating point.

Notation as in erkundung/steigung-150-31/quadratisch/claudecode-m11-dinv.md:
N sites w, pairs A^w, B^w in F^3, n = A x B (pointwise), V of dimension 2N/3 with
bijective pair map L, U = U_max, T = {t : t x A, t x B in V^3}, K = U^3 + n F^N,
rho : (T/U^3) (x) F^3 -> (F^N)^3 / K, dim D_inv = 3u + rk rho.
L_c : T/U^3 -> (F^N)^3/K, [t] -> c x t.
J_{c,d} : U^3 -> F^N, (a, b, h) -> n_d^2 a - n_c n_d b + n_c^2 h  (Astra, relation (1):
ker L_c cap ker L_d != 0  ==>  ker J_{c,d} != 0).

Part 1: Fable's instance (9 + 3 sites), conic test of the twelve normals.
Part 2: positive control, admissible data with normals on a smooth conic.
Part 3: rank of J_{c,d} for random admissible data with u = 3, random pairs and
        all pairs of a finite grid (all planes over GF(16)), together with rk rho
        and dim(ker L_c cap ker L_d).
Part 4: the same for systems with six sites, dim V = 4, u = 1 (new generic code;
        the existing functions are fixed to twelve sites and dim V = 8).
Any admissible instance with rk rho <= 2 is written to m11-kontrollen-treffer.txt
and the run stops.
"""
import itertools
import os
import random
import sys
import time
import types
from collections import Counter
from fractions import Fraction

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
OLD = os.path.join(ROOT, 'erkundung', 'steigung-150-31', 'quadratisch', 'claudecode-m11-dinv.py')
HITS = os.path.join(HERE, 'm11-kontrollen-treffer.txt')


# ================================================================ fields
class PrimeField:
    def __init__(self, p):
        self.p = p
        self.char = p
        self.size = p
        self.name = 'GF(%d)' % p

    def add(self, a, b): return (a + b) % self.p
    def sub(self, a, b): return (a - b) % self.p
    def mul(self, a, b): return a * b % self.p
    def neg(self, a): return (-a) % self.p
    def inv(self, a): return pow(a, self.p - 2, self.p)
    def of(self, n): return n % self.p          # integer n times 1
    def lab(self, i): return i % self.p         # injective labels for small i >= 0
    def rand(self, rng): return rng.randrange(self.p)
    def randnz(self, rng): return rng.randrange(1, self.p)
    def distinct(self, rng, k): return rng.sample(range(1, self.p), k)
    def show(self, a): return str(a)


class BinaryField:
    """GF(2^k) with a primitive modulus; elements are ints < 2^k (bit polynomials)."""

    def __init__(self, k, modulus):
        self.k = k
        self.q = 1 << k
        self.char = 2
        self.size = self.q
        self.name = 'GF(2^%d)' % k
        self.exp = [0] * (2 * self.q)
        self.log = [0] * self.q
        x = 1
        for i in range(self.q - 1):
            self.exp[i] = x
            self.log[x] = i
            x <<= 1
            if x & self.q:
                x ^= modulus
        assert len(set(self.exp[:self.q - 1])) == self.q - 1, 'modulus not primitive'
        for i in range(self.q - 1, 2 * self.q):
            self.exp[i] = self.exp[i - (self.q - 1)]

    def add(self, a, b): return a ^ b
    sub = add
    def neg(self, a): return a

    def mul(self, a, b):
        if not a or not b:
            return 0
        return self.exp[self.log[a] + self.log[b]]

    def inv(self, a): return self.exp[(self.q - 1 - self.log[a]) % (self.q - 1)]
    def of(self, n): return n & 1
    def lab(self, i):
        assert 0 <= i < self.q
        return i
    def rand(self, rng): return rng.randrange(self.q)
    def randnz(self, rng): return rng.randrange(1, self.q)
    def distinct(self, rng, k): return rng.sample(range(1, self.q), k)
    def show(self, a): return format(a, 'x')


class Rationals:
    def __init__(self, bound=9):
        self.char = 0
        self.size = None
        self.name = 'Q'
        self.bound = bound

    def add(self, a, b): return a + b
    def sub(self, a, b): return a - b
    def mul(self, a, b): return a * b
    def neg(self, a): return -a
    def inv(self, a): return 1 / a
    def of(self, n): return Fraction(n)
    def lab(self, i): return Fraction(i)
    def rand(self, rng): return Fraction(rng.randint(-self.bound, self.bound))

    def randnz(self, rng):
        while True:
            x = rng.randint(-self.bound, self.bound)
            if x:
                return Fraction(x)

    def distinct(self, rng, k): return [Fraction(x) for x in rng.sample(range(-30, 31), k)]
    def show(self, a): return str(a)


# ================================================================ linear algebra (generic)
def rref(F, M, ncols):
    M = [r[:] for r in M]
    piv = []
    r = 0
    add, mul, neg, inv = F.add, F.mul, F.neg, F.inv
    for c in range(ncols):
        k = next((i for i in range(r, len(M)) if M[i][c]), None)
        if k is None:
            continue
        M[r], M[k] = M[k], M[r]
        iv = inv(M[r][c])
        M[r] = [mul(x, iv) for x in M[r]]
        rowr = M[r]
        for i in range(len(M)):
            if i != r and M[i][c]:
                f = neg(M[i][c])
                M[i] = [add(x, mul(f, y)) if y else x for x, y in zip(M[i], rowr)]
        piv.append(c)
        r += 1
        if r == len(M):
            break
    return M[:r], piv


def rank(F, rows, ncols=None):
    if not rows:
        return 0
    return len(rref(F, rows, ncols if ncols is not None else len(rows[0]))[0])


def kernel(F, M, ncols):
    """Basis of {x : M x = 0}."""
    R, piv = rref(F, M, ncols) if M else ([], [])
    out = []
    for f in (c for c in range(ncols) if c not in piv):
        x = [F.of(0)] * ncols
        x[f] = F.of(1)
        for row, pc in zip(R, piv):
            x[pc] = F.neg(row[f])
        out.append(x)
    return out


def mat_inv(F, M):
    n = len(M)
    Aug = [M[i][:] + [F.of(int(i == j)) for j in range(n)] for i in range(n)]
    R, piv = rref(F, Aug, 2 * n)
    if len(R) < n or piv[n - 1] != n - 1:
        return None
    return [row[n:] for row in R]


def coords(F, Vb, x):
    """Coordinates of x in the basis Vb, or None."""
    M = [[Vb[j][w] for j in range(len(Vb))] + [x[w]] for w in range(len(x))]
    R, piv = rref(F, M, len(Vb) + 1)
    if len(Vb) in piv:
        return None
    c = [F.of(0)] * len(Vb)
    for row, pc in zip(R, piv):
        c[pc] = row[-1]
    return c


def vcross(F, a, b):
    m, s = F.mul, F.sub
    return [s(m(a[1], b[2]), m(a[2], b[1])), s(m(a[2], b[0]), m(a[0], b[2])),
            s(m(a[0], b[1]), m(a[1], b[0]))]


# ================================================================ the objects of the report
class Data:
    """Admissible data (A, B, V) with N sites; everything else is derived."""

    def __init__(self, F, A, B, Vb):
        self.F, self.A, self.B = F, A, B
        self.N = len(A[0])
        self.Vb = rref(F, Vb, self.N)[0]


def normals(F, A, B):
    N = len(A[0])
    return [[F.sub(F.mul(A[(i + 1) % 3][w], B[(i + 2) % 3][w]), F.mul(A[(i + 2) % 3][w], B[(i + 1) % 3][w]))
             for w in range(N)] for i in range(3)]


def u_max(F, A, B, Vb, N):
    C = kernel(F, Vb, N)
    rows = [[F.mul(c[w], m[w]) for w in range(N)] for m in A + B for c in C]
    return kernel(F, rows, N) if rows else [[F.of(int(i == j)) for j in range(N)] for i in range(N)]


def cross_pt(F, t3, X, N):
    m, s = F.mul, F.sub
    return [[s(m(t3[1][w], X[2][w]), m(t3[2][w], X[1][w])) for w in range(N)],
            [s(m(t3[2][w], X[0][w]), m(t3[0][w], X[2][w])) for w in range(N)],
            [s(m(t3[0][w], X[1][w]), m(t3[1][w], X[0][w])) for w in range(N)]]


def ecross(F, i, t3, N):
    z = [F.of(0)] * N
    ng = lambda v: [F.neg(x) for x in v]
    if i == 0:
        return [z, ng(t3[2]), t3[1]]
    if i == 1:
        return [t3[2], z, ng(t3[0])]
    return [ng(t3[1]), t3[0], z]


def space_T(F, A, B, Vb, N):
    C = kernel(F, Vb, N)
    rows = []
    pat = [((1, 2, 1), (2, 1, -1)), ((2, 0, 1), (0, 2, -1)), ((0, 1, 1), (1, 0, -1))]
    for X in (A, B):
        for comp in pat:
            for z in C:
                row = [F.of(0)] * (3 * N)
                for (ti, xi, sg) in comp:
                    for w in range(N):
                        row[N * ti + w] = F.add(row[N * ti + w], F.mul(F.of(sg), F.mul(z[w], X[xi][w])))
                rows.append(row)
    return kernel(F, rows, 3 * N)


def admissible(F, A, B, Vb, N, uwant):
    """Hypotheses as in check() of claudecode-m11-dinv.py, for N sites and dim V = 2N/3,
    with U_H := U_max and dim U_max = uwant.  Returns (ok, reason, Linv, U)."""
    dv = 2 * N // 3
    n = normals(F, A, B)
    if any(all(not n[i][w] for i in range(3)) for w in range(N)):
        return False, 'Paar abhaengig', None, None
    if rank(F, Vb, N) != dv:
        return False, 'dim V falsch', None, None
    U = u_max(F, A, B, Vb, N)
    if len(U) != uwant:
        return False, 'dim U_max = %d' % len(U), None, U
    if rank(F, [[F.mul(n[i][w], U[l][w]) for w in range(N)] for i in range(3) for l in range(len(U))], N) != 3 * len(U):
        return False, 'n_i u_l abhaengig', None, U
    L = [[F.of(0)] * (3 * dv) for _ in range(2 * N)]
    for i in range(3):
        for c in range(dv):
            for w in range(N):
                L[w][dv * i + c] = F.mul(A[i][w], Vb[c][w])
                L[N + w][dv * i + c] = F.mul(B[i][w], Vb[c][w])
    Li = mat_inv(F, L)
    if Li is None:
        return False, 'L nicht bijektiv', None, U
    return True, 'zulaessig', Li, U


def analyse(F, A, B, Vb, Li, U, N):
    """D_inv from L^{-1}, T, K, rho (two ways), the maps L_0, L_1, L_2 on T/U^3."""
    dv = 2 * N // 3
    n = normals(F, A, B)
    u = len(U)
    res = {'n': n, 'U': U, 'u': u}
    rows = [[Li[dv * i + c][t] for c in range(dv)] + [Li[dv * i + c][N + t] for c in range(dv)]
            for t in range(N) for i in range(3)]
    res['d'] = rank(F, rows, 2 * dv)
    Tb = space_T(F, A, B, Vb, N)
    res['dimT'] = len(Tb)
    split = lambda v: [v[0:N], v[N:2 * N], v[2 * N:3 * N]]
    flat = lambda t3: t3[0] + t3[1] + t3[2]
    res['ndot'] = rank(F, [[F.add(F.add(F.mul(n[0][w], s[0][w]), F.mul(n[1][w], s[1][w])), F.mul(n[2][w], s[2][w]))
                            for w in range(N)] for s in map(split, Tb)], N)
    U3 = []
    for x in U:
        for j in range(3):
            v = [[F.of(0)] * N for _ in range(3)]
            v[j] = x[:]
            U3.append(flat(v))
    nF = [flat([[n[j][ww] if ww == w else F.of(0) for ww in range(N)] for j in range(3)]) for w in range(N)]
    K = U3 + nF
    rK = rank(F, K, 3 * N)
    res['dimK'] = rK
    img = [flat(ecross(F, i, split(t), N)) for t in Tb for i in range(3)]
    res['rho_a'] = rank(F, K + img, 3 * N) - rK
    # complement of U^3 in T and the annihilator Pi of K
    comp, base = [], U3[:]
    for t in Tb:
        if rank(F, base + [t], 3 * N) > len(base):
            base.append(t)
            comp.append(t)
    Pi = kernel(F, K, 3 * N)                     # rows y with y . k = 0 for k in K
    Lm = []
    for i in range(3):
        cols = [flat(ecross(F, i, split(t), N)) for t in comp]
        Lm.append([[sum_dot(F, y, col) for col in cols] for y in Pi])
    res['Lm'] = Lm
    res['q'] = len(comp)
    res['rho_b'] = rank(F, [Lm[0][r] + Lm[1][r] + Lm[2][r] for r in range(len(Pi))], 3 * len(comp))
    res['rho'] = res['rho_a']
    res['formula'] = (res['d'] == 3 * u + res['rho_a'])
    return res


def sum_dot(F, y, x):
    s = F.of(0)
    for a, b in zip(y, x):
        if a and b:
            s = F.add(s, F.mul(a, b))
    return s


def lin(F, c, vs):
    out = [F.of(0)] * len(vs[0])
    for ci, v in zip(c, vs):
        if ci:
            out = [F.add(o, F.mul(ci, x)) for o, x in zip(out, v)]
    return out


def L_of(F, res, c):
    """Matrix of L_c on T/U^3 (rows: coordinates of (F^N)^3/K)."""
    Lm = res['Lm']
    return [lin(F, c, [Lm[0][r], Lm[1][r], Lm[2][r]]) for r in range(len(Lm[0]))]


def J_rank(F, res, c, d):
    n, U = res['n'], res['U']
    N = len(n[0])
    nc = lin(F, c, n)
    nd = lin(F, d, n)
    rows = []
    for w in range(N):
        a2 = F.mul(nd[w], nd[w])
        ab = F.neg(F.mul(nc[w], nd[w]))
        b2 = F.mul(nc[w], nc[w])
        rows.append([F.mul(a2, x[w]) for x in U] + [F.mul(ab, x[w]) for x in U] + [F.mul(b2, x[w]) for x in U])
    return rank(F, rows, 3 * len(U))


def common_ker(F, res, c, d):
    M = L_of(F, res, c) + L_of(F, res, d)
    return res['q'] - rank(F, M, res['q'])


def ker_Lc(F, res, c):
    return res['q'] - rank(F, L_of(F, res, c), res['q'])


# ================================================================ conic test
def conic_test(F, n):
    """Do the projective normals lie on a smooth conic?  Returns (dim of the space of
    conics through them, smooth?, number of distinct projective normals)."""
    N = len(n[0])
    pts = [[n[0][w], n[1][w], n[2][w]] for w in range(N)]
    m = F.mul
    rows = [[m(x, x), m(y, y), m(z, z), m(x, y), m(x, z), m(y, z)] for x, y, z in pts]
    ker = kernel(F, rows, 6)
    distinct = set()
    for p in pts:
        k = next(i for i in range(3) if p[i])
        iv = F.inv(p[k])
        distinct.add(tuple(m(x, iv) for x in p))
    smooth = None
    if len(ker) == 1:
        smooth = bool(half_disc(F, ker[0]))
    elif len(ker) > 1:
        # pencil or more: smooth if some member over an extension is smooth;
        # test the members given by small integer combinations (sufficient, not necessary)
        smooth = False
        for cf in itertools.product(range(3), repeat=len(ker)):
            if any(cf) and half_disc(F, lin(F, [F.lab(x) for x in cf], ker)):
                smooth = True
                break
    return len(ker), smooth, len(distinct)


def half_disc(F, q):
    """4abc + def - a f^2 - b e^2 - c d^2 for q = a x^2 + b y^2 + c z^2 + d xy + e xz + f yz;
    nonzero exactly for smooth conics, in every characteristic."""
    a, b, c, d, e, f = q
    m, s = F.mul, F.sub
    v = F.add(m(F.of(4), m(a, m(b, c))), m(d, m(e, f)))
    v = s(v, m(a, m(f, f)))
    v = s(v, m(b, m(e, e)))
    return s(v, m(c, m(d, d)))


def on_conic_count(F, n):
    """Largest number of normals on one conic, tested by leaving out up to two sites."""
    N = len(n[0])
    for drop in range(0, 3):
        for S in itertools.combinations(range(N), drop):
            keep = [w for w in range(N) if w not in S]
            sub = [[n[i][w] for w in keep] for i in range(3)]
            k, sm, _ = conic_test(F, sub)
            if k >= 1:
                return N - drop, S, sm
    return None, None, None


# ================================================================ generators of data
def poly_ev(F, coef, t):
    r = F.of(0)
    for c in reversed(coef):
        r = F.add(F.mul(r, t), c)
    return r


def gen_conic(F, rng, twist=True):
    """Positive control: plane normals n^w ~ (1, a_w, a_w^2) (Astra's example
    x_0 + a x_1 + a^2 x_2 = 0), a = a(t) of degree 4, A = alpha (a,-1,0) + beta (0,a,-1),
    B = gamma (a,-1,0) + delta (0,a,-1) with alpha..delta of degree <= 1, site weights
    mu, lambda; U ~ lambda P_2, V = mu lambda P_7; optionally a constant G in GL_3."""
    N = 12
    ts = F.distinct(rng, N)
    acoef = [F.rand(rng) for _ in range(4)] + [F.randnz(rng)]
    lin_ = [[F.rand(rng), F.rand(rng)] for _ in range(4)]
    mu = [F.randnz(rng) for _ in range(N)]
    la = [F.randnz(rng) for _ in range(N)]
    A = [[None] * N for _ in range(3)]
    B = [[None] * N for _ in range(3)]
    for w, t in enumerate(ts):
        a = poly_ev(F, acoef, t)
        al, be, ga, de = (poly_ev(F, c, t) for c in lin_)
        P0 = [a, F.neg(F.of(1)), F.of(0)]
        P1 = [F.of(0), a, F.neg(F.of(1))]
        for i in range(3):
            A[i][w] = F.mul(mu[w], F.add(F.mul(al, P0[i]), F.mul(be, P1[i])))
            B[i][w] = F.mul(mu[w], F.add(F.mul(ga, P0[i]), F.mul(de, P1[i])))
    if twist:
        A, B = apply_G(F, rng, A, B)
    Vb = [[F.mul(F.mul(mu[w], la[w]), pw(F, t, j)) for w, t in enumerate(ts)] for j in range(8)]
    return A, B, Vb


def pw(F, t, j):
    r = F.of(1)
    for _ in range(j):
        r = F.mul(r, t)
    return r


def apply_G(F, rng, A, B):
    while True:
        G = [[F.rand(rng) for _ in range(3)] for _ in range(3)]
        if rank(F, G, 3) == 3:
            break
    N = len(A[0])
    A2 = [[lin(F, G[i], [[A[0][w]], [A[1][w]], [A[2][w]]])[0] for w in range(N)] for i in range(3)]
    B2 = [[lin(F, G[i], [[B[0][w]], [B[1][w]], [B[2][w]]])[0] for w in range(N)] for i in range(3)]
    return A2, B2


def gen_fable(F, xs, p, q, r):
    """Fable's instance, section 2: nine sites with A = (x^3, 1, 0), B = (0, x^3, 1),
    V_1 = (P_2 on the nine points)^perp; three sites alpha, beta, gamma as in the table,
    V_2 = {v : v^alpha + v^beta + v^gamma = 0}."""
    N = 12
    o, z, ng = F.of(1), F.of(0), F.neg
    A = [[z] * N for _ in range(3)]
    B = [[z] * N for _ in range(3)]
    for w, x in enumerate(xs):
        c = F.mul(x, F.mul(x, x))
        for i, val in enumerate((c, o, z)):
            A[i][w] = val
        for i, val in enumerate((z, c, o)):
            B[i][w] = val
    blk = [((z, o, z), (z, o, ng(p))), ((o, z, z), (z, z, q)), ((r, o, z), (z, o, z))]
    for k, (a, b) in enumerate(blk):
        for i in range(3):
            A[i][9 + k] = a[i]
            B[i][9 + k] = b[i]
    M1 = [[pw(F, x, k) for x in xs] for k in range(3)]
    V1 = [v + [z, z, z] for v in kernel(F, M1, 9)]
    V2 = [[z] * 9 + [o, ng(o), z], [z] * 9 + [o, z, ng(o)]]
    return A, B, V1 + V2


def gen_fable_random(F, rng):
    xs = F.distinct(rng, 9)
    while True:
        p, q, r = F.randnz(rng), F.randnz(rng), F.randnz(rng)
        if p != F.mul(q, r):
            break
    A, B, Vb = gen_fable(F, xs, p, q, r)
    A, B = apply_G(F, rng, A, B)
    return A, B, Vb


def build_from_points(F, rng, kap, u):
    """As build() in claudecode-m11-dinv.py: A, B = G kappa, V = span{kappa_j u_l} + random."""
    N = len(kap)
    k = len(kap[0])
    while True:
        G = [[F.rand(rng) for _ in range(k)] for _ in range(6)]
        if rank(F, G, k) == k:
            break
    AB = [[sum_dot(F, G[r], kap[w]) for w in range(N)] for r in range(6)]
    W = [[F.mul(kap[w][j], u[w][l]) for w in range(N)] for j in range(k) for l in range(3)]
    Wb = rref(F, W, N)[0]
    if len(Wb) > 8:
        return None
    Vb = [r[:] for r in Wb]
    while rank(F, Vb, N) < 8:
        Vb.append([F.rand(rng) for _ in range(N)])
    return AB[:3], AB[3:], rref(F, Vb, N)[0]


def gen_k3_one(F, rng):
    M = [[F.rand(rng) for _ in range(3)] for _ in range(3)]
    kap, u = [], []
    for _ in range(12):
        x = [F.rand(rng) for _ in range(3)]
        a = [sum_dot(F, x, [M[j][l] for j in range(3)]) for l in range(3)]
        kap.append(x)
        u.append(vcross(F, a, [F.rand(rng) for _ in range(3)]))
    return build_from_points(F, rng, kap, u)


def gen_k3_two(F, rng):
    M1 = [[F.rand(rng) for _ in range(3)] for _ in range(3)]
    M2 = [[F.rand(rng) for _ in range(3)] for _ in range(3)]
    kap, u = [], []
    for _ in range(12):
        x = [F.rand(rng) for _ in range(3)]
        a = [sum_dot(F, x, [M1[j][l] for j in range(3)]) for l in range(3)]
        b = [sum_dot(F, x, [M2[j][l] for j in range(3)]) for l in range(3)]
        kap.append(x)
        u.append(vcross(F, a, b))
    return build_from_points(F, rng, kap, u)


def gen_curve(F, rng, d, e, k):
    ts = F.distinct(rng, 12)
    Ck = [[F.rand(rng) for _ in range(d + 1)] for _ in range(k)]
    Cu = [[F.rand(rng) for _ in range(e + 1)] for _ in range(3)]
    kap, u = [], []
    for t in ts:
        mu, la = F.randnz(rng), F.randnz(rng)
        kap.append([F.mul(mu, poly_ev(F, row, t)) for row in Ck])
        u.append([F.mul(la, poly_ev(F, row, t)) for row in Cu])
    return build_from_points(F, rng, kap, u)


def gen_pi(F, rng, degs, e=2, full=7):
    ts = F.distinct(rng, 12)
    mu = [F.randnz(rng) for _ in ts]
    la = [F.randnz(rng) for _ in ts]
    polys = [[F.rand(rng) for _ in range(dg + 1)] for dg in degs]
    AB = [[F.mul(mu[w], poly_ev(F, c, t)) for w, t in enumerate(ts)] for c in polys]
    Vb = [[F.mul(F.mul(mu[w], la[w]), pw(F, t, j)) for w, t in enumerate(ts)] for j in range(full + 1)]
    return AB[:3], AB[3:], Vb


def proj_points(F, k):
    out = []
    for v in itertools.product(range(F.size), repeat=k):
        nz = [x for x in v if x]
        if nz and nz[0] == 1:
            out.append([F.lab(x) for x in v])
    return out


def gen_section(F, rng, PK):
    """Small field: random linear section of the Segre variety, as gen_section()."""
    k = rng.choice(sorted(PK))
    m = rng.randint(4, 8)
    gens = []
    for _ in range(m):
        a = [F.rand(rng) for _ in range(k)]
        b = [F.rand(rng) for _ in range(3)]
        gens.append([F.mul(a[j], b[l]) for j in range(k) for l in range(3)])
    while rank(F, gens, 3 * k) < 8 and rng.random() < 0.3:
        gens.append([F.rand(rng) for _ in range(3 * k)])
    R = rref(F, gens, 3 * k)[0]
    if len(R) > 8:
        return None
    ann = kernel(F, R, 3 * k)
    pts = []
    for kap in PK[k]:
        M = [[sum_dot(F, [f[3 * j + l] for j in range(k)], kap) for l in range(3)] for f in ann]
        ker = kernel(F, M, 3) if M else [[F.of(int(i == j)) for j in range(3)] for i in range(3)]
        if not ker:
            continue
        if len(ker) == 1:
            pts.append((kap, ker[0]))
        else:
            for _ in range(3):
                v = lin(F, [F.rand(rng) for _ in ker], ker)
                if any(v):
                    pts.append((kap, v))
    if len(pts) < 12:
        return None
    sel = rng.sample(range(len(pts)), 12)
    kap, u = [], []
    for s in sel:
        a, b = pts[s]
        mu, la = F.randnz(rng), F.randnz(rng)
        kap.append([F.mul(mu, x) for x in a])
        u.append([F.mul(la, x) for x in b])
    return build_from_points(F, rng, kap, u)


def gen_21(F, rng):
    """Systems of size 2 with u = 1 (Fable, section 3): six sites, V random of dimension 4,
    A_j, B_j random in V, so that 1 is in U_max."""
    N = 6
    Vb = [[F.rand(rng) for _ in range(N)] for _ in range(4)]
    A = [lin(F, [F.rand(rng) for _ in range(4)], Vb) for _ in range(3)]
    B = [lin(F, [F.rand(rng) for _ in range(4)], Vb) for _ in range(3)]
    if rng.random() < 0.5:
        la = [F.randnz(rng) for _ in range(N)]          # diagonal rescaling: U = la * 1
        Vb = [[F.mul(la[w], v[w]) for w in range(N)] for v in Vb]
    return A, B, Vb


# ================================================================ planes and grids
def grid_points(F, kind):
    """Projective points used as directions c."""
    if kind == 'all':
        return proj_points(F, 3)
    if kind == 'int2':                              # entries -2..2, first nonzero entry 1
        out = []
        for v in itertools.product(range(-2, 3), repeat=3):
            nz = [x for x in v if x]
            if nz and nz[0] == 1:
                out.append([F.of(x) for x in v])
        return out
    if kind == 'lab4':                              # labels 0..3 in GF(2^k), first nonzero 1
        out = []
        for v in itertools.product(range(4), repeat=3):
            nz = [x for x in v if x]
            if nz and nz[0] == 1:
                out.append([F.lab(x) for x in v])
        return out
    raise ValueError(kind)


def normalize(F, v):
    k = next((i for i in range(len(v)) if v[i]), None)
    if k is None:
        return None
    iv = F.inv(v[k])
    return tuple(F.mul(x, iv) for x in v)


def plane_pairs(F, pts):
    """All pairs of distinct projective grid points; grouped by the plane <c,d>
    (key: normalized c x d).  Returns {plane: (c, d), ...} and the number of pairs."""
    planes = {}
    npairs = 0
    for c, d in itertools.combinations(pts, 2):
        m = normalize(F, vcross(F, c, d))
        if m is None:
            continue
        npairs += 1
        planes.setdefault(m, (c, d))
    return planes, npairs


# ================================================================ driver
def dump_hit(F, label, A, B, Vb, res):
    with open(HITS, 'a') as fh:
        fh.write('# %s over %s: u=%d dim D_inv=%d rk rho=%d\n' % (label, F.name, res['u'], res['d'], res['rho']))
        fh.write('A = %r\nB = %r\nV = %r\n' % ([[F.show(x) for x in r] for r in A],
                                              [[F.show(x) for x in r] for r in B],
                                              [[F.show(x) for x in r] for r in Vb]))


def study(F, rng, A, B, Vb, uwant, pts, planes, nrand, st, label, detail=False, mod=None):
    N = len(A[0])
    ok, why, Li, U = admissible(F, A, B, Vb, N, uwant)
    st['reasons'][why] += 1
    if not ok:
        return None
    res = analyse(F, A, B, Vb, Li, U, N)
    st['n'] += 1
    st['rho'][res['rho']] += 1
    st['d'][res['d']] += 1
    if not (res['formula'] and res['rho_a'] == res['rho_b'] and res['dimT'] == N and res['ndot'] == N
            and res['dimK'] == 3 * res['u'] + N):
        st['fehler'] += 1
    if mod is not None and isinstance(F, PrimeField) and N == 12:
        o = old_check(mod, F.p, A, B, Vb, res['U'], 7)
        st['old'][o[2] == (res['u'], res['d'], res['rho'])] += 1
    k, sm, nd = conic_test(F, res['n'])
    st['conic'][('Kegelschnitt' if k else 'keiner') + ('' if not k else (', glatt' if sm else ', nicht glatt'))] += 1
    full = 3 * res['u']
    # single directions over the grid
    st['Lc_fail'][sum(1 for c in pts if ker_Lc(F, res, c) > 0)] += 1
    # random pairs
    for _ in range(nrand):
        c = [F.rand(rng) for _ in range(3)]
        d = [F.rand(rng) for _ in range(3)]
        if rank(F, [c, d], 3) < 2:
            continue
        jr = J_rank(F, res, c, d)
        ck = common_ker(F, res, c, d)
        st['J_rand'][jr] += 1
        st['ck_rand'][ck] += 1
        if ck and jr >= full:
            st['viol'] += 1
    # all pairs of the grid (grouped by plane)
    low_planes = []
    ck_planes = []
    jr_inst = Counter()
    for m, (c, d) in planes.items():
        jr = J_rank(F, res, c, d)
        ck = common_ker(F, res, c, d)
        jr_inst[jr] += 1
        st['J_grid'][jr] += 1
        st['ck_grid'][ck] += 1
        if jr < full:
            low_planes.append(m)
        if ck:
            ck_planes.append(m)
            if jr >= full:
                st['viol'] += 1
    st['inst_lowJ'][len(low_planes)] += 1
    st['by_rho'][(res['rho'], len(low_planes), len(ck_planes))] += 1
    if res['rho'] <= 2:
        st['hits'] += 1
        dump_hit(F, label, A, B, Vb, res)
    if detail:
        return res, low_planes, ck_planes, (k, sm, nd), jr_inst
    return res


def new_stats():
    return {'n': 0, 'reasons': Counter(), 'rho': Counter(), 'd': Counter(), 'conic': Counter(),
            'Lc_fail': Counter(), 'J_rand': Counter(), 'ck_rand': Counter(), 'J_grid': Counter(),
            'ck_grid': Counter(), 'inst_lowJ': Counter(), 'old': Counter(), 'by_rho': Counter(), 'viol': 0, 'fehler': 0, 'hits': 0}


def show_stats(name, st, extra=''):
    print('  %s%s' % (name, extra))
    print('    Versuche:', dict(st['reasons']))
    print('    zulaessige Lagen:', st['n'], ' rk rho:', dict(sorted(st['rho'].items())),
          ' dim D_inv:', dict(sorted(st['d'].items())))
    print('    Normalen:', dict(st['conic']), ' Kontrollfehler:', st['fehler'])
    if st['old']:
        print('    Abgleich mit den vorhandenen Funktionen (gleiches (u, dim D_inv, rk rho)):', dict(st['old']))
    print('    Rasterrichtungen c mit ker L_c != 0 (Zahl je Lage):', dict(sorted(st['Lc_fail'].items())))
    print('    rk J, zufaellige Paare:', dict(sorted(st['J_rand'].items())),
          ' dim(ker L_c cap ker L_d):', dict(sorted(st['ck_rand'].items())))
    print('    rk J, Rasterebenen:', dict(sorted(st['J_grid'].items())),
          ' dim(ker L_c cap ker L_d):', dict(sorted(st['ck_grid'].items())))
    print('    Ebenen mit Rangabfall von J je Lage:', dict(sorted(st['inst_lowJ'].items())))
    print('    (rk rho, Ebenen mit Rangabfall von J, Ebenen mit gemeinsamem Kern):',
          dict(sorted(st['by_rho'].items())))
    print('    Verletzungen von (1):', st['viol'], ' Lagen mit rk rho <= 2:', st['hits'])


def load_old():
    src = open(OLD).read()
    mod = types.ModuleType('dinv')
    mod.__dict__['__name__'] = 'dinv'
    exec(compile(src, OLD, 'exec'), mod.__dict__)
    return mod


def old_check(mod, p, A, B, Vb, U, seed):
    """Existing functions of claudecode-m11-dinv.py over GF(p)."""
    mod.set_field(p)
    Uh = U[:3]
    ok, why, Li = mod.check(A, B, Uh, Vb)
    if not ok:
        return ok, why, None
    r = mod.analyse(A, B, Uh, Vb, Li, random.Random(seed))
    return ok, why, (r['u'], r['d'], r['rho'])


def fields():
    return {
        'Q': Rationals(),
        'GF(32003)': PrimeField(32003),
        'GF(2^4)': BinaryField(4, 0b10011),
        'GF(2^8)': BinaryField(8, 0x11D),
    }


def part1(Fs, mod):
    print('Teil 1: Fables Instanz (x = 1..9, p = q = 1, r = 2; in GF(2^k) r = Element 2)')
    for name, F in Fs.items():
        t0 = time.time()
        r = F.of(2) if F.char != 2 else F.lab(2)
        xs = [F.lab(x) for x in range(1, 10)]
        A, B, Vb = gen_fable(F, xs, F.of(1), F.of(1), r)
        kind = grid_kind(F)
        pts = grid_points(F, kind)
        planes, npairs = plane_pairs(F, pts)
        st = new_stats()
        out = study(F, random.Random(1), A, B, Vb, 3, pts, planes, 20, st, 'Fable', detail=True)
        if out is None:
            print('  %s: nicht zulaessig:' % name, dict(st['reasons']))
            continue
        res, low, ck, (k, sm, nd), jr_inst = out
        best, S, smb = on_conic_count(F, res['n'])
        print('  %s: (u, dim D_inv, rk rho) = (%d, %d, %d), rk rho zweiter Weg %d, verschiedene projektive Normalen %d'
              % (name, res['u'], res['d'], res['rho'], res['rho_b'], nd))
        print('    Kegelschnitte durch alle zwoelf Normalen: Dimension %d; groesste Teilmenge auf einem Kegelschnitt: %s '
              'Normalen (ohne Stellen %s, glatt: %s)' % (k, best, S, smb))
        print('    Raster %s: %d Richtungen, %d Paare, %d Ebenen; rk J:' % (kind, len(pts), npairs, len(planes)),
              dict(sorted(jr_inst.items())))
        print('    Ebenen mit rk J <= 8 (Normale c x d):', [tuple(F.show(x) for x in m) for m in low])
        print('    Ebenen mit gemeinsamem Kern von L_c, L_d:', [tuple(F.show(x) for x in m) for m in ck])
        print('    Richtungen mit ker L_c != 0 im Raster:', dict(st['Lc_fail']), ' Verletzungen von (1):', st['viol'],
              ' Zeit %.1f s' % (time.time() - t0))
        if isinstance(F, PrimeField):
            print('    vorhandene Funktionen (GF(%d)): %s' % (F.p, old_check(mod, F.p, A, B, Vb, res['U'], 1)))
    mod.set_field(2147483647)
    A, B, Vb = gen_fable(PrimeField(2147483647), list(range(1, 10)), 1, 1, 2)
    U = mod.u_max(A, B, Vb)
    print('  vorhandene Funktionen, GF(2^31-1):', old_check(mod, 2147483647, A, B, Vb, U, 1))


def part2(Fs, mod, counts):
    print()
    print('Teil 2: Positivkontrolle, Normalen auf einem glatten Kegelschnitt')
    allok = True
    for name, F in Fs.items():
        t0 = time.time()
        rng = random.Random(200 + len(name))
        st = Counter()
        old = Counter()
        conic = Counter()
        kind = grid_kind(F)
        pts = grid_points(F, kind)
        planes, _ = plane_pairs(F, pts)
        sj = new_stats()
        for it in range(counts[name]):
            A, B, Vb = gen_conic(F, rng, twist=(it % 2 == 1))
            N = 12
            Vb = rref(F, Vb, N)[0]
            U = u_max(F, A, B, Vb, N)
            ok, why, Li, U = admissible(F, A, B, Vb, N, len(U))
            if not ok:
                st['nicht zulaessig: ' + why] += 1
                continue
            res = analyse(F, A, B, Vb, Li, U, N)
            k, sm, nd = conic_test(F, res['n'])
            conic[(k, sm)] += 1
            key = (res['u'], res['d'], res['rho'])
            st[key] += 1
            if res['d'] < 12 or not res['formula'] or res['rho_a'] != res['rho_b'] or not (k >= 1 and sm):
                allok = False
            if isinstance(F, PrimeField):
                old[old_check(mod, F.p, A, B, Vb, U, it)[2]] += 1
            if res['u'] == 3:
                study(F, rng, A, B, Vb, 3, pts, planes, 10, sj, 'Kegelschnitt')
        print('  %s: (u, dim D_inv, rk rho): %s; Kegelschnitt (Dimension, glatt): %s; Zeit %.1f s'
              % (name, dict(st), dict(conic), time.time() - t0))
        show_stats('J_{c,d} in diesen Lagen, Raster %s (%d Ebenen)' % (kind, len(planes)), sj)
        if old:
            print('    vorhandene Funktionen (u, dim D_inv, rk rho):', dict(old))
            if any(k is None or k[1] < 12 for k in old):
                allok = False
    # Fable's nine-block alone (nine sites, normals on the conic, u = 3): existing functions
    # are fixed to twelve sites, so only the generic code here
    return allok


def part3(Fs, counts, mod):
    print()
    print('Teil 3: Rang von J_{c,d} fuer zufaellige zulaessige Lagen mit u = 3')
    fams = [
        ('Fable-Familie (9+3, zufaellig, G)', lambda F, r: gen_fable_random(F, r)),
        ('G3a', lambda F, r: gen_k3_one(F, r)),
        ('G3b', lambda F, r: gen_k3_two(F, r)),
        ('R526', lambda F, r: gen_curve(F, r, 5, 2, 6)),
        ('R425', lambda F, r: gen_curve(F, r, 4, 2, 5)),
        ('Grade (5,4,4,5,4,4)', lambda F, r: gen_pi(F, r, (5, 4, 4, 5, 4, 4))),
        ('Grade (5,3,4,5,4,3)', lambda F, r: gen_pi(F, r, (5, 3, 4, 5, 4, 3))),
    ]
    total = Counter()
    rhos = Counter()
    jall = Counter()
    hits = 0
    for name, F in Fs.items():
        target, maxtry, sec_target, sec_maxtry = counts[name]
        kind = grid_kind(F)
        pts = grid_points(F, kind)
        planes, npairs = plane_pairs(F, pts)
        print(' %s: Raster %s, %d Richtungen, %d Paare, %d Ebenen' % (F.name, kind, len(pts), npairs, len(planes)))
        famlist = list(fams) if target else []
        if sec_target:
            PK = {k: proj_points(F, k) for k in range(2, 7) if F.size ** k <= 70000}
            famlist.append(('Segre-Schnitte, k in %s' % sorted(PK), lambda F, r, PK=PK: gen_section(F, r, PK)))
        for fi, (fname, gen) in enumerate(famlist):
            t0 = time.time()
            rng = random.Random(3000 + 17 * fi + len(F.name))
            st = new_stats()
            tg, mt = (sec_target, sec_maxtry) if fname.startswith('Segre') else (target, maxtry)
            tries = 0
            while st['n'] < tg and tries < mt:
                tries += 1
                g = gen(F, rng)
                if g is None:
                    st['reasons']['keine Daten'] += 1
                    continue
                A, B, Vb = g
                study(F, rng, A, B, Vb, 3, pts, planes, 10, st, fname, mod=mod)
                if st['hits']:
                    break
            show_stats(fname, st, '  (Zeit %.1f s)' % (time.time() - t0))
            total[F.name] += st['n']
            rhos.update(st['rho'])
            jall.update(st['J_grid'])
            hits += st['hits']
            if hits:
                return hits, total
    print('  Summe rk rho:', dict(sorted(rhos.items())), ' Summe rk J ueber Rasterebenen:', dict(sorted(jall.items())))
    return hits, total


def grid_kind(F):
    return 'all' if F.size and F.size <= 16 else ('lab4' if F.char == 2 else 'int2')


def part4(Fs, counts):
    print()
    print('Teil 4: sechs Stellen, dim V = 4, u = 1 (eigene Funktionen)')
    hits = 0
    for name, F in Fs.items():
        kind = grid_kind(F)
        pts = grid_points(F, kind)
        planes, npairs = plane_pairs(F, pts)
        t0 = time.time()
        rng = random.Random(4000 + len(F.name))
        st = new_stats()
        tries = 0
        target, maxtry = counts[name]
        while st['n'] < target and tries < maxtry:
            tries += 1
            A, B, Vb = gen_21(F, rng)
            study(F, rng, A, B, Vb, 1, pts, planes, 10, st, '(2,1)')
            if st['hits']:
                break
        show_stats('%s, Raster %s (%d Ebenen)' % (F.name, kind, len(planes)), st, '  (Zeit %.1f s)' % (time.time() - t0))
        hits += st['hits']
        if hits:
            break
    return hits


def main():
    """Optional argument: the parts to run, e.g. 13 for parts 1 and 3 (default: all)."""
    parts = sys.argv[1] if len(sys.argv) > 1 else '1234'
    t_start = time.time()
    if os.path.exists(HITS):
        os.remove(HITS)
    Fs = fields()
    mod = load_old()
    if '1' in parts:
        part1(Fs, mod)
    if '2' in parts:
        ok2 = part2(Fs, mod, {'Q': 6, 'GF(32003)': 20, 'GF(2^4)': 20, 'GF(2^8)': 20})
        print('  Positivkontrolle bestanden:', ok2)
        if not ok2:
            print('Abbruch nach fehlgeschlagener Positivkontrolle.')
            return 2
    if '3' in parts:
        Fs3 = dict(Fs)
        Fs3['GF(3)'] = PrimeField(3)
        Fs3['GF(5)'] = PrimeField(5)
        hits, total = part3(Fs3, {'Q': (10, 60, 0, 0), 'GF(32003)': (60, 200, 0, 0), 'GF(2^4)': (60, 400, 60, 6000),
                                  'GF(2^8)': (60, 200, 0, 0), 'GF(3)': (0, 0, 40, 12000), 'GF(5)': (0, 0, 60, 6000)},
                            mod)
        print('  Lagen je Koerper:', dict(total))
        if hits:
            print('Lage mit rk rho <= 2 gefunden; Daten in', HITS)
            return 3
    if '4' in parts:
        Fs4 = dict(Fs)
        Fs4['GF(2^3)'] = BinaryField(3, 0b1011)
        Fs4['GF(3)'] = PrimeField(3)
        h4 = part4(Fs4, {'Q': (20, 80), 'GF(32003)': (200, 800), 'GF(2^4)': (300, 1500), 'GF(2^8)': (200, 800),
                         'GF(2^3)': (300, 3000), 'GF(3)': (300, 3000)})
        if h4:
            print('System (2,1) mit rk rho <= 2 gefunden; Daten in', HITS)
            return 4
    print()
    print('Gesamtlaufzeit %.0f s' % (time.time() - t_start))
    return 0


if __name__ == '__main__':
    sys.exit(main())
