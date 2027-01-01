"""Binary rows, normalized scalar wedge masks and local active equations."""
from functools import lru_cache
from itertools import permutations, product

A = range(1, 8)
F = [(p, q, p ^ q) for p, q in permutations(A, 2)]


def xor(values):
    result = 0
    for v in values:
        result ^= v
    return result


GL = [tuple(xor(b[i] for i in range(3) if j >> i & 1) for j in range(8))
      for b in permutations(A, 3) if xor(b)]


def normal(p, q):
    return next(x for x in A if (x & p).bit_count() % 2 == (x & q).bit_count() % 2 == 0)


def insert(basis, v):
    while v:
        i = v.bit_length() - 1
        if i not in basis:
            basis[i] = v
            return True
        v ^= basis[i]
    return False


def red(basis, v):
    for i in sorted(basis, reverse=True):
        if v >> i & 1:
            v ^= basis[i]
    return v


def tensor(p, x):
    assert 0 <= x < (1 << 64)
    return xor(x << (i * 64) for i in range(3) if p >> i & 1)


def ref(p, n):
    return tuple(0 if i == n else p for i in range(3))


def allowed(points, forms):
    return all((p & w).bit_count() % 2 == 0 for p, w in zip(points, forms))


def masks(u):
    # K encodes 0, lines 1,2,3 and the full space 4. Fix the Y at point 1.
    first = ref(1, 0)
    for n, K in enumerate(((4, 0, 0), (1, 2, 0), (1, 3, 0))):
        if not u and n == 2:
            continue
        for second in (F if u else [ref(p, n) for p in (1, 2)]):
            for a, b in product((2, 4, 6), A):
                w = (0, a, a)
                v = ((0, b, b), (b, 0, b), (b, a, b ^ a))[n]
                if a == b or not allowed(second, v):
                    continue
                forms = (w, v, tuple(x ^ y for x, y in zip(w, v)))
                keys = [(P, l) for l, t in enumerate(forms, 1) for P in F
                        if allowed(P, t) and (P, l) != (second, 2)]
                yield K, first, second, keys


def representatives(u):
    # Downstream tests only use these data. No need to identify the covectors.
    seen = set()
    for K, R, S, keys in masks(u):
        canon = min((K, tuple(g[x] for x in R + S),
                     tuple(sorted((g[p], g[q], l) for (p, q, _), l in keys)))
                    for g in GL)
        if canon not in seen:
            seen.add(canon)
            yield K, R, S, keys


def label(k, l):
    return 0 if k == 4 else l if k == 0 else int(k != l)


def sums(a, b):
    return (0, a, b, a ^ b)


@lru_cache(None)
def budget(k, pts, labs, m):
    local = [label(k, l) for l in labs]
    for d in set(local) - {0}:
        if len({p for p, l in zip(pts, local) if l == d}) > 2:
            return 99
    rows = set()
    for a, b in product((0, pts[0]), (0, pts[1])):
        h = sums(a, b)
        if any(h[l] and not label(k, l) for l in (1, 2, 3)):
            continue
        if all(h[l] in (0, p) for p, l in zip(pts, labs)):
            rows.add((a, b))
    assert len(rows) in (1, 2, 4)
    t = len(rows).bit_length() - 1
    return (m + 4 - pts.count(0) - 3*t) // 2


@lru_cache(None)
def blocks(k, pts, labs):
    # A row lives in the transverse part (r=0) or in the pure group r.
    # A single nonzero discrepancy determines r uniquely.
    rows = [[] for _ in range(8)]
    for v in range(128):
        a = [p * (v >> j & 1) for j, p in enumerate(pts)]
        h = sums(a[0], a[1])
        diff = {x ^ h[l] for x, l in zip(a, labs)}
        diff.update(h[l] for l in (1, 2, 3) if not label(k, l))
        diff.discard(0)
        if len(diff) <= 1:
            rows[next(iter(diff), 0)].append(v)
    # For each point, take a basis modulo the common transverse subspace.
    shared = {}
    out = []
    for p, values in enumerate(rows):
        B = shared.copy() if p else shared
        for v in values:
            if insert(B, v):
                out.append((p, v))
    return out


def visible(k, pts, labs):
    for l in (1, 2, 3):
        if not label(k, l):
            continue
        if not any(xor(pts[i] for i in range(2) if (v & l) >> i & 1) not in (0, p)
                   for p, v in blocks(k, pts, labs)):
            return False
    return True


def core_rank(K, pos, labs, support):
    # Universal right space, one copy per allowed scalar basis row.
    V, groups = [], []
    for c, pts in enumerate(zip(*pos)):
        row = [0]*7
        for p, v in blocks(K[c], pts, labs):
            if p and p not in support[c]:
                continue
            b = 1 << len(groups)
            groups.append((c, p))
            for i in range(7):
                if v >> i & 1:
                    row[i] ^= b
        V.append(row)
    relations = {}
    for triple in zip(*V):
        insert(relations, xor(triple))
    V = [[red(relations, x) for x in row] for row in V]
    pure = {}
    local = [{}, {}, {}]
    for i, (c, p) in enumerate(groups):
        t = tensor(p, red(relations, 1 << i))
        insert(pure, t)
        insert(local[c], t)
    for c, pts in enumerate(zip(*pos)):
        h = sums(*(tensor(pts[j], V[c][j]) for j in (0, 1)))
        if any(label(K[c], l) and not red(local[c], h[l]) for l in (1, 2, 3)):
            return -1
    cross = [tensor(t[1], z) for t, z in zip(pos, V[2])]
    h = sums(*cross[:2])
    return sum(insert(pure, v ^ h[l]) for l, v in zip(labs[2:], cross[2:]))
