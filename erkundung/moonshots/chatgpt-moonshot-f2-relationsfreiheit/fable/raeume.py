"""All spaces of the argument for a binary <3,2,m> scheme in a generic frame over GF(2^16).

Frame.  L_t in F_2^{3x2} is the left factor at position t.  Inner colours g, g2 in F^2, outer matrix
Mo in GL_3(F) with rows m_0, m_1, m_2:
    a_i(t) = m_i^T L_t g / lam_t,   b_i(t) = m_i^T L_t g2 / lam_t,   lam_t = m_0^T L_t g   (so a_0 = 1)
    Q(y)(t)  = wQ^T B_t y,   pi(y)(t) = wP^T B_t y,   [wP wQ] = ([g g2]^T)^{-1}
    Gamma(v) = sum_t v_t lam_t C_t.
Brent:  Gamma(a_i pi(y)) = Gamma(b_i Q(y)) = m_i y^T,  Gamma(a_i Q(y)) = Gamma(b_i pi(y)) = 0.
With frob=True the second colour is the Frobenius colour g2 = g^[2].
"""
import numpy as np
from lib import (mul, inv, rref, rank, nullspace, matmul, span, left_kernel, solve_rows, in_span,
                 intersect, colon, dim, Q as FQ)


def gf_inv2(M):
    det = mul(M[0, 0], M[1, 1]) ^ mul(M[0, 1], M[1, 0])
    assert det != 0
    di = inv(det)
    return np.array([[mul(M[1, 1], di), mul(M[0, 1], di)], [mul(M[1, 0], di), mul(M[0, 0], di)]], dtype=np.int64)


def restrict_zero(X, mask):
    """Basis of {x in rowspace(X) : x = 0 on mask}."""
    if dim(X) == 0:
        return X
    c = left_kernel(X[:, mask])
    if c.shape[0] == 0:
        return np.zeros((0, X.shape[1]), dtype=np.int64)
    return rref(matmul(c, X))[0]


class Frame:
    def __init__(self, S, rng, frob=True):
        A, B, C = S
        self.A, self.B, self.C = A, B, C
        r, m = A.shape[0], B.shape[2]
        self.r, self.m, self.k = r, m, 5 * m - r
        while True:
            z = int(rng.integers(2, FQ))
            g = np.array([1, z], dtype=np.int64)
            g2 = np.array([1, int(mul(z, z))], dtype=np.int64) if frob else rng.integers(1, FQ, size=2)
            Mo = rng.integers(1, FQ, size=(3, 3))
            if rank(Mo) < 3 or rank(np.array([g, g2])) < 2:
                continue
            Lg = np.zeros((r, 3), dtype=np.int64)
            Lg2 = np.zeros((r, 3), dtype=np.int64)
            for c in range(2):
                Lg ^= mul(A[:, :, c], g[c])
                Lg2 ^= mul(A[:, :, c], g2[c])
            araw = matmul(Lg, Mo.T)       # r x 3 : araw[t, i] = m_i . L_t g
            braw = matmul(Lg2, Mo.T)
            if np.all(araw[:, 0] != 0):
                break
        self.z, self.g, self.g2, self.Mo = z, g, g2, Mo
        lam = araw[:, 0]
        self.lam = lam
        li = inv(lam)
        self.a = [mul(araw[:, i], li) for i in range(3)]
        self.b = [mul(braw[:, i], li) for i in range(3)]
        Wm = gf_inv2(np.array([g, g2], dtype=np.int64))     # columns wP, wQ : g.wP = 1, g.wQ = 0, g2.wP = 0, g2.wQ = 1
        wP, wQ = Wm[:, 0], Wm[:, 1]
        assert (mul(g[0], wP[0]) ^ mul(g[1], wP[1])) == 1 and (mul(g[0], wQ[0]) ^ mul(g[1], wQ[1])) == 0
        assert (mul(g2[0], wP[0]) ^ mul(g2[1], wP[1])) == 0 and (mul(g2[0], wQ[0]) ^ mul(g2[1], wQ[1])) == 1
        self.Qm = (mul(B[:, 0, :], wQ[0]) ^ mul(B[:, 1, :], wQ[1])).T      # m x r
        self.Pm = (mul(B[:, 0, :], wP[0]) ^ mul(B[:, 1, :], wP[1])).T
        self.Gam = mul(C.reshape(r, 3 * m).T, lam[None, :])                 # 3m x r
        minors = [mul(A[:, i, 0], A[:, j, 1]) ^ mul(A[:, j, 0], A[:, i, 1]) for i, j in ((0, 1), (0, 2), (1, 2))]
        self.Om = (minors[0] | minors[1] | minors[2]).astype(bool)
        self.Y = ~self.Om

    def check_brent(self):
        ok = True
        for i in range(3):
            ok &= not np.any(matmul(self.Gam, mul(self.Qm, self.a[i][None, :]).T))
            ok &= not np.any(matmul(self.Gam, mul(self.Pm, self.b[i][None, :]).T))
            x1 = matmul(self.Gam, mul(self.Pm, self.a[i][None, :]).T)
            x2 = matmul(self.Gam, mul(self.Qm, self.b[i][None, :]).T)
            ok &= np.array_equal(x1, x2)
            # expected: m_i e_k^T
            exp = np.zeros((3 * self.m, self.m), dtype=np.int64)
            for l in range(3):
                for kk in range(self.m):
                    exp[l * self.m + kk, kk] = self.Mo[i, l]
            ok &= np.array_equal(x1, exp)
        return bool(ok)


