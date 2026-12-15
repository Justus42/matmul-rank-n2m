#!/usr/bin/env python3
"""Point slice of a direct sum in the X direction: <n,3,m> plus q trivial rows.

Outside the stages, unverified, no status.

Companion to erkundung/fable-innere-dimension-drei.md. Takes a decomposition file as
schnitt.py does, picks the orientation <n,3,m> with the requested n, and appends q rows
to the left factor that are multiplied by the trivial scheme (3 m products per row).
The result is a decomposition of <n+q,3,m> of length r + 3 q m; it is analysed by
schnitt.report. With --trivial M and no file, the trivial decomposition of <q,3,M>
(length 3 q M) is analysed. This analyses given decompositions; it searches for nothing.

Usage:
    python3 summe.py [--n N] [--rows Q] [--seeds 1,2] [--param L] FILE [FILE ...]
    python3 summe.py --rows Q --trivial M
"""
import argparse
import sys

import numpy as np

import schnitt


def extend(n, k, m, u, v, w, q):
    r = u.shape[0]
    extra = q * k * m
    u2 = np.zeros((r + extra, n + q, k), dtype=np.int64)
    v2 = np.zeros((r + extra, k, m), dtype=np.int64)
    w2 = np.zeros((r + extra, n + q, m), dtype=np.int64)
    u2[:r, :n] = u
    v2[:r] = v
    w2[:r, :n] = w
    t = r
    for row in range(n, n + q):
        for j in range(k):
            for c in range(m):
                u2[t, row, j] = 1
                v2[t, j, c] = 1
                w2[t, row, c] = 1
                t += 1
    return n + q, k, m, u2, v2, w2


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument('files', nargs='*')
    parser.add_argument('--n', type=int, default=2)
    parser.add_argument('--rows', type=int, default=1)
    parser.add_argument('--seeds', default='1,2')
    parser.add_argument('--param', type=int, default=3)
    parser.add_argument('--trivial', type=int, default=0, help='analyse the trivial decomposition of <rows,3,M>')
    args = parser.parse_args()
    seeds = [int(x) for x in args.seeds.split(',')]
    all_ok = True
    if args.trivial:
        m = args.trivial
        empty = (0, 3, m, np.zeros((0, 0, 3), dtype=np.int64), np.zeros((0, 3, m), dtype=np.int64),
                 np.zeros((0, 0, m), dtype=np.int64))
        line, all_ok = schnitt.report('trivial', *extend(*empty, args.rows), seeds)
        print(line, flush=True)
    for path in args.files:
        name = path.split('/')[-1]
        n0, k0, m0, u0, v0, w0 = schnitt.load(path, args.param)
        for n, k, m, u, v, w in schnitt.orientations(n0, k0, m0, u0, v0, w0):
            if k != 3 or n != args.n:
                continue
            line, ok = schnitt.report(name + '+%d' % args.rows, *extend(n, k, m, u, v, w, args.rows), seeds)
            all_ok &= ok
            print(line, flush=True)
    return 0 if all_ok else 1


if __name__ == '__main__':
    sys.exit(main())
