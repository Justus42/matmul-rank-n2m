"""Independent re-computation of the spaces in fable-randtyp-steigung.md, sections 2-5, with a test of the
kernel step of Satz 1 on genuine quadratic relations.

Field arithmetic and linear algebra come from the `galois` package (GF(2^16) with its default Conway
polynomial), not from Fable's lib.py.  GF(4) = {0, 1, w, w+1} is embedded via w = x^((2^16-1)/3).

For every scheme (binary or over GF(4)) and several random frames the program computes
  K', J, S, H, W, C, U, D1, M0, psi, B, E, EE, K2(H), K2(E)
and checks
  (P1)  U in D1, dim L0 = g + d, D <= g + d + q, D = g + dOm + q,
  (P2)  u_i(h) in K', w_i(h) in K', w_i = b0 u_i on Y, delta(u_i, w_i) = c_i psi,
  (P2') B <= D + u - mu0 and EE in M0,
  (P3)  u_B(j) in D1 for a basis of J^3_0,
  (P4)  the coupling identity for a basis of K2(H) and for random T,
  Phi   ker(Phi) on K2(E) lies in ker(T -> N.z)   [the kernel step; it does not use Lemma F],
  Satz  dim K2(H) <= 6B + 3 dim EE + (D - u) + dim ker(Phi)   [general form],
        and, where Lemma F holds, ker(Phi) = 0 and dim K2(H) <= 7D + 5u - 3 mu0.
The schemes over GF(4) are not binary; Lemma F and s = 0 may fail there, and that is where quadratic
relations on H occur.  Everything in sections 2-5 except (P5) is stated for any scheme in characteristic 2.
"""
import json
import os
import sys
import time

import galois
import numpy as np

