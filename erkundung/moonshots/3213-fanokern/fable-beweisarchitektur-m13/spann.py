"""Rank one tensors inside a product span, given by its path space V."""
from gf2 import rank, tensor, echelon
from kern import path, product

LEFTS = [(a, b) for a in range(8) for b in range(8) if (a, b) != (0, 0)]


def reduce_full(v, basis, heads):
    for h in heads:
        if v >> (h - 1) & 1:
            v ^= basis[h]
    return v


def right_spaces(m, vbasis):
    """For every left matrix A: basis of {B : z(A,B) in V} as pairs of rows."""
    w = 3 * m
    basis = echelon(vbasis)
    heads = sorted(basis, reverse=True)
    out = {}
    for cols in LEFTS:
        # images of the 2m unit right matrices modulo V
        gens, labels = [], []
        for i in range(2):
            for k in range(m):
                rows = [0, 0]
                rows[i] = 1 << k
                z = path(cols, rows, m)
                full = z[0] | z[1] << w | z[2] << (2 * w)
                gens.append(reduce_full(full, basis, heads))
                labels.append((i, k))
        # kernel of B -> z(A,B) mod V
        ech, sols = {}, []
        for idx, v in enumerate(gens):
            comb = 1 << idx
            while v:
                h = v.bit_length()
                if h not in ech:
                    ech[h] = (v, comb)
                    break
                v ^= ech[h][0]
                comb ^= ech[h][1]
            if not v:
                rows = [0, 0]
                for j, (i, k) in enumerate(labels):
                    if comb >> j & 1:
                        rows[i] |= 1 << k
                sols.append(rows)
        if sols:
            out[cols] = sols
    return out


def span_data(m, vbasis):
    """(rank of all rank one products with path in V, number of Y / Omega generators)."""
    spaces = right_spaces(m, vbasis)
    prods, ny, nom = [], 0, 0
    for cols, sols in spaces.items():
        is_om = cols[0] and cols[1] and cols[0] != cols[1]
        for rows in sols:
            prods.append(product(list(cols), rows, m))
            if is_om:
                nom += 1
            else:
                ny += 1
    return rank(prods), ny, nom, spaces
