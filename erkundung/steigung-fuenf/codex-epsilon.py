"""Run python3 -B codex-epsilon.py [C5|C1|C7|replay] with NumPy and assertions."""
import sys
from math import prod
from collections import Counter
from itertools import combinations, product
from pathlib import Path
from random import Random
from runpy import run_path

import numpy as np

graph = run_path(str(Path(__file__).with_name("codex-schnittgraph.py")))
loader, source, rank, span = (graph[k] for k in ("loader", "source", "rank", "span"))


def inverse(matrix, p):
    n = len(matrix)
    a = np.column_stack((matrix, np.eye(n, dtype=int))) % p
    for i in range(n):
        j = i + np.flatnonzero(a[i:, i])[0]
        a[[i, j]] = a[[j, i]]
        a[i] = a[i] * pow(int(a[i, i]), -1, p) % p
        factors = a[:, i].copy()
        factors[i] = 0
        a = (a - factors[:, None] * a[i]) % p
    return a[:, n:]


def factor(matrix, p):
    i, j = np.argwhere(matrix % p)[0]
    x = matrix[:, j]
    y = matrix[i] * pow(int(x[i]), -1, p) % p
    assert np.array_equal(np.outer(x, y) % p, matrix % p)
    return x, y


def corners(a, b, p):
    g, h = a.T
    r, s = b
    return np.array([np.outer(g, s), np.outer(h, r), np.outer(g+h, r-s),
                     np.outer(g, r)]).reshape(4, -1) % p


def fan(p):
    x, y = np.eye(3, dtype=int), np.eye(5, dtype=int)
    a = [np.column_stack((x[0], h)) for h in (x[1], x[2], x[1]+x[2])]
    b = [np.array([y[i], s]) for i, s in enumerate((y[3], y[4], -y[3]-y[4]))]
    blocks = np.array([corners(u, v, p) for u, v in zip(a, b)])
    basis = list(blocks[:, 3])
    colors = []
    for k, candidates in enumerate([*blocks.transpose(1, 0, 2)[:3], np.eye(15, dtype=int)]):
        for v in candidates:
            if rank([*basis, v], p) > len(basis):
                basis.append(v)
                colors.append(k)
    dual = inverse(basis, p).T
    c = list(dual[:3])
    # Coefficients of the three corners in A M B, after removing tr(M) q.
    forms = np.array([[[0, 1], [0, -1]], [[0, 0], [1, 1]], [[0, 0], [0, -1]]])
    eye = np.eye(2, dtype=int)
    for i, k in enumerate(colors, 3):
        v, w = factor(basis[i].reshape(3, 5), p)
        if k < 3:
            f = forms[k]
            scale = int(f.trace())
            adjust = dual[i] @ blocks[:, k].T @ dual[:3] % p
        else:
            f, scale, adjust = np.diag([1, 0]), 1, 0
        for mat, coeff in [(scale*f, dual[i]-scale*adjust), (eye-scale*f, dual[i])]:
            u, z = factor(mat, p)
            a.append(np.outer(v, u))
            b.append(np.outer(z, w))
            c.append(coeff)
    terms = np.array(a), np.array(b), np.array(c).reshape(-1, 3, 5)
    loader["brent"](terms, p)
    assert len(a) == 27
    counts = Counter((rank(u, p), rank(v, p)) for u, v in zip(a, b))
    da, db = (sum(rank(u, p) for u in side)-30 for side in terms[:2])
    w = blocks[:, :3]
    dr, dw = (span(side, range(3), p) for side in (b, w))
    cuts = [4-span(b, pair, p) for pair in combinations(range(3), 2)]
    assert cuts == [0]*3
    bad = [3+span(w, pair, p)-dw for pair in combinations(range(3), 2)]
    points = np.array([[1, 0], [0, 1], [1, 1]])
    pairs = np.zeros((3, 3), dtype=int)
    for u, v in zip(a[3:], b[3:]):
        i, = np.flatnonzero(~(u @ points.T % p).any(axis=0))
        j, = np.flatnonzero(~(points[:, ::-1] * [1, -1] @ v % p).any(axis=1))
        pairs[i, j] += 1
    print("C5", p, "Brent OK", len(a), da, db, "n11,12,21,22",
          [counts[i, j] for i, j in product((1, 2), repeat=2)],
          "points", pairs.tolist(), "cuts", cuts, "s theta U_bad eps sig", sum(cuts), 9-sum(cuts)-dw,
          any(bad), 3+dr-dw, 3*dr-dw-3)


