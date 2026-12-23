"""Two-frame profile of a <3,2,m> scheme (field: F_p for rational schemes, GF(2^16) for binary ones).

U-frame (colour phi0 fixed, rows move; points A_t phi0 in the plane P(V^*)):
    P  = {(d0_t * rho_t(x))_t},  rho_t = B_t^T J phi0,  d0 = v0^T A_t phi0
    H  = {h in P : D1 h, D2 h in P},  W = {h in H : D1 h, D2 h in H},   D_i = (v_i^T A_t phi0)/d0
    n = dim H, s = dim W, g = (r - 3m) - dim(P + D1 P + D2 P), hstar = dim K - 3n + s, K = linear syzygies of P
    identity:  n = 3k + g + (d + e),  k = 5m - r      (the project's "Defizit-Bruecke")
V-frame (row v0 fixed, colours move; points A_t^T v0 on the line P(U^*)):
    P' = {(<C_t, N>)_t : N has zero v0-row}  (dim 2m),  E = (v0^T A_t phi1)/d0
    H' = {x in P' : E x in P'}, W' = {x in H' : E x in H'}, I' = {x in W' : E x in W'}
    identity:  dim W' = 2k + 2 g' + z,  g' = (m - k) - (2m - dim H'),  z = (2m - dim H') - (dim H' - dim W')
"""
import sys, os, glob, json
from fractions import Fraction
import numpy as np


class Fp:
    def __init__(self, p=32003):
        self.p = p
        self.name = 'F_%d' % p
    def add(self, a, b): return (a + b) % self.p
    def sub(self, a, b): return (a - b) % self.p
    def mul(self, a, b): return (a * b) % self.p
    def inv(self, a):
        a = np.asarray(a, dtype=np.int64)
        out = np.ones_like(a); base = a % self.p; e = self.p - 2
        while e:
            if e & 1: out = out * base % self.p
            base = base * base % self.p; e >>= 1
        return out
    def rand(self, rng, shape): return rng.integers(1, self.p, size=shape)
    def conv(self, s):
        f = Fraction(s)
        return (f.numerator % self.p) * pow(f.denominator % self.p, self.p - 2, self.p) % self.p


class F2e:
    """GF(2^16), primitive polynomial x^16 + x^12 + x^3 + x + 1."""
    def __init__(self):
        self.name = 'GF(2^16)'
        q = 1 << 16
        self.exp = np.zeros(2 * q, dtype=np.int64); self.log = np.zeros(q, dtype=np.int64)
        x = 1
        for i in range(q - 1):
            self.exp[i] = x; self.log[x] = i
            x <<= 1
            if x & q: x ^= 0x1100B
        self.exp[q - 1:2 * (q - 1)] = self.exp[:q - 1]
        self.q = q
    def add(self, a, b): return np.bitwise_xor(a, b)
    sub = add
    def mul(self, a, b):
        a = np.asarray(a, dtype=np.int64); b = np.asarray(b, dtype=np.int64)
        a, b = np.broadcast_arrays(a, b)
        out = self.exp[self.log[a] + self.log[b]]
        return np.where((a == 0) | (b == 0), 0, out)
    def inv(self, a):
        a = np.asarray(a, dtype=np.int64)
        return self.exp[(self.q - 1 - self.log[a]) % (self.q - 1)]
    def rand(self, rng, shape): return rng.integers(1, self.q, size=shape)
    def conv(self, s): return int(Fraction(s).numerator) & 1


def rref(F, M):
    A = np.array(M, dtype=np.int64).copy()
    rows, cols = A.shape
    piv = []; r = 0
    for c in range(cols):
        if r == rows: break
        nz = np.nonzero(A[r:, c])[0]
        if len(nz) == 0: continue
        k = r + nz[0]
        if k != r: A[[r, k]] = A[[k, r]]
        A[r] = F.mul(A[r], F.inv(A[r, c]))
        col = A[:, c].copy(); col[r] = 0
        idx = np.nonzero(col)[0]
        if len(idx):
            A[idx] = F.sub(A[idx], F.mul(col[idx][:, None], A[r][None, :]))
        piv.append(c); r += 1
    return A[:r], piv


def rank(F, M):
    M = np.asarray(M)
    return 0 if M.size == 0 else len(rref(F, M)[1])


def nullspace(F, M):
    M = np.asarray(M, dtype=np.int64)
    rows, cols = M.shape
    R, piv = rref(F, M)
    pset = set(piv)
    free = [c for c in range(cols) if c not in pset]
    N = np.zeros((len(free), cols), dtype=np.int64)
    zero = np.zeros(1, dtype=np.int64)
    for i, f in enumerate(free):
        N[i, f] = 1
        for j, pc in enumerate(piv):
            N[i, pc] = F.sub(zero, R[j, f])[0]
    return N


