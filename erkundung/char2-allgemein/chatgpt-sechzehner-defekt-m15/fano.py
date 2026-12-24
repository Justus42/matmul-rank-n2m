"""Frames of the Fano plane, the symmetry group, groups, lines, GF(2) rank and the universal space.

Points of PG(2,2) are the integers 1..7 (bit vectors of F_2^3).  A frame is an ordered triple
(P_1, P_2, P_3) of the three points of a line, P_c the left value in colour c; there are 42 frames.
A frame set is a 42-bit integer.  The symmetry group G = GL_3(F_2) x S_3 (collineations and colour
permutations, order 1008) acts on the 42 frames.

Mutations for the counter-checks (report, section 6) are switched on by the command-line argument
--mutation=NAME; MUTATION holds the name ('' for the real computation).
"""
import sys
from itertools import permutations

MUTATION = ""
for _arg in sys.argv[1:]:
    if _arg.startswith("--mutation="):
        MUTATION = _arg.split("=", 1)[1]

POINTS = list(range(1, 8))
FRAMES = [(a, b, a ^ b) for a in POINTS for b in POINTS if b != a]
FRAME_INDEX = {f: i for i, f in enumerate(FRAMES)}
LINE_OF = [frozenset(f) for f in FRAMES]
GL3 = [(a, b, c) for a in POINTS for b in POINTS if b != a for c in POINTS if c not in (a, b, a ^ b)]
COLOUR_PERMS = list(permutations(range(3)))


def act(g, p):
    out = 0
    for i in range(3):
        if (p >> i) & 1:
            out ^= g[i]
    return out


# G as permutations of the 42 frame indices
GROUP = [[FRAME_INDEX[tuple(act(g, FRAMES[i][s[c]]) for c in range(3))] for i in range(42)]
         for g in GL3 for s in COLOUR_PERMS]

# byte tables for fast application of a group element to a 42-bit frame set
_TABLES = []
for _perm in GROUP:
    _t = []
    for _byte in range(6):
        _row = [0] * 256
        for _v in range(256):
            _o = 0
            for _j in range(8):
                if (_v >> _j) & 1 and _byte * 8 + _j < 42:
                    _o |= 1 << _perm[_byte * 8 + _j]
            _row[_v] = _o
        _t.append(_row)
    _TABLES.append(_t)


def images(mask):
    """The set of images of a frame set under G."""
    out = set()
    for t in _TABLES:
        out.add(t[0][mask & 255] | t[1][(mask >> 8) & 255] | t[2][(mask >> 16) & 255]
                | t[3][(mask >> 24) & 255] | t[4][(mask >> 32) & 255] | t[5][(mask >> 40) & 255])
    return out


def popcount(x):
    return bin(x).count("1")


def members(mask):
    return [i for i in range(42) if (mask >> i) & 1]


def groups(mask):
    """(point, colour) -> list of frame indices."""
    out = {}
    for i in members(mask):
        for c in range(3):
            out.setdefault((FRAMES[i][c], c), []).append(i)
    return out


def n_lines(mask):
    return len({LINE_OF[i] for i in members(mask)})


def fable_key(mask):
    """Canonical form in the convention of fable-sechzehner-satz/atome.py (sorted frame tuples,
    lexicographically least over G); used only to print small types comparably."""
    best = None
    for g in GL3:
        img = [tuple(act(g, p) for p in FRAMES[i]) for i in members(mask)]
        for s in COLOUR_PERMS:
            cand = tuple(sorted(tuple(f[s[c]] for c in range(3)) for f in img))
            if best is None or cand < best:
                best = cand
    return best


def rank(rows):
    piv = {}
    for v in rows:
        while v:
            h = v.bit_length() - 1
            if h in piv:
                v ^= piv[h]
            else:
                piv[h] = v
                break
    return len(piv)


def reduced(rows):
    piv = {}
    for v in rows:
        while v:
            h = v.bit_length() - 1
            if h in piv:
                v ^= piv[h]
            else:
                piv[h] = v
                break
    hs = sorted(piv)
    for h in hs:
        for h2 in hs:
            if h2 != h and (piv[h2] >> h) & 1:
                piv[h2] ^= piv[h]
    return piv


# A place p carries two formal right values rho_1(p), rho_2(p) (bits 2p, 2p+1);
# rho_3 = rho_1 + rho_2.  COEFF[c] is the bit pattern of rho_c.
COEFF = (1, 2, 3)


def group_equation(places, c):
    v = 0
    for p in places:
        v ^= COEFF[c] << (2 * p)
    return v


def universal(frames, equations):
    """Universal right space F_2^(2n) / <equations> for places with the given frames.

    Returns dim, the rank of the endpoint tensors l_c (x) rho_c, the rank that the n classes
    l_1 (x) rho_2 add to them, and whether every R_p is injective (rho_1(p), rho_2(p) independent).
    """
    n = len(frames)
    piv = reduced(equations)
    free = [j for j in range(2 * n) if j not in piv]
    idx = {j: k for k, j in enumerate(free)}
    image = [0] * (2 * n)
    for j in free:
        image[j] = 1 << idx[j]
    for h, row in piv.items():
        v = row ^ (1 << h)
        img = 0
        while v:
            b = v & -v
            img ^= 1 << idx[b.bit_length() - 1]
            v ^= b
        image[h] = img
    dim = len(free)
    vals = [(image[2 * p], image[2 * p + 1], image[2 * p] ^ image[2 * p + 1]) for p in range(n)]

    def tens(point, v):
        t = 0
        for a in range(3):
            if (point >> a) & 1:
                t |= v << (a * dim)
        return t

    ends = [tens(f[c], vals[p][c]) for p, f in enumerate(frames) for c in range(3)]
    if MUTATION == "class-endpoint":
        classes = [tens(f[0], vals[p][0]) for p, f in enumerate(frames)]
    else:
        classes = [tens(f[0], vals[p][1]) for p, f in enumerate(frames)]
    r_end = rank(ends)
    r_all = rank(ends + classes)
    injective = all(rank([v[0], v[1]]) == 2 for v in vals)
    return dict(dim=dim, ends=r_end, classes=r_all - r_end, injective=injective)
