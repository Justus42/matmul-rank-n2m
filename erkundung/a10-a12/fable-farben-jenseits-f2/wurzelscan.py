#!/usr/bin/env python3
"""Root profiles of the known decompositions of <3,2,m> in the repository.

For every file (format: products with u = alpha (3x2), v = beta (2xm), w) the rank-one alpha
matrices alpha = P v^T are sorted by the class [v] in P^1 (the root class).  Printed: m, length,
number of rank-two alphas (Omega) and the class sizes.  Handled rings: Q, Z, GF(p), and
GF(4), GF(8), GF(32), GF(9) in the encodings of the files.  Files over rational function
fields are listed as skipped.
Usage: python3 wurzelscan.py DIR_OR_FILE ...
"""
import glob, json, os, re, sys
from fractions import Fraction

class GF2k:
    def __init__(self, k, mod):
        self.k, self.mod = k, mod
    def conv(self, s):
        return int(s)
    def mul(self, a, b):
        z = 0
        while b:
            if b & 1:
                z ^= a
            b >>= 1
            a <<= 1
            if a >> self.k:
                a ^= self.mod
        return z
    def sub(self, a, b):
        return a ^ b
    def inv(self, a):
        return next(x for x in range(1, 1 << self.k) if self.mul(a, x) == 1)

class GF9:
    def conv(self, s):
        return int(s)
    def mul(self, x, y):
        a, b, c, d = x % 3, x // 3, y % 3, y // 3
        return (a * c - b * d) % 3 + 3 * ((a * d + b * c) % 3)   # X^2 = -1
    def sub(self, x, y):
        return (x % 3 - y % 3) % 3 + 3 * ((x // 3 - y // 3) % 3)
    def inv(self, a):
        return next(x for x in range(1, 9) if self.mul(a, x) == 1)

class GFp:
    def __init__(self, p):
        self.p = p
    def conv(self, s):
        return int(s) % self.p
    def mul(self, a, b):
        return a * b % self.p
    def sub(self, a, b):
        return (a - b) % self.p
    def inv(self, a):
        return pow(a, -1, self.p)

class Rat:
    def conv(self, s):
        return Fraction(str(s))
    def mul(self, a, b):
        return a * b
    def sub(self, a, b):
        return a - b
    def inv(self, a):
        return 1 / a

def field(ring):
    if ring in ("Q", "Z"):
        return Rat()
    mm = re.fullmatch(r"GF\((\d+)\)", ring)
    if mm:
        return GFp(int(mm.group(1)))
    if ring.startswith("GF(4)"):
        return GF2k(2, 0b111)
    if ring.startswith("GF(8)"):
        return GF2k(3, 0b1011)
    if ring.startswith("GF(32)"):
        return GF2k(5, 0b100101)
    if ring.startswith("GF(9)"):
        return GF9()
    return None

def scan(fn):
    try:
        d = json.load(open(fn))
    except Exception:
        return None
    if not isinstance(d, dict) or "products" not in d or d.get("n") != 3 or d.get("k") != 2:
        return None
    ring = d.get("ring", "Q")
    F = field(ring)
    if F is None:
        return (os.path.basename(fn), ring.split(",")[0], d["m"], len(d["products"]), None, None)
    roots, om = {}, 0
    for t in d["products"]:
        u = [[F.conv(x) for x in r] for r in t["u"]]
        minors = [F.sub(F.mul(u[i][0], u[j][1]), F.mul(u[i][1], u[j][0]))
                  for i in range(3) for j in range(i + 1, 3)]
        if any(minors):
            om += 1
            continue
        row = next(r for r in u if any(r))
        k = 0 if row[0] else 1
        iv = F.inv(row[k])
        key = tuple(F.mul(x, iv) for x in row)
        roots[key] = roots.get(key, 0) + 1
    return (os.path.basename(fn), ring.split(",")[0], d["m"], len(d["products"]), om,
            sorted(roots.values(), reverse=True))

if __name__ == "__main__":
    files = []
    for a in sys.argv[1:]:
        files += sorted(glob.glob(os.path.join(a, "*.json"))) if os.path.isdir(a) else [a]
    hist = {}
    for fn in files:
        r = scan(fn)
        if r is None:
            continue
        name, ring, m, length, om, cl = r
        if cl is None:
            print("%-36s %-18s m %3d r %3d  skipped (ring not handled)" % (name, ring, m, length))
            continue
        print("%-36s %-18s m %3d r %3d = 5m%+d  Omega %3d  classes %s" %
              (name, ring, m, length, length - 5 * m, om, cl))
        hist[(length - 5 * m, len(cl))] = hist.get((length - 5 * m, len(cl)), 0) + 1
    print("summary (r - 5m, number of root classes): files", dict(sorted(hist.items())))
