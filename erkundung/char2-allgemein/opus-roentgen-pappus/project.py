"""Build the projected scheme of Lemma 1 explicitly and check Brent exactly.

Given a scheme S for <3,2,m> and a subspace G of U (basis rows), restrict
Y = Y' Ann with Ann the (m-j) x m matrix of functionals vanishing on G
(so v_t -> v_t Ann^T), choose a maximal independent subset of the projected
product rows (greedy, in product order) and express the targets
(e,0,0,e), e = e_x (x) e_y, of <3,2,m-j> in it; the coefficients are the
new output forms.  Returns a scheme dict in the same layout as scheme.load.
"""
import json
import numpy as np
from scheme import wvec, brent_ok, diag_basis


def project(S, Gbasis):
    F, m, r = S['F'], S['m'], S['r']
    Ann = F.nullspace(np.asarray(Gbasis, dtype=np.int32))
    mp = len(Ann)
    U = S['U']
    Vp = np.zeros((r, 2, mp), dtype=np.int32)
    for t in range(r):
        Vp[t] = F.matmul(S['V'][t], Ann.T)
    R = np.array([wvec(F, U[t][:, 0], U[t][:, 1], Vp[t][0], Vp[t][1]) for t in range(r)], dtype=np.int32)
    chosen = []
    basis = np.zeros((0, R.shape[1]), dtype=np.int32)
    for t in range(r):
        if not R[t].any():
            continue
        if F.rank(np.concatenate([basis, R[t][None]])) > len(basis):
            basis = np.concatenate([basis, R[t][None]]); chosen.append(t)
    Dp = diag_basis(mp)
    newW = np.zeros((len(chosen), 3, mp), dtype=np.int32)
    for idx in range(3 * mp):
        x, y = divmod(idx, mp)
        c = F.solve(basis, Dp[idx])
        assert c is not None, 'target not in span (contradicts D in M)'
        newW[:, x, y] = c
    T = dict(F=F, m=mp, r=len(chosen), U=U[chosen].copy(), V=Vp[chosen].copy(), W=newW,
             chosen=chosen, Ann=Ann, span_rank=F.rank(R))
    return T


def to_json(T, ident, ring, origin):
    F = T['F']
    def enc(x):
        return str(int(x))
    prods = []
    for t in range(T['r']):
        prods.append({'u': [[enc(x) for x in row] for row in T['U'][t]],
                      'v': [[enc(x) for x in row] for row in T['V'][t]],
                      'w': [[enc(x) for x in row] for row in T['W'][t]]})
    return {'format_version': 1, 'id': ident, 'n': 3, 'k': 2, 'm': T['m'], 'rank': T['r'],
            'ring': ring, 'origin': origin, 'products': prods}
