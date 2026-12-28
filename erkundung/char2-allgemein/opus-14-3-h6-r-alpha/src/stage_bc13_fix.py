# Stage B/C for rho' = 1, kappa0 = 13 (profile 14.3, pi' = 2, u = 0), in-part with s slots.
# Thirteen inactive Omega: the support of M (stage A, weight m) plus 13 - m further
# oriented lines (modulo the stabiliser of the support).  Local codes L_c = sum_p L_{c,p}
# contain the group words of M; sum_c dim L_c = 13 + s (s = 0: j = 14, s = 1: j = 13).
# X_in = F2^26 / K, K = (L_0,0) + (0,L_1) + diag(L_2), dim X_in = 14 - s.
# Checks: dim X_in, no zero right, the inactive point tensors have exactly one relation
# (dim B_in = b - 1), K4 (13 cross classes independent modulo B_in), f1.
# Filters (from the inputs, see the report): the colour c_rho of the relation has at least
# six inactive groups (Hilfssatz 2) and dim L_{c_rho} <= 3 + s (Hilfssatz 1, dim G'_c >= 10).
#   nocolour  = no colour can carry the relation (before the codes are chosen),
#   colourcap = the chosen codes leave no admissible colour.
# Environment (defaults = the situation of the report):
#   NIN (13) inactives, RHO (1) required number of point relations, SUML (13 + s) sum_c dim L_c,
#   NOFILTER=1 switches the two filters off (RHO = 0 also switches them off),
#   MAXCOMP limits the completions per support file and STRIDE takes only every STRIDE-th
#   completion (both for the falsified counter-check).
# With NIN=12 RHO=0 SUML=11 the program is stage B/C of opus-14-3-h6-saettigt.
#
# Corrected copy (order opus-14-3-h6-r-alpha) of
# ../../opus-14-3-h6-u-null-gesaettigt-b/src/stage_bc13.py.  Two changes:
#   (1) values in X_in are reduced to the canonical normal form modulo K (all pivot bits of
#       the fully reduced K cleared), not by the leading-bit loop of Rank.red, which stops at
#       the first non-pivot leading bit;
#   (2) the relation test counts point relations per colour (B = B_0 x B_1 x B_2 is an outer
#       direct sum): rho' = sum_c (b'_c - rank_c) must equal RHO.  A relation of the inner
#       sum B^E that is not a point relation of one colour is counted apart ('nondirect').
# BUGGY=1 restores both old behaviours (regression check against the old references).
# PARTS=n PART=i takes only the completions with index = i mod n (stats are additive).
# CAP (default 3 + s) is the bound dim L_c <= CAP of Hilfssatz 1 in the relation colour.
# NOK4=1 drops the K4 test (falsified condition for the counter-check).
# usage: stage_bc13_fix.py S A.txt ...  > models.txt   (stats on stderr)
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from itertools import combinations, combinations_with_replacement as cwr
from collections import Counter
from common import *
NIN = int(os.environ.get('NIN', '13'))
RHO = int(os.environ.get('RHO', '1'))
NOF = os.environ.get('NOFILTER') == '1' or RHO == 0
W = 2 * NIN
MAXC = int(os.environ.get('MAXCOMP', '0'))
STRIDE = int(os.environ.get('STRIDE', '1'))
BUGGY = os.environ.get('BUGGY') == '1'
NOK4 = os.environ.get('NOK4') == '1'
PARTS = int(os.environ.get('PARTS', '1'))
PART = int(os.environ.get('PART', '0'))
def cval(i, c):
    return (1 << 2 * i) if c == 0 else (1 << (2 * i + 1)) if c == 1 else (3 << 2 * i)
def ten(p, v):
    t = 0
    for j in range(3):
        if p >> j & 1: t |= v << (W * j)
    return t
class Rank:
    __slots__ = ('piv', 'r')
    def __init__(s): s.piv = {}; s.r = 0
    def red(s, v):
        piv = s.piv
        while v:
            b = v.bit_length() - 1
            if b not in piv: return v
            v ^= piv[b]
        return 0
    def add(s, v):
        v = s.red(v)
        if v: s.piv[v.bit_length() - 1] = v; s.r += 1; return True
        return False
