"""Read a stored inactive model and print its invariants.

Usage: python3 model.py MODEL [--false-klein]
Also prints the Klein-type bound of approach 1 (each local dependency kills
at most three normal ranks, each extra relation at most seven) and whether
the model violates it.  --false-klein deliberately falsifies the bound
(each dependency kills only one rank); the counter-models violate it.
"""
import os
import sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

import sys
from inactive import check


def load(path):
    lines, K = None, None
    with open(path) as fh:
        for ln in fh:
            if ln.startswith('LINES'):
                lines = [tuple(int(x) for x in t.split(',')) for t in ln.split()[1:]]
            elif ln.startswith('K'):
                K = [int(x) for x in ln.split()[1:]]
    return lines, K


if __name__ == '__main__':
    lines, K = load(sys.argv[1])
    r = check(lines, K)
    kappa = r['kappa']
    tot_loc = r['Tot'] - r['k0']
    e = r['dimK'] - tot_loc
    if '--false-klein' in sys.argv:
        r['klein_bound'] = 2 * kappa - tot_loc - e
    else:
        r['klein_bound'] = 2 * kappa - min(2 * kappa, 3 * tot_loc + 7 * e)
    r['klein_violated'] = r['sum_d_in'] < r['klein_bound']
    r['slot_lhs'] = r['sum_d_in'] + 7 * (14 - r['j']) - 4 * (25 - r['b'])
    for k in sorted(r):
        print(f'{k}={r[k]}')
