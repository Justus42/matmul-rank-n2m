"""Frame quantities of a binary <3,2,m> scheme (colours, Omega, theta, sigma, transporters,
syzygies, Koszul syzygies, the mu-map and the group relations Lambda).

Conventions: colours v1=e1, v2=e2, v3=e1+e2, J=[[0,1],[1,0]], l_c(t)=A_t v_c, rho_c(t)=B_t^T J v_c.
Generic colour phi=(1,s), s in GF(2^16); psi=(0,1), det(psi,phi)=1.
"""
import json
import os
import numpy as np
import gf

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", "..", "..", ".."))
DIRS = [HERE, os.path.join(ROOT, "verfahren"), os.path.join(ROOT, "erkundung", "steigung-fuenf", "pappus")]
COL = [(1, 0), (0, 1), (1, 1)]


def load(name):
    for d in DIRS:
        p = os.path.join(d, name)
        if os.path.exists(p):
            with open(p) as fh:
                js = json.load(fh)
            conv = lambda M: np.array([[int(x) & 1 for x in row] for row in M], dtype=np.uint8)
            return js["m"], [(conv(q["u"]), conv(q["v"]), conv(q["w"])) for q in js["products"]]
    raise FileNotFoundError(name)


def dump(m, prods):
    tol = lambda M: [[int(x) for x in row] for row in M]
    return json.dumps({"m": m, "field": "GF(2)", "rank": len(prods),
                       "products": [{"u": tol(A), "v": tol(B), "w": tol(C)} for A, B, C in prods]})


def brent_ok(m, prods):
    T = np.zeros((3, 2, 2, m, 3, m), dtype=np.uint8)
    for A, B, C in prods:
        T ^= (A[:, :, None, None, None, None] & B[None, None, :, :, None, None]
              & C[None, None, None, None, :, :])
    W = np.zeros_like(T)
    for i in range(3):
        for a in range(2):
            for j in range(m):
                W[i, a, a, j, i, j] = 1
    return np.array_equal(T, W)


def independent(prods):
    vecs = np.array([(A[:, :, None, None] & B[None, None, :, :]).reshape(-1) for A, B, C in prods])
    return gf.rank2(vecs) == len(prods)


def lval(A, c):
    return (A[:, 0] * c[0] + A[:, 1] * c[1]) % 2


def rval(B, c):
    return (B[0] * c[1] + B[1] * c[0]) % 2


def lgen(A, s):
    return np.array([int(A[i, 0]) ^ int(gf.mul(int(A[i, 1]), s)) for i in range(3)], dtype=np.int64)


def rgen(B, s):
    return np.array([int(gf.mul(int(B[0, j]), s)) ^ int(B[1, j]) for j in range(B.shape[1])],
                    dtype=np.int64)


def cross_rows(l, rho, m, K=True):
    """Rows of the linear conditions (G rho) x l = 0 in the unknown G (3 x m, index i*m+j)."""
    rows = []
    for k in range(3):
        i1, i2 = (k + 1) % 3, (k + 2) % 3
        row = np.zeros(3 * m, dtype=np.int64)
        if K:
            row[i1 * m:(i1 + 1) * m] ^= gf.mul(rho, l[i2])
            row[i2 * m:(i2 + 1) * m] ^= gf.mul(rho, l[i1])
        else:
            row[i1 * m:(i1 + 1) * m] ^= (rho * l[i2]) & 1
            row[i2 * m:(i2 + 1) * m] ^= (rho * l[i1]) & 1
        rows.append(row)
    return rows


def tens(l, rho, K=True):
    if K:
        return gf.mul(np.asarray(l)[:, None], np.asarray(rho)[None, :]).reshape(-1)
    return ((np.asarray(l)[:, None] * np.asarray(rho)[None, :]) & 1).reshape(-1)


