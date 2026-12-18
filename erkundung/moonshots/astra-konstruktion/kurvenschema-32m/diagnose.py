"""Diagnostics at a near-solution: block norms, blade matrix M(t) singular values (K2),
residual, singular values of the Jacobian (rank of linearized system)."""
import sys, json, numpy as np
from suche import Problem
omega, g, h = (int(a) for a in sys.argv[1:4]); th = np.load(sys.argv[4])
P = Problem(3, 2, 5, omega, g, h)
W, X, V = P.split(th)
# balance blade scaling: W_c, x^c, V_c -> equalize norms (gauge), report afterwards
for c in range(5):
    nw, nx, nv = np.linalg.norm(W[:, c]), np.linalg.norm(X[c]), np.linalg.norm(V[c])
    s = (nw * nx * nv) ** (1 / 3)
    W[:, c] *= s / nw; X[c] *= s / nx; V[c] *= s / nv
th2 = np.concatenate([W.ravel(), X.ravel(), V.ravel()])
out = dict(res=float(np.linalg.norm(P.residual(th2))), maxabs_balanced=float(np.abs(th2).max()),
           blade_norms=[round(float(np.linalg.norm(X[c])), 2) for c in range(5)])
sv_M = []
for t in (0.3, 1.7, -2.2):
    M = np.array([[sum(X[c, j, k, e] * t ** e for e in range(g + 1)) for c in range(5)]
                  for j in range(3) for k in range(2)])
    s = np.linalg.svd(M, compute_uv=False); sv_M.append([float(f"{v / s[0]:.2e}") for v in s])
out['M_sv_rel'] = sv_M
J = P.jac(th2); s = np.linalg.svd(J, compute_uv=False)
out['jac_sv_smallest_rel'] = [float(f"{v / s[0]:.1e}") for v in s[-12:]]
out['jac_rank_1e-6'] = int((s > 1e-6 * s[0]).sum()); out['nvar'] = P.nvar
print(json.dumps(out))
