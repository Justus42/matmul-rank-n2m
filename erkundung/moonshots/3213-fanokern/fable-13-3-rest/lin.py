"""GF(2) linear algebra on Python integers, and the conventions of the report.

A = F2^3 (3-bit integers), X = F2^m (m-bit integers), E = A (x) X (3m bits:
row i of the 3 x m matrix sits at bits i*m .. i*m+m-1).  A term is
(cols, rows): cols = (p, q) are the two columns of the left 3x2 matrix,
rows = (y, x) the two rows of the right 2xm matrix.  Colours c = 0, 1, 2 have
left values p, q, p+q and right values x, y, x+y.  Its path is
(p (x) x, q (x) y, (p+q) (x) (x+y)) in E^3.
"""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[4]
POINTS = list(range(1, 8))
LINES = [f for f in range(1, 8)]          # a line is the kernel of f in A*


def dot3(f, p):
    return bin(f & p).count("1") & 1


def on_line(f):
    return [p for p in POINTS if not dot3(f, p)]


class Space:
    """Subspace with fully reduced echelon basis; reduction is a linear map."""

    def __init__(self, vecs=()):
        self.b = {}
        for v in vecs:
            self.add(v)

    def red(self, v):
        for h in sorted(self.b, reverse=True):
            if v >> (h - 1) & 1:
                v ^= self.b[h]
        return v

    def add(self, v):
        v = self.red(v)
        if not v:
            return False
        h = v.bit_length()
        for k in list(self.b):
            if self.b[k] >> (h - 1) & 1:
                self.b[k] ^= v
        self.b[h] = v
        return True

    def has(self, v):
        return self.red(v) == 0

    @property
    def dim(self):
        return len(self.b)

    def basis(self):
        return [self.b[h] for h in sorted(self.b)]


def rank(vecs):
    return Space(vecs).dim


def kernel(images):
    """All index masks c with sum_{k in c} images[k] = 0 (a basis of them)."""
    ech, out = {}, []
    for idx, v in enumerate(images):
        comb = 1 << idx
        while v:
            h = v.bit_length()
            if h not in ech:
                ech[h] = (v, comb)
                break
            v ^= ech[h][0]
            comb ^= ech[h][1]
        if not v:
            out.append(comb)
    return out


def tensor(a, x, m):
    out = 0
    for i in range(3):
        if a >> i & 1:
            out |= x << (i * m)
    return out


def path(cols, rows, m):
    p, q = cols
    y, x = rows
    return (tensor(p, x, m), tensor(q, y, m), tensor(p ^ q, x ^ y, m))


def full(z, m):
    w = 3 * m
    return z[0] | z[1] << w | z[2] << (2 * w)


def product(cols, rows, m):
    w = 3 * m
    out = 0
    for i in range(2):
        for j in range(2):
            out |= tensor(cols[i], rows[j], m) << ((2 * i + j) * w)
    return out


def tau(n, m):
    """The slice of the multiplication tensor belonging to the output n in E."""
    return n | n << (9 * m)


def apply_right(t, fn, m):
    """Apply a linear map X -> X' (given as a function on m-bit ints) to E."""
    mask = (1 << m) - 1
    return sum(fn(t >> (i * m) & mask) << (i * m) for i in range(3))


def contract_left(t, f, m):
    """(f (x) id)(t) for f in A*."""
    mask = (1 << m) - 1
    out = 0
    for i in range(3):
        if f >> i & 1:
            out ^= t >> (i * m) & mask
    return out


# ---------------------------------------------------------------- loading
def bits(row):
    return sum((int(x) & 1) << i for i, x in enumerate(row))


def load_json(name):
    data = json.loads((ROOT / name).read_text())
    m = data.get("m") or data["format"][2]
    terms = []
    for prod in data.get("products") or data["summanden"]:
        cols = tuple(bits(col) for col in zip(*prod["u"]))
        rows = tuple(bits(row) for row in prod["v"])
        terms.append((cols, rows))
    return m, terms


def load_txt(name):
    lines = (ROOT / name).read_text().split("\n")
    m = int(lines[0].split()[0])
    terms = []
    for line in lines[1:]:
        if not line.strip():
            continue
        a, b, _ = line.split()
        A = [[int(a[2 * i + j]) for j in range(2)] for i in range(3)]
        cols = tuple(sum(A[i][j] << i for i in range(3)) for j in range(2))
        rows = tuple(sum(int(b[i * m + k]) << k for k in range(m)) for i in range(2))
        terms.append((cols, rows))
    return m, terms
