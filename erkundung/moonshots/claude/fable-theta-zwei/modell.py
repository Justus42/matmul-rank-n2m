"""Maximal model of a degree-<=1 type (n0, n1).

N = N0 + N1 (x) <s, t>, coordinates of N: 0..n0-1 for N0, then (k, s) = n0 + 2k and (k, t) = n0 + 2k + 1.
A (x) N: bit 3*c + i for coordinate c of N and coordinate i of A.  W = 3 dim N.
The space of products A^2 (x) (A (x) N)^2 has the four blocks (p,x), (p,y), (q,x), (q,y); block b occupies the
bits b*3*W + a*W + (bit of A (x) N) for the left coordinate a.

Normal form of a product (report, Satz G2): with nu, nu_x, nu_y in N and vectors n_k, m_k in A,
    Omega (p, q independent):  x = p (x) nu + sum_k n_k (x) (k,t),   y = q (x) nu + sum_k n_k (x) (k,s);
    Y at the point P:          x = P (x) nu_x + sum_k m_k (x) (k,t), y = P (x) nu_y + sum_k m_k (x) (k,s).
The refined model with wedge point a0 restricts n_k to <a0> (or to <p, q> if a0 lies on the line of the
product) and m_k to <P, a0> (free if P = a0).  'twist' = False swaps (k,s) and (k,t) in the twisted part
(falsified variant), 'with_y' = False drops the Y products (falsified variant).
"""
from f2 import echelon, kernel, parity, reduce, span_set


def pt(P, nu, dN):
    v = 0
    for c in range(dN):
        if (nu >> c) & 1:
            v |= P << (3 * c)
    return v


class Model:
    def __init__(self, n0, n1, a0=None, twist=True, with_y=True):
        self.n0, self.n1 = n0, n1
        self.dN = dN = n0 + 2 * n1
        self.W = 3 * dN
        cs = (lambda k: n0 + 2 * k) if twist else (lambda k: n0 + 2 * k + 1)
        ct = (lambda k: n0 + 2 * k + 1) if twist else (lambda k: n0 + 2 * k)

        def twisted(vs):
            return [(v << (3 * ct(k)), v << (3 * cs(k))) for k in range(n1) for v in vs]

        self.families = []
        for p in range(1, 8):
            for q in range(1, 8):
                if p == q:
                    continue
                gens = [(pt(p, 1 << c, dN), pt(q, 1 << c, dN)) for c in range(dN)]
                if a0 is None:
                    vs = [1, 2, 4]
                elif a0 in (p, q, p ^ q):
                    vs = [p, q]
                else:
                    vs = [a0]
                self.families.append((p, q, gens + twisted(vs)))
        if with_y:
            for P in range(1, 8):
                gens = []
                for c in range(dN):
                    gens.append((pt(P, 1 << c, dN), 0))
                    gens.append((0, pt(P, 1 << c, dN)))
                vs = [1, 2, 4] if (a0 is None or a0 == P) else [a0]
                gens += twisted(vs)
                for (p, q) in ((P, 0), (0, P), (P, P)):
                    self.families.append((p, q, gens))

    def prod(self, p, q, x, y):
        W = self.W
        v = 0
        for blk, (l, rho) in enumerate(((p, x), (p, y), (q, x), (q, y))):
            for a in range(3):
                if (l >> a) & 1:
                    v |= rho << (blk * 3 * W + a * W)
        return v

    def tau(self, a, w):
        return self.prod(a, 0, 0, w) | self.prod(0, a, w, 0)

    def products(self, etas):
        """Generating products (p, q, x, y) of the model with x, y in the common kernel of the etas."""
        out = []
        for (p, q, gens) in self.families:
            rows = []
            for e in etas:
                rx = ry = 0
                for g, (x, y) in enumerate(gens):
                    if parity(x & e):
                        rx |= 1 << g
                    if parity(y & e):
                        ry |= 1 << g
                rows += [rx, ry]
            for sol in kernel([r for r in rows if r], len(gens)):
                x = y = 0
                for g, (gx, gy) in enumerate(gens):
                    if (sol >> g) & 1:
                        x ^= gx
                        y ^= gy
                if x or y:
                    out.append((p, q, x, y))
        return out

    def rmax(self, etas):
        return echelon([self.prod(*b) for b in self.products(etas)])

    def uinf(self, etas):
        """Largest subspace U of the common kernel of etas with tau(A (x) U) inside the span of the
        model products with x, y in U.  Returns a basis of U."""
        W = self.W
        etas = list(etas)
        while True:
            piv = self.rmax(etas)
            self.last_rmax_dim = len(piv)
            C = kernel(etas, W)
            pv = {}
            ker = []
            for idx, w in enumerate(C):
                r = 0
                for i in range(3):
                    r |= reduce(piv, self.tau(1 << i, w)) << (i * 12 * W)
                comb = 1 << idx
                while r:
                    h = r.bit_length() - 1
                    if h in pv:
                        r ^= pv[h][0]
                        comb ^= pv[h][1]
                    else:
                        pv[h] = (r, comb)
                        break
                if r == 0:
                    ker.append(comb)
            if len(ker) == len(C):
                return C
            U = []
            for comb in ker:
                w = 0
                for idx in range(len(C)):
                    if (comb >> idx) & 1:
                        w ^= C[idx]
                U.append(w)
            etas = kernel(U, W)

    def in_coordinates(self, etas):
        """The model products with x, y written in a basis of U = common kernel of etas."""
        C = kernel(etas, self.W)
        pv = {}
        for idx, c in enumerate(C):
            r, comb = c, 1 << idx
            while r:
                h = r.bit_length() - 1
                if h in pv:
                    r ^= pv[h][0]
                    comb ^= pv[h][1]
                else:
                    pv[h] = (r, comb)
                    break

        def co(v):
            comb = 0
            while v:
                h = v.bit_length() - 1
                v ^= pv[h][0]
                comb ^= pv[h][1]
            return comb

        return len(C), [(p, q, co(x), co(y)) for p, q, x, y in self.products(etas)]

    def eta_invariants(self, e):
        """(rank eta, rank of the N0 part, rank of the N1 part) for eta: A -> N^*."""
        from f2 import rank
        rows = []
        for i in range(3):
            f = 0
            for c in range(self.dN):
                if (e >> (3 * c + i)) & 1:
                    f |= 1 << c
            rows.append(f)
        return (rank(rows), rank([f & ((1 << self.n0) - 1) for f in rows]), rank([f >> self.n0 for f in rows]))
