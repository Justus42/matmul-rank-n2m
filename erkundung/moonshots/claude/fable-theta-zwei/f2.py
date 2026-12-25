"""Linear algebra over F_2 with Python integers as bit vectors."""


def echelon(vectors):
    """Returns a dict pivot -> reduced vector spanning the same space."""
    piv = {}
    for r in vectors:
        while r:
            h = r.bit_length() - 1
            if h in piv:
                r ^= piv[h]
            else:
                piv[h] = r
                break
    return piv


def rank(vectors):
    return len(echelon(vectors))


def reduce(piv, r):
    while r:
        h = r.bit_length() - 1
        if h not in piv:
            return r
        r ^= piv[h]
    return 0


def kernel(rows, n):
    """Basis of {v in F_2^n : <row, v> = 0 for all rows}."""
    piv = echelon(rows)
    keys = sorted(piv)
    for h in keys:
        for h2 in keys:
            if h2 > h and (piv[h2] >> h) & 1:
                piv[h2] ^= piv[h]
    out = []
    for f in range(n):
        if f in piv:
            continue
        v = 1 << f
        for h in keys:
            if (piv[h] >> f) & 1:
                v |= 1 << h
        out.append(v)
    return out


def parity(v):
    return bin(v).count("1") & 1


def span_set(vectors):
    s = {0}
    for v in vectors:
        s |= {x ^ v for x in s}
    return s
