"""Re-computation of the spaces in Dot's chatgpt-quadrikpreis-allgemein.md, sections 2-3, on concrete schemes.

The frame, field (GF(2^16) via `galois`, MIT, external dependency) and helper functions come from the earlier
review program ../../moonshots/claude/opus-gegenlesung-fable-randtyp/kernschritt.py; the test schemes from
Fable's generator.  For every scheme and frame the program computes
  E, E' on H and checks: components in K', pairs in the pair space (E' = b0 E on Y), (2);
  H_Y, chi <= 2(D - u); E, E' in U^3 on H_Y;
  Z_a, Z_ab, t; dim Z_a <= 3(u - rho);  W with dim W = t;  H_*, eta0 <= 3(u - rho) - t;
then a random constant change of the outer basis with q0 = N_z != 0 on Omega (no renormalisation) and
  the decomposition (4) by Cramer's rule, E = N phi + (a x l) eta, E' = N xi + (b x l) eta;
  Phi = q0 phi = E_z and Xi = q0 xi = E'_z in U on H_Y; phi, xi in W on H_*; rank eta on H_Y = eta0;
  identity (7); identity (5) for random T; (6) slot by slot;
  dim (C_xy + q0 U)/q0 U <= 6u; the xz, yz slots lie in C_xy + x q0 eta(H_Y) + y q0 eta(H_Y);
  dim (G(H_Y-slots) + U)/U <= 6u + 2t + 3 eta0  (the price in 3.3);  rank G(H_*-slots) <= 12 t (3.2);
  the injectivity T -> N.z on K2(H) after the basis change (only where K2(H) != 0).
"""
import os
import sys
import time

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', '..', 'moonshots', 'claude', 'opus-gegenlesung-fable-randtyp'))
import kernschritt as ks  # noqa: E402

GF, rk, basis, lker, inspan, cat, sub_with, colon = (ks.GF, ks.rk, ks.basis, ks.lker, ks.inspan, ks.cat,
                                                     ks.sub_with, ks.colon)


def X(Sp, f):
    return Sp * f[None, :]


def cross(a, b):
    return [a[1] * b[2] + a[2] * b[1], a[2] * b[0] + a[0] * b[2], a[0] * b[1] + a[1] * b[0]]


def crossX(a, P):
    """a: three r-vectors, P: three (n x r) matrices."""
    return [X(P[2], a[1]) + X(P[1], a[2]), X(P[0], a[2]) + X(P[2], a[0]), X(P[1], a[0]) + X(P[0], a[1])]


def dotX(a, P):
    return X(P[0], a[0]) + X(P[1], a[1]) + X(P[2], a[2])


