"""Run with python3 -B codex-schnittgraph.py (NumPy, no -O)."""
from functools import cache
from itertools import combinations
from pathlib import Path
from random import Random
from runpy import run_path

import numpy as np


def source(name):
    return run_path(str(Path(__file__).with_name("claudecode-" + name + ".py")))


loader = source("reale-verfahren")


def rank(rows, p):
    pivots = {}
    for row in rows:
        v = list(map(int, row))
        for j in range(len(v)):
            z = v[j] % p
            if not z:
                continue
            if j not in pivots:
                inv = pow(z, -1, p)
                pivots[j] = [x * inv % p for x in v]
                break
            v = [(x - z*y) % p for x, y in zip(v, pivots[j])]
    return len(pivots)


def point(v, p):
    k = next(int(i) for i in v if i)
    return tuple(map(int, v * pow(k, -1, p) % p))


def fibres(side, h, r, c, p, rng):
    # For each point on each projective line store the opposite factor.
    points = {}
    for t, rows in enumerate(r):
        for i, j in [(0, 1)] + [(1, k) for k in range(p)]:
            y = point((i*rows[0] + j*rows[1]) % p, p)
            x = point((i*h[t, 1] - j*h[t, 0]) % p, p)
            points.setdefault(y, {})[t] = x
    n, m = c.shape[2], c.shape[1]
    shared = {}
    edges = set()
    for _ in range(100):
        v = np.zeros(m, dtype=int)
        while not v.any():
            v = np.array([rng.randrange(p) for _ in range(m)])
        y = point(v, p)
        assert len(points.get(y, {})) <= rank(c.transpose(0, 2, 1) @ y % p, p)
    for y, factors in sorted(points.items()):
        if not factors:
            continue
        e = c.transpose(0, 2, 1) @ y % p
        d = rank(e, p)
        k = len(factors)
        assert k <= d and not (e @ np.array(list(factors.values())).T % p).any()
        if k < 2:
            continue
        f = rank(factors.values(), p)
        kind = 'Dreifachpunkt' if k == 3 else (
            'geteilt' if f == 1 else 'windschiefe Kreuzung' if k == 2 else 'Mehrfachpunkt')
        print(side, y, 'k,rE,dX,rFac', k, d, n-d, f, kind, factors)
        for t, u in combinations(factors, 2):
            edges.add((t, u))
            if factors[t] == factors[u]:
                shared.setdefault((t, u), []).append(np.outer(factors[t], y).ravel() % p)
    print(side, 'F OK lines + 100 random')
    return edges, shared, sorted(map(tuple, points.values()))


def components(ids, edges):
    left = set(ids)
    while left:
        group = {min(left)}
        while True:
            new = group.union(*(e for e in edges if group.intersection(e)))
            if group == new:
                break
            group = new
        left -= group
        yield tuple(sorted(group))


def minimum(groups, ell):
    # Each tuple lists the terms hit by one projective point.
    private = [groups.count((t,)) for t in range(ell)]
    choices = [g for g in groups if len(g) > 1]
    # Private points cost one each. Process a shared point once.
    @cache
    def cost(i, need):
        if i == len(choices):
            if any(k > a for k, a in zip(need, private)):
                return float("inf")
            return sum(need)
        reduced = list(need)
        for t in choices[i]:
            reduced[t] = max(0, reduced[t]-1)
        return min(cost(i+1, need), 1+cost(i+1, tuple(reduced)))

    return cost(0, (2,)*ell)


def span(blocks, group, p):
    return rank((row for t in group for row in blocks[t]), p)


def test_u(w, shared, p, groups):
    ell = len(w)
    # Check directness and absence of cross-group shared elements first.
    assert sum(span(w, g, p) for g in groups) == span(w, range(ell), p)
    assert all(any(i in g and j in g for g in groups) for i, j in shared)
    failures = {}
    total = bad = 0
    best = None
    for g in groups:
        @cache
        def dim(s):
            return span(w, s, p)

        weight = 2 ** (ell-len(g))
        for u in g:
            rest = tuple(t for t in g if t != u)
            counts = [0]*len(g)
            for k in range(len(g)):
                for s in combinations(rest, k):
                    cap = 3 + dim(s) - dim(tuple(sorted(s+(u,))))
                    common = rank((v for t in s for v in
                                   shared.get(tuple(sorted((u, t))), [])), p)
                    assert common <= cap
                    total += weight
                    if cap > common:
                        failures[u, s] = cap-common
                        bad += weight
                        counts[k] += 1
                        ex = (k, u, s, cap, common)
                        if best is None or ex < best:
                            best = ex
            print('u', u, 'full cap/shared', cap, common, 'local bad by size', counts,
                  'weight', weight)
    assert total == ell * 2**(ell-1)
    print('U total/bad', total, bad, 'min(k,u,S,cap,shared)', best)
    return best, failures


