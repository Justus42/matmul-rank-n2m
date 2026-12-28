# Remainder register after report opus-14-3-h6-r-alpha.
# Reads the register of opus-14-3-h6-slot (ref/register.txt there) and the summary files
# (stderr) of the ralpha.py runs, and closes
#   (1) by Lemma F every open row with k = 1, Fall I and
#         j + r >= 15   (Hilfssatz 1 gives dim L_c <= 16 - j + k - e <= 17 - j - r < 3 <= n_c(M))
#       or kappa0 < j + r - 2   (Hilfssatz 2 needs 6 - cap groups without support inactives);
#   (2) by the inactive models of ralpha.py every row (kappa0, 1, r, I, j) with slackS = 0 for
#       which the runs over all supports m with 9 <= m <= kappa0 - 6 + cap report no model.
#   usage: register.py OLD_REGISTER RALPHA_SUMMARY ...
import re, sys


def runs(files):
    # (NIN, R, J) -> {m: models}
    out = {}
    for fn in files:
        for line in open(fn):
            if not line.startswith('NIN='):
                continue
            f = dict(x.split('=') for x in line.split() if '=' in x)
            assert f.get('NOFILTER') is None
            key = (int(f['NIN']), int(f['R']), int(f['J']))
            assert int(f['TOT']) == 2 * key[0] - key[2] + 1 - key[1]
            assert int(f['CAP']) == 16 - key[2] + 1 - key[1]
            out.setdefault(key, {})[int(f['m'])] = int(f.get('models', '0'))
    return out


def main():
    old = sys.argv[1]
    res = runs(sys.argv[2:])
    print('kappa0 k r Fall j Tot slackS old new')
    left = {}
    closed = {'Lemma F': 0, 'inactive models': 0}
    for line in open(old):
        w = line.split()
        if not w or not w[0].isdigit():
            continue
        k0, k, r, fall, j, tot, slack = (int(x) if x.isdigit() else x for x in w[:7])
        prev = re.split(r'\s{2,}', line.split(None, 7)[7].strip())[-1]
        if prev.startswith('closed'):
            continue
        new = prev
        if k == 1 and fall == 'I':
            cap = 17 - j - r
            if cap < 3:
                new = 'closed by Lemma F (cap %d < 3)' % cap
            elif k0 < 15 - cap:
                new = 'closed by Lemma F (kappa0 %d < %d)' % (k0, 15 - cap)
            elif slack == 0:
                need = set(range(9, k0 - 6 + cap + 1))
                got = res.get((k0, r, j), {})
                if need and need <= set(got) and sum(got[m] for m in need) == 0:
                    new = 'closed by inactive models (m = %s, no model)' % ','.join(str(m) for m in sorted(need))
        if new.startswith('closed by Lemma F'):
            closed['Lemma F'] += 1
        elif new.startswith('closed by inactive'):
            closed['inactive models'] += 1
        else:
            left.setdefault(r, []).append((k0, k, fall, j))
        print('%2d %d %d %-2s %2d %3d %d  %s  %s' % (k0, k, r, fall, j, tot, slack, prev, new))
    for kk in closed:
        print('rows closed here by %s: %d' % (kk, closed[kk]))
    for r in sorted(left):
        print('open rows with r = %d: %d' % (r, len(left[r])))
    print('open rows: %d' % sum(len(v) for v in left.values()))


main()