def analyse(A, B, C, rng, frob):
    r = len(A)
    m = B[0].shape[1]
    k = 5 * m - r
    while True:
        z = GF(int(rng.integers(2, 2 ** 16)))
        g = GF([1, int(z)])
        g2 = GF([1, int(z * z)]) if frob else GF(rng.integers(1, 2 ** 16, size=2))
        Mo = GF(rng.integers(0, 2 ** 16, size=(3, 3)))
        G = GF(np.vstack([g, g2]))
        if rk(Mo) < 3 or rk(G) < 2:
            continue
        araw = GF(np.vstack([Mo @ (A[t] @ g) for t in range(r)]))
        braw = GF(np.vstack([Mo @ (A[t] @ g2) for t in range(r)]))
        if np.all(araw[:, 0] != 0):
            break
    lam = araw[:, 0]
    a = [araw[:, i] / lam for i in range(3)]
    b = [braw[:, i] / lam for i in range(3)]
    Wm = np.linalg.inv(G)
    wP, wQ = Wm[:, 0], Wm[:, 1]
    Qm = GF(np.vstack([wQ @ B[t] for t in range(r)])).T
    Pm = GF(np.vstack([wP @ B[t] for t in range(r)])).T
    Gam = GF(np.vstack([C[t].reshape(-1) * lam[t] for t in range(r)])).T
    Om = np.array([ks.rk(A[t]) == 2 for t in range(r)])
    Y = ~Om
    Kp = basis(Gam.null_space())
    J = basis(Qm)
    U = sub_with(Kp, Y)
    u = U.shape[0]
    if Y.any():
        st = np.vstack([X(Kp, b[0])[:, Y], Kp[:, Y]])
        c = lker(st)
        D1 = basis(c[:, :Kp.shape[0]] @ Kp) if c.shape[0] else GF.Zeros((0, r))
    else:
        D1 = Kp
    D = D1.shape[0]
    cH, _ = colon(Qm, Qm, [a[1], a[2]])
    Y0 = basis(cH)
    n = Y0.shape[0]
    res = dict(m=m, k=k, n=n, u=u, D=D, Om=int(Om.sum()))
    if n == 0:
        res.update(rho=0, chi=0, nY=0, t=0, eta0=0, rkG=0, bnd=6 * u, rkGs=0, K2=0, ok=1)
        return res
    Hb = Y0 @ Qm

    def pre(Vm):
        out = []
        for v in Vm:
            cc = lker(np.vstack([Qm, v[None, :]]))
            cc = cc[np.nonzero(cc[:, -1])[0][0]]
            out.append(cc[:-1] / cc[-1])
        return GF(np.vstack(out))
    Ys = [Y0, pre(X(Hb, a[1])), pre(X(Hb, a[2]))]
    p = [Ys[i] @ Pm for i in range(3)]               # p_i(h) = pi(a_i h)
    N = cross(a, b)
    assert not any(np.any(Ni[Y]) for Ni in N) and np.all(np.any(np.vstack(N)[:, Om] != 0, axis=0))
    rho = 3 * n - rk(cat(Hb, X(Hb, a[1]), X(Hb, a[2])))
    res['rho'] = rho
    # ---- (E) and (2)
    E = [crossX(a, p)[i] + X(Hb, N[i]) for i in range(3)]
    Ep = crossX(b, p)
    for i in range(3):
        assert inspan(Kp, E[i]) and inspan(Kp, Ep[i])
        assert not np.any((Ep[i] + X(E[i], b[0]))[:, Y])
        assert inspan(D1, E[i])
    assert not np.any(dotX(a, E)) and not np.any(dotX(b, Ep)) and np.all(dotX(a, Ep) == dotX(b, E))
    # ---- H_Y, chi
    cY = lker(np.hstack([E[i][:, Y] for i in range(3)])) if Y.any() else GF.Identity(n)
    nY = cY.shape[0]
    chi = n - nY
    assert chi <= 2 * (D - u), (chi, D, u)
    res.update(chi=chi, nY=nY)
    EY = [cY @ E[i] for i in range(3)] if nY else None
    EpY = [cY @ Ep[i] for i in range(3)] if nY else None
    if nY:
        for i in range(3):
            assert inspan(U, EY[i]) and inspan(U, EpY[i])
    # ---- Z_a, Z_ab, t, W
    if u:
        Ma = np.vstack([X(U, a[i]) for i in range(3)])
        Mb = np.vstack([X(U, b[i]) for i in range(3)])
        dZa = lker(Ma).shape[0]
        t = lker(np.hstack([Ma, Mb])).shape[0]
    else:
        dZa = t = 0
    assert dZa <= 3 * (u - rho), (dZa, u, rho)
    FOm = GF.Zeros((int(Om.sum()), r))
    FOm[np.arange(int(Om.sum())), np.nonzero(Om)[0]] = 1
    Wc, _ = colon(FOm, U if u else GF.Zeros((0, r)), N) if u else (GF.Zeros((0, 0)), None)
    Wsp = basis(Wc @ FOm) if Wc.shape[0] else GF.Zeros((0, r))
    assert Wsp.shape[0] == t, (Wsp.shape[0], t)
    # ---- H_*, eta0
    if nY:
        bE = dotX(b, EY)
        cS = lker(bE)
        eta0 = nY - cS.shape[0]
    else:
        cS = GF.Zeros((0, 0))
        eta0 = 0
    assert eta0 <= 3 * (u - rho) - t, (eta0, u, rho, t)
    res.update(t=t, eta0=eta0, dZa=dZa)
    # ---- change of the outer basis, no renormalisation
    while True:
        M = GF(rng.integers(0, 2 ** 16, size=(3, 3)))
        if rk(M) < 3:
            continue
        a2 = [sum((M[j, i] * a[j] for j in range(3)), GF.Zeros(r)) for i in range(3)]
        b2 = [sum((M[j, i] * b[j] for j in range(3)), GF.Zeros(r)) for i in range(3)]
        N2 = cross(a2, b2)
        q0 = N2[2]
        if np.all(q0[Om] != 0):
            break
    p2 = [sum((X(p[j], GF.Ones(r) * M[j, i]) for j in range(3)), GF.Zeros(p[0].shape)) for i in range(3)]
    # p2_i(h) = pi(a2_i h): check through the definition with preimages
    for i in range(3):
        Ysi = sum((Ys[j] * M[j, i] for j in range(3)), GF.Zeros(Ys[0].shape))
        assert np.all(Ysi @ Qm == X(Hb, a2[i])) and np.all(Ysi @ Pm == p2[i])
    om = Om
    q0O = q0[om]
    v = [p2[i] + X(Hb, b2[i]) for i in range(3)]       # p + b h
    vO = [vi[:, om] for vi in v]
    aO = [x[om] for x in a2]
    bO = [x[om] for x in b2]
    # Cramer for v = b phi + a xi + e3 eta, det(b, a, e3) = b_x a_y + b_y a_x = q0
    assert np.all(bO[0] * aO[1] + bO[1] * aO[0] == q0O)
    phi = (X(vO[0], aO[1]) + X(vO[1], aO[0])) / q0O[None, :]
    xi = (X(vO[1], bO[0]) + X(vO[0], bO[1])) / q0O[None, :]
    ba = cross(bO, aO)
    eta = dotX(ba, vO) / q0O[None, :]
    for i in range(3):
        rec = X(phi, bO[i]) + X(xi, aO[i]) + (eta if i == 2 else GF.Zeros(eta.shape))
        assert np.all(rec == vO[i]), '(4)'
    # E, E' in the new basis; E = N phi + (a x l) eta, E' = N xi + (b x l) eta
    E2 = [crossX(a2, p2)[i] + X(Hb, N2[i]) for i in range(3)]
    Ep2 = crossX(b2, p2)
    al = [aO[1], aO[0], GF.Zeros(int(om.sum()))]
    bl = [bO[1], bO[0], GF.Zeros(int(om.sum()))]
    N2O = [x[om] for x in N2]
    for i in range(3):
        assert np.all(E2[i][:, om] == X(phi, N2O[i]) + X(eta, al[i]))
        assert np.all(Ep2[i][:, om] == X(xi, N2O[i]) + X(eta, bl[i]))
    Phi = X(phi, q0O)
    Xi = X(xi, q0O)
    assert np.all(Phi == E2[2][:, om]) and np.all(Xi == Ep2[2][:, om])
    assert np.all(dotX(bO, [e[:, om] for e in E2]) == X(eta, q0O))
    # (7): b_z Phi + a_z Xi = x' E_x + y' E_y + x E'_x + y E'_y   (on Omega, every h)
    E2O = [e[:, om] for e in E2]
    Ep2O = [e[:, om] for e in Ep2]
    lhs7 = X(Phi, bO[2]) + X(Xi, aO[2])
    rhs7 = X(E2O[0], bO[0]) + X(E2O[1], bO[1]) + X(Ep2O[0], aO[0]) + X(Ep2O[1], aO[1])
    assert np.all(lhs7 == rhs7), '(7)'
    r0 = N2O[0] / q0O
    s0 = N2O[1] / q0O
    assert np.all(aO[2] == r0 * aO[0] + s0 * aO[1]) and np.all(bO[2] == r0 * bO[0] + s0 * bO[1])

    def ext(Mx):          # vectors on Omega -> V (zero on Y)
        out = GF.Zeros((Mx.shape[0], r))
        out[:, om] = Mx
        return out
    UO = U[:, om] if u else GF.Zeros((0, int(om.sum())))
    if nY:
        PhiY, XiY, etaY = cY @ Phi, cY @ Xi, cY @ eta
        assert inspan(U, ext(PhiY)) and inspan(U, ext(XiY))
        assert rk(etaY) == eta0
        if cS.shape[0]:
            assert inspan(Wsp, ext(cS @ PhiY / q0O[None, :])) and inspan(Wsp, ext(cS @ XiY / q0O[None, :]))
    # ---- (5) for random T with entries in H, new basis, globally
    slots = [(0, 0), (0, 1), (0, 2), (1, 1), (1, 2), (2, 2)]
    coeffs = {s_: GF(rng.integers(0, 2 ** 16, size=(2, n))) for s_ in slots}
    Th = {s_: coeffs[s_] @ Hb for s_ in slots}
    Tp = {s_: coeffs[s_] @ p2[s_[1]] for s_ in slots}          # p_k(T_ik)
    Nz = X(Th[(1, 2)], N2[0]) + X(Th[(0, 2)], N2[1]) + X(Th[(0, 1)], N2[2])
    Gfull = sum((X(Tp[s_] + X(Th[s_], b2[s_[1]]), a2[s_[0]]) for s_ in slots), GF.Zeros((2, r)))
    ji = [sum((X(Th[(i, kk)], a2[kk]) for kk in range(3) if (i, kk) in Th), GF.Zeros((2, r))) for i in range(3)]
    pji = [sum((Tp[(i, kk)] for kk in range(3) if (i, kk) in Tp), GF.Zeros((2, r))) for i in range(3)]
    uB = sum((X(pji[i], a2[i]) + X(ji[i], b2[i]) for i in range(3)), GF.Zeros((2, r)))
    assert np.all(Nz == Gfull + uB), '(5)'
    # ---- the prices
    lO = [GF.Zeros(int(om.sum())), GF.Zeros(int(om.sum())), GF.Ones(int(om.sum()))]
    res.update(rkG=0, bnd=6 * u + 2 * t + 3 * eta0, rkGs=0, cxy=0)
    if u:
        q0U = X(UO, q0O)
        xs, ys_, xps, yps = aO[0], aO[1], bO[0], bO[1]
        Cxy = cat(*[X(UO, mon) for mon in (xs * xs, xs * ys_, ys_ * ys_, xs * xps, xs * yps, ys_ * xps, ys_ * yps)])
        cxy = rk(cat(Cxy, q0U)) - u
        assert cxy <= 6 * u
        res['cxy'] = cxy
    if nY:
        gens = []
        for (i, kk) in slots:
            direct = X((cY @ v[kk])[:, om], aO[i])                       # a_i (p_k + b_k h) on Omega
            via6 = X(X(PhiY, bO[kk]) + X(XiY, aO[kk]) + X(X(etaY, q0O), lO[kk]), aO[i])
            assert np.all(X(direct, q0O) == via6), '(6)'
            gens.append(via6)                                          # q0 G
            if u and i < 2 and kk == 2:
                extra = X(X(etaY, q0O), aO[i])
                assert inspan(cat(Cxy, extra), via6)
            if u and kk < 2:
                assert inspan(Cxy, via6)
        Gm = cat(*gens)
        if u:
            rkG = rk(cat(Gm, X(UO, q0O))) - u
        else:
            rkG = rk(Gm) if Gm is not None else 0
        assert rkG <= 6 * u + 2 * t + 3 * eta0, (rkG, u, t, eta0)
        res['rkG'] = rkG
        if cS.shape[0]:
            gensS = []
            hS = cS @ cY                                                    # H_* in H-coordinates
            for (i, kk) in slots:
                gensS.append(X((hS @ v[kk])[:, om], aO[i]))
            rkGs = rk(cat(*gensS))
            assert rkGs <= 12 * t, (rkGs, t)
            res['rkGs'] = rkGs
    # ---- K2(H) in the new basis and injectivity of T -> N.z
    mons = [a2[0] * a2[0], a2[0] * a2[1], a2[0] * a2[2], a2[1] * a2[1], a2[1] * a2[2], a2[2] * a2[2]]
    K2 = lker(np.vstack([X(Hb, f_) for f_ in mons]))
    res['K2'] = K2.shape[0]
    if K2.shape[0]:
        x = {s_: K2[:, j * n:(j + 1) * n] @ Hb for j, s_ in enumerate(slots)}
        Nz = X(x[(1, 2)], N2[0]) + X(x[(0, 2)], N2[1]) + X(x[(0, 1)], N2[2])
        assert rk(Nz) == K2.shape[0], 'T -> N.z not injective'
    res['ok'] = 1
    return res


