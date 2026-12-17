"""Frame-free computation of the quantities of Sol §2/§3 and restprofile §0
that are determined by the data, for a choice s of the middle frame
(a' = a + s b, q' = q - s p; s = None means swapping the two middle indices).

Definitions used (normalisation-free form, equivalent to the normalised
frame a = (1,a1,a2) whenever mu(a_t) != 0 for a direction mu, see report §1):
  V1    = span{a_t (x) q_t}                       (first block of B)
  S     = JP1, dim S = dim V1 (same evaluation matrix)
  H     = {h in F^r : exists Phi: A* -> U*,  Phi q_t = h_t a_t  for all t}
          (Phi as 3 x m matrix;  this is h in J with a_i h in J)
  W     = {h : exists Psi (3x3xm), Psi q_t = h_t a_t (x) a_t}
  I     = {h : exists Xi (3x3x3xm), Xi q_t = h_t a_t^{(x)3}}
  chi   : U -> A (x) H*,  u -> (Phi_nu u)_nu ;  k = rank chi = dim HP1
  G0    = ker chi
  Y     = (id (x) chi)(V1) in A(x)A(x)H*;  L = dim Y = dim HP2
"""
import numpy as np
from scheme import frame, wvec, nu, diag_basis


def prolong_space(F, a, q, deg):
    """Basis of {Phi in (A^{(x)deg}) (x) U* : Phi q_t = c_t a_t^{(x)deg}} as
    list of arrays of shape (3**deg, m), together with the h-vectors c."""
    r, m = q.shape
    N = 3 ** deg
    # a_t^{(x)deg}
    def tpow(v):
        out = np.array([1], dtype=np.int32)
        for _ in range(deg):
            out = F.MUL[out[:, None], v[None, :]].reshape(-1)
        return out
    # unknowns: Phi (N*m entries) and c (r entries)
    nun = N * m + r
    eqs = []
    for t in range(r):
        at = tpow(a[t])
        for i in range(N):
            row = np.zeros(nun, dtype=np.int32)
            row[i * m:(i + 1) * m] = q[t]
            row[N * m + t] = F.NEG[at[i]]
            eqs.append(row)
    Sol = F.nullspace(np.array(eqs, dtype=np.int32))
    Phis = [s[:N * m].reshape(N, m) for s in Sol]
    hs = [s[N * m:] for s in Sol]
    return Phis, hs


def structure(S, s):
    F, m, r = S['F'], S['m'], S['r']
    n3 = 3 * m
    a, b, p, q = frame(S, s)
    R = np.array([wvec(F, a[t], b[t], p[t], q[t]) for t in range(r)], dtype=np.int32)
    Mb = F.rowbasis(R)
    B = F.rowbasis(nu(F, Mb, n3))
    V1rows = np.array([F.MUL[a[t][:, None], q[t][None, :]].reshape(-1) for t in range(r)], dtype=np.int32)
    V1 = F.rowbasis(V1rows)
    out = dict(s=s, dimM=len(Mb), dimB=len(B), dimV1=len(V1), g=len(B) - len(V1))
    Phis, hs = prolong_space(F, a, q, 1)
    out['zero_a'] = int(sum(1 for t in range(r) if not a[t].any()))
    # only Phi matters (h_t is free where a_t = 0; such frames are not admissible)
    Pb = F.rowbasis(np.array([P.reshape(-1) for P in Phis], dtype=np.int32)) if Phis else []
    Phis = [x.reshape(3, m) for x in Pb]
    n = len(Phis)
    out['n'] = n
    if n:
        chi = np.concatenate(Phis, axis=0)          # (3n) x m, rows (nu,i)
        k = F.rank(chi)
        G0 = F.nullspace(chi)
        # Y = (id x chi)(V1): for z (3 x m) -> z chi^T (3 x 3n)
        Y = np.array([F.matmul(z.reshape(3, m), chi.T).reshape(-1) for z in V1], dtype=np.int32)
        L = F.rank(Y)
        # HP1 = span of rows of all Phi (in U*) ; dim = k
        # also d=0 test: HP1 = H + a1 H + a2 H with dim 3n  <=> k == 3n
    else:
        chi = np.zeros((0, m), dtype=np.int32); k = 0; G0 = np.eye(m, dtype=np.int32); L = 0
    out.update(k=k, L=L, dimG0=len(G0))
    Psis, hW = prolong_space(F, a, q, 2)
    out['s_W'] = F.rank(np.array([P.reshape(-1) for P in Psis], dtype=np.int32)) if Psis else 0
    Xis, hI = prolong_space(F, a, q, 3)
    out['dimI'] = F.rank(np.array([P.reshape(-1) for P in Xis], dtype=np.int32)) if Xis else 0
    out['rhoJ'] = 3 * m - out['dimV1']
    out['v'] = n - out['s_W']
    out['hstar'] = out['rhoJ'] - 3 * n + out['s_W']
    out['x'] = 5 * r - 24 * m
    obj = dict(a=a, b=b, p=p, q=q, B=B, V1=V1, Phis=Phis, hs=hs, chi=chi, G0=G0)
    return out, obj
