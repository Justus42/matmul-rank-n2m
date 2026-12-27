# Independent Python reference for the width-zero Brent test with labels, s_* = 1.
# Derived from ../opus-14-3-h6-saettigt/src/brent_ref.py.  The model line has X_in in
# 13 compressed coordinates; the missing pure path p_* (x) z (z = bit 13) is added to
# group (c_*, p_*).  Unlike brent1.cpp this reference uses neither the z-pre-test nor
# the in-projection nor the splitting of the Y rights by zbar: it searches the flat
# lattice of the U_k in the full 56-bit space of Y rights directly.
# usage: brent_ref1.py models1.txt TARGET LINE PLACEMENT [P Q a b ...]
#   PLACEMENT = 7 c_* + p_* - 1; without P Q a b all 189 cases (P < Q, nine Y types)
# Output lines: line m support model PQ yt c*p* result   (result: sup, excl, FOUND...)
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from collections import Counter

def popc(v): return bin(v).count('1') & 1
def echelon(vs):
    piv = {}
    for v in vs:
        for b in sorted(piv, reverse=True):
            if v >> b & 1: v ^= piv[b]
        if v:
            b = v.bit_length() - 1
            for bb in list(piv):
                if piv[bb] >> b & 1: piv[bb] ^= v
            piv[b] = v
    return piv
def red(piv, v):
    for b in sorted(piv, reverse=True):
        if v >> b & 1: v ^= piv[b]
    return v
def rank(vs): return len(echelon(list(vs)))
def kernel_basis(rows, n):
    piv = echelon(rows)
    out = []
    for f in range(n):
        if f in piv: continue
        v = 1 << f
        for b, r in piv.items():
            if r >> f & 1: v |= 1 << b
        out.append(v)
    return out
def ten(p, v):
    return sum(v << (14 * j) for j in range(3) if p >> j & 1)

class Setup:
    def __init__(s, line, cs, ps):
        f = line.split(' | ')
        s.head = ' '.join(f[:3])
        s.T = [(int(t[0]), int(t[1]), int(t[0]) ^ int(t[1])) for t in f[3].split()]
        s.groups = {}
        for g in f[4].split():
            c, p = int(g[0]), int(g[1])
            s.groups[(c, p)] = [int(v) for v in g[3:].split(',')]
        s.groups.setdefault((cs, ps), []).append(1 << 13)
        s.x = [int(v) for v in f[5].split()]
        s.y = [int(v) for v in f[6].split()]
        s.Bc = [[ten(p, w) for (c2, p), b in s.groups.items() if c2 == c for w in b] for c in range(3)]
        s.annB = [kernel_basis(s.Bc[c], 42) for c in range(3)]
        BE = [t for c in range(3) for t in s.Bc[c]]
        Cin = [ten(s.T[i][1], s.x[i]) for i in range(12)]
        s.Qs = kernel_basis(BE + Cin, 42)
        assert len(s.Qs) == 5

# variables (84 bits): x 0..13, y 14..27, Y1 a 28..41, Y1 b 42..55, Y2 a 56..69, Y2 b 70..83
YOFF = [(28, 42), (56, 70)]
def yright(nc, c):
    """offsets of the (a, b) parts in the colour-c right of a Y with null colour nc"""
    if c == nc: return []
    if nc == 2: return ['a'] if c == 0 else ['b']
    if nc == 0: return ['b'] if c == 1 else ['a', 'b']
    return ['a'] if c == 0 else ['a', 'b']
def form_rows(S, forms, parts):
    """parts: list of (point, offset): rows phi(sum point (x) v_offset) over the variables"""
    rows = []
    for phi in forms:
        r = 0
        for (pt, o) in parts:
            for k in range(14):
                if popc(phi & ten(pt, 1 << k)): r ^= 1 << (o + k)
        rows.append(r)
    return rows
