"""Linear algebra over GF(2^16) and loading of binary <3,2,m> schemes.

Field: GF(2)[x]/(x^16 + x^12 + x^3 + x + 1).  Vectors are numpy int64 arrays, subspaces are
row-reduced matrices whose rows form a basis.
"""
import json
import os
import numpy as np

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
    a = np.asarray(a, dtype=np.int64)
    b = np.asarray(b, dtype=np.int64)
    a, b = np.broadcast_arrays(a, b)
    return np.where((a == 0) | (b == 0), 0, EXP[LOG[a] + LOG[b]])


def inv(a):
    a = np.asarray(a, dtype=np.int64)
    assert np.all(a != 0)
    return EXP[(Q - 1 - LOG[a]) % (Q - 1)]


def rref(M):
    A = np.array(M, dtype=np.int64).copy()
    if A.ndim != 2 or A.size == 0:
        return np.zeros((0, A.shape[1] if A.ndim == 2 else 0), dtype=np.int64), []
    rows, cols = A.shape
    piv = []
    r = 0
    for c in range(cols):
        if r == rows:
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


def rank(M):
    M = np.asarray(M)
    return 0 if M.size == 0 else len(rref(M)[1])


def nullspace(M):
    """Basis (rows) of {x : M x = 0}."""
    M = np.asarray(M, dtype=np.int64)
    rows, cols = M.shape
    R, piv = rref(M)
    pset = set(piv)
    free = [c for c in range(cols) if c not in pset]
    N = np.zeros((len(free), cols), dtype=np.int64)
    for i, f in enumerate(free):
        N[i, f] = 1
        for j, pc in enumerate(piv):
            N[i, pc] = R[j, f]
    return N


def matmul(a, b):
    a = np.asarray(a, dtype=np.int64)
    b = np.asarray(b, dtype=np.int64)
    out = np.zeros((a.shape[0], b.shape[1]), dtype=np.int64)
    for j in range(a.shape[1]):
        out ^= mul(a[:, j][:, None], b[j][None, :])
    return out


def span(*mats):
    mats = [np.asarray(x, dtype=np.int64) for x in mats if np.asarray(x).size]
    if not mats:
        return None
    return rref(np.concatenate(mats, axis=0))[0]


def left_kernel(M):
    """Rows c with c M = 0."""
    return nullspace(np.asarray(M, dtype=np.int64).T)


def solve_rows(basis, targets):
    """Coefficients c with c @ basis = targets (rows); asserts solvability."""
    basis = np.asarray(basis, dtype=np.int64)
    targets = np.asarray(targets, dtype=np.int64)
    nb = basis.shape[0]
    # row reduce [basis^T | targets^T]
    aug = np.concatenate([basis.T, targets.T], axis=1)
    R, piv = rref(aug)
    assert all(p < nb for p in piv), 'target not in span'
    assert len(piv) == nb, 'basis not independent'
    return R[:nb, nb:].T


def in_span(basis, vecs):
    basis = np.asarray(basis, dtype=np.int64)
    vecs = np.asarray(vecs, dtype=np.int64)
    if vecs.size == 0:
        return True
    if basis.size == 0:
        return not np.any(vecs)
    return rank(np.concatenate([basis, vecs], axis=0)) == rank(basis)


def intersect(A, B):
    """Basis of rowspace(A) ∩ rowspace(B)."""
    A = np.asarray(A, dtype=np.int64)
    B = np.asarray(B, dtype=np.int64)
    if A.size == 0 or B.size == 0:
        return np.zeros((0, A.shape[1] if A.ndim == 2 else B.shape[1]), dtype=np.int64)
    ns = nullspace(np.concatenate([A, B], axis=0).T)
    if ns.shape[0] == 0:
        return np.zeros((0, A.shape[1]), dtype=np.int64)
    return rref(matmul(ns[:, :A.shape[0]], A))[0]


