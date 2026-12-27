# Saturated H6 inactive model with n inactive Omega (general n), allowing point
# relations.  Formal rights a_i (bit 2i), b_i (bit 2i+1); colour 2 right a_i + b_i.
# X = F2^{2n} / K, K spanned by the local words of the codes L_c.
from common import *
from gf2 import Ech, rank, nullspace, par

def cval(i, c):
    return (1 << 2 * i) if c == 0 else (1 << (2 * i + 1)) if c == 1 else (3 << 2 * i)

class ModelG:
    def __init__(s, T, L):
        """T: list of n point triples (p, q, p+q); L[c]: list of words (bitmasks over n)"""
        s.T = T; s.L = L; s.n = n = len(T)
        K = Ech()
        for c in range(3):
            for w in L[c]:
                K.add(sum(cval(i, c) for i in range(n) if w >> i & 1))
        # fully reduced canonical form: reduce every vector modulo K and compress
        piv = sorted(K.p)
        s.Kpiv = K
        s.free = [b for b in range(2 * n) if b not in K.p]
        s.dimX = len(s.free)
        # full reduction of pivots
        P = dict(K.p)
        for b in sorted(P):
            for bb in P:
                if bb != b and P[bb] >> b & 1: P[bb] ^= P[b]
        s.P = P
    def red(s, v):
        for b in sorted(s.P, reverse=True):
            if v >> b & 1: v ^= s.P[b]
        return v
    def cx(s, v):
        v = s.red(v)
        return sum(1 << k for k, f in enumerate(s.free) if v >> f & 1)
    def val(s, i, c): return s.cx(cval(i, c))

def ten(p, v, W=14):
    t = 0
    for j in range(3):
        if p >> j & 1: t |= v << (W * j)
    return t

def analyse(mod, crho=None, W=14, sat=True):
    """Return (verdict, info).  Checks: no zero right, per-colour point relations
    (crho: the one colour allowed exactly one, None: none allowed), B^E direct across
    colours, K4, f1, saturation W'_{c,p} = W_{c,p}."""
    n = mod.n
    vals = [[mod.val(i, c) for c in range(3)] for i in range(n)]
    if any(v == 0 for row in vals for v in row): return 'zero', None
    groups = {}
    for c in range(3):
        for p in range(1, 8):
            mem = [i for i in range(n) if mod.T[i][c] == p]
            if not mem: continue
            e = Ech(); b = []
            for i in mem:
                if e.add(vals[i][c]): b.append(vals[i][c])
            groups[(c, p)] = b
    info = {'groups': groups, 'vals': vals}
    beta = [0, 0, 0]; G = [0, 0, 0]; rel = [0, 0, 0]
    BE = Ech(); Bc = []
    for c in range(3):
        e = Ech()
        for (cc, p), b in groups.items():
            if cc != c: continue
            G[c] += len(b)
            for v in b: e.add(ten(p, v, W))
        beta[c] = e.r
        rel[c] = G[c] - beta[c]
        Bc.append(e)
    info['rel'] = rel
    for c in range(3):
        want = 1 if c == crho else 0
        if rel[c] != want: return 'pointrel%d' % c, info
    for e in Bc:
        for v in e.basis(): BE.add(v)
    if BE.r != sum(beta): return 'nondirect', info
    info['beta'] = beta; info['G'] = G
    cr = 0
    for i in range(n):
        if BE.add(ten(mod.T[i][1], vals[i][0], W)): cr += 1
    if cr != n: return 'K4', info
    keys = list(groups)
    for a in range(len(keys)):
        for b in range(a + 1, len(keys)):
            if rank(groups[keys[a]] + groups[keys[b]]) != len(groups[keys[a]]) + len(groups[keys[b]]):
                return 'f1', info
    # saturation: {x : p (x) x in B_c} = W_{c,p}
    for c in (range(3) if sat else []):
        Bc = [ten(p, v, W) for (cc, p), b in groups.items() if cc == c for v in b]
        ann = nullspace(Bc, 3 * W)
        for (cc, p), b in groups.items():
            if cc != c: continue
            rows = []
            for f in ann:
                r = 0
                for j in range(W):
                    if par(f & ten(p, 1 << j, W)): r |= 1 << j
                rows.append(r)
            if len(nullspace(rows, W)) != len(b): return 'sat', info
    w = []
    for c in range(3):
        w.append(rank([v for (cc, p), b in groups.items() if cc == c for v in b]))
    info['w'] = w
    return 'ok', info

def point_relation_support(info, c, W=14):
    """number of points with nonzero value in the (unique) point relation of colour c"""
    groups = info['groups']
    cols = []  # (p, vector) for every basis vector
    for (cc, p), b in sorted(groups.items()):
        if cc != c: continue
        for v in b: cols.append((p, v))
    # find kernel of sum coef * ten(p, v): use rows over the coefficient vector
    m = len(cols)
    rows = []
    for bit in range(3 * W):
        r = 0
        for k, (p, v) in enumerate(cols):
            if ten(p, v, W) >> bit & 1: r |= 1 << k
        rows.append(r)
    ker = nullspace(rows, m)
    assert len(ker) == 1
    z = ker[0]
    pts = set()
    for k, (p, v) in enumerate(cols):
        if z >> k & 1: pts.add(p)
    # nonzero value at p: sum of selected basis vectors of the group
    nz = 0
    for p in pts:
        s = 0
        for k, (pp, v) in enumerate(cols):
            if pp == p and z >> k & 1: s ^= v
        if s: nz += 1
    return nz
