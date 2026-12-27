# Stage B/C, general form: complete the supports of stage A (the unique group
# relation M, weight m) to N inactive Omega and build all inactive models with
# sum_c dim L_c = LTOT (M in all three colours plus further local words).
# Every local code L_{c,p} contains the group word of M and has no word of weight one.
# Checks (model_g.analyse): dim X (= DIMX), no zero right, point relations per colour,
# B^E direct across colours, K4, f1, saturation W'_{c,p} = W_{c,p}.
#
# Mode rho0: no point relation allowed (reproduces ../opus-14-3-h6-saettigt, N = 12,
#   LTOT = 11).
# Mode rho1 (kappa0 = 13, rho' = 1, j = 14; N = 13, LTOT = 13): exactly one point
#   relation, in a colour c_rho with n_{c_rho}(M) = 3; L_{c_rho} consists of the group
#   words of M only; the further words lie in the other two colours c', c''; at least
#   MINPTS points occur in colour c_rho.  Two-colour filter (report section 3.3): a point
#   relation in c_rho needs dim(L_c' cap L_c'') >= 4 (M and three two-colour relations).
#   The further words are added one at a time by depth-first search; a branch is cut
#   when the filter can no longer be reached (every word raises the intersection by at
#   most one).  Further checks w_{c_rho} = 7 and the support of the point relation.
# Mode rho1s (same with one missing pure path, j = 13, X_in = F2^13; LTOT = 14): the
#   point relation lies among the inactive groups, n_{c_rho}(M) in {3, 4},
#   dim L_{c_rho} <= 4, further words also in c_rho up to that bound; no saturation
#   check and no w-filter (both would need the missing path).
# Mode rho1full: as rho1 without the two-colour filter: every candidate is built and
#   checked in full; the dimension of L_c' cap L_c'' is counted as inter<d>.
# Environment TWOCOL (default 4): bound of the two-colour filter (for counter-checks).
# The colour c_rho (-1 in mode rho0) is the first field of an output model line.
# usage: stage_bcg.py MODE N LTOT MINPTS A9.txt ... > models.txt   (stats on stderr)
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from itertools import combinations, combinations_with_replacement as cwr, product
from collections import Counter
from common import *
from model_g import *
from gf2 import rank

def span(vs):
    s = {0}
    for v in vs:
        s |= {x ^ v for x in s}
    return s

def ext_codes(mem, Mw, d):
    """all codes <Mw> + d new dimensions inside F2^mem without weight-one words;
    returned as tuples of further basis words (modulo <Mw>)"""
    base = frozenset(span([Mw]) if Mw else {0})
    words = [sum(1 << i for i in sub) for r in range(2, len(mem) + 1) for sub in combinations(mem, r)]
    out = set()
    def rec(cur, start, left):
        if left == 0:
            out.add(cur); return
        for k in range(start, len(words)):
            w = words[k]
            if w in cur: continue
            new = cur | {x ^ w for x in cur}
            if any(bin(x).count('1') == 1 for x in new): continue
            rec(frozenset(new), k + 1, left - 1)
    rec(base, 0, d)
    res = []
    for code in sorted(out, key=lambda c: sorted(c)):
        e = Ech()
        if Mw: e.add(Mw)
        b = []
        for w in sorted(code):
            if w and e.add(w): b.append(w)
        res.append(tuple(b))
    return res

def compositions(total, parts):
    if parts == 0:
        if total == 0: yield ()
        return
    for k in range(total + 1):
        for rest in compositions(total - k, parts - 1):
            yield (k,) + rest

def model_line(crho, m, sidx, eidx, types, mod, info):
    parts = [str(crho), str(m), str(sidx), str(eidx)]
    parts.append(' '.join('%d%d' % OTYPES[i] for i in types))
    parts.append(' '.join('%d%d:' % k + ','.join(str(v) for v in info['groups'][k]) for k in sorted(info['groups'])))
    parts.append(' '.join(str(info['vals'][i][0]) for i in range(mod.n)))
    parts.append(' '.join(str(info['vals'][i][1]) for i in range(mod.n)))
    return ' | '.join(parts)

NEED = int(os.environ.get('TWOCOL', '4'))

