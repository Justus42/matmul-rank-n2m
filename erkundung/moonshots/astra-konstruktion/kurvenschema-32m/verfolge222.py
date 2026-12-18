"""Continue the best (2,2,2) start (seed 17, start 5 of suche.py) in chunks; report residual and size."""
import json, numpy as np
from scipy.optimize import least_squares
from suche import Problem
P = Problem(3, 2, 5, 2, 2, 2)
rng = np.random.default_rng(17)
for s in range(6):
    th = rng.normal(scale=1.0, size=P.nvar)   # same draws as suche.py --seed 17
f, jf = P.residual, P.jac
traj = []
for ch in range(8):
    r = least_squares(f, th, jac=jf, method='lm', max_nfev=1500 if ch == 0 else 1000, xtol=1e-15, ftol=1e-15, gtol=1e-15)
    th = r.x
    traj.append((float(np.linalg.norm(P.residual(th))), float(np.abs(th).max())))
    print(json.dumps(dict(traj=[(f"{a:.2e}", f"{b:.1f}") for a, b in traj])), flush=True)
np.save('ergebnisse/best-222.npy', th)
