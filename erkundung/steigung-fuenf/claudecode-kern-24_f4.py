"""F_4 linear algebra by realification over F_2, and the linear tests of the conic frame over F_4.

An F_4 element is 0..3 with bit 0 = real part, bit 1 = omega part (omega^2 = omega + 1).
An F_4 vector of length n is stored as a Python int of 2n bits: bit j = real part of coord j,
bit n + j = omega part of coord j.  F_4-spans are F_2-spans closed under omega.
"""

import importlib.util
from itertools import product
from pathlib import Path

HERE = Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location("k24lib", HERE / "claudecode-kern-24_lib.py")
L = importlib.util.module_from_spec(spec)
spec.loader.exec_module(L)

MUL = [[0, 0, 0, 0], [0, 1, 2, 3], [0, 2, 3, 1], [0, 3, 1, 2]]
INV = [None, 1, 3, 2]
W = 2  # omega
ELEMS = (0, 1, 2, 3)


def fmul(a, b):
    return MUL[a][b]


def pack(vals):
    n = len(vals)
    v = 0
    for j, a in enumerate(vals):
        if a & 1:
            v |= 1 << j
        if a & 2:
            v |= 1 << (n + j)
    return v


def unpack(v, n):
    return [(v >> j & 1) | ((v >> (n + j) & 1) << 1) for j in range(n)]


def mul_omega(v, n):
    mask = (1 << n) - 1
    a, b = v & mask, (v >> n) & mask
    return b | ((a ^ b) << n)


def scale(v, c, n):
    if c == 0:
        return 0
    if c == 1:
        return v
    w = mul_omega(v, n)
    return w if c == 2 else mul_omega(w, n)


class Basis4:
    def __init__(self, n, vecs=()):
        self.n = n
        self.b = L.Basis()
        for v in vecs:
            self.add(v)

    def add(self, v):
        if self.b.add(v):
            self.b.add(mul_omega(v, self.n))
            return True
        return False

    def contains(self, v):
        return self.b.contains(v)

    def dim(self):
        return self.b.dim() // 2


def rank4(vecs, n):
    return Basis4(n, vecs).dim()


def dot4(u, v, n):
    mask = (1 << n) - 1
    a, b = u & mask, u >> n
    c, d = v & mask, v >> n
    re = L.popcount((a & c) ^ (b & d)) & 1
    om = L.popcount((a & d) ^ (b & c) ^ (b & d)) & 1
    return re | (om << 1)


def nullspace4(rows, n):
    """F_4-basis of {z : sum_i r_i z_i = 0 for all rows}."""
    mask = (1 << n) - 1
    eqs = []
    for r in rows:
        c, d = r & mask, r >> n
        eqs.append(c | (d << n))
        eqs.append(d | ((c ^ d) << n))
    ns2 = L.nullspace(eqs, 2 * n)
    out, bb = [], Basis4(n)
    for v in ns2:
        if bb.add(v):
            out.append(v)
    assert 2 * len(out) == len(ns2)
    return out


def span4_elements(basis, n):
    out = [0]
    for b in basis:
        new = []
        for c in (1, 2, 3):
            sb = scale(b, c, n)
            new += [v ^ sb for v in out]
        out += new
    return out


def proj_points4(k):
    """Normalized points of P^{k-1}(F_4): first nonzero coordinate equal to 1."""
    pts = []
    for v in product(ELEMS, repeat=k):
        nz = [a for a in v if a]
        if nz and nz[0] == 1:
            pts.append(list(v))
    return pts


# ------------------------------------------------------------------ 6m vectors over F_4

def idx(m, i, b, k):
    return i * 2 * m + b * m + k


def col_vec4(m, x, Bm):
    vals = [0] * (6 * m)
    for i, b, k in product(range(3), range(2), range(m)):
        vals[idx(m, i, b, k)] = fmul(x[i], Bm[b][k])
    return pack(vals)


def row_vec4(m, y, Cm):
    vals = [0] * (6 * m)
    for i, b, k in product(range(3), range(2), range(m)):
        vals[idx(m, i, b, k)] = fmul(y[b], Cm[k][i])
    return pack(vals)


def mat_mul4(a, b):
    out = []
    for i in range(len(a)):
        row = []
        for j in range(len(b[0])):
            s = 0
            for k in range(len(b)):
                s ^= MUL[a[i][k]][b[k][j]]
            row.append(s)
        out.append(row)
    return out


def linear_tests4(A, B, C, m):
    """Same quantities as linear_tests over F_2, now over F_4. Returns dict and the subspaces."""
    l = len(A)
    n = 6 * m
    L0 = [col_vec4(m, [A[u][i][z] for i in range(3)], B[u]) for u in range(l) for z in range(2)]
    R0 = [row_vec4(m, [int(z == 0), int(z == 1)], C[t]) for t in range(l) for z in range(2)]
    out = {"gram": all(dot4(R0[a], L0[b], n) == int(a == b) for a in range(2 * l) for b in range(2 * l))}
    out["dim_kerR0"] = len(nullspace4(R0, n))
    E = {}
    for x in proj_points4(3):
        Sx = [pack([MUL[C[t][k][0]][x[0]] ^ MUL[C[t][k][1]][x[1]] ^ MUL[C[t][k][2]][x[2]]
                              for k in range(m)]) for t in range(l)]
        perp = nullspace4(Sx, m)
        E[tuple(x)] = (rank4(Sx, m), perp)
    colsp = Basis4(n)
    Pvec = {}
    for x, (rk, perp) in E.items():
        vecs = []
        for bv in perp:
            bl = unpack(bv, m)
            for z in range(2):
                Bm = [[0] * m, [0] * m]
                Bm[z] = bl
                vecs.append(col_vec4(m, list(x), Bm))
        Pvec[x] = vecs
        for v in vecs:
            colsp.add(v)
    out["col_span"] = colsp.dim()
    Fy, rowsp, Rvec = {}, Basis4(n), {}
    out["rows"] = {}
    for y in proj_points4(2):
        w = [y[1], y[0]]  # y . w = y0 y1 + y1 y0 = 0 in char 2
        yB = [[MUL[y[0]][B[u][0][k]] ^ MUL[y[1]][B[u][1][k]] for k in range(m)] for u in range(l)]
        Q, Wy = [], []
        for u in range(l):
            for j in range(2):
                col = [A[u][i][j] for i in range(3)]
                Q.append(pack([MUL[col[i]][yB[u][k]] for i in range(3) for k in range(m)]))
            aw = [MUL[A[u][i][0]][w[0]] ^ MUL[A[u][i][1]][w[1]] for i in range(3)]
            Wy.append(pack([MUL[aw[i]][yB[u][k]] for i in range(3) for k in range(m)]))
        ns = nullspace4(Q, 3 * m)
        Fy[tuple(y)] = ns
        vecs = []
        for v in ns:
            Ct = unpack(v, 3 * m)  # C^T row-major (i, k)
            Cm = [[Ct[i * m + k] for i in range(3)] for k in range(m)]
            vecs.append(row_vec4(m, y, Cm))
        Rvec[tuple(y)] = vecs
        for v in vecs:
            rowsp.add(v)
        out["rows"]["".join(map(str, y))] = {"rank_Lambda_y": rank4(Q, 3 * m), "dim_F_y": len(ns),
                                             "dim_W_y": rank4(Wy, 3 * m)}
    out["row_span"] = rowsp.dim()
    out["E_x"] = {"".join(map(str, x)): (rk, 2 * len(p)) for x, (rk, p) in E.items()}
    out["req"] = 6 * m - 2 * l
    return out, Pvec, Rvec
