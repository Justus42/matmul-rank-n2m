"""Second, separately written evaluation of the 18-bit normal form on a sample.

Works with explicit coordinates instead of packed bits: a tensor in A (x) Z is a
3 x 11 matrix (row k = coefficient of the k-th basis vector of A).  The
normalised form is rebuilt from its 18 bits as explicit 2x3 / 2x2 matrices.
Prints "index pure strict relaxed" for every index that is a multiple of N,
in the same format as `normalform sample N`.
"""
import sys

from common import Basis

U = 4
POINTS = range(1, 8)


def vec3(x):
    return [(x >> k) & 1 for k in range(3)]


def proj(P):            # A -> B = A/<U>, U = e_2, B = first two coordinates
    v = vec3(P)
    return (v[0], v[1])


def matvec(M, v):
    return tuple(sum(M[o][k] * v[k] for k in range(len(v))) % 2 for o in range(2))


def form(idx):
    Fs = []
    for i in range(3):
        b = [(idx >> (5 * i + j)) & 1 for j in range(5)]
        Fs.append([[0, b[0], b[1]], [b[2], b[3], b[4]]])
    b = [(idx >> (15 + j)) & 1 for j in range(3)]
    Tm = [[0, b[0]], [b[1], b[2]]]
    return Fs, Tm


def eta(Fs, Tm, z):
    a, bb = z
    out = matvec(Tm, list(bb))
    for i in range(3):
        f = matvec(Fs[i], vec3(a[i]))
        out = ((out[0] + f[0]) % 2, (out[1] + f[1]) % 2)
    return out


def in_span(e, b):
    return e == (0, 0) or e == b


def R(P, alpha, d):
    a = tuple(P if (alpha >> i) & 1 else 0 for i in range(3))
    pb = proj(P)
    return (a, (pb[0] * d, pb[1] * d))


def flat(x, z):
    """x (x) z as a 33-bit integer: row k (coefficient e_k of A) holds z."""
    a, bb = z
    zbits = [((a[i] >> k) & 1) for i in range(3) for k in range(3)] + list(bb)
    out = 0
    for k in range(3):
        if (x >> k) & 1:
            for j, zb in enumerate(zbits):
                if zb:
                    out ^= 1 << (11 * k + j)
    return out


def pure_ok(Fs, Tm, P, z):
    e = eta(Fs, Tm, z)
    pb = proj(P)
    if pb == (0, 0):
        return e == (0, 0)
    return in_span(e, pb)


def evaluate(idx):
    Fs, Tm = form(idx)
    pure = Basis()
    for P in POINTS:
        for alpha in range(8):
            for d in range(2):
                z = R(P, alpha, d)
                if pure_ok(Fs, Tm, P, z):
                    pure.add(flat(P, z))
    strict = pure.copy()
    relaxed = pure.copy()
    for p in POINTS:
        for q in POINTS:
            if p == q:
                continue
            r = p ^ q
            for alpha in range(8):
                for d in range(2):
                    zs = [R(x, alpha, d) for x in (p, q, r)]
                    if all(pure_ok(Fs, Tm, x, z) for x, z in zip((p, q, r), zs)):
                        strict.add(flat(q, zs[0]))
                        relaxed.add(flat(q, zs[0]))
            if U not in (p, q, r):
                continue
            others = [x for x in (p, q, r) if x != U]
            b = proj(others[0])
            assert proj(others[1]) == b
            for alpha in range(8):
                for d0 in range(2):
                    for d1 in range(2):
                        ds = (d0, d1, d0 ^ d1)
                        zs = []
                        good = True
                        for x, dd in zip((p, q, r), ds):
                            a = tuple(x if (alpha >> i) & 1 else 0 for i in range(3))
                            z = (a, (b[0] * dd, b[1] * dd))
                            zs.append(z)
                            if x != U and not in_span(eta(Fs, Tm, z), b):
                                good = False
                        if good:
                            relaxed.add(flat(q, zs[0]))
    return pure.rank, strict.rank, relaxed.rank


def main():
    n = int(sys.argv[1])
    for idx in range(0, 1 << 18, n):
        print(idx, *evaluate(idx))


if __name__ == "__main__":
    main()
