"""Binary <3,2,m> schemes: loading, Brent check, splittings, and the frame of a generic colour.

Conventions as in erkundung/a10-a12/fable-beweisarchitektur.md, section 1:
colours v1 = e1, v2 = e2, v3 = e1 + e2, J = [[0,1],[1,0]],
l_c(t) = A_t v_c (a vector of F_2^3, coded 0..7), rho_c(t) = B_t^T J v_c (a bit vector of length m).
Generic colour phi = (1, s) with s in GF(2^16): l_phi = l_1 + s l_2, rho_phi = rho_1 + s rho_2.
A 3 x m matrix over K is a list of length 3m with index i*m + j; over F_2 it is an int with bit i*m + j.
"""
import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

import gfk

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.normpath(os.path.join(HERE, "..", "..", "..", ".."))
DIRS = [os.path.join(ROOT, "verfahren"),
        os.path.join(ROOT, "erkundung", "steigung-fuenf", "pappus"),
        os.path.join(ROOT, "erkundung", "moonshots", "claude", "opus-vh-ersparnis-eins")]
HK = ["3x2x5-r25-hk71.json", "3x2x6-r30-hk71.json", "3x2x7-r35-hk71.json", "3x2x8-r40-hk71.json"]
BLOCKS = ["3x2x16-r79-gf2.json", "3x2x16-r79-gf2-codex.json", "3x2x17-r84-gf2.json", "3x2x18-r89-gf2.json"]
WITNESS = "zeuge-verdreht.json"
COLOURS = [(1, 0), (0, 1), (1, 1)]


def load(name):
    path = next(p for p in (os.path.join(d, name) for d in DIRS) if os.path.exists(p))
    with open(path) as fh:
        d = json.load(fh)
    conv = lambda M: [[int(x) & 1 for x in row] for row in M]
    return d["m"], [(conv(p["u"]), conv(p["v"]), conv(p["w"])) for p in d["products"]]


def brent_ok(m, prods):
    """Checks sum_t A_t (x) B_t (x) C_t = <3,2,m> over F_2 (all 36 m^2 entries)."""
    acc = {}
    for A, B, C in prods:
        cbits = [(i2, j2) for i2 in range(3) for j2 in range(m) if C[i2][j2]]
        for i in range(3):
            for a in range(2):
                if not A[i][a]:
                    continue
                for b in range(2):
                    for j in range(m):
                        if B[b][j]:
                            for (i2, j2) in cbits:
                                key = (i, a, b, j, i2, j2)
                                acc[key] = acc.get(key, 0) ^ 1
    ones = {key for key, v in acc.items() if v}
    want = {(i, a, a, j, i, j) for i in range(3) for a in range(2) for j in range(m)}
    return ones == want


def independent(m, prods):
    vecs = []
    for A, B, C in prods:
        v = 0
        for i in range(3):
            for a in range(2):
                if A[i][a]:
                    for b in range(2):
                        for j in range(m):
                            if B[b][j]:
                                v |= 1 << (((i * 2 + a) * 2 + b) * m + j)
        vecs.append(v)
    return gfk.rank2(vecs) == len(prods)


def split_right(m, prods, i, mask):
    """Replace product i = (A, B, C) by (A, B', C) and (A, B + B', C); B' has the bits of mask."""
    A, B, C = prods[i]
    B1 = [[(mask >> (b * m + j)) & 1 for j in range(m)] for b in range(2)]
    B2 = [[B[b][j] ^ B1[b][j] for j in range(m)] for b in range(2)]
    return prods[:i] + [(A, B1, C), (A, B2, C)] + prods[i + 1:]


def split_left(m, prods, i, mask):
    """Replace product i = (A, B, C) by (A', B, C) and (A + A', B, C); A' has the bits of mask."""
    A, B, C = prods[i]
    A1 = [[(mask >> (r * 2 + a)) & 1 for a in range(2)] for r in range(3)]
    A2 = [[A[r][a] ^ A1[r][a] for a in range(2)] for r in range(3)]
    return prods[:i] + [(A1, B, C), (A2, B, C)] + prods[i + 1:]


def lval(A, c):
    v = COLOURS[c]
    return sum((((A[i][0] & v[0]) ^ (A[i][1] & v[1])) << i) for i in range(3))


def rval(B, c, m):
    v = COLOURS[c]
    w = (v[1], v[0])
    return sum((((B[0][j] & w[0]) ^ (B[1][j] & w[1])) << j) for j in range(m))


def tens2(l, rho, m):
    out = 0
    for i in range(3):
        if (l >> i) & 1:
            out |= rho << (i * m)
    return out


