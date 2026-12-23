"""Small exact linear algebra over F_2, with vectors stored as integers."""

from functools import reduce
from operator import xor


def bits(word):
    while word:
        bit = word & -word
        yield bit.bit_length() - 1
        word ^= bit


def dot(left, right):
    return (left & right).bit_count() & 1


def combine(word, vectors):
    return reduce(xor, (vectors[i] for i in bits(word)), 0)


def basis(vectors):
    pivots = {}
    for value in vectors:
        while value:
            pivot = value.bit_length() - 1
            if pivot not in pivots:
                pivots[pivot] = value
                break
            value ^= pivots[pivot]
    return pivots


def remainder(value, pivots):
    for pivot in sorted(pivots, reverse=True):
        if value >> pivot & 1:
            value ^= pivots[pivot]
    return value


def kernel(rows, width):
    pivots = basis(rows)
    result = []
    for i in range(width):
        if i not in pivots:
            value = 1 << i
            for pivot in sorted(pivots):
                value |= dot(pivots[pivot], value) << pivot
            result.append(value)
    return result


def span(vectors):
    values = [0]
    for vector in vectors:
        values += [vector ^ value for value in values]
    return values


def transpose(columns, width):
    return [sum((value >> row & 1) << i for i, value in enumerate(columns))
            for row in range(width)]


def cross(left, right):
    return sum((((left >> j & 1) * (right >> k & 1))
                ^ ((left >> k & 1) * (right >> j & 1))) << i
               for i, (j, k) in enumerate(((1, 2), (2, 0), (0, 1))))


def tensor(left, right, width):
    return sum(right << (width * i) for i in bits(left))


def multiply(left, right):
    return reduce(xor, (left << i for i in bits(right)), 0)


def split(value, width):
    return value & ((1 << width) - 1), value >> width


def _field_product(left, right):
    value = multiply(left, right)
    while value.bit_length() > 7:
        value ^= 0b10000011 << (value.bit_length() - 8)
    return value


GF128 = tuple(tuple(_field_product(a, b) for b in range(128)) for a in range(128))
GF128_INVERSE = (0,) + tuple(GF128[a].index(1) for a in range(1, 128))


def generic_full_rank(labeled_left, dimension):
    """Test rank 3*dimension for rows i tensor (a + z*b)."""
    width = 3 * dimension
    if not width:
        return True
    pivots = {}
    for i, left in labeled_left:
        a, b = split(left, 3)
        v = [((a >> k & 1) | ((b >> k & 1) << 1)) if i >> j & 1 else 0
             for j in range(dimension) for k in range(3)]
        for col, value in enumerate(v):
            if not value:
                continue
            if col not in pivots:
                inv = GF128_INVERSE[value]
                pivots[col] = [GF128[inv][entry] for entry in v]
                if len(pivots) == width:
                    return True
                break
            v = [x ^ GF128[value][y] for x, y in zip(v, pivots[col])]
    return False
