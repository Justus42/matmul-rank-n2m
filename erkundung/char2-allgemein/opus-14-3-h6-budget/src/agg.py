"""Summarise the per-mask lines written by t3.py to stderr.

Usage: agg.py U LOGFILE...
Output (deterministic, sorted):
  MASKS u theta delta register=old|new total=N survive=M
  PAT   u theta delta register=old|new pattern=(k,v,d) masks=N
Timing fields of the log are ignored.
"""
import sys, ast
from collections import Counter
u = int(sys.argv[1])
tot, surv, pat = Counter(), Counter(), Counter()
for fn in sys.argv[2:]:
    for line in open(fn):
        if not line.startswith('mask '): continue
        w = line.split()
        th, de = int(w[1]), w[2]
        reg = 'old' if w[w.index('old') + 1] == '1' else 'new'
        s = line[line.index('pats ') + 5:]
        s = s[:s.index(']') + 1]
        pats = ast.literal_eval(s)
        key = (th, de, reg)
        tot[key] += 1
        if pats: surv[key] += 1
        for p in pats: pat[key + (tuple(p),)] += 1
for key in sorted(tot):
    print('MASKS u=%d theta=%d delta=%s register=%s total=%d survive=%d' % ((u,) + key + (tot[key], surv[key])))
for key in sorted(pat):
    th, de, reg, p = key
    print('PAT u=%d theta=%d delta=%s register=%s pattern=(%d,%d,%d) masks=%d' % ((u, th, de, reg) + p + (pat[key],)))
