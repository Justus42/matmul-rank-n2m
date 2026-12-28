# Inactive models in A (x) X_in with the exact kernel K = K_loc + <r_alpha> (OGL Lemma K).
# Situation: u = 0, rho' = 1, Fall I, slackS = 0, k = 1 (ker T = <M>, M from stage A),
# kappa0 = NIN inactives, r = R, j = J = dim X_in, Tot = TOT = sum_c dim L_c.
#   X_in = F2^(2 kappa0) / K,  K_loc = (L_0,0) + (0,L_1) + diag(L_2),
#   K = K_loc + < r_alpha : alpha in A* >,  r_alpha = sum_P alpha(P) * (colour-c vector of S_P),
#   S_P a set of members of the group (c, P) of the relation colour c with w_P = sum_{S_P} values.
# For R = 0 no S is chosen and K = K_loc (then the relation must already hold modulo K_loc).
# Checks per candidate (lines, codes, relation colour, S):
#   kerT    dim K_loc = TOT - 1 (dim ker T = 1),
#   rdim    dim K / K_loc = R (Lemma K (3)),
#   dimX    dim X_in = J,
#   locrel  no local relation beyond L (b'_in = 3 kappa0 - TOT, Lemma G (1)),
#   zero    no inactive value is zero,
#   wpts    w_P != 0 at >= 6 points (Hilfssatz 2), only for R >= 1,
#   relc    exactly one point relation, counted per colour (B outer direct sum),
#   nondirect  B_in^E not direct (a relation across colours),
#   K4      the kappa0 cross classes q_i (x) a_i independent modulo B_in^E,
#   f1      two groups never share a value direction (pairwise independent group spaces).
# Filters (inputs, see the report): the relation colour has >= 6 inactive groups (Hilfssatz 2,
# Fall I) and dim L_c <= CAP (Hilfssatz 1, CAP = 16 - j + k - e).
# Environment: NIN, R, J, TOT, CAP; NOFILTER=1 drops both filters; PARTS, PART split the
# completions; NOK4=1 drops K4 (falsified condition); NOREL=1 asks for no point relation at all
# (RHO = 0, falsified condition); RFREE=1 accepts any dim K/K_loc >= 1 (falsified); WMIN (default 6) is the number of points in Hilfssatz 2.
# usage: ralpha.py A.txt ...   > models.txt   (stats on stderr)
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from itertools import combinations, combinations_with_replacement as cwr, product
from collections import Counter
from common import *
NIN = int(os.environ.get('NIN', '12'))
R = int(os.environ.get('R', '0'))
J = int(os.environ.get('J', '12'))
TOT = int(os.environ.get('TOT', str(2 * NIN - J + 1 - R)))
CAP = int(os.environ.get('CAP', str(16 - J + 1 - R)))
NOF = os.environ.get('NOFILTER') == '1'
NOK4 = os.environ.get('NOK4') == '1'
RHO = 0 if os.environ.get('NOREL') == '1' else 1
RFREE = os.environ.get('RFREE') == '1'
WMIN = int(os.environ.get('WMIN', '6'))
PARTS = int(os.environ.get('PARTS', '1'))
PART = int(os.environ.get('PART', '0'))
W = 2 * NIN
def cval(i, c):
    return (1 << 2 * i) if c == 0 else (1 << (2 * i + 1)) if c == 1 else (3 << 2 * i)
def ten(p, v):
    t = 0
    for j in range(3):
        if p >> j & 1: t |= v << (W * j)
    return t
class Basis:
    # echelon basis by leading bit; red() gives the canonical form once full() was called
    __slots__ = ('piv', 'r')
    def __init__(s): s.piv = {}; s.r = 0
    def red(s, v):
        piv = s.piv
        while v:
            b = v.bit_length() - 1
            if b not in piv: break
            v ^= piv[b]
        # clear the remaining pivot bits below the leading bit
        out = 0
        while v:
            b = v.bit_length() - 1
            if b in piv: v ^= piv[b]
            else: out |= 1 << b; v ^= 1 << b
        return out
    def add(s, v):
        v = s.red(v)
        if v:
            b = v.bit_length() - 1
            for bb in list(s.piv):
                if s.piv[bb] >> b & 1: s.piv[bb] ^= v
            s.piv[b] = v; s.r += 1; return True
        return False
    def copy(s):
        t = Basis(); t.piv = dict(s.piv); t.r = s.r; return t
def rank(vs):
    B = Basis()
    for v in vs: B.add(v)
    return B.r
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
        B = Basis(); b = []
        if Mw: B.add(Mw)
        for w in sorted(code):
            if w and B.add(w): b.append(w)
        res.append(b)
    _ext[key] = res
    return res
def coset_reps(mem, code):
    # one representative of every coset of F2^mem modulo the code (code words as masks)
    C = span(code)
    seen = set(); reps = []
    for k in range(1 << len(mem)):
        v = sum(1 << mem[t] for t in range(len(mem)) if k >> t & 1)
        if v in seen: continue
        reps.append(v)
        seen |= {v ^ x for x in C}
    return reps
