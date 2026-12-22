"""Consistency check for planes15.py: on random planes K = <a, b> of the universal
right space, the group ranks, colour widths and D_T computed from memberships
(as in planes15.py) must equal those of the explicit quotient (as in mark15.py)."""
import random

import mark15 as M
from planes15 import SETS, span_members


def main():
    rnd = random.Random(7)
    for fs in SETS:
        N = len(fs)
        G = {}
        for t, f in enumerate(fs):
            for i, p in enumerate(f):
                G.setdefault((i, p), []).append(t)
        raw = lambda t, c: (1, 2, 3)[c] << (2 * t)
        Q = M.basis(M.xs(raw(t, c) for t in g) for (c, p), g in G.items())
        coord = [i for i in range(2 * N) if i not in Q]
        n = len(coord)

        def dense(v):
            v = M.red(Q, v)
            return sum(((v >> j) & 1) << i for i, j in enumerate(coord))
        V = [tuple(dense(raw(t, c)) for c in range(3)) for t in range(N)]
        keys = list(G)
        gspan = [span_members([V[t][k[0]] for t in G[k]], n) for k in keys]
        cspan = [span_members([x[c] for x in V], n) for c in range(3)]
        bad = 0
        for _ in range(3000):
            while True:
                a, b = rnd.randrange(1, 1 << n), rnd.randrange(1, 1 << n)
                if a != b:
                    break
            trip = (a, b, a ^ b)

            def kdim(X):
                return {0: 0, 1: 1, 3: 2}[sum(1 for x in trip if x in X)]
            cheap_d = {kk: gspan[i][1] - kdim(gspan[i][0]) for i, kk in enumerate(keys)}
            cheap_w = tuple(cspan[j][1] - kdim(cspan[j][0]) for j in range(3))
            q = M.quotient(M.basis([a, b]), n)
            R = [tuple(q(x) for x in t) for t in V]
            d = {(c, p): len(M.basis(R[t][c] for t in g)) for (c, p), g in G.items()}
            widths = tuple(len(M.basis(x[c] for x in R)) for c in range(3))
            if d != cheap_d or widths != cheap_w:
                bad += 1
        print('set', fs[0], 'n', n, 'random planes 3000, mismatches', bad)


if __name__ == '__main__':
    main()
