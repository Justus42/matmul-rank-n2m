# Außerhalb der Stufen, ungeprüft, kein Status.
"""Exact arithmetic for the support-rank diagnosis.

* Polynomials over GF(2) and GF(3) in one variable z:
    GF(2)[z]: Python int, bit i = coefficient of z^i.
    GF(3)[z]: bit-sliced pair (P1, P2) of ints; bit i of P1 set <=> coeff of
              z^i is 1, bit i of P2 set <=> coeff is 2 (never both).
* rank_bareiss: rank over the fraction field GF(p)(z) of a matrix with
  entries in GF(p)[z], by fraction-free (Bareiss) elimination with full
  pivoting. Every division is checked to be exact (assertion).
* ZechField: GF(p^k) with Zech logarithms, used only for the control rank
  of a matrix at random points z in GF(p^k).

Standard library only.
"""

import random


# --------------------------------------------------------------------------
# polynomial rings GF(p)[z]
# --------------------------------------------------------------------------

class PolyGF2:
    p = 2
    zero = 0
    one = 1

    @staticmethod
    def iszero(a):
        return a == 0

    @staticmethod
    def add(a, b):
        return a ^ b

    sub = add

    @staticmethod
    def neg(a):
        return a

    @staticmethod
    def mul(a, b):
        if a.bit_length() < b.bit_length():
            a, b = b, a
        r = 0
        while b:
            low = b & -b
            r ^= a << (low.bit_length() - 1)
            b ^= low
        return r

    @staticmethod
    def deg(a):
        return a.bit_length() - 1

    @staticmethod
    def divexact(a, b):
        if b == 0:
            raise ZeroDivisionError
        q = 0
        db = b.bit_length()
        while a and a.bit_length() >= db:
            s = a.bit_length() - db
            q ^= 1 << s
            a ^= b << s
        assert a == 0, "division not exact"
        return q

    @staticmethod
    def const(c):
        return c % 2

    @staticmethod
    def linear(c0, c1):
        """c0 + c1*z with c0, c1 in GF(2)."""
        return (c0 % 2) | ((c1 % 2) << 1)

    @staticmethod
    def from_coeffs(cs):
        r = 0
        for i, c in enumerate(cs):
            if c % 2:
                r |= 1 << i
        return r


def _add3(a, b):
    a1, a2 = a
    b1, b2 = b
    nb = ~(b1 | b2)
    na = ~(a1 | a2)
    return ((a1 & nb) | (b1 & na) | (a2 & b2),
            (a2 & nb) | (b2 & na) | (a1 & b1))


class PolyGF3:
    p = 3
    zero = (0, 0)
    one = (1, 0)

    @staticmethod
    def iszero(a):
        return a[0] == 0 and a[1] == 0

    add = staticmethod(_add3)

    @staticmethod
    def neg(a):
        return (a[1], a[0])

    @staticmethod
    def sub(a, b):
        return _add3(a, (b[1], b[0]))

    @staticmethod
    def mul(a, b):
        a1, a2 = a
        b1, b2 = b
        acc = (0, 0)
        m = b1
        while m:
            low = m & -m
            i = low.bit_length() - 1
            acc = _add3(acc, (a1 << i, a2 << i))
            m ^= low
        m = b2
        while m:
            low = m & -m
            i = low.bit_length() - 1
            acc = _add3(acc, (a2 << i, a1 << i))
            m ^= low
        return acc

    @staticmethod
    def deg(a):
        return max(a[0].bit_length(), a[1].bit_length()) - 1

    @staticmethod
    def divexact(a, b):
        db = PolyGF3.deg(b)
        if db < 0:
            raise ZeroDivisionError
        lc2 = (b[1] >> db) & 1          # leading coefficient of b is 2?
        q1 = q2 = 0
        while True:
            da = PolyGF3.deg(a)
            if da < db:
                break
            s = da - db
            ca2 = (a[1] >> da) & 1      # leading coefficient of a is 2?
            f2 = ca2 ^ lc2              # factor c_a / c_b is 2?
            if f2:
                q2 |= 1 << s
                a = _add3(a, (b[0] << s, b[1] << s))      # a - 2 z^s b = a + z^s b
            else:
                q1 |= 1 << s
                a = _add3(a, (b[1] << s, b[0] << s))      # a - z^s b
        assert a == (0, 0), "division not exact"
        return (q1, q2)

    @staticmethod
    def const(c):
        c %= 3
        return (1 if c == 1 else 0, 1 if c == 2 else 0)

    @staticmethod
    def linear(c0, c1):
        c0 %= 3
        c1 %= 3
        return ((1 if c0 == 1 else 0) | ((1 if c1 == 1 else 0) << 1),
                (1 if c0 == 2 else 0) | ((1 if c1 == 2 else 0) << 1))

    @staticmethod
    def from_coeffs(cs):
        p1 = p2 = 0
        for i, c in enumerate(cs):
            c %= 3
            if c == 1:
                p1 |= 1 << i
            elif c == 2:
                p2 |= 1 << i
        return (p1, p2)


POLY = {2: PolyGF2, 3: PolyGF3}


