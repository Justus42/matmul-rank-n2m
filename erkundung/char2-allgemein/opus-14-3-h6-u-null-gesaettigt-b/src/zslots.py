# z-test with s slots (model independent). A (x) Z, Z = F2^s, bit index 3*k + j for z_k and A-bit j.
import sys
from itertools import combinations_with_replacement as cwr
from collections import Counter
def yr(nc, c):
    if c == nc: return 0
    if nc == 2: return 1 if c == 0 else 2
    if nc == 0: return 2 if c == 1 else 3
    return 1 if c == 0 else 3
def ten(a, z, s):  # a in A (3 bits), z in Z (s bits)
    t = 0
    for k in range(s):
        if z >> k & 1: t |= a << (3 * k)
    return t
class Ech:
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
def passes(PP, yt, slots, s, falsify=False):
    # slots: list of (c, p) of length s; slot k is p_k (x) z_k in colour c_k
    Bc = [Ech() for _ in range(3)]
    for k, (c, p) in enumerate(slots): Bc[c].add(ten(p, 1 << k, s))
    target = 3 * s - s
    for ub in range(1 << (4 * s)):
        u = [[ub >> (s * (2 * kk + ab)) & ((1 << s) - 1) for ab in range(2)] for kk in range(2)]
        S = Ech()
        for k, (c, p) in enumerate(slots): S.add(ten(p, 1 << k, s))
        for p in range(1, 8):
            for q in range(1, 8):
                if p == q: continue
                l = (p, q, p ^ q)
                for t in (1, 2, 3):
                    for xb in range(1 << s):
                        for yb in range(1 << s):
                            v = (xb, yb, xb ^ yb); good = True
                            for c in range(3):
                                val = ten(l[c], v[c], s)
                                for kk in range(2):
                                    if t >> kk & 1:
                                        m = yr(yt[kk], c); w = 0
                                        if m & 1: w ^= u[kk][0]
                                        if m & 2: w ^= u[kk][1]
                                        val ^= ten(PP[kk], w, s)
                                if Bc[c].red(val): good = False; break
                            if not good: continue
                            e = ten(q, xb ^ yb, s)
                            for kk in range(2):
                                if t >> kk & 1 and yt[kk] != 1: e ^= ten(PP[kk], u[kk][0] ^ u[kk][1], s)
                            S.add(e)
        if len(S.p) - s >= target - (1 if falsify else 0): return True
    return False
def main():
    s = int(sys.argv[1]); mode = sys.argv[2]; fals = len(sys.argv) > 3 and sys.argv[3] == 'falsify'
    pos = [(c, p) for c in range(3) for p in range(1, 8)]
    sl = list(cwr(pos, s))
    tot = 0; npass = 0; cls = Counter()
    if mode == 'same':
        ys = [((P, P), yt) for P in range(1, 8) for yt in ((0,0),(1,1),(2,2),(0,1),(0,2),(1,2))]
    else:
        ys = [((P, Q), (a, b)) for P in range(1, 8) for Q in range(P + 1, 8) for a in range(3) for b in range(3)]
    for PP, yt in ys:
        for slots in sl:
            ok = passes(PP, yt, list(slots), s, fals)
            tot += 1; npass += ok
            if ok: cls[(yt, tuple(c for c, p in slots), tuple(p in (PP[0], PP[1], PP[0] ^ PP[1]) for c, p in slots))] += 1
    for k in sorted(cls): print('pass', k, cls[k])
    print('s=%d mode=%s%s passing %d of %d' % (s, mode, ' FALSIFIED' if fals else '', npass, tot))
main()
