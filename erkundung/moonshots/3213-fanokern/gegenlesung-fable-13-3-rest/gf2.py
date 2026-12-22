"""Own GF(2) toolkit for the cross-reading (independent of fable-13-3-rest/).

Vectors are Python ints.  A Basis keeps an echelon form keyed by leading bit;
reduce() returns the unique representative with zeros at all pivot bits, which
is a linear projection onto a fixed complement.
"""


class Basis:
    def __init__(self, vecs=()):
        self.piv = {}
        for v in vecs:
            self.add(v)

    def reduce(self, v):
        for h in sorted(self.piv, reverse=True):
            if v >> h & 1:
                v ^= self.piv[h]
        return v

    def add(self, v):
        v = self.reduce(v)
        if v == 0:
            return False
        self.piv[v.bit_length() - 1] = v
        return True

    def contains(self, v):
        return self.reduce(v) == 0

    @property
    def dim(self):
        return len(self.piv)

    def vecs(self):
        return list(self.piv.values())


def rank(vecs):
    return Basis(vecs).dim


def kernel_combos(images):
    """Basis of {mask : XOR of images[k] over bits k of mask == 0}."""
    piv = {}
    out = []
    for k, v in enumerate(images):
        c = 1 << k
        while v:
            h = v.bit_length() - 1
            if h not in piv:
                piv[h] = (v, c)
                break
            v ^= piv[h][0]
            c ^= piv[h][1]
        if v == 0:
            out.append(c)
    return out


def intersect_dim(U, W):
    return U.dim + W.dim - rank(U.vecs() + W.vecs())
