"""Binary linear algebra for the C12 No. 2 degree-one lift checker.

Own model, derived from the prose of the two ChatGPT reports (see the
German report next to this folder).  Nothing here is taken from the
original C++ code.

Encodings
---------
V      = F_2^3, a point is a 3-bit integer 1..7 (bit i = coordinate i).
Lambda = F_2^5, coordinates k = 0..4.  k = 0, 1 are lifts of the two
         matrices spanning im M, k = 2, 3, 4 span C = ker M.
V (x) Lambda          : 15 bits, index 5*j + k.
V (x) V (x) Lambda    : 45 bits, index 15*i + 5*j + k.
A matrix in Mat_3(F_2) is coded column-wise with three bits per column
(column j = bits 3j..3j+2), as in Astra's report.
"""

import functools

NV = 3
NL = 5
CMASK = 0b11100          # coordinates of C inside Lambda


def bits(x):
    i = 0
    while x:
        if x & 1:
            yield i
        x >>= 1
        i += 1


def popcount(x):
    return x.bit_count()


# ---------------------------------------------------------------- matrices
def mat_apply(code, P):
    """Apply the column-coded 3x3 matrix to the point P (3-bit)."""
    r = 0
    for j in range(3):
        if (P >> j) & 1:
            r ^= (code >> (3 * j)) & 7
    return r


class Model:
    """The fixed linear data: M on Lambda, the space X, E = V (x) X."""

    def __init__(self, m0, m1):
        # M(e_0) = m0, M(e_1) = m1, M(e_k) = 0 for k >= 2
        self.mcode = [m0, m1, 0, 0, 0]
        # Lambda_P = {lam : M(lam) P = 0}, stored as 32-bit element mask
        self.lamP = {}
        for P in range(1, 8):
            m = 0
            for lam in range(32):
                if self.Mlam(lam, P) == 0:
                    m |= 1 << lam
            self.lamP[P] = m
        # basis of X inside V (x) Lambda
        self.Xbasis = self._xbasis()
        assert len(self.Xbasis) == 12, len(self.Xbasis)
        Eb = []
        for i in range(3):
            for x in self.Xbasis:
                Eb.append(tensor(1 << i, x))
        self.E = Space(Eb)
        assert self.E.dim == 36
        bm = []
        for P in range(1, 8):
            for lam in elements(self.lamP[P]):
                bm.append(ppt(P, lam))
        self.Bmax = Space(bm)

    def Mlam(self, lam, P):
        r = 0
        for k in bits(lam):
            r ^= mat_apply(self.mcode[k], P)
        return r

    def contract(self, x):
        """x in V (x) Lambda  ->  sum M(lam) P in V."""
        r = 0
        for j in range(3):
            lam = (x >> (5 * j)) & 31
            if lam:
                r ^= self.Mlam(lam, 1 << j)
        return r

    def inX(self, x):
        return self.contract(x) == 0

    def _xbasis(self):
        # kernel of the contraction on the 15 unit vectors
        rows = []
        for idx in range(15):
            rows.append((self.contract(1 << idx), 1 << idx))
        # gaussian elimination on the image part, track combinations
        basis = []
        piv = {}
        for img, comb in rows:
            while img:
                h = img.bit_length() - 1
                if h in piv:
                    pi, pc = piv[h]
                    img ^= pi
                    comb ^= pc
                else:
                    piv[h] = (img, comb)
                    break
            if img == 0:
                basis.append(comb)
        return basis


def vl(P, lam):
    """P (x) lam in V (x) Lambda."""
    r = 0
    for j in bits(P):
        r ^= lam << (5 * j)
    return r


def tensor(a, x):
    """a (x) x in V (x) (V (x) Lambda)."""
    r = 0
    for i in bits(a):
        r ^= x << (15 * i)
    return r


def ppt(P, lam):
    return tensor(P, vl(P, lam))


def cross(a, b):
    a0, a1, a2 = a & 1, (a >> 1) & 1, (a >> 2) & 1
    b0, b1, b2 = b & 1, (b >> 1) & 1, (b >> 2) & 1
    c0 = (a1 & b2) ^ (a2 & b1)
    c1 = (a2 & b0) ^ (a0 & b2)
    c2 = (a0 & b1) ^ (a1 & b0)
    return c0 | (c1 << 1) | (c2 << 2)


