# Linear algebra over F2 on Python integers (bit i = coordinate i).
def reduce_lead(basis, v):
    # basis: dict leading bit -> vector; reduces only while the leading bit is a pivot
    # (enough for rank and echelon computations, not a normal form)
    while v:
        h = v.bit_length() - 1
        b = basis.get(h)
        if b is None:
            return v
        v ^= b
    return 0
def add(basis, v):
    v = reduce_lead(basis, v)
    if v:
        basis[v.bit_length() - 1] = v
        return True
    return False
def rank(vs):
    b = {}
    return sum(1 for v in vs if add(b, v))
def span_basis(vs):
    b = {}
    for v in vs:
        add(b, v)
    return list(b.values())
def normal_form(basis, v):
    # canonical representative of v modulo span(basis): clears every pivot bit
    for h in sorted(basis, reverse=True):
        if v >> h & 1:
            v ^= basis[h]
    return v
def intersection(U, W, n):
    # basis of span(U) ∩ span(W) for vectors of n bits (Zassenhaus)
    b = {}
    for u in U:
        add(b, (u << n) | u)
    for w in W:
        add(b, w << n)
    return [v for h, v in b.items() if h < n]
