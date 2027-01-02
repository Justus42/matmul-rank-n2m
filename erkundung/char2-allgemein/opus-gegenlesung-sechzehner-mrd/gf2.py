"""Minimal exact linear algebra over GF(2).

Vectors are Python ints used as bit sets: bit j is coordinate j.
Written for this review; no code taken from the reports under review.
"""


def reduce_basis(vectors):
    """Return an echelon basis (dict pivot -> vector) of the span."""
    piv = {}
    for v in vectors:
        while v:
            p = v.bit_length() - 1
            if p in piv:
                v ^= piv[p]
            else:
                piv[p] = v
                break
    return piv


def rank(vectors):
    return len(reduce_basis(vectors))


def basis(vectors):
    return list(reduce_basis(vectors).values())


def in_span(piv, v):
    while v:
        p = v.bit_length() - 1
        if p not in piv:
            return False
        v ^= piv[p]
    return True


def nullspace(rows, ncols):
    """Basis of {x in GF(2)^ncols : <row, x> = 0 for every row}."""
    # Gauss-Jordan on the rows.
    piv_rows = []  # list of (pivot column, row), fully reduced
    for r in rows:
        for pc, pr in piv_rows:
            if (r >> pc) & 1:
                r ^= pr
        if r == 0:
            continue
        pc = (r & -r).bit_length() - 1
        new = []
        for qc, qr in piv_rows:
            if (qr >> pc) & 1:
                qr ^= r
            new.append((qc, qr))
        new.append((pc, r))
        piv_rows = new
    pivots = {pc for pc, _ in piv_rows}
    out = []
    for f in range(ncols):
        if f in pivots:
            continue
        x = 1 << f
        for pc, pr in piv_rows:
            if (pr >> f) & 1:
                x |= 1 << pc
        out.append(x)
    return out


def dot(a, b):
    return bin(a & b).count("1") & 1


def transpose(rows, ncols):
    cols = [0] * ncols
    for i, r in enumerate(rows):
        j = 0
        while r:
            if r & 1:
                cols[j] |= 1 << i
            r >>= 1
            j += 1
    return cols


def intersect(A, B):
    """Intersection of span(A) and span(B) (lists of ints)."""
    A = basis(A)
    B = basis(B)
    if not A or not B:
        return []
    # find (x, y) with sum x_i A_i = sum y_j B_j
    gens = A + B
    n = len(gens)
    width = max(g.bit_length() for g in gens)
    rows = []
    for bit in range(width):
        row = 0
        for i, g in enumerate(gens):
            if (g >> bit) & 1:
                row |= 1 << i
        rows.append(row)
    ker = nullspace(rows, n)
    out = []
    for x in ker:
        v = 0
        for i in range(len(A)):
            if (x >> i) & 1:
                v ^= A[i]
        out.append(v)
    return basis(out)


def annihilator(vectors, dim):
    """Basis of the annihilator of span(vectors) in GF(2)^dim."""
    return nullspace(vectors, dim)


def coords(basis_list, v):
    """Coordinates of v in the given independent list (None if not in span)."""
    n = len(basis_list)
    width = max([b.bit_length() for b in basis_list] + [v.bit_length(), 1])
    rows = []
    for bit in range(width):
        row = 0
        for i, b in enumerate(basis_list):
            if (b >> bit) & 1:
                row |= 1 << i
        if (v >> bit) & 1:
            row |= 1 << n
        rows.append(row)
    # solve: find x with sum x_i b_i = v  <=> kernel vector of [B | v] with last coord 1
    ker = nullspace(rows, n + 1)
    for k in ker:
        if (k >> n) & 1:
            return k & ((1 << n) - 1)
    # combination of kernel vectors
    piv = reduce_basis(ker)
    for k in piv.values():
        if (k >> n) & 1:
            return k & ((1 << n) - 1)
    return None
