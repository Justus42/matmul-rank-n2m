"""Sum the field masks=N of lines that agree in everything else (for runs in parts).

Usage: sumres.py FILE...
"""
import sys
from collections import Counter
tot = Counter()
for fn in sys.argv[1:]:
    for line in open(fn):
        line = line.strip()
        if ' masks=' not in line: continue
        head, n = line.rsplit(' masks=', 1)
        tot[head] += int(n)
for head in sorted(tot): print('%s masks=%d' % (head, tot[head]))