GF = galois.GF(2 ** 16)
W4 = GF.primitive_element ** ((2 ** 16 - 1) // 3)
assert W4 ** 2 == W4 + GF(1)
G4MAP = {'0': GF(0), '1': GF(1), '2': W4, '3': W4 + GF(1)}

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.normpath(os.path.join(HERE, '..', '..', '..', '..'))


# ------------------------------------------------------------------ linear algebra helpers (rows = vectors)

def gsum(it):
    it = list(it)
    acc = it[0].copy()
    for x in it[1:]:
        acc = acc + x
    return acc


def rk(M):
    M = GF(M)
    return 0 if M.size == 0 or M.shape[0] == 0 else int(np.linalg.matrix_rank(M))


def basis(M):
    """Row basis of the row space of M."""
    M = GF(M)
    if M.shape[0] == 0:
        return M
    R = M.row_reduce()
    nz = np.any(R != 0, axis=1)
    return R[nz]


def lker(M):
    """Rows c with c M = 0."""
    M = GF(M)
    if M.shape[0] == 0:
        return GF.Zeros((0, 0))
    if M.shape[1] == 0:
        return GF.Identity(M.shape[0])
    return M.left_null_space()


def inspan(Bs, V):
    V = GF(V)
    if V.shape[0] == 0:
        return True
    if Bs.shape[0] == 0:
        return not np.any(V != 0)
    return rk(np.vstack([Bs, V])) == rk(Bs)


def cat(*Ms):
    Ms = [GF(M) for M in Ms if M.shape[0]]
    return GF(np.vstack(Ms)) if Ms else None


def sub_with(Sp, cols_mask):
    """Basis of {x in rowspace(Sp) : x = 0 on cols_mask}."""
    if Sp.shape[0] == 0:
        return Sp
    c = lker(Sp[:, cols_mask])
    if c.shape[0] == 0:
        return GF.Zeros((0, Sp.shape[1]))
    return basis(c @ Sp)


def colon(Sp, target, ops):
    """{x in rowspace(Sp) : op * x in rowspace(target) for every op}.  Returns (coefficients c, basis c@Sp)."""
    d = Sp.shape[0]
    t = target.shape[0]
    blocks = []
    for i, op in enumerate(ops):
        cols = [Sp * op[None, :]]
        for j in range(len(ops)):
            cols.append(target if j == i else GF.Zeros((t, Sp.shape[1])))
        blocks.append(np.vstack(cols))
    big = np.hstack(blocks)
    c = lker(big)
    return c[:, :d], c


# ------------------------------------------------------------------ schemes

def load(path):
    d = json.load(open(os.path.join(ROOT, path)))
    ring = d.get('ring', 'Z')
    if 'GF(4)' in ring:
        conv = lambda M: GF([[int(G4MAP[str(x)]) for x in row] for row in M])
    else:
        conv = lambda M: GF([[int(x) % 2 for x in row] for row in M])
    A = [conv(t['u']) for t in d['products']]
    B = [conv(t['v']) for t in d['products']]
    C = [conv(t['w']) for t in d['products']]
    return A, B, C, ring


def check_brent(A, B, C, m):
    """sum_t alpha_t(X) beta_t(Y) C_t = X Y on matrix units."""
    r = len(A)
    T = GF.Zeros((6, 2 * m, 3 * m))
    for t in range(r):
        a = A[t].reshape(-1)
        bc = np.outer(B[t].reshape(-1), C[t].reshape(-1))
        for idx in range(6):
            if a[idx] != 0:
                T[idx] += a[idx] * bc
    ok = True
    for i in range(3):
        for j in range(2):
            R = GF.Zeros((2 * m, 3 * m))
            for l in range(m):
                R[j * m + l, i * m + l] = 1
            ok &= bool(np.all(T[2 * i + j] == R))
    return ok


# ------------------------------------------------------------------ the analysis

def analyse(A, B, C, rng, frob, out, gfix=None):
    r = len(A)
    m = B[0].shape[1]
    k = 5 * m - r
    while True:
        z = GF(int(rng.integers(2, 2 ** 16)))
        g = GF([1, int(z)]) if gfix is None else GF(gfix)
        g2 = GF([1, int(z * z)]) if frob else GF(rng.integers(1, 2 ** 16, size=2))
        Mo = GF(rng.integers(0, 2 ** 16, size=(3, 3)))
        G = GF(np.vstack([g, g2]))
        if rk(Mo) < 3 or rk(G) < 2:
            continue
        araw = GF(np.vstack([Mo @ (A[t] @ g) for t in range(r)]))
        braw = GF(np.vstack([Mo @ (A[t] @ g2) for t in range(r)]))
        if np.all(araw[:, 0] != 0):
            break
        if gfix is not None and any(not np.any(A[t] @ g) for t in range(r)):
            return None
    lam = araw[:, 0]
    a = [araw[:, i] / lam for i in range(3)]
    b = [braw[:, i] / lam for i in range(3)]
    Wm = np.linalg.inv(G)            # G @ Wm = I: columns wP, wQ
    wP, wQ = Wm[:, 0], Wm[:, 1]
    Qm = GF(np.vstack([wQ @ B[t] for t in range(r)])).T      # m x r
    Pm = GF(np.vstack([wP @ B[t] for t in range(r)])).T
    Gam = GF(np.vstack([C[t].reshape(-1) * lam[t] for t in range(r)])).T   # 3m x r
    rankL = [rk(A[t]) for t in range(r)]
    Om = np.array([x == 2 for x in rankL])
    Y = ~Om
    # Brent in the frame: Gamma(a_i pi(y)) = Gamma(b_i Q(y)) = Mo_i y^T, the other two zero
    for i in range(3):
        x1 = Gam @ (Pm * a[i][None, :]).T
        x2 = Gam @ (Qm * b[i][None, :]).T
        assert np.all(x1 == x2)
        assert not np.any(Gam @ (Qm * a[i][None, :]).T) and not np.any(Gam @ (Pm * b[i][None, :]).T)
        exp = GF.Zeros((3 * m, m))
        for l in range(3):
            for kk in range(m):
                exp[l * m + kk, kk] = Mo[i, l]
        assert np.all(x1 == exp)
    X = lambda Sp, f: Sp * f[None, :]
    Kp = basis(Gam.null_space())
    K0 = Kp.shape[0]
    assert K0 == r - 3 * m
    J = basis(Qm)
    assert J.shape[0] == m
    S = basis(cat(J, X(J, a[1]), X(J, a[2])))
    assert inspan(Kp, S)
    Csp = basis(cat(Kp, X(Kp, a[1]), X(Kp, a[2])))
    rhoJ = 3 * m - S.shape[0]
    gg = K0 - S.shape[0]
    dd = Csp.shape[0] - K0 - rhoJ
    # H via coefficients of Q: y with a1 Q(y), a2 Q(y) in J
    cH, cfull = colon(Qm, Qm, [a[1], a[2]])
    Y0 = basis(cH)
    n = Y0.shape[0]
    Hb = Y0 @ Qm
    if n:
        # preimages y1, y2 with a_i h = Q(y_i): solve against Qm (injective)
        def pre(V):
            # V rows in J; find y with y Qm = V.  Use left_null_space of [Qm; V].
            res = []
            for v in V:
                c = lker(np.vstack([Qm, v[None, :]]))
                c = c[np.nonzero(c[:, -1])[0][0]]
                res.append(c[:-1] / c[-1])
            return GF(np.vstack(res))
        Ys = [Y0, pre(X(Hb, a[1])), pre(X(Hb, a[2]))]
        assert all(np.all(Ys[i] @ Qm == X(Hb, a[i])) for i in (1, 2))
    Wsp = colon(Hb, Hb, [a[1], a[2]])[0] if n else GF.Zeros((0, 0))
    s = Wsp.shape[0] if n else 0
    e = n - 3 * k - gg - dd
    hstar = rhoJ - 3 * n + s
    lemmaF = rk(cat(J, X(J, a[1] * a[1]), X(J, a[2] * a[2]))) == 3 * m
    U = sub_with(Kp, Y)
    u = U.shape[0]
    COm = sub_with(Csp, Y)
    q = int(Om.sum()) - COm.shape[0]
    dOm = COm.shape[0] - u - rhoJ
    res = dict(m=m, r=r, k=k, n=n, s=s, g=gg, d=dd, e=e, hs=hstar, q=q, dOm=dOm, u=u, F=int(lemmaF))
    assert e >= 0 and q <= gg + dd and 0 <= dOm <= dd
    # (P1) pair space
    if Y.any():
        st = np.vstack([X(Kp, b[0])[:, Y], Kp[:, Y]])
        c = lker(st)
        D1 = basis(c[:, :K0] @ Kp) if c.shape[0] else GF.Zeros((0, r))
    else:
        D1 = Kp
    D = D1.shape[0]
    L0 = colon(Kp, Csp, [b[0]])[0]
    M0c = colon(Kp, Kp, [b[0]])[0]          # coefficients w.r.t. the basis Kp
    M0 = basis(M0c @ Kp) if M0c.shape[0] else GF.Zeros((0, r))
    mu0 = M0.shape[0]
    assert inspan(D1, U)
    assert rk(L0) == gg + dd, (rk(L0), gg, dd)
    assert D <= gg + dd + q and D == gg + dOm + q, (D, gg, dd, dOm, q)
    res.update(D=D, mu0=mu0)
    N = [a[1] * b[2] + a[2] * b[1], b[2] + a[2] * b[0], b[1] + a[1] * b[0]]
    c_ = [None, b[1] + a[1] * b[0], b[2] + a[2] * b[0]]
    # (P3) for a basis of J^3_0
    syz = lker(np.vstack([Qm, X(Qm, a[1]), X(Qm, a[2])]))
    assert syz.shape[0] == rhoJ
    ys = [syz[:, i * m:(i + 1) * m] for i in range(3)]
    if rhoJ:
        uB = gsum((ys[i] @ Pm) * a[i][None, :] for i in range(3)) + gsum((ys[i] @ Qm) * b[i][None, :] for i in range(3))
        assert inspan(D1, uB)
    if not n:
        res.update(B=0, EE=0, K2=0, K2E=0, kerPhi=0, kerNz=0, bound=D - u, ok=1)
        out.append(res)
        return res
    # (P2)
    p = [Ys[i] @ Pm for i in range(3)]
    psi = p[0] + X(Hb, b[0])
    uh = [GF.Zeros(Hb.shape)] + [p[i] + X(psi, a[i]) + X(Hb, b[i]) for i in (1, 2)]
    wh = [None] + [X(p[i], b[0]) + X(p[0], b[i]) for i in (1, 2)]
    for i in (1, 2):
        assert inspan(Kp, uh[i]) and inspan(Kp, wh[i])
        assert not np.any((wh[i] + X(uh[i], b[0]))[:, Y])
        assert np.all(X(uh[i], b[0]) + wh[i] == X(psi, c_[i]))
        assert inspan(D1, uh[i])
    psiOm = psi.copy()
    psiOm[:, Y] = 0
    Bq = rk(psiOm)
    cE = lker(psiOm)                   # coefficients (w.r.t. Hb rows) of E
    EE = basis(cat(cE @ uh[1], cE @ uh[2])) if cE.shape[0] else GF.Zeros((0, r))
    assert Bq <= D + u - mu0
    if EE.shape[0]:
        assert inspan(M0, EE)
    # K2(H): coefficient vectors x = (x00, x01, x02, x11, x12, x22), each in F^n (coordinates w.r.t. Hb)
    mons = [GF.Ones(r), a[1], a[2], a[1] * a[1], a[1] * a[2], a[2] * a[2]]
    K2 = lker(np.vstack([X(Hb, f) for f in mons]))
    nk = K2.shape[0]
    rhoH = 3 * n - rk(cat(Hb, X(Hb, a[1]), X(Hb, a[2])))
    res.update(B=Bq, EE=EE.shape[0], K2=nk, rhoH=rhoH, HP2=6 * n - nk, dimS=S.shape[0])
    assert 6 * n - nk <= S.shape[0]

    def parts(xs):
        """For coefficient rows xs (t x 6n): N.z, the error e_i, u_B(Ta), Psi, and aT a."""
        x = {key: xs[:, i * n:(i + 1) * n] for i, key in enumerate(['00', '01', '02', '11', '12', '22'])}
        Z0 = GF.Zeros((xs.shape[0], n))
        T = [[x['00'], x['01'], x['02']], [Z0, x['11'], x['12']], [Z0, Z0, x['22']]]
        h = lambda cf: cf @ Hb
        Nz = X(h(T[1][2]), N[0]) + X(h(T[0][2]), N[1]) + X(h(T[0][1]), N[2])
        ei = [gsum(T[i][kk] @ uh[kk] for kk in (1, 2)) for i in range(3)]
        Psi = gsum(X(X(T[i][kk] @ psi, a[i]), a[kk]) for i in range(3) for kk in range(3))
        uBT = GF.Zeros((xs.shape[0], r))
        aTa = GF.Zeros((xs.shape[0], r))
        for i in range(3):
            pij = gsum(T[i][kk] @ p[kk] for kk in range(3))
            ji = gsum(X(h(T[i][kk]), a[kk]) for kk in range(3))
            uBT += X(pij, a[i]) + X(ji, b[i])
            aTa += X(ji, a[i])
        return Nz, ei, uBT, Psi, aTa

    # (P4) on random T (not necessarily in K2) and on a basis of K2(H)
    xr = GF(rng.integers(0, 2 ** 16, size=(3, 6 * n)))
    for xs in ([xr, K2] if nk else [xr]):
        Nz, ei, uBT, Psi, aTa = parts(xs)
        assert np.all(Nz == gsum(X(ei[i], a[i]) for i in range(3)) + uBT + Psi), '(P4) fails'
    if nk:
        Nz, ei, uBT, Psi, aTa = parts(K2)
        assert not np.any(aTa)
        assert inspan(D1, uBT) and inspan(Kp, uBT)
        res['kerNz'] = nk - rk(Nz)
    else:
        res['kerNz'] = 0
    # K2(E): coefficient rows in E-coordinates, mapped back to H-coordinates
    nE = cE.shape[0]
    if nE:
        Eb = cE @ Hb
        K2Ec = lker(np.vstack([X(Eb, f) for f in mons]))
    else:
        K2Ec = GF.Zeros((0, 0))
    nk2e = K2Ec.shape[0]
    res['K2E'] = nk2e
    assert nk - nk2e <= 6 * Bq
    if nk2e:
        xsH = GF(np.hstack([K2Ec[:, i * nE:(i + 1) * nE] @ cE for i in range(6)]))
        Nz, ei, uBT, Psi, aTa = parts(xsH)
        assert not np.any(aTa)
        assert not np.any(Psi[:, Om]), 'Psi must vanish on Omega for entries in E'
        Phi = np.hstack([ei[0][:, Om], ei[1][:, Om], ei[2][:, Om], uBT[:, Y]])
        ck = lker(Phi)
        kerPhi = ck.shape[0]
        # the kernel step: Phi(T) = 0  =>  N.z(T) = 0
        if kerPhi:
            assert not np.any(ck @ Nz), 'kernel step fails'
            assert not np.any(ck @ uBT)
        rkPhi = nk2e - kerPhi
        assert rkPhi <= 3 * EE.shape[0] + (D - u)
    else:
        kerPhi = 0
    res['kerPhi'] = kerPhi
    bound = 6 * Bq + 3 * EE.shape[0] + (D - u) + kerPhi
    assert nk <= bound
    res['bound'] = bound
    if lemmaF and s == 0:
        assert kerPhi == 0 and res['kerNz'] == 0
        assert nk <= 7 * D + 5 * u - 3 * mu0
    res['ok'] = 1
    out.append(res)
    return res


COLS = ['m', 'r', 'k', 'n', 's', 'g', 'd', 'e', 'hs', 'q', 'dOm', 'u', 'D', 'mu0', 'F', 'rhoH', 'B', 'EE',
        'K2', 'K2E', 'kerPhi', 'kerNz', 'bound']

SCHEMES = [
    ('HK5 (bin)', 'verfahren/3x2x5-r25-hk71.json'),
    ('HK6 (bin)', 'verfahren/3x2x6-r30-hk71.json'),
    ('HK7 (bin)', 'verfahren/3x2x7-r35-hk71.json'),
    ('b79 (bin)', 'erkundung/steigung-fuenf/pappus/3x2x16-r79-gf2.json'),
    ('b89 (bin)', 'erkundung/steigung-fuenf/pappus/3x2x18-r89-gf2.json'),
    ('m13 r64 GF4', 'erkundung/steigung-fuenf/pappus/3x2x13-r64-gf4-new.json'),
    ('m14 r69 GF4', 'erkundung/steigung-fuenf/pappus/3x2x14-r69-gf4-m7.json'),
    ('m15 r74 GF4', 'erkundung/steigung-fuenf/pappus/3x2x15-r74-gf4.json'),
    ('m16 r79 GF4', 'erkundung/steigung-fuenf/pappus/3x2x16-r79-gf4.json'),
    ('m25 r123 GF4', 'erkundung/steigung-fuenf/pappus/3x2x25-r123-gf4-f27.json'),
    ('m27 r133 GF4', 'erkundung/steigung-fuenf/pappus/3x2x27-r133-gf4-g2.json'),
]

def fable_test_schemes(count, rng):
    """Defect-carrying binary test schemes built with Fable's generator (erzeuger.py): moved rank-one pieces
    and repeated right factors on a Fano line.  Only the construction is taken from there; the analysis is ours."""
    sys.path.insert(0, os.path.join(HERE, '..', 'fable-randtyp-steigung'))
    import lib as flib
    import erzeuger
    hk = {mm: flib.load('verfahren/3x2x%d-r%d-hk71.json' % (mm, 5 * mm)) for mm in (5, 6)}
    b79 = flib.load('erkundung/steigung-fuenf/pappus/3x2x16-r79-gf2.json')
    bases = [('HK5', hk[5]), ('HK6', hk[6]), ('HK5+HK6', flib.direct_sum(hk[5], hk[6])),
             ('HK6+HK6', flib.direct_sum(hk[6], hk[6])), ('b79', b79)]
    for it in range(count):
        name, S0 = bases[int(rng.integers(len(bases)))]
        steps = int(rng.integers(1, 7))
        S = erzeuger.perturb(S0, steps, rng)
        extra = int(rng.integers(1, 4)) if it % 2 else 0
        if extra:
            S = erzeuger.same_line(S, extra, rng)
        A, B, C = S
        yield ('%s/%d~%d' % (name, steps, extra), [GF(x % 2) for x in A], [GF(x % 2) for x in B], [GF(x % 2) for x in C])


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
    for name, path in SCHEMES:
        A, B, C, ring = load(path)
        assert check_brent(A, B, C, B[0].shape[1]), name
        for f in range(2):
            print(row(name, analyse(A, B, C, rng, frob=(f == 0), out=out)), flush=True)
    print()
    print('Part 2: the same schemes with the GF(4)-rational first colours (1,w), (1,w^2)')
    print('        (binary colours are not admissible: some L_t g = 0)')
    for name, path in SCHEMES:
        A, B, C, ring = load(path)
        for gv in ([1, int(W4)], [1, int(W4 * W4)]):
            res = analyse(A, B, C, rng, frob=False, out=out, gfix=gv)
            print(row(name + (' g=(1,w)' if gv[1] == int(W4) else ' g=(1,w2)'), res), flush=True)
    print()
    print('Part 3: %d binary test schemes with defects (construction: Fable, erzeuger.py)' % count)
    n3 = len(out)
    for name, A, B, C in fable_test_schemes(count, rng):
        assert check_brent(A, B, C, B[0].shape[1]), name
        res = analyse(A, B, C, rng, frob=bool(len(out) % 3), out=out)
        if res.get('q') or res.get('B') or res.get('EE') or res.get('K2') or res.get('u'):
            print(row(name, res), flush=True)
    part3 = out[n3:]
    agg = lambda key: max(x.get(key, 0) for x in part3)
    print('Part 3 maxima: ' + ', '.join('%s %d' % (kk, agg(kk)) for kk in ('g', 'd', 'q', 'u', 'D', 'mu0', 'B', 'EE', 'K2')))
    print('Part 3 counts: q>0 %d, B>0 %d, EE>0 %d, mu0>0 %d, of %d'
          % tuple([sum(1 for x in part3 if x.get(kk, 0)) for kk in ('q', 'B', 'EE', 'mu0')] + [len(part3)]))
    print()
    print('frames analysed: %d, with K2(H) != 0: %d, with K2(E) != 0: %d, with ker Phi != 0: %d'
          % (len(out), sum(1 for x in out if x.get('K2', 0)), sum(1 for x in out if x.get('K2E', 0)),
             sum(1 for x in out if x.get('kerPhi', 0))))
    print('all checks passed')