def nf(piv, v):
    # canonical normal form modulo a fully reduced pivot table
    for b, w in piv.items():
        if v >> b & 1: v ^= w
    return v
def full_reduce(piv):
    for b in sorted(piv):
        for bb in piv:
            if bb != b and piv[bb] >> b & 1: piv[bb] ^= piv[b]
def span(vs):
    s = {0}
    for v in vs: s |= {x ^ v for x in s}
    return s
_ext = {}
def ext_codes(mem, Mw, d):
    key = (tuple(mem), Mw, d)
    if key in _ext: return _ext[key]
    base = frozenset(span([Mw])) if Mw else frozenset([0])
    words = [sum(1 << i for i in sub) for r in range(2, len(mem) + 1) for sub in combinations(mem, r)]
    out = set()
    def rec(cur, start, left):
        if left == 0: out.add(cur); return
        for k in range(start, len(words)):
            w = words[k]
            if w in cur: continue
            new = frozenset(cur | {x ^ w for x in cur})
            if any(bin(x).count('1') == 1 for x in new): continue
            rec(new, k + 1, left - 1)
    rec(base, 0, d)
    res = []
    for code in out:
        R = Rank()
        if Mw: R.add(Mw)
        b = []
        for w in sorted(code):
            if w and R.add(w): b.append(w)
        res.append(b)
    _ext[key] = res
    return res
def check(Tp, L, s):
    kv = [sum(cval(i, c) for i in range(NIN) if w >> i & 1) for c in range(3) for w in L[c]]
    K = Rank()
    for v in kv: K.add(v)
    sumL = sum(len(x) for x in L)
    if K.r != sumL - 1: return 'kerT', None
    if 2 * NIN - K.r != 14 - s: return 'dimX', None  # dim X_in = j = 14 - s
    full_reduce(K.piv)
    red = (lambda v: K.red(v)) if BUGGY else (lambda v: nf(K.piv, v))
    groups = {}
    for c in range(3):
        for p in range(1, 8):
            mem = [i for i in range(NIN) if Tp[i][c] == p]
            if mem: groups[(c, p)] = [red(cval(i, c)) for i in mem]
    gb = {}
    for key, vals in groups.items():
        if any(v == 0 for v in vals): return 'zero', None
        R = Rank(); b = []
        for v in vals:
            if R.add(v): b.append(v)
        gb[key] = b
    bprime = sum(len(b) for b in gb.values())
    R = Rank(); Rc = [Rank() for _ in range(3)]
    for (c, p), b in gb.items():
        for v in b: R.add(ten(p, v)); Rc[c].add(ten(p, v))
    nb = [sum(len(b) for (cc, p), b in gb.items() if cc == c) for c in range(3)]
    crho = [c for c in range(3) if Rc[c].r != nb[c]] + [-1]
    if BUGGY:
        if R.r != bprime - RHO: return 'rel%d' % (bprime - R.r), None
    else:
        rc = sum(nb[c] - Rc[c].r for c in range(3))
        if rc != RHO: return 'relc%d' % rc, None
    nondirect = R.r != bprime - RHO
    cr = 0
    for i in range(NIN):
        if R.add(ten(Tp[i][1], red(cval(i, 0)))): cr += 1
    if nondirect:
        return ('nondirect_K4fail' if cr != NIN else 'nondirect_K4ok'), None
    if cr != NIN and not NOK4: return 'K4', None
    keys = list(gb)
    for a in range(len(keys)):
        for b in range(a + 1, len(keys)):
            Rr = Rank()
            for v in gb[keys[a]] + gb[keys[b]]: Rr.add(v)
            if Rr.r != len(gb[keys[a]]) + len(gb[keys[b]]): return 'f1', None
    return 'ok', (K, gb, crho[0], bprime)
