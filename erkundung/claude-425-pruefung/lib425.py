"""Helpers for the <4,2,5> checks: parsing schemes from the FMM catalogue
(maple 'tensor' files), exact Brent check, conversion between formats,
linear algebra modulo a prime, and the generic slice a, b, W of the repo files.

Conventions (as in erkundung/chatgpt-425-dreierkette.md):
  X Y = sum_t alpha_t(X) beta_t(Y) C_t,  X: n x 2, Y: 2 x m, C_t: n x m,
  a(x)_t = alpha_t(x p), b(y)_t = beta_t(v y^T), p = (1, z), v = (-z, 1)^T.
A scheme is stored as a list of triads (U, V, Wm) of the trilinear form
  tr(X Y Z) = sum_t <U_t, X> <V_t, Y> <Wm_t, Z>,  Z: m x n,
so alpha_t(X) = <U_t, X>, beta_t(Y) = <V_t, Y>, C_t = Wm_t^T.
"""
import bz2
import hashlib
import os
import random
import re
import urllib.request
from fractions import Fraction

P = 2**31 - 1  # prime modulus for randomized exact checks

# ---------------------------------------------------------------- parsing

def fetch(url, cache_dir):
    os.makedirs(cache_dir, exist_ok=True)
    fn = os.path.join(cache_dir, url.rsplit('/', 1)[-1])
    if not os.path.exists(fn):
        with urllib.request.urlopen(url, timeout=60) as r:
            data = r.read()
        with open(fn, 'wb') as f:
            f.write(data)
    raw = open(fn, 'rb').read()
    return raw, hashlib.sha256(raw).hexdigest()


def parse_maple_tensor(text):
    """Return (dims (a,b,c), list of triads of Fraction matrices)."""
    def mat(s):
        rows = re.findall(r'\[([^\[\]]*)\]', s)
        return [[Fraction(v) for v in row.split(',')] for row in rows]
    body = text[text.index('TriadSet('):]
    mats = re.findall(r'Matrix\((\d+), (\d+), (\[\[.*?\]\])\)', body)
    assert len(mats) % 3 == 0
    triads = []
    for i in range(0, len(mats), 3):
        triads.append(tuple(mat(mats[i + k][2]) for k in range(3)))
    a, b = int(mats[0][0]), int(mats[0][1])
    c = int(mats[1][1])
    return (a, b, c), triads


def T(M):
    return [list(r) for r in zip(*M)]


def brent_defect(dims, triads):
    """Exact check of tr(XYZ) = sum <U,X><V,Y><W,Z> for X: a x b, Y: b x c,
    Z: c x a.  Returns the number of violated coefficient equations."""
    a, b, c = dims
    bad = 0
    for i in range(a):
        for j in range(b):
            for j2 in range(b):
                for k in range(c):
                    for k2 in range(c):
                        for i2 in range(a):
                            want = 1 if (j == j2 and k == k2 and i == i2) else 0
                            s = sum(U[i][j] * V[j2][k] * Wm[k2][i2] for U, V, Wm in triads)
                            if s != want:
                                bad += 1
    return bad


def cyclic(dims, triads):
    """tr(XYZ) = tr(YZX): format (a,b,c) -> (b,c,a)."""
    a, b, c = dims
    return (b, c, a), [(V, Wm, U) for U, V, Wm in triads]


def transpose(dims, triads):
    """tr(XYZ) = tr(Z^T Y^T X^T): format (a,b,c) -> (a,c,b)."""
    a, b, c = dims
    return (a, c, b), [(T(Wm), T(V), T(U)) for U, V, Wm in triads]


def to_format(dims, triads, target):
    """Bring a scheme to the target format by cyclic shifts and transposition."""
    cand = [(dims, triads)]
    for _ in range(2):
        d, t = cand[-1]
        cand.append(cyclic(d, t))
    cand += [transpose(d, t) for d, t in cand]
    for d, t in cand:
        if d == tuple(target):
            return d, t
    raise ValueError('no permutation reaches target')


def denominators(triads):
    den = 1
    for tr in triads:
        for M in tr:
            for row in M:
                for v in row:
                    den = den * v.denominator // __import__('math').gcd(den, v.denominator)
    return den


