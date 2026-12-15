#!/usr/bin/env python3
"""Random flip walk from a given decomposition, measuring the movement invariants along the way.

Outside the stages, unverified, no status.

Companion to erkundung/fable-bruecke-schnitte.md, section 5. A flip replaces two products that
share one factor up to a scalar,

    a (x) b_i (x) c_i + a (x) b_j (x) c_j  =  a (x) (b_i + s b_j) (x) c_i + a (x) b_j (x) (c_j - s c_i),

and keeps the length. The walk does not look for shorter decompositions; it only produces other
decompositions of the same length, in which the left or right matrices of some products have
rank two instead of one. A flip that would create a zero factor is skipped, so no product
ever vanishes. Each reported state is checked against all Brent equations modulo
p = 2^31 - 1 and then measured with bewegung.analyse (two seeds, which must agree).

Usage, from the repository root:
    python3 erkundung/bruecke-programme/flipwalk.py [--orient N,Q,M] [--steps 200] [--every 20]
            [--walks 3] [--seed 1] [--maxdeg -1] [--param 3] [--junk 0] FILE

With --junk K the walk starts from a longer decomposition of the same tensor: K cancelling
pairs  f (x) g (x) h  -  f (x) g (x) h  are appended, where one factor of each pair is copied
from a random existing product (so that flips can mix the pair into the decomposition) and the
other two are random. This raises the length by 2 K.

Columns as in bewegung.py, preceded by the walk number, the number of flips done so far and
the number of flip moves available in the state. Needs numpy.
"""
import argparse
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bewegung import analyse, COLS                                   # noqa: E402
from schnitt import P, load, orientations, brent_ok                  # noqa: E402


def key(mat):
    flat = mat.reshape(-1) % P
    nz = np.nonzero(flat)[0]
    if nz.size == 0:
        return None, 0
    lead = int(flat[nz[0]])
    return tuple(int(x) for x in (flat * pow(lead, P - 2, P)) % P), lead


def moves(fac):
    """All ordered pairs (slot, i, j, ratio) with fac[slot][j] = ratio * fac[slot][i]."""
    out = []
    for slot in range(3):
        groups = {}
        for t in range(fac[slot].shape[0]):
            kk, lead = key(fac[slot][t])
            if kk is not None:
                groups.setdefault(kk, []).append((t, lead))
        for members in groups.values():
            for (i, li) in members:
                for (j, lj) in members:
                    if i != j:
                        out.append((slot, i, j, lj * pow(li, P - 2, P) % P))
    return out


def flip(fac, move, s):
    """Products i, j share factor 'slot' (f_j = ratio f_i). With (x, y) the other two slots:
    f_i x_i y_i + ratio f_i x_j y_j = f_i (x_i + s ratio x_j) y_i + f_j x_j (y_j - s y_i)."""
    slot, i, j, ratio = move
    x, y = [k for k in range(3) if k != slot]
    new_x = (fac[x][i] + s * ratio % P * fac[x][j]) % P
    new_y = (fac[y][j] - s * fac[y][i]) % P
    if not new_x.any() or not new_y.any():
        return False                      # would create a zero factor; the move is skipped
    fac[x][i] = new_x
    fac[y][j] = new_y
    return True


def add_junk(fac, k, rng):
    """Append k cancelling pairs; one slot of each pair is copied from an existing product."""
    r = fac[0].shape[0]
    for _ in range(k):
        slot = int(rng.integers(3))
        src = int(rng.integers(r))
        new = [rng.integers(1, 10, size=fac[x].shape[1:]).astype(np.int64) for x in range(3)]
        new[slot] = fac[slot][src].copy()
        last = (slot + 1) % 3
        for sign in (1, P - 1):
            for x in range(3):
                row = new[x] * sign % P if x == last else new[x]
                fac[x] = np.concatenate([fac[x], row[None]], axis=0)
    return fac


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--orient', default='')
    ap.add_argument('--steps', type=int, default=200)
    ap.add_argument('--every', type=int, default=20)
    ap.add_argument('--walks', type=int, default=3)
    ap.add_argument('--seed', type=int, default=1)
    ap.add_argument('--maxdeg', type=int, default=-1)
    ap.add_argument('--param', type=int, default=3)
    ap.add_argument('--junk', type=int, default=0)
    ap.add_argument('file')
    args = ap.parse_args()
    n0, k0, m0, u0, v0, w0 = load(args.file, args.param)
    cands = orientations(n0, k0, m0, u0, v0, w0)
    if args.orient:
        want = tuple(int(x) for x in args.orient.split(','))
        cands = [c for c in cands if c[:3] == want]
    n, q, m, u, v, w = cands[0]
    print('%s as <%d,%d,%d>, length %d, junk pairs %d' % (os.path.basename(args.file), n, q, m, u.shape[0], args.junk))
    print('walk flips moves | ' + ' '.join(COLS))
    good = True
    for walk in range(args.walks):
        rng = np.random.default_rng(args.seed + walk)
        fac = add_junk([u.copy(), v.copy(), w.copy()], args.junk, rng)
        for step in range(args.steps + 1):
            mv = moves(fac)
            if step % args.every == 0 or not mv:
                assert brent_ok(n, q, m, *fac), 'walk left the set of decompositions'
                res = [analyse(n, q, m, fac[0], fac[1], fac[2], sd, args.maxdeg) for sd in (1, 2)]
                flag = 'ok' if (res[0] == res[1] and res[0]['ok']) else 'CHECK FAILS'
                good &= flag == 'ok'
                print('%d %d %d | %s | %s' % (walk, step, len(mv), ' '.join(str(res[0][c]) for c in COLS), flag),
                      flush=True)
            if not mv:
                break
            flip(fac, mv[int(rng.integers(len(mv)))], int(rng.choice([1, P - 1])))
    sys.exit(0 if good else 1)


if __name__ == '__main__':
    main()
