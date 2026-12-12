"""Finite field searches. Run with Python 3, NumPy and assertions."""
import ast
import sys
from pathlib import Path
from itertools import product, combinations
from random import Random
from collections import Counter
import numpy as np


# Reuse C7 alone, without executing the other loaders at module level.
def load_field():
    source = Path(__file__).with_name('codex-epsilon.py').read_text()
    node = next(n for n in ast.parse(source).body
                if isinstance(n, ast.ClassDef) and n.name == 'Field')
    scope = dict(np=np, product=product, combinations=combinations, Counter=Counter)
    exec(compile(ast.Module([node], []), 'codex-epsilon.py', 'exec'), scope)
    return scope['Field']


def seeds(q):
    lines = Path(__file__).with_name('codex-epsilon.md').read_text().splitlines()
    for i, line in enumerate(lines):
        if line.startswith(f'HIT F {q} '):
            n = int(line.split('sig ')[1].split()[0])
            yield tuple(np.array([list(map(int, row.split()[j]))
                                  for row in lines[i+1:i+1+n]]) for j in range(1, 5))


def kernel(f, a):
    b, piv = f.reduce(a)
    free = sorted(set(range(a.shape[1])) - set(piv))
    v = np.eye(a.shape[1], dtype=int)[:, free]
    v[piv] = f.neg[b[:len(piv), free]]
    return v.T


def blocks(f, core):
    g, h, r, s = core
    left = np.stack((g, h, f.add[g, h], g), axis=1)
    right = np.stack((s, r, f.add[r, f.neg[s]], r), axis=1)
    return f.mul[left[..., None], right[:, :, None, :]].reshape(len(g), 4, -1)


def stats(f, core):
    g, h, r, s = core
    n, m = r.shape
    b = blocks(f, core)
    for side in ((g, h), (r, s)):
        assert all(f.rank(np.array(pair)) == 2 for pair in zip(*side))
    assert f.rank(np.vstack((r, s))) == m
    w = sum(f.rank(b[:, j]) for j in range(3))
    assert f.rank(b.reshape(-1, 3*m)) == w+n
    return n, m, w, n+m-w, 3*m-w-n


def dot(f, a, b):
    if f.q == 3:
        return (a @ b) % 3
    return np.bitwise_xor.reduce(f.mul[a[..., :, None], b], axis=-2)


def solve(f, matrix, rhs):
    a, piv = f.reduce(np.column_stack((matrix, rhs)))
    width = matrix.shape[1]
    assert all(p < width for p in piv)
    x = np.zeros((width, rhs.shape[1]), int)
    x[piv] = a[:len(piv), width:]
    assert np.array_equal(dot(f, matrix, x), rhs)
    return x


def stack(parts):
    m = sum(c[2].shape[1] for c in parts)
    off = 0
    out = []
    for g, h, r, s in parts:
        pad = ((0, 0), (off, m-off-r.shape[1]))
        out.append((g, h, np.pad(r, pad), np.pad(s, pad)))
        off += r.shape[1]
    return tuple(map(np.vstack, zip(*out)))


def append(core, term):
    return tuple(np.vstack(pair) for pair in zip(core, term))


def bridge(f, core):
    m = core[2].shape[1]
    ann = kernel(f, blocks(f, core).reshape(-1, 3*m)).reshape(4, 3, m)
    x = solve(f, ann[:, :2].reshape(8, m), np.eye(4, dtype=int).reshape(8, 2))
    return append(core, (*np.eye(3, dtype=int)[:2], *x.T))


def factor(f, mat):
    i, j = np.argwhere(mat)[0]
    x, y = mat[:, j], f.mul[f.inv[mat[i, j]], mat[i]]
    assert np.array_equal(f.mul[x[:, None], y], mat)
    return x, y


