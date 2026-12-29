"""Deliberately falsified variants of the (1,1,1) relaxation at D_N >= 7.

free:    the right values of the Omega reference are not coupled across normals
         (each normal may choose its own local pair); this is FALSE for a real Omega.
noblock: block injectivity of Z_n -> X* is dropped (FALSE: Z_n is a subspace of X*).
yfix:    the Omega reference is replaced by a Y reference at p=1 with null colour 2
         (wrong visibility pattern: 4 instead of 6 normals).
"""
import sys
from itertools import product
from collections import Counter
import oq

def run(mode, lo=7):
    if mode == 'free':
        oq.FALSIFY['free_refs'] = (1,)
    elif mode == 'noblock':
        oq.FALSIFY['noblock'] = True
    H = Counter(); C = Counter(); W = []
    for P in (1, 2, 3, 4):
        for c in range(3):
            second = oq.ref_Y(1, 2) if mode == 'yfix' else oq.ref_O(1, 2)
            refs = (oq.ref_Y(P, c), second)
            hi = [oq.i_n(n, refs) for n in oq.PTS]
            for d in product(*(range(h + 1) for h in hi)):
                if sum(d) < lo:
                    continue
                H[sum(d), 'all'] += 1
                r = oq.solve(d, refs, C)
                if r:
                    H[sum(d), 'pass'] += 1
                    if len(W) < 3:
                        W.append((d, P, c))
    print(mode, [(s, H[s, 'all'], H[s, 'pass']) for s in range(lo, 11) if H[s, 'all']])
    print('first passing', W)

if __name__ == '__main__':
    run(sys.argv[1])