def c5():
    for p in (2, 3, 101):
        fan(p)


def edge_fan_ranks(a, b):
    # Formal R coordinates in the two rows per term.
    points = []
    for i in range(6):
        for u, v in ((0, 1), (1, 0), (1, 1)):
            formal = np.zeros(12, dtype=int)
            formal[2*i:2*i+2] = u, v
            points.append((tuple(a[i] @ [v, u] % 2), formal))
    rows = b.reshape(12, -1)
    relations = []
    sizes = []
    for k in (2, 3):
        for group in combinations(points, k):
            xs, coords = zip(*group)
            if len(set(xs)) == 1:
                rel = sum(coords) % 2
                if not (rel @ rows % 2).any():
                    relations.append(rel)
                    sizes.append(k)
    return sizes.count(2), sizes.count(3), rank(relations, 2)


def measure(name, p, terms, scheme=True):
    a, b, c = (np.array(x, dtype=int) % p for x in terms)
    if scheme:
        loader["brent"]((a, b, c), p)
        ids = [i for i in range(len(a)) if rank(a[i], p) == rank(b[i], p) == 2]
        a, b, c = a[ids], b[ids], c[ids].transpose(0, 2, 1)
    ell, n, _ = a.shape
    target = np.eye(ell, dtype=int)[:, :, None, None] * np.eye(2, dtype=int)
    assert np.array_equal(b[:, None] @ c @ a[:, None] % p, target)
    assert all(rank(z, p) == 2 for z in [*a, *b])
    w = np.array([corners(u, v, p)[:3] for u, v in zip(a, b)])
    full = tuple(range(ell))

    def dims(group):
        return span(b, group, p), span(w, group, p)

    def steps(group):
        r, d = dims(group)
        return [(2+x-r, 3+y-d) for i in group
                for x, y in [dims(tuple(j for j in group if j != i))]]

    r, d = dims(full)
    print(name, p, "Brent+blocks" if scheme else "blocks", ell, r, d,
          ell+r-d, n*r-d-ell, 3*ell-d, 2*ell-r,
          " ".join(f"{x}{y}" for x, y in steps(full)), end="")
    if name.startswith("S"):
        assert ell == 6 and p == 2
        minimal = []
        tested = 0
        for k in range(7):
            for group in combinations(full, k):
                x, y = dims(group)
                tested += 1
                if k+x-y > 0 and not any(set(h) <= set(group) for h in minimal):
                    minimal.append(group)
        print(" subsets", tested, [(g, all(z == (2, 3) for z in steps(g))) for g in minimal],
              "edge/fan/rank", *edge_fan_ranks(a, b), end="")
    print()


def c1():
    print("C1 name field checks ell R W eps sig rhoW rhoR ab...")
    for m in range(3, 9):
        terms = (tuple(zip(*source("kern-24-schritt3")["load_hk"](4)))
                 if m == 4 else loader["hk"](m))
        for p in (3, 101):
            measure(f"HK{m}", p, terms)
    kernel = source("kern-24")
    cores = kernel["L"].load_w0_cores(kernel["W0_FILE"])
    assert len(cores) == 30
    for i, core in enumerate(cores):
        measure(f"S{i}", 2, tuple(zip(*core)), False)
    data, _ = kernel["build"](cores[0], verbose=False)
    measure("K24", 2, data[:3], False)
    measure("AE", 3, loader["alpha"](3))


