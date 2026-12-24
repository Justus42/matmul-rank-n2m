"""Binary invariants of the catalogue schemes (report, sections 3, 4 and 6).

For each scheme: Brent, the tight ('straff') structure, syzygies V0-perp, universal binary
transporters G (G rho_c(t) in <l_c(t)> at rank-two places, in <P_t> at rank-one places), the
Koszul code K = {y(G) * (u . N_t)} in F_2^Omega, the relation space Lambda, and the checks
   Lambda perp K,   h* = |Omega| - dim K >= dim Lambda,   m <= 2 |Omega| - (group rank of Lambda).
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from gf2 import BINARY, HK, places, rank, nullspace, tensor, cross, parity, brent_ok
from relation import groups_of, group_rank
from atome import canonical
from keimpaare import SEED

SEED_KEY = canonical(sorted(SEED))


def span(basis):
    out = []
    for sel in range(1, 1 << len(basis)):
        v = 0
        for i, b in enumerate(basis):
            if sel >> i & 1:
                v ^= b
        out.append(v)
    return out


def analyse(name):
    m, r, L, R, omega = places(name)
    k = 5 * m - r
    nO = len(omega)
    ok = brent_ok(name)
    D = [[tensor(L[t][c], R[t][c], m) for t in range(r) if L[t][c]] for c in range(3)]
    dD = [rank(d) for d in D]
    V0 = D[0] + D[1] + D[2]
    dV0 = rank(V0)
    tight = nO == 6 * m - r and sum(dD) == dV0 and 3 * m - dV0 == nO
    syz = nullspace(V0, 3 * m)
    nu = [sum(parity(M & tensor(L[t][0], R[t][1], m)) << i for i, t in enumerate(omega)) for M in syz]
    # universal binary transporters
    rows = []
    for t in range(r):
        P = [x for x in L[t] if x][0]
        for c in range(3):
            l = L[t][c] or P
            for i in range(3):
                for i2 in range(i + 1, 3):
                    v = 0
                    for j in range(m):
                        if (R[t][c] >> j) & 1:
                            if (l >> i2) & 1:
                                v ^= 1 << (i * m + j)
                            if (l >> i) & 1:
                                v ^= 1 << (i2 * m + j)
                    rows.append(v)
    Gs = nullspace(rows, 3 * m)

    def weight_vector(G):
        out = 0
        for i, t in enumerate(omega):
            img = sum(parity(((G >> (a * m)) & ((1 << m) - 1)) & R[t][0]) << a for a in range(3))
            assert img in (0, L[t][0])
            out |= (1 if img else 0) << i
        return out

    Y = [weight_vector(G) for G in Gs]
    N = [cross(L[t][0], L[t][1]) for t in omega]
    K = [sum((((y >> i) & 1) & ((N[i] >> a) & 1)) << i for i in range(nO)) for y in Y for a in range(3)]
    dK = rank(K)
    # relation space Lambda = kernel of the map place -> right values at (point, colour)
    slots = {}
    cols = []
    for i, t in enumerate(omega):
        v = 0
        for c in range(3):
            s = slots.setdefault((L[t][c], c), len(slots))
            v |= R[t][c] << (s * m)
        cols.append(v)
    Lam = nullspace([sum(((cols[i] >> b) & 1) << i for i in range(nO)) for b in range(len(slots) * m)], nO)
    words = span(Lam)
    perp = all(parity(a & b) == 0 for a in K for b in Lam)
    eqs = []
    for T in Lam:
        for (P, c) in slots:
            v = 0
            for i, t in enumerate(omega):
                if (T >> i) & 1 and L[t][c] == P:
                    v ^= (1, 2, 3)[c] << (2 * i)
            if v:
                eqs.append(v)
    rho = rank(eqs)
    gpc = {}
    for t in omega:
        for c in range(3):
            gpc.setdefault((L[t][c], c), []).append(R[t][c])
    gtot = sum(rank(v) for v in gpc.values())
    wO = [rank([tensor(L[t][c], R[t][c], m) for t in omega]) for c in range(3)]
    xdim = rank([R[t][c] for t in omega for c in range(2)])
    hstar = nO - dK
    print("%s: m=%d r=%d k=%d Brent=%s |Omega|=%d dim D_c=%s dim V0=%d tight=%s" % (name, m, r, k, ok, nO, dD, dV0, tight))
    print("   syzygies %d (nu of rank %d), transporters n=%d, Koszul code %d, h*=%d, dim(Y+K)=%d"
          % (len(syz), rank(nu), len(Gs), dK, hstar, rank(Y + K)))
    print("   Lambda: dim %d, weights %s, Lambda perp K: %s, h* >= dim Lambda: %s"
          % (len(Lam), sorted(bin(w).count("1") for w in words), perp, hstar >= len(Lam)))
    print("   right span of Omega %d (l=%d), sum of point spaces %d, Omega endpoint ranks %s (e_tot=%d), "
          "group rank %d, 2|Omega| - group rank = %d" % (xdim, m - xdim, gtot, wO, gtot - sum(wO), rho, 2 * nO - rho))
    info = []
    for T in words:
        fr = [tuple(L[omega[i]]) for i in range(nO) if (T >> i) & 1]
        merged = sorted(set(fr))
        info.append("(%d places, %d frames, %d groups, group rank %d, seed type %s)"
                    % (len(fr), len(merged), len(groups_of(fr)), group_rank(fr), canonical(merged) == SEED_KEY))
    if info:
        print("   relations:", "; ".join(sorted(info)))
    good = ok and tight and perp and hstar >= len(Lam) and len(syz) == nO == rank(nu) and m <= 2 * nO - rho
    good &= dK == 3 * len(Gs) and len(Lam) >= 2 * k
    return good


def main():
    good = all([analyse(name) for name in BINARY + HK])
    print("all checks passed" if good else "CHECK FAILED")
    return 0 if good else 1


if __name__ == "__main__":
    sys.exit(main())
