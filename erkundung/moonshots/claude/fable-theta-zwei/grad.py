"""Solutions of the generic alignment equations with binary coefficient maps.

A scheme is a list of products (p, q, x, y): p, q in F_2^3 (ints 0..7), x, y in F_2^m (bit masks).
H_d = tuples (alpha_0, ..., alpha_d) of binary maps X -> A with
    (p + z q) ^ sum_k z^k alpha_k (x + z y) = 0   for every product,
compared coefficient by coefficient in z.  A map is stored as an int with bit i*m + j.
"""
import json

from f2 import kernel


def load(path):
    with open(path) as fh:
        d = json.load(fh)
    m = d["m"]
    out = []
    for prod in d["products"]:
        A = [[int(v) & 1 for v in row] for row in prod["u"]]
        B = [[int(v) & 1 for v in row] for row in prod["v"]]
        p = sum(A[i][0] << i for i in range(3))
        q = sum(A[i][1] << i for i in range(3))
        x = sum(b << j for j, b in enumerate(B[1]))
        y = sum(b << j for j, b in enumerate(B[0]))
        out.append((p, q, x, y))
    return m, out


def form(m, off, rho):
    """The three linear forms 'coordinates of alpha(rho)' in the unknown bits of alpha."""
    out = []
    for i in range(3):
        f = 0
        j = 0
        t = rho
        while t:
            if t & 1:
                f |= 1 << (off + i * m + j)
            t >>= 1
            j += 1
        out.append(f)
    return out


def wedge(l, a):
    """l ^ a for l in F_2^3 and a a triple of linear forms; coordinates (12, 02, 01)."""
    l0, l1, l2 = l & 1, (l >> 1) & 1, (l >> 2) & 1
    return [(a[2] if l1 else 0) ^ (a[1] if l2 else 0),
            (a[2] if l0 else 0) ^ (a[0] if l2 else 0),
            (a[1] if l0 else 0) ^ (a[0] if l1 else 0)]


def H(m, prods, d):
    rows = []
    for p, q, x, y in prods:
        for j in range(d + 3):
            acc = [0, 0, 0]
            for l, k, rho in ((p, j, x), (p, j - 1, y), (q, j - 1, x), (q, j - 2, y)):
                if 0 <= k <= d and l and rho:
                    w = wedge(l, form(m, 3 * m * k, rho))
                    for i in range(3):
                        acc[i] ^= w[i]
            rows += [a for a in acc if a]
    return kernel(rows, 3 * m * (d + 1))


def degrees(m, prods, dmax=2):
    """Number of minimal generators of degree 0, 1, ..., dmax (second differences of dim H_d)."""
    h = [len(H(m, prods, d)) for d in range(dmax + 1)]
    ext = [0, 0] + h
    return [ext[d + 2] - 2 * ext[d + 1] + ext[d] for d in range(dmax + 1)], h
