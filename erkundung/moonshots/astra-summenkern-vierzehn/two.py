"""Two Omega references. Enumerate at most five further keys, then extend."""
from collections import Counter
from itertools import combinations, product

from active import A, F, allowed
from check import frame_bounds, slot
from support import core_orbits
from local import lower, missing


def cases():
    for K in ((4, 0, 0), (1, 2, 0), (1, 3, 0)):
        a = (0, 1, 1)
        b = (0, 2, 2) if K[0] == 4 else (2, 0, 2)
        c = tuple(x ^ y for x, y in zip(a, b))
        forms = (a, c) if K[1] == 3 else (a, b, c)
        keys = [(P, l) for l, w in enumerate(forms, 1) for P in F if allowed(P, w)]
        for R, i in keys:
            for S, j in keys:
                if i == 1 and j == 2:
                    yield K, R, S, [x for x in keys if x not in ((R, i), (S, j))]


def bounds(K, pos, labs, m, price):
    colors = list(zip(K, zip(*pos)))
    base = [lower(m, k, p, labs, 0) for k, p in colors]
    if sum(base) + 3 * price > 2*m - 3:
        return
    gaps = [int(bool(missing(k, p, labs))) for k, p in colors]
    # It suffices to add two units per required point relation, allowing
    # overlap with the one unit already required by missing visibility.
    for i in range(price + 1):
        for j in range(price - i + 1):
            required = (i, j, price-i-j)
            d = [max(x, 2*y) for x, y in zip(gaps, required)]
            b = tuple(lower(m, k, p, labs, g) for (k, p), g in zip(colors, d))
            if sum(b) <= 2*m - 3:
                yield b, d


def run():
    orbits = core_orbits()
    counts = Counter()
    for K, R, S, pool in cases():
        counts['masks'] += 1
        assert all(n < 5 for c, p in product(range(3), A)
                   for n in slot(K, R, S, pool, c, p))
        for n in range(6):
            for keys in combinations(pool, n):
                pos, labs = zip((R, 1), (S, 2), *keys)
                if max(Counter(pos).values()) > 2:
                    continue
                counts[str(n)] += 1
                for m in (12, 13, 14):
                    price = 0 if n == 5 else 1 if n == 4 or (n == 3 and m == 14) else 2
                    for beta, gaps in bounds(K, pos, labs, m, price):
                        assert n == 5 and not any(gaps) and sum(beta) == 2*m - 3
                        counts[str((m, beta))] += 1
                        assert frame_bounds(K, pos, labs)[:2] == (0, 0)
                        if m == 14:
                            assert all(tuple(12-len(set(col)) for col in zip(*T)) != beta
                                       for T in orbits[12])
                        for P, l in pool:
                            if (P, l) in keys or pos.count(P) == 2:
                                continue
                            counts['extensions'] += 1
                            assert not list(bounds(K, pos+(P,), labs+(l,), m, 0))
    print("two", sorted(counts.items()))


if __name__ == '__main__':
    run()
