"""Plane quotients (w_T = n - 2) for the deferred twelve-frame sets at m = 15.

mark15.py defers the right quotients of codimension two when more than 1500
lines pass the monotone conditions.  This happens only for the two symmetric
twelve-frame sets with H = {4,5,6,7} (universal right dimension 14).  Here every
plane K = <a, b> is tested: cheap conditions first (group ranks, colour widths
and D_T from memberships of a, b, a+b), then the quotient lemma (Q), then the
full conditions of mark15.evalq (class independence, tensor rank).
"""
import sys
from itertools import combinations
from collections import Counter

import mark15 as M

SETS = [
    ((4, 1, 5), (5, 1, 4), (6, 1, 7), (7, 1, 6), (4, 2, 6), (6, 2, 4), (5, 2, 7), (7, 2, 5),
     (4, 3, 7), (7, 3, 4), (5, 3, 6), (6, 3, 5)),
    ((4, 5, 1), (5, 4, 1), (6, 7, 1), (7, 6, 1), (4, 6, 2), (6, 4, 2), (5, 7, 2), (7, 5, 2),
     (4, 7, 3), (7, 4, 3), (5, 6, 3), (6, 5, 3)),
]


def span_members(vecs, n):
    """Bitmask over F_2^n (as a Python set) of the span of vecs."""
    B = M.basis(vecs)
    els = [0]
    for v in B.values():
        els += [x ^ v for x in els]
    return set(els), len(B)


def main(case):
    m = 15
    rr, ww = M.CASES15[case]
    r = 5 * m - 1
    H = (4, 5, 6, 7)
    out = Counter()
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
        w = n - 2
        keys = list(G)
        gspan = [span_members([V[t][k[0]] for t in G[k]], n) for k in keys]
        cspan = [span_members([x[c] for x in V], n) for c in range(3)]
        LS = r - 3 * w - M.Rk(m - w)

        def ok_line(a):
            return M.quotient({a.bit_length() - 1: a}, n)

        # lines passing the monotone conditions (as in mark15)
        def evalq_full(B, full):
            q = M.quotient(B, n)
            R = [tuple(q(x) for x in t) for t in V]
            d = {(c, p): len(M.basis(R[t][c] for t in g)) for (c, p), g in G.items()}
            if any(2 * d[kk] < len(g) for kk, g in G.items()):
                return None
            low = [len(g) - d[c, p] for (c, p), g in G.items() if c == 0]
            if any(x > 1 for x in low):
                return None
            ds = tuple(sum(v for (c, p), v in d.items() if c == i) for i in range(3))
            DT = sum(ds)
            if DT < 2 * N - 1:
                return None
            td = M.tensordata(fs, R, n - len(B))
            if td[1] != N:
                return None
            if not full:
                # point-directness is not monotone; not used to prune lines
                if td[0] != DT:
                    why['line-passing-only-without-directness'] += 1
                return True
            if td[0] != DT:
                return None
            if any(x != 1 for x in low):
                return None
            if any(a_ > b_ + (i == 0) for i, (a_, b_) in enumerate(zip(ds, rr))):
                return None
            widths = tuple(len(M.basis(x[c] for x in R)) for c in range(3))
            if any(x > ceil or x + (m + 1 - N) < ceil for x, ceil in zip(widths, ww)):
                return None
            if any(n - len(B) + ww[i] + ww[j] - widths[i] - widths[j] < m
                   for i, j in combinations(range(3), 2)):
                return None
            if DT > LS or N - 1 > DT - (n - len(B)):
                return None
            return (N, n - len(B), ds, widths)

        why = Counter()
        L1 = [v for v in range(1, 1 << n) if evalq_full({v.bit_length() - 1: v}, False)]
        S1 = set(L1)
        planes = cheap = qok = 0
        hist = Counter()
        for i, a in enumerate(L1):
            for b in L1[i + 1:]:
                c3 = a ^ b
                if c3 <= b or c3 not in S1:
                    continue
                planes += 1
                trip = (a, b, c3)
                # dims of intersections K cap X from memberships
                def kdim(X):
                    k = sum(1 for x in trip if x in X)
                    return {0: 0, 1: 1, 3: 2}[k]
                d = []
                bad = False
                for idx, kk in enumerate(keys):
                    S, dim = gspan[idx]
                    dk = dim - kdim(S)
                    g = G[kk]
                    if 2 * dk < len(g) or (kk[0] == 0 and len(g) - dk != 1):
                        bad = True
                        why['group-rank'] += 1
                        break
                    d.append((kk[0], dk))
                if bad:
                    continue
                ds = tuple(sum(v for c, v in d if c == j) for j in range(3))
                DT = sum(ds)
                if DT > LS or DT < 2 * N - 1 or N - 1 > DT - w:
                    why['D_T'] += 1
                    continue
                if any(a_ > b_ + (j == 0) for j, (a_, b_) in enumerate(zip(ds, rr))):
                    why['r-budget'] += 1
                    continue
                widths = tuple(cspan[j][1] - kdim(cspan[j][0]) for j in range(3))
                if any(x > ceil or x + (m + 1 - N) < ceil for x, ceil in zip(widths, ww)):
                    why['width'] += 1
                    continue
                if any(w + ww[p] + ww[q] - widths[p] - widths[q] < m for p, q in combinations(range(3), 2)):
                    why['pair-width'] += 1
                    continue
                cheap += 1
                key = (N, w, ds, widths)
                if not M.qlemma(m, rr, ww, key):
                    continue
                qok += 1
                res = evalq_full(M.basis([a, b]), True)
                if res:
                    hist[res] += 1
        print(case, rr, ww, fs[0], 'n', n, 'lines', len(L1), 'planes', planes,
              'cheap', cheap, 'Q-ok', qok, 'survivors', sorted(hist.items()),
              'first failure', dict(why), flush=True)


if __name__ == '__main__':
    for case in map(int, sys.argv[1:] or ['0', '1', '2']):
        main(case)