def complete(f, core):
    n, m, w, eps, sig = stats(f, core)
    g, h, r, s = core
    a = list(np.stack((g, h), axis=2))
    b = list(np.stack((r, s), axis=1))
    corners = blocks(f, core).transpose(1, 0, 2)
    basis = list(corners[3])
    colors = []
    for j, rows in enumerate([*corners[:3], np.eye(3*m, dtype=int)]):
        piv = f.reduce(np.vstack([*basis, *rows]).T)[1]
        colors.extend([j]*(len(piv)-len(basis)))
        basis.extend(rows[np.array(piv[len(basis):], dtype=int)-len(basis)])
    dual = solve(f, np.array(basis), np.eye(3*m, dtype=int)).T
    c = list(dual[:n])
    # C5: normalize each rank-one form to trace one.
    minus = f.neg[1]
    forms = np.array([[[0, minus], [0, 1]], [[0, 0], [1, 1]],
                      [[0, 0], [0, 1]], [[1, 0], [0, 0]]])
    eye = np.eye(2, dtype=int)
    for i, j in enumerate(colors, n):
        v, y = factor(f, basis[i].reshape(3, m))
        coeff = dual[i]
        if j < 3:
            adjust = dot(f, dot(f, dual[i], corners[j].T), dual[:n])
            coeff = f.add[coeff, f.neg[adjust] if j == 1 else adjust]
        for mat, z in [(forms[j], coeff), (f.add[eye, f.neg[forms[j]]], dual[i])]:
            u, t = factor(f, mat)
            a.append(f.mul[v[:, None], u])
            b.append(f.mul[t[:, None], y])
            c.append(z)
    assert len(a) == 6*m-n
    for side in (a, b):
        assert [f.rank(x) for x in side] == [2]*n + [1]*(len(side)-n)
    return np.array(a), np.array(b), np.array(c).reshape(-1, 3, m)


def brent(q, scheme):
    # Independent arithmetic and full six-index tensor, including all zeros.
    a, b, c = scheme
    r, m = len(a), b.shape[2]
    if q == 3:
        actual = np.einsum('tij,tkl,tuv->ijkluv', a, b, c, optimize=True) % 3
    else:
        def mul(x, y):
            z = ((y & 1)*x) ^ ((y >> 1)*(x << 1))
            return np.where(z & 4, z ^ 7, z)
        actual = np.zeros((3, 2, 2, m, 3, m), int)
        for x, y, z in zip(a, b, c):
            xy = mul(x[:, :, None, None], y)
            actual ^= mul(xy[..., None, None], z)
    target = np.einsum('iu,jk,lv->ijkluv', *(np.eye(d, dtype=int) for d in (3, 2, m)))
    assert np.array_equal(actual, target)
    # Second check via basis products, using scalar arithmetic.
    if m <= 16:
        def times(x, y):
            if q == 3:
                return x*y % 3
            return 0 if not x or not y else 1+(x+y-2) % 3

        def plus(x, y):
            return (x+y) % 3 if q == 3 else x ^ y

        aa, bb, cc = (side.reshape(r, -1).tolist() for side in scheme)
        for i, j, k, l in product(range(3), range(2), range(2), range(m)):
            out = [0]*(3*m)
            for x, y, z in zip(aa, bb, cc):
                coeff = times(x[2*i+j], y[m*k+l])
                if coeff:
                    out = [plus(v, times(coeff, w)) for v, w in zip(out, z)]
            expected = [0]*(3*m)
            expected[i*m+l] = int(j == k)
            assert out == expected
    print('Brent F r m r-5m equations errors', q, r, m, r-5*m, actual.size,
          np.count_nonzero(actual != target))


def fibers(f, core):
    m = core[2].shape[1]
    b = blocks(f, core)
    out = {}
    for j in range(3):
        ann = kernel(f, b[:, j]).reshape(-1, 3, m)
        for x in f.points:
            out[j, x] = kernel(f, dot(f, np.array(x), ann))
    return out


