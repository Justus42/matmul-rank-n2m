"""Follow LM runs for one parameter set in chunks; print residual and parameter size over time.
Distinguishes convergence to an exact solution (bounded norm) from escape to infinity (border)."""
import sys, json, numpy as np
from scipy.optimize import least_squares
from suche import Problem

omega, g, h, seed, starts, chunks = (int(a) for a in sys.argv[1:7])
save = sys.argv[7] if len(sys.argv) > 7 else None
P = Problem(3, 2, 5, omega, g, h)
pad = max(0, P.nvar - P.neq)
f = lambda th: np.concatenate([P.residual(th), np.zeros(pad)])
jf = lambda th: np.vstack([P.jac(th), np.zeros((pad, P.nvar))])
rng = np.random.default_rng(seed)
best = None
for s in range(starts):
    th = rng.normal(size=P.nvar)
    traj = []
    for ch in range(chunks):
        r = least_squares(f, th, jac=jf, method='lm', max_nfev=2000, xtol=1e-15, ftol=1e-15, gtol=1e-15)
        th = r.x
        traj.append((float(np.linalg.norm(P.residual(th))), float(np.abs(th).max())))
    print(json.dumps(dict(start=s, traj=[(f"{a:.2e}", f"{b:.1f}") for a, b in traj])), flush=True)
    if best is None or traj[-1][0] < best[0]:
        best = (traj[-1][0], th)
if save:
    np.save(save, best[1])