def model_line(m, sidx, eidx, types, K, gb, crho):
    piv = K.piv
    free = [i for i in range(2 * NIN) if i not in piv]
    cx = lambda v: sum(1 << kk for kk, f in enumerate(free) if v >> f & 1)
    parts = [str(m), str(sidx), str(eidx), str(crho)]
    parts.append(' '.join('%d%d' % OTYPES[i] for i in types))
    parts.append(' '.join('%d%d:' % (c, p) + ','.join(str(cx(v)) for v in gb[(c, p)]) for (c, p) in sorted(gb)))
    rd = K.red if BUGGY else (lambda v: nf(piv, v))
    parts.append(' '.join(str(cx(rd(cval(i, 0)))) for i in range(NIN)))
    parts.append(' '.join(str(cx(rd(cval(i, 1)))) for i in range(NIN)))
    return ' | '.join(parts)
def main():
    s = int(sys.argv[1]); target = int(os.environ.get('SUML', str(13 + s)))
    cap = int(os.environ.get('CAP', str(3 + s)))
    total = Counter()
    for fn in sys.argv[2:]:
        lines = [l for l in open(fn) if l.strip()]
        stats = Counter(); m = None; ncomp = 0
        for sidx, line in enumerate(lines):
            ms = [int(x) for x in line.split()]; m = len(ms)
            stab = [T for T in TR if sorted(T[i] for i in ms) == ms]
            exts = set()
            for ext in cwr(range(42), NIN - m):
                exts.add(min(tuple(sorted(T[i] for i in ext)) for T in stab))
            eidx = 0
            for xi, ext in enumerate(sorted(exts)):
                if xi % PARTS != PART: continue
                types = ms + list(ext)
                Tp = [pts3(OTYPES[i]) for i in types]
                LM = [[], [], []]; grp = []; ng = [0, 0, 0]
                for c in range(3):
                    for p in range(1, 8):
                        mem = [i for i in range(NIN) if Tp[i][c] == p]
                        if not mem: continue
                        ng[c] += 1
                        Mw = sum(1 << i for i in mem if i < m)
                        if Mw: LM[c].append(Mw)
                        grp.append((c, p, mem, Mw))
                nc = [len(x) for x in LM]
                # colour of the relation: at least six groups and n_c(M) + extras <= 3 + s
                cand = [c for c in range(3) if NOF or (ng[c] >= 6 and nc[c] <= cap)]
                if not cand: stats['nocolour'] += 1; continue
                need = target - sum(nc)
                if need < 0: stats['needneg'] += 1; continue
                ncomp += 1
                if STRIDE > 1 and ncomp % STRIDE: continue
                stats['completions'] += 1
                if MAXC and stats['completions'] > MAXC: break
                # distribute need extra dimensions over groups
                opts = []
                for gi, (c, p, mem, Mw) in enumerate(grp):
                    o = {}
                    for d in range(1, need + 1):
                        cs = ext_codes(mem, Mw, d)
                        if cs: o[d] = cs
                    opts.append(o)
                def rec(gi, left, chosen):
                    if left == 0:
                        yield list(chosen); return
                    if gi == len(grp): return
                    yield from rec(gi + 1, left, chosen)
                    for d, cs in opts[gi].items():
                        if d > left: continue
                        for b in cs:
                            chosen.append((grp[gi][0], b)); yield from rec(gi + 1, left - d, chosen); chosen.pop()
                for ex in rec(0, need, []):
                    ec = [0, 0, 0]
                    L = [list(x) for x in LM]
                    for (c, b) in ex:
                        L[c] += b; ec[c] += len(b)
                    if not NOF and not any(nc[c] + ec[c] <= cap for c in cand): stats['colourcap'] += 1; continue
                    stats['candidates'] += 1
                    r, data = check(Tp, L, s)
                    stats[r] += 1
                    if r != 'ok': continue
                    K, gb, crho, bprime = data
                    if not NOF and (crho not in cand or len(L[crho]) > cap):
                        stats['relcolour'] += 1; continue
                    stats['models'] += 1
                    print(model_line(m, sidx, eidx, types, K, gb, crho)); eidx += 1
        sys.stderr.write('s=%d m=%d supports=%d %s\n' % (s, m, len(lines), ' '.join('%s=%d' % kv for kv in sorted(stats.items()))))
        total.update(stats)
    sys.stderr.write('total %s\n' % ' '.join('%s=%d' % kv for kv in sorted(total.items())))
main()