LAST = {}
def evaluate(Tp, K, cs):
    # K: Basis of the kernel (full form).  Returns 'ok' or a failure name.
    red = K.red
    gb = {}; per = [0, 0, 0]; Rt = Basis(); bprime = 0
    for cc in range(3):
        Rc = Basis(); nb = 0
        for p in range(1, 8):
            mem = [i for i in range(NIN) if Tp[i][cc] == p]
            if not mem: continue
            vals = [red(cval(i, cc)) for i in mem]
            if any(v == 0 for v in vals): return 'zero'
            B = Basis(); b = []
            for v in vals:
                if B.add(v): b.append(v)
            gb[(cc, p)] = b; nb += len(b)
            for v in b: Rc.add(ten(p, v)); Rt.add(ten(p, v))
        per[cc] = nb - Rc.r; bprime += nb
    LAST['per'] = list(per)
    if bprime != 3 * NIN - TOT: return 'locrel'
    if sum(per) != RHO: return 'relc%d' % sum(per)
    if RHO and not any(per[c] == 1 for c in cs): return 'relcolour'
    if Rt.r != bprime - RHO: return 'nondirect'
    cr = 0
    for i in range(NIN):
        if Rt.add(ten(Tp[i][1], red(cval(i, 0)))): cr += 1
    if cr != NIN and not NOK4: return 'K4'
    keys = list(gb)
    for a in range(len(keys)):
        for b in range(a + 1, len(keys)):
            if rank(gb[keys[a]] + gb[keys[b]]) != len(gb[keys[a]]) + len(gb[keys[b]]): return 'f1'
    return 'ok'
def candidate(Tp, L, cand, st, out, tag):
    Kl = Basis()
    for cc in range(3):
        for w in L[cc]:
            Kl.add(sum(cval(i, cc) for i in range(NIN) if w >> i & 1))
    if Kl.r != TOT - 1: st['kerT'] += 1; return
    if W - Kl.r - R != J: st['dimX'] += 1; return
    if R == 0:
        res = evaluate(Tp, Kl, cand)
        st[res] += 1
        if res == 'ok': out.append((tag, -1, None))
        return
    for c in cand:
        # relation colour c: choose S_P modulo L_{c,P} for every group (c, P)
        groups = []
        for p in range(1, 8):
            mem = [i for i in range(NIN) if Tp[i][c] == p]
            if not mem: continue
            code = [w for w in L[c] if w & sum(1 << i for i in mem)]
            groups.append((p, mem, coset_reps(mem, code)))
        # r_alpha modulo K_loc is linear in S: precompute the reduced colour-c vector of each S_P
        opts = []
        for p, mem, reps in groups:
            opts.append([(p, s, Kl.red(sum(cval(i, c) for i in range(NIN) if s >> i & 1))) for s in reps])
        st['groups_c'] += 1
        for choice in product(*opts):
            nz = sum(1 for (p, s, v) in choice if v)
            if not NOF and nz < WMIN: st['wpts'] += 1; continue
            ra = []
            for t in range(3):
                v = 0
                for (p, s, rv) in choice:
                    if p >> t & 1: v ^= rv
                ra.append(v)
            if rank(ra) != R and not (RFREE and rank(ra) > 0): st['rdim'] += 1; continue
            K = Kl.copy()
            for v in ra: K.add(v)
            # w_P != 0 in X_in at >= 6 points
            wn = sum(1 for (p, s, rv) in choice if K.red(rv))
            if not NOF and wn < WMIN: st['wpts'] += 1; continue
            res = evaluate(Tp, K, [c])
            st[res] += 1
            if res == 'ok': out.append((tag, c, tuple(s for (p, s, v) in choice)))
def main():
    total = Counter()
    for fn in sys.argv[1:]:
        lines = [l for l in open(fn) if l.strip()]
        st = Counter(); m = None
        for sidx, line in enumerate(lines):
            ms = [int(x) for x in line.split()]; m = len(ms)
            if m > NIN: continue
            stab = [T for T in TR if sorted(T[i] for i in ms) == ms]
            exts = set()
            for ext in cwr(range(42), NIN - m):
                exts.add(min(tuple(sorted(T[i] for i in ext)) for T in stab))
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
                cand = [c for c in range(3) if NOF or (ng[c] >= 6 and nc[c] <= CAP)]
                if not cand: st['nocolour'] += 1; continue
                need = TOT - sum(nc)
                if need < 0: st['needneg'] += 1; continue
                st['completions'] += 1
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
                    L = [list(x) for x in LM]
                    for (c, b) in ex: L[c] += b
                    cc = [c for c in cand if NOF or len(L[c]) <= CAP]
                    if not cc: st['colourcap'] += 1; continue
                    st['candidates'] += 1
                    out = []
                    candidate(Tp, L, cc, st, out, (m, sidx, xi))
                    for (tag, c, S) in out:
                        st['models'] += 1
                        print('%d %d %d | %s | c=%d | L=%s | S=%s' % (tag + (' '.join('%d%d' % OTYPES[i] for i in types), c, L, S)))
        sys.stderr.write('NIN=%d R=%d J=%d TOT=%d CAP=%d m=%s supports=%d %s\n' % (NIN, R, J, TOT, CAP, m, len(lines), ' '.join('%s=%d' % kv for kv in sorted(st.items()))))
        total.update(st)
    sys.stderr.write('total %s\n' % ' '.join('%s=%d' % kv for kv in sorted(total.items())))
if __name__ == '__main__':
    main()
