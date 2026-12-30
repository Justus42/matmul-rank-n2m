"""Small GF(2) linear algebra on Python ints (bit vectors)."""


def reduce_vec(basis, v):
    """Reduce v by an echelon basis {pivot: vector} (pivot = top bit)."""
    for p in sorted(basis, reverse=True):
        if v >> p & 1:
            v ^= basis[p]
    return v


def add(basis, v):
    """Insert v into the echelon basis; return True if it was new."""
    v = reduce_vec(basis, v)
    if not v:
        return False
    basis[v.bit_length() - 1] = v
    return True


def span(vecs):
    b = {}
    for v in vecs:
        add(b, v)
    return b


def rank(vecs):
    return len(span(vecs))
