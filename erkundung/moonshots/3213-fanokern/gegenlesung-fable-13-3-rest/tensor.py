"""Own conventions for <3,2,m> over GF(2).

A = F2^3 (points 1..7), X = F2^m.  E = A (x) X as an int with bit i*m+k for the
A-coordinate i and the X-coordinate k.  A product has left columns p, q in A
and right rows r0, r1 in X; its tensor has the four blocks
  b00 = p(x)r0, b01 = p(x)r1, b10 = q(x)r0, b11 = q(x)r1
packed as b00 | b01 << w | b10 << 2w | b11 << 3w with w = 3m.  The output
tensors (matrix multiplication) are tau(n) = n in b00 and b11.  The path map is
defined on blocks, Pi = (b01, b10, b00+b01+b10+b11); its kernel is tau(E).  On a
product it gives colours  0: p (x) r1,  1: q (x) r0,  2: (p+q) (x) (r0+r1).
So the colour values are l = (p, q, p+q) and rho = (r1, r0, r0+r1).
"""
import json
from pathlib import Path
from gf2 import Basis

POINTS = list(range(1, 8))
LINES = [frozenset(P for P in POINTS if bin(f & P).count("1") % 2 == 0) for f in range(1, 8)]


def ot(P, r, m):
    out = 0
    for i in range(3):
        if P >> i & 1:
            out ^= r << (i * m)
    return out


def slices(e, m):
    mask = (1 << m) - 1
    return [(e >> (i * m)) & mask for i in range(3)]


def prod(p, q, r0, r1, m):
    w = 3 * m
    return ot(p, r0, m) | ot(p, r1, m) << w | ot(q, r0, m) << (2 * w) | ot(q, r1, m) << (3 * w)


def Pi(t, m):
    w = 3 * m
    mk = (1 << w) - 1
    b00, b01, b10, b11 = [(t >> (k * w)) & mk for k in range(4)]
    return b01 | b10 << w | (b00 ^ b01 ^ b10 ^ b11) << (2 * w)


def tau(n, m):
    return n | n << (9 * m)


def colour(z, c, m):
    w = 3 * m
    return (z >> (c * w)) & ((1 << w) - 1)


def emb(e, c, m):
    return e << (c * 3 * m)


def values(p, q, r0, r1):
    return [(p, r1), (q, r0), (p ^ q, r0 ^ r1)]


def mapright(e, f, m):
    return sum(f(s) << (i * m) for i, s in enumerate(slices(e, m)))


def load_algorithm(path):
    d = json.loads(Path(path).read_text())
    m = d["m"]
    terms = []
    for pr in d["products"]:
        u = [[int(x) & 1 for x in row] for row in pr["u"]]      # 3 x 2
        v = [[int(x) & 1 for x in row] for row in pr["v"]]      # 2 x m
        p = sum(u[i][0] << i for i in range(3))
        q = sum(u[i][1] << i for i in range(3))
        r0 = sum(v[0][k] << k for k in range(m))
        r1 = sum(v[1][k] << k for k in range(m))
        terms.append((p, q, r0, r1))
    return m, terms


def load_txt65(path):
    lines = [l for l in Path(path).read_text().split("\n") if l.strip()]
    m = int(lines[0].split()[0])
    terms = []
    for line in lines[1:]:
        a, b, _ = line.split()
        p = sum(int(a[2 * i]) << i for i in range(3))
        q = sum(int(a[2 * i + 1]) << i for i in range(3))
        r0 = sum(int(b[k]) << k for k in range(m))
        r1 = sum(int(b[m + k]) << k for k in range(m))
        terms.append((p, q, r0, r1))
    return m, terms


def is_algorithm(m, terms):
    S = Basis(prod(*t, m) for t in terms)
    return all(S.contains(tau(ot(1 << i, 1 << k, m), m)) for i in range(3) for k in range(m))