def cross_apply(u, G):
    """[e_u]_x G for a basis vector e_u (u = 0, 1, 2) and G (3 x m)."""
    Y = np.zeros(G.shape, dtype=np.int64)
    e = [0, 0, 0]
    e[u] = 1
    for i in range(3):
        i1, i2 = (i + 1) % 3, (i + 2) % 3
        if e[i1]:
            Y[i] ^= G[i2]
        if e[i2]:
            Y[i] ^= G[i1]
    return Y


def pointcode(l):
    return int(l[0]) | (int(l[1]) << 1) | (int(l[2]) << 2)


class Frame:
    def __init__(self, m, AB, s):
        self.m, self.AB, self.r, self.s = m, AB, len(AB), s
        m3 = 3 * m
        L = [[lval(A, c) for c in COL] for A, B in AB]
        R = [[rval(B, c) for c in COL] for A, B in AB]
        self.L, self.R = L, R
        self.omega = [t for t in range(self.r) if all(L[t][c].any() for c in range(3))]
        self.Yc = [[t for t in range(self.r) if not L[t][c].any()] for c in range(3)]
        Dc = [np.array([tens(L[t][c], R[t][c], K=False) for t in range(self.r)], dtype=np.uint8)
              for c in range(3)]
        self.dimV = gf.rank2(np.concatenate(Dc, axis=1))
        self.dimD = [gf.rank2(D) for D in Dc]
        self.V0rows = np.concatenate(Dc, axis=0)
        self.dimV0 = gf.rank2(self.V0rows)
        self.theta = sum(self.dimD) - self.dimV
        self.s1 = len(self.omega) - (m3 - self.dimV0)
        self.s2 = sum(self.dimD) - self.dimV0
        self.s3 = sum(self.dimV - self.dimD[c] - len(self.Yc[c]) for c in range(3))
        self.lg = [lgen(A, s) for A, B in AB]
        self.rg = [rgen(B, s) for A, B in AB]
        self.Dphi = np.array([tens(self.lg[t], self.rg[t]) for t in range(self.r)])
        self.dimDphi = gf.rank(self.Dphi)
        self.g = self.dimV - self.dimDphi
        self.e0 = self.dimV0 - self.dimDphi
        rows = []
        for t in range(self.r):
            rows += cross_rows(self.lg[t], self.rg[t], m)
        self.Gbasis = gf.nullspace(np.array(rows), m3)
        self.n = len(self.Gbasis)
        rows0 = []
        for t in range(self.r):
            for c in range(3):
                rows0 += cross_rows(L[t][c], R[t][c], m, K=False)
        self.G0basis = gf.nullspace2(np.array(rows0, dtype=np.uint8), m3)
        self.n0 = len(self.G0basis)
        self.Syz = gf.nullspace(self.Dphi, m3)
        self.Kos = self.koszul(self.Gbasis)
        self.dimKos = gf.rank(self.Kos) if len(self.Kos) else 0
        self.hstar = len(self.Syz) - self.dimKos

    def koszul(self, Gs):
        out = [cross_apply(u, np.asarray(G, dtype=np.int64).reshape(3, self.m)).reshape(-1)
               for G in Gs for u in range(3)]
        return np.array(out, dtype=np.int64) if out else np.zeros((0, 3 * self.m), dtype=np.int64)

    def mu(self, Y, psi_col=1):
        """mu_t(Y) = l_psi^T Y rho_phi for all places t (psi = e2 by default)."""
        Ym = np.asarray(Y, dtype=np.int64).reshape(3, self.m)
        out = []
        for t in range(self.r):
            A, B = self.AB[t]
            v = gf.matvec(Ym, self.rg[t])
            val = 0
            for i in range(3):
                if A[i, psi_col]:
                    val ^= int(v[i])
            out.append(val)
        return out

    def relations(self, group=True):
        """Binary x on Omega with all group sums zero (Lambda) or all path sums zero."""
        m = self.m
        cols = []
        for t in self.omega:
            col = []
            for c in range(3):
                l = self.L[t][c]
                if group:
                    v = np.zeros(8 * m, dtype=np.uint8)
                    P = pointcode(l)
                    v[P * m:(P + 1) * m] = self.R[t][c]
                else:
                    v = tens(l, self.R[t][c], K=False)
                col.append(v)
            cols.append(np.concatenate(col))
        return gf.nullspace2(np.array(cols, dtype=np.uint8).T, len(self.omega))

    def Nx(self, x):
        N = np.zeros(3 * self.m, dtype=np.uint8)
        for xi, t in zip(x, self.omega):
            if xi:
                N ^= tens(self.L[t][0], self.R[t][1], K=False)
        return N

    def group_data(self):
        """e_tot (defect of directness of the groups) and l = m - dim span of Omega right values."""
        groups = {}
        for t in self.omega:
            for c in range(3):
                groups.setdefault((pointcode(self.L[t][c]), c), []).append(self.R[t][c])
        etot, allvals = 0, []
        for c in range(3):
            sdim, trows = 0, []
            for (P, cc), vals in groups.items():
                if cc != c:
                    continue
                sdim += gf.rank2(np.array(vals))
                l = np.array([(P >> i) & 1 for i in range(3)], dtype=np.uint8)
                trows += [tens(l, v, K=False) for v in vals]
                allvals += vals
            etot += sdim - (gf.rank2(np.array(trows)) if trows else 0)
        l_ = self.m - (gf.rank2(np.array(allvals)) if allvals else 0)
        return etot, l_

    def pairing_rank(self, Kos, X):
        """rank of the pairing matrix <Kos_i, N(x_j)> over K."""
        if len(Kos) == 0 or len(X) == 0:
            return 0
        Ns = np.array([self.Nx(x) for x in X], dtype=np.int64)
        return gf.rank(gf.matmul(Kos, Ns.T))

    def img_dim(self, X):
        """dim of the image of span(N(x)) in E / D_phi, i.e. b - dim(Lambda_K cap M^perp)."""
        if len(X) == 0:
            return 0
        Ns = np.array([self.Nx(x) for x in X], dtype=np.int64)
        return gf.rank(np.concatenate([self.Dphi, Ns])) - self.dimDphi


