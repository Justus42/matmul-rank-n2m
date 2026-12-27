# Stage B/C: complete the supports of stage A to twelve inactive Omega and build
# all inactive models of the saturated H6 situation (kappa0 = 12, s_* = 0, j = 14).
#
# A model is the list of twelve oriented lines (p_i, q_i, p_i + q_i) together with
# the local codes L_c = sum_p L_{c,p}: L_{c,p} is the space of relations among the
# colour-c rights of the Omega in group (c, p).  X is F2^24 / K with
# K = (L_0, 0) + (0, L_1) + diag(L_2) (formal rights a_i, b_i; a_i + b_i in colour 2).
# Group words of M (= all ones on the support) lie in L_c; if sum_c n_c = 10 one
# further local word is added (sum_c dim L_c = 11).
# Checks: dim X = 14, no zero right, B^E direct (sum of the point tensors p (x) W_{c,p}
# has dimension beta = 25), K4 (the twelve cross classes q_i (x) x_i are independent
# modulo B^E), f1 (two different groups have no common nonzero right).
# usage: stage_bc.py A9.txt A10.txt A11.txt A12.txt > models.txt   (stats on stderr)
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from itertools import combinations, combinations_with_replacement as cwr
from collections import Counter
from common import *
from model import *

def model_line(m, sidx, eidx, types, mod):
    free = [i for i in range(24) if i not in mod.K]
    cx = lambda v: sum(1 << kk for kk, f in enumerate(free) if v >> f & 1)
    parts = [str(m), str(sidx), str(eidx)]
    parts.append(' '.join('%d%d' % OTYPES[i] for i in types))
    gl = []
    for (c, p) in sorted(mod.groups):
        gl.append('%d%d:' % (c, p) + ','.join(str(cx(v)) for v in mod.gbasis((c, p))))
    parts.append(' '.join(gl))
    parts.append(' '.join(str(cx(mod.x(i))) for i in range(12)))
    parts.append(' '.join(str(cx(mod.y(i))) for i in range(12)))
    return ' | '.join(parts)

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
            for ext in cwr(range(42), 12 - m):
                exts.add(min(tuple(sorted(T[i] for i in ext)) for T in stab))
            eidx = 0
            for ext in sorted(exts):
                types = ms + list(ext)
                Tp = [pts3(OTYPES[i]) for i in types]
                LM = [[], [], []]
                for c in range(3):
                    for p in range(1, 8):
                        w = sum(1 << i for i in range(m) if Tp[i][c] == p)
                        if w: LM[c].append(w)
                nsum = sum(len(x) for x in LM)
                extras = [None]
                if nsum == 10:
                    extras = []
                    for c in range(3):
                        for p in range(1, 8):
                            mem = [i for i in range(12) if Tp[i][c] == p]
                            Mw = sum(1 << i for i in mem if i < m)
                            seen = set()
                            for r in range(2, len(mem) + 1):
                                for sub in combinations(mem, r):
                                    w = sum(1 << i for i in sub)
                                    if w == Mw: continue
                                    if Mw and bin(w ^ Mw).count('1') < 2: continue
                                    key = min(w, w ^ Mw) if Mw else w
                                    if key in seen: continue
                                    seen.add(key)
                                    extras.append((c, w))
                elif nsum != 11:
                    stats['sum_n'] += 1
                    continue
                for ex in extras:
                    L = [list(x) for x in LM]
                    if ex: L[ex[0]].append(ex[1])
                    mod = Model(Tp, L)
                    stats['candidates'] += 1
                    if mod.dimX != 14:
                        stats['dimX'] += 1
                        continue
                    r = mod.checks()
                    stats[r] += 1
                    if r != 'ok': continue
                    print(model_line(m, sidx, eidx, types, mod))
                    eidx += 1
        sys.stderr.write('m=%d supports=%d %s\n' % (m, len(lines), ' '.join('%s=%d' % kv for kv in sorted(stats.items()))))
        total.update(stats)
    sys.stderr.write('total %s\n' % ' '.join('%s=%d' % kv for kv in sorted(total.items())))

if __name__ == '__main__':
    main()
