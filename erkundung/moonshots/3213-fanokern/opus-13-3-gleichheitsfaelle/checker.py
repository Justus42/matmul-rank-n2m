# Außerhalb der Stufen, ungeprüft, kein Status.
"""Independent check of a configuration: build all products and test
tau(E) in their span by a direct rank computation (no class formula)."""


def ot(P, r, m):
    out = 0
    for i in range(3):
        if P >> i & 1:
            out ^= r << (i * m)
    return out


def prod(p, q, r0, r1, m):
    w = 3 * m
    return ot(p, r0, m) | ot(p, r1, m) << w | ot(q, r0, m) << (2 * w) | ot(q, r1, m) << (3 * w)


def tau(n, m):
    return n | n << (9 * m)


def rank(vecs):
    piv = {}
    for v in vecs:
        while v:
            hb = v.bit_length() - 1
            if hb in piv:
                v ^= piv[hb]
            else:
                piv[hb] = v
                break
    return len(piv)


def products(cfg):
    m, n0, b1, b2 = cfg["m"], cfg["n0"], cfg["b1"], cfg["b2"]
    P = cfg["P"]
    e = [1 << k for k in range(m)]
    hull = cfg.get("hull", e[:n0 + 2])
    pr = []
    # colour 0 pure pairs: colour 0 value l0 (x) rho0 = p (x) r1
    for k in range(n0):
        w = hull[k]
        pr += [(P[k], P[k], 0, w), (P[k], 0, w, w)]
    # colour 1 pure pairs: q (x) r0
    for (R, w) in cfg["D1"][:b1]:
        pr += [(R, R, w, 0), (0, R, w, w)]
    # colour 2 pure pairs: (p+q) (x) (r0+r1)
    for (R, w) in cfg["D2"][:b2]:
        pr += [(R, 0, w, 0), (0, R, 0, w)]
    # packages
    for i in range(2):
        Pi = cfg["pp"][i]
        r0 = hull[n0 + i]
        r1 = cfg["D1"][b1 + i][1]
        r2 = cfg["D2"][b2 + i][1]
        pr += [(Pi, Pi, r1, r0), (Pi, 0, r0 ^ r2, r0), (0, Pi, r1, r1 ^ r2)]
    # Omega: p = l0, q = l1, r1 = rho0, r0 = rho1
    for (l0, l1, rho0, rho1) in cfg["Omega"]:
        pr.append((l0, l1, rho1, rho0))
    return pr


def check(cfg):
    m = cfg["m"]
    pr = products(cfg)
    vecs = [prod(p, q, r0, r1, m) for (p, q, r0, r1) in pr]
    rk = rank(vecs)
    taus = [tau(1 << i, m) for i in range(3 * m)]
    rk2 = rank(vecs + taus)
    return {"products": len(pr), "rank": rk, "contains_tauE": rk2 == rk}