def deg1_transporters(F):
    """Binary pairs (G1, G2) with G(phi) = phi1 G1 + phi2 G2 a transporter for every phi:
    G1 colour-1 transporter, G2 colour-2 transporter, G1+G2 colour-3 transporter and the
    coupling l1 x G2 rho1 + l2 x G1 rho2 + l3 x G1 rho3 = 0 at every place."""
    m = F.m
    Z = np.zeros(3 * m, dtype=np.int64)
    rows = []
    for t in range(F.r):
        L, R = F.L[t], F.R[t]
        c0 = cross_rows(L[0], R[0], m, K=False)
        c1 = cross_rows(L[1], R[1], m, K=False)
        c2 = cross_rows(L[2], R[2], m, K=False)
        for k in range(3):
            rows.append(np.concatenate([c0[k], Z]))
            rows.append(np.concatenate([Z, c1[k]]))
            rows.append(np.concatenate([c2[k], c2[k]]))
            rows.append(np.concatenate([(c1[k] ^ c2[k]) & 1, c0[k]]))
    return gf.nullspace2(np.array(rows, dtype=np.uint8), 6 * m)


def split(prods, i, rng, m):
    """Replace product i by two products whose sum is it (left or right factor split)."""
    A, B, C = prods[i]
    if rng.random() < 0.5:
        A1 = np.array([[rng.randrange(2) for _ in range(2)] for _ in range(3)], dtype=np.uint8)
        A2 = A ^ A1
        if not A1.any() or not A2.any():
            return None
        return prods[:i] + [(A1, B, C), (A2, B, C)] + prods[i + 1:]
    B1 = np.array([[rng.randrange(2) for _ in range(m)] for _ in range(2)], dtype=np.uint8)
    B2 = B ^ B1
    if not B1.any() or not B2.any():
        return None
    return prods[:i] + [(A, B1, C), (A, B2, C)] + prods[i + 1:]
