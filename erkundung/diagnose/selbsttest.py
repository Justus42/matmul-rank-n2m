# Außerhalb der Stufen, ungeprüft, kein Status.
"""Self-test of gfpoly.py: polynomial arithmetic over GF(2) and GF(3) against
naive list arithmetic, and rank_bareiss (exact over GF(p)(z)) against the
rank at a random point of GF(p^k) for random matrix pencils of low rank.

Usage: python3 selbsttest.py
"""

import os
import random
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from gfpoly import PolyGF2, PolyGF3, ZechField, rank_bareiss  # noqa: E402


def naive_mul(a, b, p):
    r = [0] * (len(a) + len(b))
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            r[i + j] = (r[i + j] + x * y) % p
    return r


def main():
    print("Außerhalb der Stufen, ungeprüft, kein Status.")
    rng = random.Random(1)
    for p, R in ((2, PolyGF2), (3, PolyGF3)):
        for _ in range(3000):
            a = [rng.randrange(p) for _ in range(rng.randrange(1, 9))]
            b = [rng.randrange(p) for _ in range(rng.randrange(1, 9))]
            A, B = R.from_coeffs(a), R.from_coeffs(b)
            assert R.mul(A, B) == R.from_coeffs(naive_mul(a, b, p))
            s = [(x + y) % p for x, y in zip(a + [0] * 10, b + [0] * 10)]
            assert R.add(A, B) == R.from_coeffs(s)
            d = [(x - y) % p for x, y in zip(a + [0] * 10, b + [0] * 10)]
            assert R.sub(A, B) == R.from_coeffs(d)
            if not R.iszero(B):
                assert R.divexact(R.mul(A, B), B) == A
        print("GF(%d)[z]: Addition, Subtraktion, Multiplikation, exakte Division: 3000 Proben OK" % p)
    for p, R, k in ((2, PolyGF2, 16), (3, PolyGF3, 11)):
        F = ZechField(p, k)
        n_ok = 0
        for trial in range(200):
            n, m, s = rng.randrange(3, 40), rng.randrange(2, 16), rng.randrange(1, 10)
            # pencil C0 + z C1 with C_i = X_i Y_i of rank <= s
            C = []
            for _ in range(2):
                X = [[rng.randrange(p) for _ in range(s)] for _ in range(n)]
                Y = [[rng.randrange(p) for _ in range(m)] for _ in range(s)]
                C.append([[sum(X[i][l] * Y[l][j] for l in range(s)) % p for j in range(m)]
                          for i in range(n)])
            rows = [[R.linear(C[0][i][j], C[1][i][j]) for j in range(m)] for i in range(n)]
            r1 = rank_bareiss(rows, R)
            z = F.random_element(rng)
            r2 = F.rank([[F.add(F.from_int(C[0][i][j]), F.mul(z, F.from_int(C[1][i][j])))
                          for j in range(m)] for i in range(n)])
            assert r1 == r2, (r1, r2)
            n_ok += 1
        print("GF(%d): rank_bareiss gegen Rang an Zufallsstelle in GF(%d^%d): %d Proben gleich" % (p, p, k, n_ok))
    print("Selbsttest OK")


if __name__ == "__main__":
    main()
