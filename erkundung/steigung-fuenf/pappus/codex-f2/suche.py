"""Enumerate geometric and colored spaces for e=2, with no bound on multiplicities."""
from collections import Counter, defaultdict
from itertools import permutations, product
from pathlib import Path
import json

from bau import CORE
from fano import COLORS, LINES, POINTS, audit, dim, rank, tensor, universe, vectors

SPACES = (1, 3, 5, 9, 15)
TERMS = universe(2)


def geometric(w):
    if rank(tensor(a, n) for n in POINTS for a in vectors(w[n-1])) != 6:
        return False
    relations = []
    for star in LINES.values():  # Fano duality, same incidence matrix
        a, b, c = [w[n-1] for n in star]
        if dim(a) + dim(b) + dim(c) - dim(a & b & c) != 2*rank(vectors(a | b | c)):
            return False
        relations.extend(sum(x << (2*n) for n in star) for x in vectors(a & b & c))
    return rank(relations) == sum(map(dim, w)) - 6


def orbits():
    seen = set()
    for w in product(SPACES, repeat=7):
        if w in seen or not geometric(w):
            continue
        yield w
        for x, y, z in permutations(POINTS, 3):
            if x ^ y == z:
                continue
            order = (x, y, x ^ y, z, x ^ z, y ^ z, x ^ y ^ z)
            for a, b, c in permutations((3, 5, 9)):
                rename = {1: 1, 3: a, 5: b, 9: c, 15: 15}
                seen.add(tuple(rename[w[n-1]] for n in order))


def mask(condition):
    return sum(1 << j for j, (n, t, a) in enumerate(TERMS) if condition(n, t, a))


def constraints(w):
    """Each test is a set of terms. At least one of them must survive."""
    initial = mask(lambda n, t, a: w[n-1] >> a & 1)
    # No proper line of the weight plane may contain all weights of W_n.
    tests = tuple(mask(lambda n, t, a: n == i and a != b)
                  for i, v in enumerate(w, 1) for b in (1, 2, 3) if v & ~(1 | 1 << b))
    dual = [mask(lambda n, t, a: (tensor(a, n) & f).bit_count() % 2) for f in range(1, 64)]
    table = defaultdict(list)
    for y in POINTS:
        assert rank(a for n in LINES[y] for a in vectors(w[n-1])) == 2
        local = {}
        for c, v in product(COLORS, SPACES):
            star = mask(lambda n, t, a: t[c] == y)
            possible = star & mask(lambda n, t, a: v >> a & 1)
            # All nonzero restrictions of dual forms to V_c tensor y^perp.
            checks = {possible & f for f in dual} - {0}
            assert len(checks) == (1 << (2*dim(v))) - 1
            local[c, v] = (initial & (~star | possible), checks)
        for triple in product(SPACES, repeat=3):
            if rank(vectors(triple[0] | triple[1] | triple[2])) != 2:
                continue
            allowed = initial
            checks = set()
            for c, v in enumerate(triple):
                keep, extra = local[c, v]
                allowed &= keep
                checks.update(extra)
            if all(allowed & f for f in checks):
                table[y, sum(map(dim, triple))].append(
                    (allowed, tuple(checks), triple == tuple(sorted(triple))))
    return initial, tests, table


def profiles(budget, prefix=()):
    if len(prefix) == 7:
        yield sorted(zip(prefix, POINTS))
        return
    for extra in range(min(budget, 4) + 1):
        yield from profiles(budget - extra, prefix + (2 + extra,))


def search(w):
    initial, tests, table = constraints(w)
    counts = Counter()

    def visit(order, allowed, checks, cost=0):
        if not order:
            terms = [TERMS[j] for j in vectors(allowed)]
            counts[cost, audit(terms, 2, cost)] += 1
            return
        (d, y), *rest = order
        for keep, extra, canonical in table[y, d]:
            if not cost and not canonical:  # global color permutation
                continue
            remaining = allowed & keep
            if all(remaining & f for f in checks + extra):
                visit(rest, remaining, checks + extra, cost + d)

    for order in profiles(19 - 14):
        visit(order, initial, tests)
    print('W', w, ' (D, gap)', dict(sorted(counts.items())), flush=True)
    assert all(gap > 0 for _, gap in counts)


def control(core):
    terms = [(next(n for n, line in LINES.items() if g in line and h in line),
              (g, h, g ^ h), a) for g, h, a in core]
    assert len(terms) == 17 and audit(terms, 2, 20) == 0
    def line_space(n):
        weights = [v for i, _, v in terms if i == n]
        return sum(1 << a for a in range(4) if rank(weights + [a]) == rank(weights))

    w = tuple(map(line_space, POINTS))
    initial, tests, table = constraints(w)
    selected = sum(1 << TERMS.index(t) for t in terms)
    assert selected & initial == selected
    for y in POINTS:
        fits = [(keep, extra) for d in range(2, 7) for keep, extra, _ in table[y, d]
                if selected & keep == selected and all(selected & f for f in extra)]
        (keep, extra), = fits
        initial &= keep
        tests += extra
    assert all(selected & f for f in tests)
    assert audit([TERMS[j] for j in vectors(initial)], 2, 20) == 0
    print('control', w, 'D 20 gap 0, terms before/after', len(terms), initial.bit_count())


def original():
    data = json.loads((Path(__file__).resolve().parents[1] / '3x2x16-r79-gf2.json').read_text())
    for i, term in enumerate(data['products'][:17]):
        g, h = [sum(int(row[j]) << k for k, row in enumerate(term['u'])) for j in (0, 1)]
        yield g, h, 3 if i == 1 else (1 if i < 9 else 2)


if __name__ == '__main__':
    control(original())
    control(CORE)
    for spaces in orbits():
        search(spaces)
