"""Frame quantities for a list of places (p, q, u, v) of a binary <3,2,m>-type configuration.

A place has left points p, q in F2^3 (3-bit ints) and right values u, v in F2^m (m-bit ints).
Colour pairs: (p,u), (q,v), (p+q,u+v).  Generic colour s: l_s = p + s q, rho_s = u + s v.
A transporter for colour s is G (3 x m over K = F2(s)) with (G rho_s) x l_s = 0 at every place.
Unknown G is flattened with index 3*... i*m + j (row i, column j).
"""
import gf


def bits(x, n):
    return [(x >> j) & 1 for j in range(n)]


def kvec(p, q, s):
    """p + s q as a list of 3 field elements."""
    return [(p >> i & 1) ^ (s if q >> i & 1 else 0) for i in range(3)]


def kval(u, v, s, m):
    return [(u >> j & 1) ^ (s if v >> j & 1 else 0) for j in range(m)]


def cross_rows_K(l, rho, m):
    rows = []
    for k in range(3):
        i1, i2 = (k + 1) % 3, (k + 2) % 3
        row = [0] * (3 * m)
        for j in range(m):
            row[i1 * m + j] ^= gf.mul(rho[j], l[i2])
            row[i2 * m + j] ^= gf.mul(rho[j], l[i1])
        rows.append(row)
    return rows


def cross_rows_2(l, rho, m):
    """Binary rows of (G rho) x l = 0 for binary l (3-bit) and rho (m-bit); G as 3m-bit mask."""
    rows = []
    for k in range(3):
        i1, i2 = (k + 1) % 3, (k + 2) % 3
        r = 0
        if l >> i2 & 1:
            r ^= rho << (i1 * m)
        if l >> i1 & 1:
            r ^= rho << (i2 * m)
        rows.append(r)
    return rows


def ktens(l, rho):
    return [gf.mul(a, b) for a in l for b in rho]


def apply_G(G, x, m):
    """G (flat list over K) times x (list over K)."""
    out = []
    for i in range(3):
        acc = 0
        for j in range(m):
            if x[j]:
                acc ^= gf.mul(G[i * m + j], x[j])
        out.append(acc)
    return out


def cross(a, b):
    return [gf.mul(a[1], b[2]) ^ gf.mul(a[2], b[1]),
            gf.mul(a[2], b[0]) ^ gf.mul(a[0], b[2]),
            gf.mul(a[0], b[1]) ^ gf.mul(a[1], b[0])]


def koszul(G, m):
    """[e_a]_x G for a = 0, 1, 2 (rows i of [e_a]_x G = e_a x column-wise)."""
    out = []
    for a in range(3):
        Y = [0] * (3 * m)
        for i in range(3):
            i1, i2 = (i + 1) % 3, (i + 2) % 3
            # (e_a x y)_i = e_a[i1] y[i2] + e_a[i2] y[i1]
            for j in range(m):
                v = 0
                if a == i1:
                    v ^= G[i2 * m + j]
                if a == i2:
                    v ^= G[i1 * m + j]
                Y[i * m + j] = v
        out.append(Y)
    return out


def poly_transporters(places, m, d):
    """Binary basis of polynomial transporters G(s) = sum_{k<=d} s^k G_k (exact, over F2).

    Coefficient of s^e in (G(s)(u + s v)) x (p + s q):
      G_e u x p + G_{e-1} (u x q + v x p) + G_{e-2} v x q.
    Unknown block k occupies bits [3m*k, 3m*(k+1)).
    """
    W = 3 * m
    rows = []
    for (p, q, u, v) in places:
        for e in range(d + 3):
            parts = []
            if 0 <= e <= d:
                parts.append((e, cross_rows_2(p, u, m)))
            if 0 <= e - 1 <= d:
                a = cross_rows_2(q, u, m)
                b = cross_rows_2(p, v, m)
                parts.append((e - 1, [x ^ y for x, y in zip(a, b)]))
            if 0 <= e - 2 <= d:
                parts.append((e - 2, cross_rows_2(q, v, m)))
            for k in range(3):
                r = 0
                for blk, rr in parts:
                    r ^= rr[k] << (W * blk)
                if r:
                    rows.append(r)
    return gf.nullspace2(rows, W * (d + 1))


def eval_poly(Gmask, m, d, s):
    W = 3 * m
    G = [0] * W
    sp = 1
    for k in range(d + 1):
        blk = Gmask >> (W * k)
        for t in range(W):
            if blk >> t & 1:
                G[t] ^= sp
        sp = gf.mul(sp, s)
    return G


