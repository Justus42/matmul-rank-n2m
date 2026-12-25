"""GF(2) linear algebra on Python ints (bit vectors).  Standard library only."""


class Basis:
    """Incrementally reduced basis keyed by leading bit."""

    def __init__(self, vecs=()):
        self.piv = {}
        for v in vecs:
            self.add(v)

    def reduce(self, v):
        """canonical representative of v modulo the span: all pivot bits cleared (linear)"""
        for hb in sorted(self.piv, reverse=True):
            if v >> hb & 1:
                v ^= self.piv[hb]
        return v

    def add(self, v):
        while v:
            hb = v.bit_length() - 1
            b = self.piv.get(hb)
            if b is None:
                self.piv[hb] = v
                return True
            v ^= b
        return False

    def __len__(self):
        return len(self.piv)

    def contains(self, v):
        return self.reduce(v) == 0


def rank(vecs):
    return len(Basis(vecs))


def kernel(images, n):
    """images[k] = image of basis vector e_k (k < n) under a linear map (as ints).
    Returns a basis of the kernel as ints over n bits."""
    piv = {}  # leading bit of reduced image -> (image, combination)
    ker = []
    for k in range(n):
        v, comb = images[k], 1 << k
        while v:
            hb = v.bit_length() - 1
            if hb in piv:
                pv, pc = piv[hb]
                v ^= pv
                comb ^= pc
            else:
                piv[hb] = (v, comb)
                break
        if not v:
            ker.append(comb)
    return ker


def span_set(gens):
    s = {0}
    for g in gens:
        if g not in s:
            s |= {x ^ g for x in s}
    return s