def measure(name, p, terms, scheme=True):
    print('\n===', name, 'F', p, '===')
    a, b, c = (np.array(x, dtype=int) % p for x in terms)
    if scheme:
        loader['brent']((a, b, c), p)
        ids = [t for t in range(len(a)) if rank(a[t], p) == rank(b[t], p) == 2]
        a, b, c = a[ids], b[ids], c[ids].transpose(0, 2, 1)
        print('Brent OK products', ids)
    ell, m, n = c.shape
    ids = tuple(range(ell))
    target = np.eye(ell, dtype=int)[:, :, None, None] * np.eye(2, dtype=int)
    assert np.array_equal(b[:, None] @ c @ a[:, None] % p, target)
    print('blocks OK n,m,ell', n, m, ell)
    h = a.transpose(0, 2, 1)
    assert all(rank(z, p) == 2 for z in [*h, *b])
    rng = Random(2026)
    edges, shared, hits = fibres('y', h, b, c, p, rng)
    fibres('x', b, h, c.transpose(0, 2, 1), p, rng)
    for t in ids[:-1]:
        pairs = [(4-rank([*b[t], *b[u]], p), 4-rank([*h[t], *h[u]], p))
                 for u in ids[t+1:]]
        assert all(((t, u) in edges) == bool(d) for u, (d, _) in zip(ids[t+1:], pairs))
        print('pair', t, ' '.join(f'{d}{e}' for d, e in pairs))
    print('edges', sorted(edges))
    mats = np.array([[[0, 1], [0, 0]], [[0, 0], [1, 0]],
                     [[1, 0], [0, -1]], [[1, 0], [0, 0]]])
    blocks = (a[:, None] @ mats @ b[:, None] % p).reshape(ell, 4, -1)
    w = blocks[:, :3]
    for g in components(ids, edges):
        dr, dw, dt = (span(z, g, p) for z in (b, w, blocks))
        assert dt == dw + len(g)
        print('component', g, 'ell,s,R,W,T,filled', len(g),
              sum(i in g for i, j in edges), dr, dw, dt, dt == n*dr)
    dw = span(w, ids, p)
    print('W0,X,s,theta', dw, n*m-rank(c.reshape(ell, -1), p),
          len(edges), 3*ell-len(edges)-dw)
    groups = [ids] if ell != 25 else [ids[i:i+6] for i in range(0, ell, 6)]
    best, failures = test_u(w, shared, p, groups)
    if best:
        relations(a, b, w, shared, groups, best, failures, p)
    print('N', minimum(hits, ell))


def relations(a, b, w, shared, groups, best, failures, p):
    # Use the three binary conic elements of each term as formal coordinates.
    assert p == 2
    predicted = {}
    for g in groups:
        if len(g) == 1:
            continue
        coords = []
        for t in g:
            for i, j in [(1, 0), (0, 1), (1, 1)]:
                x = tuple(map(int, a[t] @ [j, i] % p))
                y = tuple(map(int, [i, j] @ b[t] % p))
                coords.append((t, x, y))
        images = np.array([np.outer(x, y).ravel() for _, x, y in coords])
        ab = (a[list(g)] @ b[list(g)] % p).reshape(len(g), -1)
        for i, t in enumerate(g):
            rows = images[3*i:3*i+3]
            assert rank(rows, p) == rank([*rows, *w[t]], p) == 3
            assert np.array_equal(rows.sum(axis=0) % p, ab[i])
        basis = []
        fans = []
        for size in (2, 3):
            for ix in combinations(range(len(coords)), size):
                terms, xs, ys = zip(*(coords[i] for i in ix))
                if len(set(xs)) != 1 or np.any(np.sum(ys, axis=0) % p):
                    continue
                v = np.zeros(len(coords), dtype=int)
                v[list(ix)] = 1
                basis.append(v)
                if size == 2:
                    assert terms in shared
                else:
                    fans.append(v)
                    print('fan', terms, 'x', xs[0], 'y', ys)
        nullity = len(coords) - rank(images, p)
        assert rank(basis, p) == nullity and not (np.array(basis) @ images % p).any()
        supports = [set(coords[i][0] for i in np.flatnonzero(v)) for v in fans]
        for u in g:
            for k in range(len(g)):
                for s in combinations([t for t in g if t != u], k):
                    excess = sum(u in f and f <= {u, *s} for f in supports)
                    if excess:
                        predicted[u, s] = excess
        print('group', g, 'nullity/pairs/fans', nullity, len(basis)-len(fans), len(fans),
              'sum AB zero', not (ab.sum(axis=0) % p).any(),
              'sum pairs + fans = all AB coordinates', bool((np.sum(basis, axis=0) % p).all()))
        if best[1] in g:
            support = sorted((best[1], *best[2]))
            assert any([coords[i][0] for i in np.flatnonzero(v)] == support for v in fans)
            print('minimum witness fan', support)
    assert predicted == failures
    print('excess = contained fans through u OK')


def main():
    if not __debug__:
        raise RuntimeError('Assertions required')
    for m in range(3, 9):
        if m == 4:
            terms = tuple(zip(*source('kern-24-schritt3')['load_hk'](4)))
        else:
            terms = loader['hk'](m)
        for p in (3, 101):
            measure(f'HK{m}', p, terms)
    kernel = source('kern-24')
    cores = kernel['L'].load_w0_cores(kernel['W0_FILE'])
    for i, core in enumerate(cores):
        measure(f'S{i}', 2, tuple(zip(*core)), False)
    data, _ = kernel['build'](cores[0], verbose=False)
    measure('K24', 2, data[:3], False)
    measure('AE', 3, loader['alpha'](3))


if __name__ == '__main__':
    main()
