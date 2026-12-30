"""Positive control: the generalised code with two Y references must reproduce N6 of the normal report."""
import sys, time
from itertools import product
from collections import Counter
import oq

def main(cap):
    H = Counter(); C = Counter(); S = []
    for P1, P2 in [(1, 1), (1, 2)]:
        for c1, c2 in product(range(3), repeat=2):
            refs = (oq.ref_Y(P1, c1), oq.ref_Y(P2, c2))
            hi = [oq.i_n(n, refs) for n in oq.PTS]
            for d in product(*(range(h + 1) for h in hi)):
                if sum(d) < 7:
                    continue
                H[P1 == P2, sum(d), 'all'] += 1
                r = oq.solve(d, refs, C, cap=cap)
                if r:
                    H[P1 == P2, sum(d), 'pass'] += 1
                    S.append((d, P1, P2, c1, c2))
    for eq in (True, False):
        print('equal', eq, [(s, H[eq, s, 'all'], H[eq, s, 'pass']) for s in (7, 8)])
    print('passing d-vectors', sorted(set(x[0] for x in S)))
    print('passing', len(S))

if __name__ == '__main__':
    main(None if sys.argv[1] == 'none' else int(sys.argv[1]))
