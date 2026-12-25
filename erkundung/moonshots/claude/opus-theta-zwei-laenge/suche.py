"""Local search for short product-closed spans R = sum_L L (x) R_L containing tau(A (x) U).

The length of the resulting scheme is dim R: a basis of R made of products of R spans a space
containing tau(A (x) U), i.e. it is a bilinear algorithm for <3,2,m>, m = dim U.
Step (greedy): for a family L, the images of R_L in ambient / (R_rest + T) are computed; if they are
not all zero, R_L is replaced by a hyperplane containing the kernel of that map.  Then dim R drops by
one and T stays inside R.  Perturbation: add random vectors of the full family spaces W_L.
"""
import random
from f2 import Echelon


def canon(E, v):
    for h in sorted(E.piv, reverse=True):
        if (v >> h) & 1:
            v ^= E.piv[h]
    return v


class Search:
    def __init__(self, model, seed=0):
        self.M = model
        self.rng = random.Random(seed)
        self.T = model.target()
        self.full = []  # product vectors of a basis of W_L, per family
        for (L, pairs) in model.families:
            self.full.append([model.prod(L[0], L[1], x, y) for x, y in pairs])
        self.R = [list(b) for b in self.full]

    def dim(self, R=None):
        R = self.R if R is None else R
        return len(Echelon(v for fam in R for v in fam))

    def covers(self, R=None):
        R = self.R if R is None else R
        E = Echelon(v for fam in R for v in fam)
        return all(E.reduce(t) == 0 for t in self.T)

    def _kernel_coords(self, imgs):
        """Coordinate vectors c with sum c_i imgs_i = 0 (basis)."""
        k = len(imgs)
        E = Echelon()
        ker = []
        for i, v in enumerate(imgs):
            w = (v << k) | (1 << i)
            w = E.reduce(w)
            # reduce fully in the image part
            while w >> k:
                h = w.bit_length() - 1
                if h in E.piv:
                    w ^= E.piv[h]
                else:
                    break
            if w >> k:
                E.piv[w.bit_length() - 1] = w
            else:
                ker.append(w)
        return ker

    def try_reduce(self, f):
        """Replace R_f by a hyperplane keeping T inside R.  Prefer a drop of dim R; otherwise drop a
        direction of R_f that is redundant in R.  Returns 2, 1 or 0 (dim R dropped / sum dropped / no move)."""
        R = self.R
        if not R[f]:
            return 0
        Er = Echelon()
        for g, fam in enumerate(R):
            if g != f:
                for v in fam:
                    Er.add(v)
        Et = Er.copy()
        for t in self.T:
            Et.add(t)
        imJ = [canon(Er, b) for b in R[f]]
        imK = [canon(Et, b) for b in R[f]]
        J = self._kernel_coords(imJ)
        K = self._kernel_coords(imK)
        k = len(R[f])
        rng = self.rng
        if len(K) < k:
            # functional vanishing on K: random combination of the quotient coordinates
            acc = 0
            for v in imK:
                acc |= v
            while True:
                mask = rng.getrandbits(acc.bit_length() + 1) & acc
                phi = [bin(v & mask).count("1") & 1 for v in imK]
                if any(phi):
                    break
            code = 2
        elif J:
            while True:
                phi = [rng.getrandbits(1) for _ in range(k)]
                c = sum(b << i for i, b in enumerate(phi))
                if any(bin(c & j).count("1") & 1 for j in J):
                    break
            code = 1
        else:
            return 0
        ones = [i for i, x in enumerate(phi) if x]
        i0 = rng.choice(ones)
        b0 = R[f][i0]
        R[f] = [b ^ (b0 if phi[j] else 0) for j, b in enumerate(R[f]) if j != i0]
        return code

    def greedy(self):
        fams = list(range(len(self.R)))
        while True:
            self.rng.shuffle(fams)
            moved = False
            for f in fams:
                if self.try_reduce(f):
                    moved = True
            if not moved:
                return self.dim()

    def perturb(self, k):
        rng = self.rng
        for _ in range(k):
            f = rng.randrange(len(self.R))
            full = self.full[f]
            v = 0
            while v == 0:
                for b in full:
                    if rng.getrandbits(1):
                        v ^= b
            E = Echelon(self.R[f])
            if E.reduce(v):
                self.R[f].append(v)

    def run(self, rounds, kick=6, log=None):
        best = self.greedy()
        bestR = [list(x) for x in self.R]
        cur = best
        curR = [list(x) for x in self.R]
        for r in range(rounds):
            self.R = [list(x) for x in curR]
            self.perturb(self.rng.randint(1, kick))
            d = self.greedy()
            if d <= cur:
                cur, curR = d, [list(x) for x in self.R]
            if d < best:
                best, bestR = d, [list(x) for x in self.R]
                if log:
                    log(r, best)
        self.R = bestR
        return best
