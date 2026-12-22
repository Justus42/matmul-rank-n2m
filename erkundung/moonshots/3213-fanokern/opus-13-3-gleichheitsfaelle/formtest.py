# Außerhalb der Stufen, ungeprüft, kein Status.
"""Check the class representatives used in model2 on a verified configuration:
n0 = l1 (x) rho0 + sum t1_i P_i (x) r_i0  and  n2 = l0 (x) (rho2 + sum t0_i r_i2)
must agree modulo E_Y = B0 + B1 + B2 + <P_i (x) s_i>, and the classes must span E/E_Y."""
import json, sys
from checker import ot, rank


def labels(D, l, rho, m, b):
    # coefficients of l (x) rho in the span of D (simple tensors), label = last two coeffs
    vecs = [ot(R, v, m) for R, v in D]
    target = ot(l, rho, m)
    # brute force over coefficient vectors (small)
    n = len(vecs)
    piv = {}
    for k, v in enumerate(vecs):
        c = 1 << k
        while v:
            hb = v.bit_length() - 1
            if hb in piv:
                v ^= piv[hb][0]; c ^= piv[hb][1]
            else:
                piv[hb] = (v, c); break
    v, c = target, 0
    while v:
        hb = v.bit_length() - 1
        assert hb in piv, "not a member"
        v ^= piv[hb][0]; c ^= piv[hb][1]
    return [(c >> b) & 1, (c >> (b + 1)) & 1]


def test(cfg):
    m, n0, b1, b2 = cfg["m"], cfg["n0"], cfg["b1"], cfg["b2"]
    e = [1 << k for k in range(m)]
    hull = cfg.get("hull", e[:n0 + 2])
    P = cfg["P"]; pp = cfg["pp"]
    D0 = [[P[k], hull[k]] for k in range(n0 + 2)]
    D1, D2 = cfg["D1"], cfg["D2"]
    r0 = [hull[n0], hull[n0 + 1]]; r1 = [D1[b1][1], D1[b1 + 1][1]]; r2 = [D2[b2][1], D2[b2 + 1][1]]
    EY = [ot(R, v, m) for R, v in D0[:n0] + D1[:b1] + D2[:b2]] + \
         [ot(pp[i], r0[i] ^ r1[i] ^ r2[i], m) for i in range(2)]
    base = rank(EY)
    bad = 0
    N0 = []
    for (l0, l1, rho0, rho1) in cfg["Omega"]:
        l2, rho2 = l0 ^ l1, rho0 ^ rho1
        t0 = labels(D0, l0, rho0, m, n0)
        t1 = labels(D1, l1, rho1, m, b1)
        t2 = labels(D2, l2, rho2, m, b2)
        pass  # t2 may be ambiguous if D2 is dependent; n2 uses t0 only
        n0v = ot(l1, rho0, m)
        for i in range(2):
            if t1[i]:
                n0v ^= ot(pp[i], r0[i], m)
        y = rho2
        for i in range(2):
            if t0[i]:
                y ^= r2[i]
        n2v = ot(l0, y, m)
        if rank(EY + [n0v ^ n2v]) != base:
            bad += 1
        N0.append(n0v)
    return {"EY_rank": base, "mismatch": bad, "span": rank(EY + N0), "dimE": 3 * m}


if __name__ == "__main__":
    for line in open(sys.argv[1]):
        line = line.strip()
        if line.startswith("{\"m\""):
            print(test(json.loads(line)))
