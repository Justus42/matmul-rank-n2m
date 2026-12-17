"""Descent test for subspaces G of dimension j = 2, 3 (Sol §3, formula (F)).

Works in a frame s with g(s) = 0 (B is a graph over V1), where
   d_G = dim K_G - delta_G <= dim K_G,    K_G = V1 ∩ (A⊗G).
With chi : U -> A⊗B_H (rank k = 3n), G0 = ker chi, D = G∩G0, U_H = chi(G),
t = dim U_H, one has EXACTLY (report §3.1)
   dim K_G = kappa(D) + dim{ y in Y_U : (id⊗sigma)(y) in V1 + A⊗D },
   kappa(D) = dim(V1 ∩ A⊗D),  Y_U = (A⊗U_H) ∩ Y,  Y = (id⊗chi)(V1),
where sigma : U_H -> G is the inverse of chi|_G on a complement of D.
By (P2) dim Y_U <= t(t+1)/2 with equality only for U_H = A_t⊗b.
A subspace G can have d_G >= 2j only if kappa(D) + dim Y_U >= 2j.
The surviving families are enumerated completely; the lift condition is
linear in the lift gamma : U_H -> G0/D and is solved exactly; every
solution G is then evaluated exactly (d_G = dim(B ∩ (A⊗G)^3)).
"""
import sys, itertools, time
import numpy as np
from scheme import load
from frame import structure
from lines import dG_direct


def subspaces(F, n, d):
    """All d-dim subspaces of F^n as RREF bases (rows)."""
    q = F.q
    out = []
    for piv in itertools.combinations(range(n), d):
        free = [(i, c) for i in range(d) for c in range(n) if c > piv[i] and c not in piv]
        for vals in itertools.product(range(q), repeat=len(free)):
            Mx = np.zeros((d, n), dtype=np.int32)
            for i in range(d): Mx[i, piv[i]] = 1
            for (i, c), v in zip(free, vals): Mx[i, c] = v
            out.append(Mx)
    return out


