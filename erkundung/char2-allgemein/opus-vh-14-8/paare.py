"""The (f, g) step of the rank-one alternative, t = 1 (report section 3.1).

H = f(s) G + g(s) G_*, f, g coprime of degree <= 2, g/f not constant.
(a) Projection onto the G- and xi-coordinates (F_2^4): input fixpoint from the
    full space; a pair is dropped when no vector of the fixpoint has xi = 1
    (xi != 0 on X).  Expected (Dot section 4.1): 30 pairs, 18 dropped.
(b) For each of the 12 remaining pairs: all relation planes (orbits as in
    grad1.orbits) with input test and output price.
"""

import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from collections import Counter
from modell import Model
from gf2 import rank
import grad1


def pgcd(a, b):
    while b:
        # polynomial remainder over F_2
        while a and a.bit_length() >= b.bit_length():
            a ^= b << (a.bit_length() - b.bit_length())
        a, b = b, a
    return a


def pairs():
    out = []
    for f in range(1, 8):
        for g in range(0, 8):
            if pgcd(f, g) != 1:
                continue
            # g/f constant <=> g in {0, f}
            if g in (0, f):
                continue
            out.append((f, g))
    return out


def projection_test(f, g):
    d = 4
    hull = [[1, 2, 4, 0], [0, 0, 0, 1]]  # G on bits 0..2, G_* = e_1 (x) xi on bit 3
    M = Model(d, hull, [[(f, 0), (g, 1)]])
    Wf, seq = M.input_fixpoint([1, 2, 4, 8])
    return any(w >> 3 & 1 for w in Wf), len(Wf), seq


def main(full=True):
    P = pairs()
    keep = []
    cnt = Counter()
    for f, g in P:
        ok, dimf, seq = projection_test(f, g)
        cnt[(ok, dimf)] += 1
        if ok:
            keep.append((f, g))
    print("pairs", len(P), "projection", sorted(cnt.items()), "kept", keep)
    if not full:
        return
    reps = grad1.orbits(4)
    for f, g in keep:
        grad1.FAMILIES['tmp'] = [(f, g)]
        H = Counter()
        for gg, z, U in reps:
            Sb = grad1.complement_basis(U, gg)
            res = grad1.evaluate_family('tmp', [gg], z, Sb)
            if res is None:
                continue
            H[res[0] if res[0] == 'input' else ('price', res[1])] += 1
        print((f, g), sorted(H.items(), key=str), flush=True)


if __name__ == "__main__":
    main()