class Field:
    """Small tables. In F4, 2 = X, 3 = X+1, X^2 = X+1."""
    def __init__(self, q):
        self.q = q
        a, b = np.indices((q, q))
        self.add = a ^ b if q == 4 else (a+b) % q
        self.mul = (np.array([[0, 0, 0, 0], [0, 1, 2, 3], [0, 2, 3, 1], [0, 3, 1, 2]])
                    if q == 4 else a*b % q)
        self.neg = np.argmax(self.add == 0, axis=1)
        self.inv = np.argmax(self.mul == 1, axis=1)
        self.points = [v for v in product(range(q), repeat=3) if next(filter(bool, v), 0) == 1]
        self.lines = {}
        for x, y in combinations(self.points, 2):
            line = {x, y}
            for k in range(1, q):
                z = self.add[list(x), self.mul[k, list(y)]]
                line.add(tuple(map(int, self.mul[self.inv[next(filter(bool, z))], z])))
            self.lines[tuple(sorted(line))] = None
        assert len(self.lines) == len(self.points)
        self.frames = {}
        for line in self.lines:
            for x, y, z in product(line, repeat=3):
                if len({x, y, z}) < 3:
                    continue
                for k in range(1, q):
                    h = self.mul[k, list(y)]
                    w = self.add[list(x), h]
                    if np.array_equal(self.mul[self.inv[next(filter(bool, w))], w], z):
                        self.frames[x, y, z] = np.array([x, h, w])
                        break

    def reduce(self, matrix):
        a = matrix.copy()
        pivots = []
        for j in range(a.shape[1]):
            i = len(pivots)
            hits = np.flatnonzero(a[i:, j])
            if not len(hits):
                continue
            k = i+hits[0]
            a[[i, k]] = a[[k, i]]
            a[i] = self.mul[self.inv[a[i, j]], a[i]]
            factors = self.neg[a[:, j]]
            factors[i] = 0
            a = self.add[a, self.mul[factors[:, None], a[i]]]
            pivots.append(j)
            if len(pivots) == len(a):
                break
        return a, pivots

    def rank(self, a):
        return len(self.reduce(a)[1])

    def candidate(self, triples):
        # y = (sigma, -rho, rho-sigma). Impose one sum per colored point.
        ell = len(triples)
        local = np.eye(2*ell, dtype=int).reshape(ell, 2, -1)
        formal = np.stack((*local.transpose(1, 0, 2),
                           self.neg[self.add[local[:, 0], local[:, 1]]]), axis=1)
        sums = {}
        for i, triple in enumerate(triples):
            for j, x in enumerate(triple):
                sums[j, x] = self.add[sums.get((j, x), 0), formal[i, j]]
        a, piv = self.reduce(np.array(list(sums.values())))
        free = sorted(set(range(2*ell))-set(piv))
        m = len(free)
        basis = np.eye(2*ell, dtype=int)[:, free]
        basis[piv] = self.neg[a[:len(piv), free]]
        s, minus_r = basis[::2], basis[1::2]
        r = self.neg[minus_r]
        if any(self.rank(basis[i:i+2]) < 2 for i in range(0, 2*ell, 2)):
            return "degenerate"
        frames = np.array([self.frames[t] for t in triples])
        right = np.stack([s, r, self.add[r, self.neg[s]], r], axis=1)
        blocks = self.mul[frames[:, [0, 1, 2, 0], :, None], right[:, :, None, :]]
        blocks = blocks.reshape(ell, 4, -1)
        dims = [self.rank(blocks[:, j]) for j in range(3)]
        dw = self.rank(blocks[:, :3].reshape(-1, 3*m))
        dt = self.rank(blocks.reshape(-1, 3*m))
        eps = ell+m-dw
        if dt != sum(dims)+ell or eps < 1:
            return "rejected"
        self.check(frames, r, s, blocks, dims, dw)
        return "hit"

    def check(self, frames, r, s, blocks, dims, dw):
        ell, m = r.shape
        rows = np.stack([r, s], axis=1)
        assert self.rank(rows.reshape(-1, m)) == m
        # Solve for the duals of Q, annihilating the three corner spaces.
        target = np.zeros((ell, 4, ell), dtype=int)
        target[:, 3] = np.eye(ell, dtype=int)
        system = np.column_stack((blocks.reshape(-1, 3*m), target.reshape(-1, ell)))
        reduced, piv = self.reduce(system)
        assert len(piv) == dw+ell and max(piv) < 3*m
        dual = np.zeros((3*m, ell), dtype=int)
        dual[piv] = reduced[:len(piv), 3*m:]
        # Independent arithmetic for B_u C_t A_u. Use polynomial reduction for F4.
        def dot(x, y):
            if self.q != 4:
                return int(x @ y) % self.q
            z = 0
            for a, b in zip(map(int, x), map(int, y)):
                z ^= (a if b & 1 else 0) ^ (a << 1 if b & 2 else 0)
            return z ^ 7 if z & 4 else z

        for t, c in enumerate(dual.T.reshape(ell, 3, m)):
            for u, pair in enumerate(rows):
                for i, y in enumerate(pair):
                    cy = np.array([dot(row, y) for row in c])
                    for j, x in enumerate(frames[u, :2]):
                        assert dot(x, cy) == int(t == u and i == j)
        for u in range(ell):
            keep = np.arange(ell) != u
            assert self.rank(rows[keep].reshape(-1, m)) == m
            assert self.rank(blocks[keep, :3].reshape(-1, 3*m)) == dw
            assert all(self.rank(blocks[keep, j]) == dims[j] for j in range(3))
        positive = Counter()
        for k in range(1, ell+1):
            for subset in combinations(range(ell), k):
                dr = self.rank(rows[list(subset)].reshape(-1, m))
                d = self.rank(blocks[list(subset), :3].reshape(-1, 3*m))
                if k+dr-d > 0:
                    positive[k] += 1
        print("positive subsets by size", dict(positive))
        print("HIT F", self.q, "ell m P W T eps sig", ell, m, dims, dw, len(piv),
              ell+m-dw, 3*m-dw-ell, "blocks OK all ab=23")
        for i, (g, h, _) in enumerate(frames):
            print(i, *("".join(map(str, v)) for v in (g, h, r[i], s[i])))


