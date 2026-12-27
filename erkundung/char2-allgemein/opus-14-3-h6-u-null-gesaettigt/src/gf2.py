# small GF(2) helpers on Python ints
class Ech:
    """echelon basis keyed by leading bit"""
    def __init__(s): s.p = {}
    def red(s, v):
        while v:
            b = v.bit_length() - 1
            if b not in s.p: return v
            v ^= s.p[b]
        return 0
    def add(s, v):
        v = s.red(v)
        if v: s.p[v.bit_length() - 1] = v; return True
        return False
    @property
    def r(s): return len(s.p)
    def basis(s): return list(s.p.values())
def rank(vs):
    e = Ech()
    for v in vs: e.add(v)
    return e.r
def nullspace(rows, n):
    """basis of {x in F2^n : parity(row & x) = 0 for all rows}"""
    piv = {}
    for r in rows:
        for b in sorted(piv, reverse=True):
            if r >> b & 1: r ^= piv[b]
        if r:
            b = r.bit_length() - 1
            for c in list(piv):
                if piv[c] >> b & 1: piv[c] ^= r
            piv[b] = r
    out = []
    for f in range(n):
        if f in piv: continue
        v = 1 << f
        for b, r in piv.items():
            if r >> f & 1: v |= 1 << b
        out.append(v)
    return out
def par(v): return bin(v).count('1') & 1
