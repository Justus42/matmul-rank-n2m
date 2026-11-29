#!/usr/bin/env python3
"""S7-08, computation 2: the local linear system of K-37 (G-21), solved exactly.

K-37 evaluates, for a fixed z in Omega and a vector v with v*P_2 inside J, the
three groups of equations (P_i), (Q_i) (i = 1, 2) and (Q_0) at j = v*G for every
G in P_2.  Writing
    W := v(z),   t(g) := eta(tau(g*omega)),   n(g) := eta(nu(g*omega))
(t, n linear functionals on polynomials; only degree <= 3 occurs), these read
    (P_i)  c_i * W * G(z) - t((a_i - z_i) G)                      = 0
    (Q_i)  c_i * (beta*W*G(z) - t(G)) + n((a_i - z_i) G)          = 0
    (Q_0)  beta^2 * W * G(z) - beta * t(G) + n(G)                 = 0
with c_i = c_i(z), beta = b_0(z), z = xi(z).  Nothing here depends on m, r, on
the dimension of V0 = f0(S-hat) or on the size of the fibre of z: these are the
only facts K-37 uses about v (see the report, section 4.6).

The program builds this linear system over Q with random rational data and
decides by exact Gaussian elimination whether every solution has W = 0.
  * with (c_1, c_2) != (0, 0)  (G1):  expected "W forced to 0"
  * with (c_1, c_2) == (0, 0):         expected "W free" (sanity check)
  * with G only in P_1 (i.e. only v*P_1 inside J known): reported for comparison
No dependencies.  Usage: python3 k37_lokal.py [trials] [seed]
"""
import random
import sys
from fractions import Fraction as Fr


def monomials(d):
    return [(i, j) for s in range(d + 1) for i in range(s + 1) for j in [s - i]]


def poly_mul(p, q):
    out = {}
    for (a, b), x in p.items():
        for (c, d), y in q.items():
            out[(a + c, b + d)] = out.get((a + c, b + d), 0) + x * y
    return {k: v for k, v in out.items() if v != 0}


def poly_eval(p, z):
    return sum(c * z[0] ** a * z[1] ** b for (a, b), c in p.items())


def rank(rows):
    rows = [r[:] for r in rows]
    rk, ncol = 0, len(rows[0]) if rows else 0
    for col in range(ncol):
        piv = next((i for i in range(rk, len(rows)) if rows[i][col] != 0), None)
        if piv is None:
            continue
        rows[rk], rows[piv] = rows[piv], rows[rk]
        p = rows[rk][col]
        rows[rk] = [x / p for x in rows[rk]]
        for i in range(len(rows)):
            if i != rk and rows[i][col] != 0:
                f = rows[i][col]
                rows[i] = [x - f * y for x, y in zip(rows[i], rows[rk])]
        rk += 1
    return rk


def w_forced_zero(c, beta, z, Gdeg):
    mons = monomials(Gdeg + 1)               # arguments of t and n have degree <= Gdeg+1
    idx = {mn: i for i, mn in enumerate(mons)}
    nM = len(mons)
    ncol = 1 + 2 * nM                         # column 0: W; then t(mon), n(mon)

    def row():
        return [Fr(0)] * ncol

    def add_t(rw, poly, coef):
        for mn, x in poly.items():
            rw[1 + idx[mn]] += coef * x

    def add_n(rw, poly, coef):
        for mn, x in poly.items():
            rw[1 + nM + idx[mn]] += coef * x

    rows = []
    lin = [{(1, 0): Fr(1), (0, 0): -z[0]}, {(0, 1): Fr(1), (0, 0): -z[1]}]   # a_i - z_i
    for G in monomials(Gdeg):
        Gp = {G: Fr(1)}
        Gz = poly_eval(Gp, z)
        for i in range(2):
            r1 = row()                                   # (P_i)
            r1[0] += c[i] * Gz
            add_t(r1, poly_mul(lin[i], Gp), Fr(-1))
            rows.append(r1)
            r2 = row()                                   # (Q_i)
            r2[0] += c[i] * beta * Gz
            add_t(r2, Gp, -c[i])
            add_n(r2, poly_mul(lin[i], Gp), Fr(1))
            rows.append(r2)
        r3 = row()                                       # (Q_0)
        r3[0] += beta * beta * Gz
        add_t(r3, Gp, -beta)
        add_n(r3, Gp, Fr(1))
        rows.append(r3)
    eW = [Fr(1)] + [Fr(0)] * (ncol - 1)
    # W = 0 on all solutions  <=>  e_W lies in the row space
    return rank(rows + [eW]) == rank(rows)


def main():
    trials = int(sys.argv[1]) if len(sys.argv) > 1 else 50
    seed = int(sys.argv[2]) if len(sys.argv) > 2 else 20261129
    rnd = random.Random(seed)
    rq = lambda: Fr(rnd.randint(-50, 50), rnd.randint(1, 20))
    res = {"P2, c!=0": 0, "P2, c=0": 0, "P1, c!=0": 0}
    for _ in range(trials):
        z = (rq(), rq())
        beta = rq()
        c = (rq(), rq())
        while c == (0, 0):
            c = (rq(), rq())
        # also cover the cases c_1 = 0 or c_2 = 0 alone
        mode = rnd.randint(0, 2)
        if mode == 1:
            c = (Fr(0), c[1] or Fr(1))
        elif mode == 2:
            c = (c[0] or Fr(1), Fr(0))
        res["P2, c!=0"] += w_forced_zero(c, beta, z, 2)
        res["P2, c=0"] += w_forced_zero((Fr(0), Fr(0)), beta, z, 2)
        res["P1, c!=0"] += w_forced_zero(c, beta, z, 1)
    print(f"seed {seed}, {trials} random data sets (z, beta, c) over Q")
    for key, v in res.items():
        print(f"  G in {key.split(',')[0]}, {key.split(',')[1].strip()}: W forced to 0 in {v} of {trials}")


if __name__ == "__main__":
    main()