COLS = ['m', 'k', 'n', 'rho', 'u', 'D', 'chi', 'nY', 'dZa', 't', 'eta0', 'cxy', 'rkG', 'bnd', 'rkGs', 'K2']


def row(name, res):
    return ' | '.join([name] + [str(res.get(c, '-')) for c in COLS])


if __name__ == '__main__':
    seed = int(sys.argv[1]) if len(sys.argv) > 1 else 1
    count = int(sys.argv[2]) if len(sys.argv) > 2 else 40
    rng = np.random.default_rng(seed)
    t0 = time.time()
    out = []
    print('Part 1: schemes from the repository, two random frames each (Frobenius second colour, then generic)')
    print(' | '.join(['scheme'] + COLS))
    for name, path in ks.SCHEMES:
        A, B, C, ring = ks.load(path)
        for fr in range(2):
            res = analyse(A, B, C, rng, frob=(fr == 0))
            out.append(res)
            print(row(name, res), flush=True)
    print()
    print('Part 2: %d binary test schemes with defects (construction: Fable, erzeuger.py); rows with n > 0 and u > 0'
          % count)
    n2 = len(out)
    for name, A, B, C in ks.fable_test_schemes(count, rng):
        res = analyse(A, B, C, rng, frob=bool(len(out) % 3))
        out.append(res)
        if res['n'] and res['u']:
            print(row(name, res), flush=True)
    p2_ = out[n2:]
    cnt = lambda pred: sum(1 for x in p2_ if pred(x))
    print('Part 2 counts of %d: n>0 %d; n>0 and u>0 %d; chi>0 %d; t>0 %d; eta0>0 %d; rkG>0 %d; rkGs>0 %d; K2>0 %d'
          % (len(p2_), cnt(lambda x: x['n']), cnt(lambda x: x['n'] and x['u']), cnt(lambda x: x.get('chi')),
             cnt(lambda x: x.get('t')), cnt(lambda x: x.get('eta0')), cnt(lambda x: x.get('rkG')),
             cnt(lambda x: x.get('rkGs')), cnt(lambda x: x.get('K2'))))
    print('Part 2 maxima: ' + ', '.join('%s %d' % (c, max(x.get(c, 0) for x in p2_))
                                       for c in ('n', 'u', 'D', 'chi', 'nY', 't', 'eta0', 'cxy', 'rkG', 'rkGs')))
    print('frames analysed: %d, all checks passed, %.0f s' % (len(out), time.time() - t0))
