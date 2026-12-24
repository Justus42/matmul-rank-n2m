"""Flag lemma (report, section 2.3): binary shadow of the second frame.

For an ordered basis (N, N1, N2) of F_2^3 every place t gets the first non-zero vector among
A_t^T N, A_t^T N1, A_t^T N2 in F_2^2 as its leading colour.  For each of the three leading colours u
let d_u be the dimension of the space of scheme relations x (sum_t x_t z(t) = 0) with N^T N(x) = 0
and support in the class of u.  The lemma says d_10 + d_01 + d_11 >= 2k for every flag.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from gf2 import BINARY, HK, places, rank, tensor, parity

POINTS = range(1, 8)


def run(name):
    m, r, L, R, omega = places(name)
    k = 5 * m - r
    z = [sum(tensor(L[t][c], R[t][c], m) << (3 * m * c) for c in range(3)) for t in range(r)]
    cl = [tensor(L[t][0], R[t][1], m) for t in range(r)]
    totals = {}
    for N in POINTS:
        for N1 in POINTS:
            if N1 == N:
                continue
            for N2 in POINTS:
                if N2 in (N, N1, N ^ N1):
                    continue
                lead = []
                for t in range(r):
                    for v in (N, N1, N2):
                        c = (parity(v & L[t][0]), parity(v & L[t][1]))
                        if c != (0, 0):
                            break
                    lead.append(c)
                tot = 0
                for u in ((1, 0), (0, 1), (1, 1)):
                    T = [t for t in range(r) if lead[t] == u]
                    rows = [sum(((z[t] >> bit) & 1) << i for i, t in enumerate(T)) for bit in range(9 * m)]
                    for j in range(m):
                        v = 0
                        for i, t in enumerate(T):
                            b = 0
                            for a in range(3):
                                if (N >> a) & 1:
                                    b ^= (cl[t] >> (a * m + j)) & 1
                            v |= b << i
                        rows.append(v)
                    tot += len(T) - rank(rows)
                totals[(N, N1, N2)] = tot
    lo, hi = min(totals.values()), max(totals.values())
    print("%s: k=%d, flags %d, sum of the three dimensions between %d and %d, lemma holds: %s"
          % (name, k, len(totals), lo, hi, lo >= 2 * k))
    return lo >= 2 * k


def main():
    good = all([run(name) for name in BINARY + HK])
    print("all checks passed" if good else "CHECK FAILED")
    return 0 if good else 1


if __name__ == "__main__":
    sys.exit(main())
