"""Group projected products by their equations over GF(512)."""
from itertools import product, permutations
from sys import argv


def mul(x, y):
    result = 0
    while y:
        if y & 1:
            result ^= x
        x = (x << 1) ^ (515 if x & 256 else 0)
        y >>= 1
    return result


inverse = [0] + [next(y for y in range(512) if mul(x, y) == 1) for x in range(1, 512)]


def reduce_rows(equations):
    pivots = {}
    for r in equations:
        for i, b in sorted(pivots.items()):
            r = [x ^ mul(r[i], y) for x, y in zip(r, b)]
        if any(r):
            i = next(i for i, v in enumerate(r) if v)
            b = [mul(inverse[r[i]], v) for v in r]
            for j, a in pivots.items():
                pivots[j] = [x ^ mul(a[i], y) for x, y in zip(a, b)]
            pivots[i] = b
    return tuple(tuple(b) for _, b in sorted(pivots.items()))


def equations(p, q, v):
    left = [((p >> i) & 1) + 2*((q >> i) & 1) for i in range(3)]
    right = [((v >> k) & 1) + 2*((v >> (4+k)) & 1) for k in range(4)]
    for i, j in [(0, 1), (0, 2), (1, 2)]:
        yield [mul(z, left[i]*((a >> j) & 1) ^ left[j]*((a >> i) & 1))
               for z, a in zip(right, (1, 3, 5, 7))]



def orbits(filename):
    # Polynomial coefficients, low degree first. Homogenize to degree two.
    reps = ['0111', '0131', '1111', '1121', '1131', '3373',
            '3343', '1231', '3613', '1331', '3513', '2351']
    with open(filename) as f:
        remaining = {tuple(map(int, line.split()[1:])) for line in f if line.startswith('pass')}
    assert len(remaining) == 167
    for rep in reps:
        r = tuple(map(int, rep))
        # Substitute s/(1+s), then multiply by (1+s)^2.
        other = tuple((5 if x & 1 else 0) ^ (6 if x & 2 else 0) ^
                      (4 if x & 4 else 0) for x in r)
        orbit = set()
        for p in (r, other):
            for v in permutations(p):
                scale = inverse[next(x for x in reversed(v) if x)]
                orbit.add(tuple(mul(x, scale) for x in v))
        assert orbit <= remaining
        remaining -= orbit
        print(rep, len(orbit))
    assert not remaining


if __name__ == "__main__":
    if len(argv) == 2:
        orbits(argv[1])
    else:
        groups = {}
        for p, q in product(range(8), repeat=2):
            if not (p | q):
                continue
            for v in range(1, 256):
                B = reduce_rows(equations(p, q, v))
                if not B or not p & 1:
                    word = sum(v << (8*k) for k in range(6) if (p | (q << 3)) >> k & 1)
                    groups.setdefault(B, []).append(word)
        for B, words in groups.items():
            print(len(B), *(x for b in B for x in b), len(words), *words)
