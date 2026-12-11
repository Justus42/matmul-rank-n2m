"""Package measurement for the lift kernel lemma (exact over Q).

Extends the programme of chatgpt-moonshot-operatorstarrheit-I.md, Annex A:
for each procedure the full Brent equations are checked first, then
  1. l, u, d, eta, dim R, rk L_f, h, dim G_inf, h2           (MI)
  2. frak-h2 = dim{v(t) in Q[t]^l, deg<=2 : D(t) v(t) in R[t]} (FB 2.1), checks h2<=frak-h2, d=0 => equality
  3. per basis relation of R: support size, number of distinct directions [c_w^A]
  4. rank of the vectors k_w = M_{n_w} e_w (and k_w in D)
  5. for G_inf != 0: is tau_w injective, i.e. (H_inf (x) w) cap D = 0
Every quantity is computed for two different admissible pairs (f0,f1);
the results must agree.  Run:  python3 claudecode-paketmessung.py
"""
import json, os, sys, time, signal
from itertools import product
import numpy as np
import sympy as s

HERE = os.path.dirname(os.path.abspath(__file__))
VERF = os.path.normpath(os.path.join(HERE, '..', '..', 'verfahren'))

# ---------------------------------------------------------------- data
def load_json(name):
    d = json.load(open(os.path.join(VERF, name)))
    m = d['m']
    S = []
    for p in d['products']:
        S.append((s.Matrix(3, 2, [s.Rational(x) for r in p['u'] for x in r]),
                  s.Matrix(2, m, [s.Rational(x) for r in p['v'] for x in r]),
                  s.Matrix(3, m, [s.Rational(x) for r in p['w'] for x in r])))
    return S

def hk3_from_hk6():
    S = load_json('3x2x6-r30-hk71.json')[:15]
    return [(A, B[:, :3], C[:, :3]) for A, B, C in S]

def check_brent(S):
    """All 6*(2m)*(3m) Brent equations, exact (int64 if all entries are integers, else Fractions)."""
    from fractions import Fraction
    m = S[0][1].cols
    integral = all(x.q == 1 for term in S for M in term for x in M)
    if integral:
        mx = max(abs(int(x)) for term in S for M in term for x in M)
        assert len(S) * max(mx, 1) ** 3 < 2 ** 63
        dt, cv = np.int64, (lambda x: int(x))
    else:
        dt, cv = object, (lambda x: Fraction(int(x.p), int(x.q)))
    a = np.array([[cv(x) for x in A] for A, B, C in S], dtype=dt)
    b = np.array([[cv(x) for x in B] for A, B, C in S], dtype=dt)
    c = np.array([[cv(x) for x in C] for A, B, C in S], dtype=dt)
    out = np.einsum('ta,tb,tc->abc', a, b, c)
    want = np.zeros((6, 2 * m, 3 * m), dtype=dt)
    for i, k, j in product(range(3), range(2), range(m)):
        want[2 * i + k, m * k + j, m * i + j] = 1
    return bool((out == want).all())

def naive(m):
    out = []
    for i, k, j in product(range(3), range(2), range(m)):
        A = s.zeros(3, 2); B = s.zeros(2, m); C = s.zeros(3, m)
        A[i, k] = B[k, j] = C[i, j] = 1; out.append((A, B, C))
    return out

def naive_rowtwisted():
    """naive1 (m=1); row i of A uses its own basis r_s of F^{1x2}, dual columns d_s.
    I_2 = sum_s d_s r_s, so A_i.B = sum_s (A_i d_s)(r_s B): u = e_i d_s^T, v = r_s^T, w = e_i."""
    bases = [[(1, 0), (0, 1)], [(1, 1), (1, -1)], [(1, 2), (1, 3)]]
    out = []
    for i in range(3):
        R = s.Matrix(bases[i]); Rinv = R.inv()      # rows r_s ; columns of Rinv = d_s
        for sidx in range(2):
            d = Rinv[:, sidx]; r = R[sidx, :]
            A = s.zeros(3, 2); A[i, :] = d.T
            B = r.T.copy(); C = s.zeros(3, 1); C[i, 0] = 1
            out.append((A, B, C))
    return out

def naive_Abasis():
    """naive1 where, for the second inner index k=1, the A-basis (e1,e2,e1+e2+e3) is used:
    A[:,1] = sum_s (d_s.A[:,1]) b_s,  u = d_s e_1^T, v = e_1^T (row k=1 of B), w = b_s."""
    out = []
    for i in range(3):                      # k = 0: standard basis
        A = s.zeros(3, 2); A[i, 0] = 1
        B = s.zeros(2, 1); B[0, 0] = 1
        C = s.zeros(3, 1); C[i, 0] = 1
        out.append((A, B, C))
    Bm = s.Matrix([[1, 0, 1], [0, 1, 1], [0, 0, 1]])   # columns b_s
    Binv = Bm.inv()                                    # rows d_s
    for sidx in range(3):
        A = s.zeros(3, 2); A[:, 1] = Binv[sidx, :].T
        B = s.zeros(2, 1); B[1, 0] = 1
        C = Bm[:, sidx]
        out.append((A, B, C))
    return out

