"""Test schemes with nonzero defects.

A binary scheme is the same thing as a family (T_L), L in F_2^{3x2} \\ 0, of (2m x 3m) matrices over F_2 with
sum_L L_{ia} T_L = M_{ia} (the six slices of the matrix multiplication tensor); its length is sum_L rank T_L.
Move: take L1 != L2, L3 = L1 + L2, and add the same rank-one matrix X to T_L1, T_L2, T_L3.  X is taken from the
column space of T_L1 and the row space of T_L2, so the length grows by at most one per move.
"""
import numpy as np


def f2_rank_decomp(T):
    """Rank-one terms (b, c) with T = sum b c^T over F_2."""
    T = T.copy() % 2
    terms = []
    while T.any():
        i, j = np.argwhere(T)[0]
        bcol = T[:, j].copy()
        crow = T[i, :].copy()
        terms.append((bcol, crow))
        T ^= np.outer(bcol, crow)
    return terms


def to_family(S):
    A, B, C = S
    m = B.shape[2]
    fam = {}
    for a, b, c in zip(A, B, C):
        key = tuple(int(v) for v in a.reshape(-1))
        fam.setdefault(key, np.zeros((2 * m, 3 * m), dtype=np.int64))
        fam[key] ^= np.outer(b.reshape(-1), c.reshape(-1))
    return fam, m


def from_family(fam, m):
    A, B, C = [], [], []
    for key, T in fam.items():
        for bcol, crow in f2_rank_decomp(T):
            A.append(np.array(key, dtype=np.int64).reshape(3, 2))
            B.append(bcol.reshape(2, m))
            C.append(crow.reshape(3, m))
    return np.array(A), np.array(B), np.array(C)


def move(fam, m, rng, mode='col-row'):
    keys = [k for k, T in fam.items() if T.any()]
    L1 = keys[int(rng.integers(len(keys)))]
    while True:
        L2 = tuple(int(v) for v in rng.integers(0, 2, size=6))
        if any(L2) and L2 != L1:
            break
    L3 = tuple(x ^ y for x, y in zip(L1, L2))
    T1 = fam[L1]
    T2 = fam.get(L2, np.zeros_like(T1))
    T3 = fam.get(L3, np.zeros_like(T1))
    def rand_col(T):
        return (T @ rng.integers(0, 2, size=T.shape[1])) % 2
    def rand_row(T):
        return (rng.integers(0, 2, size=T.shape[0]) @ T) % 2
    bcol = rand_col(T1)
    if mode == 'col-row' and T2.any():
        crow = rand_row(T2)
    elif mode == 'col-row3' and T3.any():
        crow = rand_row(T3)
    else:
        crow = rand_row(T1)
    if not bcol.any() or not crow.any():
        return
    X = np.outer(bcol, crow)
    fam[L1] = T1 ^ X
    fam[L2] = T2 ^ X
    fam[L3] = T3 ^ X


def perturb(S, steps, rng):
    fam, m = to_family(S)
    for _ in range(steps):
        move(fam, m, rng, mode=('col-row', 'col-row3', 'own')[int(rng.integers(3))])
    return from_family(fam, m)


LINE_MAPS = [np.array(x) for x in ([[0, 1], [1, 0]], [[1, 1], [0, 1]], [[1, 0], [1, 1]], [[0, 1], [1, 1]], [[1, 1], [1, 0]])]


def same_line(S, count, rng):
    """Append terms that repeat a right factor on one Fano line (this is what makes q > 0 possible):
    for a rank-two term (L1, B1, C1) and L2 = L1 G with G in GL_2(F_2), append either two cancelling terms
    (L2, B1, C') or the triple (L1, B1, C'), (L2, B1, C'), (L1 + L2, B1, C')."""
    A, B, C = [list(x) for x in S]
    m = B[0].shape[1]
    om = [t for t in range(len(A)) if (A[t][:, 0].any() and A[t][:, 1].any() and (A[t][:, 0] != A[t][:, 1]).any())]
    for _ in range(count):
        t1 = om[int(rng.integers(len(om)))]
        L1 = A[t1]
        L2 = (L1 @ LINE_MAPS[int(rng.integers(5))]) % 2
        mode = int(rng.integers(3))
        Cn = C[t1].copy() if mode == 1 else rng.integers(0, 2, size=(3, m))
        if not Cn.any():
            continue
        if mode == 0:
            A += [L2, L2.copy()]; B += [B[t1].copy(), B[t1].copy()]; C += [Cn, Cn.copy()]
        else:
            A += [L1.copy(), L2, (L1 + L2) % 2]; B += [B[t1].copy() for _ in range(3)]; C += [Cn.copy() for _ in range(3)]
    return np.array(A), np.array(B), np.array(C)
