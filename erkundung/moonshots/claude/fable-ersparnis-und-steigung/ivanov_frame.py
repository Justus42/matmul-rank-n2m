"""Invariants of a <3,2,m> scheme in Ivanov's normalised frame (notes of AIV5/mmfield, sections 6-7).

Frame: generic rank-one matrix A0 = v0 phi0^T, basis v0,v1,v2 of K^3, u1 with phi0.u1 = 0.
  Qt = {z : W D(A0) z = 0},  Pt = im X(u1),  J = Qt/Pt,  dim J = r - 4m = m - k.
  Bfr(z1,z2) = pi W (D(v1 phi0^T) z1 + D(v2 phi0^T) z2)   on J^2 -> K^{2m}
  F_i x = [D(A0)^{-1} D(v_i phi0^T) X(u1) x]
Index identity: dim ker Bfr - dim coker Bfr = 2 (r - 5m).
"""
import sys, os, glob
import numpy as np
from modp import P, load_scheme, rank, nullspace, inv, rref

rng = np.random.default_rng(int(sys.argv[1]) if len(sys.argv) > 1 else 1)


def frame_invariants(A, B, C):
    r, m = A.shape[0], B.shape[2]
    while True:
        Vb = rng.integers(0, P, size=(3, 3))  # rows v0,v1,v2
        phi0 = rng.integers(1, P, size=2)
        d = [(np.einsum('i,tij,j->t', Vb[a], A, phi0)) % P for a in range(3)]
        if rank(Vb) == 3 and np.all(d[0] != 0):
            break
    u1 = np.array([phi0[1], (-phi0[0]) % P])
    # dual basis psi_a with psi_a . v_b = delta_ab
    aug = np.concatenate([Vb.T % P, np.eye(3, dtype=np.int64)], axis=1)
    R, piv = rref(aug)
    psi = R[:, 3:] % P
    assert np.array_equal((psi @ Vb.T) % P, np.eye(3, dtype=np.int64))
    # W_a : K^r -> K^m, (W_a z)_l = sum_t z_t (psi_a C_t)_l
    Wa = [(np.einsum('i,til->lt', psi[a], C)) % P for a in range(3)]
    Wfull = np.concatenate(Wa, axis=0)
    X1 = np.einsum('j,tjl->tl', u1, B) % P          # r x m
    d0inv = np.array([inv(x) for x in d[0]])
    # Qt = ker (W D0)
    Qt = nullspace((Wfull * d[0][None, :]) % P)       # rows span Qt, dim r-3m
    q = Qt.shape[0]
    assert q == r - 3 * m, (q, r, m)
    assert rank(X1) == m
    # check Pt inside Qt
    assert rank(np.concatenate([Qt, X1.T])) == q
    piW = np.concatenate([Wa[1], Wa[2]], axis=0)     # 2m x r
    # Bfr on Qt^2 : coordinates (c1,c2) in K^q x K^q
    M1 = (piW @ ((Qt * d[1][None, :]) % P).T) % P    # 2m x q
    M2 = (piW @ ((Qt * d[2][None, :]) % P).T) % P
    Bm = np.concatenate([M1, M2], axis=1)            # 2m x 2q
    rkB = rank(Bm)
    kerB = 2 * q - rkB - 2 * m                       # modulo Pt^2
    cokB = 2 * m - rkB
    # F_i images
    F1 = (X1 * (d[1] * d0inv % P)[:, None]) % P      # r x m (columns in Qt)
    F2 = (X1 * (d[2] * d0inv % P)[:, None]) % P
    rk = lambda *Ms: rank(np.concatenate([M.T for M in Ms], axis=0))
    rF1 = rk(F1, X1) - m
    rF2 = rk(F2, X1) - m
    ell = rk(F1, F2, X1) - m
    # N = {x : F1 x, F2 x in Pt}
    # solve F1 x = X1 y1, F2 x = X1 y2
    big = np.zeros((2 * r, 3 * m), dtype=np.int64)
    big[:r, :m] = F1; big[:r, m:2 * m] = (-X1) % P
    big[r:, :m] = F2; big[r:, 2 * m:] = (-X1) % P
    dimN = 3 * m - rank(big)
    k = 5 * m - r
    k1 = kerB - (m - dimN); k2 = ell - cokB; k3 = (r - 4 * m) - ell
    assert min(k1, k2, k3) >= 0 and dimN == 3 * k + k1 + k2 + k3
    return dict(m=m, r=r, k=k, dimJ=r - 4 * m, kerB=kerB, cokB=cokB,
                rkF1=rF1, rkF2=rF2, ell=ell, dimN=dimN, kappa=(k1, k2, k3))


if __name__ == '__main__':
    here = os.path.dirname(os.path.abspath(__file__))
    base = os.path.join(here, '..', '..', '..', 'steigung-fuenf', 'pappus')
    vdir = os.path.join(here, '..', '..', '..', '..', 'verfahren')
    files = sorted(glob.glob(os.path.join(vdir, '3x2x*-hk71.json')))
    files += [os.path.join(base, f) for f in ['3x2x13-r64-q-from3.json', '3x2x13-r64-q-from11.json', '3x2x14-r69-q-m7.json',
              '3x2x15-r74-q.json', '3x2x16-r79-q.json', '3x2x25-r123-q-f27.json', '3x2x27-r133-q-g2.json', '3x2x99-r486-q-f108.json']]
    for f in files:
        A, B, C = load_scheme(f)
        inv_ = frame_invariants(A, B, C)
        assert inv_['kerB'] - inv_['cokB'] == -2 * inv_['k']
        print(os.path.basename(f), inv_)
