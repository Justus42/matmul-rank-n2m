"""Does the transporter space depend on the colour?  N(v0, phi) = {G^T v0 : G in G_phi} for a fixed row v0 and several colours."""
import os
import numpy as np
from profile import Fp, F2e, rref, rank, nullspace, mat, colon, load, contract


def N_space(F, S, Vb, phi0):
    A, B, C = S
    r, m = A.shape[0], B.shape[2]
    Aphi = contract(F, phi0, A, 2)
    d = [contract(F, Vb[a], Aphi[:, :, None], 1)[:, 0] for a in range(3)]
    assert np.all(d[0] != 0)
    d0inv = F.inv(d[0])
    D1 = F.mul(d[1], d0inv); D2 = F.mul(d[2], d0inv)
    u1 = np.array([phi0[1], F.sub(np.zeros(1, dtype=np.int64), phi0[0:1])[0]])
    rho = contract(F, u1, B, 1)
    Pm = F.mul(rho.T, d[0][None, :])            # m x r, row l <-> x = e_l
    # x-coordinates: c with (c Pm) D_i in span(Pm)
    neg = F.sub(np.zeros_like(Pm), Pm); Z = np.zeros_like(Pm)
    blocks = [np.concatenate([F.mul(Pm, D1[None, :]), neg, Z]).T, np.concatenate([F.mul(Pm, D2[None, :]), Z, neg]).T]
    ns = nullspace(F, np.concatenate(blocks))
    return rref(F, ns[:, :m])[0] if ns.shape[0] else np.zeros((0, m), dtype=np.int64)


if __name__ == '__main__':
    here = os.path.dirname(os.path.abspath(__file__))
    base = os.path.join(here, '..', '..', '..', 'steigung-fuenf', 'pappus')
    rng = np.random.default_rng(12)
    for F, f in [(Fp(), '3x2x16-r79-q.json'), (Fp(), '3x2x13-r64-q-from3.json'), (F2e(), '3x2x16-r79-gf2.json'),
                 (F2e(), '3x2x17-r84-gf2.json'), (F2e(), '3x2x18-r89-gf2.json')]:
        S = load(F, os.path.join(base, f))
        while True:
            Vb = F.rand(rng, (3, 3))
            if rank(F, Vb) == 3: break
        Ns = [N_space(F, S, Vb, F.rand(rng, 2)) for _ in range(4)]
        dims = [N.shape[0] for N in Ns]
        sums = [rank(F, np.concatenate(Ns[:j + 1])) for j in range(4)]
        inter2 = dims[0] + dims[1] - sums[1]
        print(f, F.name, 'dim N per colour', dims, 'dim of sums over colours', sums, 'dim N(phi) cap N(phi\')', inter2)