def key_graph(S, PP, yt, key):
    p, q, t = key
    l = (p, q, p ^ q)
    rows = []
    for c in range(3):
        parts = [(l[c], 0)] if c == 0 else [(l[c], 14)] if c == 1 else [(l[c], 0), (l[c], 14)]
        for kk in range(2):
            if t >> kk & 1:
                A, B = YOFF[kk]
                for ab in yright(yt[kk], c):
                    parts.append((PP[kk], A if ab == 'a' else B))
        rows += form_rows(S, S.annB[c], parts)
    eparts = [(q, 0), (q, 14)]
    for kk in range(2):
        if t >> kk & 1 and yt[kk] != 1:
            eparts += [(PP[kk], YOFF[kk][0]), (PP[kk], YOFF[kk][1])]
    erows = form_rows(S, S.Qs, eparts)
    kb = kernel_basis(rows, 84)
    vs = []
    for s in kb:
        e = sum(popc(r & s) << i for i, r in enumerate(erows))
        vs.append(((s >> 28) << 5) | e)
    return echelon(vs)

def intersect(A, B, n=56):
    rows = [(v << n) | v for v in A.values()] + [(v << n) for v in B.values()]
    piv = echelon(rows)
    return echelon([v for v in piv.values() if v >> n == 0])
def canon(piv): return tuple(sorted(piv.values()))

def test(S, PP, yt, T):
    G = {}
    for p in range(1, 8):
        for q in range(1, 8):
            if p == q: continue
            for t in (1, 2, 3):
                g = key_graph(S, PP, yt, (p, q, t))
                if any(v & 31 for v in g.values()): G[(p, q, t)] = g
    if rank(v & 31 for g in G.values() for v in g.values()) < T: return 'sup'
    keys = list(G)
    U = {k: echelon([v >> 5 for v in G[k].values() if v >> 5]) for k in keys}
    M = {k: [v for v in G[k].values() if v >> 5 == 0] for k in keys}
    if rank(v for k in keys for v in M[k]) >= T: return 'FOUND_U0'
    def f(k, b):
        e = red(G[k], b << 5)
        assert e >> 5 == 0
        return e
    seen = set(); todo = []
    for k in keys:
        c = canon(U[k])
        if c not in seen: seen.add(c); todo.append(U[k])
    while todo:
        F = todo.pop()
        Fb = list(F.values())
        I = [k for k in keys if all(red(U[k], b) == 0 for b in Fb)]
        children = []
        pot = []
        for k in I:
            pot += M[k] + [f(k, b) for b in Fb]
        for k in keys:
            if k in I: continue
            H = intersect(F, U[k])
            if not H: continue
            pot += M[k] + [f(k, b) for b in H.values()]
            children.append(H)
        if rank(pot) < T: continue
        MI = echelon([v for k in I for v in M[k]])
        if rank(list(MI.values()) + [f(k, b) for k in I for b in Fb]) >= T:
            if len(MI) >= T: return 'FOUND_M'
            vecs = [sum(red(MI, f(k, b)) << (5 * i) for i, k in enumerate(I)) for b in Fb]
            imb = list(echelon(vecs).values())
            if len(imb) > 24: return 'bigimg'
            pts = [0]
            for b in imb:
                new = []
                for a in pts:
                    cv = a ^ b
                    ents = [(cv >> (5 * i)) & 31 for i in range(len(I))]
                    if rank(list(MI.values()) + ents) >= T: return 'FOUND'
                    new.append(cv)
                pts += new
        for H in children:
            c = canon(H)
            if c not in seen: seen.add(c); todo.append(H)
    return 'excl'

def main():
    fn, T, ln, pl = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4])
    rest = [int(a) for a in sys.argv[5:]]
    lines = open(fn).read().split('\n')
    cs, ps = pl // 7, pl % 7 + 1
    S = Setup(lines[ln], cs, ps)
    if rest:
        cases = [((rest[i], rest[i + 1]), (rest[i + 2], rest[i + 3])) for i in range(0, len(rest), 4)]
    else:
        cases = [((P, Q), (a, b)) for P in range(1, 8) for Q in range(P + 1, 8) for a in range(3) for b in range(3)]
    for PP, yt in cases:
        r = test(S, PP, yt, T)
        print(ln, S.head, '%d%d' % PP, '%d%d' % yt, '%d%d' % (cs, ps), r, flush=True)

if __name__ == '__main__':
    main()
