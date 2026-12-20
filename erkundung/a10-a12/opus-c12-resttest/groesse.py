"""Size of the residual test for C12 (m=12, r=59) over F2. Standard library only.

1. Left types: 63 nonzero binary 3x2 matrices, 21 of rank one, 42 of rank two.
2. Orbits of left multisets (size 59, omega of rank two) under GL3(F2) x GL2(F2)
   acting by alpha -> g alpha h^T, exact by Burnside.
3. Right side: number of binary bits and the order of GL12(F2).
"""
from itertools import product
from math import comb, log2, lgamma, log

M, R = 12, 59
OMEGAS = range(13, 18)   # |Omega| = 13 + u + d + q, Astra section 7


def matmul(X, Y, n, k, l):
    return tuple(tuple(sum(X[i][s] & Y[s][j] for s in range(k)) & 1 for j in range(l)) for i in range(n))


def mats(n, l):
    for bits in range(1 << (n * l)):
        yield tuple(tuple(bits >> (i * l + j) & 1 for j in range(l)) for i in range(n))


def det_nonzero(X, n):
    rows = [sum(X[i][j] << j for j in range(n)) for i in range(n)]
    basis = {}
    for x in rows:
        while x and x.bit_length() in basis:
            x ^= basis[x.bit_length()]
        if not x:
            return False
        basis[x.bit_length()] = x
    return True


def left_rank(a):
    c0 = tuple(r[0] for r in a); c1 = tuple(r[1] for r in a)
    z = (0, 0, 0)
    if c0 == z and c1 == z:
        return 0
    return 1 if c0 == z or c1 == z or c0 == c1 else 2


def polymul(p, q, deg):
    out = [0] * (deg + 1)
    for i, x in enumerate(p):
        if x:
            for j, y in enumerate(q[:deg + 1 - i]):
                out[i + j] += x * y
    return out


def series(cycles, deg):
    s = [1] + [0] * deg
    for c in cycles:
        f = [1 if i % c == 0 else 0 for i in range(deg + 1)]
        s = polymul(s, f, deg)
    return s


def main():
    alphas = [a for a in mats(3, 2) if left_rank(a)]
    print("left types", len(alphas), "rank one", sum(left_rank(a) == 1 for a in alphas),
          "rank two", sum(left_rank(a) == 2 for a in alphas))
    GL3 = [g for g in mats(3, 3) if det_nonzero(g, 3)]
    GL2 = [h for h in mats(2, 2) if det_nonzero(h, 2)]
    print("|GL3(F2)|", len(GL3), "|GL2(F2)|", len(GL2))
    idx = {a: i for i, a in enumerate(alphas)}
    total = {w: 0 for w in OMEGAS}
    for g, h in product(GL3, GL2):
        hT = tuple(zip(*h))
        perm = [idx[matmul(matmul(g, a, 3, 3, 2), hT, 3, 2, 2)] for a in alphas]
        seen = [False] * len(alphas)
        cyc = {1: [], 2: []}
        for i in range(len(alphas)):
            if not seen[i]:
                L = 0; j = i
                while not seen[j]:
                    seen[j] = True; j = perm[j]; L += 1
                cyc[left_rank(alphas[i])].append(L)
        s2 = series(cyc[2], R); s1 = series(cyc[1], R)
        for w in OMEGAS:
            total[w] += s2[w] * s1[R - w]
    G = len(GL3) * len(GL2)
    print("orbits of left multisets (Burnside, exact):")
    allorb = 0
    for w in OMEGAS:
        assert total[w] % G == 0
        orb = total[w] // G
        allorb += orb
        naive = comb(42 + w - 1, w) * comb(21 + R - w - 1, R - w)
        print(f"  |Omega|={w} |Y|={R-w}: multisets {naive} (2^{log2(naive):.1f}), orbits {orb} (2^{log2(orb):.1f})")
    print(f"  sum over |Omega|=13..17: {allorb} orbits (2^{log2(allorb):.1f})")
    gl12 = 1
    for i in range(M):
        gl12 *= (1 << M) - (1 << i)
    right_bits = R * 2 * M
    perm = lgamma(R + 1) / log(2)   # permutations of terms with equal left factor: at most 59!
    rb = R * log2((1 << 2 * M) - 1)
    print(f"right data per ordered left list: (2^24-1)^59 = 2^{rb:.1f}; log2|GL12(F2)| = {log2(gl12):.1f},"
          f" log2(59!) = {perm:.1f}; orbits of right data per left list >= 2^{rb - log2(gl12) - perm:.0f} (before Brent)")
    # whole naive space of unordered schemes, by size estimate log2 C(N+R-1, R), N = 63 (2^24-1)
    N = 63 * ((1 << 2 * M) - 1)
    lc = (lgamma(N + R) - lgamma(R + 1) - lgamma(N)) / log(2)
    print(f"unordered (left,right) multisets of size 59: 2^{lc:.0f}; divided by |GL3 x GL2 x GL12| >= 2^{lc - log2(gl12) - log2(G):.0f} orbits")
    # Brent as SAT: variables and equations
    print(f"Brent system: {R*(6+2*M+3*M)} unknowns, {6*2*M*3*M} cubic equations over F2")


if __name__ == '__main__':
    main()
