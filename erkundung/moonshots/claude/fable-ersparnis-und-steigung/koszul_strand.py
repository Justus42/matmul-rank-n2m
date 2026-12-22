"""Koszul strand of the transporter module.
K   = {Y in K^{3 x m}: l_phi(t)^T Y rho_phi(t) = 0 for all t}      (linear syzygies of P_phi)
Kos = span{ v (x) G^T v' - v' (x) G^T v : G in G_phi }                (Koszul syzygies from transporters)
G1  = first prolongation: Gamma : M -> S^2 V^* with Gamma(rho_t) in K l_t^2
YG  = sum_{t in Omega} t_t(G) C_t   (candidate fourth copy of G_phi inside K)
"""
import sys, os, glob
import numpy as np
from modp import P, load_scheme, rank, nullspace, inv
from transporters import values, transporter_space, weights


def K_space(l, rho):
    Dm = (np.einsum('ti,tl->til', l, rho) % P).reshape(l.shape[0], -1)
    return nullspace(Dm)


def koszul(Gs, m):
    out = []
    E = np.eye(3, dtype=np.int64)
    for g in range(Gs.shape[0]):
        G = Gs[g].reshape(3, m)
        for a in range(3):
            for b in range(a + 1, 3):
                Y = (np.outer(E[a], G[b]) - np.outer(E[b], G[a])) % P
                out.append(Y.reshape(-1))
    return np.array(out, dtype=np.int64).reshape(-1, 3 * m)


def prolongation_dim(l, rho):
    """Gamma: m -> 6 (symmetric 3x3), Gamma(rho_t) proportional to l_t l_t^T."""
    r, m = rho.shape
    idx = [(0, 0), (0, 1), (0, 2), (1, 1), (1, 2), (2, 2)]
    rows = []
    for t in range(r):
        q = np.array([l[t, a] * l[t, b] % P for a, b in idx])
        ann = nullspace(q.reshape(1, 6))       # 5 functionals killing q (coordinates of sym matrix entries)
        for f in ann:
            rows.append(np.einsum('s,l->sl', f, rho[t]).reshape(-1) % P)
    return 6 * m - rank(np.array(rows))


def analyse(path, rng):
    A, B, C = load_scheme(path)
    r, m = A.shape[0], B.shape[2]
    k = 5 * m - r
    omega = np.array([rank(A[t]) == 2 for t in range(r)])
    phi = rng.integers(1, P, size=2)
    l, rho = values(A, B, phi)
    Gs = transporter_space(l, rho)
    K = K_space(l, rho)
    Kos = koszul(Gs, m)
    out = dict(m=m, r=r, k=k, dimG=Gs.shape[0], dimK=K.shape[0], rkKos=rank(Kos) if len(Kos) else 0)
    if len(Kos):
        assert rank(np.concatenate([K, Kos])) == K.shape[0]
    out['h1'] = out['dimK'] - out['rkKos']
    out['dimG1'] = prolongation_dim(l, rho)
    if Gs.shape[0]:
        S = weights(Gs, l, rho)
        YG = (S[:, omega] @ C[omega].reshape(int(omega.sum()), -1)) % P
        out['rkYG'] = rank(YG)
        out['YG_in_K'] = rank(np.concatenate([K, YG])) == K.shape[0]
        out['rk_Kos_plus_YG'] = rank(np.concatenate([Kos, YG]))
        # also star-weighted and all-weighted sums
        Yall = (S @ C.reshape(r, -1)) % P
        out['rk_Yall'] = rank(Yall)
    return out


if __name__ == '__main__':
    rng = np.random.default_rng(3)
    here = os.path.dirname(os.path.abspath(__file__))
    base = os.path.join(here, '..', '..', '..', 'steigung-fuenf', 'pappus')
    vdir = os.path.join(here, '..', '..', '..', '..', 'verfahren')
    files = sorted(glob.glob(os.path.join(vdir, '3x2x*-hk71.json')))
    files += [os.path.join(base, f) for f in ['3x2x13-r64-q-from3.json', '3x2x14-r69-q-m7.json',
              '3x2x15-r74-q.json', '3x2x16-r79-q.json', '3x2x25-r123-q-f27.json', '3x2x27-r133-q-g2.json', '3x2x99-r486-q-f108.json']]
    for f in files:
        print(os.path.basename(f), analyse(f, rng), flush=True)
