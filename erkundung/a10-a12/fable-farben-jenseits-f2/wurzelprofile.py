#!/usr/bin/env python3
"""Numerical spectral profiles of A10 (L = 18) by number of root classes.

Inputs (taken over from chatgpt-a10-ungerade.md (13), (14), (17), rederived in part in
fable-farben-jenseits-f2.md, section 3): for every root class beta with multiplicity m and
corank delta:  m = 3 delta + eps, eps >= 0, 2 delta + eps <= 9 (hence delta <= 4, m <= 13),
sum of delta = 20 - u, sum of m = 38, u in {8, 9}.
Over a field with q elements a decomposition with F_q-rational alpha has at most q + 1 classes.
The script counts the multisets of (delta, eps) by number of classes.  Number profiles only.
"""
def classes():
    out = []
    for d in range(0, 5):
        for e in range(0, 10):
            if 2 * d + e <= 9 and 3 * d + e >= 1:
                out.append((d, e))
    return out
CL = classes()
def profiles(u):
    sd, se = 20 - u, 3 * u - 22
    res = []
    def rec(i, d, e, cur):
        if d == 0 and e == 0:
            res.append(tuple(cur))
            return
        for j in range(i, len(CL)):
            dd, ee = CL[j]
            if dd <= d and ee <= e:
                cur.append(CL[j])
                rec(j, d - dd, e - ee, cur)
                cur.pop()
    rec(0, sd, se, [])
    return res
for u in (9, 8):
    pr = profiles(u)
    by = {}
    for x in pr:
        by.setdefault(len(x), []).append(x)
    print("u_Omega =", u, "profiles:", len(pr))
    for k in sorted(by):
        line = "  classes %2d: %4d" % (k, len(by[k]))
        if len(by[k]) <= 12:
            line += "  " + "; ".join(",".join("%d" % (3 * d + e) for d, e in sorted(x, reverse=True))
                                     + " (delta " + ",".join(str(d) for d, e in sorted(x, reverse=True)) + ")"
                                     for x in by[k])
        print(line)
    cum = 0
    for q in (2, 3, 4, 5, 7):
        print("  at most q+1 =", q + 1, "classes:", sum(len(by.get(k, [])) for k in range(1, q + 2)))
