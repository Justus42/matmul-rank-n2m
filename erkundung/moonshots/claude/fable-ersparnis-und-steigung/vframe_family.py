"""How do the V-frame spaces H'(v0), W'(v0) (as spaces of output functionals N in V^* (x) M) depend on the row v0
and on the pair of colours?  Also: weights of W' on rank-two terms compared with the row values."""
import sys, os
import numpy as np
from profile import Fp, F2e, rref, rank, nullspace, mat, colon, load, contract


def vframe(F, S, v0, phi0, phi1):
    """Return bases (in N-coordinates, 3m) of H'(v0) and W'(v0)."""
    A, B, C = S
    r, m = A.shape[0], B.shape[2]
    d0 = contract(F, v0, contract(F, phi0, A, 2)[:, :, None], 1)[:, 0]
    e1 = contract(F, v0, contract(F, phi1, A, 2)[:, :, None], 1)[:, 0]
    assert np.all(d0 != 0)
    E = F.mul(e1, F.inv(d0))
    # N in v0^perp (x) M : basis functionals psi (2 of them) with psi.v0 = 0
    ann = nullspace(F, v0.reshape(1, 3))          # 2 x 3
    Ncoords = []; theta = []
    for a in range(2):
        for l in range(m):
            N = np.zeros((3, m), dtype=np.int64); N[:, l] = ann[a]
            Ncoords.append(N.reshape(-1))
            th = np.zeros(r, dtype=np.int64)
            for i in range(3):
                th = F.add(th, F.mul(ann[a, i], C[:, i, l]))
            theta.append(th)
    Ncoords = np.array(Ncoords); theta = np.array(theta)     # 2m x 3m, 2m x r
    assert rank(F, theta) == 2 * m
    def colon_coords(sub):          # sub: coefficient rows (w.r.t. theta basis) spanning a subspace
        Sp = mat(F, sub, theta)
        d = sub.shape[0]
        neg = F.sub(np.zeros_like(Sp), Sp)
        M = np.concatenate([F.mul(Sp, E[None, :]), neg], axis=0).T
        ns = nullspace(F, M)
        c = ns[:, :d]
        return rref(F, mat(F, c, sub))[0] if c.shape[0] else np.zeros((0, sub.shape[1]), dtype=np.int64)
    full = np.eye(2 * m, dtype=np.int64)
    Hc = colon_coords(full); Wc = colon_coords(Hc) if Hc.shape[0] else Hc
    return mat(F, Hc, Ncoords), mat(F, Wc, Ncoords) if Wc.shape[0] else np.zeros((0, 3 * m), dtype=np.int64)


if __name__ == '__main__':
    here = os.path.dirname(os.path.abspath(__file__))
    base = os.path.join(here, '..', '..', '..', 'steigung-fuenf', 'pappus')
    rng = np.random.default_rng(4)
    for F, f in [(Fp(), '3x2x13-r64-q-from3.json'), (Fp(), '3x2x16-r79-q.json'), (F2e(), '3x2x16-r79-gf2.json'),
                 (Fp(), '3x2x25-r123-q-f27.json'), (Fp(), '3x2x99-r486-q-f108.json')]:
        S = load(F, os.path.join(base, f))
        m = S[1].shape[2]
        phi0, phi1 = F.rand(rng, 2), F.rand(rng, 2)
        v0s = [F.rand(rng, 3) for _ in range(4)]
        HW = [vframe(F, S, v, phi0, phi1) for v in v0s]
        print(f, 'dims H\', W\':', [(h.shape[0], w.shape[0]) for h, w in HW])
        print('   sum of H\'(v0) over 1..4 rows:', [rank(F, np.concatenate([HW[i][0] for i in range(j + 1)])) for j in range(4)])
        print('   sum of W\'(v0) over 1..4 rows:', [rank(F, np.concatenate([HW[i][1] for i in range(j + 1)])) for j in range(4)])
        # dependence on colours (row fixed)
        alt = vframe(F, S, v0s[0], F.rand(rng, 2), F.rand(rng, 2))
        print('   other colour pair, same row: dim(H\'+H\'_alt), dim(W\'+W\'_alt):',
              rank(F, np.concatenate([HW[0][0], alt[0]])), rank(F, np.concatenate([HW[0][1], alt[1]])))