def attach(f, core):
    """Require at least need old corners. Enumerate constrained pairs up to scale."""
    fs = fibers(f, core)
    m = core[2].shape[1]
    ann = kernel(f, blocks(f, core).reshape(-1, 3*m)).reshape(-1, 3, m)
    need = max(2, 4-len(ann))
    counts = Counter()
    for triple, frame in f.frames.items():
        g, h, z = frame
        spaces = [fs[j, x] for j, x in enumerate(triple)]
        for size in range(3, need-1, -1):
            for mask in combinations(range(3), size):
                if not all(len(spaces[j]) for j in mask):
                    continue
                i, j = mask[:2]
                u, v = spaces[i], spaces[j]
                # y = s,-r,r-s sums to zero.
                if size == 3:
                    uv = np.vstack((u, v))
                    rel = kernel(f, dot(f, uv, kernel(f, spaces[2]).T).T)
                    a = dot(f, rel[:, :len(u)], u)
                    b = dot(f, rel[:, len(u):], v)
                else:
                    a = np.vstack((u, np.zeros_like(v)))
                    b = np.vstack((np.zeros_like(u), v))
                y = [None]*3
                y[i], y[j], y[3-i-j] = a, b, f.neg[f.add[a, b]]
                r, s = f.neg[y[1]], y[0]
                # Coordinates of the four new blocks modulo the old total span.
                proj = np.stack([dot(f, row, dot(f, x, ann).T)
                                 for x, row in zip((g, h, z, g), (s, r, y[2], r))], axis=1)
                if not proj.any():
                    counts['zero_spaces'] += 1
                    continue
                for k in range(len(r)):
                    weights = np.zeros(len(r), int)
                    weights[k] = 1
                    for tail in product(range(f.q), repeat=len(r)-k-1):
                        weights[k+1:] = tail
                        p = dot(f, weights, proj.reshape(len(r), -1)).reshape(4, -1)
                        if f.rank(p[[t for t in range(4) if t not in mask]]) != 4-size:
                            counts['rank_fail'] += 1
                            continue
                        term = g, h, dot(f, weights, r), dot(f, weights, s)
                        if f.rank(np.array(term[2:])) < 2:
                            counts['flat'] += 1
                            continue
                        new = append(core, term)
                        stats(f, new)
                        return new, counts
    return None, counts


def identify(f, core, row):
    g, h, r, s = core
    basis = kernel(f, row[None, :]).T
    return g, h, dot(f, r, basis), dot(f, s, basis)


def cycle(f, n, rng):
    # Share one colored corner at each vertex of a polygon.
    pts = rng.sample(f.points, min(n, len(f.points)))
    pts += rng.choices(f.points, k=n-len(pts))
    colors = [0]
    for i in range(1, n):
        colors.append(rng.choice([j for j in range(3)
                                  if j != colors[-1] and (i < n-1 or j)]))
    rows = np.eye(n, dtype=int)
    terms = []
    for i in range(n):
        j, k = colors[i-1], colors[i]
        options = f.ends[j, k, pts[i-1], pts[i]]
        if not options:
            return None
        g, h, _ = f.frames[rng.choice(options)]
        y = [None]*3
        y[j], y[k] = rows[i-1], rows[i]
        y[3-j-k] = f.neg[f.add[rows[i-1], rows[i]]]
        terms.append((g, h, f.neg[y[1]], y[0]))
    return tuple(map(np.array, zip(*terms)))


def random_core(f, n, rng, trial):
    # Connected C7 layouts, with one or two sets of point relations.
    chosen = [rng.choice(f.keys)]
    occ = Counter(enumerate(chosen[0]))
    while len(chosen) < n:
        rare = [p for p in occ if occ[p] == 1]
        opts = f.through[rng.choice(rare or list(occ))]
        triple = max(rng.choices(opts, k=12), key=lambda t:
                     sum(3 if occ[v] == 1 else int(v in occ) for v in enumerate(t)))
        chosen.append(triple)
        occ.update(enumerate(triple))
    formal = np.eye(2*n, dtype=int).reshape(n, 2, -1)
    y = np.stack((formal[:, 0], formal[:, 1],
                  f.neg[f.add[formal[:, 0], formal[:, 1]]]), axis=1)
    relations = []
    for layer in range(1+trial % 2):
        weights = [1]*n if not layer else rng.choices(range(f.q), k=n)
        sums = {}
        for i, t in enumerate(chosen):
            for j, p in enumerate(t):
                sums[j, p] = f.add[sums.get((j, p), 0), f.mul[weights[i], y[i, j]]]
        relations.extend(sums.values())
    basis = kernel(f, np.array(relations)).T
    # Also sample further quotients in the target range.
    if len(basis.T) >= n and trial % 4 < 2:
        basis = dot(f, basis, np.array(rng.choices(range(f.q),
                                                   k=len(basis.T)*(n-1))).reshape(-1, n-1))
        basis = basis[:, f.reduce(basis)[1]]
    g, h, _ = np.array([f.frames[t] for t in chosen]).transpose(1, 0, 2)
    return g, h, f.neg[basis[1::2]], basis[::2]


