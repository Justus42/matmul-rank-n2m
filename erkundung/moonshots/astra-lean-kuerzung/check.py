"""Test both saturated H6 branches. No upstream register is read."""
from collections import Counter
from itertools import combinations, product

from active import (A, F, GL, blocks, budget, core_rank, insert, label, masks,
                    normal, representatives, sums, visible)
from support import core_orbits
from exact import exact


def slot(K, R, S, keys, color, point):
    # In the quotient by the observed rights one pure generator remains.
    pure = [{0}, {0}, {0}]
    pure[color].add(point)
    for a, b, d, e in product(range(2), repeat=4):
        h = [sums(r*i, s*j) for r, s, i, j in zip(R, S, (a,b,a^b), (d,e,d^e))]
        if any(not label(K[c], l) and h[c][l] not in pure[c]
               for c in range(3) for l in (1, 2, 3)):
            continue
        cross = sums(R[1]*(a^b), S[1]*(d^e))
        span = {}
        insert(span, point)
        count = 0
        for P, l in keys:
            found = False
            for x, y in product(range(2), repeat=2):
                if all((P[c]*v ^ h[c][l]) in pure[c] for c, v in enumerate((x,y,x^y))):
                    found = True
                    insert(span, P[1]*(x^y) ^ cross[l])
            count += found
        if len(span) == 3:
            yield count


def row_spaces(k, pts, labs):
    rows = [{0} for _ in range(8)]
    for p, v in blocks(k, pts, labs):
        rows[p] |= {s ^ v for s in rows[p]}
    for p in A:
        rows[p] = {i ^ j for i in rows[p] for j in rows[0]}
    return rows


def frame_bounds(K, pos, labs):
    D = [row_spaces(k, pts, labs) for k, pts in zip(K, zip(*pos))]
    # A scalar functional supported on a single frame, paired with its normal,
    # gives a row on the five corrected columns.
    def output(n, z):
        a = [t[1] * (z >> j & 1) for j, t in enumerate(pos)]
        h = sums(*a[:2])
        return sum((((v ^ h[l]) & n).bit_count() % 2) << j
                   for j, (v, l) in enumerate(zip(a[2:], labs[2:])))

    linked = {}
    possible = set()
    free = 0
    for t in F:
        n = normal(*t[:2])
        B = {}
        for x in D[0][t[0]]:
            for y in D[1][t[1]]:
                z = x ^ y
                if z not in D[2][t[2]]:
                    continue
                row = output(n, z)
                insert(B, row)
                for c, v in enumerate((x,y,z)):
                    if v in D[c][0]:
                        insert(linked, row)
                        if row:
                            possible.add((c, t))
        free = max(free, len(B))
    return free, len(linked), possible


def extensions(possible, orbits):
    # For m=15, gamma=11, all extras meet the same local equation.
    # A repeated orientation would allow an unrestricted sum of the two.
    for c, t in sorted(possible):
        others = sorted(P for d, P in possible if d == c and t[c] == P[c] and P > t)
        for n in (1, 2):
            for tail in combinations(others, n-1):
                for T in orbits[13-n]:
                    support = [set(v) for v in zip(*T, t, *tail)]
                    beta = [13-len(set(v))-int(i == c) for i, v in enumerate(zip(*T))]
                    yield T, c, t, support, beta


def check(u, orbits):
    choices = list(representatives(u))
    hits = Counter(v for K, R, S, keys in choices for c in range(3) for p in A
                   for v in slot(K, R, S, keys, c, p))
    assert hits and max(hits) < 5
    print("u", u, "masks", len(list(masks(u))), "representatives", len(choices),
          "slot: keys at full rank", sorted(hits.items()))
    frames = {m: Counter() for m in (13, 14, 15)}
    counts, ranks, final = Counter(), Counter(), Counter()
    for K, R, S, L in choices:
        for keys in combinations(L, 5):
            counts["choices"] += 1
            if max(Counter(P for P, l in keys + ((S, 2),)).values()) > 2:
                continue
            pos, labs = zip((R, 1), (S, 2), *keys)
            colors = list(zip(K, zip(*pos)))
            lower = {m: [budget(k, pts, labs, m) for k, pts in colors] for m in frames}
            eligible = [m for m in frames if sum(lower[m]) <= 2*m-3]
            counts.update("budget" + str(m) for m in eligible)
            if not eligible or not all(visible(k, pts, labs) for k, pts in colors):
                continue
            f, h, possible = frame_bounds(K, pos, labs)
            for m in eligible:
                frames[m][f,h] += 1
                assert f < 2 and h < 3, (pos, labs, f, h)
            if 14 in eligible:
                for T in orbits[12]:
                    support = [set(v) for v in zip(*T)]
                    if all(b <= 12-len(sp) for b, sp in zip(lower[14], support)):
                        rank = core_rank(K, pos, labs, support)
                        ranks[14, 0, rank] += 1
                        assert rank < 5
            if 15 in eligible:
                for T, c, t, support, beta in extensions(possible, orbits):
                    if any(b > d for b, d in zip(lower[15], beta)):
                        continue
                    rank = core_rank(K, pos, labs, support)
                    ranks[15, 13-len(T), rank] += 1
                    if rank == 5:
                        assert len(T) == 12
                        for r in exact(T, c, t, K, pos, labs):
                            final[r] += 1
                            assert r < 5
    print("u", u, sorted(counts.items()))
    for m in frames:
        print("m", m, "visible", sum(frames[m].values()), "frame bounds", sorted(frames[m].items()))
    print("core (m, extras, rank; -1 invisible)", sorted(ranks.items()))
    print("last extensions (-1 failed dimension)", sorted(final.items()))
    return hits


if __name__ == "__main__":
    assert __debug__ and len(GL) == 168 and len(F) == 42
    orbits = core_orbits()
    h0 = check(0, orbits)
    check(1, orbits)
    # Mutant: only three distinct keys are needed. This must admit a witness.
    assert sum(v for n, v in h0.items() if n >= 3) > 0
    print("mutant: three keys admit a full-rank slot")
