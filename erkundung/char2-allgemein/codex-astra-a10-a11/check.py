"""Small independent checks for sections 2, 5 and 7.5. Run with Python 3."""

from itertools import combinations, product
from math import comb


def dot(x, y):
    return sum(a * b for a, b in zip(x, y)) % 2


def add(x, y):
    return tuple(a ^ b for a, b in zip(x, y))


def cross(x, y):
    return tuple((x[i - 2] & y[i - 1]) ^ (x[i - 1] & y[i - 2])
                 for i in range(3))


def check_identities():
    """All local linear data over F2, including both ranks of (a,b)."""
    vectors = list(product(range(2), repeat=3))
    count = 0
    for a, b, p, x in product(vectors[4:], vectors, vectors, range(2)):
        n = cross(a, b)
        f = add(cross(a, p), n if x else (0, 0, 0))
        g = cross(b, p)
        assert not dot(a, f) and not dot(b, g)
        assert dot(a, g) == dot(b, f)
        for i in (1, 2):
            c = b[i] ^ (a[i] & b[0])
            assert f[3-i] == p[i] ^ (a[i] & p[0]) ^ (c & x)
            assert g[3-i] ^ (b[0] & f[3-i]) == c & (p[0] ^ (b[0] & x))
        count += 1
    print("Local identities:", count)
    for a, b, entries, h in product(vectors[4:], vectors,
                                    product(range(2), repeat=6), range(2)):
        x, y, z, u, v, w = entries
        columns = ((x, y, z), (y, u, v), (z, v, w))
        assert not sum(cross(a, p)[i] ^ (cross(a, b)[i] & h & a[i])
                       for i, p in enumerate(columns)) % 2
    print("Trace identities:", 4 * 8 * 64 * 2)


def check_dimensions():
    for m, k in product((10, 11), (8, 9)):
        dims = [comb(j+2, 2) + comb(j+1, 2) + (m-k)*comb(j, 2)
                for j in (2, 3, 4)]
        kernels = [d - r for d, r in zip(dims, (m, 2*m-1, 3*m+1))]
        assert kernels == [9-k, 3*(9-k) + m-10, 6*(9-k) + 3*(m-10)]
        print("m, k, kernel dimensions:", m, k, kernels)


def check_triples():
    """Enumerate possible relation supports after removing the four triples.

    Fix a first active triple and its six partners up to permutation.
    Every point of the first triple has two partners. Their six pairs
    among the other six points must be disjoint as edges.
    """
    outer = range(3, 9)
    pairs = list(combinations(outer, 2))
    matchings = [(a, b) for a, b in combinations(pairs, 2) if set(a).isdisjoint(b)]
    count = 0
    for rows in product(matchings, repeat=3):
        if len(set().union(*rows)) != 6:
            continue
        triples = [(0, 1, 2)] + [(i, *pair) for i, row in enumerate(rows)
                                  for pair in row]
        if any(sum(x in t for t in triples) in (1, 2) for x in outer):
            continue
        count += 1
        used = {p for t in triples for p in combinations(t, 2)}
        available = [set(combinations(t, 2)) for t in combinations(range(9), 3)
                     if used.isdisjoint(combinations(t, 2))]
        assert not any(a.isdisjoint(b) for a, b in combinations(available, 2))
    assert count > 0
    print("Seven-triple supports:", count, "Extendible by two triples: 0")


if __name__ == "__main__":
    check_identities()
    check_dimensions()
    check_triples()