def colon(Sp, target, ops):
    """Basis of {x in rowspace(Sp) : op*x in rowspace(target) for all ops}."""
    d, r = Sp.shape
    if d == 0:
        return Sp
    blocks = []
    for i, op in enumerate(ops):
        row = [mul(Sp, op[None, :])]
        for j in range(len(ops)):
            row.append(target if j == i else np.zeros_like(target))
        blocks.append(np.concatenate(row, axis=0).T)
    ns = nullspace(np.concatenate(blocks, axis=0))
    c = ns[:, :d]
    if c.shape[0] == 0:
        return np.zeros((0, r), dtype=np.int64)
    return rref(matmul(c, Sp))[0]


def dim(X):
    return 0 if X is None else np.asarray(X).shape[0]


# ---------------------------------------------------------------- schemes

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.normpath(os.path.join(HERE, '..', '..', '..', '..'))


def load(path):
    d = json.load(open(os.path.join(ROOT, path)))
    conv = lambda M: np.array([[int(x) & 1 for x in row] for row in M], dtype=np.int64)
    A = np.array([conv(t['u']) for t in d['products']])
    B = np.array([conv(t['v']) for t in d['products']])
    C = np.array([conv(t['w']) for t in d['products']])
    return A, B, C


def naive(m):
    A, B, C = [], [], []
    for i in range(3):
        for j in range(2):
            for l in range(m):
                a = np.zeros((3, 2), dtype=np.int64); a[i, j] = 1
                b = np.zeros((2, m), dtype=np.int64); b[j, l] = 1
                c = np.zeros((3, m), dtype=np.int64); c[i, l] = 1
                A.append(a); B.append(b); C.append(c)
    return np.array(A), np.array(B), np.array(C)


def direct_sum(S1, S2):
    A1, B1, C1 = S1
    A2, B2, C2 = S2
    m1, m2 = B1.shape[2], B2.shape[2]
    pad = lambda X, l, r: np.concatenate(
        [np.zeros(X.shape[:2] + (l,), dtype=np.int64), X, np.zeros(X.shape[:2] + (r,), dtype=np.int64)], axis=2)
    return (np.concatenate([A1, A2]), np.concatenate([pad(B1, 0, m2), pad(B2, m1, 0)]),
            np.concatenate([pad(C1, 0, m2), pad(C2, m1, 0)]))


def twist(S, P, Qm):
    """Apply an F_2 base change: A -> P A Qm (P in GL3(F2), Qm in GL2(F2)) on the left factors,
    with the compensating change on B and C, so that the result is again a binary scheme."""
    A, B, C = S
    Pi = gl_inv2(P)
    Qi = gl_inv2(Qm)
    # new scheme computes X Y via  X' = P^T X Qm^T ... we simply transform the trilinear form:
    # sum_t <A_t, X><B_t, Y> C_t = XY.  Put X = P^{-1} X' Qm^{-1}, Y = Qm Y', then X Y = P^{-1} X' Y'.
    A2 = np.array([(Pi.T @ a @ Qi.T) % 2 for a in A])
    B2 = np.array([(Qm.T @ b) % 2 for b in B])
    C2 = np.array([(P @ c) % 2 for c in C])
    return A2, B2, C2


def gl_inv2(M):
    n = M.shape[0]
    aug = np.concatenate([M % 2, np.eye(n, dtype=np.int64)], axis=1)
    r = 0
    for c in range(n):
        piv = [i for i in range(r, n) if aug[i, c]]
        assert piv
        aug[[r, piv[0]]] = aug[[piv[0], r]]
        for i in range(n):
            if i != r and aug[i, c]:
                aug[i] ^= aug[r]
        r += 1
    return aug[:, n:]


def check_brent_f2(S):
    A, B, C = S
    r, m = A.shape[0], B.shape[2]
    for i in range(3):
        for j in range(2):
            lhs = np.zeros((2 * m, 3 * m), dtype=np.int64)
            for t in np.nonzero(A[:, i, j])[0]:
                lhs ^= np.outer(B[t].reshape(-1), C[t].reshape(-1))
            rhs = np.zeros((2 * m, 3 * m), dtype=np.int64)
            for l in range(m):
                rhs[j * m + l, i * m + l] = 1
            if not np.array_equal(lhs, rhs):
                return False
    return True

