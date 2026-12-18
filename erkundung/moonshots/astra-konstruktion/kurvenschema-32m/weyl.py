"""Weyl algebra K<t,d>/(dt - td - 1) in normal order t^a d^b.

An operator is a dict {(a, b): coeff}. Exact arithmetic with Python ints / Fractions.
"""
from math import comb, perm
import numpy as np


def mono_compose(a1, b1, a2, b2):
    """(t^a1 d^b1)(t^a2 d^b2) = sum_k C(b1,k) a2!/(a2-k)! t^(a1+a2-k) d^(b1+b2-k)."""
    out = {}
    for k in range(min(b1, a2) + 1):
        out[(a1 + a2 - k, b1 + b2 - k)] = comb(b1, k) * perm(a2, k)
    return out


def compose(P, Q):
    out = {}
    for (a1, b1), c1 in P.items():
        for (a2, b2), c2 in Q.items():
            for m, c in mono_compose(a1, b1, a2, b2).items():
                out[m] = out.get(m, 0) + c1 * c2 * c
    return {m: c for m, c in out.items() if c != 0}


def add(P, Q, s=1):
    out = dict(P)
    for m, c in Q.items():
        out[m] = out.get(m, 0) + s * c
    return {m: c for m, c in out.items() if c != 0}


def apply(P, f):
    """Apply operator P to polynomial f (list of coefficients, f[k] = coeff of t^k)."""
    deg = len(f) - 1
    res = {}
    for (a, b), c in P.items():
        for k, fk in enumerate(f):
            if fk == 0 or k < b:
                continue
            res[k - b + a] = res.get(k - b + a, 0) + c * fk * perm(k, b)
    n = max(res) + 1 if res else 1
    return [res.get(i, 0) for i in range(n)]


def gamma(omega, g, h):
    """Structure constants G[aW,bW,e,aV,bV,x,y]: coefficient of t^x d^y in
    (t^aW d^bW) t^e (t^aV d^bV)."""
    G = np.zeros((h + 1, omega + 1, g + 1, h + 1, omega + 1, 2 * h + g + 1, 2 * omega + 1))
    for aW in range(h + 1):
        for bW in range(omega + 1):
            for e in range(g + 1):
                left = mono_compose(aW, bW, e, 0)
                for aV in range(h + 1):
                    for bV in range(omega + 1):
                        prod = compose(left, {(aV, bV): 1})
                        for (x, y), c in prod.items():
                            G[aW, bW, e, aV, bV, x, y] += c
    return G


if __name__ == "__main__":
    # control: product rule d t - t d = 1
    d, t = {(0, 1): 1}, {(1, 0): 1}
    print("d o t - t o d =", add(compose(d, t), compose(t, d), -1))
    # (d^2) t^2 = t^2 d^2 + 4 t d + 2
    print("d^2 o t^2 =", compose({(0, 2): 1}, {(2, 0): 1}))
    # apply check: d (t^3) = 3t^2
    print("d(t^3) =", apply(d, [0, 0, 0, 1]))
