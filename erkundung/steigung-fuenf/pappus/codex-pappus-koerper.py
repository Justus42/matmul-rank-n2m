"""Reproduce the Pappus certificates and searches with Python 3 and NumPy."""
import hashlib
import json
import subprocess
import sys
from collections import Counter
from fractions import Fraction
from itertools import combinations, product
from pathlib import Path
from runpy import run_path

import numpy as np

HERE = Path(__file__).resolve().parent
old = run_path(str(HERE.parent / 'codex-schlupfsuche.py'))


def verify(terms, q, m):
    """Expand sparse tensor entries independently of elimination and completion."""
    if q == 4:
        def add(a, b):
            return a ^ b

        def mul(a, b):
            return 0 if not a or not b else 1 + (a+b-2) % 3
    elif q == 9:
        def add(a, b):
            return (a+b) % 3 + 3*((a//3+b//3) % 3)

        def mul(a, b):
            return (a*b-a//3*(b//3)) % 3 + 3*((a*(b//3)+b*(a//3)) % 3)
    else:
        def add(a, b):
            return (a+b) % q if q else a+b

        def mul(a, b):
            return a*b % q if q else a*b

    tensor = [0]*(36*m*m)
    for term in terms:
        nz = []
        for matrix, (nr, nc) in zip(term, [(3, 2), (2, m), (3, m)], strict=True):
            assert len(matrix) == nr and all(len(row) == nc for row in matrix)
            entries = [int(x) if q else Fraction(x) for row in matrix for x in row]
            assert not q or all(0 <= x < q for x in entries)
            nz.append([(i, x) for i, x in enumerate(entries) if x])
            assert nz[-1]
        for (u, a), (v, b), (w, c) in product(*nz):
            idx = (u*2*m+v)*3*m+w
            tensor[idx] = add(tensor[idx], mul(mul(a, b), c))
    for i, j, k, l, s, t in product(range(3), range(2), range(2), range(m), range(3), range(m)):
        idx = ((((2*i+j)*2+k)*m+l)*3+s)*m+t
        assert tensor[idx] == int(i == s and j == k and l == t)
    print('Brent', q or 'Q', 'm r equations errors', m, len(terms), len(tensor), 0)


def save(terms, q, m, method):
    name = f'3x2x{m}-r{len(terms)}-' + (f'gf{q}' if q else 'q')
    ring = {3: 'GF(3)', 4: 'GF(4), 2 = X, 3 = X+1, X^2 = X+1', 0: 'Q'}[q]
    source = 'codex-schlupfsuche.py, C7-1' if q else 'codex-pappus-koerper.py'
    data = dict(format_version=1, id=name, n=3, k=2, m=m, rank=len(terms), ring=ring,
                origin=dict(source=source, method=method, created='2026-12-12', created_by='Codex'),
                products=[{key: [list(map(str, row)) for row in matrix]
                           for key, matrix in zip('uvw', term)} for term in terms])
    path = HERE / (name+'.json')
    path.write_text(json.dumps(data, indent=2)+'\n')
    raw = path.read_bytes()
    doc = json.loads(raw)
    assert (doc['n'], doc['k'], doc['m'], doc['rank'], doc['ring']) == (3, 2, m, 5*m-1, ring)
    assert len(doc['products']) == doc['rank']
    print(path.name, 'sha256', hashlib.sha256(raw).hexdigest(), flush=True)
    verify([tuple(p[key] for key in 'uvw') for p in doc['products']], q, m)
    if q == 3:
        sys.stdout.flush()
        subprocess.run([sys.executable, '-B', str(HERE/'begleitchat-pruefung-json.py'),
                        str(path), '3'], check=True)


def preserve():
    for q in (3, 4):
        f = old['load_field']()(q)
        c = list(old['seeds'](q))[1]
        pair = old['stack']([c, c])
        compact = old['identify'](f, pair, old['fibers'](f, c)[0, (0, 0, 1)].flatten())
        linked, _ = old['attach'](f, pair)
        for label, core in [('compact', compact), ('linked', linked)]:
            save(list(zip(*old['complete'](f, core))), q, core[2].shape[1], label)


def eye(n):
    return [[int(i == j) for j in range(n)] for i in range(n)]


def transpose(rows):
    return list(map(list, zip(*rows, strict=True)))


class Field:
    """q=0 denotes Q. GF(9) uses a+3b for a+bX with X^2=-1."""
    def __init__(self, q):
        self.q = q
        if q == 9:
            self.plus = [[(i+j) % 3 + 3*((i//3+j//3) % 3) for j in range(9)] for i in range(9)]
            self.times = []
            for i in range(9):
                row = [0]
                for j in range(1, 9):
                    x = (-(i//3)) % 3 + 3*(i % 3)
                    row.append(self.plus[row[j-1]][i] if j % 3 else self.plus[row[j-3]][x])
                self.times.append(row)
            self.minus = [row.index(0) for row in self.plus]

    def add(self, a, b):
        if self.q == 9:
            return self.plus[a][b]
        return (a+b) % self.q if self.q else a+b

    def neg(self, a):
        if self.q == 9:
            return self.minus[a]
        return -a % self.q if self.q else -a

    def mul(self, a, b):
        if self.q == 9:
            return self.times[a][b]
        return a*b % self.q if self.q else a*b

    def inv(self, a):
        assert a
        if self.q == 9:
            return self.times[a].index(1)
        return pow(a, -1, self.q) if self.q else Fraction(1, a)

    def scale(self, a, v):
        return [self.mul(a, x) for x in v]

    def axpy(self, v, a, w):
        return [self.add(x, self.mul(a, y)) if y else x for x, y in zip(v, w, strict=True)]

    def combine(self, coeff, rows):
        out = [0]*len(rows[0])
        for a, row in zip(coeff, rows, strict=True):
            if a:
                out = self.axpy(out, a, row)
        return out

    def reduce(self, rows):
        a = [list(row) for row in rows]
        piv = []
        for j in range(len(a[0])):
            i = len(piv)
            k = next((k for k in range(i, len(a)) if a[k][j]), None)
            if k is None:
                continue
            a[i], a[k] = a[k], a[i]
            a[i] = self.scale(self.inv(a[i][j]), a[i])
            for k, row in enumerate(a):
                if k != i and row[j]:
                    a[k] = self.axpy(row, self.neg(row[j]), a[i])
            piv.append(j)
            if len(piv) == len(a):
                break
        return a, piv

    def rank(self, rows):
        return len(self.reduce(rows)[1])

    def quotient(self, relations):
        reduced, piv = self.reduce(relations)
        free = [j for j in range(len(relations[0])) if j not in piv]
        out = [[int(i == j) for j in free] for i in range(len(relations[0]))]
        for i, p in enumerate(piv):
            out[p] = [self.neg(reduced[i][j]) for j in free]
        return out

    def point(self, x):
        return tuple(self.scale(self.inv(next(filter(bool, x))), x))

    def cross(self, x, y):
        return self.point([self.add(self.mul(x[i-2], y[i-1]), self.neg(self.mul(x[i-1], y[i-2])))
                           for i in range(3)])

    def frames(self, t, v):
        # Prescribe the disjoint lines 00 and 11. Intersect their cross joins.
        a, b, c = (1, 0, 0), (0, 1, 0), (1, 1, 0)
        d, e, f = (0, 0, 1), (1, t, 1), (v, self.mul(t, v), 1)
        meet = self.cross
        points = [a, d, meet(meet(b, f), meet(e, c)),
                  b, e, meet(meet(a, f), meet(d, c)),
                  c, meet(meet(a, e), meet(d, b)), self.point(f)]
        if len(set(points)) != 9:
            return None
        triples = [(points[i], points[3+j], points[6+(i+j) % 3])
                   for i, j in product(range(3), repeat=2)]
        if len({meet(x, y) for x, y, z in triples}) < 9:
            return None
        frames = []
        for x, y, z in triples:
            mat, piv = self.reduce(transpose([x, y, z]))
            assert piv == [0, 1] and mat[0][2] and mat[1][2]
            h = self.scale(self.mul(mat[1][2], self.inv(mat[0][2])), y)
            assert self.point(self.axpy(x, 1, h)) == z
            frames.append((list(x), h))
        return triples, frames

    def seed(self, triples, frames):
        # C7: formal rows s, -r, r-s. Omit line 22 before taking the quotient.
        rows = eye(16)
        sums = {}
        for i, triple in enumerate(triples[:-1]):
            u, v = rows[2*i:2*i+2]
            for j, y in enumerate((u, v, self.scale(self.neg(1), self.axpy(u, 1, v)))):
                key = j, triple[j]
                sums[key] = self.axpy(sums.get(key, [0]*16), 1, y)
        basis = self.quotient(list(sums.values()))
        return [(g, h, self.scale(self.neg(1), basis[2*i+1]), basis[2*i])
                for i, (g, h) in enumerate(frames[:-1])]

    def outer(self, x, y):
        return [self.scale(a, y) for a in x]

    def blocks(self, core):
        return [[(g, r), (g, s), (h, r), (self.axpy(g, 1, h), self.axpy(r, self.neg(1), s))]
                for g, h, r, s in core]

    def flat(self, pair):
        return sum(self.outer(*pair), [])

    def measure(self, core):
        n, m = len(core), len(core[0][2])
        rows = [row for term in core for row in term[2:]]
        assert self.rank(rows) == m
        if any(self.rank([g, h]) < 2 or self.rank([r, s]) < 2 for g, h, r, s in core):
            return None
        groups = [list(map(self.flat, z)) for z in transpose(self.blocks(core))]
        dims = [self.rank(group) for group in groups]
        total = self.rank(sum(groups, []))
        if dims[0] != n or total != sum(dims):
            return None
        w = sum(dims[1:])
        return n, m, *dims[1:], total, n+m-w, 3*m-n-w

    def compact(self, core, i, j):
        rows = eye(16)
        quotient = self.quotient([self.axpy(rows[i], 1, rows[8+j])])
        return [(g, h, self.combine(r, side), self.combine(s, side))
                for side in (quotient[:8], quotient[8:]) for g, h, r, s in core]

    def complete(self, core):
        # C5, with a square basis of Q followed by independent colored corners.
        n, d = len(core), 3*len(core[0][2])
        groups = transpose(self.blocks(core))
        rows = list(map(self.flat, sum(groups, [])))
        piv = self.reduce(transpose(rows))[1]
        assert len(piv) == d and piv[:n] == list(range(n))
        aug, cols = self.reduce([rows[p]+unit for p, unit in zip(piv, eye(d))])
        assert cols == list(range(d))
        dual = transpose([row[d:] for row in aug])

        def output(row):
            return [row[i:i+d//3] for i in range(0, d, d//3)]

        terms = [(transpose([g, h]), [r, s], output(z)) for (g, h, r, s), z in zip(core, dual)]
        minus = self.neg(1)
        # Each pair factors F and I-F, followed by the correction sign.
        forms = {1: (([minus, 1], [0, 1]), ([1, 0], [1, 1]), 1),
                 2: (([0, 1], [1, 1]), ([1, minus], [1, 0]), minus),
                 3: (([0, 1], [0, 1]), ([1, 0], [1, 0]), 1)}
        for p, z in zip(piv[n:], dual[n:]):
            color, idx = divmod(p, n)
            x, y = groups[color][idx]
            first, second, sign = forms[color]
            coeff = [self.combine(z, [[a] for a in row])[0] for row in rows[color*n:(color+1)*n]]
            adjusted = self.axpy(z, sign, self.combine(coeff, dual[:n]))
            for (u, v), out in [(first, adjusted), (second, z)]:
                terms.append((self.outer(x, u), self.outer(v, y), output(out)))
        assert len(terms) == 74
        return terms


def other_fields():
    print('dimensions: ell m P1 P2 P3 total eps sig')
    for q, start in [(5, 2), (7, 2), (9, 2), (9, 3), (101, 2), (0, 2)]:
        f = Field(q)
        stop = min(q or 12, 12)
        for t, v in product(range(start, stop), range(2, stop)):
            layout = f.frames(t, v)
            if layout is None:
                continue
            c = f.seed(*layout)
            info = f.measure(c)
            if not info or info[-2:] != (1, 1):
                continue
            print('seed', q or 'Q', 't v', t, v, *info)
            pairs = sorted(combinations(range(8), 2), key=lambda pair: pair != (1, 3))
            for i, j in pairs:
                compact = f.compact(c, i, j)
                dims = f.measure(compact)
                if dims:
                    break
            else:
                continue
            print('compact', q or 'Q', 'rows', i+1, j+9, *dims)
            terms = f.complete(compact)
            verify(terms, q, 15)
            if not q:
                save(terms, q, 15, f'Pappus t={t}, v={v}, compact rows {i+1},{j+9}')
            break
        else:
            raise RuntimeError(f'No construction for {q}')


def integer_check():
    data = json.loads((HERE/'3x2x15-r74-q.json').read_text())
    sides = []
    for key in 'uvw':
        a = np.array([[[Fraction(x) for x in row] for row in term[key]]
                      for term in data['products']], dtype=object)
        assert all((8*x).denominator == 1 for x in a.flat)
        sides.append((8*a).astype(int))
    print('Q denominators', sorted({Fraction(x).denominator for term in data['products']
                                    for side in term.values() for row in side for x in row}))
    assert 74*max(int(abs(side).max()) for side in sides)**3 < 2**63
    a, b, c = sides
    for i, j, k, l in product(range(3), range(2), range(2), range(15)):
        out = (a[:, i, j]*b[:, k, l]) @ c.reshape(74, 45)
        expected = np.zeros((3, 15), int)
        expected[i, l] = 512*int(j == k)
        assert np.array_equal(out.reshape(3, 15), expected)
    print('Q integer check scale 8^3 unit pairs 180 equations 8100 errors 0')


def batch_rank(f, matrices):
    """Independent row elimination in a batch of small GF(3) or GF(4) matrices."""
    a = matrices.copy()
    size, height, width = a.shape
    row = np.arange(size)
    ranks = np.zeros(size, int)
    for j in range(width):
        nz = (a[:, :, j] != 0) & (np.arange(height) >= ranks[:, None])
        idx = row[nz.any(axis=1)]
        if len(idx):
            k = nz[idx].argmax(axis=1)
            i = ranks[idx]
            piv = a[idx, k, j:]
            piv = f.mul[f.inv[piv[:, :1]], piv]
            a[idx, k, j:] = a[idx, i, j:]
            a[idx, i, j:] = piv
            factors = f.neg[a[idx, :, j]]
            factors[np.arange(len(idx)), i] = 0
            a[idx, :, j:] = f.add[a[idx, :, j:], f.mul[factors[:, :, None], piv[:, None]]]
            ranks[idx] += 1
    return ranks


def projections(f, d, rng, limit):
    # All one-dimensional images, otherwise sample distinct full-rank quotients.
    if d == 7:
        for i in range(8):
            for tail in product(range(f.q), repeat=7-i):
                yield np.array([0]*i+[1]+list(tail), int)[:, None]
        return
    seen = set()
    while len(seen) < limit:
        rel = rng.integers(f.q, size=(d, 8))
        proj = old['kernel'](f, rel).T
        if proj.shape[1] == 8-d and proj.tobytes() not in seen:
            seen.add(proj.tobytes())
            yield proj
            if len(seen) == limit:
                return


def lift(f, base, part, proj):
    # Lift the projected part back into the first eight coordinates by a map L.
    # Every projected color relation must land in the original color space.
    a = old['blocks'](f, base)
    b = old['blocks'](f, part)
    n = len(b)
    small = old['blocks'](f, (*part[:2], *(old['dot'](f, x, proj) for x in part[2:])))
    constraints = []
    for j in range(3):
        relations = old['kernel'](f, small[:, j].T)
        annihilator = old['kernel'](f, a[:, j]).reshape(-1, 3, 8)
        for rel in relations:
            mat = old['dot'](f, rel, b[:, j]).reshape(3, 8)
            target = annihilator[:, None] if f.q == 4 else annihilator
            constraints.extend(old['dot'](f, mat.T, target).reshape(-1, 64))
    kernel = old['kernel'](f, np.array(constraints, int).reshape(-1, 64))
    # Exactly one extra Q relation must have nonzero image in the old slack.
    ann = old['kernel'](f, a.reshape(-1, 24)).reshape(3, 8)
    for rel in old['kernel'](f, small.reshape(4*n, -1).T):
        if not rel[3::4].any():
            continue
        mat = old['dot'](f, rel, b.reshape(4*n, -1)).reshape(3, 8)
        image = old['dot'](f, kernel, old['dot'](f, mat.T, ann).reshape(-1, 1))
        if not image.any():
            return None
        lift_map = kernel[np.flatnonzero(image)[0]].reshape(8, 8)
        full = np.column_stack((lift_map, proj))
        left = [np.vstack(pair) for pair in zip(base[:2], part[:2])]
        right = [np.vstack((np.pad(x, ((0, 0), (0, n-1))), old['dot'](f, y, full)))
                 for x, y in zip(base[2:], part[2:])]
        return (*left, *right)
    raise AssertionError('missing Q relation')


def narrow(q, m, limit, flats):
    f = old['load_field']()(q)
    c = list(old['seeds'](q))[1]
    n = m-7
    subs = np.array(list(combinations(range(8), n)))
    rng = np.random.default_rng(20261212+100*q+m)
    maps = np.array(flats + list(projections(f, 9-n, rng, limit)))
    assert len(maps) and maps.shape[1:] == (8, n-1)
    tally = Counter()
    for start in range(0, len(maps), 64):
        batch = maps[start:start+64]
        g, h, r, s = c
        right = np.stack((s, r, f.add[r, f.neg[s]], r), axis=1)
        target = batch[:, None] if q == 4 else batch
        reduced = old['dot'](f, right.reshape(-1, 8), target).reshape(len(batch), 8, 4, n-1)
        left = np.stack((g, h, f.add[g, h], g), axis=1)
        b = f.mul[left[None, :, :, :, None], reduced[:, :, :, None, :]]
        b = b[:, subs].reshape(-1, n, 4, 3*(n-1))
        w = sum(batch_rank(f, b[:, :, j]) for j in range(3))
        # Cross-check the first projection of every batch against scalar C7 ranks.
        test = (*c[:2], *(old['dot'](f, x, batch[0]) for x in c[2:]))
        control = old['blocks'](f, test)[subs[0]]
        assert np.array_equal(control, b[0])
        assert w[0] == sum(f.rank(control[:, j]) for j in range(3))
        ix = np.flatnonzero(w <= 2*(n-1))
        tally['space'] += len(w)-len(ix)
        if not len(ix):
            continue
        dw = batch_rank(f, b[ix, :, :3].reshape(len(ix), 3*n, -1))
        good = ix[dw == w[ix]]
        tally['colors'] += len(ix)-len(good)
        if not len(good):
            continue
        dt = batch_rank(f, b[good].reshape(len(good), 4*n, -1))
        viable = good[dt == w[good]+n-1]
        tally['Q'] += len(good)-len(viable)
        for i in viable:
            j, k = divmod(i, len(subs))
            part = tuple(x[subs[k]] for x in c)
            lifted = lift(f, c, part, batch[j])
            if lifted is None:
                tally['lift'] += 1
                continue
            print('control' if m == 15 else 'HIT', q, m, old['stats'](f, lifted), flush=True)
            verify(list(zip(*old['complete'](f, lifted))), q, m)
            if m < 15:
                print([x.tolist() for x in lifted])
            return
    assert m < 15
    assert sum(tally.values()) == len(maps)*len(subs)
    print(q, m, len(flats), len(maps), len(subs),
          *(tally[k] for k in ('space', 'colors', 'Q', 'lift')), flush=True)


def corner_flats(f, c):
    """Enumerate kernels generated by right corners, once by greedy basis."""
    _, _, r, s = c
    pool = np.vstack((r, s, f.add[r, f.neg[s]]))
    pool = np.unique([f.mul[f.inv[next(filter(bool, x))], x] for x in pool], axis=0)
    assert len(pool) == 21
    levels = {d: [] for d in range(2, 7)}

    def visit(proj, first):
        vals = old['dot'](f, pool, proj)
        for i in range(first, len(vals)):
            row = vals[i]
            if not row.any():
                continue
            j = np.flatnonzero(row)[0]
            norm = f.mul[f.inv[row[j]], row]
            # Reject a non-greedy new generator of the same flat.
            if i and ((vals[:i, j] != 0) &
                      (vals[:i] == f.mul[vals[:i, j, None], norm]).all(axis=1)).any():
                continue
            new = np.delete(f.add[proj, f.mul[f.neg[proj[:, j, None]], norm]], j, axis=1)
            d = 8-new.shape[1]
            if d >= 2:
                levels[d].append(new)
            if d < 6:
                visit(new, i+1)

    visit(np.eye(8, dtype=int), 0)
    return levels


def widths():
    print('q m corner_maps maps subsets space colors Q lift')
    for q in (4, 3):
        narrow(q, 9, 0, [])
        f = old['load_field']()(q)
        c = list(old['seeds'](q))[1]
        levels = corner_flats(f, c)
        for m in range(10, 15):
            narrow(q, m, 2048, levels[16-m])
        narrow(q, 15, 0, [np.delete(np.eye(8, dtype=int), 3, axis=1)])


def layouts(f):
    a, b, c = (1, 0, 0), (0, 1, 0), (1, 1, 0)
    lines = {tuple(sorted((x, y))): set(line) for line in f.lines for x, y in combinations(line, 2)}

    def join(x, y):
        return lines[tuple(sorted((x, y)))]

    def meet(x, y, z, w):
        point, = join(x, y) & join(z, w)
        return point

    for d, e, u in f.frames:
        if any(x in join(a, b) for x in (d, e, u)):
            continue
        if any(x in join(d, e) for x in (a, b, c)):
            continue
        pts = [a, d, meet(b, u, e, c), b, e, meet(a, u, d, c), c, meet(a, e, d, b), u]
        if len(set(pts)) != 9:
            continue
        triples = [(pts[i], pts[3+j], pts[6+(i+j) % 3]) for i, j in product(range(3), repeat=2)]
        if all(t in f.frames for t in triples) and len({frozenset(join(x, y)) for x, y, z in triples}) == 9:
            yield triples


def counts(f):
    # Right coordinates depend only on the incidence pattern, not the embedding.
    _, _, r, s = list(old['seeds'](f.q))[1]
    hist = Counter()
    for triples in layouts(f):
        g, h, _ = np.array([f.frames[t] for t in triples[:-1]]).transpose(1, 0, 2)
        c = g, h, r, s
        assert old['stats'](f, c) == (8, 8, 15, 1, 1)
        ann = old['kernel'](f, old['blocks'](f, c).reshape(-1, 24)).reshape(3, 8)
        fibers = old['fibers'](f, c)
        compact = linked = frames = 0
        q = f.q
        gl = (q*q-1)*(q*q-q)
        for space in fibers.values():
            if len(space) and f.rank(old['dot'](f, space, ann.T)) == 2:
                compact += gl*q**(2*(len(space)-2))//(q-1)
        for (x, y, _), (g, h, z) in f.frames.items():
            first, second = fibers[0, x], fibers[1, y]
            if not len(first) or not len(second):
                continue
            # Images of s,-r separately in the two quotient coordinates.
            u = old['dot'](f, first, old['dot'](f, z, ann)[:, None])
            v = old['dot'](f, second, old['dot'](f, np.array([z, g]), ann).T)
            image = np.vstack((np.column_stack((u, np.zeros_like(u))), v))
            if f.rank(image) == 2:
                frames += 1
                linked += gl*q**(2*(len(image)-2))//(q-1)
        hist[compact, frames, linked] += 1
    print('q embeddings histogram (compact,frames,linked):count', f.q, sum(hist.values()), dict(hist))


def shared(f, k):
    # Use distinct combinations of the two slack directions in every copy.
    c = list(old['seeds'](f.q))[1]
    base = old['stack']([c]*k)
    mix = np.ones((k, k), int)
    for i in range(1, k):
        mix[i, i] = 2
    assert f.rank(mix) == k
    for i in range(0, k, 2):
        r, s = np.zeros((2, 8*k), int)
        r[5::8], s[1::8] = mix[i], mix[i+1]
        base = old['append'](base, ([0, 0, 1], [0, 1, 0], r, s))
        print('shared q copies links stats', f.q, k, i//2+1, old['stats'](f, base))
        verify(list(zip(*old['complete'](f, base))), f.q, 8*k)


def extra():
    for q in (3, 4):
        f = old['load_field']()(q)
        counts(f)
        for k in (4, 6):
            shared(f, k)


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError('Assertions required')
    for task in sys.argv[1:] or ['preserve', 'fields', 'widths', 'extra']:
        if task == 'fields':
            other_fields()
            integer_check()
        else:
            {'preserve': preserve, 'widths': widths, 'extra': extra}[task]()
