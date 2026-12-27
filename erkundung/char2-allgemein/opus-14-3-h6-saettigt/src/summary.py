# Summary of stage E output lines:  line m support PQ yt result flats
# Prints counts per (weight m, point type, Y type, result) and the verdict line
# "every instance excluded: yes/no".  Also prints the SHA-256 of the sorted input.
import sys, hashlib
from collections import Counter
lines = []
for fn in sys.argv[1:]:
    lines += [l.rstrip('\n') for l in open(fn) if l.strip()]
lines.sort(key=lambda l: [int(x) if x.isdigit() else x for x in l.split()[:5]])
cnt = Counter(); flats = Counter(); models = set()
bad = 0
for l in lines:
    f = l.split()
    ln, m, PQ, yt, res = f[0], f[1], f[3], f[4], f[5]
    shape = 'P=Q' if PQ[0] == PQ[1] else 'P<Q'
    ytype = 'same-null' if yt[0] == yt[1] else 'diff-null'
    cnt[(m, shape, ytype, res)] += 1
    models.add(ln)
    if res not in ('sup', 'excl'): bad += 1
    if res == 'excl': flats[(shape, ytype)] += int(f[6])
print('models %d instances %d' % (len(models), len(lines)))
for k in sorted(cnt): print('m=%s %s %s %s %d' % (k + (cnt[k],)))
for k in sorted(flats): print('flats %s %s %d' % (k + (flats[k],)))
print('every instance excluded: %s' % ('yes' if bad == 0 else 'no (%d)' % bad))
h = hashlib.sha256(('\n'.join(lines) + '\n').encode()).hexdigest()
print('sha256 of sorted lines %s' % h)
