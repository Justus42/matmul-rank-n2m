"""Numerical search for curve schemes  sum_c W_ic o x^c_jk o V_ck' = delta_ij delta_kk'
in the Weyl algebra (normal order t^a d^b).

Unknowns (real):
  W[i,c,a,b]  coefficient of t^a d^b in W_ic   (a<=h, b<=omega)
  X[c,j,k,e]  coefficient of t^e in x^c_jk     (e<=g)
  V[c,k,a,b]  coefficient of t^a d^b in V_ck   (a<=h, b<=omega)
Method: Levenberg-Marquardt (scipy least_squares, method='lm') with analytic Jacobian,
many random starts. Optional ridge term lam*|theta|^2 to detect escape to infinity.
"""
import argparse, json, sys, time
import numpy as np
from scipy.optimize import least_squares
from weyl import gamma


class Problem:
    def __init__(self, n, p, N, omega, g, h, xmask=None, X0=None):
        self.n, self.p, self.N, self.omega, self.g, self.h = n, p, N, omega, g, h
        self.G = gamma(omega, g, h)
        self.sW = (n, N, h + 1, omega + 1)
        self.sX = (N, n, p, g + 1)
        self.sV = (N, p, h + 1, omega + 1)
        self.nW, self.nX, self.nV = (int(np.prod(s)) for s in (self.sW, self.sX, self.sV))
        self.nvar = self.nW + self.nX + self.nV
        self.oshape = (2 * h + g + 1, 2 * omega + 1)
        T = np.zeros((n, n, p, p) + self.oshape)
        for i in range(n):
            for k in range(p):
                T[i, i, k, k, 0, 0] = 1.0
        self.target = T
        self.neq = T.size
        # xmask: boolean array of shape sX, True = free; False = forced to zero
        self.xmask = np.ones(self.sX, bool) if xmask is None else xmask
        self.X0 = np.zeros(self.sX) if X0 is None else X0  # fixed part of x

    def split(self, th):
        W = th[: self.nW].reshape(self.sW)
        X = th[self.nW: self.nW + self.nX].reshape(self.sX) * self.xmask + self.X0
        V = th[self.nW + self.nX:].reshape(self.sV)
        return W, X, V

    def residual(self, th):
        W, X, V = self.split(th)
        R = np.einsum('icab,cjke,cqfd,abefdxy->ijkqxy', W, X, V, self.G, optimize=True)
        return (R - self.target).ravel()

    def jac(self, th):
        W, X, V = self.split(th)
        n, p = self.n, self.p
        G = self.G
        J = np.zeros(self.target.shape + (self.nvar,))
        # W block
        TW = np.einsum('cjke,cqfd,abefdxy->cabjkqxy', X, V, G, optimize=True)
        JW = J[..., : self.nW].reshape(self.target.shape + self.sW)
        for i in range(n):
            JW[i, :, :, :, :, :, i] = np.moveaxis(TW, (0, 1, 2), (5, 6, 7))
        # X block
        TX = np.einsum('icab,cqfd,abefdxy->iqxyce', W, V, G, optimize=True)
        JX = J[..., self.nW: self.nW + self.nX].reshape(self.target.shape + self.sX)
        for j in range(n):
            for k in range(p):
                JX[:, j, k, :, :, :, :, j, k, :] = TX * self.xmask[:, j, k, :]
        # V block
        TV = np.einsum('icab,cjke,abefdxy->ijkxycfd', W, X, G, optimize=True)
        JV = J[..., self.nW + self.nX:].reshape(self.target.shape + self.sV)
        for q in range(p):
            JV[:, :, :, q, :, :, :, q] = TV
        return J.reshape(self.neq, self.nvar)


def run(prob, starts, seed, lam=0.0, scale=1.0, maxfev=4000, verbose=False):
    rng = np.random.default_rng(seed)
    best = None
    stats = []
    for s in range(starts):
        th0 = rng.normal(scale=scale, size=prob.nvar)
        if lam > 0:
            f = lambda th: np.concatenate([prob.residual(th), np.sqrt(lam) * th])
            jf = lambda th: np.vstack([prob.jac(th), np.sqrt(lam) * np.eye(prob.nvar)])
        else:
            pad = max(0, prob.nvar - prob.neq)  # 'lm' needs #residuals >= #variables
            f = lambda th: np.concatenate([prob.residual(th), np.zeros(pad)])
            jf = lambda th: np.vstack([prob.jac(th), np.zeros((pad, prob.nvar))])
        r = least_squares(f, th0, jac=jf, method='lm', max_nfev=maxfev, xtol=1e-15, ftol=1e-15, gtol=1e-15)
        res = np.linalg.norm(prob.residual(r.x))
        nrm = np.max(np.abs(r.x))
        stats.append((res, nrm))
        if verbose:
            print(f"start {s}: |res|={res:.3e} max|theta|={nrm:.3e} nfev={r.nfev}", flush=True)
        if best is None or res < best[0]:
            best = (res, nrm, r.x)
    return best, stats


if __name__ == '__main__':
    ap = argparse.ArgumentParser()
    ap.add_argument('--n', type=int, default=3); ap.add_argument('--p', type=int, default=2)
    ap.add_argument('--N', type=int, default=5)
    ap.add_argument('--omega', type=int, default=1); ap.add_argument('--g', type=int, default=1)
    ap.add_argument('--h', type=int, default=0)
    ap.add_argument('--starts', type=int, default=20); ap.add_argument('--seed', type=int, default=1)
    ap.add_argument('--lam', type=float, default=0.0)
    ap.add_argument('--maxfev', type=int, default=4000)
    ap.add_argument('--noconst', action='store_true', help='force x^c_jk(0)=0 (control)')
    ap.add_argument('--save', default=None)
    ap.add_argument('-v', action='store_true')
    a = ap.parse_args()
    xm = None
    if a.noconst:
        xm = np.ones((a.N, a.n, a.p, a.g + 1), bool); xm[..., 0] = False
    P = Problem(a.n, a.p, a.N, a.omega, a.g, a.h, xm)
    t0 = time.time()
    best, stats = run(P, a.starts, a.seed, a.lam, maxfev=a.maxfev, verbose=a.v)
    res = np.array([s[0] for s in stats]); nrm = np.array([s[1] for s in stats])
    out = dict(n=a.n, p=a.p, N=a.N, omega=a.omega, g=a.g, h=a.h, lam=a.lam, noconst=a.noconst,
               unknowns=P.nvar, equations=P.neq, starts=a.starts, seed=a.seed,
               best_res=float(best[0]), best_maxabs=float(best[1]),
               median_res=float(np.median(res)), min_res=float(res.min()),
               n_below_1e8=int((res < 1e-8).sum()), seconds=round(time.time() - t0, 1))
    if best[0] < 1e-8:
        J = P.jac(best[2]); sv = np.linalg.svd(J, compute_uv=False)
        out['jac_rank'] = int((sv > 1e-8 * sv[0]).sum())
    print(json.dumps(out))
    if a.save:
        np.save(a.save, best[2])