class Ctx:
    def __init__(self, S, s):
        self.S = S; F = self.F = S['F']; m = self.m = S['m']
        o, obj = structure(S, s)
        assert o['g'] == 0 and o['zero_a'] == 0, o
        self.info = o
        self.B = obj['B']; self.V1 = obj['V1']; self.chi = obj['chi']
        self.n = len(obj['Phis']); self.k = o['k']
        assert self.k == 3 * self.n
        self.G0 = F.rowbasis(obj['G0'])                      # basis rows in U
        # Y = (id⊗chi)(V1) in A⊗(A⊗B_H) ; index i'*(3n) + (nu*3+i)
        self.Y = F.rowbasis(np.array([F.matmul(z.reshape(3, m), self.chi.T).reshape(-1) for z in self.V1], dtype=np.int32))
        # right inverse sigma0 of chi : (3n) -> U, chi sigma0 = I
        self.sigma0 = self.right_inverse(self.chi)
        self.V1ann = F.annihilator(self.V1)                 # functionals on A⊗U

    def right_inverse(self, C):
        F = self.F
        k, m = C.shape
        X = np.zeros((m, k), dtype=np.int32)
        CT = C.T
        for e in range(k):
            target = np.zeros(k, dtype=np.int32); target[e] = 1
            # find x with C x = e : solve x C^T = e^T
            sol = F.solve(F.rowbasis(C.T) if False else C.T, target)
            # C.T rows are U-coords?  use generic least: solve sum_i x_i C[:,i] = e
            X[:, e] = sol
        assert (F.matmul(C, X) == np.eye(k, dtype=np.int32)).all()
        return X

    def kappa(self, D):
        """dim(V1 ∩ A⊗D)."""
        F, m = self.F, self.m
        AD = np.array([np.kron(np.eye(3, dtype=np.int32)[i], d) for i in range(3) for d in D], dtype=np.int32)
        AD = F.MUL[1, AD]
        return len(F.intersect(self.V1, AD))

    def AU(self, Ub, width):
        F = self.F
        return np.array([np.kron(np.eye(3, dtype=np.int32)[i], u) for i in range(3) for u in Ub], dtype=np.int32)

    def dG(self, Gb):
        return dG_direct(self.F, self.B, Gb, self.m)

    def KG(self, Gb):
        F, m = self.F, self.m
        AG = self.AU(np.asarray(Gb), m)
        return len(F.intersect(self.V1, AG))

    def lift_solutions(self, D, UH):
        """All G = D + sigma(U_H) (sigma = sigma0 + gamma, gamma: U_H -> G0)
        such that the whole of Y_U lifts into V1 + A⊗D.
        Returns (dim Y_U, affine solution: particular, homogeneous basis, unknown layout)."""
        F, m = self.F, self.m
        k = self.k
        t = len(UH)
        AUH = self.AU(UH, k)                              # basis of A⊗U_H in A⊗(A⊗B_H)
        YU = F.intersect(self.Y, AUH)
        if len(YU) == 0:
            return 0, None
        # express each y in YU as sum_l a^(l) ⊗ u_l  (coefficients wrt AUH basis order (i,l))
        coeffs = [F.solve(AUH, y) for y in YU]           # length 3t, index i*t + l
        # annihilator of V1 + A⊗D
        if len(D):
            AD = self.AU(D, m)
            W = F.rowbasis(np.concatenate([self.V1, AD]))
        else:
            W = self.V1
        Ann = F.annihilator(W)                           # rows: functionals on A⊗U
        g0 = self.G0
        ng = len(g0)
        nunk = t * ng
        rows = []; rhs = []
        lifts0 = [self.sigma0 @ np.zeros(k, dtype=np.int32)]  # placeholder
        sig = [F.matmul(self.sigma0, u[:, None])[:, 0] for u in UH]   # sigma0(u_l) in U
        for c in coeffs:
            # constant part: sum_{i,l} c[i*t+l] e_i ⊗ sigma0(u_l)
            const = np.zeros(3 * m, dtype=np.int32)
            lin = np.zeros((nunk, 3 * m), dtype=np.int32)
            for i in range(3):
                for l in range(t):
                    cc = c[i * t + l]
                    if not cc: continue
                    e = np.zeros(3, dtype=np.int32); e[i] = cc
                    const = F.ADD[const, np.kron(e, sig[l]) % F.q if F.k == 1 else F.MUL[np.repeat(e, m), np.tile(sig[l], 3)]]
                    for cg in range(ng):
                        lin[l * ng + cg] = F.ADD[lin[l * ng + cg], F.MUL[np.repeat(e, m), np.tile(g0[cg], 3)]]
            # Ann (const + sum gamma lin) = 0
            Ac = F.matmul(Ann, const[:, None])[:, 0]
            Al = F.matmul(Ann, lin.T)                    # rows: equations, cols: unknowns
            for e_ in range(len(Ann)):
                rows.append(Al[e_]); rhs.append(F.NEG[Ac[e_]])
        Mx = np.array(rows, dtype=np.int32); rv = np.array(rhs, dtype=np.int32)
        # solve Mx gamma = rv
        Aug = np.concatenate([Mx, rv[:, None]], axis=1)
        N = F.nullspace(Aug)
        part = None
        for v in N:
            if v[-1]:
                part = F.MUL[F.INV[F.NEG[v[-1]]], v[:-1]]   # v[:-1] + v[-1]*(-1) ... normalise
                # we need Mx x = rv: from [Mx | rv] (x, -1) = 0
                part = F.MUL[F.INV[F.NEG[v[-1]]], v[:-1]]
                break
        if part is None:
            return len(YU), None
        hom = F.nullspace(Mx) if len(Mx) else np.eye(nunk, dtype=np.int32)
        assert (F.matmul(Mx, part[:, None])[:, 0] == rv).all()
        return len(YU), (part, hom, ng)

    def G_from_gamma(self, D, UH, gamma, ng):
        F = self.F
        rows = [d for d in D]
        for l, u in enumerate(UH):
            v = F.matmul(self.sigma0, u[:, None])[:, 0]
            for c in range(ng):
                if gamma[l * ng + c]:
                    v = F.ADD[v, F.MUL[gamma[l * ng + c], self.G0[c]]]
            rows.append(v)
        return np.array(rows, dtype=np.int32)


def pure_UH(F, n, t):
    """All U_H = A_t ⊗ b, A_t ⊆ A (dim t), b ∈ P(B_H); vectors in A⊗B_H with
    index nu*3 + i (as chi rows)."""
    out = []
    for At in subspaces(F, 3, t):
        for b in F.proj_points(n):
            out.append(np.array([F.MUL[b[:, None], a[None, :]].reshape(-1) for a in At], dtype=np.int32))
    return out


