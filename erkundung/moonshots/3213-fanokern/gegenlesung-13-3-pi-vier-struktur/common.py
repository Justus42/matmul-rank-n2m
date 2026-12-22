"""Shared helpers for the independent re-check (structure part, pi' = 4).

Conventions (own, not taken from any other program):
  * A = F_2^3, a point is an int 1..7 (bit k = coordinate k).
  * Lambda^2 A is identified with A* via the volume form; a wedge a^b is the
    functional cross(a, b), x -> det(a, b, x).  a ^ X = 0  <=>  X in <a>.
  * A label in T = F_2^2 is an int 0..3, bit 0 = e_1, bit 1 = e_2.
"""

import json
import os

HERE = os.path.dirname(os.path.abspath(__file__))
POINTS = list(range(1, 8))


def bit(x, k):
    return (x >> k) & 1


def dot(a, b):
    return bin(a & b).count("1") & 1


def cross(a, b):
    a0, a1, a2 = bit(a, 0), bit(a, 1), bit(a, 2)
    b0, b1, b2 = bit(b, 0), bit(b, 1), bit(b, 2)
    c0 = (a1 & b2) ^ (a2 & b1)
    c1 = (a2 & b0) ^ (a0 & b2)
    c2 = (a0 & b1) ^ (a1 & b0)
    return c0 | (c1 << 1) | (c2 << 2)


def pkg_point(P1, P2, t):
    """P(t) = t_1 P_1 + t_2 P_2."""
    return (P1 if t & 1 else 0) ^ (P2 if t & 2 else 0)


class Basis:
    """Incremental GF(2) row echelon basis on int bitmasks."""

    def __init__(self, vecs=()):
        self.piv = {}
        for v in vecs:
            self.add(v)

    def reduce(self, v):
        while v:
            h = v.bit_length() - 1
            if h in self.piv:
                v ^= self.piv[h]
            else:
                return v
        return 0

    def add(self, v):
        v = self.reduce(v)
        if v:
            self.piv[v.bit_length() - 1] = v
            return True
        return False

    def contains(self, v):
        return self.reduce(v) == 0

    def copy(self):
        b = Basis()
        b.piv = dict(self.piv)
        return b

    @property
    def rank(self):
        return len(self.piv)


def rank(vecs):
    return Basis(vecs).rank


def nullspace(rows, nvars):
    """Basis of {x in F_2^nvars : row . x = 0 for all rows} (rows as ints)."""
    piv = {}  # pivot column -> fully reduced row
    for r in rows:
        for c, pr in piv.items():
            if bit(r, c):
                r ^= pr
        if r:
            c = (r & -r).bit_length() - 1
            for c2 in list(piv):
                if bit(piv[c2], c):
                    piv[c2] ^= r
            piv[c] = r
    free = [c for c in range(nvars) if c not in piv]
    basis = []
    for f in free:
        x = 1 << f
        for c, pr in piv.items():
            if bit(pr, f):
                x |= 1 << c
        basis.append(x)
    return basis


def solve(rows, rhs, nvars):
    """One solution x of row_i . x = rhs_i over F_2, or None."""
    aug = [(r, b) for r, b in zip(rows, rhs)]
    piv = []
    used = set()
    for c in range(nvars):
        sel = None
        for i, (r, b) in enumerate(aug):
            if i not in used and bit(r, c):
                sel = i
                break
        if sel is None:
            continue
        used.add(sel)
        pr, pb = aug[sel]
        for i, (r, b) in enumerate(aug):
            if i != sel and bit(r, c):
                aug[i] = (r ^ pr, b ^ pb)
        piv.append((c, sel))
    for i, (r, b) in enumerate(aug):
        if r == 0 and b:
            return None
    x = 0
    for c, i in piv:
        if aug[i][1]:
            x |= 1 << c
    return x


def load_jsonl(path):
    with open(path) as fh:
        return [json.loads(l) for l in fh if l.strip()]


def repo_path(*parts):
    # .../erkundung/moonshots/3213-fanokern/<this dir>
    return os.path.join(os.path.dirname(HERE), *parts)
