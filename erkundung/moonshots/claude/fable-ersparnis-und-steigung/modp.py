"""Small linear algebra toolkit over a prime field F_p (numpy int64)."""
import json
from fractions import Fraction
import numpy as np

P = 32003  # default prime


def inv(a, p=P):
    return pow(int(a) % p, p - 2, p)


def rref(M, p=P):
    """Return (reduced row echelon form, pivot columns)."""
    A = np.array(M, dtype=np.int64) % p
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
        A[r] = (A[r] * inv(A[r, c], p)) % p
        col = A[:, c].copy()
        col[r] = 0
        idx = np.nonzero(col)[0]
        if len(idx):
            A[idx] = (A[idx] - np.outer(col[idx], A[r])) % p
        piv.append(c)
        r += 1
    return A[:r], piv


def rank(M, p=P):
    M = np.array(M, dtype=np.int64)
    if M.size == 0:
        return 0
    return len(rref(M, p)[1])


def nullspace(M, p=P):
    """Rows of the result span {x : M x = 0}."""
    M = np.array(M, dtype=np.int64) % p
    rows, cols = M.shape
    R, piv = rref(M, p)
    free = [c for c in range(cols) if c not in set(piv)]
    N = np.zeros((len(free), cols), dtype=np.int64)
    for i, f in enumerate(free):
        N[i, f] = 1
        for j, pc in enumerate(piv):
            N[i, pc] = (-R[j, f]) % p
    return N


def frac_mod(s, p=P):
    f = Fraction(s)
    return (f.numerator % p) * inv(f.denominator % p, p) % p


def load_scheme(path, p=P):
    """Return arrays A (r,3,2), B (r,2,m), C (r,3,m) mod p."""
    d = json.load(open(path))
    A = np.array([[[frac_mod(x, p) for x in row] for row in t['u']] for t in d['products']], dtype=np.int64)
    B = np.array([[[frac_mod(x, p) for x in row] for row in t['v']] for t in d['products']], dtype=np.int64)
    C = np.array([[[frac_mod(x, p) for x in row] for row in t['w']] for t in d['products']], dtype=np.int64)
    return A, B, C


def check_brent(A, B, C, p=P):
    """Check sum_t A_t[i,j] B_t[j',l] C_t[i',l'] = [i=i'][j=j'][l=l']."""
    r, n, k = A.shape
    m = B.shape[2]
    T = np.einsum('tij,tkl->tijkl', A, B) % p
    T = T.reshape(r, -1)
    S = (T.T @ C.reshape(r, -1)) % p
    S = S.reshape(n, k, k, m, n, m)
    E = np.zeros_like(S)
    for i in range(n):
        for j in range(k):
            for l in range(m):
                E[i, j, j, l, i, l] = 1
    return bool(np.array_equal(S, E))
