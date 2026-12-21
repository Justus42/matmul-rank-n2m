"""Shared code for the review of the pair count (own implementation).

Conventions (checked against the Brent equations on load, so a wrong
reading of the files would fail loudly):
  term t = (l1, l2, b0, b1): l1 = A e1, l2 = A e2 as 3-bit ints (bit i = row i),
  b0, b1 = rows of B as m-bit ints.  Output C_t as 3m-bit int, bit i*m + l.
  Brent:  sum_t A[i][j] B[k][l] C_t = [j == k] e_{i,l}.
  Colours v1 = e1, v2 = e2, v3 = e1 + e2;  l_c = A v_c;  rho_c = B^T J v_c
  with J the swap, so rho_1 = b1, rho_2 = b0, rho_3 = b0 + b1.
  Path z(t) = (l_c (x) rho_c)_c in (F2^3 (x) F2^m)^3, packed channel c at
  bit offset c*3m, inside a channel bit i*m + k.
The test below checks that the output kernel {k : sum k_t C_t = 0} equals
{(psi(z(t)))_t : psi linear}, which is the description of K' used in the
reviewed text (via Opus' check of Satz I).
"""
import json
import random
from pathlib import Path

ROOT = Path(__file__).resolve().parents[4]

# ------------------------------------------------------------------ GF(2)


class Ech:
    """Echelon basis over GF(2) of int bit vectors, with combination tags."""

    def __init__(self):
        self.rows = {}

    def reduce(self, v, tag=0):
        while v:
            h = v.bit_length()
            r = self.rows.get(h)
            if r is None:
                return v, tag
            v ^= r[0]
            tag ^= r[1]
        return 0, tag

    def full_reduce(self, v):
        """Canonical representative modulo the span (linear in v)."""
        for h in sorted(self.rows, reverse=True):
            if v >> (h - 1) & 1:
                v ^= self.rows[h][0]
        return v

    def add(self, v, tag=0):
        v, tag = self.reduce(v, tag)
        if v:
            self.rows[v.bit_length()] = (v, tag)
            return True
        return False

    def __len__(self):
        return len(self.rows)

    def contains(self, v):
        return self.reduce(v)[0] == 0


def rank2(vecs):
    e = Ech()
    for v in vecs:
        e.add(v)
    return len(e)


def kernel2(vecs):
    """Basis (as ints over the index set) of {c : sum c_i vecs[i] = 0}."""
    e = Ech()
    ker = []
    for i, v in enumerate(vecs):
        r, tag = e.reduce(v, 1 << i)
        if r:
            e.rows[r.bit_length()] = (r, tag)
        else:
            ker.append(tag)
    return ker


def intersect2(A, B):
    """Basis of span(A) cap span(B) over GF(2)."""
    # x = sum a_i A_i = sum b_j B_j  <=>  (a, b) in kernel of [A | B]
    vecs = list(A) + list(B)
    out = Ech()
    for c in kernel2(vecs):
        x = 0
        for i in range(len(A)):
            if c >> i & 1:
                x ^= A[i]
        out.add(x)
    return [r[0] for r in out.rows.values()]


def basis2(vecs):
    e = Ech()
    for v in vecs:
        e.add(v)
    return [r[0] for r in e.rows.values()]


# ------------------------------------------------------- GF(2^16) arithmetic
MOD = 0x1100B          # x^16 + x^12 + x^3 + x + 1
Q = 1 << 16
EXP = [0] * (2 * Q)
LOG = [0] * Q
_x = 1
for _i in range(Q - 1):
    EXP[_i] = _x
    LOG[_x] = _i
    _x <<= 1
    if _x & Q:
        _x ^= MOD
assert _x == 1 and len(set(EXP[:Q - 1])) == Q - 1, "modulus not primitive"
for _i in range(Q - 1, 2 * Q):
    EXP[_i] = EXP[_i - (Q - 1)]


def gm(a, b):
    if a == 0 or b == 0:
        return 0
    return EXP[LOG[a] + LOG[b]]


def ginv(a):
    assert a
    return EXP[(Q - 1) - LOG[a]]