def analyse(S, rng, frob=True, verbose=False):
    fr = Frame(S, rng, frob)
    assert fr.check_brent()
    r, m, k = fr.r, fr.m, fr.k
    a, b, Qm, Pm, Om, Y = fr.a, fr.b, fr.Qm, fr.Pm, fr.Om, fr.Y
    one = np.ones(r, dtype=np.int64)
    res = dict(m=m, r=r, k=k, Om=int(Om.sum()))
    X = lambda sp, f: mul(sp, f[None, :])

    Kp = nullspace(fr.Gam)
    assert dim(Kp) == r - 3 * m
    J = rref(Qm)[0]
    assert dim(J) == m
    Ssp = span(J, X(J, a[1]), X(J, a[2]))
    assert in_span(Kp, Ssp)
    H = colon(J, J, [a[1], a[2]])
    W = colon(H, H, [a[1], a[2]]) if dim(H) else H
    n, s = dim(H), dim(W)
    Csp = span(Kp, X(Kp, a[1]), X(Kp, a[2]))
    rhoJ = 3 * m - dim(Ssp)
    g = dim(Kp) - dim(Ssp)
    d = dim(Csp) - dim(Kp) - rhoJ
    e = n - 3 * k - g - d
    hstar = rhoJ - 3 * n + s
    res.update(n=n, s=s, g=g, d=d, e=e, hstar=hstar)
    assert g >= 0 and d >= 0 and e >= 0 and hstar >= 0
    assert m - 8 * k == 2 * g + 3 * d + 3 * e + hstar - s

    # Lemma F
    res['lemmaF'] = int(rank(np.concatenate([J, X(J, mul(a[1], a[1])), X(J, mul(a[2], a[2]))])) == 3 * m)

    U = restrict_zero(Kp, Y)
    US = restrict_zero(Ssp, Y)
    COm = restrict_zero(Csp, Y)
    u, uS = dim(U), dim(US)
    q = int(Om.sum()) - dim(COm)
    res.update(u=u, uS=uS, q=q)
    # Z = Theta(J^3_0), syzygies and Brent errors
    stack = np.concatenate([Qm, X(Qm, a[1]), X(Qm, a[2])])
    syz = left_kernel(stack)                                   # rhoJ x 3m
    assert dim(syz) == rhoJ
    ys = [syz[:, i * m:(i + 1) * m] for i in range(3)]
    QY = [matmul(y, Qm) for y in ys]
    PY = [matmul(y, Pm) for y in ys]
    Theta = mul(QY[0], b[0][None, :]) ^ mul(QY[1], b[1][None, :]) ^ mul(QY[2], b[2][None, :])
    uJ = PY[0] ^ mul(PY[1], a[1][None, :]) ^ mul(PY[2], a[2][None, :]) ^ Theta
    wJ = mul(PY[0], b[0][None, :]) ^ mul(PY[1], b[1][None, :]) ^ mul(PY[2], b[2][None, :])
    assert in_span(Kp, uJ) and in_span(Kp, wJ)
    assert not np.any((wJ ^ mul(uJ, b[0][None, :]))[:, Y])
    assert not np.any(Theta[:, Y]) and rank(Theta) == rhoJ
    Z = rref(Theta)[0]
    assert dim(intersect(Z, Kp)) == 0
    dOm = dim(COm) - u - rhoJ
    res['dOm'] = dOm
    assert 0 <= dOm <= d and q <= g + d
    res['rkuJ'] = rank(uJ)
    res['rkuJ_Y'] = rank(uJ[:, Y]) if Y.any() else 0
    res['rkpairJ'] = rank(np.concatenate([uJ, wJ], axis=1))

    # pair space
    if Y.any():
        st = np.concatenate([mul(Kp, b[0][None, :])[:, Y], Kp[:, Y]])
        ns = left_kernel(st)
        c1 = ns[:, :dim(Kp)]
        D1 = rref(matmul(c1, Kp))[0] if c1.size else np.zeros((0, r), dtype=np.int64)
    else:
        D1 = Kp
    D1S = intersect(D1, Ssp)
    L0 = colon(Kp, Csp, [b[0]])
    Asp = intersect(L0, Ssp)
    if Y.any():
        KY = rref(Kp[:, Y])[0]
        M0 = colon(KY, KY, [b[0][Y]])
    else:
        M0 = np.zeros((0, 0), dtype=np.int64)
    A2 = colon(Kp, Kp, [b[0]])                                   # a'' = dim {f in K' : b0 f in K'}
    res.update(D1=dim(D1), D1S=dim(D1S), L0=dim(L0), A=dim(Asp), M0=dim(M0), A2=dim(A2))
    assert dim(L0) == g + d and dim(Asp) == d
    assert dim(D1) <= g + d + q and dim(D1S) <= d + q
    assert in_span(D1, uJ)
    assert dim(M0) == g + dOm + q - u or not Y.any(), (dim(M0), g, dOm, q, u)
    # D1 restricted to Y is M_{Y,0}; hence dim D1 = g + dOmega + q
    assert dim(D1) == g + dOm + q
    # C contains U and N.(J + Pi); C is in general not P1-invariant
    Nv = [mul(a[1], b[2]) ^ mul(a[2], b[1]), mul(a[2], b[0]) ^ b[2], b[1] ^ mul(a[1], b[0])]
    BB = span(J, rref(Pm)[0])
    NB = span(*[X(BB, Nv[l]) for l in range(3)]) if Om.any() else None
    NBU = span(*[x for x in (NB, U) if dim(x)]) if (dim(NB) or dim(U)) else None
    assert in_span(Csp, NBU) if dim(NBU) else True
    res['NBU'] = int(Om.sum()) - dim(NBU)
    res['aC'] = dim(span(Csp, X(Csp, a[1]), X(Csp, a[2]))) - dim(Csp)
    assert q <= res['NBU']

    if n:
        HP1 = span(H, X(H, a[1]), X(H, a[2]))
        mons = [one, a[1], a[2], mul(a[1], a[1]), mul(a[1], a[2]), mul(a[2], a[2])]
        stack2 = np.concatenate([X(H, f) for f in mons])
        K2 = left_kernel(stack2)
        res.update(rhoH=3 * n - dim(HP1), K2=dim(K2), HP2=6 * n - dim(K2), dimS=dim(Ssp))
        assert in_span(Ssp, rref(stack2)[0])
        off = np.concatenate([K2[:, n:2 * n], K2[:, 2 * n:3 * n], K2[:, 4 * n:5 * n]], axis=1) if dim(K2) else K2
        res['Zoff'] = rank(off) if dim(K2) else 0
        # transporter data
        Y0 = solve_rows(Qm, H)
        Y1 = solve_rows(Qm, X(H, a[1]))
        Y2 = solve_rows(Qm, X(H, a[2]))
        p = [matmul(Y0, Pm), matmul(Y1, Pm), matmul(Y2, Pm)]
        psi = p[0] ^ X(H, b[0])
        uh = [None, p[1] ^ X(psi, a[1]) ^ X(H, b[1]), p[2] ^ X(psi, a[2]) ^ X(H, b[2])]
        wh = [None, X(p[1], b[0]) ^ X(p[0], b[1]), X(p[2], b[0]) ^ X(p[0], b[2])]
        for i in (1, 2):
            assert in_span(Kp, uh[i]) and in_span(Kp, wh[i])
            assert not np.any((wh[i] ^ X(uh[i], b[0]))[:, Y])
        res['u_in_S'] = int(in_span(Ssp, uh[1]) and in_span(Ssp, uh[2]))
        res['w_in_S'] = int(in_span(Ssp, wh[1]) and in_span(Ssp, wh[2]))
        assert in_span(Kp, X(uh[2], a[1]) ^ X(uh[1], a[2]))
        psiOm = psi.copy()
        psiOm[:, Y] = 0
        Bq = rank(psiOm)
        cE = left_kernel(psiOm)
        Esp = matmul(cE, H) if cE.size else np.zeros((0, r), dtype=np.int64)
        uE = [matmul(cE, uh[i]) if cE.size else np.zeros((0, r), dtype=np.int64) for i in (1, 2)]
        EE = span(*uE)
        Eerr = span(uh[1], uh[2])
        res.update(B=Bq, EE=dim(EE), R1=rank(uE[0]) if dim(Esp) else 0, eps=dim(Eerr),
                   nuY=rank(np.concatenate([uh[1], uh[2]])[:, Y]) if Y.any() else 0,
                   rkpairH=rank(np.concatenate([np.concatenate([uh[1], wh[1]], axis=1),
                                                np.concatenate([uh[2], wh[2]], axis=1)])))
        assert in_span(Asp, EE) if dim(EE) else True
        assert in_span(A2, EE) if dim(EE) else True
        # kernel of the pair map: universal transporters
        pairs = np.concatenate([uh[1], wh[1], uh[2], wh[2]], axis=1)
        res['E0codim'] = rank(pairs)
        # quadratic kernel restricted to E
        if dim(Esp):
            st3 = np.concatenate([X(Esp, f) for f in mons])
            res['K2E'] = 6 * dim(Esp) - rank(st3)
        else:
            res['K2E'] = 0
        # identity (P4):  sum (a_i b_k + a_k b_i) T_ik = sum a_i e_i + u~(T) + Psi(T)
        # checked for random T in H^{3x3} and for a basis of the quadratic kernel
        for which in ('random', 'kernel'):
            if which == 'kernel' and not dim(K2):
                continue
            if which == 'random':
                nT = 3
                Tm = [[rng.integers(0, FQ, size=(nT, n)) for kk in range(3)] for i in range(3)]
            else:
                nT = dim(K2)
                xs = [K2[:, i * n:(i + 1) * n] for i in range(6)]      # coefficients w.r.t. basis H
                T = {(0, 0): xs[0], (0, 1): xs[1], (0, 2): xs[2], (1, 1): xs[3], (1, 2): xs[4], (2, 2): xs[5]}
                zero = np.zeros_like(xs[0])
                Tm = [[T.get((i, kk), zero) for kk in range(3)] for i in range(3)]
            hv = lambda cf: matmul(cf, H)
            ue = lambda i, cf: matmul(cf, uh[i]) if i else np.zeros((cf.shape[0], r), dtype=np.int64)
            ps = lambda cf: matmul(cf, psi)
            pp = lambda i, cf: matmul(cf, p[i])
            lhs = np.zeros((nT, r), dtype=np.int64)
            jA = [None] * 3
            for i in range(3):
                acc = np.zeros((nT, r), dtype=np.int64)
                for kk in range(3):
                    acc ^= X(hv(Tm[i][kk] ^ Tm[kk][i]), a[kk])
                jA[i] = acc
                lhs ^= X(acc, b[i])
            rhs = np.zeros((nT, r), dtype=np.int64)
            uTa = np.zeros((nT, r), dtype=np.int64)
            for i in range(3):
                ei = np.zeros((nT, r), dtype=np.int64)
                pij = np.zeros((nT, r), dtype=np.int64)
                ji = np.zeros((nT, r), dtype=np.int64)
                for kk in range(3):
                    ei ^= ue(kk, Tm[i][kk])
                    pij ^= pp(kk, Tm[i][kk])
                    ji ^= X(hv(Tm[i][kk]), a[kk])
                    rhs ^= X(X(ps(Tm[i][kk]), a[i]), a[kk])
                rhs ^= X(ei, a[i])
                uTa ^= X(pij, a[i]) ^ X(ji, b[i])
            rhs ^= uTa
            assert np.array_equal(lhs, rhs), 'identity (P4) fails'
            if which == 'kernel':
                res['identity'] = 1
                assert in_span(D1, uTa)
                # (P6) for kernel vectors with entries in E is covered by the dimension check below
    return res


COLS = ['m', 'r', 'k', 'Om', 'n', 's', 'g', 'd', 'e', 'hstar', 'q', 'dOm', 'u', 'uS', 'rhoH', 'D1', 'D1S', 'M0',
        'rkuJ', 'rkuJ_Y', 'eps', 'nuY', 'B', 'EE', 'E0codim', 'dimS', 'HP2', 'K2', 'K2E', 'Zoff', 'lemmaF',
        'u_in_S', 'w_in_S', 'identity']

