"""Transposed frame: <3,2,m> read as <2,3,m> (first matrix A^T, second matrix N, output paired with B).
Same diagonal D(A0)^{-1}; one operator E = D(v0 phi1^T)/D(v0 phi0^T) with values on the projective line of colours.
  P' = {(<C_t,N>)_t : N has zero v0-row}           (dim 2m)
  chain  h'(1) = dim P', h'(0) = dim (P' : E), h'(-1), ...   and upward dim(P' + E P'), ...
  Jordan part: vectors of P' supported on one eigenvalue class of E.
"""
import sys, os, glob
import numpy as np
from modp import P, load_scheme, rank, nullspace, inv, rref


def colon(Pm, e):
    """Rows of Pm span a subspace; return rows spanning {x in span : e*x in span}."""
    d, r = Pm.shape
    # x = c Pm ; need e*x = c' Pm  ->  c (Pm*e) - c' Pm = 0
    M = np.concatenate([(Pm * e[None, :]) % P, (-Pm) % P], axis=0).T   # r x 2d
    ns = nullspace(M)
    c = ns[:, :d]
    out = (c @ Pm) % P
    R, piv = rref(out)
    return R


def analyse(path, rng):
    A, B, C = load_scheme(path)
    r, m = A.shape[0], B.shape[2]
    k = 5 * m - r
    while True:
        Vb = rng.integers(0, P, size=(3, 3))
        phi0 = rng.integers(1, P, size=2); phi1 = rng.integers(1, P, size=2)
        d0 = np.einsum('i,tij,j->t', Vb[0], A, phi0) % P
        d1 = np.einsum('i,tij,j->t', Vb[0], A, phi1) % P
        if rank(Vb) == 3 and np.all(d0 != 0) and (phi0[0] * phi1[1] - phi0[1] * phi1[0]) % P:
            break
    e = (d1 * np.array([inv(x) for x in d0])) % P
    # P' : N = psi_a (x) x, a = 1,2 (functionals vanishing on... rows complementary to v0): theta_t = psi_a C_t x
    aug = np.concatenate([Vb.T % P, np.eye(3, dtype=np.int64)], axis=1)
    R, _ = rref(aug)
    psi = R[:, 3:]
    if not np.array_equal((psi @ Vb.T) % P, np.eye(3, dtype=np.int64)):
        psi = psi.T % P
    assert np.array_equal((psi @ Vb.T) % P, np.eye(3, dtype=np.int64))
    rows = []
    for a in (1, 2):
        rows.append(np.einsum('i,til->lt', psi[a], C) % P)      # m x r
    Pm = np.concatenate(rows, axis=0)
    Pm, _ = rref(Pm)
    out = dict(m=m, r=r, k=k, dimP=Pm.shape[0])
    chain = [Pm.shape[0]]
    cur = Pm
    for _ in range(6):
        cur = colon(cur, e) if cur.shape[0] else cur
        chain.append(cur.shape[0])
        if cur.shape[0] == 0:
            break
    out['down'] = chain
    up = [Pm.shape[0]]
    cur = Pm
    for _ in range(4):
        cur = rref(np.concatenate([cur, (cur * e[None, :]) % P]))[0]
        up.append(cur.shape[0])
    out['up'] = up
    # eigenvalue classes
    vals, counts = np.unique(e, return_counts=True)
    big = [(int(v), int(c)) for v, c in zip(vals, counts) if c > 1]
    out['classes'] = sorted([c for _, c in big], reverse=True)
    jord = []
    for v, c in big:
        mask = (e != v)
        jord.append(Pm.shape[0] - rank(Pm[:, mask]))
    out['jordan'] = jord
    out['simple'] = int((counts == 1).sum())
    # vectors supported on simple eigenvalues only
    mask_big = np.isin(e, [v for v, _ in big])
    out['supp_simple_only'] = Pm.shape[0] - rank(Pm[:, mask_big])
    return out


if __name__ == '__main__':
    rng = np.random.default_rng(7)
    here = os.path.dirname(os.path.abspath(__file__))
    base = os.path.join(here, '..', '..', '..', 'steigung-fuenf', 'pappus')
    vdir = os.path.join(here, '..', '..', '..', '..', 'verfahren')
    files = sorted(glob.glob(os.path.join(vdir, '3x2x*-hk71.json')))
    files += [os.path.join(base, f) for f in ['3x2x13-r64-q-from3.json', '3x2x14-r69-q-m7.json', '3x2x15-r74-q.json',
              '3x2x16-r79-q.json', '3x2x25-r123-q-f27.json', '3x2x27-r133-q-g2.json', '3x2x99-r486-q-f108.json']]
    for f in files:
        print(os.path.basename(f), analyse(f, rng), flush=True)
