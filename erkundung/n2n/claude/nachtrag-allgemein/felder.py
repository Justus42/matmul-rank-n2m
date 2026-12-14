"""Small exact field implementations: rationals, GF(p), GF(2^k)."""
from fractions import Fraction
import random


class Rationals:
    name = "Q"
    char = 0

    def __init__(self):
        self.zero, self.one = Fraction(0), Fraction(1)

    def from_int(self, a):
        return Fraction(a)

    def add(self, a, b): return a + b
    def sub(self, a, b): return a - b
    def neg(self, a): return -a
    def mul(self, a, b): return a * b
    def inv(self, a): return 1 / a
    def is_zero(self, a): return a == 0

    def random(self, rnd):
        return Fraction(rnd.randint(-10**6, 10**6), rnd.randint(1, 10**6))


class GFp:
    def __init__(self, p):
        self.p, self.char, self.name = p, p, f"GF({p})"
        self.zero, self.one = 0, 1

    def from_int(self, a): return a % self.p
    def add(self, a, b): return (a + b) % self.p
    def sub(self, a, b): return (a - b) % self.p
    def neg(self, a): return (-a) % self.p
    def mul(self, a, b): return (a * b) % self.p
    def inv(self, a): return pow(a, self.p - 2, self.p)
    def is_zero(self, a): return a % self.p == 0
    def random(self, rnd): return rnd.randrange(self.p)


class GF2k:
    """GF(2^k) with elements as ints (polynomial basis)."""

    def __init__(self, k, modpoly):
        self.k, self.mod, self.char = k, modpoly, 2
        self.name = f"GF(2^{k})"
        self.zero, self.one = 0, 1

    def from_int(self, a): return a & 1
    def add(self, a, b): return a ^ b
    sub = add
    def neg(self, a): return a

    def mul(self, a, b):
        r = 0
        while b:
            if b & 1:
                r ^= a
            b >>= 1
            a <<= 1
            if a >> self.k:
                a ^= self.mod
        return r

    def inv(self, a):
        # a^(2^k - 2)
        e, r = (1 << self.k) - 2, 1
        while e:
            if e & 1:
                r = self.mul(r, a)
            a = self.mul(a, a)
            e >>= 1
        return r

    def is_zero(self, a): return a == 0
    def random(self, rnd): return rnd.randrange(1 << self.k)


