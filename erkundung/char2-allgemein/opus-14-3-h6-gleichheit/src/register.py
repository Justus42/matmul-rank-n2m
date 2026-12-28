# New remainder register of report opus-14-3-h6-gleichheit (section 6).
# Reads the case table of opus-14-3-h6-rho-eins-rest (ref/cases.txt there) and the summary lines of
# the quotient test (quot.cpp) for d = 1, 2, 3, and marks every open row with slackS = 0 and
# j = 14 - d by the result of the quotient test.
#   usage: register.py CASES QUOT_d1 QUOT_d2 QUOT_d3a,QUOT_d3b
import sys


def survivors(spec):
    tot = 0
    reps = None
    for fn in spec.split(','):
        for line in open(fn):
            if ' survivors=' in line:
                f = dict(x.split('=') for x in line.split() if '=' in x)
                # quotient runs must contain Fall II (smax = sB + 1) and (LS), (BR)
                assert int(f['smax']) == int(f['sB']) + 1 and f['ls'] == '1' and f['br'] == '1'
                tot += int(f['survivors'])
                reps = int(f['reps'])
    return reps, tot


def main():
    cases, q1, q2, q3 = sys.argv[1:5]
    quot = {13: survivors(q1), 12: survivors(q2), 11: survivors(q3)}
    for j, (reps, s) in sorted(quot.items()):
        print('quotient test j=%d: %d slot configurations (orbits), %d pass' % (j, reps, s))
    print('kappa0 k r Fall j Tot slackS old new')
    left = {}
    closed = 0
    for line in open(cases):
        w = line.split()
        if not w or not w[0].isdigit():
            continue
        k0, k, r, fall, j, tot, n, slack = w[:8]
        rest = ' '.join(w[8:])
        k0, k, r, j, slack = int(k0), int(k), int(r), int(j), int(slack)
        if rest.startswith('excluded') or rest == '0':
            continue                      # closed before this report
        old = 'open(%s)' % ('not searched' if rest.startswith('not') else rest)
        if slack == 0 and j in quot:
            new = 'closed by quotient test' if quot[j][1] == 0 else 'open (quotient test passes)'
        elif slack == 0:
            new = 'open (quotient test not computed, d = %d)' % (14 - j)
        else:
            new = 'open (no equality in Lemma S)'
        if new.startswith('closed'):
            closed += 1
        else:
            left.setdefault(r, []).append((k0, k, fall, j))
        print('%2d %d %d %-2s %2d %3s %d  %s  %s' % (k0, k, r, fall, j, tot, slack, old, new))
    print('rows closed here: %d' % closed)
    for r in sorted(left):
        print('open rows with r = %d: %d' % (r, len(left[r])))


if __name__ == '__main__':
    main()
