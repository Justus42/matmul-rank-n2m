"""Classes of (M, E, c) for V_H inside V_sat (report section 2.4).

E = ker(nu) in A (nu in A*, transforms like the columns u, w), c = (c(tau_1), c(tau_2))
the residual of the lift: sum_i a_i^T F_i = c(tau) phi.  Basis shifts
F_i -> F_i + b_i phi with b in E^5 change c by tau(b); im(E) = {tau(b)}.
c is taken modulo im(E).  Classes under the stabiliser of M in GL3 x GL2.
Usage: ec.py [-fault=noshift]  (noshift: c not reduced modulo im(E))
"""
import os
import runpy
import sys

N = runpy.run_path(os.path.join(os.path.dirname(os.path.abspath(__file__)), "normal.py"), run_name="lib")
FAULT = next((a[7:] for a in sys.argv[1:] if a.startswith("-fault=")), "")
basis, rref, dot, act, ap3 = N["basis"], N["rref"], N["dot"], N["act"], N["ap3"]


def actc(h, c):
    a, b, cc, d = h
    c1, c2 = c & 1, c >> 1
    return ((a & c1) ^ (b & c2)) | (((cc & c1) ^ (d & c2)) << 1)


def image(M, nu):
    E = [e for e in range(1, 8) if not dot(e, nu)]
    return basis([dot(m & 7, e) | (dot(m >> 3, e) << 1) for m in M for e in E])


def cred(c, im):
    if FAULT == "noshift":
        return c
    for k in sorted(im, reverse=True):
        if c >> k & 1:
            c ^= im[k]
    return c


for name, M in (("I", (1, 2, 32)), ("II", (1, 2, 4, 8))):
    M = rref(M)
    stab = [(g, h) for g in N["GL3"] for h in N["GL2"] if rref([act(g, h, m) for m in M]) == M]
    orbs = {}
    for nu in range(1, 8):
        for c in range(4):
            if cred(c, image(M, nu)) != c:
                continue
            key = min((ap3(g, nu), cred(actc(h, c), image(M, ap3(g, nu)))) for g, h in stab)
            orbs.setdefault(key, []).append((nu, c))
    print("type", name, "M", list(M), "stabiliser", len(stab), "classes", len(orbs))
    for (nu, c), members in sorted(orbs.items()):
        E = [e for e in range(1, 8) if not dot(e, nu)]
        print("  nu=%d E=%s c=%d dim im(E)=%d members=%s" % (nu, E, c, len(image(M, nu)), members))
