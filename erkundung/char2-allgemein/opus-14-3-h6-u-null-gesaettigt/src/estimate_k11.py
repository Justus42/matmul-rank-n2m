# Size estimate for the saturated situation rho' = 0, kappa0 = 11 without group relation
# (ker T = 0, s_* = 0, j = 14, sum_c dim L_c = 8): random sample, no enumeration.
# For N random ordered 11-tuples of oriented lines (seeded), count the combinations of
# local codes L_{c,p} with sum of dimensions 8 that satisfy the local K4 criterion of the
# report (Lemma V: no pair (mu1, mu2) in L_{c,p}^2 with mu1 = 0 on class 1, mu2 = 0 on
# class 2, mu1 + mu2 = 0 on class 3, the classes being the lines through p).  Then draw one
# such combination uniformly and run the full model checks (dim X = 14, no zero right,
# direct, K4, f1).  Output: mean number of combinations, and the check results.
# usage: estimate_k11.py N SEED
import os, sys, random
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from functools import lru_cache
from collections import Counter
from common import *
from model import Model, Rank
PT = range(1, 8)
def line(p, q): return frozenset((p, q, p ^ q))
@lru_cache(None)
def codes(classes):
    n = len(classes)
    m = [sum(1 << i for i in range(n) if classes[i] == c) for c in range(3)]
    def ok(code):
        A = [w for w in code if w & m[0] == 0]; B = [w for w in code if w & m[1] == 0]
        return not any((a or b) and ((a ^ b) & m[2]) == 0 for a in A for b in B)
    res = {0: [frozenset([0])]}; frontier = {frozenset([0])}; d = 0
    while frontier:
        nxt = set()
        for c in frontier:
            for w in range(1, 1 << n):
                if w in c: continue
                nc = frozenset(c | {x ^ w for x in c})
                if nc not in nxt and ok(nc): nxt.add(nc)
        d += 1
        if nxt: res[d] = sorted(nxt, key=sorted)
        frontier = nxt
    return res
def main():
    N = int(sys.argv[1]); random.seed(int(sys.argv[2]))
    stats = Counter(); tot = 0
    for it in range(N):
        T = [random.choice(OTYPES) for _ in range(11)]
        T3 = [pts3(t) for t in T]
        groups = []
        for c in range(3):
            for p in PT:
                mem = [i for i in range(11) if T3[i][c] == p]
                if len(mem) < 2: continue
                ls = sorted(set(line(*T[i]) for i in mem), key=sorted)
                cs = codes(tuple(ls.index(line(*T[i])) for i in mem))
                if len(cs) > 1: groups.append((c, mem, cs))
        cnt = [[0] * 9 for _ in range(len(groups) + 1)]; cnt[len(groups)][0] = 1
        for g in range(len(groups) - 1, -1, -1):
            for s in range(9):
                cnt[g][s] = sum(len(groups[g][2][d]) * cnt[g + 1][s - d] for d in groups[g][2] if d <= s)
        tot += cnt[0][8]
        if cnt[0][8] == 0: stats['no_combination'] += 1; continue
        s = 8; L = [[], [], []]
        for g, (c, mem, cs) in enumerate(groups):
            r = random.randrange(cnt[g][s])
            for d in sorted(cs):
                if d > s: continue
                w = len(cs[d]) * cnt[g + 1][s - d]
                if r < w: break
                r -= w
            if d > 0:
                code = cs[d][r // cnt[g + 1][s - d]]
                R = Rank()
                for w in sorted(code):
                    ww = sum(1 << mem[i] for i in range(len(mem)) if w >> i & 1)
                    if w and R.add(ww): L[c].append(ww)
            s -= d
        M = Model(T3, L)
        stats['kerT_or_dimX' if M.dimX != 14 else M.checks()] += 1
    print('samples %d mean_local_combinations %.1f' % (N, tot / N))
    print(' '.join('%s=%d' % kv for kv in sorted(stats.items())))
main()
