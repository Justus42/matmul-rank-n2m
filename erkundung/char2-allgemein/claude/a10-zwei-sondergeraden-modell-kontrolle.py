#!/usr/bin/env python3
"""Brute-force cross-check of a10-zwei-sondergeraden-modell.py on small
profiles: enumerate all block families by plain combinations, apply the
packing, degree, class and matching conditions after the fact, and compare
labelled counts with the backtracking generator (with and without the
class filter)."""
import itertools
import importlib.util
import os
import sys

here = os.path.dirname(os.path.abspath(__file__))
spec = importlib.util.spec_from_file_location("modell", os.path.join(here, "a10-zwei-sondergeraden-modell.py"))
mod = importlib.util.module_from_spec(spec)
spec.loader.exec_module(mod)


def brute(M, H, p, dbl, bound):
    a = 3 * M - 2 * p
    n4 = a - 3 * H
    deg = [4] * n4 + [3] * (H - n4)
    B3 = list(itertools.combinations(range(H), 3))
    B2 = list(itertools.combinations(range(H), 2))
    nh, nl = M - 2 * p, 2 * p
    if dbl == 3:
        if nh < 2: return 0, 0
        c3, c2, Ds = nh - 2, nl, B3
    elif dbl == 2:
        if nl < 2: return 0, 0
        c3, c2, Ds = nh, nl - 2, B2
    else:
        c3, c2, Ds = nh, nl, [None]
    cnt = surv = 0
    for D in Ds:
        for S3 in itertools.combinations(B3, c3):
            for S2 in itertools.combinations(B2, c2):
                groups = ([(D, 2)] if D else []) + [(b, 1) for b in S3 + S2]
                # packing
                pairs = [e for b, _ in groups for e in itertools.combinations(b, 2)]
                if len(pairs) != len(set(pairs)):
                    continue
                d = [0] * H
                for b, m in groups:
                    for x in b:
                        d[x] += m
                if d != deg:
                    continue
                sites = [g for g, (b, m) in enumerate(groups) for _ in range(m)]
                par = list(range(M))
                def f(x):
                    while par[x] != x: x = par[x]
                    return x
                for x in range(H):
                    if deg[x] == 3:
                        s = [i for i in range(M) if x in groups[sites[i]][0]]
                        for t in s[1:]:
                            par[f(t)] = f(s[0])
                def ok(par_):
                    sz = {}
                    for i in range(M):
                        r = i
                        while par_[r] != r: r = par_[r]
                        sz[r] = sz.get(r, 0) + 1
                    return max(sz.values()) <= bound
                if not ok(par):
                    continue
                cnt += 1
                low = [i for i in range(M) if len(groups[sites[i]][0]) == 2]
                def matchings(r):
                    if not r:
                        yield []
                        return
                    s = r[0]
                    for t in r[1:]:
                        if sites[s] != sites[t] and not set(groups[sites[s]][0]) & set(groups[sites[t]][0]):
                            for rest in matchings([x for x in r if x not in (s, t)]):
                                yield [(s, t)] + rest
                found = False
                for mt in matchings(low):
                    q = par[:]
                    def g(x):
                        while q[x] != x: x = q[x]
                        return x
                    for s, t in mt:
                        q[g(t)] = g(s)
                    if ok(q):
                        found = True
                        break
                surv += found
    return cnt, surv


def gen(M, H, p, dbl, bound):
    old = None
    # run generator with a modified bound by monkeypatching M-6 via wrapper
    cnt = surv = 0
    for blocks, okm in mod.solve_profile(M, H, p, dbl, bound=bound):
        cnt += 1
        surv += okm
    return cnt, surv


cases = [(9, 5, 4), (10, 6, 4), (10, 6, 5), (9, 6, 3), (9, 6, 4)]
allok = True
for (M, H, p) in cases:
    for dbl in (None, 3, 2):
        for bound in (M - 6, 99):
            b = brute(M, H, p, dbl, bound)
            g = gen(M, H, p, dbl, bound)
            flag = "ok" if b == g else "MISMATCH"
            allok &= b == g
            print(f"M={M} H={H} p={p} double={dbl} bound={bound}: brute={b} generator={g} {flag}", flush=True)
print("ALL OK" if allok else "MISMATCHES FOUND")
