"""Transporter space of a <3,2,m> scheme at a colour phi:
   G_phi = {G in K^{3 x m} : G rho_phi(t) is a multiple of l_phi(t) for every term t},
   l_phi(t) = A_t phi,  rho_phi(t) = B_t^T J phi.
Weights s_t defined by G rho_phi(t) = s_t l_phi(t);  S_phi = {s} is a subspace of K^r,
S_phi = {s : l_phi(.)(v) s in P_phi for all v},  P_phi = {(rho_phi(t).x)_t}.
Exact identity (generic frame):  dim G_phi = 3k + kappa1 + kappa2 + kappa3,  k = 5m - r.
"""
import sys, os, glob
import numpy as np
from modp import P, load_scheme, rank, nullspace, inv, rref

J2 = np.array([[0, 1], [P - 1, 0]])


def values(A, B, phi):
    l = np.einsum('tij,j->ti', A, phi) % P
    u1 = (J2 @ phi) % P
    rho = np.einsum('j,tjl->tl', u1, B) % P
    return l, rho


def transporter_space(l, rho):
    """Rows: G flattened (3m). Conditions: (G rho_t) x l_t = 0."""
    r, m = rho.shape
    rows = []
    for t in range(r):
        lt = l[t]
        # cross product matrix: [l]_x (G rho) = 0 ; use two independent rows
        cx = np.array([[0, -lt[2], lt[1]], [lt[2], 0, -lt[0]], [-lt[1], lt[0], 0]]) % P
        for a in range(3):
            row = np.einsum('i,l->il', cx[a], rho[t]) % P
            rows.append(row.reshape(-1))
    return nullspace(np.array(rows))


def weights(Gs, l, rho):
    """s[g, t] with G rho_t = s l_t (l_t != 0 assumed)."""
    m = rho.shape[1]
    S = np.zeros((Gs.shape[0], l.shape[0]), dtype=np.int64)
    for g in range(Gs.shape[0]):
        G = Gs[g].reshape(3, m)
        img = (rho @ G.T) % P          # r x 3
        for t in range(l.shape[0]):
            j = int(np.nonzero(l[t])[0][0])
            S[g, t] = img[t, j] * inv(l[t, j]) % P
            assert np.array_equal(img[t], (S[g, t] * l[t]) % P)
    return S


def analyse(path, rng):
    A, B, C = load_scheme(path)
    r, m = A.shape[0], B.shape[2]
    k = 5 * m - r
    omega = np.array([rank(A[t]) == 2 for t in range(r)])
    out = dict(m=m, r=r, k=k, Omega=int(omega.sum()))
    phis = [rng.integers(1, P, size=2) for _ in range(2)]
    Gsp = []
    for phi in phis:
        l, rho = values(A, B, phi)
        Gs = transporter_space(l, rho)
        Gsp.append(Gs)
    out['dimG'] = [g.shape[0] for g in Gsp]
    out['dimG_sum_two_colours'] = rank(np.concatenate(Gsp)) if sum(out['dimG']) else 0
    l, rho = values(A, B, phis[0])
    Gs = Gsp[0]
    if Gs.shape[0]:
        S = weights(Gs, l, rho)
        out['rk_S_on_Omega'] = rank(S[:, omega])
        out['rk_S_on_stars'] = rank(S[:, ~omega])
        out['supp_Omega'] = int(np.any(S[:, omega] != 0, axis=0).sum())
        out['supp_stars'] = int(np.any(S[:, ~omega] != 0, axis=0).sum())
        # multiplication V (x) S -> P
        mu = np.concatenate([(S * l[:, a][None, :]) % P for a in range(3)])
        out['rk_VS'] = rank(mu)
        # N_tot = sum_v G^T v
        out['dim_Ntot'] = rank(Gs.reshape(-1, m))
    return out


if __name__ == '__main__':
    rng = np.random.default_rng(11)
    here = os.path.dirname(os.path.abspath(__file__))
    base = os.path.join(here, '..', '..', '..', 'steigung-fuenf', 'pappus')
    vdir = os.path.join(here, '..', '..', '..', '..', 'verfahren')
    files = sorted(glob.glob(os.path.join(vdir, '3x2x*-hk71.json')))
    files += [os.path.join(base, f) for f in ['3x2x13-r64-q-from3.json', '3x2x13-r64-q-from11.json', '3x2x13-r64-q-from13.json', '3x2x14-r69-q-m7.json',
              '3x2x15-r74-q.json', '3x2x16-r79-q.json', '3x2x25-r123-q-f27.json', '3x2x27-r133-q-g2.json', '3x2x27-r133-q-23.json', '3x2x99-r486-q-f108.json']]
    for f in files:
        print(os.path.basename(f), analyse(f, rng), flush=True)
