"""Bigraded growth of P = D(A0) X(J phi0) M inside K^r under V_n = <1, D1, D2> (rows, colour phi0 fixed)
and U_n = <1, E> (colours, row v0 fixed).  h(i,j) = dim V_n^i U_n^j P.
Known anchors: h(1,0) = dim ker W - g,  h(1,1) = dim ker(pi W) - g,  h(1,j) = r - (j-th colon of the transposed frame)."""
import sys, os, glob
import numpy as np
from modp import P, load_scheme, rank, nullspace, inv, rref


def span(M):
    return rref(M)[0]


def analyse(path, rng, imax=3, jmax=4):
    A, B, C = load_scheme(path)
    r, m = A.shape[0], B.shape[2]
    while True:
        Vb = rng.integers(0, P, size=(3, 3))
        phi0 = rng.integers(1, P, size=2); phi1 = rng.integers(1, P, size=2)
        d = [np.einsum('i,tij,j->t', Vb[a], A, phi0) % P for a in range(3)]
        e1 = np.einsum('i,tij,j->t', Vb[0], A, phi1) % P
        if rank(Vb) == 3 and np.all(d[0] != 0) and (phi0[0] * phi1[1] - phi0[1] * phi1[0]) % P:
            break
    d0inv = np.array([inv(x) for x in d[0]])
    D1 = d[1] * d0inv % P; D2 = d[2] * d0inv % P; E = e1 * d0inv % P
    u1 = np.array([phi0[1], (-phi0[0]) % P])
    X1 = (np.einsum('j,tjl->lt', u1, B) % P) * d[0][None, :] % P      # m x r rows
    tab = {}
    base = span(X1)
    rowV = base
    for i in range(imax + 1):
        cur = rowV
        for j in range(jmax + 1):
            tab[(i, j)] = cur.shape[0]
            if j < jmax:
                cur = span(np.concatenate([cur, cur * E[None, :] % P])) if cur.shape[0] < r else cur
        if i < imax:
            rowV = span(np.concatenate([rowV, rowV * D1[None, :] % P, rowV * D2[None, :] % P])) if rowV.shape[0] < r else rowV
    return m, r, tab


if __name__ == '__main__':
    rng = np.random.default_rng(9)
    here = os.path.dirname(os.path.abspath(__file__))
    base = os.path.join(here, '..', '..', '..', 'steigung-fuenf', 'pappus')
    vdir = os.path.join(here, '..', '..', '..', '..', 'verfahren')
    files = [os.path.join(vdir, f) for f in ['3x2x5-r25-hk71.json', '3x2x6-r30-hk71.json', '3x2x8-r40-hk71.json']]
    files += [os.path.join(base, f) for f in ['3x2x13-r64-q-from3.json', '3x2x16-r79-q.json', '3x2x25-r123-q-f27.json', '3x2x27-r133-q-g2.json', '3x2x99-r486-q-f108.json']]
    for f in files:
        m, r, tab = analyse(f, rng)
        print(os.path.basename(f), 'm', m, 'r', r, 'k', 5 * m - r)
        for i in range(4):
            print('   i=%d:' % i, [tab[(i, j)] for j in range(5)])