def run(path, s, j, log=print):
    S = load(path)
    F = S['F']
    C = Ctx(S, s)
    m = S['m']; r = S['r']
    need = 2 * j
    o = C.info
    log('%s %s m=%d r=%d frame s=%s: g=%d n=%d k=%d L=%d dimG0=%d ; target d_G >= %d (j=%d) for %d at m=%d' %
        (path.split('/')[-1], F.name, m, r, s, o['g'], o['n'], o['k'], o['L'], len(C.G0), need, j, r - 3 * j - need, m - j))
    # Y inside SymInv^2(A)⊗B_H ?
    n = C.n
    Ysym = True
    for y in C.Y:
        T = y.reshape(3, n, 3)        # [i'][nu][i]
        if not (T == T.transpose(2, 1, 0)).all(): Ysym = False
    log('  Y = (id⊗chi)(V1) symmetric in the two A-factors: %s ; dim Y = L = %d (dim SymInv^2(A)⊗B_H = %d)' % (Ysym, len(C.Y), 6 * n))
    g0 = len(C.G0)
    results = []
    best = 0
    for t in range(0, j + 1):
        dD = j - t
        if dD > g0: continue
        t0 = time.time()
        maxY = t * (t + 1) // 2
        Ds = [F.matmul(Dc, C.G0) for Dc in subspaces(F, g0, dD)] if dD > 0 else [np.zeros((0, m), dtype=np.int32)]
        kap = {}
        cand_D = []
        for Dc in Ds:
            kv = C.kappa(Dc) if dD > 0 else 0
            kap[kv] = kap.get(kv, 0) + 1
            if kv + maxY >= need:
                cand_D.append((Dc, kv))
        log('  t=%d: %d subspaces D of G0 (dim %d); kappa(D) histogram %s; D with kappa(D)+%d >= %d: %d' %
            (t, len(Ds), dD, dict(sorted(kap.items())), maxY, need, len(cand_D)))
        if t == 0:
            hist = {}
            for Dc, kv in cand_D:
                d = C.dG(Dc); hist[d] = hist.get(d, 0) + 1
                best = max(best, d)
                if d >= need: results.append(('t0', Dc, d))
            log('    t=0 exact d_G over candidates: %s' % dict(sorted(hist.items())))
            # also exact d_G for all G in G0 (cheap) as information
            continue
        nsol_total = 0; nfam = 0
        for Dc, kv in cand_D:
            req = need - kv
            if req <= 0:
                log('    D with kappa(D)=%d needs no lift: all G ⊃ D with t=%d qualify -> handled separately' % (kv, t))
                results.append(('free-D', Dc, kv)); continue
            # need dim{y in Y_U lifting} >= req with dim Y_U <= maxY: requires pure U_H when req == maxY
            UHs = pure_UH(F, n, t) if req == maxY else None
            if UHs is None:
                raise RuntimeError('non-pure case needed (req=%d < %d); not implemented' % (req, maxY))
            for UH in UHs:
                dimYU, sol = C.lift_solutions(Dc, UH)
                assert dimYU <= maxY
                if dimYU < req or sol is None: continue
                part, hom, ng = sol
                nfam += 1
                nsols = F.q ** len(hom)
                nsol_total += nsols
                if nsols > 200000:
                    log('    family with %d solutions (hom dim %d) -- evaluating a sample' % (nsols, len(hom)))
                    it = (F.ADD[part, F.lincomb(np.random.default_rng(i).integers(0, F.q, len(hom)), hom)] for i in range(2000))
                else:
                    def gen():
                        for cvec in itertools.product(range(F.q), repeat=len(hom)):
                            yield F.ADD[part, F.lincomb(np.array(cvec, dtype=np.int32), hom)] if len(hom) else part
                    it = gen()
                for gamma in it:
                    Gb = C.G_from_gamma(Dc, UH, gamma, ng)
                    if F.rank(Gb) < j: continue
                    KG = C.KG(Gb)
                    d = C.dG(Gb)
                    best = max(best, d)
                    assert KG >= need, (KG, need)
                    if d >= need: results.append(('t%d' % t, Gb, d))
                    results.append(('cand', t, KG, d))
        log('    t=%d: families (D, pure U_H) with full lift: %d, candidate G: %d  (%.1fs)' % (t, nfam, nsol_total, time.time() - t0))
    cands = [x for x in results if x[0] == 'cand']
    hist = {}
    for _, t, KG, d in cands:
        hist[(t, KG, d)] = hist.get((t, KG, d), 0) + 1
    log('  candidate statistics (t, dim K_G, d_G): %s' % dict(sorted(hist.items())))
    hits = [x for x in results if x[0] not in ('cand', 'free-D')]
    free = [x for x in results if x[0] == 'free-D']
    log('  RESULT: subspaces with d_G >= %d: %d ; D needing separate treatment: %d' % (need, len(hits), len(free)))
    return C, hits, free


if __name__ == '__main__':
    path = sys.argv[1]; s = int(sys.argv[2]); j = int(sys.argv[3])
    run(path, s, j)
