"""F40 and F108 on the affine plane over GF(3). Requires Python 3 and NumPy.

Labels and input data from begleitchat-f40-f108-bau.py following
claude/fable-umleitung.md §§4–5. Completion from chatgpt-f108-zertifikat.md §3.
"""

import json
from collections import defaultdict
from itertools import product
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
# Use GF(11) coordinates only as names for the three rows of net points.
NET = (
    ((1, 0, 0), (0, 0, 1), (1, 5, 9)),
    ((0, 1, 0), (1, 10, 1), (1, 1, 2)),
    ((1, 1, 0), (0, 1, 10), (1, 10, 9)),
)


def affine(original):
    """Two retained corners determine y = i + d*x, even after a redirect."""
    points = {}
    triples = []
    for triple in original:
        names = list(map(tuple, triple))
        # A_i, B_j, C_k have y coordinates i, j, -k, with k = i+j.
        known = {x: (1, 1, -1)[x] * NET[x].index(name) % 3
                 for x, name in enumerate(names) if name in NET[x]}
        (i, d), = [(i, d) for i, d in product(range(3), repeat=2)
                   if all((i + d*x) % 3 == y for x, y in known.items())]
        for x, name in enumerate(names):
            point = (1, x, known[x]) if x in known else (0, 1, d)
            previous = points.setdefault(name, point)
            assert previous == point
        triples.append([points[name] for name in names])
    assert len(set(points.values())) == 12
    return triples


def reduce_rows(rows):
    """Reduced row echelon form without zero rows, and pivot indices."""
    a = np.array(rows, dtype=np.int64) % 3
    pivots = []
    for col in range(a.shape[1]):
        k = len(pivots)
        choices = np.flatnonzero(a[k:, col])
        if not len(choices):
            continue
        p = k + choices[0]
        a[[k, p]] = a[[p, k]]
        a[k] = a[k] * a[k, col] % 3  # each unit is its own inverse
        others = np.flatnonzero(a[:, col])
        others = others[others != k]
        a[others] = (a[others] - a[others, col, None] * a[k]) % 3
        pivots.append(col)
    return a[:len(pivots)], pivots


def rank(rows):
    return len(reduce_rows(rows)[1])


def relations(triples, weights):
    """Group by actual (color, point) and impose the weighted corner sums."""
    ell = len(triples)
    rho, s = np.eye(2*ell, dtype=np.int64).reshape(2, ell, 2*ell)
    corners = (s, -rho, rho-s)
    stars = defaultdict(list)
    for t, triple in enumerate(triples):
        for color, point in enumerate(triple):
            stars[color, tuple(point)].append(t)
    rows = []
    for (color, _), terms in stars.items():
        rows.extend(weights[:, terms] @ corners[color][terms])
    return reduce_rows(rows)


def quotient(n, pivots):
    """Images of the formal rho and s vectors in the free coordinates."""
    free = [j for j in range(n.shape[1]) if j not in pivots]
    proj = np.zeros((n.shape[1], len(free)), dtype=np.int64)
    proj[free] = np.eye(len(free), dtype=np.int64)
    proj[pivots] = -n[:, free] % 3
    assert not (n @ proj % 3).any()
    return np.split(proj, 2)


def frames(triples):
    for triple in triples:
        a, b, c = np.array(triple, dtype=np.int64)
        assert rank([a, b]) == 2
        (g, h), = [(i*a % 3, j*b % 3) for i, j in product((1, 2), repeat=2)
                   if not ((i*a + j*b - c) % 3).any()]
        yield g, h