def grank(rows):
    """Rank of a list of rows (lists of GF(2^16) ints)."""
    rows = [list(r) for r in rows if any(r)]
    if not rows:
        return 0
    ncol = len(rows[0])
    rk = 0
    for col in range(ncol):
        piv = None
        for i in range(rk, len(rows)):
            if rows[i][col]:
                piv = i
                break
        if piv is None:
            continue
        rows[rk], rows[piv] = rows[piv], rows[rk]
        inv = ginv(rows[rk][col])
        pr = [gm(inv, x) for x in rows[rk]]
        rows[rk] = pr
        for i in range(len(rows)):
            if i != rk and rows[i][col]:
                f = rows[i][col]
                ri = rows[i]
                rows[i] = [ri[k] ^ gm(f, pr[k]) for k in range(ncol)]
        rk += 1
        if rk == len(rows):
            break
    return rk


def rnd(rng):
    return rng.randrange(1, Q)


# ------------------------------------------------------------- algorithms
def _bits(row):
    return sum((int(x) & 1) << i for i, x in enumerate(row))


def load_json(rel):
    d = json.loads((ROOT / rel).read_text())
    m = d["m"]
    terms, outs = [], []
    for p in d["products"]:
        u = [[int(x) & 1 for x in row] for row in p["u"]]
        l1 = sum(u[i][0] << i for i in range(3))
        l2 = sum(u[i][1] << i for i in range(3))
        b0, b1 = _bits(p["v"][0]), _bits(p["v"][1])
        C = 0
        for i, row in enumerate(p["w"]):
            C |= _bits(row) << (i * m)
        terms.append((l1, l2, b0, b1))
        outs.append(C)
    return m, terms, outs


def load_txt(rel):
    lines = [x for x in (ROOT / rel).read_text().split("\n") if x.strip()]
    m = int(lines[0].split()[0])
    terms, outs = [], []
    for line in lines[1:]:
        a, b, c = line.split()
        l1 = sum(int(a[2 * i]) << i for i in range(3))
        l2 = sum(int(a[2 * i + 1]) << i for i in range(3))
        b0 = sum(int(b[k]) << k for k in range(m))
        b1 = sum(int(b[m + k]) << k for k in range(m))
        C = sum(int(c[i * m + k]) << (i * m + k) for i in range(3) for k in range(m))
        terms.append((l1, l2, b0, b1))
        outs.append(C)
    return m, terms, outs


def brent(m, terms, outs):
    for i in range(3):
        for j in range(2):
            for k in range(2):
                for l in range(m):
                    acc = 0
                    for (l1, l2, b0, b1), C in zip(terms, outs):
                        if ((l1, l2)[j] >> i) & 1 and ((b0, b1)[k] >> l) & 1:
                            acc ^= C
                    if acc != ((1 << (i * m + l)) if j == k else 0):
                        return False
    return True


def tens(P, y, m):
    out = 0
    for i in range(3):
        if P >> i & 1:
            out |= y << (i * m)
    return out


def path(t, m):
    l1, l2, b0, b1 = t
    L = (l1, l2, l1 ^ l2)
    R = (b1, b0, b0 ^ b1)
    w = 3 * m
    return sum(tens(L[c], R[c], m) << (c * w) for c in range(3))


def ydata(t):
    """None for Omega (left rank two); else (P, kappa_index, null colour).

    kappa index 0: A = P (1,0)  (l2 = 0), 1: A = P (0,1) (l1 = 0), 2: A = P (1,1).
    null colour c with A v_c = 0: kappa (1,0) kills v2 -> c = 1, (0,1) kills v1 ->
    c = 0, (1,1) kills v3 -> c = 2.
    """
    l1, l2, _, _ = t
    if l1 and l2 and l1 != l2:
        return None
    if l2 == 0:
        return (l1, 0, 1)
    if l1 == 0:
        return (l2, 1, 0)
    return (l1, 2, 2)


def xvec(t, m):
    """x(t) in X^3 (3m bits, channel c at c*m) with z(t) = iota_P(x(t))."""
    l1, l2, b0, b1 = t
    L = (l1, l2, l1 ^ l2)
    R = (b1, b0, b0 ^ b1)
    return sum((R[c] if L[c] else 0) << (c * m) for c in range(3))


