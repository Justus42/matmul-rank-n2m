"""Independent brute-force reconstruction of D_N = 6 witnesses (Y + Omega reference).

For a passing signature with relation space T = 0 the common right space is the
direct sum of the quotients, X' = F_2^6, and W_n is the kernel of the projection
onto block n.  The reference rights are global vectors in X'.  For every key
(p, q, t) ALL pairs (x, y) in X'^2 are tried against the contracted label equation
at all seven normals at once; outputs are collected and their span compared with
Xi(A (x) X'), which for T = 0 is all of F_2^6.  No closure code is used here.
"""
from itertools import product
import oq

def check(d, refs, u):
    D = sum(d)
    off = {}
    o = 0
    for n in oq.PTS:
        off[n] = o
        o += d[n - 1]
    def proj(g, n):
        return (g >> off[n]) & ((1 << d[n - 1]) - 1)
    out = set()
    nkeys = 0
    for p in oq.PTS:
        for q in oq.PTS:
            if p == q:
                continue
            for t in (1, 2, 3):
                ok_key = False
                for x in range(1 << D):
                    for y in range(1 << D):
                        good = True
                        val = 0
                        for n in oq.PTS:
                            if not d[n - 1]:
                                continue
                            V = (0, 0, 0); E = 0
                            for i, (rp, rq) in enumerate(refs):
                                if t >> i & 1:
                                    a, b = oq.dot(n, rp), oq.dot(n, rq)
                                    ra, rb = proj(u[2 * i], n), proj(u[2 * i + 1], n)
                                    V = tuple(s ^ w for s, w in zip(V, oq.path(a, b, ra, rb)))
                                    E ^= oq.psi(a, b, ra, rb)
                            a, b = oq.dot(n, p), oq.dot(n, q)
                            xn, yn = proj(x, n), proj(y, n)
                            if oq.path(a, b, xn, yn) != V:
                                good = False
                                break
                            val |= (oq.psi(a, b, xn, yn) ^ E) << off[n]
                        if good:
                            ok_key = True
                            out.add(val)
                nkeys += ok_key
    return nkeys, oq.rank(out)

def main():
    import collections
    C = collections.Counter()
    found = []
    for P in (1, 4):
        for c in range(3):
            refs = (oq.ref_Y(P, c), oq.ref_O(1, 2))
            hi = [oq.i_n(n, refs) for n in oq.PTS]
            for d in product(*(range(h + 1) for h in hi)):
                if sum(d) != 6:
                    continue
                r = oq.solve(d, refs, C, cap=0)
                if not r:
                    continue
                chosen, (T, mt) = r
                assert T == ()
                # global reference rights = concatenation of the chosen local values
                u = [0, 0, 0, 0]
                o = 0
                for n in oq.PTS:
                    if not d[n - 1]:
                        continue
                    j = dict(chosen)[n]
                    loc = oq.units(n, d[n - 1], refs, oq.keys(2))[j][5]
                    u = [g | (l << o) for g, l in zip(u, loc)]
                    o += d[n - 1]
                found.append((P, c, d, tuple(u)))
                break
    for P, c, d, u in found[:4]:
        nk, rk = check(d, (oq.ref_Y(P, c), oq.ref_O(1, 2)), u)
        print('witness P=%d c=%d d=%s u=%s: keys with a solution %d, output rank %d of %d' % (P, c, d, u, nk, rk, sum(d)))

if __name__ == '__main__':
    main()
