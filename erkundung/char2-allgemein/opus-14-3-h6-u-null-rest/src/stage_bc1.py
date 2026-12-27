# Stage B/C for s_* = 1: complete the supports of stage A to twelve inactive Omega and
# build all inactive models of the saturated H6 situation with j = 13, b = 24
# (kappa0 = 12, rho' = 0, one missing pure path).
#
# As in ../opus-14-3-h6-saettigt/src/stage_bc.py, a model is the list of twelve oriented
# lines together with the local codes L_c = sum_p L_{c,p}.  X_in = F2^24 / K with
# K = (L_0, 0) + (0, L_1) + diag(L_2).  Now sum_c dim L_c = 36 - 24 = 12, so
# 12 - sum_c n_c further local words are added (one or two; zero if sum_c n_c = 12).
# Every local code L_{c,p} is a subspace of F2^{members of (c,p)} containing the group
# word of M and without words of weight one.  Two further words may lie in one group
# (a two-dimensional extension) or in two different groups.
# Checks: dim X_in = 13 (so L_0 cap L_1 cap L_2 = <M>), no zero right, the inactive
# pure tensors are direct (dimension 24), K4 (rank 12 modulo them), f1.
# The missing path p_* (x) z (z outside X_in) is added later by brent1.cpp; it changes
# none of these checks (z is a new direction).
# usage: stage_bc1.py A9.txt A10.txt A11.txt A12.txt > models1.txt   (stats on stderr)
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from itertools import combinations, combinations_with_replacement as cwr
from collections import Counter
from common import *
from model import *

NINACT = 12

def model_line(m, sidx, eidx, types, mod):
    free = [i for i in range(24) if i not in mod.K]
    cx = lambda v: sum(1 << kk for kk, f in enumerate(free) if v >> f & 1)
    parts = [str(m), str(sidx), str(eidx)]
    parts.append(' '.join('%d%d' % OTYPES[i] for i in types))
    gl = []
    for (c, p) in sorted(mod.groups):
        gl.append('%d%d:' % (c, p) + ','.join(str(cx(v)) for v in mod.gbasis((c, p))))
    parts.append(' '.join(gl))
    parts.append(' '.join(str(cx(mod.x(i))) for i in range(NINACT)))
    parts.append(' '.join(str(cx(mod.y(i))) for i in range(NINACT)))
    return ' | '.join(parts)

def span(vs):
    s = {0}
    for v in vs:
        s |= {x ^ v for x in s}
    return s

def ext_codes(mem, Mw, d):
    """All codes L_{c,p} = <Mw> + (d new dimensions) inside F2^mem, without weight-one
    words, returned as frozensets (the whole code).  Mw may be 0 (group not met by M)."""
    base = span([Mw]) if Mw else {0}
    words = [sum(1 << i for i in sub) for r in range(2, len(mem) + 1) for sub in combinations(mem, r)]
    out = set()
    def rec(cur, start, left):
        if left == 0:
            out.add(frozenset(cur)); return
        for k in range(start, len(words)):
            w = words[k]
            if w in cur: continue
            new = cur | {x ^ w for x in cur}
            if any(bin(x).count('1') == 1 for x in new): continue
            rec(new, k + 1, left - 1)
    rec(frozenset(base), 0, d)
    return out

def basis_of(code, Mw):
    """basis of code modulo <Mw> (any complement), as a list of words"""
    piv = Rank()
    if Mw: piv.add(Mw)
    out = []
    for w in sorted(code):
        if w and piv.add(w): out.append(w)
    return out

def main():
    total = Counter()
    for fn in sys.argv[1:]:
        lines = [l for l in open(fn) if l.strip()]
        stats = Counter()
        m = None
        for sidx, line in enumerate(lines):
            ms = [int(x) for x in line.split()]
            m = len(ms)
            stab = [T for T in TR if sorted(T[i] for i in ms) == ms]
            exts = set()
            for ext in cwr(range(42), NINACT - m):
                exts.add(min(tuple(sorted(T[i] for i in ext)) for T in stab))
            eidx = 0
            for ext in sorted(exts):
                types = ms + list(ext)
                Tp = [pts3(OTYPES[i]) for i in types]
                LM = [[], [], []]
                grp = []
                for c in range(3):
                    for p in range(1, 8):
                        mem = [i for i in range(NINACT) if Tp[i][c] == p]
                        if not mem: continue
                        Mw = sum(1 << i for i in mem if i < m)
                        if Mw: LM[c].append(Mw)
                        grp.append((c, p, mem, Mw))
                nsum = sum(len(x) for x in LM)
                need = 12 - nsum
                if need < 0 or need > 2:
                    stats['need%d' % need] += 1
                    continue
                stats['need%d' % need] += 1
                extras = []
                if need == 0:
                    extras = [[]]
                else:
                    one = []
                    for gi, (c, p, mem, Mw) in enumerate(grp):
                        for code in ext_codes(mem, Mw, 1):
                            one.append((gi, c, basis_of(code, Mw)))
                    if need == 1:
                        extras = [[(c, w) for w in b] for (gi, c, b) in one]
                    else:
                        for gi, (c, p, mem, Mw) in enumerate(grp):
                            for code in ext_codes(mem, Mw, 2):
                                extras.append([(c, w) for w in basis_of(code, Mw)])
                        for a in range(len(one)):
                            for b2 in range(a + 1, len(one)):
                                if one[a][0] == one[b2][0]: continue
                                extras.append([(one[a][1], w) for w in one[a][2]] + [(one[b2][1], w) for w in one[b2][2]])
                for ex in extras:
                    L = [list(x) for x in LM]
                    for (c, w) in ex: L[c].append(w)
                    mod = Model(Tp, L)
                    stats['candidates'] += 1
                    if mod.dimX != 13:
                        stats['dimX'] += 1
                        continue
                    r = mod.checks()
                    stats[r] += 1
                    if r != 'ok': continue
                    if mod.beta != 24:
                        stats['beta'] += 1
                        continue
                    print(model_line(m, sidx, eidx, types, mod))
                    eidx += 1
        sys.stderr.write('m=%d supports=%d %s\n' % (m, len(lines), ' '.join('%s=%d' % kv for kv in sorted(stats.items()))))
        total.update(stats)
    sys.stderr.write('total %s\n' % ' '.join('%s=%d' % kv for kv in sorted(total.items())))

if __name__ == '__main__':
    main()
