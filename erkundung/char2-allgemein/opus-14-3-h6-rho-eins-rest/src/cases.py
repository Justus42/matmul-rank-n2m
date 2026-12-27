# Case table of report opus-14-3-h6-rho-eins-rest (Lemma G'): for every case (kappa0, k, r, Fall, j)
# the bound Tot = 2 kappa0 - j + k - e_min on sum_c dim L_c, the capacity N = kappa0, and the number of
# column configurations modulo V_r with total cost <= Tot and capacity use <= N, read from the
# histograms "H total=t cap=c count=n" that csp.cpp prints.
#   usage: cases.py HIST_r0 HIST_r1 HIST_r2      (each argument: comma-separated list of files)
# r = 0 needs a run with N >= 12, total >= 14; r = 1 one with N >= 12, total >= 12; r = 2 one with
# N >= 11, total >= 12.  The program checks that every case lies inside the range of its run.
import sys

F = {j: 2 * j - 1 for j in range(1, 12)}
F.update({12: 22, 13: 24, 14: 27})
DIMJ = 12      # dim J' at rho' = 1
DIMG = 26      # dim G'

def load(spec):
    h = {}
    params = None
    for fn in spec.split(','):
        for line in open(fn):
            if line.startswith('W='):
                f = dict(x.split('=', 1) for x in line.split())
                p = (int(f['N']), int(f['total']))
                if params is not None and params != p:
                    raise SystemExit('mixed parameters in ' + spec)
                params = p
            elif line.startswith('H '):
                f = dict(x.split('=') for x in line.split()[1:])
                key = (int(f['total']), int(f['cap']))
                h[key] = h.get(key, 0) + int(f['count'])
    return params, h

def count(h, tot, n):
    return sum(c for (t, cap), c in h.items() if t <= tot and cap <= n)

def cases():
    for k0 in range(1, 13):
        for k in (0, 1):
            if k == 1 and k0 < 9:          # Satz D: a kernel word has weight >= 9
                continue
            rank = k0 - k
            for r in range(0, 4):
                if r > DIMJ - rank:          # Lemma Z (3)
                    continue
                for fall in ('I', 'II'):
                    if fall == 'II' and r == 0:   # Fall II has a point outside W^in, in V_r
                        continue
                    emin = r if fall == 'I' else 0
                    for j in range(1, 15):
                        # Lemma S: dim B_in = b'_in - [Fall I] <= f_j, b'_in = j + rank + e
                        slack = F[j] - (j + rank + emin - (1 if fall == 'I' else 0))
                        if slack < 0 or j + rank + emin > DIMG:
                            continue
                        yield k0, k, r, fall, j, 2 * k0 - j + k - emin, slack

def main():
    hs = [load(a) for a in sys.argv[1:4]]
    print('kappa0 k r Fall j Tot N slackS configurations')
    open_cases = 0
    open_triples = []
    for k0, k, r, fall, j, tot, slack in cases():
        if tot < 0:
            print('%2d %d %d %-2s %2d %3d %2d %d  excluded by Lemma G (Tot < 0)' % (k0, k, r, fall, j, tot, k0, slack))
            continue
        if r == 3:
            print('%2d %d %d %-2s %2d %3d %2d %d  not searched (V_r = A)' % (k0, k, r, fall, j, tot, k0, slack))
            open_cases += 1
            if (k0, k, r) not in open_triples:
                open_triples.append((k0, k, r))
            continue
        (pn, pt), h = hs[r]
        if tot > pt or k0 > pn:
            raise SystemExit('case outside the range of the run: %r' % ((k0, k, r, fall, j, tot),))
        n = count(h, tot, k0) if tot >= 0 else 0
        if n:
            open_cases += 1
            if (k0, k, r) not in open_triples:
                open_triples.append((k0, k, r))
        print('%2d %d %d %-2s %2d %3d %2d %d  %d' % (k0, k, r, fall, j, tot, k0, slack, n))
    print('cases with configurations or not searched: %d' % open_cases)
    for r in range(4):
        print('open (kappa0, k) with r = %d: %s' % (r, ' '.join('(%d,%d)' % (a, b) for a, b, c in open_triples if c == r)))

main()
