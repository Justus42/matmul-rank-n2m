"""Local projection model for a binary <3,2,m> scheme with a given transporter hull.

Conventions (as in Astra/Dot, written anew here):
  A = F_2^3 (3-bit ints), local right space F_2^d (d-bit ints).
  A product has left pair (p, q) in A^2 and right pair (u, v) in (F_2^d)^2.
  Generic colour: l(s) = p + s q, r(s) = u + s v.
  Input tensors live in (A + A) (x) (F_2^d + F_2^d): left index 0..5
  (p bits 0..2, q bits 3..5), right index 0..2d-1 (u bits 0..d-1,
  v bits d..2d-1); bit number = left*2d + right.
  tau(a (x) x) = (a,0)(x)(0,x) + (0,a)(x)(x,0).
  Hull element: a list of d images (3-bit ints) of the unit vectors.
  Transporter: list of (poly, hull_index); poly is a bit mask in s
  (bit k = coefficient of s^k).  H(s) = sum poly(s) * M_i.
  Condition at a place: l(s) x H(s) r(s) = 0 identically in s.
"""

from itertools import product

from gf2 import echelon, reduce_vec, nullspace, rank, basis


def cross(a, b):
    a1, a2, a3 = a & 1, a >> 1 & 1, a >> 2 & 1
    b1, b2, b3 = b & 1, b >> 1 & 1, b >> 2 & 1
    return ((a2 & b3) ^ (a3 & b2)) | (((a3 & b1) ^ (a1 & b3)) << 1) | (((a1 & b2) ^ (a2 & b1)) << 2)


def det3(a, b, c):
    x = cross(b, c)
    return bin(a & x).count("1") & 1


def apply(M, x):
    r = 0
    k = 0
    while x:
        if x & 1:
            r ^= M[k]
        x >>= 1
        k += 1
    return r


LEFT_PAIRS = [(p, q) for p in range(8) for q in range(8) if p or q]


def dependent(p, q):
    return p == 0 or q == 0 or p == q


def outer(left6, right, d):
    """(left 6-bit vector) (x) (right 2d-bit vector) as a tensor int."""
    t = 0
    for i in range(6):
        if left6 >> i & 1:
            t |= right << (i * 2 * d)
    return t


def tau(a, x, d):
    return outer(a, x << d, d) ^ outer(a << 3, x, d)


