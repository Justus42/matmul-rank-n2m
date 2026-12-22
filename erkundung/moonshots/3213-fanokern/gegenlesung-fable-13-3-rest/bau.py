"""Builders for product spans that the report under review did not use."""
import random
from pathlib import Path
from tensor import load_algorithm, load_txt65

ROOT = Path(__file__).resolve().parents[4]
ALGS = {
    "HK5": ROOT / "verfahren/3x2x5-r25-hk71.json",
    "HK6": ROOT / "verfahren/3x2x6-r30-hk71.json",
    "HK7": ROOT / "verfahren/3x2x7-r35-hk71.json",
    "HK8": ROOT / "verfahren/3x2x8-r40-hk71.json",
}


def load(name):
    return load_algorithm(ALGS[name])


def load65():
    return load_txt65(ROOT / "erkundung/moonshots/3213-fanokern/69-gegen-65-pruefer/in65.txt")


def apply_mat(M, v, n):
    """M: list of n column images (ints); v: n-bit int."""
    out = 0
    for k in range(n):
        if v >> k & 1:
            out ^= M[k]
    return out


def random_gl(n, rng):
    while True:
        cols = [rng.randrange(1, 1 << n) for _ in range(n)]
        from gf2 import rank
        if rank(cols) == n:
            return cols


def colour_perm(t, kind):
    p, q, r0, r1 = t
    if kind == 0:
        return t
    if kind == 1:                       # swap colours 0 and 1
        return (q, p, r1, r0)
    if kind == 2:                       # colours cycle: new (0,1,2) = old (1,2,0)
        return (q, p ^ q, r0 ^ r1, r0)
    return colour_perm(colour_perm(t, 1), kind - 2)   # kinds 3, 4: compositions


def transform(terms, m, rng, perm=None):
    g = random_gl(3, rng)
    perm = rng.randrange(5) if perm is None else perm
    out = []
    for t in terms:
        p, q, r0, r1 = colour_perm(t, perm)
        out.append((apply_mat(g, p, 3), apply_mat(g, q, 3), r0, r1))
    return out


def direct_sum(parts, rng, mix=True):
    """parts: list of (m_i, terms_i).  Each summand gets its own colour permutation
    and its own GL(A); afterwards one random GL(X) on the whole right side."""
    m = sum(mi for mi, _ in parts)
    terms, off = [], 0
    for mi, ti in parts:
        for p, q, r0, r1 in transform(ti, mi, rng):
            terms.append((p, q, r0 << off, r1 << off))
        off += mi
    if mix:
        h = random_gl(m, rng)
        terms = [(p, q, apply_mat(h, r0, m), apply_mat(h, r1, m)) for p, q, r0, r1 in terms]
    return m, terms


def random_product(m, rng, omega=None):
    while True:
        p, q = rng.randrange(8), rng.randrange(8)
        if (p, q) == (0, 0):
            continue
        is_om = p and q and p != q
        if omega is not None and bool(is_om) != omega:
            continue
        return (p, q, rng.randrange(1 << m), rng.randrange(1 << m))


def coloured_trivial(m, rng, extra):
    """Pairs for every basis tensor e_i (x) f_k, each in a random colour, then GL(A),
    GL(X) and some random extra rank-one products."""
    terms = []
    for i in range(3):
        for k in range(m):
            P, r = 1 << i, 1 << k
            c = rng.randrange(3)
            if c == 0:
                terms += [(P, 0, r, r), (P, P, 0, r)]
            elif c == 1:
                terms += [(0, P, r, r), (P, P, r, 0)]
            else:
                terms += [(P, 0, r, 0), (0, P, 0, r)]
    g, h = random_gl(3, rng), random_gl(m, rng)
    terms = [(apply_mat(g, p, 3), apply_mat(g, q, 3), apply_mat(h, r0, m), apply_mat(h, r1, m))
             for p, q, r0, r1 in terms]
    terms += [random_product(m, rng) for _ in range(extra)]
    return m, terms
