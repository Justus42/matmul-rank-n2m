"""Basis-free data of a binary product span R = Pi^{-1}(V) (own implementation)."""
from itertools import permutations
from gf2 import Basis, kernel_combos, rank
from tensor import (POINTS, LINES, Pi, colour, emb, mapright, ot, prod, slices, tau,
                    values)

LEFT_Y = lambda P: [(P, P), (P, 0), (0, P)]


class Span:
    def __init__(self, m, products, packets=()):
        self.m = m
        w = self.w = 3 * m
        self.R = Basis(prod(*t, m) for t in products)
        for i in range(3):
            for k in range(m):
                assert self.R.contains(tau(ot(1 << i, 1 << k, m), m)), "tau(E) not in span"
        self.V = Basis(Pi(v, m) for v in self.R.vecs())
        assert self.R.dim == w + self.V.dim
        self.packets = list(packets)          # [(P_i, (r_i0, r_i1, r_i2))]
        self.D = [Basis(colour(v, c, m) for v in self.V.vecs()) for c in range(3)]
        self.theta = sum(d.dim for d in self.D) - self.V.dim
        # point spaces
        self.W = {}
        self.Wh = {}
        for P in POINTS:
            for c in range(3):
                imgs = [self.V.reduce(emb(ot(P, 1 << k, m), c, m)) for k in range(m)]
                self.W[P, c] = Basis(self._vec(cb) for cb in kernel_combos(imgs))
                imgs = [self.D[c].reduce(ot(P, 1 << k, m)) for k in range(m)]
                self.Wh[P, c] = Basis(self._vec(cb) for cb in kernel_combos(imgs))
        self.B = [Basis(ot(P, r, m) for P in POINTS for r in self.W[P, c].vecs()) for c in range(3)]
        self.beta = [b.dim for b in self.B]
        self.Wc = [Basis(r for P in POINTS for r in self.W[P, c].vecs()) for c in range(3)]
        self.Whc = [Basis(s for d in self.D[c].vecs() for s in slices(d, m)) for c in range(3)]
        # all rank-one products of R, by left matrix (basis of the right solutions)
        self.sols = {}
        for p in range(8):
            for q in range(8):
                if (p, q) == (0, 0):
                    continue
                imgs, lab = [], []
                for j in range(2):
                    for k in range(m):
                        r = [0, 0]
                        r[j] = 1 << k
                        imgs.append(self.V.reduce(Pi(prod(p, q, r[0], r[1], m), m)))
                        lab.append((j, k))
                sols = []
                for cb in kernel_combos(imgs):
                    r = [0, 0]
                    for idx, (j, k) in enumerate(lab):
                        if cb >> idx & 1:
                            r[j] |= 1 << k
                    sols.append(tuple(r))
                if sols:
                    self.sols[p, q] = sols
        self.omegas = [(p, q, r0, r1) for (p, q), ss in self.sols.items()
                       if p and q and p != q for (r0, r1) in ss]
        self.ys = [(p, q, r0, r1) for (p, q), ss in self.sols.items()
                   if not (p and q and p != q) for (r0, r1) in ss]
        self.Ysp = Basis(prod(*t, m) for t in self.ys)
        imgs = [self.Ysp.reduce(tau(1 << k, m)) for k in range(w)]
        self.EY = Basis(self._vec(cb) for cb in kernel_combos(imgs))

    @staticmethod
    def _vec(cb):
        return cb

    # ----------------------------------------------------------------- Satz U
    def rkP(self, a, b, P):
        """dim of span of l_b(w) (x) rho_a(w) in (A/P) (x) What_{P,a}, over all rank-one
        Omega products w in R with l_a(w) = P (using l_b itself, not another point)."""
        m = self.m
        base = [ot(P, r, m) for r in self.Wh[P, a].vecs()]
        gens = list(base)
        for t in self.omegas:
            val = values(*t)
            if val[a][0] == P:
                assert self.Wh[P, a].contains(val[a][1])
                gens.append(ot(val[b][0], val[a][1], m))
        return rank(gens) - len(base)

    def satz_u(self, a, b, c):
        m = self.m
        iota = self.Whc[c].reduce
        z = m - self.Whc[c].dim
        Gb = Basis(mapright(d, iota, m) for d in self.D[b].vecs())
        Ga = Basis(mapright(d, iota, m) for d in self.D[a].vecs())
        step1 = rank(Ga.vecs() + Gb.vecs()) == 3 * z
        ubar = rank([iota(v) for v in self.Whc[a].vecs()])
        delta = sum(2 * self.Wh[P, a].dim - self.rkP(a, b, P) for P in POINTS)
        lhs = 3 * z - Gb.dim
        # intermediate of step 5: dim kappa(A (x) iota(What_a))
        Ia = [iota(v) for v in self.Whc[a].vecs()]
        big = rank(Gb.vecs() + [ot(P, u, m) for P in (1, 2, 4) for u in Ia]) - Gb.dim
        return dict(z=z, Gb=Gb.dim, step1=step1, ubar=ubar, delta=delta, lhs=lhs,
                    kappa_big=big, holds=lhs <= ubar + delta,
                    chain=lhs <= big <= ubar + delta)

    def step1_identity(self, b, c):
        """E = D_0 + D_1 + D_2 + K with K = span{l_b (x) rho_c over all Omega}."""
        m = self.m
        K = [ot(values(*t)[b][0], values(*t)[c][1], m) for t in self.omegas]
        gens = [v for d in self.D for v in d.vecs()] + K
        return rank(gens) == 3 * m

    def omega_mod_hull_pairs(self, b, c):
        """Every Omega of R is congruent to tau(l_b (x) rho_c) modulo the hull pairs.
        Equivalent test: omega - tau(l_b (x) rho_c) lies in the span H of the two
        partner products of every simple tensor of every D_d."""
        m = self.m
        H = Basis()
        for d in range(3):
            for P in POINTS:
                for r in self.Wh[P, d].vecs():
                    # partners of the path with colour d equal to P (x) r
                    if d == 0:   # colour 0 = p (x) r1, others zero
                        H.add(prod(P, 0, r, r, m)); H.add(prod(P, P, 0, r, m))
                    elif d == 1:  # colour 1 = q (x) r0
                        H.add(prod(0, P, r, r, m)); H.add(prod(P, P, r, 0, m))
                    else:        # colour 2 = (p+q) (x) (r0+r1)
                        H.add(prod(P, 0, r, 0, m)); H.add(prod(0, P, 0, r, m))
        ok = True
        for t in self.omegas:
            val = values(*t)
            n = ot(val[b][0], val[c][1], m)
            ok &= H.contains(prod(*t, m) ^ tau(n, m))
        for t in self.ys:
            ok &= H.contains(prod(*t, m))
        return ok

    def point_direct(self, c):
        return sum(self.Wh[P, c].dim for P in POINTS) == self.Whc[c].dim