def mat(F, a, b):
    """Matrix product over F (small sizes)."""
    a = np.asarray(a, dtype=np.int64); b = np.asarray(b, dtype=np.int64)
    out = np.zeros((a.shape[0], b.shape[1]), dtype=np.int64)
    for j in range(a.shape[1]):
        out = F.add(out, F.mul(a[:, j][:, None], b[j][None, :]))
    return out


def colon(F, Sp, target, ops):
    """Rows of Sp spanning a subspace S; return basis of {x in S : op*x in span(target) for all ops}."""
    d, r = Sp.shape
    if d == 0: return Sp
    t = target.shape[0]
    neg = F.sub(np.zeros_like(target), target)
    blocks = []
    for i, op in enumerate(ops):
        row = [F.mul(Sp, op[None, :])]
        for j in range(len(ops)):
            row.append(neg if j == i else np.zeros_like(target))
        blocks.append(np.concatenate(row, axis=0).T)       # r x (d + len(ops) t)
    ns = nullspace(F, np.concatenate(blocks, axis=0))
    c = ns[:, :d]
    if c.shape[0] == 0: return np.zeros((0, r), dtype=np.int64)
    return rref(F, mat(F, c, Sp))[0]


def load(F, path):
    d = json.load(open(path))
    conv = lambda M: np.array([[F.conv(x) for x in row] for row in M], dtype=np.int64)
    A = np.array([conv(t['u']) for t in d['products']]); B = np.array([conv(t['v']) for t in d['products']])
    C = np.array([conv(t['w']) for t in d['products']])
    return A, B, C


def naive(m):
    A, B, C = [], [], []
    for i in range(3):
        for j in range(2):
            for l in range(m):
                a = np.zeros((3, 2), dtype=np.int64); a[i, j] = 1
                b = np.zeros((2, m), dtype=np.int64); b[j, l] = 1
                c = np.zeros((3, m), dtype=np.int64); c[i, l] = 1
                A.append(a); B.append(b); C.append(c)
    return np.array(A), np.array(B), np.array(C)


def direct_sum(S1, S2):
    A1, B1, C1 = S1; A2, B2, C2 = S2
    m1, m2 = B1.shape[2], B2.shape[2]
    pad = lambda X, left, right: np.concatenate([np.zeros(X.shape[:2] + (left,), dtype=np.int64), X, np.zeros(X.shape[:2] + (right,), dtype=np.int64)], axis=2)
    return (np.concatenate([A1, A2]), np.concatenate([pad(B1, 0, m2), pad(B2, m1, 0)]), np.concatenate([pad(C1, 0, m2), pad(C2, m1, 0)]))


def contract(F, vec, T, axis):
    """Contract a 3-index array T[t, i, j] with vec along axis (1 or 2)."""
    out = np.zeros((T.shape[0], T.shape[3 - axis]), dtype=np.int64)
    for i in range(T.shape[axis]):
        sl = T[:, i, :] if axis == 1 else T[:, :, i]
        out = F.add(out, F.mul(vec[i], sl))
    return out


def check_brent(F, A, B, C):
    r, m = A.shape[0], B.shape[2]
    ok = True
    for i in range(3):
        for j in range(2):
            lhs = np.zeros((2 * m, 3 * m), dtype=np.int64)
            for t in np.nonzero(A[:, i, j])[0]:
                lhs = F.add(lhs, F.mul(A[t, i, j], F.mul(B[t].reshape(-1)[:, None], C[t].reshape(-1)[None, :])))
            rhs = np.zeros((2 * m, 3 * m), dtype=np.int64)
            for l in range(m): rhs[j * m + l, i * m + l] = 1
            ok = ok and np.array_equal(lhs, rhs)
    return ok