def rank_bareiss(rows, R):
    """Rank over GF(p)(z) of the matrix `rows` (list of lists of elements of
    the polynomial ring R). Fraction-free elimination with full pivoting
    (lowest-degree pivot); every division by the previous pivot is checked
    to be exact. The input is not modified."""
    M = [list(r) for r in rows if any(not R.iszero(x) for x in r)]
    if not M:
        return 0
    nr, nc = len(M), len(M[0])
    prev = R.one
    rank = 0
    for k in range(min(nr, nc)):
        best = None
        for i in range(k, nr):
            row = M[i]
            for j in range(k, nc):
                x = row[j]
                if not R.iszero(x):
                    d = R.deg(x)
                    if best is None or d < best[0]:
                        best = (d, i, j)
                        if d == 0:
                            break
            if best is not None and best[0] == 0:
                break
        if best is None:
            break
        _, pi, pj = best
        M[k], M[pi] = M[pi], M[k]
        if pj != k:
            for row in M:
                row[k], row[pj] = row[pj], row[k]
        piv = M[k][k]
        rowk = M[k]
        for i in range(k + 1, nr):
            row = M[i]
            a = row[k]
            if R.iszero(a):
                if prev != R.one:
                    for j in range(k + 1, nc):
                        row[j] = R.divexact(R.mul(piv, row[j]), prev)
                else:
                    for j in range(k + 1, nc):
                        row[j] = R.mul(piv, row[j])
            else:
                for j in range(k + 1, nc):
                    v = R.sub(R.mul(piv, row[j]), R.mul(a, rowk[j]))
                    row[j] = R.divexact(v, prev) if prev != R.one else v
            row[k] = R.zero
        prev = piv
        rank += 1
    return rank


# --------------------------------------------------------------------------
# GF(p^k) with Zech logarithms (control computations only)
# --------------------------------------------------------------------------

class ZechField:
    """Elements are logarithms 0..q-2 to a primitive element; ZERO = -1."""

    ZERO = -1

    def __init__(self, p, k, seed=12345):
        self.p, self.k = p, k
        q = p ** k
        self.q = q
        rng = random.Random(seed)
        while True:
            low = [rng.randrange(p) for _ in range(k)]
            if low[0] == 0:
                continue
            exp = self._try_primitive(low)
            if exp is not None:
                break
        self.modulus_low = low  # x^k = -(low[0] + low[1] x + ...)
        self.exp = exp
        log = [0] * q
        for i, v in enumerate(exp):
            log[v] = i
        self.log = log
        n = q - 1
        self.n = n
        # Zech: Z[i] = log(1 + alpha^i), or ZERO if 1 + alpha^i = 0
        zech = [0] * n
        for i in range(n):
            v = exp[i]
            d0 = v % p
            w = v - d0 + (d0 + 1) % p
            zech[i] = log[w] if w != 0 else -1
        self.zech = zech
        self.minus_one = 0 if p == 2 else n // 2

    def _try_primitive(self, low):
        """Return the table of powers of x modulo x^k + low(x) if x has
        order p^k - 1, else None. Elements encoded base p, digit i = coeff
        of x^i."""
        p, k = self.p, self.k
        q = p ** k
        top = p ** (k - 1)
        # contributions of x^k, scaled by digit c, as digit vectors
        red = []
        for c in range(p):
            red.append([(-c * a) % p for a in low])
        exp = [0] * (q - 1)
        digits = [0] * k
        digits[0] = 1
        v = 1
        for i in range(q - 1):
            if i > 0 and v == 1:
                return None
            exp[i] = v
            # multiply by x
            c = digits[-1]
            digits = [0] + digits[:-1]
            if c:
                r = red[c]
                digits = [(d + e) % p for d, e in zip(digits, r)]
            v = 0
            for d in reversed(digits):
                v = v * p + d
        if v != 1:
            return None
        return exp

    def from_int(self, c):
        c %= self.p
        return -1 if c == 0 else self.log[c]

    def mul(self, a, b):
        if a < 0 or b < 0:
            return -1
        s = a + b
        return s - self.n if s >= self.n else s

    def add(self, a, b):
        if a < 0:
            return b
        if b < 0:
            return a
        d = b - a
        if d < 0:
            d += self.n
        z = self.zech[d]
        if z < 0:
            return -1
        s = a + z
        return s - self.n if s >= self.n else s

    def neg(self, a):
        if a < 0:
            return -1
        s = a + self.minus_one
        return s - self.n if s >= self.n else s

    def inv(self, a):
        assert a >= 0
        return 0 if a == 0 else self.n - a

    def random_element(self, rng):
        return rng.randrange(self.n)  # nonzero

    def rank(self, rows):
        """Rank of a matrix with entries in log representation."""
        M = [list(r) for r in rows]
        if not M:
            return 0
        nr, nc = len(M), len(M[0])
        rank = 0
        r0 = 0
        for c in range(nc):
            piv = None
            for i in range(r0, nr):
                if M[i][c] >= 0:
                    piv = i
                    break
            if piv is None:
                continue
            M[r0], M[piv] = M[piv], M[r0]
            prow = M[r0]
            ip = self.inv(prow[c])
            for i in range(r0 + 1, nr):
                row = M[i]
                a = row[c]
                if a < 0:
                    continue
                f = self.neg(self.mul(a, ip))
                for j in range(c + 1, nc):
                    if prow[j] >= 0:
                        row[j] = self.add(row[j], self.mul(f, prow[j]))
                row[c] = -1
            r0 += 1
            rank += 1
            if r0 == nr:
                break
        return rank
