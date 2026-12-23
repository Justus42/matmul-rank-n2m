"""Relation types among rank-two places.

A frame is a triple (P_1, P_2, P_3) of the three points of a Fano line, P_c the left value in
colour c.  A relation type is a list of frames (one per place).  Its groups are the sets of
places with the same point in the same colour.  The universal right space of a system of group
equations is F_2^(2n) (two right values per place, the third is their sum) modulo the equations.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from gf2 import rank, reduced


def groups_of(frames):
    out = {}
    for i, f in enumerate(frames):
        for c in range(3):
            out.setdefault((f[c], c), []).append(i)
    return out


def equation(members, c):
    v = 0
    for i in members:
        v ^= (1, 2, 3)[c] << (2 * i)
    return v


def group_rank(frames):
    return rank([equation(mem, c) for (_, c), mem in groups_of(frames).items()])


def lines_hit(frames):
    return len({frozenset(f) for f in frames})


def cond_s(frames):
    """(S) for one relation: complete groups inside T' have rank <= |T'| - 1, and <= |T| for T' = T."""
    n = len(frames)
    full = (1 << n) - 1
    masks = [(sum(1 << i for i in mem), equation(mem, c)) for (_, c), mem in groups_of(frames).items()]
    for sub in range(1, full + 1):
        inside = [eq for mask, eq in masks if mask & ~sub == 0]
        if inside and rank(inside) > bin(sub).count("1") - 1 + (sub == full):
            return False
    return True


def universal(frames, equations):
    """Universal right space for given equations (bit vectors over the 2n formal right values).

    Returns the rank of the equations, the dimension m of the quotient, the ranks of the endpoint
    tensors per colour and in total, the rank added by the n classes, and whether all R_t are injective.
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
    m = len(free)
    vals = [(image[2 * i], image[2 * i + 1], image[2 * i] ^ image[2 * i + 1]) for i in range(n)]

    def tens(P, v):
        t = 0
        for a in range(3):
            if (P >> a) & 1:
                t |= v << (a * m)
        return t

    W = [[tens(f[c], vals[i][c]) for i, f in enumerate(frames)] for c in range(3)]
    rW = [rank(w) for w in W]
    rall = rank(W[0] + W[1] + W[2])
    classes = [tens(f[0], vals[i][1]) for i, f in enumerate(frames)]
    rtot = rank(W[0] + W[1] + W[2] + classes)
    inj = all(rank([v[0], v[1]]) == 2 for v in vals)
    return dict(rho=len(piv), m=m, rW=rW, W=rall, classes=rtot - rall, injective=inj)