def direct(S1, S2):
    m, n = S1[0][1].cols, S2[0][1].cols
    return ([(A, B.row_join(s.zeros(2, n)), C.row_join(s.zeros(3, n))) for A, B, C in S1] +
            [(A, s.zeros(2, m).row_join(B), s.zeros(3, m).row_join(C)) for A, B, C in S2])

def rank(M): return M.to_DM().rank()
def mix(S, split):
    S = list(S)
    for i in range(split):
        for j in range(split, len(S)):
            A, B, C = S[i]; A2, B2, C2 = S[j]
            if A == A2 and rank(A) == 1:
                S[i] = (A, B, C + C2); S[j] = (A2, B2 - B, C2)
                return S, (i + 1, j + 1)
    raise ValueError('no equal rank-one first factor')

# ---------------------------------------------------------------- helpers
def flat(M): return s.Matrix(list(M))
def row(M, i): return M[i, :].T
def outer(a, b): return flat(a * b.T)
def dot(a, b): return (a.T * b)[0]
def stack(*xs): return s.Matrix.vstack(*xs)
def cols(xs, n): return s.Matrix.hstack(*xs) if xs else s.zeros(n, 0)
def zero(M): return M == s.zeros(*M.shape)
def projdir(v):
    i = next(i for i, x in enumerate(v) if x != 0)
    return tuple(x / v[i] for x in v)

def poly_h2(U, alpha, beta, ell):
    """frak-h2: v0,v1,v2 in Q^ell with rho_k in R=ker U, rho = D(t)v(t), D=diag(alpha+t*beta)."""
    Da, Db = s.diag(*alpha), s.diag(*beta)
    Z = s.zeros(U.rows, ell)
    rows = [U * Da, Z, Z], [U * Db, U * Da, Z], [Z, U * Db, U * Da], [Z, Z, U * Db]
    big = s.Matrix.vstack(*[s.Matrix.hstack(*r) for r in rows])
    return 3 * ell - rank(big)

