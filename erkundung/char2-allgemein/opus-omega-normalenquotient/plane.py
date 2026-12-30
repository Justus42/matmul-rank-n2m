"""Plane variant (analogue of NL): all active Omega have both left points in the plane
L = <1,2> of the Omega reference, and the Y point lies in L.  Keys restricted to frames in L."""
from itertools import product
from collections import Counter
import oq

def main():
    KEYS = oq.keys(2)
    mask = sum(1 << i for i, (p, q, t) in enumerate(KEYS) if p < 4 and q < 4)
    H = Counter(); C = Counter()
    for P in (1, 2, 3):
        for c in range(3):
            refs = (oq.ref_Y(P, c), oq.ref_O(1, 2))
            hi = [oq.i_n(n, refs) for n in oq.PTS]
            for d in product(*(range(h + 1) for h in hi)):
                if sum(d) < 3:
                    continue
                H[sum(d), 'all'] += 1
                if oq.solve(d, refs, C, initial=mask):
                    H[sum(d), 'pass'] += 1
    print('plane keys, Y point in L:', [(s, H[s, 'all'], H[s, 'pass']) for s in range(3, 11) if H[s, 'all']])

if __name__ == '__main__':
    main()