def cross_rows(l, rho, m):
    """Rows of the conditions (G rho) x l = 0 in the unknown G (3 x m) over K; l, rho are lists."""
    rows = []
    for k in range(3):
        i1, i2 = (k + 1) % 3, (k + 2) % 3
        row = [0] * (3 * m)
        for j in range(m):
            if rho[j]:
                row[i1 * m + j] ^= gfk.mul(rho[j], l[i2])
                row[i2 * m + j] ^= gfk.mul(rho[j], l[i1])
        rows.append(row)
    return rows


def cross_apply(u, G, m):
    """[e_u]_x G as a 3 x m matrix (list of length 3m); characteristic 2, so signs do not matter."""
    Y = [0] * (3 * m)
    for i in range(3):
        i1, i2 = (i + 1) % 3, (i + 2) % 3
        if u == i1:
            for j in range(m):
                Y[i * m + j] ^= G[i2 * m + j]
        if u == i2:
            for j in range(m):
                Y[i * m + j] ^= G[i1 * m + j]
    return Y


class Frame:
    """All frame numbers of a scheme at the colour phi = (1, s)."""

    def __init__(self, m, prods, s):
        self.m, self.r, self.s = m, len(prods), s
        self.L = [[lval(A, c) for c in range(3)] for A, B, C in prods]
        self.R = [[rval(B, c, m) for c in range(3)] for A, B, C in prods]
        self.C = [sum(C[i][j] << (i * m + j) for i in range(3) for j in range(m)) for A, B, C in prods]
        self.omega = [t for t in range(self.r) if all(self.L[t])]
        self.k = 5 * m - self.r
        Dc = [[tens2(self.L[t][c], self.R[t][c], m) for t in range(self.r)] for c in range(3)]
        self.dimD = [gfk.rank2(d) for d in Dc]
        self.V0 = list(gfk.echelon2(Dc[0] + Dc[1] + Dc[2]).values())
        self.dimV = gfk.rank2([Dc[0][t] | (Dc[1][t] << (3 * m)) | (Dc[2][t] << (6 * m)) for t in range(self.r)])
        self.theta = sum(self.dimD) - self.dimV
        self.sigma3 = sum(self.dimV - self.dimD[c] - sum(1 for t in range(self.r) if not self.L[t][c])
                          for c in range(3))
        self.straight = len(self.omega) == 6 * m - self.r
        om = set(self.omega)
        zY = [Dc[0][t] | (Dc[1][t] << (3 * m)) | (Dc[2][t] << (6 * m)) for t in range(self.r) if t not in om]
        self.u = self.dimV - gfk.rank2(zY)
        # generic colour
        self.lg = [[((l1 >> i) & 1) ^ (s if (l2 >> i) & 1 else 0) for i in range(3)]
                   for (l1, l2, l3) in self.L]
        self.rg = [[((r1 >> j) & 1) ^ (s if (r2 >> j) & 1 else 0) for j in range(m)]
                   for (r1, r2, r3) in self.R]
        self.Dphi = [[gfk.mul(self.lg[t][i], self.rg[t][j]) for i in range(3) for j in range(m)]
                     for t in range(self.r)]
        self.Syz = gfk.nullspace(self.Dphi, 3 * m)
        self.dimDphi = 3 * m - len(self.Syz)
        self.g = self.dimV - self.dimDphi
        rows = []
        for t in range(self.r):
            rows += cross_rows(self.lg[t], self.rg[t], m)
        self.G = gfk.nullspace(rows, 3 * m)
        self.n = len(self.G)
        self.Kos = [cross_apply(u, G, m) for G in self.G for u in range(3)]
        self.dimKos = gfk.rank(self.Kos, 3 * m)
        self.s_def = 3 * self.n - self.dimKos
        self.hstar = len(self.Syz) - self.dimKos

    def net_rows(self, l, space=None):
        """Matrix of rho -> (l^T Y rho)_Y for Y in a basis of the syzygies (default) or in `space`."""
        m = self.m
        rows = []
        for Y in (self.Syz if space is None else space):
            row = [0] * m
            for i in range(3):
                if l[i]:
                    for j in range(m):
                        if Y[i * m + j]:
                            row[j] ^= gfk.mul(l[i], Y[i * m + j])
            rows.append(row)
        return rows

    def kernel_dim(self, l, space=None):
        return self.m - gfk.rank(self.net_rows(l, space), self.m)

    def kernel_dim_y(self, l):
        """dim {rho : l^T C_t rho = 0 for all Omega places t}: the relation of l rho^T lives on Y."""
        m = self.m
        rows = [[(l[0] if (self.C[t] >> j) & 1 else 0) ^ (l[1] if (self.C[t] >> (m + j)) & 1 else 0)
                 ^ (l[2] if (self.C[t] >> (2 * m + j)) & 1 else 0) for j in range(m)] for t in self.omega]
        return m - gfk.rank(rows, m)
