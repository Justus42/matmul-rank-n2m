"""Cross-check: the 328 F4 masks with dim V_sat = 8 of chatgpt-14-8-d-vier.

For every mask of register/f4-high.txt with saturation increment 3:
  * B_p = p (x) D_p in A (x) F4^5 (bit 2*(3h+i): label h, outer i), from the
    stored rows (which include the equation p . l_(1..3) = 0);
  * T0 = annihilator of sum_p B_p, an F4 pencil containing R = (X0, X1, X2, 0, 0);
  * column space of (R, psi) in F4^6; every g in GL2(F4) on the pencil basis
    for which g.M has a reduced echelon basis with entries in F2 gives a binary
    pencil; its class under GL3 x GL2 is looked up in the two classes of normal.py.
Prints how many masks reach which classes.
Usage: dvcheck.py path/to/f4-high.txt [-fault=all]  (all: use every mask, not only d=3)
"""
import itertools
import os
import runpy
import sys
from collections import Counter

N = runpy.run_path(os.path.join(os.path.dirname(os.path.abspath(__file__)), "normal.py"), run_name="lib")
FAULT = next((a[7:] for a in sys.argv[2:] if a.startswith("-fault=")), "")
MUL = [[0, 0, 0, 0], [0, 1, 2, 3], [0, 2, 3, 1], [0, 3, 1, 2]]
INV = [0, 1, 3, 2]
CLASSES = {"I": N["orbit"]((1, 2, 32)), "II": N["orbit"]((1, 2, 4, 8))}


def f4rref(rows, n):
    rows = [list(r) for r in rows]
    rk, piv = 0, []
    for c in range(n):
        p = next((i for i in range(rk, len(rows)) if rows[i][c]), None)
        if p is None:
            continue
        rows[rk], rows[p] = rows[p], rows[rk]
        iv = INV[rows[rk][c]]
        rows[rk] = [MUL[iv][x] for x in rows[rk]]
        for i in range(len(rows)):
            if i != rk and rows[i][c]:
                f = rows[i][c]
                rows[i] = [x ^ MUL[f][y] for x, y in zip(rows[i], rows[rk])]
        piv.append(c)
        rk += 1
    return rows[:rk], piv


def f4null(rows, n):
    R, piv = f4rref(rows, n)
    out = []
    for c in range(n):
        if c in piv:
            continue
        v = [0] * n
        v[c] = 1
        for r, pc in zip(R, piv):
            v[pc] = r[c]
        out.append(v)
    return out


def unpack(x, n):
    return [(x >> (2 * i)) & 3 for i in range(n)]


res, total = Counter(), 0
for ln in open(sys.argv[1]):
    f = ln.split()
    v = list(map(int, f[:7]))
    d = int(f[8])
    if d != 3 and FAULT != "all":
        continue
    if d < 2:
        continue
    total += 1
    Xs = []
    for p in range(1, 8):
        rows = [unpack((v[p - 1] >> (10 * j)) & 1023, 5) for j in range(5) if (v[p - 1] >> (10 * j)) & 1023]
        for l in f4null(rows, 5):
            Xs.append([l[h] if p >> i & 1 else 0 for h in range(5) for i in range(3)])
    T0 = f4null(Xs, 15)
    if len(T0) != 2:
        res["annihilator dim %d" % len(T0)] += 1
        continue
    R = [1 if (h < 3 and i == h) else 0 for h in range(5) for i in range(3)]
    assert len(f4rref([R] + T0, 15)[0]) == 2  # R lies in T0
    psi = next(t for t in T0 if len(f4rref([R, t], 15)[0]) == 2)
    cols = [[R[3 * h + i] for i in range(3)] + [psi[3 * h + i] for i in range(3)] for h in range(5)]
    found = set()
    for a, b, c, dd in itertools.product(range(4), repeat=4):
        if MUL[a][dd] ^ MUL[b][c] == 0:
            continue
        g = [[MUL[a][x[i]] ^ MUL[b][x[3 + i]] for i in range(3)] + [MUL[c][x[i]] ^ MUL[dd][x[3 + i]] for i in range(3)]
             for x in cols]
        Rr, _ = f4rref(g, 6)
        if all(x in (0, 1) for r in Rr for x in r):
            M = N["rref"]([sum(x << i for i, x in enumerate(r)) for r in Rr])
            name = next((k for k, o in CLASSES.items() if M in o), "none")
            found.add(name)
    res[" ".join(sorted(found))] += 1
print("masks", total)
for k, n in sorted(res.items()):
    print("class", k, n)
