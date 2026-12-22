"""Small binary linear algebra helpers (own code, no imports from other reports)."""
from itertools import product, combinations

def rank(vecs):
    """Rank over F2 of a list of ints (bit vectors)."""
    basis = []
    for v in vecs:
        for b in basis:
            v = min(v, v ^ b)
        if v:
            basis.append(v)
    return len(basis)

def span(vecs):
    s = {0}
    for v in vecs:
        s |= {x ^ v for x in s}
    return s

def tens(p, x, n):
    """p in F2^3 (int), x in F2^n (int) -> p (x) x as int with bit 3*j+i."""
    t = 0
    for j in range(n):
        if x >> j & 1:
            t |= p << (3 * j)
    return t

def subspaces(dim):
    """All subspaces of F2^dim, each as a frozenset of vectors."""
    seen = set()
    out = []
    vecs = list(range(1, 1 << dim))
    for k in range(dim + 1):
        for gens in combinations(vecs, k):
            s = frozenset(span(gens))
            if s not in seen:
                seen.add(s)
                out.append(s)
    return out

def dot(a, b):
    return bin(a & b).count("1") & 1
