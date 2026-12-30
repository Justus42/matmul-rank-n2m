"""Input lines for the C scanner preis.c.

lin : the 15 GL_3-orbits of 4-dim R_U in A* (x) U = F_2^6 (injektiv.ru_orbits);
      the one failing k_H is dropped.
full: all 4-dim R_U in A* (x) U = F_2^9 whose 35 planes are all potentially
      allowed in the pair table (injektiv.pair_orbits / pair_closure: some
      constant columns whose pair closure has dim <= 4 and meets A* (x) M_0
      trivially); reduced to GL_3-orbits; k_H filter.
Each line: 'typ q h_1 .. h_nu c_1 .. c_q' with the moving maps h_i and a basis
c of a complement of span(h_i) in Hom(A, V) (q = 12 - nu).

Usage: eingaben.py lin|full  > lines   (statistics on stderr)
"""

import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import lage  # noqa: E402
import injektiv  # noqa: E402
from gf2 import echelon, reduce_vec, subspaces, rank  # noqa: E402


def maps_of_RU(RU, nu):
    """RU: 4 covectors on the moving blocks (bit 3i+e) -> maps h_1..h_nu."""
    return lage.maps_from_rel(RU, nu)


def complement(ms):
    piv = echelon(ms)
    comp = []
    for b in range(12):
        if reduce_vec(1 << b, piv):
            comp.append(1 << b)
            piv = echelon(list(piv.values()) + [1 << b])
    return comp


def span(vs):
    s = [0]
    for v in vs:
        s += [x ^ v for x in s]
    return s


def lin_lines():
    out = []
    nk = 0
    reps = injektiv.ru_orbits()
    for RU in reps:
        hs = [(v & 7, v >> 3) for v in RU]
        if not injektiv.kH_ok('lin', hs):
            nk += 1
            continue
        ms = maps_of_RU(RU, 2)
        out.append(['lin', 10] + ms + complement(ms))
    print('lin: R_U orbits', len(reps), 'k_H fails', nk, file=sys.stderr)
    return out


def full_good_RU():
    """4-dim R_U in F_2^9 all of whose planes pass the pair table."""
    reps = injektiv.pair_orbits('full', 3)
    ok_reps = set()
    for gs, Sb in reps:
        r = injektiv.pair_closure('full', gs, Sb)
        if r is not None and r[0] <= 4 and r[1]:
            ok_reps.add(gs)
    OK = set()
    for gs in ok_reps:
        for t in injektiv.COLTABS:
            OK.add(tuple(t[g] for g in gs))
    print('full: pair orbits', len(reps), 'column triples with an allowed pair', len(ok_reps), file=sys.stderr)

    def gsof(r1, r2):
        return tuple(((r1 >> (3 * i)) & 7) | (((r2 >> (3 * i)) & 7) << 3) for i in range(3))

    good = []
    total = 0
    for sub in subspaces(9, 4):
        if len(sub) != 4:
            continue
        total += 1
        els = span(sub)[1:]
        ok = True
        seen = set()
        for i in range(15):
            for j in range(i + 1, 15):
                a, b = els[i], els[j]
                key = frozenset((a, b, a ^ b))
                if key in seen:
                    continue
                seen.add(key)
                if gsof(a, b) not in OK:
                    ok = False
                    break
            if not ok:
                break
        if ok:
            good.append(sub)
    print('full: R_U total', total, 'all planes allowed', len(good), file=sys.stderr)
    return good


def full_lines():
    good = full_good_RU()

    def key(S, D):
        return tuple(sorted(D[v & 7] | (D[(v >> 3) & 7] << 3) | (D[v >> 6] << 6) for v in S))

    goodset = set(tuple(sorted(span(s))) for s in good)
    seen = set()
    reps = []
    for S in sorted(goodset):
        if S in seen:
            continue
        orb = {key(S, D) for D in injektiv.DUALS}
        assert orb <= goodset  # the filter is GL_3-invariant
        seen |= orb
        reps.append(S)
    out = []
    nk = 0
    for S in reps:
        sub = list(echelon([v for v in S if v]).values())
        assert len(sub) == 4 and rank(sub) == 4
        hs = [tuple((v >> (3 * i)) & 7 for i in range(3)) for v in sub]
        if not injektiv.kH_ok('full', hs):
            nk += 1
            continue
        ms = maps_of_RU(sub, 3)
        out.append(['full', 9] + ms + complement(ms))
    print('full: GL_3-orbits', len(reps), 'k_H fails', nk, file=sys.stderr)
    return out


if __name__ == '__main__':
    lines = lin_lines() if sys.argv[1] == 'lin' else full_lines()
    for L in lines:
        print(*L)
