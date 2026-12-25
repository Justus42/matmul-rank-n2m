"""Linear algebra over F2 with Python ints as bit vectors."""


def parity(v):
    return bin(v).count("1") & 1


class Echelon:
    """Incremental row echelon form keyed by the highest bit."""

    def __init__(self, vecs=()):
        self.piv = {}
        for v in vecs:
            self.add(v)

    def reduce(self, v):
        piv = self.piv
        while v:
            h = v.bit_length() - 1
            w = piv.get(h)
            if w is None:
                return v
            v ^= w
        return 0

    def add(self, v):
        v = self.reduce(v)
        if v:
            self.piv[v.bit_length() - 1] = v
            return True
        return False

    def __len__(self):
        return len(self.piv)

    def copy(self):
        e = Echelon()
        e.piv = dict(self.piv)
        return e


def rank(vecs):
    return len(Echelon(vecs))


def kernel(rows, n):
    """Basis of {x in F2^n : parity(r & x) = 0 for all rows r}."""
    piv = {}
    for r in rows:
        for h, w in piv.items():
            if (r >> h) & 1:
                r ^= w
        if r:
            h = r.bit_length() - 1
            for k in list(piv):
                if (piv[k] >> h) & 1:
                    piv[k] ^= r
            piv[h] = r
    free = [i for i in range(n) if i not in piv]
    out = []
    for f in free:
        x = 1 << f
        for h, w in piv.items():
            if (w >> f) & 1:
                x |= 1 << h
        out.append(x)
    return out
