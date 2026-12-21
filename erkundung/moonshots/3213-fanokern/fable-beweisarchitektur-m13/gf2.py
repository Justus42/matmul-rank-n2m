"""Small GF(2) linear algebra on Python integers (bit vectors)."""


def rank(rows):
    basis = {}
    for v in rows:
        while v:
            h = v.bit_length()
            if h not in basis:
                basis[h] = v
                break
            v ^= basis[h]
    return len(basis)


def reduce(v, basis):
    while v:
        h = v.bit_length()
        if h not in basis:
            return v
        v ^= basis[h]
    return 0


def echelon(rows):
    basis = {}
    for v in rows:
        v = reduce(v, basis)
        if v:
            basis[v.bit_length()] = v
    return basis


def tensor(a, b, width):
    """a (x) b, where b has `width` bits."""
    out = 0
    i = 0
    while a >> i:
        if a >> i & 1:
            out |= b << (i * width)
        i += 1
    return out