# ---------------------------------------------------------------- analysis
def analyze(S, g, f0f1, tag, lams=(2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37)):
    m = S[0][1].cols; n = 3 * m
    g = s.Matrix(g); f0 = s.Matrix(f0f1[0]); f1 = s.Matrix(f0f1[1])
    t = next(t for t in range(100) if all(dot(g, A[:, 0] + t * A[:, 1]) != 0 for A, B, C in S))
    O = []; Y = []
    for A, B, C in S:
        aa = A[:, 0] + t * A[:, 1]; c = dot(g, aa); a = aa / c; b = A[:, 1] / c
        p = c * row(B, 0); q = c * (row(B, 1) - t * row(B, 0)); beta = dot(g, b)
        z = outer(a, q); w = outer(a, p); l = outer(b, q) - w; N = -outer(b, p)
        item = (a, b, p, q, z, w, l, N, flat(C), beta)
        (O if rank(A) == 2 else Y).append(item)
    ell = len(O); k = n - ell
    chk = {}
    chk['|Y|=2k'] = (len(Y) == 2 * k)
    if len(Y) != 2 * k:
        return {'tag': tag, 'fail': '|Y| != 2k', 'chk': chk}
    Z = cols([x[4] for x in Y], n); W = cols([x[5] for x in Y], n); F = stack(Z, W)
    V = cols(Z.row_join(W).columnspace(), n)
    chk['dim V=k'] = (V.cols == k)
    dual = s.Matrix.vstack(*[s.Matrix([[*(x[9] * x[8]), *x[8]]]) for x in Y])
    chk['dual*F=I'] = (dual * F == s.eye(2 * k))
    if not (chk['dim V=k'] and chk['dual*F=I']):
        return {'tag': tag, 'fail': 'frame', 'chk': chk}
    beta_d = s.diag(*[x[9] for x in Y]); K = F * beta_d * dual

    # basis of H_inf^* dual pair
    Fm = stack(g.T, f0.T, f1.T)
    if Fm.det() == 0:
        return {'tag': tag, 'fail': 'pair (f0,f1) not a basis of H_inf^*', 'chk': chk}
    Fi = Fm.inv(); e0, e1 = Fi[:, 1], Fi[:, 2]       # g(e_i)=0, f_j(e_i)=delta
    pi = lambda h: s.kronecker_product(h.T, s.eye(m))
    P = pi(g)
    # T, N from K
    T = K[:n, :n]; Nn = -K[n:, :n]
    Bop = stack(P, P * T, -P * Nn)
    BV = Bop * V
    d = k - rank(BV)
    U = cols([stack(x[3], x[2]) for x in O], 2 * m)
    u = rank(U); R = cols(U.nullspace(), ell)
    eta = k - m - d - u
    chk['rank(P V)=m'] = (rank(P * V) == m)
    chk['eta>=0'] = (eta >= 0)
    chk['T z=l, N z=n'] = all(T * x[4] == x[6] and Nn * x[4] == x[7] for x in O)
    chk['dim R-d-eta=2(l-m)'] = (R.cols - d - eta == 2 * (ell - m))
    chk['K(0,v)=(v,0), K V^2 stable'] = (K[:n, n:] * V == V and zero(K[n:, n:] * V))

    def Aop(h):
        return (F * s.diag(*[dot(h, x[0]) for x in Y]) * dual)
    ZO = cols([x[4] for x in O], n)
    def disp(h):
        Ah = Aop(h)[:n, :n]
        return Ah * ZO - ZO * s.diag(*[dot(h, x[0]) for x in O])
    M0, M1 = disp(f0), disp(f1)
    chk['M_f maps to ker g'] = zero(P * M0) and zero(P * M1)
    chk['(M7) pi_f1 M0 = pi_f0 M1'] = (pi(f1) * M0 == pi(f0) * M1)
    chk['S injective'] = (rank(stack(M0, M1)) == ell)
    # B_f and (M2) for f0,f1
    Mf0 = Aop(f0)
    Bf0 = Mf0[:n, n:]
    rankBf = max(rank(Bf0 * V), rank(Aop(f1)[:n, n:] * V))
    chk['B_f V in D'] = zero(Bop * Bf0 * V)
    chk['(M2)'] = all(zero(Bop * Aop(h)[:n, :n] * V - stack(pi(h), pi(h) * T, -pi(h) * Nn) * V) for h in (f0, f1))

    # generic nullity h of M(t)=M0+tM1
    rk_t = max(rank(M0 + tt * M1) for tt in (2, -3, 7, 11))
    h_ = ell - rk_t
    # G2 (packets) from S
    S3 = stack(pi(f0) * M0, pi(f1) * M0, pi(f1) * M1)   # coordinates (e0e0, e0e1, e1e1)
    Hh = cols(S3.T.nullspace(), 3 * m).T
    h2 = m - rank(stack(Hh[:, :m], Hh[:, m:2 * m], Hh[:, 2 * m:]))
    # G_inf
    GM = s.Matrix.vstack(*[y.T * s.Matrix(3, m, list(x[8])) for x in O for y in (e0, e1)]) if O else s.zeros(1, m)
    Gb = GM.nullspace()
    Gdim = len(Gb)
    for w in Gb:
        X = cols([flat(e0 * w.T), flat(e1 * w.T)], n)
        chk['G_inf: H(x)w in V'] = chk.get('G_inf: H(x)w in V', True) and rank(V.row_join(X)) == k
    # frak-h2
    alpha = [dot(f0, x[1]) - dot(f0, x[0]) * x[9] for x in O]   # f0(c^A_w)
    betaa = [dot(f1, x[1]) - dot(f1, x[0]) * x[9] for x in O]           # f1(c^A_w)
    fh2 = poly_h2(U, alpha, betaa, ell) if ell else 0
    chk['h2<=frak-h2'] = (h2 <= fh2)
    if d == 0: chk['d=0 => h2=frak-h2'] = (h2 == fh2)
    # lift for admissible f = f0 + lam f1
    lam_used = None; rejected = []
    for lam in lams:
        f = f0 + lam * f1
        den = [dot(f, x[1]) - dot(f, x[0]) * x[9] for x in O]
        if all(den): lam_used = lam; break
        rejected.append(lam)
    Rn = R.cols
    if lam_used is None:
        rkL = None; kerL = None
    else:
        Mf = Aop(f)[:n, :n]
        L = cols([(Mf * x[4] - dot(f, x[0]) * x[4]) / hh for x, hh in zip(O, den)], n)
        chk['B L = (0,U)'] = (Bop * L == stack(s.zeros(m, ell), U))
        Lr = L * R; rkL = rank(Lr); kerL = Rn - rkL
        chk['B L R = 0'] = zero(Bop * Lr)
    # relations: reduced basis, support, directions
    cvec = [x[1] - x[9] * x[0] for x in O]
    rel = []
    if Rn:
        Rb = R.T.to_DM().rref()[0].to_Matrix()
        for i in range(Rn):
            r = Rb[i, :]
            supp = [j for j in range(ell) if r[j] != 0]
            dirs = {projdir(cvec[j]) for j in supp}
            rel.append((len(supp), len(dirs)))
    # k_w = M_{n_w} e_w
    kvecs = []
    for j, x in enumerate(O):
        nw = cvec[j].cross(g)
        Mn = Aop(nw)[:n, :n]
        kvecs.append(Mn * x[4] - dot(nw, x[0]) * x[4])
    Kmat = cols(kvecs, n) if O else s.zeros(n, 0)
    rank_kw = rank(Kmat)
    chk['k_w in D'] = zero(Bop * Kmat) if O else True
    # tau_w injective
    tau = None
    if Gdim:
        tau = []
        cand = list(Gb)
        if Gdim > 1:
            cand += [sum((c * w for c, w in zip(cs, Gb)), s.zeros(m, 1)) for cs in ((1, 1) + (0,) * (Gdim - 2), (1, 2) + (0,) * (Gdim - 2), (1, -1) + (0,) * (Gdim - 2))]
        for w in cand:
            X = cols([flat(e0 * w.T), flat(e1 * w.T)], n)
            tau.append(rank(Bop * X) == 2)
    res = dict(tag=tag, m=m, ell=ell, u=u, d=d, eta=eta, dimR=Rn, rkL=rkL, h=h_, kerL=kerL,
               Ginf=Gdim, h2=h2, fh2=fh2, rankBf=rankBf, rel=rel, rank_kw=rank_kw,
               tau_inj=(None if tau is None else all(tau)), shear=t, lam=lam_used, rejected=rejected, chk=chk)
    return res

