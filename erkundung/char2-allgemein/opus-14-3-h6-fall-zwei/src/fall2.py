# Fall II, j = 13, slackS = 0 (row (12,1,1,II,13); report section 5): inactive models with K = K_loc (e = 0) and one
# extra value s1 in group (c, P1) of the relation colour c (s1 in X_in, not in W^in_{c,P1}).
# The point relation: sum_{P != P1} P (x) Theta(1_{S_P}) + P1 (x) s1 = 0 in A (x) X_in.
# Conditions: r_alpha in K_loc for alpha(P1) = 0, s1 = Theta(r_alpha1) for alpha1(P1) = 1,
# s1 not in W^in_{c,P1}; then exactly one point relation (colour c), direct, K4, f1, no zero value.
# Filters: Hilfssatz 2 (w_P != 0 at >= 6 points), Hilfssatz 1 (dim L_c <= CAP = 4).
# Output: brent model lines (X = X_in + <z>, z = bit 13) for every slot position (cs, ps) allowed by
# Hilfssatz 1 (dim G'_c = kappa0 - dim L_c + 1 + [cs = c] >= 10).
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', '..', 'opus-14-3-h6-r-alpha', 'src'))
from itertools import combinations_with_replacement as cwr
from collections import Counter
from common import *
import ralpha as ra
NIN = int(os.environ.get('NIN', '12')); J = int(os.environ.get('J', '13'))
TOT = int(os.environ.get('TOT', str(2 * NIN - J + 1)))
CAP = int(os.environ.get('CAP', '4'))
WMIN = int(os.environ.get('WMIN', '5'))
NA = int(os.environ.get('NA', '2'))  # number of alpha with alpha(P1) = 0 imposed (2 = all; fewer: falsified)
PARTS = int(os.environ.get('PARTS', '1')); PART = int(os.environ.get('PART', '0'))
ra.NIN = NIN; ra.W = 2 * NIN; ra.TOT = TOT; ra.J = J
cval, ten, Basis, rank = ra.cval, ra.ten, ra.Basis, ra.rank
def evaluate(Tp, K, c, P1, s1):
    red = K.red
    gb = {}; per = [0, 0, 0]; Rt = Basis(); bprime = 0; inner = 0
    for cc in range(3):
        Rc = Basis(); nb = 0
        for p in range(1, 8):
            mem = [i for i in range(NIN) if Tp[i][cc] == p]
            vals = [red(cval(i, cc)) for i in mem]
            if any(v == 0 for v in vals): return 'zero'
            B = Basis(); b = []
            for v in vals:
                if B.add(v): b.append(v)
            inner += len(b)
            if cc == c and p == P1:
                if not B.add(s1): return 's1in'
                b.append(s1)
            if not b: continue
            gb[(cc, p)] = b; nb += len(b)
            for v in b: Rc.add(ten(p, v)); Rt.add(ten(p, v))
        per[cc] = nb - Rc.r; bprime += nb
    if inner != 3 * NIN - TOT: return 'locrel'
    if per[c] != 1 or sum(per) != 1: return 'relc%d' % sum(per)
    if Rt.r != bprime - 1: return 'nondirect'
    for i in range(NIN):
        if not Rt.add(ten(Tp[i][1], red(cval(i, 0)))): return 'K4'
    keys = list(gb)
    for a in range(len(keys)):
        for b in range(a + 1, len(keys)):
            if rank(gb[keys[a]] + gb[keys[b]]) != len(gb[keys[a]]) + len(gb[keys[b]]): return 'f1'
    return 'ok'
def kernel(cols, nbits):
    # cols: list of ints (images of the basis vectors); returns a basis of the kernel as bitmasks over cols
    piv = {}; out = []
    for k, v in enumerate(cols):
        tag = 1 << k
        while v:
            b = v.bit_length() - 1
            if b not in piv: piv[b] = (v, tag); break
            v ^= piv[b][0]; tag ^= piv[b][1]
        if not v: out.append(tag)
    return out
