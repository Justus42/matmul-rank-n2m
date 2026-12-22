"""Colour hull of a binary scheme: D_c = projection of V on colour c, theta = sum dim D_c - dim V.
The hull Vhat = D_0 x D_1 x D_2 has preimage Rhat (dimension r + theta, spanned by rank-one tensors).
Writes a rank-one basis of Rhat (the scheme plus one pair product for every missing pure direction)
so that hyp and the twisted-sum tools can be applied.  usage: hull.py scheme(.json|.txt) [out.txt]"""
import sys, io64
from brute import path, prod

def main():
    f = sys.argv[1]
    m, t = (io64.load_json if f.endswith('.json') else io64.load_txt)(f)
    w = 3 * m; mask = (1 << w) - 1
    V = [path(A, B, m) for A, B, *_ in t]
    def rank(vs):
        e = {}
        for v in vs:
            while v:
                h = v.bit_length()
                if h not in e:
                    e[h] = v; break
                v ^= e[h]
        return len(e), e
    dimV, eV = rank(V)
    dims = [rank([(v >> (c * w)) & mask for v in V])[0] for c in range(3)]
    theta = sum(dims) - dimV
    print(f, 'm', m, 'r', len(t), 'dimV', dimV, 'dim D_c', dims, 'theta', theta)
    if len(sys.argv) > 2:
        # pure generators of D_c: l_c(t) rho_c(t)^T for each term; a pure vector (P (x) y) in colour c is
        # the path of the product A (x) B with A = P e_j^T, B = e_j' y^T for a suitable (j, j').
        extra = []
        cur = list(V)
        for c in range(3):
            for v in list(V):
                comp = (v >> (c * w)) & mask
                if not comp:
                    continue
                # comp is l (x) rho with l in F2^3, rho in F2^m (pure by construction)
                P = 0; y = 0
                for i in range(3):
                    r = (comp >> (i * m)) & ((1 << m) - 1)
                    if r:
                        P |= 1 << i; y = r
                from purewalk import pure_product
                A, B = pure_product(c, P, y, m)
                z = path(A, B, m)
                assert z == comp << (c * w), (c, P, y)
                n0, _ = rank(cur)
                n1, _ = rank(cur + [z])
                if n1 > n0:
                    cur.append(z); extra.append((A, B, 0))
        allt = [(A, B, 0) for A, B, *_ in t] + extra
        print('hull: added pure products', len(extra), 'path rank', rank(cur)[0], 'product rank', rank([prod(A, B, m) for A, B, _ in allt])[0])
        io64.write_txt(sys.argv[2], m, allt, f'colour hull of {f}')

main()
