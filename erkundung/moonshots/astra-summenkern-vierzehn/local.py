"""Active equations in one color, including one dependency of pure rights."""
from collections import defaultdict
from functools import lru_cache
from itertools import combinations, product

from active import A, label, sums

LABELS = (1, 2, 3)


def equations(k, points, labels, v):
    a = [p * (v >> i & 1) for i, p in enumerate(points)]
    h = sums(*a[:2])
    diff = [x ^ h[l] for x, l in zip(a, labels)]
    diff.extend(h[l] for l in LABELS if not label(k, l))
    return h, diff


@lru_cache(32768)
def transverse(k, points, labels):
    # Count distinct transverse reference pairs, ignoring free bits of Y.
    pairs = set()
    for a, b in product((0, points[0]), (0, points[1])):
        h = sums(a, b)
        if any(h[l] and not label(k, l) for l in LABELS):
            continue
        if all(h[l] in (0, p) for p, l in zip(points, labels)):
            pairs.add((a, b))
    return len(pairs).bit_length() - 1


@lru_cache(32768)
def missing(k, points, labels):
    unseen = {l for l in LABELS if label(k, l)}
    for v in range(1 << len(points)):
        h, diff = equations(k, points, labels, v)
        errors = set(diff) - {0}
        if len(errors) <= 1:
            unseen = {l for l in unseen if h[l] == 0 or h[l] in errors}
            if not unseen:
                break
    return frozenset(unseen)


def lower(m, k, points, labels, gap):
    return (m + 4 - points.count(0) - 3 * transverse(k, points, labels) + 3 * gap) // 2


@lru_cache(4096)
def table(k, points, labels, pivot, r):
    # A common pivot bit for each discrepancy, including the kernel equations.
    tab = defaultdict(set)
    for v in range(1 << len(points)):
        h, diff = equations(k, points, labels, v)
        if set(diff) <= {0, r, pivot, r ^ pivot}:
            code = tuple(x not in (0, r) for x in diff)
            tab[code].add(tuple(0 if x in (0, r) else
                                1 if x in (pivot, r ^ pivot) else 2 for x in h))
    return tab


@lru_cache(4096)
def possible(k, points, labels, slots):
    pivot, *rest = slots
    for n in range(max(0, 3 - len(slots)), 8 - len(slots)):
        for tail in combinations(sorted(set(A) - set(slots)), n):
            tabs = [table(k, points, labels, pivot, r) for r in rest + list(tail)]
            unseen = set(missing(k, points, labels))
            for code in set.intersection(*(set(tab) for tab in tabs)):
                for l in tuple(unseen):
                    values = {row[l] for tab in tabs for row in tab[code]}
                    if 2 in values or len(values) > 1:
                        unseen.remove(l)
            if not unseen:
                return True
    return False