def entry(T, i, j, k):
    return (T >> (15 * i + 5 * j + k)) & 1


PAIRS = [(0, 1), (0, 2), (1, 2)]


def antisym_class(T):
    """Class of T in (V (x) V / Sym) (x) Lambda, 15 bits."""
    r = 0
    for pi, (i, j) in enumerate(PAIRS):
        for k in range(5):
            if entry(T, i, j, k) ^ entry(T, j, i, k):
                r |= 1 << (5 * pi + k)
    return r


def _sym6(P):
    v = 0
    for i in range(3):
        if (P >> i) & 1:
            v |= 1 << i
    for pi, (i, j) in enumerate(PAIRS):
        if (P >> i) & 1 and (P >> j) & 1:
            v |= 1 << (3 + pi)
    return v


SYM6 = {P: _sym6(P) for P in range(1, 8)}
# table: symmetric 6-bit pattern -> 7-bit point coefficient vector
SYMDEC = {}
for xmask in range(128):
    s = 0
    for P in range(1, 8):
        if (xmask >> (P - 1)) & 1:
            s ^= SYM6[P]
    if s not in SYMDEC or xmask < SYMDEC[s]:
        SYMDEC[s] = xmask
assert len(SYMDEC) == 64


def sym_decompose(T):
    """T symmetric in V (x) V (x) Lambda -> tuple t[P] (P=1..7) of Lambda
    vectors with T = sum_P P P^T (x) t_P.  Unique up to adding one common
    vector to all t_P."""
    assert antisym_class(T) == 0
    t = [0] * 8
    for k in range(5):
        s = 0
        for i in range(3):
            if entry(T, i, i, k):
                s |= 1 << i
        for pi, (i, j) in enumerate(PAIRS):
            if entry(T, i, j, k):
                s |= 1 << (3 + pi)
        x = SYMDEC[s]
        for P in range(1, 8):
            if (x >> (P - 1)) & 1:
                t[P] |= 1 << k
    chk = 0
    for P in range(1, 8):
        if t[P]:
            chk ^= ppt(P, t[P])
    assert chk == T
    return tuple(t)


# ---------------------------------------------------------- vector spaces
class Space:
    """Subspace of F_2^n; echelon basis with distinct leading bits, kept in
    descending order of the leading bit.  reduce() is the linear projection
    that clears all pivot bits."""

    __slots__ = ("vecs",)

    def __init__(self, vecs=()):
        self.vecs = []
        for v in vecs:
            self.add(v)

    def copy(self):
        s = Space()
        s.vecs = list(self.vecs)
        return s

    def reduce(self, v):
        for b in self.vecs:
            if (v >> (b.bit_length() - 1)) & 1:
                v ^= b
        return v

    def add(self, v):
        v = self.reduce(v)
        if not v:
            return False
        h = v.bit_length()
        i = 0
        while i < len(self.vecs) and self.vecs[i].bit_length() > h:
            i += 1
        self.vecs.insert(i, v)
        return True

    def contains(self, v):
        return self.reduce(v) == 0

    @property
    def dim(self):
        return len(self.vecs)

    def vectors(self):
        return list(self.vecs)


# --------------------------------------------- subspaces of Lambda (masks)
def elements(mask):
    return list(bits(mask))


@functools.lru_cache(maxsize=None)
def span_add(mask, v):
    if (mask >> v) & 1:
        return mask
    r = mask
    for e in bits(mask):
        r |= 1 << (e ^ v)
    return r


@functools.lru_cache(maxsize=None)
def span_sum(m1, m2):
    r = m1
    for e in bits(m2):
        r = span_add(r, e)
    return r


def mdim(mask):
    return mask.bit_count().bit_length() - 1


def basis_of(mask):
    b = []
    cur = 1
    for e in bits(mask):
        if not (cur >> e) & 1:
            b.append(e)
            cur = span_add(cur, e)
    return b