class Model:
    def __init__(self, d, hull, transporters):
        self.d = d
        self.hull = hull
        self.trans = transporters

    def equations(self, p, q, Wb):
        """Rows of the linear system in the unknown (alpha, beta) in F_2^{2k},
        u = sum alpha_i Wb[i], v = sum beta_i Wb[i]; returns list of rows."""
        k = len(Wb)
        cols = []  # for each unknown: list of coefficient vectors (ints)
        for which in (0, 1):
            for w in Wb:
                coeffs = []
                for H in self.trans:
                    # poly vector: sum poly_i(s) M_i w, times s if v
                    pv = {}
                    for poly, idx in H:
                        img = apply(self.hull[idx], w)
                        if not img:
                            continue
                        e = 0
                        while poly >> e:
                            if poly >> e & 1:
                                pv[e + which] = pv.get(e + which, 0) ^ img
                            e += 1
                    # multiply by l(s) = p + s q under cross
                    out = {}
                    for e, y in pv.items():
                        out[e] = out.get(e, 0) ^ cross(p, y)
                        out[e + 1] = out.get(e + 1, 0) ^ cross(q, y)
                    coeffs.append(out)
                cols.append(coeffs)
        # assemble rows: for each transporter, each degree, each coordinate
        rows = []
        nT = len(self.trans)
        for h in range(nT):
            degs = set()
            for c in cols:
                degs |= set(c[h].keys())
            for e in degs:
                for bit in range(3):
                    row = 0
                    for j, c in enumerate(cols):
                        if c[h].get(e, 0) >> bit & 1:
                            row |= 1 << j
                    if row:
                        rows.append(row)
        return rows, 2 * k

    def rights(self, p, q, Wb):
        rows, n = self.equations(p, q, Wb)
        k = len(Wb)
        sols = nullspace(rows, n)
        out = []
        for z in sols:
            u = 0
            v = 0
            for i in range(k):
                if z >> i & 1:
                    u ^= Wb[i]
                if z >> (k + i) & 1:
                    v ^= Wb[i]
            out.append((u, v))
        return out

    def products(self, Wb, only_dependent=False):
        d = self.d
        P = []
        for p, q in LEFT_PAIRS:
            if only_dependent and not dependent(p, q):
                continue
            left = p | (q << 3)
            for u, v in self.rights(p, q, Wb):
                P.append(outer(left, u | (v << d), d))
        return P

    def input_step(self, Wb):
        """W_out = {x in W : tau(A (x) x) in P}."""
        d = self.d
        piv = echelon(self.products(Wb))
        # linear map x -> (tau(e_a x) mod P)_a ; kernel in coordinates of Wb
        imgs = []
        for w in Wb:
            imgs.append([reduce_vec(tau(1 << a, w, d), piv) for a in range(3)])
        # find combinations with all residues zero: solve via augmented elim
        k = len(Wb)
        # build rows over unknowns: each residue bit is a linear functional.
        # Use the vectors: for coordinate i, concatenate residues.
        big = []
        width = 6 * 2 * d
        for i in range(k):
            r = 0
            for a in range(3):
                r |= imgs[i][a] << (a * width)
            big.append(r)
        # kernel of the map F_2^k -> F_2^{3*width}, z -> sum z_i big[i]
        # transpose: rows indexed by output bits
        rows = {}
        for i, r in enumerate(big):
            b = 0
            while r:
                if r & 1:
                    rows[b] = rows.get(b, 0) | (1 << i)
                r >>= 1
                b += 1
        ker = nullspace(list(rows.values()), k)
        out = []
        for z in ker:
            x = 0
            for i in range(k):
                if z >> i & 1:
                    x ^= Wb[i]
            out.append(x)
        return basis(out)

    def input_fixpoint(self, Wb):
        seq = [len(Wb)]
        while True:
            Wn = self.input_step(Wb)
            seq.append(len(Wn))
            if len(Wn) == len(Wb):
                return Wb, seq
            Wb = Wn
            if not Wb:
                return Wb, seq

    def price(self, Wb, extra_outputs=(), l0_indices=None):
        """rank of tau(L0^perp) modulo P_Y, L0 = [A] x hull restricted to A (x) W
        (only the hull elements in l0_indices, if given) plus extra_outputs."""
        d = self.d
        k = len(Wb)
        # y = sum c_{a,i} e_a (x) Wb[i], unknown index a*k + i
        rows = []
        idx = range(len(self.hull)) if l0_indices is None else l0_indices
        for M in (self.hull[i] for i in idx):
            for b in range(3):
                bb = 1 << b
                row = 0
                for a in range(3):
                    for i in range(k):
                        if det3(1 << a, bb, apply(M, Wb[i])):
                            row |= 1 << (a * k + i)
                rows.append(row)
        for C in extra_outputs:  # C: function (a, x) -> bit
            row = 0
            for a in range(3):
                for i in range(k):
                    if C(1 << a, Wb[i]):
                        row |= 1 << (a * k + i)
            rows.append(row)
        ys = nullspace(rows, 3 * k)
        PY = echelon(self.products(Wb, only_dependent=True))
        res = []
        for y in ys:
            t = 0
            for a in range(3):
                for i in range(k):
                    if y >> (a * k + i) & 1:
                        t ^= tau(1 << a, Wb[i], d)
            res.append(reduce_vec(t, PY))
        return rank(res)


def ann(R, d):
    """Annihilator in F_2^d of the covectors R."""
    return nullspace(list(R), d)
