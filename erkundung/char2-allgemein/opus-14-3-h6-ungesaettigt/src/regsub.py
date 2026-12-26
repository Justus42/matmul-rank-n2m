"""Register for a subset of rows: like summary.py, but only rows present in the result file."""
import sys, os
from collections import Counter, defaultdict
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import gen
R = gen.rows()
res = {}
for l in open(sys.argv[1]):
    a = l.split(' ', 2); res[int(a[0])] = a[1:]
tot = Counter(); sv = Counter(); ex = defaultdict(list)
for i, r in enumerate(R):
    if i not in res: continue
    u, theta, O, tname, K, pl, cm, nat, col, B, wt = r
    ds = tuple(2 - gen.dim(frozenset(k)) for k in K)
    key = (u, theta, tuple(sorted(ds)), tname)
    tot[key] += 1
    if res[i][0] == 'SURV':
        sv[key] += 1
        w = res[i][1]
        ex[key].append((i, ds, B, wt, [c[0] for c in col], w))
for k in sorted(tot):
    vc = Counter(e[5].split()[0] for e in ex[k])
    print('TYPE', k, 'rows', tot[k], 'surv', sv[k], dict(vc))
if len(sys.argv) > 2:
    for k in sorted(ex):
        print('==', k)
        for e in ex[k]:
            i, ds, B, wt, D, w = e
            ws = w.split()
            print('  id', i, 'delta', ds, 'beta', B, 'wt', wt, 'D', D, ' '.join(ws[:4]), ' '.join(ws[6:ws.index('L')]), 'ksum', ws[ws.index('ksum')+1])
