"""Restricted product model for degree-<=1 types (n0, n1) with n1 in {0, 1}.

A = F2^3, points 1..7 as bit vectors.  N = N0 (+) <s, t> (the <s, t> part only if n1 = 1).
Coordinates of N: 0..n0-1 for N0, then s = n0 and t = n0 + 1.
A (x) N: bit 3*c + i for coordinate c of N and coordinate i of A; W = 3 dim N bits.
A product (p, q) (x) (x, y) is stored as four blocks (p,x), (p,y), (q,x), (q,y) of 3W bits each;
block b, left coordinate a: bits b*3W + a*W + (bit of the right vector).
tau(a (x) w) has the blocks (0, a(x)w, a(x)w, 0).

Normal form (Satz G2 of fable-theta-zwei, section 2.3):
  Omega (p, q independent): x = p(x)nu + n(x)t,   y = q(x)nu + n(x)s,   nu in N, n in A;
  Y at P ((P,P), (P,0), (0,P)): x = P(x)nu_x + m(x)t, y = P(x)nu_y + m(x)s.
Refinement with wedge point a0 (Lemma S1): n in <a0> if a0 is off the line <p, q>, n in <p, q> otherwise;
m in <P, a0> (free if P = a0).
falsch=True replaces tau(a (x) w) by the single block (0, a(x)w, 0, 0) (deliberately falsified variant
for the counter-check: the maximal model must then fail to contain the target).
"""
from f2 import Echelon, kernel, parity


def pt(P, nu):
    """P (x) nu in A (x) N."""
    v = 0
    c = 0
    while nu:
        if nu & 1:
            v |= P << (3 * c)
        nu >>= 1
        c += 1
    return v


class Model:
    def __init__(self, n0, n1, eta=None, a0=None, falsch=False):
        assert n1 in (0, 1)
        self.n0, self.n1 = n0, n1
        self.dN = dN = n0 + 2 * n1
        self.W = W = 3 * dN
        self.eta = eta
        self.falsch = falsch
        s, t = n0, n0 + 1
        # U = ker eta (or all of A (x) N)
        rows = [eta] if eta else []
        self.U = kernel(rows, W)
        self.m = len(self.U)
        fams = []
        for p in range(1, 8):
            for q in range(1, 8):
                if p == q:
                    continue
                gens = [(pt(p, 1 << c), pt(q, 1 << c)) for c in range(dN)]
                if n1:
                    if a0 is None:
                        vs = [1, 2, 4]
                    elif a0 in (p, q, p ^ q):
                        vs = [p, q]
                    else:
                        vs = [a0]
                    gens += [(v << (3 * t), v << (3 * s)) for v in vs]
                fams.append(((p, q), gens))
        for P in range(1, 8):
            gens = []
            for c in range(dN):
                gens.append((pt(P, 1 << c), 0))
                gens.append((0, pt(P, 1 << c)))
            if n1:
                vs = [1, 2, 4] if (a0 is None or a0 == P) else [a0, P]
                gens += [(v << (3 * t), v << (3 * s)) for v in vs]
            for L in ((P, P), (P, 0), (0, P)):
                fams.append((L, gens))
        # restrict each family to x, y in U and take a basis of the right pairs
        self.families = []
        for (L, gens) in fams:
            pairs = self._restrict(gens)
            if pairs:
                self.families.append((L, pairs))

    def _restrict(self, gens):
        eta = self.eta
        if eta:
            rx = ry = 0
            for g, (x, y) in enumerate(gens):
                if parity(x & eta):
                    rx |= 1 << g
                if parity(y & eta):
                    ry |= 1 << g
            sols = kernel([r for r in (rx, ry) if r], len(gens))
        else:
            sols = [1 << g for g in range(len(gens))]
        e = Echelon()
        out = []
        W = self.W
        for sol in sols:
            x = y = 0
            for g, (gx, gy) in enumerate(gens):
                if (sol >> g) & 1:
                    x ^= gx
                    y ^= gy
            if e.add(x | (y << W)):
                out.append((x, y))
        return out

    def prod(self, p, q, x, y):
        W = self.W
        v = 0
        for blk, (l, rho) in enumerate(((p, x), (p, y), (q, x), (q, y))):
            for a in range(3):
                if (l >> a) & 1:
                    v |= rho << (blk * 3 * W + a * W)
        return v

    def tau(self, a, w):
        if self.falsch:
            return self.prod(a, 0, 0, w)
        return self.prod(a, 0, 0, w) | self.prod(0, a, w, 0)

    def target(self):
        return [self.tau(1 << i, u) for i in range(3) for u in self.U]
