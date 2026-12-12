"""Außerhalb der Stufen, ungeprüft, kein Status.

Exact Brent check of a <3,2,m> certificate over Q (Fractions) or GF(4) (0,1,2=X,3=X+1, X^2=X+1).
Usage: python3 -I begleitchat-pruefung-q-gf4.py ZERT.json q|gf4
"""
import json, sys
from fractions import Fraction
f, ring = sys.argv[1], sys.argv[2]
d = json.load(open(f)); m = d['m']; P = d['products']
if ring == 'q':
    rd = Fraction; zero, one = Fraction(0), Fraction(1)
    add = lambda a, b: a + b; mul = lambda a, b: a * b
else:  # GF(4): 0,1,2=X,3=X+1, X^2=X+1; elements as 2-bit ints, add = xor
    def mul(a, b):
        r = 0
        for i in range(2):
            if b >> i & 1: r ^= a << i
        if r & 4: r ^= 0b111
        return r
    rd = int; zero, one = 0, 1; add = lambda a, b: a ^ b
T = [([[rd(x) for x in r] for r in p['u']], [[rd(x) for x in r] for r in p['v']], [[rd(x) for x in r] for r in p['w']]) for p in P]
bad = 0; types = {}
for i in range(3):
    for a in range(2):
        for b in range(2):
            for j in range(m):
                act = [(t[0][i][a], t[1][b][j], t[2]) for t in T if t[0][i][a] != zero and t[1][b][j] != zero]
                for h in range(3):
                    for k in range(m):
                        s = zero
                        for x, y, w in act:
                            if w[h][k] != zero: s = add(s, mul(mul(x, y), w[h][k]))
                        if s != (one if (a == b and i == h and j == k) else zero): bad += 1
print(f, ring, 'products', len(T), 'pairs', 6 * 2 * m, 'Brent equations', 36 * m * m, 'errors', bad)
