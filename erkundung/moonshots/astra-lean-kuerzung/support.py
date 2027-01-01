"""Small simple supports for a relation on up to thirteen inactive frames."""
from itertools import combinations, combinations_with_replacement, permutations, product
from active import A, F, GL, normal, insert, tensor


def images(T):
    for g in GL:
        for perm in permutations(range(3)):
            yield tuple(sorted(tuple(g[t[i]] for i in perm) for t in T))


def data(T):
    # Work in A tensor the formal right space. Impose all three copies of
    # every group sum, then the pure tensors, then the cross columns.
    B = {}
    groups = {}
    cross = []
    for i, t in enumerate(T):
        for c, p in enumerate(t):
            r = (c + 1) << (2*i)
            groups[c,p] = groups.get((c,p), 0) ^ r
            insert(B, tensor(p,r))
        cross.append(tensor(t[1],1 << (2*i)))
    for r in groups.values():
        for p in (1,2,4):
            insert(B,tensor(p,r))
    return groups, B, cross


def simple():
    seen = set()
    good = set()
    for dims in combinations_with_replacement(range(3,7),3):
        if sum(dims)>12:
            continue
        for sets in product(*(list(combinations(A,n)) for n in dims)):
            if sets in seen:
                continue
            seen.update(tuple(tuple(sorted(g[x] for x in s)) for s in order)
                        for g in GL for order in permutations(sets))
            pool = [t for t in F if all(t[c] in sets[c] for c in range(3))]
            lines = {t:normal(*t[:2]) for t in pool}
            if len(set(lines.values()))<6:
                continue
            for n in range(6,min(len(pool),13)+1):
                for T in combinations(pool,n):
                    if len({lines[t] for t in T})<6:
                        continue
                    groups,B,cross = data(T)
                    if len(groups)==sum(dims) and all(insert(B,v) for v in cross):
                        good.add(min(images(T)))
    return sorted(good)


def connected(T, a, b, skip):
    # Bipartite graph on the two color classes, optionally delete one vertex.
    vertices = {(c, t[c]) for c in (a, b) for t in T} - {skip}
    reached = {min(vertices)}
    for _ in vertices:
        for t in T:
            edge = {(c, t[c]) for c in (a, b)}
            if skip not in edge and edge & reached:
                reached.update(edge)
    return reached == vertices


def core_orbits():
    cases = simple()
    sizes = []
    for T in cases:
        gamma = sum(len(set(col)) for col in zip(*T))
        sizes.append((gamma, len(T)))
        for a, b in combinations(range(3), 2):
            assert connected(T, a, b, None)
            for t in T:
                for c in (a, b):
                    assert connected(T, a, b, (c, t[c]))
    assert sorted(sizes) == [(10, 9), (11, 10), (11, 10), (11, 11), (11, 12)]
    orbits = {n: sorted(set(r for t in cases if len(t) == n for r in images(t)))
              for n in (11, 12)}
    print("simple (groups, size)", sorted(sizes), "orbits",
          [(n, len(z)) for n, z in sorted(orbits.items())])
    return orbits
