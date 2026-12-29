# Remainder register after this report.  Reads ../opus-14-3-h6-r-alpha/ref/register.txt (86 open rows)
# and closes rows by
#   Lemma F (i) with k = 0 (Fall I): dim L_c <= 16 - j + k - e with e >= r, impossible if 16 - j - r < 0;
#   Lemma P (Fall I): kappa0 >= 3 r - 3 k - 1 + 2 dim L_c + 3 dim(L_c' cap L_c''), so kappa0 < 3r - 3k - 1
#     is impossible;
#   fall2.py (row (12,1,1,II,13), report section 5): no inactive model, given by the statistics files argv[2:].
# usage: register.py old_register.txt fall2_stats.err ...  (every stats file: no model, no 'bigker')
import sys
rows = []
for line in open(sys.argv[1]):
    f = line.split()
    if len(f) < 8 or not f[0].isdigit(): continue
    k0, k, r, case, j, tot, slack = int(f[0]), int(f[1]), int(f[2]), f[3], int(f[4]), int(f[5]), int(f[6])
    rest = line.split(None, 7)[7].rstrip('\n')
    rows.append((k0, k, r, case, j, tot, slack, rest))
totals = [line for fn in sys.argv[2:] for line in open(fn) if line.startswith('total')]
fall2_empty = len(totals) == len(sys.argv[2:]) > 0 and all('models=' not in t and 'bigker' not in t for t in totals)
print('kappa0 k r Fall j Tot slackS before -> now')
closed = {'F0': 0, 'P': 0, 'fall2': 0}; still = []
for (k0, k, r, case, j, tot, slack, rest) in rows:
    before = 'open' if 'closed' not in rest.split('  ')[-1] else 'closed'
    if before == 'closed': continue
    now = None
    if case == 'I' and k == 0 and 16 - j - r < 0:
        now = 'closed by Lemma F (i) with k = 0 (cap %d < 0)' % (16 - j - r); closed['F0'] += 1
    elif case == 'I' and k0 < 3 * r - 3 * k - 1:
        now = 'closed by Lemma P (kappa0 %d < %d)' % (k0, 3 * r - 3 * k - 1); closed['P'] += 1
    elif (k0, k, r, case, j, slack) == (12, 1, 1, 'II', 13, 0) and fall2_empty:
        now = 'closed by Lemma Z2 and fall2.py (no inactive model)'; closed['fall2'] += 1
    else:
        now = 'open'; still.append((k0, k, r, case, j))
    print('%2d %d %d %-2s %2d %2d %d  %s' % (k0, k, r, case, j, tot, slack, now))
print('closed by Lemma F (i), k = 0: %d' % closed['F0'])
print('closed by Lemma P: %d' % closed['P'])
print('closed by Lemma Z2 / fall2.py: %d' % closed['fall2'])
for rr in range(4):
    print('open rows with r = %d: %d' % (rr, sum(1 for x in still if x[2] == rr)))
for kk in (0, 1):
    for cs in ('I', 'II'):
        print('open rows with k = %d, Fall %s: %d' % (kk, cs, sum(1 for x in still if x[1] == kk and x[3] == cs)))
print('open rows: %d' % len(still))