def candidate(Tp, L, cand, st, out, tag, types):
    Kl = Basis()
    for cc in range(3):
        for w in L[cc]: Kl.add(sum(cval(i, cc) for i in range(NIN) if w >> i & 1))
    if Kl.r != TOT - 1: st['kerT'] += 1; return
    if 2 * NIN - Kl.r != J: st['dimX'] += 1; return
    nonpiv = [b for b in range(2 * NIN) if b not in Kl.piv]
    pos = {b: k for k, b in enumerate(nonpiv)}
    for c in cand:
        for P1 in range(1, 8):
            # variables: complement basis of F^{(c,P)} modulo L_{c,P}, P != P1
            var = []  # (P, vector in colour-c coordinates, reduced)
            for p in range(1, 8):
                if p == P1: continue
                mem = [i for i in range(NIN) if Tp[i][c] == p]
                if not mem: continue
                Lb = Basis()
                for w in L[c]:
                    if w & sum(1 << i for i in mem): Lb.add(w)
                # complement: unit vectors e_i that are not pivots of the fully reduced code
                piv_bits = set(Lb.piv)
                for i in mem:
                    if i not in piv_bits:
                        var.append((p, Kl.red(cval(i, c))))
            alph = [a for a in range(1, 8) if bin(a & P1).count('1') % 2 == 0]  # alpha(P1) = 0
            a2 = [alph[0], alph[1]][:NA]
            W2 = 2 * NIN
            cols = []
            for (p, rv) in var:
                v = 0
                for t, a in enumerate(a2):
                    if bin(a & p).count('1') % 2: v ^= rv << (W2 * t)
                cols.append(v)
            ker = kernel(cols, 2 * W2)
            a1 = [a for a in range(1, 8) if bin(a & P1).count('1') % 2 == 1][0]
            st['P1'] += 1
            if len(ker) > 14: st['bigker'] += 1; continue
            # enumerate kernel
            cur = 0; n = len(ker)
            for g in range(1 << n):
                if g:
                    cur ^= ker[(g & -g).bit_length() - 1]
                # w_P for P != P1
                wP = {}
                for k, (p, rv) in enumerate(var):
                    if cur >> k & 1: wP[p] = wP.get(p, 0) ^ rv
                nz = sum(1 for p in wP if wP[p])
                if nz < WMIN: st['wpts'] += 1; continue
                s1 = 0
                for p, v in wP.items():
                    if bin(a1 & p).count('1') % 2: s1 ^= v
                if s1 == 0: st['s1zero'] += 1; continue
                res = evaluate(Tp, Kl, c, P1, s1)
                st[res] += 1
                if res == 'ok':
                    out.append((c, P1, s1, Kl, pos))
def coord(K, pos, v):
    v = K.red(v); return sum(1 << pos[b] for b in pos if v >> b & 1)
def emit(Tp, types, L, c, P1, s1, K, pos, tag):
    lines = []
    for cs in range(3):
        if NIN - len(L[c]) + 1 + (1 if cs == c else 0) < 10: continue
        for ps in range(1, 8):
            groups = []
            for cc in range(3):
                for p in range(1, 8):
                    mem = [i for i in range(NIN) if Tp[i][cc] == p]
                    B = Basis(); b = []
                    for i in mem:
                        v = coord(K, pos, cval(i, cc))
                        if B.add(v): b.append(v)
                    if cc == c and p == P1: b.append(coord(K, pos, s1))
                    if cc == cs and p == ps: b.append(1 << 13)
                    if b: groups.append('%d%d:%s' % (cc, p, ','.join(map(str, b))))
            lines.append('%d | %d | %d%d%d%d | %s | %s | %s | %s' % (tag[0], tag[1], c, P1, cs, ps, ' '.join('%d%d' % OTYPES[t] for t in types), ' '.join(groups), ' '.join(str(coord(K, pos, cval(i, 0))) for i in range(NIN)), ' '.join(str(coord(K, pos, cval(i, 1))) for i in range(NIN))))
    return lines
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
                cand = [c for c in range(3) if ng[c] >= 5 and nc[c] <= CAP]
                if not cand: st['nocolour'] += 1; continue
                need = TOT - sum(nc)
                if need < 0: st['needneg'] += 1; continue
                st['completions'] += 1
                opts = []
                for gi, (c, p, mem, Mw) in enumerate(grp):
                    o = {}
                    for d in range(1, need + 1):
                        cs = ra.ext_codes(mem, Mw, d)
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
                    cc = [c for c in cand if len(L[c]) <= CAP]
                    if not cc: st['colourcap'] += 1; continue
                    st['candidates'] += 1
                    out = []
                    candidate(Tp, L, cc, st, out, (m, sidx, xi), types)
                    for (c, P1, s1, K, pos) in out:
                        st['models'] += 1
                        for l in emit(Tp, types, L, c, P1, s1, K, pos, (m, sidx)): print(l)
        sys.stderr.write('NIN=%d J=%d TOT=%d CAP=%d m=%s supports=%d %s\n' % (NIN, J, TOT, CAP, m, len(lines), ' '.join('%s=%d' % kv for kv in sorted(st.items()))))
        total.update(st)
    sys.stderr.write('total %s\n' % ' '.join('%s=%d' % kv for kv in sorted(total.items())))
if __name__ == '__main__':
    main()