def profile(F, S, rng):
    A, B, C = S
    r, m = A.shape[0], B.shape[2]
    k = 5 * m - r
    one = np.ones(1, dtype=np.int64)
    while True:
        Vb = F.rand(rng, (3, 3)); phi0 = F.rand(rng, 2); phi1 = F.rand(rng, 2)
        aug = np.concatenate([Vb.T, np.eye(3, dtype=np.int64)], axis=1)
        R, piv = rref(F, aug)
        if piv != [0, 1, 2]: continue
        det = F.sub(F.mul(phi0[0], phi1[1]), F.mul(phi0[1], phi1[0]))
        Aphi0 = contract(F, phi0, A, 2)                      # r x 3
        Aphi1 = contract(F, phi1, A, 2)
        d = [contract(F, Vb[a], Aphi0[:, :, None], 1)[:, 0] for a in range(3)]
        e1 = contract(F, Vb[0], Aphi1[:, :, None], 1)[:, 0]
        if det != 0 and np.all(d[0] != 0) and np.all(e1 != 0): break
    psi = R[:, 3:]                                           # (Vb^T)^{-1}: column a is the dual functional? test:
    if not np.array_equal(mat(F, psi, Vb.T), np.eye(3, dtype=np.int64)): raise RuntimeError
    # psi @ Vb^T = I  ->  row a of psi paired with v_b gives delta
    d0inv = F.inv(d[0])
    D1 = F.mul(d[1], d0inv); D2 = F.mul(d[2], d0inv); E = F.mul(e1, d0inv)
    u1 = np.array([phi0[1], F.sub(np.zeros(1, dtype=np.int64), phi0[0:1])[0]])
    rho = contract(F, u1, B, 1)                              # r x m
    omega = int(sum(1 for t in range(r) if rank(F, A[t]) == 2))
    # U-frame
    Pm = rref(F, F.mul(rho.T, d[0][None, :]))[0]
    assert Pm.shape[0] == m
    H = colon(F, Pm, Pm, [D1, D2])
    Wsp = colon(F, H, H, [D1, D2])
    VP = rref(F, np.concatenate([Pm, F.mul(Pm, D1[None, :]), F.mul(Pm, D2[None, :])]))[0]
    n, s = H.shape[0], Wsp.shape[0]
    g = (r - 3 * m) - VP.shape[0]
    dimK = 3 * m - VP.shape[0]
    VH = rank(F, np.concatenate([H, F.mul(H, D1[None, :]), F.mul(H, D2[None, :])])) if n else 0
    # V-frame
    rows = []
    for a in (1, 2):
        rows.append(contract(F, psi[a], C, 1).T)             # m x r
    Pd = rref(F, np.concatenate(rows))[0]
    Hd = colon(F, Pd, Pd, [E]); Wd = colon(F, Hd, Hd, [E]); Id = colon(F, Wd, Wd, [E])
    nd, sd, idd = Hd.shape[0], Wd.shape[0], Id.shape[0]
    gd = (m - k) - (Pd.shape[0] - nd)
    z = (Pd.shape[0] - nd) - (nd - sd)
    res = dict(m=m, r=r, k=k, Omega=omega, n=n, s=s, g=g, d_plus_e=n - 3 * k - g, hstar=dimK - 3 * n + s, VH=VH,
               dimPd=Pd.shape[0], nd=nd, sd=sd, id=idd, gd=gd, z=z)
    assert res['d_plus_e'] >= 0 and g >= 0 and gd >= 0 and z >= 0 and sd == 2 * k + 2 * gd + z
    return res


if __name__ == '__main__':
    here = os.path.dirname(os.path.abspath(__file__))
    base = os.path.join(here, '..', '..', '..', 'steigung-fuenf', 'pappus')
    vdir = os.path.join(here, '..', '..', '..', '..', 'verfahren')
    seed = int(sys.argv[1]) if len(sys.argv) > 1 else 1
    rng = np.random.default_rng(seed)
    Fq = Fp(); F2 = F2e()
    cols = ['m', 'r', 'k', 'Omega', 'n', 's', 'g', 'd_plus_e', 'hstar', 'VH', 'dimPd', 'nd', 'sd', 'id', 'gd', 'z']
    print('scheme | field | ' + ' | '.join(cols))
    def run(name, F, S):
        assert check_brent(F, *S), name
        p = profile(F, S, rng)
        print(name + ' | ' + F.name + ' | ' + ' | '.join(str(p[c]) for c in cols), flush=True)
    L = lambda F, d, f: load(F, os.path.join(d, f))
    run('naive m=1', Fq, naive(1)); run('naive m=2', Fq, naive(2))
    for mm in (5, 6, 7, 8):
        run('HK m=%d' % mm, Fq, L(Fq, vdir, '3x2x%d-r%d-hk71.json' % (mm, 5 * mm)))
    run('HK5 + naive1', Fq, direct_sum(L(Fq, vdir, '3x2x5-r25-hk71.json'), naive(1)))
    run('HK5 + HK6', Fq, direct_sum(L(Fq, vdir, '3x2x5-r25-hk71.json'), L(Fq, vdir, '3x2x6-r30-hk71.json')))
    for f in ['3x2x13-r64-q-from3.json', '3x2x13-r64-q-from11.json', '3x2x14-r69-q-m7.json', '3x2x15-r74-q.json', '3x2x16-r79-q.json']:
        run(f, Fq, L(Fq, base, f))
    run('64er + HK5', Fq, direct_sum(L(Fq, base, '3x2x13-r64-q-from3.json'), L(Fq, vdir, '3x2x5-r25-hk71.json')))
    for f in ['3x2x16-r79-gf2.json', '3x2x16-r79-gf2-codex.json', '3x2x17-r84-gf2.json', '3x2x18-r89-gf2.json']:
        run(f, F2, L(F2, base, f))
    for f in ['3x2x25-r123-q-f27.json', '3x2x27-r133-q-g2.json', '3x2x27-r133-q-23.json']:
        run(f, Fq, L(Fq, base, f))
    if '--big' in sys.argv:
        run('3x2x99-r486-q-f108.json', Fq, L(Fq, base, '3x2x99-r486-q-f108.json'))

