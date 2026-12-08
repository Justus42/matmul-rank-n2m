"""Shared GF(2) tools for the block core m = 24, l = 25 and the conic-frame tests.

Conventions (as in erkundung/abflachung-bloecke/allgemein):
  A_t in K^{3x2}, B_t in K^{2xm}, C_t in K^{mx3}; block equations B_u C_t A_u = delta_tu I_2.
  A term of an algorithm for <3,2,m> is (alpha, beta, gamma) with alpha 3x2, beta 2xm,
  gamma 3xm; Brent: sum_s alpha[i][a] beta[b][k] gamma[h][q] = [a==b][i==h][k==q].
  A rank-2 block t has gamma_t = C_t^T.
Vectors of K^{6m} use the index (i, b, k) -> i*2m + b*m + k and are stored as Python ints
(bit j = coordinate j).  A column x (x) B has entries x_i B[b][k]; a row y (x) C has entries
y_b C[k][i]; their dot product is y^T B C x.
"""

import ast
from itertools import product


# ---------------------------------------------------------------- GF(2) basics

def popcount(v):
    return bin(v).count("1")


class Basis:
    """Incremental GF(2) row echelon basis keyed by leading bit."""

    def __init__(self, vecs=()):
        self.piv = {}
        for v in vecs:
            self.add(v)

    def reduce(self, v):
        while v:
            h = v.bit_length() - 1
            p = self.piv.get(h)
            if p is None:
                return v
            v ^= p
        return 0

    def add(self, v):
        v = self.reduce(v)
        if v:
            self.piv[v.bit_length() - 1] = v
            return True
        return False

    def contains(self, v):
        return self.reduce(v) == 0

    def dim(self):
        return len(self.piv)

    def vectors(self):
        return list(self.piv.values())


def rank(vecs):
    return Basis(vecs).dim()


def nullspace(rows, ncols):
    """Basis (ints) of {z in GF(2)^ncols : <row, z> = 0 for all rows}."""
    piv_rows = []  # fully reduced rows with pivot columns
    pivcols = []
    for r in rows:
        for pr, pc in zip(piv_rows, pivcols):
            if r >> pc & 1:
                r ^= pr
        if r == 0:
            continue
        pc = (r & -r).bit_length() - 1
        for idx in range(len(piv_rows)):
            if piv_rows[idx] >> pc & 1:
                piv_rows[idx] ^= r
        piv_rows.append(r)
        pivcols.append(pc)
    pivset = set(pivcols)
    basis = []
    for f in range(ncols):
        if f in pivset:
            continue
        z = 1 << f
        for pr, pc in zip(piv_rows, pivcols):
            if pr >> f & 1:
                z |= 1 << pc
        basis.append(z)
    return basis


def solve(rows, rhs, ncols):
    """Solve <rows[e], z> = rhs[e]. Returns (particular, nullspace basis) or None."""
    aug = [r | (b << ncols) for r, b in zip(rows, rhs)]
    piv_rows, pivcols = [], []
    for r in aug:
        for pr, pc in zip(piv_rows, pivcols):
            if r >> pc & 1:
                r ^= pr
        low = r & ((1 << ncols) - 1)
        if low == 0:
            if r:
                return None
            continue
        pc = (low & -low).bit_length() - 1
        for idx in range(len(piv_rows)):
            if piv_rows[idx] >> pc & 1:
                piv_rows[idx] ^= r
        piv_rows.append(r)
        pivcols.append(pc)
    z = 0
    for pr, pc in zip(piv_rows, pivcols):
        if pr >> ncols & 1:
            z |= 1 << pc
    return z, nullspace([r & ((1 << ncols) - 1) for r in piv_rows], ncols)


def span_elements(basis):
    """All 2^d elements of the span (including 0)."""
    out = [0]
    for b in basis:
        out += [v ^ b for v in out]
    return out


# ---------------------------------------------------------------- matrices (lists of 0/1)

def mat_mul(a, b):
    return [[sum(a[i][k] & b[k][j] for k in range(len(b))) & 1 for j in range(len(b[0]))]
            for i in range(len(a))]


def mat_T(a):
    return [list(r) for r in zip(*a)]


def zeros(r, c):
    return [[0] * c for _ in range(r)]


def mat_inv(a):
    n = len(a)
    aug = [list(a[i]) + [int(i == j) for j in range(n)] for i in range(n)]
    for c in range(n):
        p = next(i for i in range(c, n) if aug[i][c])
        aug[c], aug[p] = aug[p], aug[c]
        for i in range(n):
            if i != c and aug[i][c]:
                aug[i] = [x ^ y for x, y in zip(aug[i], aug[c])]
    return [row[n:] for row in aug]


def vec_mat(a):
    """Row-major bit vector of a matrix."""
    out, pos = 0, 0
    for row in a:
        for x in row:
            if x & 1:
                out |= 1 << pos
            pos += 1
    return out


