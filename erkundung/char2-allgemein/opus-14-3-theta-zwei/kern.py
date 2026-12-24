"""Rank of the explicit kernel vectors in V ∩ (A ⊗ K)^3 (Lemma S at K).

A = F_2^3 (points 1..7 as bit masks), K = F_2^2 (vectors 1..3).  A vector of
(A ⊗ K)^3 is stored as an 18-bit integer: colour c, point coordinate i,
kernel coordinate j sit at bit 6*c + 2*i + j.

For every branch of opus-14-3-theta-zwei.md the program builds the vectors
named in the report (pure paths of the cheap collinear collisions and the
normalised Y paths) for every admissible placement of the points and every
choice of kernel values k_c in K \\ 0, and prints the minimum and maximum
rank.  Lemma S with j = 2 at m = 14 allows rank at most 3.

Usage: python3 kern.py [FALSIFY]   FALSIFY = 'punkt' admits coinciding points
(a deliberately wrong filter, used as a counter-check by run.sh).
"""
import sys
from itertools import permutations, product

FALSIFY = sys.argv[1] if len(sys.argv) > 1 else ''
PTS = range(1, 8)
KV = range(1, 4)


def tens(P, k):
    v = 0
    for i in range(3):
        if (P >> i) & 1:
            v |= k << (2 * i)
    return v


def vec(c0=(0, 0), c1=(0, 0), c2=(0, 0)):
    out = 0
    for c, (P, k) in enumerate((c0, c1, c2)):
        if P and k:
            out |= tens(P, k) << (6 * c)
    return out


def rank(vs):
    basis = []
    for v in vs:
        for b in basis:
            v = min(v, v ^ b)
        if v:
            basis.append(v)
    return len(basis)


def triples():
    if FALSIFY == 'punkt':
        return product(PTS, repeat=3)
    return permutations(PTS, 3)


def pairs():
    if FALSIFY == 'punkt':
        return product(PTS, repeat=2)
    return permutations(PTS, 2)


def branch_pi5():
    """pi'=5, (0,0,1): packets at P0,P1,P2; colour c collides between the
    two packet points other than P_c, with kernel value k_c."""
    lo4 = lo6 = 99
    hi4 = hi6 = 0
    for (P0, P1, P2), (k0, k1, k2) in product(triples(), product(KV, repeat=3)):
        pure = [vec(c0=(P1 ^ P2, k0)), vec(c1=(P0 ^ P2, k1)), vec(c2=(P0 ^ P1, k2))]
        y2 = vec(c0=(P2, k0), c1=(P2, k1))          # Y(P2, null colour 2)
        y0 = vec(c1=(P0, k1), c2=(P0, k2))          # Y(P0, null colour 0)
        y1 = vec(c0=(P1, k0), c2=(P1, k2))          # Y(P1, null colour 1)
        r4 = rank(pure + [y2])
        r6 = rank(pure + [y0, y1, y2])
        lo4, hi4 = min(lo4, r4), max(hi4, r4)
        lo6, hi6 = min(lo6, r6), max(hi6, r6)
    return (lo4, hi4), (lo6, hi6)


def branch_pi4():
    """pi'=4, (0,0,1), seventh Y: packets at P, Q, single Y Z_S with null
    colour 0; colour 0 collides P-Q, colour 1 S-P, colour 2 S-Q."""
    lo4 = lo6 = 99
    hi4 = hi6 = 0
    for (P, Q, S), (k0, k1, k2) in product(triples(), product(KV, repeat=3)):
        pure = [vec(c0=(P ^ Q, k0)), vec(c1=(S ^ P, k1)), vec(c2=(S ^ Q, k2))]
        zs = vec(c1=(S, k1), c2=(S, k2))            # Z_S, null colour 0
        yp = vec(c0=(P, k0), c1=(P, k1))            # Y(P, null colour 2)
        yq = vec(c0=(Q, k0), c2=(Q, k2))            # Y(Q, null colour 1)
        r4 = rank(pure + [zs])
        r6 = rank(pure + [zs, yp, yq])
        lo4, hi4 = min(lo4, r4), max(hi4, r4)
        lo6, hi6 = min(lo6, r6), max(hi6, r6)
    return (lo4, hi4), (lo6, hi6)


def branch_pi3_qr():
    """pi'=3, (0,0,1), Q != R: packet at P, Z_Q (null 2), Z_R (null 1);
    colour 0 collides Q-R, colour 1 P-Q, colour 2 P-R."""
    lo4 = lo6 = 99
    hi4 = hi6 = 0
    for (P, Q, R), (k0, k1, k2) in product(triples(), product(KV, repeat=3)):
        pure = [vec(c0=(Q ^ R, k0)), vec(c1=(P ^ Q, k1)), vec(c2=(P ^ R, k2))]
        zq = vec(c0=(Q, k0), c1=(Q, k1))
        zr = vec(c0=(R, k0), c2=(R, k2))
        y0 = vec(c1=(P, k1), c2=(P, k2))            # Y(P, null colour 0)
        r4 = rank(pure + [zq])
        r6 = rank(pure + [zq, zr, y0])
        lo4, hi4 = min(lo4, r4), max(hi4, r4)
        lo6, hi6 = min(lo6, r6), max(hi6, r6)
    return (lo4, hi4), (lo6, hi6)


def branch_h2():
    """pi'=3, (0,0,1), Q = R (H2), both collisions cheap collinear:
    colours 1 and 2 collide P-Q.  The vectors available there."""
    lo = 99
    hi = 0
    for (P, Q), (k1, k2) in product(pairs(), product(KV, repeat=2)):
        vs = [vec(c1=(P ^ Q, k1)), vec(c2=(P ^ Q, k2)),
              vec(c1=(P, k1), c2=(P, k2)),          # Y(P, null colour 0)
              vec(c1=(Q, k1), c2=(Q, k2))]          # Z_Q + Z_R, normalised
        r = rank(vs)
        lo, hi = min(lo, r), max(hi, r)
    return lo, hi


def main():
    f2 = 69 - 3 * 2 - 60
    print('Lemma S at m = 14, j = 2: f(K) <= 69 - 6 - R(12) = %d' % f2)
    for name, fn in (('pi\'=5 (0,0,1), three cheap collinear', branch_pi5),
                     ('pi\'=4 (0,0,1) seventh Y, three cheap collinear', branch_pi4),
                     ('pi\'=3 (0,0,1) Q!=R, three cheap collinear', branch_pi3_qr)):
        (a, b), (c, d) = fn()
        print('%s:' % name)
        print('   three pure + one Y: rank min %d max %d -> %s'
              % (a, b, 'f(K) >= %d > %d, excluded' % (a, f2) if a > f2 else 'no contradiction'))
        print('   three pure + three Y: rank min %d max %d' % (c, d))
    lo, hi = branch_h2()
    print('H2 (Q = R), two cheap collinear: rank min %d max %d -> %s'
          % (lo, hi, 'excluded' if lo > f2 else 'no contradiction from these vectors'))


if __name__ == '__main__':
    main()
