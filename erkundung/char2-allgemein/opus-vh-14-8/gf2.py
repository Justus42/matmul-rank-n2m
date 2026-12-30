"""Exact linear algebra over F_2 with vectors stored as Python ints (bit masks).

Written for opus-vh-14-8; no code taken from other folders.
"""


def reduce_vec(v, piv):
    """Canonical residue of v modulo the span given by a pivot dict
    {leading_bit: row}; all pivot bits of the result are zero (linear in v)."""
    for hb in sorted(piv, reverse=True):
        if v >> hb & 1:
            v ^= piv[hb]
    return v


def echelon(vectors):
    """Return a pivot dict for the span of the given vectors."""
    piv = {}
    for v in vectors:
        v = reduce_vec(v, piv)
        if v:
            piv[v.bit_length() - 1] = v
    return piv


def rank(vectors):
    return len(echelon(vectors))


def basis(vectors):
    return list(echelon(vectors).values())


def in_span(v, piv):
    return reduce_vec(v, piv) == 0


def nullspace(rows, n):
    """Basis of {x in F_2^n : <row, x> = 0 for every row}."""
    # reduced row echelon form with pivot columns
    rr = []
    pivcols = []
    for r in rows:
        for pc, pr in zip(pivcols, rr):
            if r >> pc & 1:
                r ^= pr
        if r:
            pc = r.bit_length() - 1
            # eliminate this column from previous rows
            for i in range(len(rr)):
                if rr[i] >> pc & 1:
                    rr[i] ^= r
            rr.append(r)
            pivcols.append(pc)
    free = [c for c in range(n) if c not in set(pivcols)]
    out = []
    for f in free:
        x = 1 << f
        for pc, pr in zip(pivcols, rr):
            if pr >> f & 1:
                x |= 1 << pc
        out.append(x)
    return out


def parity(x):
    return bin(x).count("1") & 1


def dot(a, b):
    return parity(a & b)


def subspaces(n, maxdim=None):
    """All subspaces of F_2^n, each as the tuple of its reduced echelon rows."""
    from itertools import combinations, product
    if maxdim is None:
        maxdim = n
    res = []
    for k in range(maxdim + 1):
        for pivs in combinations(range(n), k):
            ps = set(pivs)
            frees = [[c for c in range(p) if c not in ps] for p in pivs]
            for choice in product(*[range(1 << len(f)) for f in frees]):
                rows = []
                for p, f, ch in zip(pivs, frees, choice):
                    v = 1 << p
                    for i, c in enumerate(f):
                        if ch >> i & 1:
                            v |= 1 << c
                    rows.append(v)
                res.append(tuple(rows))
    return res