def gf2_irreducible(k):
    """Find an irreducible polynomial of degree k over GF(2) (Rabin test)."""
    def pmulmod(a, b, m, deg):
        r = 0
        while b:
            if b & 1:
                r ^= a
            b >>= 1
            a <<= 1
            if a >> deg:
                a ^= m
        return r

    def pmod(a, m):
        dm = m.bit_length() - 1
        while a and a.bit_length() - 1 >= dm:
            a ^= m << (a.bit_length() - 1 - dm)
        return a

    def pgcd(a, b):
        while b:
            a, b = b, pmod(a, b)
        return a

    def x_pow_2i(i, m):
        x = 2
        for _ in range(i):
            x = pmulmod(x, x, m, k)
        return x

    primes = [q for q in range(2, k + 1) if k % q == 0 and all(q % d for d in range(2, q))]
    for m in range((1 << k) | 1, 1 << (k + 1), 2):
        if x_pow_2i(k, m) != 2:
            continue
        if all(pgcd(m, x_pow_2i(k // q, m) ^ 2) == 1 for q in primes):
            return m
    raise ValueError


# ---------- generic linear algebra (matrices as lists of rows) ----------

def rref(F, M):
    M = [row[:] for row in M]
    rows, cols = len(M), (len(M[0]) if M else 0)
    piv, r = [], 0
    for c in range(cols):
        p = next((i for i in range(r, rows) if not F.is_zero(M[i][c])), None)
        if p is None:
            continue
        M[r], M[p] = M[p], M[r]
        iv = F.inv(M[r][c])
        M[r] = [F.mul(iv, x) for x in M[r]]
        for i in range(rows):
            if i != r and not F.is_zero(M[i][c]):
                f = M[i][c]
                M[i] = [F.sub(x, F.mul(f, y)) for x, y in zip(M[i], M[r])]
        piv.append(c)
        r += 1
        if r == rows:
            break
    return M[:r], piv


def rank(F, M):
    if not M or not M[0]:
        return 0
    return len(rref(F, M)[1])


def nullspace(F, M, ncols=None):
    """Basis of {x : M x = 0} as list of vectors."""
    if not M:
        n = ncols
        return [[F.one if i == j else F.zero for i in range(n)] for j in range(n)]
    n = len(M[0])
    R, piv = rref(F, M)
    free = [c for c in range(n) if c not in piv]
    basis = []
    for f in free:
        v = [F.zero] * n
        v[f] = F.one
        for i, c in enumerate(piv):
            v[c] = F.neg(R[i][f])
        basis.append(v)
    return basis


def transpose(M):
    return [list(r) for r in zip(*M)]


def matmul(F, A, B):
    Bt = transpose(B)
    out = []
    for row in A:
        out.append([dot(F, row, col) for col in Bt])
    return out


def dot(F, u, v):
    s = F.zero
    for a, b in zip(u, v):
        if not F.is_zero(a) and not F.is_zero(b):
            s = F.add(s, F.mul(a, b))
    return s


class Dual:
    """Dual numbers F[eps]/(eps^2) over a base field; inverses only of units.

    Used to differentiate rational functions of z: evaluate at z + eps.
    is_zero tests the whole number; pivots in rref must be units, so callers use
    rref_dual below, which pivots on entries with nonzero real part.
    """

    def __init__(self, F):
        self.F, self.char = F, F.char
        self.name = f"{F.name}[eps]"
        self.zero, self.one = (F.zero, F.zero), (F.one, F.zero)

    def from_int(self, a): return (self.F.from_int(a), self.F.zero)
    def lift(self, a): return (a, self.F.zero)
    def add(self, a, b): return (self.F.add(a[0], b[0]), self.F.add(a[1], b[1]))
    def sub(self, a, b): return (self.F.sub(a[0], b[0]), self.F.sub(a[1], b[1]))
    def neg(self, a): return (self.F.neg(a[0]), self.F.neg(a[1]))

    def mul(self, a, b):
        F = self.F
        return (F.mul(a[0], b[0]), F.add(F.mul(a[0], b[1]), F.mul(a[1], b[0])))

    def inv(self, a):
        F = self.F
        i0 = F.inv(a[0])
        return (i0, F.neg(F.mul(F.mul(a[1], i0), i0)))

    def is_zero(self, a): return self.F.is_zero(a[0]) and self.F.is_zero(a[1])
    def is_unit(self, a): return not self.F.is_zero(a[0])


def solve_dual(D, M, rhs):
    """Solve M x = rhs over dual numbers, M square with unit determinant."""
    k = len(M)
    A = [row[:] + [b] for row, b in zip(M, rhs)]
    for c in range(k):
        p = next(i for i in range(c, k) if D.is_unit(A[i][c]))
        A[c], A[p] = A[p], A[c]
        iv = D.inv(A[c][c])
        A[c] = [D.mul(iv, x) for x in A[c]]
        for i in range(k):
            if i != c and not D.is_zero(A[i][c]):
                f = A[i][c]
                A[i] = [D.sub(x, D.mul(f, y)) for x, y in zip(A[i], A[c])]
    return [A[i][k] for i in range(k)]


class GF3k:
    """GF(3^k), elements as tuples of k coefficients in {0,1,2} (polynomial basis)."""

    def __init__(self, k, modpoly):
        # modpoly: list of k+1 coefficients, monic, low degree first
        self.k, self.mod, self.char = k, modpoly, 3
        self.name = f"GF(3^{k})"
        self.zero = (0,) * k
        self.one = (1,) + (0,) * (k - 1)

    def from_int(self, a):
        return ((a % 3),) + (0,) * (self.k - 1)

    def elem(self, coeffs):
        c = list(coeffs) + [0] * (self.k - len(coeffs))
        return tuple(x % 3 for x in c)

    def add(self, a, b): return tuple((x + y) % 3 for x, y in zip(a, b))
    def sub(self, a, b): return tuple((x - y) % 3 for x, y in zip(a, b))
    def neg(self, a): return tuple((-x) % 3 for x in a)

    def mul(self, a, b):
        k = self.k
        prod = [0] * (2 * k - 1)
        for i, x in enumerate(a):
            if x:
                for j, y in enumerate(b):
                    if y:
                        prod[i + j] += x * y
        for d in range(2 * k - 2, k - 1, -1):
            c = prod[d] % 3
            if c:
                for i in range(k + 1):
                    prod[d - k + i] -= c * self.mod[i]
        return tuple(x % 3 for x in prod[:k])

    def inv(self, a):
        e, r = 3 ** self.k - 2, self.one
        while e:
            if e & 1:
                r = self.mul(r, a)
            a = self.mul(a, a)
            e >>= 1
        return r

    def is_zero(self, a): return not any(a)
    def random(self, rnd): return tuple(rnd.randrange(3) for _ in range(self.k))


def gf3_irreducible(k, rnd):
    """Random monic irreducible polynomial of degree k over GF(3) (k prime): test
    x^(3^k) = x mod f and that f has no root (enough for prime k)."""
    assert all(k % d for d in range(2, k))
    while True:
        f = [rnd.randrange(3) for _ in range(k)] + [1]
        if f[0] == 0 or any(sum(c * pow(x, i, 3) for i, c in enumerate(f)) % 3 == 0
                            for x in range(3)):
            continue
        F = GF3k(k, f)
        x = F.elem([0, 1])
        y = x
        for _ in range(k):  # y = x^(3^k)
            y = F.mul(F.mul(y, y), y)
        if y == x:
            return f