class Frame:
    def __init__(self, places, m, s0, d=3):
        self.places, self.m, self.s0, self.d = places, m, s0, d
        W = 3 * m
        # binary path space V, colour spaces D_c, hull V0
        paths, Dc = [], [[], [], []]
        for (p, q, u, v) in places:
            t = [self.tens2(p, u), self.tens2(q, v), self.tens2(p ^ q, u ^ v)]
            for c in range(3):
                Dc[c].append(t[c])
            paths.append(t[0] | t[1] << W | t[2] << (2 * W))
        self.dimV = gf.rank2(paths)
        self.dimDc = [gf.rank2(D) for D in Dc]
        self.dimV0 = gf.rank2(Dc[0] + Dc[1] + Dc[2])
        self.theta = sum(self.dimDc) - self.dimV
        self.span_right = gf.rank2([x for (p, q, u, v) in places for x in (u, v)])
        # generic colour at s0
        self.l = [kvec(p, q, s0) for (p, q, u, v) in places]
        self.rho = [kval(u, v, s0, m) for (p, q, u, v) in places]
        D = [ktens(l, r) for l, r in zip(self.l, self.rho)]
        self.D = D
        self.dimD = gf.rank(D, W)
        self.g = self.dimV - self.dimD
        self.e0 = self.dimV0 - self.dimD
        rows = []
        for l, r in zip(self.l, self.rho):
            rows += cross_rows_K(l, r, m)
        self.n_upper = len(gf.nullspace(rows, W))        # >= generic n
        # binary (colour-independent) transporters
        rows0 = []
        for (p, q, u, v) in places:
            for (a, b) in ((p, u), (q, v), (p ^ q, u ^ v)):
                rows0 += cross_rows_2(a, b, m)
        self.G0 = gf.nullspace2(rows0, W)
        self.n0 = len(self.G0)
        # polynomial transporters of degree <= d (exact), evaluated at s0
        self.Gpoly = poly_transporters(places, m, d)
        ev = [eval_poly(g, m, d, s0) for g in self.Gpoly]
        R, piv = gf.rref(ev, W) if ev else ([], [])
        self.n_lower = len(piv)                            # <= generic n
        self.n = self.n_lower if self.n_lower == self.n_upper else None
        # basis of M_s at s0 from independent polynomial transporters
        basis, cur = [], []
        for g, e in zip(self.Gpoly, ev):
            if gf.rank(cur + [e], W) > len(cur):
                cur.append(e)
                basis.append(g)
        self.Mbasis_poly, self.Mbasis = basis, cur
        # twisted: polynomial transporters outside M0 (x) K
        G0K = [eval_poly(g, m, 0, s0) for g in self.G0]
        self.twisted = [g for g, e in zip(basis, cur) if gf.rank(G0K + [e], W) > len(G0K)
                        and gf.rank(G0K, W) == len(G0K)]
        # Koszul space and h*
        kos = [y for G in cur for y in koszul(G, m)]
        self.dimKos = gf.rank(kos, W) if kos else 0
        self.kos = kos
        self.hstar = (W - self.dimD) - self.dimKos
        # common kernel of the transporter rows (ker of the evaluation E_s)
        trows = [G[i * m:(i + 1) * m] for G in cur for i in range(3)]
        self.kH = gf.rank(trows, m) if trows else 0
        self.rhoH = 3 * len(cur) - self.kH
        kerE = gf.nullspace(trows, m) if trows else [[1 if j == i else 0 for j in range(m)] for i in range(m)]
        self.kerE = kerE
        AkerE = []
        for x in kerE:
            for a in range(3):
                vec = [0] * W
                for j in range(m):
                    vec[a * m + j] = x[j]
                AkerE.append(vec)
        # placewise saturation over K:  D + A (x) ker E  =  Kos^perp ?
        self.sat_K = gf.rank(D + AkerE, W) == W - self.dimKos
        # binary evaluation F by the colour-independent transporters
        F_rows = [(g >> (i * m)) & ((1 << m) - 1) for g in self.G0 for i in range(3)]
        self.rankF = gf.rank2(F_rows)

    def tens2(self, p, u):
        r = 0
        for i in range(3):
            if p >> i & 1:
                r |= u << (i * self.m)
        return r

    def frobenius_defect(self, G):
        """Places where G (in M_s, evaluated at s0) fails the colour-s0^2 condition."""
        s2 = gf.mul(self.s0, self.s0)
        bad = 0
        for (p, q, u, v) in self.places:
            l2 = kvec(p, q, s2)
            r2 = kval(u, v, s2, self.m)
            if any(cross(apply_G(G, r2, self.m), l2)):
                bad += 1
        return bad

    def summary(self):
        return dict(m=self.m, places=len(self.places), span_right=self.span_right,
                    dimV=self.dimV, dimDc=self.dimDc, dimV0=self.dimV0, theta=self.theta,
                    g=self.g, e0=self.e0, n_lower=self.n_lower, n_upper=self.n_upper, n0=self.n0,
                    dimKos=self.dimKos, hstar=self.hstar, kH=self.kH, rhoH=self.rhoH,
                    sat_K=self.sat_K, rankF=self.rankF, twisted=len(self.twisted))
