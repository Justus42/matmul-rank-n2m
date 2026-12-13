"""Binary masks. A subspace contains bit 2**a for each vector a, including 0."""
from collections import defaultdict
from itertools import permutations

POINTS = range(1, 8)
LINES = {n: tuple(y for y in POINTS if (n & y).bit_count() % 2 == 0) for n in POINTS}
COLORS = range(3)


def vectors(mask):
    while mask:
        low = mask & -mask
        yield low.bit_length() - 1
        mask ^= low


def dim(space):
    return space.bit_count().bit_length() - 1


def rank(xs):
    return sum(1 for _ in pivots(xs))


def pivots(xs):
    basis = {}
    for x in xs:
        while x:
            k = x.bit_length()
            if k not in basis:
                basis[k] = x
                yield x
                break
            x ^= basis[k]


def tensor(a, n):
    return sum(n << (3*i) for i in vectors(a))


def universe(e):
    return [(n, t, a) for n in POINTS for t in permutations(LINES[n])
            for a in range(1, 1 << e)]


def dependencies(star):
    """Kernel basis in coordinates of the entire term list."""
    basis = {}
    for j, x in star:
        v = 1 << j
        while x:
            k = x.bit_length()
            if k not in basis:
                basis[k] = x, v
                break
            y, w = basis[k]
            x ^= y
            v ^= w
        if not x:
            yield v


def audit(terms, e, cost):
    """Check B1 and compute the B2 gap twice, by local kernels and by gluing."""
    stars = defaultdict(list)
    columns = []
    rows = []
    for j, (n, t, a) in enumerate(terms):
        assert set(t) == set(LINES[n]) and 0 < a < (1 << e)
        b = tensor(a, n)
        columns.append(b)
        for c, y in enumerate(t):
            stars[y, c].append((j, b))
        x, y, z = [b << (3*e * (3*(p-1) + c)) for c, p in enumerate(t)]
        rows.extend((x ^ y, x ^ z))
    assert rank(columns) == 3*e
    total = 0
    relations = []
    for star in stars.values():
        d = rank(terms[j][2] for j, _ in star)
        total += d
        assert rank(b for _, b in star) == 2*d
        relations.extend(dependencies(star))
    assert total == cost
    gap = len(terms) - 3*e - rank(relations)
    assert gap == 2*cost - 3*e - rank(rows) >= 0
    return gap