def kernel(ell):
    data = json.loads((ROOT / f'begleitchat-f{ell}-kern-gf11.json').read_text())
    weights = np.array(data['weights'], dtype=np.int64)
    original = data['points']
    triples = affine(original)
    assert len(triples) == ell == weights.shape[1]
    # Compare both partitions over GF(3), including all point collisions.
    n, pivots = relations(triples, weights)
    assert np.array_equal(n, relations(original, weights)[0])
    rho, s = quotient(n, pivots)
    assert all(rank(pair) == 2 for pair in zip(rho, s))
    g, h = map(np.array, zip(*frames(triples)))
    print(f'F{ell}: rank N={len(n)}, m={rho.shape[1]}')
    return g, h, rho, s


def tensor(left, right):
    """Flatten the outer product of each pair of corresponding rows."""
    return (left[:, :, None] * right[:, None, :]).reshape(len(left), -1) % 3


def complete(g, h, rho, s):
    ell, m = rho.shape
    q = tensor(g, rho)
    factors = [(g, s), (h, rho), ((g+h) % 3, (rho-s) % 3)]
    corners = [tensor(*pair) for pair in factors]
    chosen = [reduce_rows(c.T)[1] for c in corners]
    basis = np.vstack([q] + [c[ix] for c, ix in zip(corners, chosen)])
    eye = np.eye(3*m, dtype=np.int64)
    assert basis.shape == eye.shape
    dual = reduce_rows(np.hstack((basis, eye)))[0][:, 3*m:].T
    assert np.array_equal(basis @ dual.T % 3, eye)
    print(f'P={list(map(len, chosen))}, dim U={len(basis)}')

    products = []

    def emit(u, v, w):
        term = {}
        for key, matrix in zip('uvw', (u, v, w.reshape(3, m))):
            assert (matrix % 3).any()
            term[key] = (matrix % 3).astype(str).tolist()
        products.append(term)

    for t in range(ell):
        emit(np.column_stack((g[t], h[t])), np.stack((rho[t], s[t])), dual[t])

    # The two inner-index outer products per color, and the sign of z.
    split = [
        ((1, 0), (1, 1), (-1, 1), (0, 1), 1),
        ((1, -1), (1, 0), (0, 1), (1, 1), -1),
        ((1, 0), (1, 0), (0, 1), (0, 1), 1),
    ]
    j = ell
    for (a, b), c, ix, (u, v, up, vp, sign) in zip(factors, corners, chosen, split):
        for t in ix:
            d = dual[j]
            z = (c @ d % 3) @ dual[:ell] % 3
            emit(np.outer(a[t], u), np.outer(v, b[t]), d)
            emit(np.outer(a[t], up), np.outer(vp, b[t]), d + sign*z)
            j += 1
    assert j == 3*m and len(products) == 6*m-ell
    return products


def check_brent(products, m):
    """Check all four inner-index blocks against delta_ab times I_(3m)."""
    u, v, w = (np.array([t[key] for t in products], dtype=np.int64) for key in 'uvw')
    eye = np.eye(3*m, dtype=np.int64)
    for a, b in product(range(2), repeat=2):
        block = tensor(u[:, :, a], v[:, b, :]).T @ w.reshape(len(w), 3*m)
        assert np.array_equal(block % 3, (a == b) * eye)
    print(f'{4*(3*m)**2} Brent equations OK, 123m - 25r = {123*m - 25*len(products)}')


def build(ell):
    g, h, rho, s = kernel(ell)
    m = rho.shape[1]
    products = complete(g, h, rho, s)
    r = len(products)
    assert 25*r < 123*m
    check_brent(products, m)
    name = f'3x2x{m}-r{r}-gf3-codex'
    header = dict(format_version=1, id=name, n=3, k=2, m=m, rank=r, ring='GF(3)')
    # One line per product to keep diffs readable.
    lines = [json.dumps(header, indent=2)[:-2] + ',\n  "products": [']
    lines.append(',\n'.join('    ' + json.dumps(t, separators=(',', ':')) for t in products))
    (ROOT / (name + '.json')).write_text('\n'.join(lines) + '\n  ]\n}\n')


if __name__ == '__main__':
    for size in (40, 108):
        build(size)
