"""Independent rebuild of the marked one-relation test at m = 14 (type 3000/4001, b = 1).

Written from the prose of chatgpt-typ-3000.md section 4 (and its sources), without code
from mark14.py.  Differences in formulation on purpose:
  * every 3-subset H of Fano points is enumerated (no GL(3,2) reduction);
  * classes are represented as P_{t,0} (x) rho_1(t) instead of P_{t,1} (x) rho_0(t);
  * the marked endpoint rank per colour is bounded by r_c (not r_0 + 1);
  * the linear algebra is my own.
Data: m = 14, k = m + 1 = 15 sites, r = (11, 8, 8), w = (9, 8, 8), colour 0 exceptional.
"""
import sys
from itertools import combinations
from collections import Counter, defaultdict

M, K = 14, 15
RR, WW = (11, 8, 8), (9, 8, 8)
PTS = range(1, 8)
FRAMES = [(a, b, a ^ b) for a in PTS for b in PTS if a != b]      # colour -> point
assert len(FRAMES) == 42
LINE_OF = {f: frozenset(f) for f in FRAMES}


def echelon(vectors):
    """Return dict pivot -> vector (pivot = highest set bit), fully reduced on insert."""
    piv = {}
    for v in vectors:
        for p, b in piv.items():
            if v >> p & 1:
                v ^= b
        if v:
            p = v.bit_length() - 1
            for q in list(piv):
                if piv[q] >> p & 1:
                    piv[q] ^= v
            piv[p] = v
    return piv


def rank(vectors):
    return len(echelon(vectors))


def reduce(piv, v):
    for p, b in piv.items():
        if v >> p & 1:
            v ^= b
    return v


def tensor(point, z, n):
    out = 0
    for i in range(3):
        if point >> i & 1:
            out ^= z << (i * n)
    return out


def analyse(fs, stats, hist):
    N = len(fs)
    groups = defaultdict(list)
    for t, f in enumerate(fs):
        for c in range(3):
            groups[c, f[c]].append(t)
    # universal right space: bit 2t = rho_0(t), bit 2t+1 = rho_1(t), rho_2 = sum
    def raw(t, c):
        return (1 << 2 * t) if c == 0 else (1 << 2 * t + 1) if c == 1 else (3 << 2 * t)
    rel = echelon([sum_(raw(t, c) for t in g) for (c, P), g in groups.items()])
    free = [i for i in range(2 * N) if i not in rel]
    n = len(free)
    def coord(v):
        v = reduce(rel, v)
        return sum(((v >> j) & 1) << i for i, j in enumerate(free))
    val = [[coord(raw(t, c)) for c in range(3)] for t in range(N)]
    endpoints = [tensor(fs[t][c], val[t][c], n) for t in range(N) for c in range(3)]
    classes = [tensor(fs[t][0], val[t][1], n) for t in range(N)]
    ep = rank(endpoints)
    if rank(endpoints + classes) - ep != N:
        stats['universal class rank < N'] += 1
        return
    if n < N:
        stats['n < N'] += 1
        return
    if n - N >= 2:
        # Only kernels of dimension <= n - N are allowed (w_T >= N).  Dimension two would
        # give w_T = n - 2; recorded separately and argued by hand in the report.
        stats[f'n - N = {n - N} (N={N}, n={n})'] += 1
    stats['frame sets into quotient test'] += 1
    kernels = [0] + (list(range(1, 1 << n)) if n > N else [])
    for v in kernels:
        if v:
            top = v.bit_length() - 1
            red = lambda x: x ^ v if x >> top & 1 else x
            R = [[red(x) for x in row] for row in val]
        else:
            R = val
        wT = n - (1 if v else 0)
        d = {key: rank([R[t][key[0]] for t in g]) for key, g in groups.items()}
        if any(len(g) > 2 * d[key] for key, g in groups.items()):
            continue
        if any(d[key] != len(g) - 1 for key, g in groups.items() if key[0] == 0):
            continue
        ds = tuple(sum(d[key] for key in groups if key[0] == c) for c in range(3))
        if any(ds[c] > RR[c] for c in range(3)):
            continue
        widths = tuple(rank([R[t][c] for t in range(N)]) for c in range(3))
        if any(widths[c] > WW[c] or WW[c] - widths[c] > K - N for c in range(3)):
            continue
        if any(wT + (WW[i] - widths[i]) + (WW[j] - widths[j]) < M for i, j in combinations(range(3), 2)):
            continue
        ept = [tensor(fs[t][c], R[t][c], n) for t in range(N) for c in range(3)]
        e = rank(ept)
        if e != sum(ds):
            continue
        cls = [tensor(fs[t][0], R[t][1], n) for t in range(N)]
        if rank(ept + cls) - e != N:
            continue
        DT = sum(ds)
        s1 = DT <= (2 * wT - 1 if wT < M else 2 * M - 1) and not (wT == 12 and DT > 22)
        hist[(N, wT, ds, widths, 'S1 ok' if s1 else 'S1 violated')] += 1


def sum_(it):
    s = 0
    for x in it:
        s ^= x
    return s


def run(H, stats, hist):
    cand = [f for f in FRAMES if f[0] in H]
    maxN = K - (6 - 3)          # at least three unmarked sites for the colour-0 tensor relation
    for N in range(9, maxN + 1):
        for fs in combinations(cand, N):
            if {f[0] for f in fs} != set(H):
                continue
            if len({LINE_OF[f] for f in fs}) < 6:
                continue
            cnt = Counter((c, f[c]) for f in fs for c in range(3))
            if min(cnt.values()) < 2:
                continue
            if len(cnt) > N + 1:
                continue
            stats['frame sets'] += 1
            analyse(fs, stats, hist)


if __name__ == '__main__':
    collinear = lambda H: H[0] ^ H[1] == H[2] or H[0] ^ H[2] == H[1] or H[1] ^ H[2] == H[0]
    per_H = {}
    total = Counter()
    for H in combinations(PTS, 3):
        stats, hist = Counter(), Counter()
        run(H, stats, hist)
        per_H[H] = (dict(stats), dict(hist))
        total.update(hist)
        print('H', H, 'collinear' if collinear(H) else 'triangle', dict(stats), sorted(hist.items()), flush=True)
    # orbit check: equal data within each GL(3,2) orbit of H
    for kind in (True, False):
        vals = {repr(sorted(per_H[H][1].items())) + repr(sorted(per_H[H][0].items()))
                for H in per_H if collinear(H) == kind}
        print('orbit', 'collinear' if kind else 'triangle', 'distinct results:', len(vals))
    print('TOTAL over all 35 H:')
    for key, v in sorted(total.items()):
        print(' ', key, v)