def pappus(f):
    # Three labelled classes A_i,B_j,C_(i+j). Fix A0,B0,C0 by projectivity.
    e, d, z = (1, 0, 0), (0, 1, 0), (1, 1, 0)
    pattern = [(i, 3+j, 6+(i+j) % 3) for i, j in product(range(3), repeat=2)]
    assigned = {0: e, 3: d, 6: z}

    def extend():
        if len(assigned) == 9:
            triples = [tuple(assigned[i] for i in t) for t in pattern]
            lines = [next(line for line in f.lines if set(t) <= set(line)) for t in triples]
            if len(set(lines)) == 9:
                yield triples
            return
        best = None
        for i in range(9):
            if i in assigned:
                continue
            options = set(f.points)-set(assigned.values())
            for t in pattern:
                if i in t and all(j in assigned for j in t if i != j):
                    options = {v for v in options if tuple(v if j == i else assigned[j]
                                                           for j in t) in f.frames}
            if best is None or len(options) < len(best[1]):
                best = i, options
        i, options = best
        for v in sorted(options):
            assigned[i] = v
            yield from extend()
            del assigned[i]

    layouts = list(extend())
    print("Pappus F", f.q, "layouts", len(layouts))
    for trials, triples in enumerate(layouts, 1):
        if f.candidate(triples) == "hit":
            print("tested", trials, "then omit last line")
            f.candidate(triples[:-1])
            break


def sample(f):
    frames = list(f.frames)
    for ell in range(1, 10):
        seen = set()
        counts = Counter()
        rng = Random(513 + ell)
        for trial in range(1, 10001):
            # Grow a connected configuration, favoring singly occupied vertices.
            chosen = [rng.choice(frames)]
            occ = Counter(enumerate(chosen[0]))
            while len(chosen) < ell:
                rare = [v for v in occ if occ[v] == 1]
                j, x = rng.choice(rare or list(occ))
                options = f.through[j, x]
                weights = [prod([1 if (k, y) not in occ else
                                    8 if occ[k, y] == 1 else 3 for k, y in enumerate(t)])
                           for t in options]
                t = rng.choices(options, weights)[0]
                chosen.append(t)
                occ.update(enumerate(t))
            key = tuple(sorted(chosen))
            if min(occ.values()) < 2 or key in seen:
                continue
            seen.add(key)
            outcome = f.candidate(key)
            counts[outcome] += 1
            if outcome == "hit":
                break
        print("random F", f.q, "ell draws unique", ell, trial, len(seen), dict(counts))


def c7():
    fields = [Field(q) for q in (2, 3, 4)]
    for f in fields:
        pappus(f)
    for f in fields:
        f.through = {(j, x): [t for t in f.frames if t[j] == x]
                     for j in range(3) for x in f.points}
        sample(f)


def replay():
    # Left frames retained from the pilot random search, encoded as g,h.
    f = Field(3)
    print("C7 pilot replay F 3")
    for data in ("001011 001102 001121 111022 111011 111201 112102 112121",
                 "010022 010100 010102 010211 101011 101200 101122 121102 121211"):
        triples = []
        for pair in data.split():
            g, h = np.array(list(map(int, pair))).reshape(2, 3)
            triples.append(tuple(graph["point"](v, 3) for v in (g, h, (g+h) % 3)))
        assert f.candidate(triples) == "hit"


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Assertions required")
    for task in sys.argv[1:] or ["C5", "C1", "C7"]:
        {"C5": c5, "C1": c1, "C7": c7, "replay": replay}[task]()
