# Saturated H6 inactive model: 12 oriented lines, local group codes, X = F2^24 / K
from common import *
def echelon(vs):
    piv = {}
    for v in vs:
        for b in sorted(piv, reverse=True):
            if v >> b & 1: v ^= piv[b]
        if v: piv[v.bit_length() - 1] = v
    # full reduce
    for b in sorted(piv):
        for bb in piv:
            if bb != b and piv[bb] >> b & 1: piv[bb] ^= piv[b]
    return piv
def reduce(piv, v):
    for b in sorted(piv, reverse=True):
        if v >> b & 1: v ^= piv[b]
    return v
class Rank:
    def __init__(s): s.piv = {}; s.r = 0
    def add(s, v):
        for b in sorted(s.piv, reverse=True):
            if v >> b & 1: v ^= s.piv[b]
        if v: s.piv[v.bit_length() - 1] = v; s.r += 1; return True
        return False
def rank(vs):
    R = Rank()
    for v in vs: R.add(v)
    return R.r
def cval(i, c):
    return (1 << 2 * i) if c == 0 else (1 << (2 * i + 1)) if c == 1 else (3 << 2 * i)
def ten(p, v, W=24):
    t = 0
    for j in range(3):
        if p >> j & 1: t |= v << (W * j)
    return t
class Model:
    def __init__(s, T, L):
        """T: list of 12 point triples (p,q,r); L: [list of words (bitmasks over 12) for colour c]"""
        s.T = T; s.L = L; s.n = len(T)
        kv = []
        for c in range(3):
            for w in L[c]:
                kv.append(sum(cval(i, c) for i in range(s.n) if w >> i & 1))
        s.K = echelon(kv)
        s.dimX = 2 * s.n - len(s.K)
        s.groups = {}
        for c in range(3):
            for p in range(1, 8):
                mem = [i for i in range(s.n) if T[i][c] == p]
                if mem:
                    vals = [reduce(s.K, cval(i, c)) for i in mem]
                    s.groups[(c, p)] = (mem, vals)
    def x(s, i): return reduce(s.K, cval(i, 0))
    def y(s, i): return reduce(s.K, cval(i, 1))
    def gbasis(s, key):
        mem, vals = s.groups[key]
        R = Rank(); out = []
        for v in vals:
            if R.add(v): out.append(v)
        return out
    def checks(s):
        res = {}
        if any(v == 0 for key in s.groups for v in s.groups[key][1]): return 'zero'
        gb = {k: s.gbasis(k) for k in s.groups}
        beta = sum(len(b) for b in gb.values())
        R = Rank()
        for (c, p), b in gb.items():
            for v in b: R.add(ten(p, v))
        if R.r != beta: return 'nondirect'
        cr = 0
        for i in range(s.n):
            if R.add(ten(s.T[i][1], s.x(i))): cr += 1
        if cr != s.n: return 'K4'
        keys = list(gb)
        for a in range(len(keys)):
            for b in range(a + 1, len(keys)):
                if rank(gb[keys[a]] + gb[keys[b]]) != len(gb[keys[a]]) + len(gb[keys[b]]): return 'f1'
        s.gb = gb; s.beta = beta
        return 'ok'
