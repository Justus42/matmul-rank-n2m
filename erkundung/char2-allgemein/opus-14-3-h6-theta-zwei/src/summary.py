"""Join search results with the generated rows and print a register per type."""
import sys
from collections import Counter, defaultdict
import os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import gen
R = gen.rows()
res = {}
for l in open(sys.argv[1]):
    a = l.split(' ', 2); res[int(a[0])] = a[1:]
tot = Counter(); sv = Counter(); ex = defaultdict(list)
for i, r in enumerate(R):
    u, theta, O, tname, K, pl, cm, nat, col, B, wt = r
    ds = tuple(2 - gen.dim(frozenset(k)) for k in K)
    key = (u, theta, tuple(sorted(ds)), tname)
    tot[key] += 1
    if res[i][0] == 'SURV':
        sv[key] += 1
        w = res[i][1]
        var = w.split()[0]
        ex[key].append((i, ds, K, pl, B, wt, [c[0] for c in col], w))
for k in sorted(tot):
    print('TYPE', k, 'rows', tot[k], 'surv', sv[k])
for k in sorted(ex):
    print('==', k)
    vc = Counter((e[7].split()[0], e[7].split()[2]) for e in ex[k])
    print('  variants', dict(vc))
    for e in ex[k]:
        i, ds, K, pl, B, wt, D, w = e
        ws = w.split()
        print('  id', i, 'delta', ds, 'K', K, 'P', pl, 'beta', B, 'wt', wt, 'D', D, ' '.join(ws[:6]), ' '.join(ws[6:ws.index('L')]))
