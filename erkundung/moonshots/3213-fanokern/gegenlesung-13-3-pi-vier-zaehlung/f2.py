"""Small F2 helpers. Vectors are Python ints (bit i = coordinate i)."""


def rank(vectors):
    """Rank over F2 of an iterable of int bit-vectors."""
    basis = {}  # leading bit -> vector
    r = 0
    for v in vectors:
        while v:
            h = v.bit_length() - 1
            if h in basis:
                v ^= basis[h]
            else:
                basis[h] = v
                r += 1
                break
    return r


def in_line(x, p, d=0):
    """x in span<p, d> over F2 (points as ints 1..7, 0 allowed)."""
    return x in (0, p, d, p ^ d)


POINTS = range(1, 8)          # nonzero vectors of A = F2^3
LABELS = range(1, 4)          # nonzero labels in T = F2^2 (bit0 = e1, bit1 = e2)


def lbit(l, i):
    return (l >> i) & 1
