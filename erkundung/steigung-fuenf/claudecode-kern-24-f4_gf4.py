"""Dense linear algebra over F_4 with numpy (uint8 arrays, entries 0..3).

F_4 = {0, 1, w, w^2} encoded as 0, 1, 2, 3 with bit 0 = real part, bit 1 = w part, w^2 = w + 1.
Addition is XOR.  Vectors are 1-d arrays, subspaces are 2-d arrays whose rows span them.
The bilinear pairing used throughout is the standard dot product sum_i u_i v_i (no conjugation).
"""

import numpy as np

MUL = np.array([[0, 0, 0, 0], [0, 1, 2, 3], [0, 2, 3, 1], [0, 3, 1, 2]], dtype=np.uint8)
INV = np.array([0, 1, 3, 2], dtype=np.uint8)
FROB = np.array([0, 1, 3, 2], dtype=np.uint8)  # x -> x^2


def arr(rows, n=None):
    a = np.array(rows, dtype=np.uint8)
    if a.ndim == 1:
        a = a.reshape(0 if a.size == 0 else 1, -1) if a.size else np.zeros((0, n or 0), np.uint8)
    return a


def empty(n):
    return np.zeros((0, n), dtype=np.uint8)


def rref(M):
    """Reduced row echelon form. Returns (R, pivots) with R having len(pivots) rows."""
    M = np.array(M, dtype=np.uint8, copy=True)
    if M.ndim == 1:
        M = M.reshape(1, -1)
    rows, cols = M.shape
    piv = []
    r = 0
    for c in range(cols):
        if r == rows:
            break
        nz = np.nonzero(M[r:, c])[0]
        if nz.size == 0:
            continue
        p = r + nz[0]
        if p != r:
            M[[r, p]] = M[[p, r]]
        M[r] = MUL[INV[M[r, c]]][M[r]]
        col = M[:, c].copy()
        col[r] = 0
        idx = np.nonzero(col)[0]
        if idx.size:
            M[idx] ^= MUL[col[idx][:, None], M[r][None, :]]
        piv.append(c)
        r += 1
    return M[:r], piv


def rank(M):
    if M.shape[0] == 0:
        return 0
    return len(rref(M)[1])


def basis(M):
    if M.shape[0] == 0:
        return M
    return rref(M)[0]


def nullspace(M, n=None):
    """Basis (rows) of {z : M z = 0} (right kernel)."""
    if M.shape[0] == 0:
        n = M.shape[1] if n is None else n
        return np.eye(n, dtype=np.uint8)
    R, piv = rref(M)
    n = M.shape[1]
    free = [c for c in range(n) if c not in set(piv)]
    out = np.zeros((len(free), n), dtype=np.uint8)
    for j, f in enumerate(free):
        out[j, f] = 1
        for i, p in enumerate(piv):
            out[j, p] = R[i, f]  # char 2: -x = x
    return out


def ann(U, n):
    """Annihilator of span(U) under the dot product."""
    if U.shape[0] == 0:
        return np.eye(n, dtype=np.uint8)
    return nullspace(U)


def stack(*Ms):
    Ms = [m for m in Ms if m.shape[0]]
    if not Ms:
        return None
    return np.vstack(Ms)


def span_sum(n, *Ms):
    s = [m for m in Ms if m.shape[0]]
    return basis(np.vstack(s)) if s else empty(n)


def intersect(U, W, n):
    if U.shape[0] == 0 or W.shape[0] == 0:
        return empty(n)
    return ann(stack(ann(U, n), ann(W, n)), n)


def contains(U, v):
    """Is v in span(U)?"""
    if U.shape[0] == 0:
        return not v.any()
    return rank(np.vstack([U, v.reshape(1, -1)])) == rank(U)


def matmul(A, B):
    """Matrix product over F_4."""
    A = np.asarray(A, dtype=np.uint8)
    B = np.asarray(B, dtype=np.uint8)
    out = np.zeros((A.shape[0], B.shape[1]), dtype=np.uint8)
    for k in range(A.shape[1]):
        out ^= MUL[A[:, k][:, None], B[k][None, :]]
    return out


def dot(u, v):
    r = 0
    for x in MUL[u, v]:
        r ^= int(x)
    return r


def scale(c, v):
    return MUL[c][v]


def solve_left(M, T):
    """Coordinates of the rows of T in the basis given by the rows of M (M independent rows).
    Returns array (T.rows x M.rows) or None if some row is not in the span."""
    k = M.shape[0]
    n = M.shape[1]
    # augment [M^T | T^T] and reduce
    aug = np.hstack([M.T, T.T])
    R, piv = rref(aug)
    if any(p >= k for p in piv):
        return None
    sol = np.zeros((k, T.shape[0]), dtype=np.uint8)
    for i, p in enumerate(piv):
        sol[p] = R[i, k:]
    return sol.T


def inverse(M):
    n = M.shape[0]
    aug = np.hstack([M, np.eye(n, dtype=np.uint8)])
    R, piv = rref(aug)
    assert piv[:n] == list(range(n)), "singular"
    return R[:n, n:]


def proj_points(k):
    """Normalized points of P^{k-1}(F_4): first nonzero coordinate 1."""
    from itertools import product
    pts = []
    for v in product(range(4), repeat=k):
        nz = [a for a in v if a]
        if nz and nz[0] == 1:
            pts.append(np.array(v, dtype=np.uint8))
    return pts


def normalize(v):
    nz = np.nonzero(v)[0]
    if nz.size == 0:
        return v
    return MUL[INV[v[nz[0]]]][v]
