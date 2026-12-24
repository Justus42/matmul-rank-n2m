"""The T-lists for one profile (report, section 5, part 6), as input for bsuche.c and for braum.py.

Usage: python3 tlisten.py M.  First line: m delta_c' delta_c'' ex_c ex_c' ex_c''.  Then one line per
T-list: type name, defect colour cd, the colours c' and c'' (0-based), |T|, the frame indices of the
T-places (indices into the 42 frames in the order of modell.FRAMES).

A T-list is a type F of opus-sechzehner-keimpaare/typen.py with |F| <= m - 2 and a colour with exactly
three points (the defect colour), an order of the two other colours, and twin multiplicities
(every frame of F at least once, |T| <= m - 2).
"""
import os
import sys
from itertools import combinations_with_replacement

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
sys.path.insert(1, os.path.join(HERE, "..", "opus-sechzehner-keimpaare"))
from modell import FRAMES, FRAME_INDEX

# the three one-relation profiles (opus-sechzehner-schlupf.md, P3), defect colour first: (r, w, e)
PROFILES = {
    13: [(10, 8, 1), (8, 8, 0), (7, 7, 0)],
    14: [(11, 9, 1), (8, 8, 0), (8, 8, 0)],
    15: [(12, 10, 1), (9, 9, 0), (8, 8, 0)],
}


def deltas_and_excess(m, prof):
    """delta_a = m + 1 - r_a - e_a and ex_a = 3 w_a - m - 1 - r_a for the profile colours."""
    return [m + 1 - r - e for (r, w, e) in prof], [3 * w - m - 1 - r for (r, w, e) in prof]


def t_lists(m):
    import typen
    reps, orbit = typen.enumerate_types()
    names = typen.type_names(reps)
    out = []
    for rep in reps:
        fr = [FRAMES[i] for i in range(42) if (rep >> i) & 1]
        if len(fr) > m - 2:
            continue
        for cd in range(3):
            if len({f[cd] for f in fr}) != 3:
                continue
            o = [a for a in range(3) if a != cd]
            for c1, c2 in ((o[0], o[1]), (o[1], o[0])):
                for extra in range(0, m - 2 - len(fr) + 1):
                    for tw in combinations_with_replacement(range(len(fr)), extra):
                        out.append((names[rep], cd, (c1, c2), list(fr) + [fr[i] for i in tw]))
    return out


def main():
    m = int(sys.argv[1])
    deltas, exc = deltas_and_excess(m, PROFILES[m])
    print(m, deltas[1], deltas[2], exc[0], exc[1], exc[2])
    for name, cd, (c1, c2), tframes in t_lists(m):
        print(name, cd, c1, c2, len(tframes), " ".join(str(FRAME_INDEX[f]) for f in tframes))
    return 0


if __name__ == "__main__":
    sys.exit(main())
