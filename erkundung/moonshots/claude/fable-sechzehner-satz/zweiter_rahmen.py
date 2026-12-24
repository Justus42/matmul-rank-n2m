"""Weighted relations from the second frame (report, section 2.1 and 2.2), over GF(2^16).

For a row v0 in general position let c_t = A_t^T v0.  W~'(v0) is the space of theta~ in K^r such
that theta~ * q(c_t) lies in {(<C_t, N>)_t : v0^T N = 0} for every binary quadratic form q.
The program computes W~'(v0), the weights w_t = theta~_t c_1 c_2 c_3 on the rank-two places and
checks: dim W~' >= 2k, the map theta~ -> w is injective, and (in the catalogue schemes) every w
is a combination of pointwise relations over F_2.  Needs numpy.
"""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from gf2 import BINARY, HK, load

Q = 1 << 16
EXP = np.zeros(2 * Q, dtype=np.int64)
LOG = np.zeros(Q, dtype=np.int64)
_x = 1
for _i in range(Q - 1):
    EXP[_i] = _x
    LOG[_x] = _i
    _x <<= 1
    if _x & Q:
        _x ^= 0x1100B
EXP[Q - 1:2 * (Q - 1)] = EXP[:Q - 1]


def mul(a, b):
    a, b = np.broadcast_arrays(np.asarray(a, dtype=np.int64), np.asarray(b, dtype=np.int64))
    return np.where((a == 0) | (b == 0), 0, EXP[LOG[a] + LOG[b]])


def inv(a):
    return EXP[(Q - 1 - LOG[np.asarray(a, dtype=np.int64)]) % (Q - 1)]


def rref(M):
    A = np.array(M, dtype=np.int64)
    piv = []
    r = 0
    for c in range(A.shape[1]):
        if r == A.shape[0]:
            break
        nz = np.nonzero(A[r:, c])[0]
        if len(nz) == 0:
            continue
        k = r + nz[0]
        if k != r:
            A[[r, k]] = A[[k, r]]
        A[r] = mul(A[r], inv(A[r, c]))
        col = A[:, c].copy()
        col[r] = 0
        idx = np.nonzero(col)[0]
        if len(idx):
            A[idx] ^= mul(col[idx][:, None], A[r][None, :])
        piv.append(c)
        r += 1
    return A[:r], piv


def nullspace(M):
    R, piv = rref(M)
    free = [c for c in range(M.shape[1]) if c not in set(piv)]
    out = np.zeros((len(free), M.shape[1]), dtype=np.int64)
    for i, f in enumerate(free):
        out[i, f] = 1
        for j, pc in enumerate(piv):
            out[i, pc] = R[j, f]
    return out


def run(name, seed):
    m, A, B, C = load(name)
    A, B, C = np.array(A), np.array(B), np.array(C)
    r = A.shape[0]
    k = 5 * m - r
    rng = np.random.default_rng(seed)
    v0 = rng.integers(1, Q, size=3)
    c = np.zeros((r, 2), dtype=np.int64)
    for a in range(2):
        for i in range(3):
            c[:, a] ^= mul(A[:, i, a], v0[i])
    c3 = c[:, 0] ^ c[:, 1]
    q = [mul(c[:, 1], c3), mul(c[:, 0], c3), mul(c[:, 0], c[:, 1])]
    perp = nullspace(v0[None, :])
    CP = np.zeros((r, 2, m), dtype=np.int64)
    for a in range(2):
        for i in range(3):
            CP[:, a, :] ^= mul(C[:, i, :], perp[a, i])
    M = np.zeros((3 * r, r + 6 * m), dtype=np.int64)
    for j in range(3):
        M[j * r + np.arange(r), np.arange(r)] = q[j]
        M[j * r:(j + 1) * r, r + 2 * m * j:r + 2 * m * (j + 1)] = CP.reshape(r, 2 * m)
    theta = nullspace(M)[:, :r]
    dim_w = len(rref(theta)[1]) if theta.shape[0] else 0
    omega = np.array([bool(np.any(A[t, :, 0]) and np.any(A[t, :, 1]) and np.any(A[t, :, 0] ^ A[t, :, 1])) for t in range(r)])
    W = mul(theta, mul(mul(c[:, 0], c[:, 1]), c3)[None, :])[:, omega]
    RW, pivW = rref(W) if W.shape[0] else (W, [])
    colours = [(1, 0), (0, 1), (1, 1)]
    om = np.nonzero(omega)[0]
    pointwise = True
    for w in W:
        for cc in colours:
            sums = {}
            for idx, t in enumerate(om):
                P = tuple(int(x) for x in (A[t, :, 0] * cc[0]) ^ (A[t, :, 1] * cc[1]))
                rho = (B[t, 0, :] * cc[1]) ^ (B[t, 1, :] * cc[0])
                sums[P] = sums.get(P, np.zeros(m, dtype=np.int64)) ^ mul(rho, w[idx])
            pointwise &= not any(np.any(s) for s in sums.values())
    binary = bool(np.all((RW == 0) | (RW == 1)))
    good = dim_w >= 2 * k and len(pivW) == dim_w and pointwise and binary
    print("%s seed %d: k=%d dim W'=%d, rank of weights on Omega=%d, weights are pointwise relations: %s, "
          "defined over F_2: %s" % (name, seed, k, dim_w, len(pivW), pointwise, binary))
    return good


def main():
    good = all([run(name, seed) for name in BINARY + HK for seed in (1, 2)])
    print("all checks passed" if good else "CHECK FAILED")
    return 0 if good else 1


if __name__ == "__main__":
    sys.exit(main())