def main():
    mode, N, LTOT, MINPTS = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4])
    total = Counter()
    for fn in sys.argv[5:]:
        lines = [l for l in open(fn) if l.strip()]
        stats = Counter(); m = None
        for sidx, line in enumerate(lines):
            ms = [int(x) for x in line.split()]
            m = len(ms)
            if N - m < 0: continue
            stab = [T for T in TR if sorted(T[i] for i in ms) == ms]
            exts = set()
            for ext in cwr(range(42), N - m):
                exts.add(min(tuple(sorted(T[i] for i in ext)) for T in stab))
            eidx = 0
            for ext in sorted(exts):
                types = ms + list(ext)
                Tp = [pts3(OTYPES[i]) for i in types]
                grp = []
                LM = [[], [], []]; nM = [0, 0, 0]
                for c in range(3):
                    for p in range(1, 8):
                        mem = [i for i in range(N) if Tp[i][c] == p]
                        if not mem: continue
                        Mw = sum(1 << i for i in mem if i < m)
                        if Mw: LM[c].append(Mw); nM[c] += 1
                        grp.append((c, p, mem, Mw))
                extra = LTOT - sum(nM)
                if extra < 0: stats['extra<0'] += 1; continue
                if mode == 'rho0': crhos = [None]
                elif mode in ('rho1', 'rho1full'): crhos = [c for c in range(3) if nM[c] == 3]
                else: crhos = [c for c in range(3) if nM[c] in (3, 4)]
                DIMX = 13 if mode == 'rho1s' else 14
                for crho in crhos:
                    if crho is not None:
                        npts = len({Tp[i][crho] for i in range(N)})
                        if npts < MINPTS: stats['minpts'] += 1; continue
                    # further words: first in the two colours other than c_rho (they
                    # decide the two-colour filter), then (mode rho1s) in c_rho itself
                    elig = [g for g in grp if g[0] != crho]
                    eligr = [g for g in grp if g[0] == crho] if mode == 'rho1s' else []
                    capr = min(4 - nM[crho], extra) if mode == 'rho1s' else 0
                    def ext_lists(groups, comp):
                        lists = []
                        for gi, d in enumerate(comp):
                            if d:
                                c, p, mem, Mw = groups[gi]
                                if len(mem) < 2: return None
                                key = (c, p, d)
                                if key not in cache: cache[key] = ext_codes(mem, Mw, d)
                                if not cache[key]: return None
                                lists.append([(c, b) for b in cache[key]])
                        return lists
                    cache = {}
                    def choices():
                        for er in range(0, capr + 1):
                            eo = extra - er
                            for comp in compositions(eo, len(elig)):
                                lo = ext_lists(elig, comp)
                                if lo is None: continue
                                for cho in product(*lo):
                                    L = [list(x) for x in LM]
                                    for (c, b) in cho: L[c].extend(b)
                                    if crho is not None:
                                        o = [c for c in range(3) if c != crho]
                                        stats['inter%d' % (rank(L[o[0]]) + rank(L[o[1]]) - rank(L[o[0]] + L[o[1]]))] += 1
                                    for compr in compositions(er, len(eligr)):
                                        lr = ext_lists(eligr, compr)
                                        if lr is None: continue
                                        for chr_ in product(*lr):
                                            L2 = [list(x) for x in L]
                                            for (c, b) in chr_: L2[c].extend(b)
                                            yield L2
                    def choices_dfs():
                        # words in the other two colours, added one at a time; each must
                        # raise dim(L_c' cap L_c''), which has to reach 4 (two-colour filter)
                        o = [c for c in range(3) if c != crho]
                        cand = []
                        for (c, p, mem, Mw) in elig:
                            for r in range(2, len(mem) + 1):
                                for sub in combinations(mem, r):
                                    cand.append((c, p, sum(1 << i for i in sub)))
                        def inter(L):
                            return rank(L[o[0]]) + rank(L[o[1]]) - rank(L[o[0]] + L[o[1]])
                        def group_ok(L, c, p, mem):
                            ws = [w for w in L[c] if all(Tp[i][c] == p for i in range(N) if w >> i & 1)]
                            sp = span(ws)
                            return all(bin(x).count('1') != 1 for x in sp)
                        memof = {(c, p): mem for (c, p, mem, Mw) in grp}
                        def rec(L, start, used, cur):
                            if cur >= NEED:
                                yield L, used
                            if used == extra: return

                            for k in range(start, len(cand)):
                                c, p, w = cand[k]
                                if rank(L[c] + [w]) == rank(L[c]): continue
                                L2 = [list(x) for x in L]; L2[c].append(w)
                                if not group_ok(L2, c, p, memof[c, p]): continue
                                ni = inter(L2)
                                if ni < NEED and ni + (extra - used - 1) < NEED:
                                    stats['twocol'] += 1; continue
                                yield from rec(L2, k + 1, used + 1, ni)
                        start = [list(x) for x in LM]
                        i0 = inter(start)
                        for L, used in rec(start, 0, 0, i0):
                            er = extra - used
                            if er > capr: continue
                            for compr in compositions(er, len(eligr)):
                                lr = ext_lists(eligr, compr)
                                if lr is None: continue
                                for chr_ in product(*lr):
                                    L2 = [list(x) for x in L]
                                    for (c, b) in chr_: L2[c].extend(b)
                                    yield L2
                    if True:
                        for L in (choices() if crho is None or mode == 'rho1full' else choices_dfs()):
                            mod = ModelG(Tp, L)
                            stats['candidates'] += 1
                            if mod.dimX != DIMX: stats['dimX'] += 1; continue
                            r, info = analyse(mod, crho, sat=(mode != 'rho1s'))
                            if r == 'ok' and mode in ('rho1', 'rho1full'):
                                if info['w'][crho] != 7: r = 'w_rho'
                                elif point_relation_support(info, crho) < MINPTS: r = 'relsupp'
                            stats[r] += 1
                            if crho is not None and info is not None and 'rel' in info:
                                rl = info['rel']
                                stats['relprof_%d%d' % (rl[crho], max(rl[c] for c in range(3) if c != crho))] += 1
                            if r != 'ok': continue
                            print(model_line(-1 if crho is None else crho, m, sidx, eidx, types, mod, info))
                            eidx += 1
        sys.stderr.write('m=%d supports=%d %s\n' % (m, len(lines), ' '.join('%s=%d' % kv for kv in sorted(stats.items()))))
        sys.stderr.flush()
        total.update(stats)
    sys.stderr.write('total %s\n' % ' '.join('%s=%d' % kv for kv in sorted(total.items())))

if __name__ == '__main__':
    main()
