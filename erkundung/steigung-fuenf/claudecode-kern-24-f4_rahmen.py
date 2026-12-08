"""Frame data over F_4 in intrinsic coordinates (shared module, no own call).

For an exact block core (A_t, B_t, C_t) with Delta_A = 0 (Fable 1.1-1.4):
  X = S^perp in K^{3 x m}, d = dim X, V = K^2 (x) X with coordinates (a, b) in K^{2d},
  where a column x (x) B (rows b_0, b_1 of B) is v = (x b_0, x b_1).
  y-contraction kappa_y(a, b) = y_0 a + y_1 b in X.
  P_x = { (x b_0, x b_1) : b_0, b_1 in E'_x },  E'_x = { b in K^m : x b in X }   (pure columns)
  W_y = span{ A_t w_y y B_t },  Z_y = kappa_y^{-1}(W_y),  R_y = Z_y^perp in V^*     (pure rows)
A conic frame is a basis (c_s) of V with c_s in some P_x whose dual basis (d_s) has d_s in some R_y.
This is Fable 1.4 (i)-(iii) with c-bar_s = d_s; see the report, section 1.
"""

import importlib.util
import json
from itertools import product
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]


def load(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


G = load("gf4", HERE / "claudecode-kern-24-f4_gf4.py")
L = load("k24lib", HERE / "claudecode-kern-24_lib.py")


class Frame:
    def __init__(self, A, B, C, m, name=""):
        self.name = name
        self.A = [np.array(a, dtype=np.uint8) for a in A]  # 3 x 2
        self.B = [np.array(b, dtype=np.uint8) for b in B]  # 2 x m
        self.C = [np.array(c, dtype=np.uint8) for c in C]  # m x 3
        self.m = m
        self.l = len(A)
        n3 = 3 * m
        # S rows: C_t^T row-major (i, k); pairing tr(C N) = sum C[k][i] N[i][k]
        self.S = np.array([c.T.reshape(-1) for c in self.C], dtype=np.uint8)
        R, piv = G.rref(self.S)
        assert len(piv) == self.l
        self.free = [c for c in range(n3) if c not in set(piv)]
        self.d = len(self.free)
        self.Xb = G.nullspace(self.S)  # rows, identity on free columns
        assert self.Xb.shape[0] == self.d
        self.n = 2 * self.d
        self.xpts = G.proj_points(3)
        self.ypts = G.proj_points(2)
        self._build()

    # coordinates -----------------------------------------------------------
    def xcoord(self, N):
        """3m-vector in X -> K^d coordinates (checks membership)."""
        c = N[self.free]
        assert np.array_equal(G.matmul(c.reshape(1, -1), self.Xb)[0], N), "not in X"
        return c

    def in_X(self, N):
        return not G.matmul(self.S, N.reshape(-1, 1)).any()

    def col(self, x, Bm):
        """Coordinates in V of the column x (x) B."""
        x = np.asarray(x, dtype=np.uint8)
        Bm = np.asarray(Bm, dtype=np.uint8)
        a = G.MUL[x[:, None], Bm[0][None, :]].reshape(-1)
        b = G.MUL[x[:, None], Bm[1][None, :]].reshape(-1)
        return np.concatenate([self.xcoord(a), self.xcoord(b)])

    def kappa(self, y, v):
        d = self.d
        return G.MUL[y[0]][v[:d]] ^ G.MUL[y[1]][v[d:]]

    # build P_x, W_y, Z_y, R_y ---------------------------------------------
    def _build(self):
        m, d = self.m, self.d
        self.E = {}
        self.P = {}
        for x in self.xpts:
            Sx = np.array([G.matmul(c, x.reshape(3, 1)).reshape(-1) for c in self.C], dtype=np.uint8)
            Ex = G.nullspace(Sx)  # b with b . (C_t x) = 0
            self.E[tuple(x)] = Ex
            vecs = []
            for e in Ex:
                N = G.MUL[x[:, None], e[None, :]].reshape(-1)
                c = self.xcoord(N)
                vecs.append(np.concatenate([c, np.zeros(d, np.uint8)]))
                vecs.append(np.concatenate([np.zeros(d, np.uint8), c]))
            self.P[tuple(x)] = np.array(vecs, dtype=np.uint8).reshape(-1, 2 * d)
        self.W, self.Z, self.R = {}, {}, {}
        eye = np.eye(d, dtype=np.uint8)
        for y in self.ypts:
            w = np.array([y[1], y[0]], dtype=np.uint8)
            gens = []
            for a, b in zip(self.A, self.B):
                aw = G.matmul(a, w.reshape(2, 1)).reshape(-1)
                yb = G.matmul(y.reshape(1, 2), b).reshape(-1)
                N = G.MUL[aw[:, None], yb[None, :]].reshape(-1)
                gens.append(self.xcoord(N))
            Wy = G.basis(np.array(gens, dtype=np.uint8))
            self.W[tuple(y)] = Wy
            ker = np.hstack([G.MUL[w[0]][eye], G.MUL[w[1]][eye]])  # w_y (x) X
            if y[0]:
                lift = np.hstack([G.MUL[G.INV[y[0]]][Wy], np.zeros_like(Wy)])
            else:
                lift = np.hstack([np.zeros_like(Wy), G.MUL[G.INV[y[1]]][Wy]])
            Zy = G.span_sum(2 * d, ker, lift)
            self.Z[tuple(y)] = Zy
            self.R[tuple(y)] = G.ann(Zy, 2 * d)

    def summary(self):
        out = {"m": self.m, "l": self.l, "dim X": self.d, "n": self.n,
               "dim P_x": {"".join(map(str, x)): int(p.shape[0]) for x, p in self.P.items()},
               "dim W_y": {"".join(map(str, y)): int(w.shape[0]) for y, w in self.W.items()},
               "dim R_y": {"".join(map(str, y)): int(r.shape[0]) for y, r in self.R.items()}}
        allP = G.span_sum(self.n, *self.P.values())
        allR = G.span_sum(self.n, *self.R.values())
        out["span P"] = int(allP.shape[0])
        out["span R"] = int(allR.shape[0])
        return out


# ------------------------------------------------------------------ inputs

def kern24():
    K24 = load("k24main", HERE / "claudecode-kern-24.py")
    res, _ = K24.build(L.load_w0_cores(K24.W0_FILE)[0])
    A, B, C = res[0], res[1], res[2]
    return A, B, C, K24.M


def sechserkern(i=0):
    core = L.load_w0_cores(ROOT / "erkundung/abflachung-bloecke/allgemein/w0_m6_f2.txt")[i]
    return [b[0] for b in core], [b[1] for b in core], [b[2] for b in core], 6


def hk(m):
    S3 = load("k24s3", HERE / "claudecode-kern-24-schritt3.py")
    terms = S3.load_hk(m)
    A, B, C, frame, delta, brent = S3.split_hk_f2(m, terms)
    assert delta == 0 and brent[0]
    return A, B, C, m, frame


def check_frame(F, cols, rows):
    """cols: list of (x, V-vector), rows: list of (y, V*-vector). Checks membership and duality."""
    n = F.n
    ok_c = all(G.contains(F.P[tuple(x)], c) for x, c in cols)
    ok_r = all(not G.matmul(F.Z[tuple(y)], r.reshape(-1, 1)).any() for y, r in rows)
    Cm = np.array([c for _, c in cols], dtype=np.uint8)
    Rm = np.array([r for _, r in rows], dtype=np.uint8)
    gram = G.matmul(Rm, Cm.T)
    return ok_c, ok_r, bool(np.array_equal(gram, np.eye(n, dtype=np.uint8)))


# ------------------------------------------------------------------ frame -> algorithm, Brent over F_4

def frame_to_terms(F, cols, rows, xs, ys):
    """Rank-one terms (alpha 3x2, beta 2xm, gamma 3xm) from a frame; kernel terms are added."""
    m, d = F.m, F.d
    terms = [(a, b, c.T.copy()) for a, b, c in zip(F.A, F.B, F.C)]
    for c, r, x, y in zip(cols, rows, xs, ys):
        x = np.array(x, dtype=np.uint8)
        y = np.array(y, dtype=np.uint8)
        a = G.matmul(c[:d].reshape(1, -1), F.Xb).reshape(3, m)
        b = G.matmul(c[d:].reshape(1, -1), F.Xb).reshape(3, m)
        i0 = int(np.nonzero(x)[0][0])
        inv = G.INV[x[i0]]
        Bm = np.vstack([G.MUL[inv][a[i0]], G.MUL[inv][b[i0]]])
        assert np.array_equal(G.MUL[x[:, None], Bm[0][None, :]], a)
        assert np.array_equal(G.MUL[x[:, None], Bm[1][None, :]], b)
        # c-bar on X-coordinates: d(a, b) = c-bar(y0 a + y1 b)
        if y[0]:
            cbar = G.MUL[G.INV[y[0]]][r[:d]]
        else:
            cbar = G.MUL[G.INV[y[1]]][r[d:]]
        assert np.array_equal(r, np.concatenate([G.MUL[y[0]][cbar], G.MUL[y[1]][cbar]]))
        vecCT = np.zeros(3 * m, dtype=np.uint8)  # C^T row-major (i, k); tr(C N) = vecCT . vec(N)
        vecCT[F.free] = cbar
        Cm = vecCT.reshape(3, m).T.copy()  # m x 3
        for u in range(F.l):
            lam = G.matmul(G.matmul(G.matmul(y.reshape(1, 2), F.B[u]), Cm), F.A[u]).reshape(-1)
            # lam = lambda_u * y
            j = 0 if y[0] else 1
            lu = G.MUL[G.INV[y[j]]][lam[j]]
            assert np.array_equal(G.MUL[lu][y], lam)
            Cm = Cm ^ G.MUL[lu][F.C[u]]
        for u in range(F.l):
            assert not G.matmul(G.matmul(G.matmul(y.reshape(1, 2), F.B[u]), Cm), F.A[u]).any()
        alpha = G.MUL[x[:, None], y[None, :]]
        terms.append((alpha, Bm, Cm.T.copy()))
    return terms


def brent_f4(m, terms):
    """Full Brent equations for <3,2,m> over F_4: sum_s alpha[i][a] beta[b][k] gamma[h][q]
    = [a == b][i == h][k == q]. Returns (ok, number of wrong coefficients)."""
    T = np.zeros((3, 2, 2, m, 3, m), dtype=np.uint8)
    for al, be, ga in terms:
        ab = G.MUL[al[:, :, None, None], be[None, None, :, :]]  # 3,2,2,m
        T ^= G.MUL[ab[:, :, :, :, None, None], ga[None, None, None, None, :, :]]
    target = np.zeros_like(T)
    for i in range(3):
        for a in range(2):
            for k in range(m):
                target[i, a, a, k, i, k] = 1
    wrong = int(np.count_nonzero(T ^ target))
    return wrong == 0, wrong
