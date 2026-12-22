"""How does N depend on the frame?  N(phi, v0) = {x : v (x) x in K_phi + v0 (x) M  for all v},
K_phi = {Y in K^{3 x m} : l_phi(t)^T Y rho_phi(t) = 0 for all t},  l_phi = A_t phi, rho_phi = B_t^T J phi."""
import sys, os
import numpy as np
from modp import P, load_scheme, rank, nullspace

rng = np.random.default_rng(5)
here = os.path.dirname(os.path.abspath(__file__))
base = os.path.join(here, '..', '..', '..', 'steigung-fuenf', 'pappus')


def path_tensors(A, B, phi):
    l = np.einsum('tij,j->ti', A, phi) % P
    u1 = np.array([phi[1], (-phi[0]) % P])
    rho = np.einsum('j,tjl->tl', u1, B) % P
    return l, rho


def K_space(A, B, phi):
    l, rho = path_tensors(A, B, phi)
    Dm = (np.einsum('ti,tl->til', l, rho) % P).reshape(A.shape[0], -1)   # r x 3m
    return nullspace(Dm), rank(Dm)       # rows: Y flattened (i,l)


def N_space(Kphi, v0, m):
    """x in N iff for a basis v1,v2 completing v0: v_i (x) x in K + v0 (x) M."""
    while True:
        Vb = np.vstack([v0, rng.integers(0, P, size=(2, 3))])
        if rank(Vb) == 3:
            break
    kk = Kphi.shape[0]
    # unknowns: x (m), a1 (kk), y1 (m), a2 (kk), y2 (m):  v_i (x) x - K^T a_i - v0 (x) y_i = 0
    def emb(v):
        M = np.zeros((3 * m, m), dtype=np.int64)
        for i in range(3):
            for l in range(m):
                M[i * m + l, l] = v[i]
        return M
    Z = np.zeros((3 * m, kk + m), dtype=np.int64)
    blk = np.concatenate([(-Kphi.T) % P, (-emb(v0)) % P], axis=1)
    top = np.concatenate([emb(Vb[1]), blk, Z], axis=1)
    bot = np.concatenate([emb(Vb[2]), Z, blk], axis=1)
    ns = nullspace(np.concatenate([top, bot], axis=0))
    return ns[:, :m]


for f in ['3x2x16-r79-q.json', '3x2x13-r64-q-from3.json', '3x2x25-r123-q-f27.json', '3x2x99-r486-q-f108.json']:
    A, B, C = load_scheme(os.path.join(base, f))
    r, m = A.shape[0], B.shape[2]
    phis = [rng.integers(1, P, size=2) for _ in range(3)]
    v0s = [rng.integers(1, P, size=3) for _ in range(4)]
    Ks = [K_space(A, B, ph) for ph in phis]
    print(f, 'dim K_phi', [K[0].shape[0] for K in Ks], 'dim D_phi', [K[1] for K in Ks])
    Ns = [[N_space(Ks[a][0], v0, m) for v0 in v0s] for a in range(len(phis))]
    for a in range(len(phis)):
        dims = [rank(N) for N in Ns[a]]
        tot = [rank(np.concatenate(Ns[a][:j + 1])) for j in range(len(v0s))]
        print('  phi', a, 'dim N per v0', dims, 'dim of sums over v0', tot)
    print('  sum over phi (v0 fixed):', [rank(np.concatenate([Ns[a][0] for a in range(j + 1)])) for j in range(len(phis))])
    print('  sum of K_phi over phi:', [rank(np.concatenate([Ks[a][0] for a in range(j + 1)])) for j in range(len(phis))])
