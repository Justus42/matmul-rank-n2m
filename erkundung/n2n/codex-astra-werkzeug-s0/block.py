"""Finite specializations of the local block, GF(8) = GF(2)[t]/(t^3+t+1)."""
from functools import reduce
from operator import xor


def mul(a, b):
    result = 0
    while b:
        if b & 1:
            result ^= a
        b >>= 1
        a <<= 1
        if a & 8:
            a ^= 11
    return result


def power(a, n):
    return reduce(mul, [a] * n, 1)


def inv(a):
    assert a
    return power(a, 6)


def outer(a, b):
    return [mul(x, y) for x in a for y in b]


def scale(x, row):
    return [mul(x, y) for y in row]


def add(*rows):
    return [reduce(xor, col) for col in zip(*rows, strict=True)]


def rank(rows):
    pivots = {}
    for row in rows:
        for i, p in pivots.items():
            row = add(row, scale(row[i], p))
        if any(row):
            i = next(i for i, x in enumerate(row) if x)
            pivots[i] = scale(inv(row[i]), row)
    return len(pivots)


def moment_weights(nodes, s, factor):
    # Coefficient of T^s in the Lagrange basis at each node.
    assert len(set(nodes)) == 8
    for x in nodes:
        poly, den = [1], 1
        for y in nodes:
            if x != y:
                poly = add([0] + poly, scale(y, poly) + [0])
                den = mul(den, x ^ y)
        yield mul(factor, mul(poly[s], inv(den)))


def rows(z):
    for offset, s in [(0, 2), (2, 5)]:
        for first in (True, False):
            for d in (0, 1):
                u = 1 ^ mul(d, z) if first else 1
                lam = mul(u, inv(z)) if first else 1
                nodes = [mul(mul(t, z), inv(u)) if first else t ^ mul(d, z)
                         for t in range(8)]
                weights = moment_weights(nodes, s if first else s-1,
                                         1 ^ z if first else 1)
                for t, (q, weight) in enumerate(zip(nodes, weights, strict=True)):
                    a, c = [u, mul(q, u)], [d, t] if first else [0, d]
                    b, j = [0]*4, [0]*4
                    b[offset:offset+2] = scale(lam, [z, q])
                    j[offset:offset+2] = [d, 0] if first else [1, d]
                    yield (q, mul(weight, inv(lam)), outer([1, q], b),
                           outer(scale(inv(u), c), b), outer([1, q], j),
                           outer(a, b), outer(c, j), add(outer(c, b), outer(a, j)))


def check(z):
    q, h, p, left, right, ab, cj, mid = zip(*rows(z))
    chain = [[mul(x, power(t, i)) for x, t in zip(h, q)] for i in range(7)]
    assert rank(chain) == 7
    assert rank(p) == 6 and rank(ab + cj + mid) == 8
    images = []
    for i, vec in enumerate(chain[:6]):
        def pair(matrix):
            return add(*(scale(x, row) for x, row in zip(vec, matrix)))
        assert not any(pair(p))
        image = pair(left)
        assert image == pair(right)  # minus is plus in characteristic two
        expected = [v for j in (i, i+1) for s in (2, 5)
                    for v in (z * int(j == s), int(j+1 == s))]
        assert image == expected
        images.append(image)
    assert rank(images) == rank(list(p) + images) == 6
    print(f"z={z}: rows={len(q)} rank(G)=6 hull=8 D=5 H=6 F5=6")


if __name__ == "__main__":
    for value in range(2, 8):
        check(value)
