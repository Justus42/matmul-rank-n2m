"""Q11 with multiplicity two, direct color sums at the thin intersections P_i."""
from collections import Counter
from functools import reduce
from itertools import combinations, permutations, product

from fano import COLORS, audit, dim, universe, vectors

I = range(3)
PERMS = list(permutations(COLORS))
E = 65535
U = (15, 4369, 33825)  # (a,0), (0,a), (a,a)
W = (0, U[0], U[1], E, U[2], E, E, E)
TERMS = [(n, t, a) for n, t, a in universe(4) if W[n] >> a & 1]


def spaces():
    result = {1}
    for v in range(1, 16):
        for s in list(result):
            result.add(s | sum(1 << (a ^ v) for a in vectors(s)))
    return sorted(result, key=dim)


S = spaces()
assert len(S) == 67
PLUS = {(a, b): next(c for c in S if c & (a | b) == (a | b)) for a in S for b in S}


def add(*xs):
    return reduce(lambda a, b: PLUS[a, b], xs, 1)


def thin(i):
    """Three columns in order P_0,P_1,P_2, with Q_i replacing P_i.
    A permutation gives the color at each column for a summand of U_i.
    Normalize the first thin line by color permutation and simultaneous GL(2,2).
    """
    for p in (PERMS if i else PERMS[:1]):
        yield [[U[i] if x == c else 1 for c in COLORS] for x in p]
    pairs = combinations(PERMS, 2) if i else product(PERMS[:1], PERMS[1:])
    for p, q in pairs:
        for a, b in (permutations((1, 2, 3), 2) if i else [(1, 2)]):
            u = 1 | (1 << ((1, 4, 5)[i]*a))
            v = 1 | (1 << ((1, 4, 5)[i]*b))
            yield [[add(u if c == x else 1, v if c == y else 1)
                    for c in COLORS] for x, y in zip(p, q)]


def bounds(p):
    # The O incidence in color x avoids x at P_i on the same line.
    avoid = [[add(row[x-2], row[x-1]) for x in COLORS] for row in p]
    triple = [a & b & c for a, b, c in zip(*avoid)]
    upper = [add(a & b, b & c, c & a) for a, b, c in zip(*avoid)]
    return triple, upper


def choices(lower, upper):
    return product(*[[s for s in S if a & s == a and b & s == s]
                     for a, b in zip(lower, upper)])


def bound_q(p, o):
    return [add(p[x-2] & o[x-1], p[x-1] & o[x-2]) for x in COLORS]


def options_q(p, o, q):
    for m in choices(q, bound_q(p, o)):
        if add(*m) != E:
            continue
        # The full line through P_i must reproduce all its colors.
        if all(add(o[x-1] & m[x-2] & a, o[x-2] & m[x-1] & a) == a
               for x, a in enumerate(p)):
            yield m


def incidence(line, pos):
    return [add(*(t[3] for t in line if t[pos] == c)) for c in COLORS]


def complete(p, o, m):
    # All compatible terms on the four full lines.
    f = [[(x, y, z, p[i][x] & o[y] & m[i][z]) for x, y, z in PERMS] for i in I]
    g = [(x, y, z, m[0][x] & m[1][y] & m[2][z]) for x, y, z in PERMS]
    if any(incidence(f[i], 2) != list(m[i]) or incidence(g, i) != list(m[i]) for i in I):
        return False
    r = 1
    for v, (a, b, c) in zip(o, zip(*(incidence(line, 1) for line in f))):
        if add(a, b, c) != v or dim(a) + dim(b) + dim(c) - dim(a & b & c) != 2*dim(v):
            return False
        r = add(r, a & b & c)
    return r == E


def search():
    count = passed = 0
    results = Counter()
    for t in product(*map(thin, I)):
        count += 1
        p = [[add(*(t[i][j][c] for i in I if i != j)) for c in COLORS] for j in I]
        q = [t[i][i] for i in I]
        triple, upper = bounds(p)
        if add(*triple) != E:
            continue
        if any(a & b != a for i in I for a, b in zip(q[i], bound_q(p[i], upper))):
            continue
        passed += 1
        for o in choices([1]*3, upper):
            if add(*(a & b for a, b in zip(o, triple))) != E:
                continue
            for m in product(*(options_q(p[i], o, q[i]) for i in I)):
                if not complete(p, o, m):
                    continue
                v = [None, p[0], p[1], m[2], p[2], m[1], m[0], o]
                cost = sum(dim(s) for row in v[1:] for s in row)
                terms = [(n, pts, a) for n, pts, a in TERMS
                         if all(v[y][x] >> a & 1 for x, y in enumerate(pts))]
                results[cost, audit(terms, 4, cost)] += 1
    print('thin', count, 'after bounds', passed, '(D, gap)', dict(results))


if __name__ == '__main__':
    search()