def iota(P, x, m):
    w = 3 * m
    mask = (1 << m) - 1
    return sum(tens(P, (x >> (c * m)) & mask, m) << (c * w) for c in range(3))


def product_vec(t, m):
    l1, l2, b0, b1 = t
    cols, rows = (l1, l2), (b0, b1)
    out = 0
    for i in range(3):
        for j in range(2):
            if cols[j] >> i & 1:
                for k in range(2):
                    out |= rows[k] << (((i * 2 + j) * 2 + k) * m)
    return out


def output_kernel(outs):
    return kernel2(outs)


def colspace_of_paths(Z, nbits):
    """Column space of the r x nbits matrix with rows Z (as r-bit ints)."""
    cols = []
    for b in range(nbits):
        c = 0
        for t, z in enumerate(Z):
            if z >> b & 1:
                c |= 1 << t
        cols.append(c)
    return basis2(cols)


ALGS = [
    ("HK m=5", "json", "verfahren/3x2x5-r25-hk71.json"),
    ("HK m=6", "json", "verfahren/3x2x6-r30-hk71.json"),
    ("HK m=7", "json", "verfahren/3x2x7-r35-hk71.json"),
    ("HK m=8", "json", "verfahren/3x2x8-r40-hk71.json"),
    ("65er m=13", "txt", "erkundung/moonshots/3213-fanokern/69-gegen-65-pruefer/in65.txt"),
    ("69er m=13", "json", "erkundung/moonshots/3213-fanokern/frobenius-pruefer/bin69.json"),
    ("79er m=16", "json", "erkundung/steigung-fuenf/pappus/3x2x16-r79-gf2.json"),
]


def load(kind, rel):
    return load_json(rel) if kind == "json" else load_txt(rel)


# ------------------------------------------------- rank one rebasing of R
LEFTS = [(l1, l2) for l1 in range(8) for l2 in range(8) if (l1, l2) != (0, 0)]


def rank_one_rebase(m, terms, outs, rng):
    """Another decomposition of the same tensor: a random basis of the span R
    of the products consisting of rank one elements A (x) B in R, with the
    outputs re-expressed.  Returns (terms', outs') or None."""
    r = len(terms)
    prods = [product_vec(t, m) for t in terms]
    Re = Ech()
    for i, p in enumerate(prods):
        assert Re.add(p, 1 << i), "products dependent"
    cand = []
    for l1, l2 in LEFTS:
        # {(b0, b1) : A (x) B in R}
        e = Ech()
        sols = []
        gens = [(1 << x, 0) for x in range(m)] + [(0, 1 << x) for x in range(m)]
        for j, (b0, b1) in enumerate(gens):
            v = Re.full_reduce(product_vec((l1, l2, b0, b1), m))
            v, tag = e.reduce(v, 1 << j)
            if v:
                e.rows[v.bit_length()] = (v, tag)
            else:
                sols.append(tag)
        for _ in range(4 * len(sols) + 4 if sols else 0):
            c = rng.getrandbits(len(sols)) if sols else 0
            if not c:
                continue
            tag = 0
            for i, s in enumerate(sols):
                if c >> i & 1:
                    tag ^= s
            b0 = b1 = 0
            for j in range(2 * m):
                if tag >> j & 1:
                    g = gens[j]
                    b0 ^= g[0]
                    b1 ^= g[1]
            cand.append((l1, l2, b0, b1))
    rng.shuffle(cand)
    new = []
    e = Ech()
    for t in cand:
        if e.add(product_vec(t, m)):
            new.append(t)
            if len(new) == r:
                break
    if len(new) < r:
        return None
    # express old products in the new basis: P_t = sum_s h_ts P'_s
    e = Ech()
    for s, t in enumerate(new):
        e.add(product_vec(t, m), 1 << s)
    newouts = [0] * r
    for t, p in enumerate(prods):
        v, tag = e.reduce(p)
        assert v == 0
        for s in range(r):
            if tag >> s & 1:
                newouts[s] ^= outs[t]
    assert brent(m, new, newouts)
    return new, newouts
