"""Linear algebra over GF(2) and GF(2^16), and loading of binary schemes.

The GF(2) part and the scheme loader follow erkundung/moonshots/claude/fable-sechzehner-satz/gf2.py
(same repository, same conventions).  A scheme file lists products with u (3 x 2), v (2 x m), w (3 x m).
For a place t:
  l_c(t)   = A_t v_c          (left value, a vector of F_2^3, coded 0..7),
  rho_c(t) = B_t^T J v_c      (right value, a vector of F_2^m, coded as an int),
for the colours v_1 = e_1, v_2 = e_2, v_3 = e_1 + e_2 and J = [[0,1],[1,0]].
A tensor P (x) y in E = F_2^3 (x) F_2^m is coded as the bit vector with block i equal to y if P_i = 1.
"""
import json
import os

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.normpath(os.path.join(HERE, "..", "..", "..", ".."))
SCHEME_DIRS = [os.path.join(ROOT, "erkundung", "steigung-fuenf", "pappus"), os.path.join(ROOT, "verfahren")]
BINARY = ["3x2x16-r79-gf2.json", "3x2x16-r79-gf2-codex.json", "3x2x17-r84-gf2.json", "3x2x18-r89-gf2.json"]
HK = ["3x2x5-r25-hk71.json", "3x2x6-r30-hk71.json", "3x2x7-r35-hk71.json", "3x2x8-r40-hk71.json"]
COLOURS = [(1, 0), (0, 1), (1, 1)]
POINTS = list(range(1, 8))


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


def echelon(rows):
    """Pivot dictionary (highest bit -> row) of the span of rows."""
    piv = {}
    for v in rows:
        while v:
            h = v.bit_length() - 1
            if h in piv:
                v ^= piv[h]
            else:
                piv[h] = v
                break
    return piv


def reduce(v, piv):
    while v:
        h = v.bit_length() - 1
        if h in piv:
            v ^= piv[h]
        else:
            return v
    return 0


def in_span(v, piv):
    return reduce(v, piv) == 0


def parity(x):
    return bin(x).count("1") & 1


def tensor(P, y, m):
    t = 0
    for i in range(3):
        if (P >> i) & 1:
            t |= y << (i * m)
    return t


def load(name):
    path = next(p for p in (os.path.join(d, name) for d in SCHEME_DIRS) if os.path.exists(p))
    with open(path) as fh:
        d = json.load(fh)
    m = d["m"]
    conv = lambda M: [[int(x) & 1 for x in row] for row in M]
    prods = [(conv(p["u"]), conv(p["v"]), conv(p["w"])) for p in d["products"]]
    return m, prods


def left_value(A, c):
    return sum((((A[i][0] & c[0]) ^ (A[i][1] & c[1])) << i) for i in range(3))


def right_value(B, c, m):
    return sum((((B[0][j] & c[1]) ^ (B[1][j] & c[0])) << j) for j in range(m))


def product_vector(A, B, m):
    """A (x) B in F_2^{3x2} (x) F_2^{2xm} as a bit vector of length 6 * 2m."""
    v = 0
    for i in range(3):
        for a in range(2):
            if A[i][a]:
                for b in range(2):
                    for j in range(m):
                        if B[b][j]:
                            v |= 1 << (((i * 2 + a) * 2 + b) * m + j)
    return v


def brent_ok(m, prods):
    for i in range(3):
        for a in range(2):
            for b in range(2):
                for j in range(m):
                    acc = [0, 0, 0]
                    for (A, B, C) in prods:
                        if A[i][a] and B[b][j]:
                            for ii in range(3):
                                acc[ii] ^= sum(C[ii][jj] << jj for jj in range(m))
                    want = [((1 << j) if (a == b and ii == i) else 0) for ii in range(3)]
                    if acc != want:
                        return False
    return True


# ---------- GF(2^16) with modulus x^16 + x^12 + x^3 + x + 1 ----------
MOD16 = (1 << 16) | (1 << 12) | (1 << 3) | (1 << 1) | 1


def _tables():
    exp = [0] * (2 * 65535)
    log = [0] * 65536
    x = 1
    for i in range(65535):
        exp[i] = x
        log[x] = i
        x <<= 1
        if x >> 16:
            x ^= MOD16
    for i in range(65535, 2 * 65535):
        exp[i] = exp[i - 65535]
    return exp, log


EXP, LOG = _tables()


def gmul(a, b):
    if a == 0 or b == 0:
        return 0
    return EXP[LOG[a] + LOG[b]]


def ginv(a):
    return EXP[65535 - LOG[a]]


def grank(rows):
    """Rank over GF(2^16) of a list of equally long lists."""
    rows = [list(r) for r in rows]
    rk = 0
    ncol = len(rows[0]) if rows else 0
    for col in range(ncol):
        p = next((i for i in range(rk, len(rows)) if rows[i][col]), None)
        if p is None:
            continue
        rows[rk], rows[p] = rows[p], rows[rk]
        inv = ginv(rows[rk][col])
        piv = [gmul(inv, x) for x in rows[rk]]
        rows[rk] = piv
        for i in range(len(rows)):
            if i != rk and rows[i][col]:
                f = rows[i][col]
                rows[i] = [x ^ gmul(f, y) for x, y in zip(rows[i], piv)]
        rk += 1
    return rk
