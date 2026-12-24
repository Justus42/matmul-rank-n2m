"""Linear algebra over GF(2) on Python integers (bit vectors), and loading of schemes.

A scheme file lists products with u (3 x 2), v (2 x m), w (3 x m).  For a place t we use
  l_c(t) = A_t v_c   (left value, a vector of F_2^3, coded 0..7),
  rho_c(t) = B_t^T J v_c   (right value, a vector of F_2^m),
for the three colours v_1 = e_1, v_2 = e_2, v_3 = e_1 + e_2 and J = [[0,1],[1,0]].
"""
import json
import os

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.normpath(os.path.join(HERE, "..", "..", "..", ".."))
SCHEME_DIRS = [os.path.join(ROOT, "erkundung", "steigung-fuenf", "pappus"), os.path.join(ROOT, "verfahren")]
BINARY = ["3x2x16-r79-gf2.json", "3x2x16-r79-gf2-codex.json", "3x2x17-r84-gf2.json", "3x2x18-r89-gf2.json"]
HK = ["3x2x5-r25-hk71.json", "3x2x6-r30-hk71.json", "3x2x7-r35-hk71.json", "3x2x8-r40-hk71.json"]
COLOURS = [(1, 0), (0, 1), (1, 1)]


def rank(rows):
    piv = {}
    for v in rows:
        while v:
            h = v.bit_length() - 1
            if h in piv:
                v ^= piv[h]
            else:
                piv[h] = v
                break
    return len(piv)


def reduced(rows):
    """Reduced echelon form as a dict pivot -> row."""
    piv = {}
    for v in rows:
        while v:
            h = v.bit_length() - 1
            if h in piv:
                v ^= piv[h]
            else:
                piv[h] = v
                break
    hs = sorted(piv)
    for h in hs:
        for h2 in hs:
            if h2 != h and (piv[h2] >> h) & 1:
                piv[h2] ^= piv[h]
    return piv


def nullspace(rows, ncols):
    """Basis of {x in F_2^ncols : <row, x> = 0 for all rows}."""
    piv = reduced(rows)
    out = []
    for f in range(ncols):
        if f in piv:
            continue
        x = 1 << f
        for h, row in piv.items():
            if (row >> f) & 1:
                x |= 1 << h
        out.append(x)
    return out


def parity(x):
    return bin(x).count("1") & 1


def load(name):
    path = next(p for p in (os.path.join(d, name) for d in SCHEME_DIRS) if os.path.exists(p))
    with open(path) as fh:
        d = json.load(fh)
    m = d["m"]
    conv = lambda M: [[int(x) & 1 for x in row] for row in M]
    A = [conv(p["u"]) for p in d["products"]]
    B = [conv(p["v"]) for p in d["products"]]
    C = [conv(p["w"]) for p in d["products"]]
    return m, A, B, C


def left_value(A, c):
    return sum((((A[i][0] & c[0]) ^ (A[i][1] & c[1])) << i) for i in range(3))


def right_value(B, c, m):
    return sum((((B[0][j] & c[1]) ^ (B[1][j] & c[0])) << j) for j in range(m))


def tensor(P, v, m):
    """P (x) v in F_2^3 (x) F_2^m as a bit vector of length 3m."""
    t = 0
    for i in range(3):
        if (P >> i) & 1:
            t |= v << (i * m)
    return t


def cross(a, b):
    x = [(a >> i) & 1 for i in range(3)]
    y = [(b >> i) & 1 for i in range(3)]
    c = [(x[1] & y[2]) ^ (x[2] & y[1]), (x[2] & y[0]) ^ (x[0] & y[2]), (x[0] & y[1]) ^ (x[1] & y[0])]
    return c[0] | c[1] << 1 | c[2] << 2


def places(name):
    """m, r, left values L[t][c], right values R[t][c], indices of rank-two places."""
    m, A, B, C = load(name)
    r = len(A)
    L = [[left_value(A[t], c) for c in COLOURS] for t in range(r)]
    R = [[right_value(B[t], c, m) for c in COLOURS] for t in range(r)]
    omega = [t for t in range(r) if all(L[t])]
    return m, r, L, R, omega


def brent_ok(name):
    m, A, B, C = load(name)
    r = len(A)
    for i in range(3):
        for a in range(2):
            for b in range(2):
                for j in range(m):
                    acc = [0, 0, 0]
                    for t in range(r):
                        if A[t][i][a] and B[t][b][j]:
                            for ii in range(3):
                                acc[ii] ^= sum(C[t][ii][jj] << jj for jj in range(m))
                    want = [((1 << j) if (a == b and ii == i) else 0) for ii in range(3)]
                    if acc != want:
                        return False
    return True
