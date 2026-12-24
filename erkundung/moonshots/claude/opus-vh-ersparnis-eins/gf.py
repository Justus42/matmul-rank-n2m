"""Linear algebra over GF(2^16) (modulus x^16+x^12+x^3+x+1) and over GF(2), with numpy."""
import numpy as np

MOD16 = (1 << 16) | (1 << 12) | (1 << 3) | (1 << 1) | 1
Q = 65535
EXP = np.zeros(2 * Q + 2, dtype=np.int64)
LOG = np.zeros(Q + 1, dtype=np.int64)
_x = 1
for _i in range(Q):
    EXP[_i] = _x
    LOG[_x] = _i
    _x <<= 1
    if _x >> 16:
        _x ^= MOD16
EXP[Q:2 * Q] = EXP[0:Q]


def mul(a, b):
    a = np.asarray(a, dtype=np.int64)
    b = np.asarray(b, dtype=np.int64)
    out = EXP[(LOG[a] + LOG[b]) % Q]
    return np.where((a == 0) | (b == 0), 0, out)


def inv(a):
    return int(EXP[(Q - LOG[a]) % Q])


def smul(s, v):
    """scalar times array"""
    if s == 0:
        return np.zeros_like(v)
    v = np.asarray(v, dtype=np.int64)
    out = EXP[(LOG[v] + LOG[s]) % Q]
    return np.where(v == 0, 0, out)


def rref(M):
    """Row reduce copy of M (rows x cols) over GF(2^16). Returns (R, pivots)."""
    M = np.array(M, dtype=np.int64, copy=True)
    if M.size == 0:
        return M, []
    rows, cols = M.shape
    piv = []
    r = 0
    for c in range(cols):
        if r >= rows:
            break
        nz = np.nonzero(M[r:, c])[0]
        if len(nz) == 0:
            continue
        p = r + nz[0]
        if p != r:
            M[[r, p]] = M[[p, r]]
        M[r] = smul(inv(int(M[r, c])), M[r])
        col = M[:, c].copy()
        col[r] = 0
        idx = np.nonzero(col)[0]
        if len(idx):
            M[idx] ^= mul(col[idx][:, None], M[r][None, :])
        piv.append(c)
        r += 1
    return M[:r], piv


def rank(M):
    M = np.asarray(M)
    if M.size == 0:
        return 0
    return len(rref(M)[1])


def nullspace(M, ncols=None):
    """Basis (rows) of {x : M x = 0}."""
    M = np.asarray(M, dtype=np.int64)
    if ncols is None:
        ncols = M.shape[1]
    if M.size == 0:
        return np.eye(ncols, dtype=np.int64)
    R, piv = rref(M)
    free = [c for c in range(ncols) if c not in piv]
    basis = []
    for f in free:
        x = np.zeros(ncols, dtype=np.int64)
        x[f] = 1
        for i, p in enumerate(piv):
            x[p] = R[i, f]
        basis.append(x)
    if not basis:
        return np.zeros((0, ncols), dtype=np.int64)
    return np.array(basis)


def matvec(M, v):
    """M (r x c) times v (c) over GF(2^16)"""
    P = mul(M, np.asarray(v)[None, :])
    return np.bitwise_xor.reduce(P, axis=1) if P.shape[1] else np.zeros(P.shape[0], dtype=np.int64)


def matmul(A, B):
    A = np.asarray(A, dtype=np.int64)
    B = np.asarray(B, dtype=np.int64)
    out = np.zeros((A.shape[0], B.shape[1]), dtype=np.int64)
    for k in range(A.shape[1]):
        out ^= mul(A[:, k][:, None], B[k][None, :])
    return out


def rank2(M):
    """rank over GF(2) of 0/1 matrix"""
    M = (np.array(M, dtype=np.uint8) & 1).copy()
    if M.size == 0:
        return 0
    rows, cols = M.shape
    r = 0
    for c in range(cols):
        if r >= rows:
            break
        nz = np.nonzero(M[r:, c])[0]
        if len(nz) == 0:
            continue
        p = r + nz[0]
        if p != r:
            M[[r, p]] = M[[p, r]]
        idx = np.nonzero(M[:, c])[0]
        idx = idx[idx != r]
        M[idx] ^= M[r]
        r += 1
    return r


def nullspace2(M, ncols=None):
    M = (np.array(M, dtype=np.uint8) & 1).copy()
    if ncols is None:
        ncols = M.shape[1]
    if M.size == 0:
        return np.eye(ncols, dtype=np.uint8)
    rows, cols = M.shape
    r = 0
    piv = []
    for c in range(cols):
        if r >= rows:
            break
        nz = np.nonzero(M[r:, c])[0]
        if len(nz) == 0:
            continue
        p = r + nz[0]
        if p != r:
            M[[r, p]] = M[[p, r]]
        idx = np.nonzero(M[:, c])[0]
        idx = idx[idx != r]
        M[idx] ^= M[r]
        piv.append(c)
        r += 1
    free = [c for c in range(ncols) if c not in piv]
    basis = []
    for f in free:
        x = np.zeros(ncols, dtype=np.uint8)
        x[f] = 1
        for i, p in enumerate(piv):
            x[p] = M[i, f]
        basis.append(x)
    if not basis:
        return np.zeros((0, ncols), dtype=np.uint8)
    return np.array(basis)
