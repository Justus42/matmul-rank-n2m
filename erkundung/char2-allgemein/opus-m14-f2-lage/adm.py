"""Probe for the plane form of Satz P (report, Teil 1, section 3.2).

For a subspace S of A (x) U (A = F^3, dim U = j) let
    Adm(S) = { phi : U -> A linear : sum_i P_i ^ phi(u_i) = 0 for all
               sum_i P_i (x) u_i in S }.
The H-maps restricted to U lie in Adm(S) for S = evaluated cut, so
n' >= n - dim Adm(S).  The report derives by hand:
    j = 1, dim S >= 2  =>  Adm = 0        (Satz P)
    j = 2, dim S >= 4  =>  dim Adm <= 1   (plane form)
This program checks both exhaustively over GF(2) and GF(4), and over GF(8)
for j = 1.  For j = 3, dim S = 6 it reports the maximum over GF(2) and the
example S = A (x) U0 with dim Adm = 3, to show why the argument stops at j = 2.
Python 3 standard library only.
"""
import sys
from itertools import combinations, product


class GF:
    """GF(2^k) with elements 0 .. 2^k - 1, polynomial basis."""

    POLY = {1: 0b11, 2: 0b111, 3: 0b1011}

    def __init__(self, k):
        self.k, self.q = k, 1 << k
        mod = self.POLY[k]
        self.mul = [[0] * self.q for _ in range(self.q)]
        for a in range(self.q):
            for b in range(self.q):
                r, x, y = 0, a, b
                while y:
                    if y & 1:
                        r ^= x
                    y >>= 1
                    x <<= 1
                    if x & self.q:
                        x ^= mod
                self.mul[a][b] = r
        self.inv = [0] * self.q
        for a in range(1, self.q):
            self.inv[a] = next(b for b in range(1, self.q) if self.mul[a][b] == 1)

    def rank(self, rows):
        rows = [list(r) for r in rows]
        rk, ncol = 0, len(rows[0]) if rows else 0
        for c in range(ncol):
            piv = next((i for i in range(rk, len(rows)) if rows[i][c]), None)
            if piv is None:
                continue
            rows[rk], rows[piv] = rows[piv], rows[rk]
            iv = self.inv[rows[rk][c]]
            rows[rk] = [self.mul[iv][x] for x in rows[rk]]
            for i in range(len(rows)):
                if i != rk and rows[i][c]:
                    f = rows[i][c]
                    rows[i] = [x ^ self.mul[f][y] for x, y in zip(rows[i], rows[rk])]
            rk += 1
        return rk


PAIRS = [(0, 1), (0, 2), (1, 2)]  # basis of Lambda^2 A


def adm_dim(F, basis, j):
    """basis: list of tensors t, t[i*j + a] = coefficient of e_i (x) u_a.
    Unknown phi[k][a] at position k*j + a.  Returns dim Adm."""
    eqs = []
    for t in basis:
        for (i, k) in PAIRS:
            row = [0] * (3 * j)
            for a in range(j):
                # e_i ^ e_k coefficient of sum t_{ia} e_i ^ phi(u_a) - ...
                row[k * j + a] ^= t[i * j + a]
                row[i * j + a] ^= t[k * j + a]
            eqs.append(row)
    return 3 * j - F.rank(eqs)


def subspaces(F, N, f):
    """All f-dimensional subspaces of F^N, as RREF bases."""
    for piv in combinations(range(N), f):
        free = [(r, c) for r in range(f) for c in range(N)
                if c > piv[r] and c not in piv]
        for vals in product(range(F.q), repeat=len(free)):
            rows = [[0] * N for _ in range(f)]
            for r in range(f):
                rows[r][piv[r]] = 1
            for (r, c), x in zip(free, vals):
                rows[r][c] = x
            yield rows


def survey(F, j, f):
    hist, total = {}, 0
    for S in subspaces(F, 3 * j, f):
        d = adm_dim(F, S, j)
        hist[d] = hist.get(d, 0) + 1
        total += 1
    return total, dict(sorted(hist.items()))


def main():
    print("== C. Adm(S) for evaluated cuts ==")
    for k in (1, 2, 3):
        F = GF(k)
        tot, h = survey(F, 1, 2)
        print(f"GF({F.q}) j=1 dim S=2: {tot} subspaces, dim Adm histogram {h}")
        assert max(h) == 0
    for k in (1, 2):
        F = GF(k)
        for f in (4, 5):
            tot, h = survey(F, 2, f)
            print(f"GF({F.q}) j=2 dim S={f}: {tot} subspaces, dim Adm histogram {h}")
            assert max(h) <= (1 if f == 4 else 0)
    F = GF(1)
    if "--j3" in sys.argv:
        tot, h = survey(F, 3, 6)
        print(f"GF(2) j=3 dim S=6: {tot} subspaces, dim Adm histogram {h}")
    # example: S = A (x) U0 with U0 = <u_0, u_1>
    S = []
    for i in range(3):
        for a in range(2):
            t = [0] * 9
            t[i * 3 + a] = 1
            S.append(t)
    print("example j=3, S = A (x) U0 (dim 6): dim Adm =", adm_dim(F, S, 3))
    print("Checks passed: j=1 gives Adm=0, j=2 and dim S=4 gives dim Adm <= 1.")


if __name__ == "__main__":
    main()