# ---------------------------------------------------------- mod p algebra

def inv(x, p=P):
    return pow(x % p, p - 2, p)


def fr(v, p=P):
    v = Fraction(v)
    return v.numerator % p * inv(v.denominator, p) % p


def rref(M, p=P):
    """Row reduce a list-of-lists matrix mod p. Returns (R, pivots)."""
    M = [[x % p for x in row] for row in M]
    rows = len(M)
    cols = len(M[0]) if rows else 0
    piv = []
    r = 0
    for c in range(cols):
        k = next((i for i in range(r, rows) if M[i][c]), None)
        if k is None:
            continue
        M[r], M[k] = M[k], M[r]
        iv = inv(M[r][c], p)
        M[r] = [x * iv % p for x in M[r]]
        for i in range(rows):
            if i != r and M[i][c]:
                f = M[i][c]
                Mr = M[r]
                M[i] = [(x - f * y) % p for x, y in zip(M[i], Mr)]
        piv.append(c)
        r += 1
        if r == rows:
            break
    return M[:r], piv


def rank(M, p=P):
    if not M or not M[0]:
        return 0
    return len(rref(M, p)[1])


def nullspace(M, p=P):
    """Basis of {x : M x = 0} (M given as rows)."""
    cols = len(M[0])
    R, piv = rref(M, p)
    free = [c for c in range(cols) if c not in piv]
    basis = []
    for f in free:
        x = [0] * cols
        x[f] = 1
        for i, c in enumerate(piv):
            x[c] = (-R[i][f]) % p
        basis.append(x)
    return basis


def cols_to_rows(cols):
    """Matrix given by a list of column vectors -> list of rows."""
    return [list(r) for r in zip(*cols)]


def span_rank(vectors, p=P):
    vectors = [v for v in vectors]
    if not vectors:
        return 0
    return rank(vectors, p)


# ---------------------------------------------------------- generic slice

class Slice:
    """Generic slice of a <n,2,m> scheme at the inner point z (mod p)."""

    def __init__(self, n, m, triads, z, p=P):
        self.n, self.m, self.p, self.z = n, m, p, z
        self.r = len(triads)
        self.U = [[[fr(v, p) for v in row] for row in t[0]] for t in triads]  # n x 2
        self.V = [[[fr(v, p) for v in row] for row in t[1]] for t in triads]  # 2 x m
        self.C = [T([[fr(v, p) for v in row] for row in t[2]]) for t in triads]  # n x m
        # linear forms A_t in X^*, B_t in Y^*
        self.A = [[(U[i][0] + z * U[i][1]) % p for i in range(n)] for U in self.U]
        self.B = [[(-z * V[0][k] + V[1][k]) % p for k in range(m)] for V in self.V]
        # derivatives w.r.t. z of the slice maps (for (8))
        self.Adot = [[U[i][1] % p for i in range(n)] for U in self.U]
        self.Bdot = [[(-V[0][k]) % p for k in range(m)] for V in self.V]

    def a(self, x):
        p = self.p
        return [sum(At[i] * x[i] for i in range(self.n)) % p for At in self.A]

    def b(self, y):
        p = self.p
        return [sum(Bt[k] * y[k] for k in range(self.m)) % p for Bt in self.B]

    def W(self, c):
        p = self.p
        out = [[0] * self.m for _ in range(self.n)]
        for t, ct in enumerate(c):
            if ct:
                Ct = self.C[t]
                for i in range(self.n):
                    for k in range(self.m):
                        out[i][k] = (out[i][k] + ct * Ct[i][k]) % p
        return out

    def Wmatrix(self):
        """rows: the n*m output coordinates, columns: the r products."""
        return [[self.C[t][i][k] for t in range(self.r)]
                for i in range(self.n) for k in range(self.m)]


def had(u, v, p=P):
    return [x * y % p for x, y in zip(u, v)]


def rand_vec(k, p=P, rng=random):
    return [rng.randrange(p) for _ in range(k)]


def unit_vec(k, i):
    e = [0] * k
    e[i] = 1
    return e
