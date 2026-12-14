#!/usr/bin/env python3
"""Independent check of Satz C, steps (C4)-(C6), in the model of (C3):
  U = F*Ex0 + (Ex1, Ex2, Ex3) + F*y'   (5-dim; the first summand is D),
  Q = Sym^2(Xbar), Xbar = <x1, x2, x3>,
  F_i(Ex0) = 0, F_i(Ex_j) = x_i x_j, F_i(y') = q_i  (q_i in Sym^2 Xbar).
H(u, v, w) = (F2 u + F3 v, -F1 u + F3 w, -F1 v - F2 w) has a 15-dim domain and
an 18-dim target.  Claims: rank H = 8 + dim<M12, M13, M23>, with the minors
M_ij = x_i q_j - x_j q_i in Sym^3; rank H lies in {8, 10, 11}; rank 8 iff
q_i = x_i v for a common linear form v.
Batch Gaussian elimination with numpy, written independently of the
appendix script of erkundung/claude-425-teilsymmetrien.md."""
import itertools
import random
import sys
import numpy as np

MON2 = [(0, 0), (0, 1), (0, 2), (1, 1), (1, 2), (2, 2)]
MON3 = sorted({tuple(sorted(c)) for c in itertools.product(range(3), repeat=3)})
I2 = {mm: k for k, mm in enumerate(MON2)}
I3 = {mm: k for k, mm in enumerate(MON3)}


def batch_rank(M, p):
    """ranks of a batch of matrices M (B x R x C) over GF(p)."""
    M = M.copy() % p
    B, R, C = M.shape
    rk = np.zeros(B, dtype=np.int64)
    inv = np.zeros(p, dtype=np.int64)
    for a in range(1, p):
        inv[a] = pow(a, p - 2, p)
    ar = np.arange(B)
    for c in range(C):
        # candidate pivot rows: index >= rk with nonzero entry in column c
        rowidx = np.arange(R)[None, :]
        cand = (M[:, :, c] != 0) & (rowidx >= rk[:, None])
        has = cand.any(axis=1)
        piv = np.argmax(cand, axis=1)
        sel = ar[has]
        if sel.size == 0:
            continue
        pr, tr = piv[sel], rk[sel]
        # swap pivot row into position rk
        rowp = M[sel, pr, :].copy()
        rowt = M[sel, tr, :].copy()
        M[sel, tr, :] = rowp
        M[sel, pr, :] = rowt
        # normalize
        pv = M[sel, tr, c]
        M[sel, tr, :] = (M[sel, tr, :] * inv[pv][:, None]) % p
        # eliminate column c in all other rows
        prow = M[sel, tr, :]                      # (s, C)
        fac = M[sel, :, c].copy()                 # (s, R)
        fac[np.arange(sel.size), tr] = 0
        M[sel] = (M[sel] - fac[:, :, None] * prow[:, None, :]) % p
        rk[sel] += 1
    return rk


def build(q, p):
    """q: array (B, 3, 6) -> H matrices (B, 18, 15) and minor matrices (B, 3, 10)."""
    B = q.shape[0]
    F = np.zeros((B, 3, 6, 5), dtype=np.int64)    # F[b, i] : U(5) -> Sym^2(6)
    for i in range(3):
        for j in range(3):
            F[:, i, I2[tuple(sorted((i, j)))], 1 + j] = 1
        F[:, i, :, 4] = q[:, i, :]
    H = np.zeros((B, 18, 15), dtype=np.int64)
    # inputs: u = c12 (cols 0-4), v = c13 (5-9), w = c23 (10-14)
    blocks = {(0, 0): (1, 1), (0, 1): (2, 1), (1, 0): (0, -1), (1, 2): (2, 1),
              (2, 1): (0, -1), (2, 2): (1, -1)}
    for (out, inp), (fi, sgn) in blocks.items():
        H[:, 6 * out:6 * out + 6, 5 * inp:5 * inp + 5] = (sgn * F[:, fi]) % p
    # minors M_ij = x_i q_j - x_j q_i in Sym^3
    Mi = np.zeros((B, 3, 10), dtype=np.int64)
    for k, (i, j) in enumerate([(0, 1), (0, 2), (1, 2)]):
        for a, mon in enumerate(MON2):
            Mi[:, k, I3[tuple(sorted(mon + (i,)))]] += q[:, j, a]
            Mi[:, k, I3[tuple(sorted(mon + (j,)))]] -= q[:, i, a]
    return H % p, Mi % p


def is_xv(q, p):
    """q_i = x_i * v for some linear v (v = (v0, v1, v2))?  brute force over v."""
    B = q.shape[0]
    res = np.zeros(B, dtype=bool)
    for v in itertools.product(range(p), repeat=3):
        t = np.zeros((3, 6), dtype=np.int64)
        for i in range(3):
            for j in range(3):
                t[i, I2[tuple(sorted((i, j)))]] += v[j]
        res |= np.all((q - t[None]) % p == 0, axis=(1, 2))
    return res


def report(q, p, label, check_xv=True):
    H, Mi = build(q, p)
    h = batch_rank(H, p)
    mr = batch_rank(Mi, p)
    vals, cnt = np.unique(h, return_counts=True)
    print(f'{label}: p={p}, samples={len(h)}, rank H distribution',
          dict(zip(vals.tolist(), cnt.tolist())),
          '| h == 8 + rank(minors) everywhere:', bool(np.all(h == 8 + mr)))
    if check_xv:
        xv = is_xv(q, p)
        print('   rank 8  <=>  q_i = x_i v :', bool(np.all((h == 8) == xv)),
              '(#xv =', int(xv.sum()), ')')
    return h


if __name__ == '__main__':
    # exhaustive over GF(2): all 2^18 choices of (q1, q2, q3)
    bits = np.arange(1 << 18, dtype=np.int64)
    q = ((bits[:, None] >> np.arange(18)[None, :]) & 1).reshape(-1, 3, 6)
    report(q, 2, 'exhaustive GF(2)')
    rng = np.random.default_rng(7)
    for p in (3, 5, 7, 101):
        for dens in (1.0, 0.5, 0.25):
            q = rng.integers(0, p, size=(40000, 3, 6))
            mask = rng.random((40000, 3, 6)) < dens
            q = q * mask
            report(q, p, f'random density {dens}', check_xv=(p <= 7))
    # structured: q_i = x_i v + small perturbation (near the rank-8 locus)
    for p in (3, 5, 7):
        B = 40000
        v = rng.integers(0, p, size=(B, 3))
        q = np.zeros((B, 3, 6), dtype=np.int64)
        for i in range(3):
            for j in range(3):
                q[:, i, I2[tuple(sorted((i, j)))]] += v[:, j]
        pert = rng.integers(0, p, size=(B, 3, 6)) * (rng.random((B, 3, 6)) < 0.08)
        report((q + pert) % p, p, 'near x_i v')
    # exhaustive over GF(3) for q_3 = 0 and q_2 restricted (3^12 choices)
    bits = np.arange(3 ** 12, dtype=np.int64)
    dig = np.stack([(bits // 3 ** k) % 3 for k in range(12)], axis=1)
    q = np.zeros((len(bits), 3, 6), dtype=np.int64)
    q[:, 0, :] = dig[:, :6]
    q[:, 1, :] = dig[:, 6:]
    report(q, 3, 'exhaustive GF(3), q3 = 0')
