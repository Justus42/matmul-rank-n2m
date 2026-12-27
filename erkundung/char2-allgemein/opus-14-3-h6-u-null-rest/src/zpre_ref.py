# Independent Python version of the z-pre-test of brent1.cpp (model independent).
# For Y points P < Q, null colour types (a, b) and placement (c_*, p_*): is there a zbar
# in F2^4 (z-bits of the Y rights) such that the z-parts e_z of all keys and all
# solutions of the z-part of (L) span Q_z = (A / <p_*>) (x) z?
# Prints the number of passing (P, Q, a, b, c_*, p_*) per class
# (p_* in the Y plane <P, Q>, type (a, b), c_*) and the total.
from collections import Counter
def yr(nc, c):
    if c == nc: return 0
    if nc == 2: return 1 if c == 0 else 2
    if nc == 0: return 2 if c == 1 else 3
    return 1 if c == 0 else 3
def rank(vs):
    piv = {}
    for v in vs:
        for b in (2, 1, 0):
            if v >> b & 1:
                if b in piv: v ^= piv[b]
                else: piv[b] = v; break
    return len(piv)
def passes(P, Q, a, b, cs, ps):
    for zb in range(16):
        es = []
        for p in range(1, 8):
            for q in range(1, 8):
                if p == q: continue
                for t in (1, 2, 3):
                    l = (p, q, p ^ q)
                    for xb in (0, 1):
                        for yb in (0, 1):
                            v = (xb, yb, xb ^ yb); good = True
                            for c in range(3):
                                val = l[c] if v[c] else 0
                                for k, (PP, nc) in enumerate(((P, a), (Q, b))):
                                    if t >> k & 1:
                                        m = yr(nc, c); A = zb >> (2 * k) & 1; B = zb >> (2 * k + 1) & 1
                                        if (A if m & 1 else 0) ^ (B if m & 2 else 0): val ^= PP
                                if not (val == 0 or (c == cs and val == ps)): good = False
                            if not good: continue
                            e = q if xb ^ yb else 0
                            for k, (PP, nc) in enumerate(((P, a), (Q, b))):
                                if t >> k & 1 and nc != 1 and (zb >> (2 * k) & 1) ^ (zb >> (2 * k + 1) & 1): e ^= PP
                            es.append(e)
        if rank([ps] + es) == 3: return True
    return False
res = Counter(); tot = 0
for P in range(1, 8):
    for Q in range(P + 1, 8):
        for a in range(3):
            for b in range(3):
                for cs in range(3):
                    for ps in range(1, 8):
                        ok = passes(P, Q, a, b, cs, ps)
                        res[(ps in (P, Q, P ^ Q), a, b, cs)] += ok
                        tot += ok
for k in sorted(res):
    print('in_plane=%d ytype=%d%d c*=%d passing=%d' % (k + (res[k],)))
print('passing total %d of %d' % (tot, 21 * 9 * 21))