PAIRS = [((0, 1, 0), (0, 0, 1)), ((1, 1, 0), (0, 1, 3))]
KEYS = ['m', 'ell', 'u', 'd', 'eta', 'dimR', 'rkL', 'h', 'Ginf', 'h2', 'fh2', 'rankBf', 'rel', 'rank_kw', 'tau_inj']

def fmt(r):
    if 'fail' in r: return f"{r['tag']}: FAIL {r['fail']} {r['chk']}"
    bad = [k for k, v in r['chk'].items() if not v]
    return (f"{r['tag']}: m={r['m']}, ell={r['ell']}, u={r['u']}, d={r['d']}, eta={r['eta']}, R={r['dimR']}, rank_L={r['rkL']}, "
            f"h={r['h']}, G_infty={r['Ginf']}, h2={r['h2']}, frak_h2={r['fh2']}, rank_Bf={r['rankBf']}, rel(support,dirs)={r['rel']}, "
            f"rank_kw={r['rank_kw']}, tau_injective={r['tau_inj']}, shear={r['shear']}, f=f0+{r['lam']}*f1 (rejected lam: {r['rejected']}), "
            f"failed_checks={bad}")

class TO(Exception): pass
def _alarm(*a): raise TO()

def measure(S, g, tag, limit=1500):
    ok = check_brent(S)
    print(f"{tag}: full Brent {'OK' if ok else 'FAILED'}", flush=True)
    if not ok: return None
    out = []
    t0 = time.time()
    signal.signal(signal.SIGALRM, _alarm); signal.alarm(limit)
    try:
        for pi_, pair in enumerate(PAIRS):
            r = analyze(S, g, pair, f"{tag} [pair {pi_ + 1}]")
            print(fmt(r), flush=True); out.append(r)
        signal.alarm(0)
    except TO:
        print(f"{tag}: aborted after {limit}s (too slow, omitted)", flush=True); return None
    if all('fail' not in r for r in out):
        same = all(out[0][k] == out[1][k] for k in KEYS)
        print(f"{tag}: pairs agree: {same}  ({time.time() - t0:.0f}s)", flush=True)
        if not same:
            print(f"{tag}: DIFFERENCES: " + str({k: (out[0][k], out[1][k]) for k in KEYS if out[0][k] != out[1][k]}), flush=True)
    return out

if __name__ == '__main__':
    g = (1, 2, 4)
    h3 = hk3_from_hk6()
    h5 = load_json('3x2x5-r25-hk71.json'); h6 = load_json('3x2x6-r30-hk71.json')
    h7 = load_json('3x2x7-r35-hk71.json'); h8 = load_json('3x2x8-r40-hk71.json')
    h88 = direct(h8, h8)
    h88m, ij = mix(h88, len(h8))
    cases = [('HK3', h3), ('HK5', h5), ('HK6', h6), ('HK7', h7), ('HK8', h8),
             ('HK8+HK8', h88), ('HK8+HK8 mixed', h88m), ('HK8+naive1', direct(h8, naive(1))),
             ('TEST eta>0: HK8+rowtwisted naive1', direct(h8, naive_rowtwisted())),
             ('TEST B_f!=0: HK8+naive1 with A-basis', direct(h8, naive_Abasis()))]
    only = sys.argv[1:]
    print('mixed term indices (1-based):', ij)
    for tag, S in cases:
        if only and tag not in only: continue
        measure(S, g, tag)
