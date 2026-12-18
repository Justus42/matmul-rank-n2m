"""Start a larger ansatz (omega,g,h) from an embedded near-solution of (1,1,1) plus small noise
in all coordinates; follow LM in chunks and report residual and parameter size."""
import sys, json, numpy as np
from scipy.optimize import least_squares
from suche import Problem
omega, g, h, seed, chunks = (int(a) for a in sys.argv[1:6]); noise = float(sys.argv[6])
src = Problem(3, 2, 5, 1, 1, 1); Ws, Xs, Vs = src.split(np.load('ergebnisse/best-111.npy'))
P = Problem(3, 2, 5, omega, g, h)
rng = np.random.default_rng(seed)
W = rng.normal(scale=noise, size=P.sW); X = rng.normal(scale=noise, size=P.sX); V = rng.normal(scale=noise, size=P.sV)
W[:, :, :2, :2] += Ws; X[..., :2] += Xs; V[:, :, :2, :2] += Vs
th = np.concatenate([W.ravel(), X.ravel(), V.ravel()])
pad = max(0, P.nvar - P.neq)
f = lambda th: np.concatenate([P.residual(th), np.zeros(pad)])
jf = lambda th: np.vstack([P.jac(th), np.zeros((pad, P.nvar))])
traj = [(float(np.linalg.norm(P.residual(th))), float(np.abs(th).max()))]
for ch in range(chunks):
    r = least_squares(f, th, jac=jf, method='lm', max_nfev=1000, xtol=1e-15, ftol=1e-15, gtol=1e-15)
    th = r.x
    traj.append((float(np.linalg.norm(P.residual(th))), float(np.abs(th).max())))
    print(json.dumps(dict(omega=omega, g=g, h=h, seed=seed, noise=noise,
                          traj=[(f"{a:.2e}", f"{b:.1f}") for a, b in traj])), flush=True)