def unvec(v, r, c):
    return [[v >> (i * c + j) & 1 for j in range(c)] for i in range(r)]


E2 = ([[1, 0], [0, 0]], [[0, 1], [0, 0]], [[0, 0], [1, 0]], [[0, 0], [0, 1]])
SL2 = ([[1, 0], [0, 1]], [[0, 1], [0, 0]], [[0, 0], [1, 0]])  # spans sl_2 over F_2 (I in sl_2)


# ---------------------------------------------------------------- input data

def load_w0_cores(path):
    lines = open(path).read().splitlines()
    cores, i = [], 0
    while i < len(lines):
        if lines[i].startswith("dim W_0=11"):
            blocks = []
            for k in range(6):
                a, b, c = ast.literal_eval(lines[i + 1 + k])
                blocks.append(([list(r) for r in a], [list(r) for r in b], [list(r) for r in c]))
            cores.append(blocks)
            i += 7
        else:
            i += 1
    return cores


# ---------------------------------------------------------------- core checks

def block_equations_ok(A, B, C):
    l = len(A)
    for t, u in product(range(l), repeat=2):
        if mat_mul(mat_mul(B[u], C[t]), A[u]) != [[int(t == u), 0], [0, int(t == u)]]:
            return False
    return True


def trace_space(A, B, Zs):
    """Bit vectors (3 x m, row-major) of A_u Z B_u for all u and Z in Zs."""
    return [vec_mat(mat_mul(mat_mul(a, z), b)) for a, b in zip(A, B) for z in Zs]


def solve_C(A, B, m):
    """Solve B_u C_t A_u = delta I_2 for all t; C_t as m x 3. Returns list or None, nullity."""
    l = len(A)
    # unknown C[k][i] at bit k*3+i ; equation (z, z') of block u: sum_{k,i} B_u[z][k] C[k][i] A_u[i][z']
    rows = []
    for u in range(l):
        for z, zp in product(range(2), repeat=2):
            r = 0
            for k in range(m):
                if B[u][z][k]:
                    for i in range(3):
                        if A[u][i][zp]:
                            r ^= 1 << (k * 3 + i)
            rows.append((u, z, zp, r))
    Cs, nullity = [], None
    for t in range(l):
        rhs = [int(u == t and z == zp) for u, z, zp, _ in rows]
        sol = solve([r for *_, r in rows], rhs, 3 * m)
        if sol is None:
            return None, None
        z0, ns = sol
        nullity = len(ns)
        Cs.append(unvec(z0, m, 3))
    return Cs, nullity


# ---------------------------------------------------------------- 6m vectors

def idx(m, i, b, k):
    return i * 2 * m + b * m + k


def col_vec(m, x, Bm):
    v = 0
    for i in range(3):
        if x[i]:
            for b in range(2):
                for k in range(m):
                    if Bm[b][k]:
                        v |= 1 << idx(m, i, b, k)
    return v


def row_vec(m, y, Cm):
    v = 0
    for b in range(2):
        if y[b]:
            for k in range(m):
                for i in range(3):
                    if Cm[k][i]:
                        v |= 1 << idx(m, i, b, k)
    return v


def kernel_columns(A, B, m):
    return [col_vec(m, [A[u][i][z] for i in range(3)], B[u]) for u in range(len(A)) for z in range(2)]


def kernel_rows(C, m):
    return [row_vec(m, [int(z == 0), int(z == 1)], C[t]) for t in range(len(C)) for z in range(2)]


def dot(a, b):
    return popcount(a & b) & 1


# ---------------------------------------------------------------- Brent check (independent)

def brent_ok(m, terms):
    """terms: list of (alpha 3x2, beta 2xm, gamma 3xm). Direct check of all (6m)^2... equations."""
    # T[(i,a),(b,k),(h,q)] ; compare to [a==b][i==h][k==q]
    acc = {}
    for al, be, ga in terms:
        Aset = [(i, a) for i in range(3) for a in range(2) if al[i][a]]
        Bset = [(b, k) for b in range(2) for k in range(m) if be[b][k]]
        Gset = [(h, q) for h in range(3) for q in range(m) if ga[h][q]]
        for p1 in Aset:
            for p2 in Bset:
                for p3 in Gset:
                    key = (p1, p2, p3)
                    acc[key] = acc.get(key, 0) ^ 1
    target = {((i, a), (a, k), (i, k)) for i in range(3) for a in range(2) for k in range(m)}
    ones = {k for k, v in acc.items() if v}
    return ones == target, len(ones ^ target)


def proj_points(n):
    """Points of P^{n-1}(F_2) as 0/1 lists."""
    return [[(v >> j) & 1 for j in range(n)] for v in range(1, 1 << n)]
