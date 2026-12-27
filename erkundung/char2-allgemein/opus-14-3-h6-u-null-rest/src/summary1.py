# Summary of brent1 output lines in the production mode (PLACEMENT -3):
#   line m support PQ yt in-result placements flats
# in-result: sup / excl (in-projection excludes all 21 placements) or anything else
# (survivor; then placements is a word of 21 letters, placement 7 c_* + p_* - 1:
# z = excluded by the z-pre-test, x = excluded by the flat lattice, F = not excluded).
# Prints counts per weight m, the verdict line "every instance excluded: yes|no" and
# the SHA-256 of the sorted lines.
import sys, hashlib
from collections import Counter
lines = []
for fn in sys.argv[1:]:
    lines += [l.rstrip('\n') for l in open(fn) if l.strip()]
lines.sort(key=lambda l: [int(x) if x.isdigit() else x for x in l.split()[:5]])
cnt = Counter(); models = set(); bad = 0
for l in lines:
    f = l.split()
    if len(f) != 8: bad += 1; cnt[('?', 'malformed')] += 1; continue
    ln, m, PQ, yt, res, pls = f[0], f[1], f[3], f[4], f[5], f[6]
    models.add(ln)
    if res in ('sup', 'excl'):
        cnt[(m, 'in_' + res)] += 1
        continue
    cnt[(m, 'in_survive')] += 1
    if len(pls) != 21: bad += 1; continue
    for ch in pls:
        cnt[(m, 'placement_' + ch)] += 1
        if ch not in 'zx': bad += 1
print('models %d instances %d placement-instances %d' % (len(models), len(lines), 21 * len(lines)))
for k in sorted(cnt): print('m=%s %s %d' % (k + (cnt[k],)))
print('every instance excluded: %s' % ('yes' if bad == 0 else 'no (%d)' % bad))
h = hashlib.sha256(('\n'.join(lines) + '\n').encode()).hexdigest()
print('sha256 of sorted lines %s' % h)