def classify(f, core):
    if core is None:
        return 'flat'
    g, h, r, s = core
    n, m = r.shape
    if not s.any(axis=1).all() or any((r == f.mul[k, s]).all(axis=1).any()
                                      for k in range(f.q)):
        return 'flat'
    b = blocks(f, core)
    w = sum(f.rank(b[:, j]) for j in range(3))
    if 3*m < w+n:
        return 'space'
    if f.rank(b[:, :3].reshape(-1, 3*m)) < w:
        return 'colors'
    if f.rank(b.reshape(-1, 3*m)) < w+n:
        return 'Q'
    return 'direct'


def free(f, draws):
    f.keys = list(f.frames)
    f.through = {(j, x): [t for t in f.keys if t[j] == x]
                 for j in range(3) for x in f.points}
    f.ends = {(j, k, x, y): [t for t in f.through[j, x] if t[k] == y]
              for j, k in product(range(3), repeat=2) for x, y in product(f.points, repeat=2)}
    print('free F ell flat space colors Q direct best target(space colors Q direct)')
    for n in range(1, 15):
        rng = Random(10700*f.q+n)
        counts = Counter()
        best = None
        for i in range(draws):
            if n <= 2:
                core = tuple(np.array(rng.choices(range(f.q), k=n*d)).reshape(n,d)
                             for d in (3,3,n+1,n+1))
                if any(f.rank(np.array(pair)) != 2 for pair in zip(*core[:2])):
                    core = None
                else:
                    cols = f.reduce(np.vstack(core[2:]))[1]
                    core = (*core[:2], *(x[:, cols] for x in core[2:]))
            elif i % 5 == 4:
                core = cycle(f, n, rng)
            else:
                core = random_core(f, n, rng, i)
            result = classify(f, core)
            counts[result] += 1
            if result != 'flat' and core[2].shape[1] < n:
                counts['target', result] += 1
            if result == 'direct':
                delta = 2*(n-core[2].shape[1])
                if best is None or delta > best:
                    best = delta
                if delta > 0:
                    report(f, 'free-hit', core, True)
        print(f.q, n, *(counts[k] for k in ('flat', 'space', 'colors', 'Q', 'direct')),
              best, *(counts['target', k] for k in ('space', 'colors', 'Q', 'direct')))


def report(f, label, core, dump=False):
    n, m, w, eps, sig = stats(f, core)
    print(label, f.q, n, m, w, eps, sig, eps-sig)
    if eps > sig:
        if m <= 8:
            raise RuntimeError('Possible program error: inspect before continuing')
        scheme = complete(f, core)
        brent(f.q, scheme)
        if dump:
            for term in zip(*scheme):
                print(*(''.join(map(str, x.flat)) for x in term))


def rotate(f, c):
    transform = np.array([[1, 0, 0], [1, 1, 0], [0, 0, 1]])
    return tuple(dot(f, side, transform.T) for side in c[:2]) + c[2:]


def search(f, dump):
    data = list(seeds(f.q))
    assert len(data) == (6 if f.q == 3 else 2)
    print('case F ell m W eps sig difference')
    for i, core in enumerate(data):
        report(f, f'C7-{i}', core)
        while True:
            new, counts = attach(f, core)
            print('attach', 'stop' if new is None else 'add', dict(counts))
            if new is None:
                break
            core = new
            report(f, f'C7-{i}+', core)

    c = data[1]
    pair = stack([c, c])
    report(f, 'pair', pair)
    linked, _ = attach(f, pair)
    report(f, 'linked', linked, dump)
    turned = stack([c, rotate(f, c)])
    report(f, 'turned', turned)
    linked_turn, _ = attach(f, turned)
    report(f, 'turned+', linked_turn, dump)
    four = stack([c]*4)
    report(f, 'four', four)
    report(f, 'four+', bridge(f, four), dump)

    # Identify one pair of rows in a common color fiber.
    space = fibers(f, c)[0, (0, 0, 1)]
    assert np.array_equal(space, np.eye(8, dtype=int)[[1, 3]])
    compact = identify(f, pair, space.flatten())
    report(f, 'compact', compact, dump)
    for k in range(2, 5):
        report(f, f'compact*{k}', stack([compact]*k), dump)


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError('Assertions required')
    for q in (3, 4):
        field = load_field()(q)
        search(field, '--dump' in sys.argv)
        if '--dump' not in sys.argv:
            free(field, 2000)
