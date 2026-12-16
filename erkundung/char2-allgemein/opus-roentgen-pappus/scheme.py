"""Load a <3,2,m> scheme from repo JSON, check Brent exactly, build the
objects of Lemma 1 (Sol §1) and Lemma 2 (Sol §2).

Encoding (from erkundung/steigung-fuenf/pappus/begleitchat-pruefung-json.py):
  Z[x][y] = sum_t w_t[x][y] * <u_t, X> * <v_t, Y>,  X 3x2, Y 2xm, Z = X Y,
  u_t 3x2, v_t 2xm, w_t 3xm.
Mapping to Lemma 1: a = u_t[:,0], b = u_t[:,1] (columns of u_t, in A = F^3),
p = v_t[0,:], q = v_t[1,:] (rows of v_t, in U = F^m).  The product form
<u_t,X><v_t,Y> has coefficient u[i][j]*v[l][k] at X_ij Y_lk; grouping by the
middle pair (j,l) = (0,0),(0,1),(1,0),(1,1) gives
  w = (a(x)p, a(x)q, b(x)p, b(x)q) in E^4,  E = A (x) U, index i*m+k.
The target Z_xk = X_x0 Y_0k + X_x1 Y_1k has vector (e,0,0,e), e = e_x (x) e_k.
"""
import json
import numpy as np
from ff import Field, field_from_ring


def load(path, F=None):
    d = json.load(open(path))
    if F is None:
        F = field_from_ring(d['ring'])
    p = F.p
    def conv(x):
        x = int(x)
        if F.k == 1:
            return x % p
        assert 0 <= x < F.q
        return x
    m = d['m']; r = d['rank']
    U = np.array([[[conv(x) for x in row] for row in t['u']] for t in d['products']], dtype=np.int32)
    V = np.array([[[conv(x) for x in row] for row in t['v']] for t in d['products']], dtype=np.int32)
    W = np.array([[[conv(x) for x in row] for row in t['w']] for t in d['products']], dtype=np.int32)
    assert U.shape == (r, 3, 2) and V.shape == (r, 2, m) and W.shape == (r, 3, m)
    return dict(F=F, m=m, r=r, U=U, V=V, W=W, d=d)


def brent_ok(S):
    """Exact check of the full trilinear identity: for all (i,j),(l,k),(x,y):
    sum_t u[i][j] v[l][k] w[x][y] = [i==x][k==y][j==l]."""
    F, m, r = S['F'], S['m'], S['r']
    P = np.zeros((r, 6 * 2 * m), dtype=np.int32)
    for t in range(r):
        P[t] = F.MUL[S['U'][t].reshape(-1)[:, None], S['V'][t].reshape(-1)[None, :]].reshape(-1)
    Wm = S['W'].reshape(r, 3 * m)
    T = F.matmul(P.T, Wm)          # (6*2m) x (3m)
    T = T.reshape(3, 2, 2, m, 3, m)
    target = np.zeros_like(T)
    for i in range(3):
        for j in range(2):
            for k in range(m):
                target[i, j, j, k, i, k] = 1
    return int(np.sum(T != target)), T


def wvec(F, a, b, p, q):
    m = len(p)
    ap = F.MUL[a[:, None], p[None, :]].reshape(-1)
    aq = F.MUL[a[:, None], q[None, :]].reshape(-1)
    bp = F.MUL[b[:, None], p[None, :]].reshape(-1)
    bq = F.MUL[b[:, None], q[None, :]].reshape(-1)
    return np.concatenate([ap, aq, bp, bq])


def rows(S):
    F = S['F']
    return np.array([wvec(F, S['U'][t][:, 0], S['U'][t][:, 1], S['V'][t][0], S['V'][t][1])
                     for t in range(S['r'])], dtype=np.int32)


def nu(F, w, n):
    """nu(x1,x2,x3,x4) = (x2, x4 - x1, -x3), blocks of length n."""
    x1, x2, x3, x4 = w[..., :n], w[..., n:2 * n], w[..., 2 * n:3 * n], w[..., 3 * n:]
    return np.concatenate([x2, F.SUB[x4, x1], F.NEG[x3]], axis=-1)


def diag_basis(m):
    n = 3 * m
    D = np.zeros((n, 4 * n), dtype=np.int32)
    for e in range(n):
        D[e, e] = 1; D[e, 3 * n + e] = 1
    return D


def frame(S, s):
    """GL2 change of the middle index: a' = a + s b, q' = q - s p
    (s = None means s = infinity: a' = b, q' = p up to sign/scale).
    Returns arrays a' (r x 3), q' (r x m) and also b', p'.
    The product form is unchanged:  (a,b)(p;q) = (a',b')(p';q') with
    g = [[1,0],[s,1]] -> a'=a+s b, b'=b ; p' = p - s q ... we use the
    convention below which is a valid change of basis of the middle index."""
    F = S['F']
    a = S['U'][:, :, 0]; b = S['U'][:, :, 1]; p = S['V'][:, 0, :]; q = S['V'][:, 1, :]
    if s is None:
        # swap the two middle indices: a'=b, b'=a, p'=q, q'=p
        return b, a, q, p
    # middle basis change: X Y = (X g)(g^{-1} Y), g = [[1,0],[s,1]]:
    # columns (a,b) -> (a + s b, b); rows (p;q) -> (p ; q - s p)
    a2 = F.ADD[a, F.MUL[s, b]]
    q2 = F.SUB[q, F.MUL[s, p]]
    return a2, b, p, q2


def objects(S, s=0):
    """dim M, D in M, B = nu(M) (in the frame s), V1, V_vert."""
    F, m, r = S['F'], S['m'], S['r']
    n = 3 * m
    a, b, p, q = frame(S, s)
    R = np.array([wvec(F, a[t], b[t], p[t], q[t]) for t in range(r)], dtype=np.int32)
    Mb = F.rowbasis(R)
    D = diag_basis(m)
    DinM = F.rank(np.concatenate([Mb, D])) == len(Mb)
    Bfull = nu(F, Mb, n)
    Bb = F.rowbasis(Bfull)
    V1 = F.rowbasis(Bb[:, :n])
    # V_vert = {(l,n) : (0,l,n) in B}
    Ker = F.nullspace(Bb[:, :n].T)           # combinations with zero first block
    Vv = F.rowbasis(F.matmul(Ker, Bb[:, n:])) if len(Ker) else np.zeros((0, 2 * n), dtype=np.int32)
    return dict(R=R, M=Mb, dimM=len(Mb), DinM=DinM, B=Bb, V1=V1, Vvert=Vv, a=a, b=b, p=p, q=q)
