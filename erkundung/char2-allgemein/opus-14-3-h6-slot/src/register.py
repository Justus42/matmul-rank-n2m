# Remainder register after report opus-14-3-h6-slot.
# Reads the register of opus-14-3-h6-gleichheit (ref/register.txt there) and the summary lines of
# the j = 10 runs of slot.cpp (d = 4, all parts), and marks every row that was open with
# "quotient test not computed, d = 4" by the result.
#   usage: register.py OLD_REGISTER SLOT_d4_part0,SLOT_d4_part1,...
import sys


def survivors(spec):
    tot = 0
    reps = None
    parts = set()
    for fn in spec.split(','):
        for line in open(fn):
            if ' survivors=' in line:
                f = dict(x.split('=') for x in line.split() if '=' in x)
                # the run must contain Fall II (smax = sB + 1), use (BR) without slack, and Lemma A
                assert f['d'] == '4' and int(f['smax']) == int(f['sB']) + 1
                assert f['br'] == '1' and f['slack'] == '0' and f['disj'] == '1'
                i, n = f['part'].split('/')
                parts.add((int(i), int(n)))
                tot += int(f['survivors'])
                assert reps is None or reps == int(f['reps'])
                reps = int(f['reps'])
    ns = {n for _, n in parts}
    assert len(ns) == 1 and {i for i, _ in parts} == set(range(ns.pop())), 'parts incomplete'
    return reps, tot


def main():
    old, spec = sys.argv[1:3]
    reps, s = survivors(spec)
    print('quotient test j=10 (with Lemma A): %d slot configurations (orbits), %d pass' % (reps, s))
    print('kappa0 k r Fall j Tot slackS old new')
    left = {}
    closed = 0
    for line in open(old):
        w = line.split()
        if not w or not w[0].isdigit():
            continue
        k0, k, r, fall, j, tot, slack = w[:7]
        i = line.index('open(')
        i = line.index(')  ', i) + 3
        prev = line[i:].strip()
        if prev.startswith('closed'):
            continue                      # closed before this report
        if prev == 'open (quotient test not computed, d = 4)':
            new = 'closed by quotient test j=10' if s == 0 else 'open (quotient test passes)'
        else:
            new = prev
        if new.startswith('closed'):
            closed += 1
        else:
            left.setdefault(int(r), []).append((k0, k, fall, j))
        print('%2s %s %s %-2s %2s %3s %s  %s  %s' % (k0, k, r, fall, j, tot, slack, prev, new))
    print('rows closed here: %d' % closed)
    for r in sorted(left):
        print('open rows with r = %d: %d' % (r, len(left[r])))
    print('open rows: %d' % sum(len(v) for v in left.values()))


if __name__ == '__main__':
    main()
