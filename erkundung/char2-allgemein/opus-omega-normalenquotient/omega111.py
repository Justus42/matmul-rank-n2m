"""Tuple (1,1,1), pi'=2: one Y reference at P with null colour c, one Omega reference on <1,2>.

Up to GL_3 the Omega frame is (1,2); the Y point is P in {1,2,3} (on the line) or 4 (off).
All null colours c, all d_n in [0, i_n].  Prints, per sum D_N, how many signatures
have a stationary model of the relaxation (cap given: also a superspace with b_N <= cap).
"""
import sys, time
from itertools import product
from collections import Counter
import oq

def run(lo, cap, omega=(1, 2), pts=(1, 2, 3, 4), keys=None):
    H = Counter(); C = Counter(); S = []
    for P in pts:
        on = P in (omega[0], omega[1], omega[0] ^ omega[1])
        for c in range(3):
            refs = (oq.ref_Y(P, c), oq.ref_O(*omega))
            hi = [oq.i_n(n, refs) for n in oq.PTS]
            for d in product(*(range(h + 1) for h in hi)):
                if sum(d) < lo:
                    continue
                H[on, sum(d), 'all'] += 1
                r = oq.solve(d, refs, C, cap=cap, initial=keys)
                if r:
                    H[on, sum(d), 'pass'] += 1
                    S.append((d, P, c))
    return H, C, S

def main():
    lo = int(sys.argv[1]); cap = None if sys.argv[2] == 'none' else int(sys.argv[2])
    H, C, S = run(lo, cap)
    for on in (True, False):
        print('Y point on Omega line' if on else 'Y point off Omega line',
              [(s, H[on, s, 'all'], H[on, s, 'pass']) for s in range(lo, 11)])
    print('passing d-vectors (d, P, c):')
    for s in sorted(set((sum(x[0]), x[0], x[1]) for x in S), reverse=True)[:40]:
        print(' ', s)
    print('total passing', len(S))
    print('stats', dict(sorted(C.items())))

if __name__ == '__main__':
    main()
