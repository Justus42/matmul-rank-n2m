# Independent second implementation (Python, reusing only ralpha.evaluate, ralpha.Basis and
# ralpha.coset_reps of ../../opus-14-3-h6-r-alpha/src/) of the per-multiset model count of
# enum_models.cpp: for one multiset of oriented line types, all local codes (no weight-1 word,
# 2 dim <= |group|, sum = TOT, dim L_0 <= CAP), all S_P (coset representatives, empty set included),
# checks kerT, wpts, rdim, dimX, wpts, evaluate in the order of kzero.py.  No flag pruning.
# Environment: NIN, R, J.  Input: MODEL lines (kzero.py / enum_models.cpp format) or lines
# "TYPES t1 ... tNIN"; one output line per distinct multiset: "TYPES <sorted indices> models <n>".
import os, sys, ast
from itertools import combinations, product
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', '..', 'opus-14-3-h6-r-alpha', 'src'))
NIN = int(os.environ['NIN']); R = int(os.environ['R']); J = int(os.environ['J'])
TOT = 2 * NIN - J - R; CAP = 16 - J - R
os.environ['TOT'] = str(TOT)
import ralpha as ra
from common import OTYPES, pts3
ra.NIN = NIN; ra.R = R; ra.J = J; ra.TOT = TOT; ra.W = 2 * NIN
def weight(x): return bin(x).count('1')
def codes(mem, d):
    # all d-dimensional codes on the members mem without weight-1 word (as sets of words)
    if 2 * d > len(mem): return []
    words = [sum(1 << i for i in sub) for r in range(2, len(mem) + 1) for sub in combinations(mem, r)]
    out = set()
    def rec(span, start, left):
        if left == 0: out.add(span); return
        for k in range(start, len(words)):
            w = words[k]
            if w in span: continue
            new = frozenset(span | {x ^ w for x in span})
            if any(weight(x) == 1 for x in new): continue
            rec(new, k + 1, left - 1)
    rec(frozenset([0]), 0, d)
    res = []
    for sp in out:
        B = ra.Basis(); b = []
        for w in sorted(sp):
            if w and B.add(w): b.append(w)
        res.append(b)
    return res
def count(types):
    Tp = [pts3(OTYPES[t]) for t in types]
    pts = sorted(set(t[0] for t in Tp))
    if len(pts) < 6: return 0
    grp = []
    for c in range(3):
        for p in range(1, 8):
            mem = [i for i in range(NIN) if Tp[i][c] == p]
            if mem: grp.append((c, p, mem))
    n = 0
    def rec(gi, left, L):
        nonlocal n
        if gi == len(grp):
            if left: return
            if len(L[0]) > CAP: return
            Kl = ra.Basis()
            for cc in range(3):
                for w in L[cc]: Kl.add(sum(ra.cval(i, cc) for i in range(NIN) if w >> i & 1))
            if Kl.r != TOT: return
            opts = []
            for p in pts:
                mem = [i for i in range(NIN) if Tp[i][0] == p]
                code = [w for w in L[0] if w & sum(1 << i for i in mem)]
                opts.append([(p, s, Kl.red(sum(ra.cval(i, 0) for i in range(NIN) if s >> i & 1))) for s in ra.coset_reps(mem, code)])
            for choice in product(*opts):
                if sum(1 for (p, s, v) in choice if v) < 6: continue
                rav = []
                for t in range(3):
                    v = 0
                    for (p, s, rv) in choice:
                        if p >> t & 1: v ^= rv
                    rav.append(v)
                if ra.rank(rav) != R: continue
                K = Kl.copy()
                for v in rav: K.add(v)
                if 2 * NIN - K.r != J: continue
                if sum(1 for (p, s, rv) in choice if K.red(rv)) < 6: continue
                if ra.evaluate(Tp, K, [0]) == 'ok': n += 1
            return
        c, p, mem = grp[gi]
        rec(gi + 1, left, L)
        for d in range(1, left + 1):
            if c == 0 and len(L[0]) + d > CAP: break
            for b in codes(mem, d):
                L2 = [list(x) for x in L]; L2[c] += b
                rec(gi + 1, left - d, L2)
    rec(0, TOT, [[], [], []])
    return n
seen = set()
for line in open(sys.argv[1]):
    if line.startswith('MODEL'):
        types = ast.literal_eval(line[line.index('['):line.index(']') + 1])
        types = sorted(OTYPES.index(tuple(t)) for t in types)
    elif line.startswith('TYPES'):
        types = sorted(int(x) for x in line.split()[1:NIN + 1])
    else:
        continue
    key = tuple(types)
    if key in seen: continue
    seen.add(key)
    print('TYPES %s models %d' % (' '.join(map(str, key)), count(list(key))))
    sys.stdout.flush()
