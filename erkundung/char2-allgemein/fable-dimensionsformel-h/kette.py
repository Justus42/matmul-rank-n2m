# Außerhalb der Stufen, ungeprüft, kein Status.
"""Chain J = J_0 > H = J_1 > W = J_2 > I = J_3 > ... of a subspace J of F^r
with respect to two coordinatewise multipliers a1, a2, and the quantities of
the report fable-dimensionsformel-h.md:

  J_{k+1} = {h in J_k : a1 h, a2 h in J_k},   hf(k) = dim J_{k-1} - dim J_k  (k >= 1),
  hf(0) = r - dim J,
  g_H   = dim J / (H + a1 H + a2 H),
  rho_H = dim {(h0,h1,h2) in H^3 : h0 + a1 h1 + a2 h2 = 0} = 3n - dim HP1,
  h2s   = rho_H - (3s - w)                      (Koszul defect of the H level),
  D_k(l) = dim (J_{k-1} ∩ l^{-1} J_{k-1}) / J_k   for a direction l = l1 a1 + l2 a2.

Checked statements (all field-free, no Brent equations needed):
  ID   : s - w = 2v - v0 + g_H - h2s             (v0 = m - n, v = n - s)
  MAC  : hf(k+1) <= hf(k) + floor(hf(k)/(k+1))   (Macaulay growth, two variables)
  DIR  : hf(k+1) - hf(k) <= D_{k+1}(l) <= D_k(l)

Field arithmetic: class GF from ../opus-kubik-fq/gf.py (same repository).
"""
import os, sys
import numpy as np
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'opus-kubik-fq'))
from gf import GF  # noqa: E402


class Chain:
    def __init__(self, F, a1, a2, J, depth=6):
        self.F, self.a1, self.a2 = F, np.asarray(a1), np.asarray(a2)
        self.r = len(a1)
        self.J = [F.span(J) if len(J) else self._zero()]
        while len(self.J) <= depth:
            self.J.append(self.stable(self.J[-1], self.J[-1], [self.a1, self.a2]))

    def _zero(self):
        return np.zeros((0, self.r), dtype=np.int64)

    def mult(self, vec, B):
        B = np.asarray(B, dtype=np.int64)
        return self.F.mul(np.asarray(vec)[None, :], B) if len(B) else self._zero()

    def span(self, *Bs):
        Bs = [B for B in Bs if len(B)]
        return self.F.span(*Bs) if Bs else self._zero()

    def stable(self, X, T, vecs):
        """{h in X : vec*h in T for all vec in vecs} as a row basis."""
        F = self.F
        if len(X) == 0: return self._zero()
        if len(T) == 0:
            ann = np.eye(self.r, dtype=np.int64)
        else:
            ann = F.nullspace(T, self.r)
        if len(ann) == 0: return X
        cond = [F.matmul(self.mult(v, X), ann.T) for v in vecs]
        coef = F.nullspace(np.hstack(cond).T, len(X))
        return F.span(F.matmul(coef, X)) if len(coef) else self._zero()

    def dims(self):
        return [len(X) for X in self.J]

    def hf(self):
        d = self.dims()
        return [self.r - d[0]] + [d[k - 1] - d[k] for k in range(1, len(d))]

    def P1(self, X):
        return self.span(X, self.mult(self.a1, X), self.mult(self.a2, X))

    def level(self, k):
        """g, rho, Koszul defect of level k (k = 1 is the H level):
        g_k = dim J_{k-1} / J_k P1, rho_k = 3 dim J_k - dim J_k P1,
        hstar_k = rho_k - (3 dim J_{k+1} - dim J_{k+2})."""
        d = self.dims()
        XP = len(self.P1(self.J[k]))
        g = d[k - 1] - XP
        rho = 3 * d[k] - XP
        return g, rho, rho - (3 * d[k + 1] - d[k + 2])

    def D(self, k, l):
        """D_k(l) = dim (J_{k-1} ∩ l^{-1} J_{k-1}) / J_k,  k >= 1."""
        F = self.F
        lv = F.add(F.mul(l[0], self.a1), F.mul(l[1], self.a2))
        X = self.stable(self.J[k - 1], self.J[k - 1], [lv])
        return len(X) - len(self.J[k])


def macaulay_ok(hf):
    """hf(k+1) <= hf(k) + floor(hf(k)/(k+1)) for k >= 0."""
    return all(hf[k + 1] <= hf[k] + hf[k] // (k + 1) for k in range(len(hf) - 1))


def report(ch, rng, ndir=2):
    """Dictionary with dimensions and the three checks."""
    F = ch.F
    d = ch.dims(); hf = ch.hf()
    m, n, s, w = d[0], d[1], d[2], d[3]
    v0, v = m - n, n - s
    gH, rhoH, h2s = ch.level(1)
    out = dict(r=ch.r, kette=d, hf=hf, v0=v0, v=v, s_minus_w=s - w, g_H=gH, rho_H=rhoH, h2s=h2s)
    out['ID'] = (s - w == 2 * v - v0 + gH - h2s) and h2s >= 0 and gH >= 0
    out['MAC'] = macaulay_ok(hf)
    out['MAC_scharf_bei'] = [k for k in range(1, len(hf) - 1) if hf[k] > 0 and hf[k + 1] == hf[k] + hf[k] // (k + 1)]
    dirs = []; ok = True
    for _ in range(ndir):
        l = (rng.randrange(1, F.N), rng.randrange(1, F.N))
        Dk = [ch.D(k, l) for k in range(1, len(d))]
        dirs.append(Dk)
        for k in range(1, len(d) - 1):
            # hf(k+1) - hf(k) <= D_{k+1} <= D_k ; D list is indexed from k = 1
            ok &= (hf[k + 1] - hf[k] <= Dk[k]) and (Dk[k] <= Dk[k - 1])
    out['D_k'] = dirs; out['DIR'] = ok
    return out
