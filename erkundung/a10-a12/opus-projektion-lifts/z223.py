#!/usr/bin/env python3
"""Own check of the <2,2,3> projection used in E11 section 5 and transferred
to C12 (11,21), u = 1, l0 = 1 (Hebel section 3).  Written independently of the
appendix script of chatgpt-e11-f2-letzter-datensatz.md.

Model.  Inner variable v = (v0, v1).  A product restricted to the two outer
coordinates X, Y and the three data forms J, K, I is a pair of left linear
forms x(v), y(v) and three right linear forms J(v), K(v), I(v).  Linear forms
are 2-bit masks (coefficients of v0, v1).  Its tensor is left (x) right in
F2^(2x2) (x) F2^(2x3).  The <2,2,3> targets are sum_i e(o,i) (x) e(i,d) for the
six pairs (o, d).  Polynomial products are taken as polynomials (generic v).
The right forms are the right data at the swapped inner direction J2 v
(E11 section 5), so the coefficient of v_i in J(v) is the right factor at
inner index 1 - i.  With SWAP = False the script tests the unswapped pairing
as a control (a different, stronger statement).

Inactive: x J = y K = (x+y) I = 0 as polynomials.
Active for a fixed triple (F1, F2, F3) of nonzero quadratic polynomials:
x J = F1, y K = F2, (x+y) I = F3.
The claim: for no triple do inactive and active products span the targets.
"""
from itertools import product

def pmul(l, m):                       # (l0 v0 + l1 v1)(m0 v0 + m1 v1)
    l0, l1, m0, m1 = l & 1, l >> 1 & 1, m & 1, m >> 1 & 1
    return (l0 & m0) | ((l0 & m1) ^ (l1 & m0)) << 1 | (l1 & m1) << 2

def tensor(x, y, J, K, I):
    left = [[x >> i & 1 for i in range(2)], [y >> i & 1 for i in range(2)]]
    right = [[f >> i & 1 for f in (J, K, I)] for i in range(2)]   # right[i][d]
    v = 0
    for o, i, i2, d in product(range(2), range(2), range(2), range(3)):
        if left[o][i] and right[i2][d]:
            v |= 1 << (((o * 2 + i) * 6) + i2 * 3 + d)
    return v

def rank(vs):
    piv = {}
    for v in vs:
        while v:
            b = v.bit_length() - 1
            if b not in piv:
                piv[b] = v
                break
            v ^= piv[b]
    return len(piv)

import sys
SWAP = "noswap" not in sys.argv
targets = []
for o, d in product(range(2), range(3)):
    t = 0
    for i in range(2):
        i2 = 1 - i if SWAP else i
        t |= 1 << (((o * 2 + i) * 6) + i2 * 3 + d)
    targets.append(t)
print("pairing", "J2-swapped" if SWAP else "unswapped (control)")

allp = list(product(range(4), repeat=5))
inactive = [tensor(*p) for p in allp
            if pmul(p[0], p[2]) == 0 and pmul(p[1], p[3]) == 0 and pmul(p[0] ^ p[1], p[4]) == 0]
ri = rank(inactive)
print("inactive span", ri, "with targets", rank(inactive + targets))

split = sorted({pmul(a, b) for a in range(1, 4) for b in range(1, 4)})
print("split nonzero quadratics", split, "of 7 nonzero")
worst = 0
stats = {}
for F in product(range(1, 8), repeat=3):
    act = [p for p in allp if (pmul(p[0], p[2]), pmul(p[1], p[3]), pmul(p[0] ^ p[1], p[4])) == F]
    rows = inactive + [tensor(*p) for p in act]
    r = rank(rows)
    gap = rank(rows + targets) - r
    key = (len(act), r - ri, gap)
    stats[key] = stats.get(key, 0) + 1
    assert gap > 0, F
    worst = max(worst, len(act))
print("triples 343 (all nonzero quadratics), (active types, extra rank, missing targets): count")
for k in sorted(stats):
    print(" ", k, stats[k])
print("max active types", worst, "; no triple spans the targets")
