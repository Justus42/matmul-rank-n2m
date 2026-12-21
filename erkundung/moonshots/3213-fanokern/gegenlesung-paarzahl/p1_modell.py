"""Block 1: Fano facts and synthetic Y path systems.

(a) The seven tensors P (x) P (P a Fano point) have rank 6, their only relation
    is the sum of all seven.  The relations among the seven points themselves
    form the Hamming code of dimension 4; it contains the seven lines.
(b) Synthetic models: for every point P some left rank one terms
    A = P kappa^T with random right rows (and optionally a planted common
    vector x with iota_P(x) in Z_P for all P).  Checked:
      - frame rank: dim(U + D1 U + D2 U) over GF(2^16) with random G, v
        equals the binary rank of {P (x) z(t)};
      - dim W - dim M = dim Delta,  Delta = cap_P Z~_P;
      - dim M - dim U = dim Rel - dim Delta >= 3 dim Delta,
        Rel = {(x_P) in (+) Z~_P : sum_P P (x) x_P = 0}.
"""
import random
import sys

import gemein as G

PTS = list(range(1, 8))


def fano_facts():
    sq = []
    for P in PTS:
        v = 0
        for i in range(3):
            for j in range(3):
                if P >> i & 1 and P >> j & 1:
                    v |= 1 << (3 * i + j)
        sq.append(v)
    ker_sq = G.kernel2(sq)
    ham = G.kernel2(PTS)
    lines = [sum(1 << (P - 1) for P in (a, b, a ^ b)) for a in PTS for b in PTS if a < b < (a ^ b)]
    he = G.Ech()
    for h in ham:
        he.add(h)
    return dict(rank_sq=G.rank2(sq), ker_sq=[bin(k) for k in ker_sq], dim_ham=len(ham),
                lines=len(set(lines)), lines_in_ham=all(he.contains(l) for l in lines))


def model(rng, m, per_point, plant, missing):
    terms = []
    xs = []
    x0 = rng.getrandbits(3 * m) if plant else 0
    for P in PTS:
        if P in missing:
            continue
        for _ in range(per_point):
            kap = rng.randrange(3)
            b0, b1 = rng.getrandbits(m), rng.getrandbits(m)
            l = [(P, 0), (0, P), (P, P)][kap]
            terms.append((l[0], l[1], b0, b1))
        if plant:
            # write x0 = x(t1) + x(t2) with t1 of kappa (1,0) (channels 0, 2 free)
            # and t2 of kappa (0,1) (channels 1, 2 free)
            mask = (1 << m) - 1
            X0, X1, X2 = x0 & mask, (x0 >> m) & mask, (x0 >> 2 * m) & mask
            s = rng.getrandbits(m)
            # kappa (1,0): x = (b1, 0, b0 + b1) ; kappa (0,1): x = (0, b0, b0 + b1)
            t1 = (P, 0, X2 ^ s ^ X0, X0)            # x = (X0, 0, X2 ^ s)
            t2 = (0, P, X1, X1 ^ s)                  # x = (0, X1, s)
            assert G.xvec(t1, m) ^ G.xvec(t2, m) == x0
            terms += [t1, t2]
    return terms


def check(rng, m, terms):
    Z = [G.path(t, m) for t in terms]
    Ve = G.Ech()
    basisV = []
    for z in Z:
        if Ve.add(z, 1 << len(basisV)):
            basisV.append(z)
    nV = len(basisV)
    coords = [Ve.reduce(z)[1] for z in Z]
    dimU = len(basisV)
    Gm = [[G.rnd(rng) for _ in range(3)] for _ in range(3)]
    rows = []
    for t, c in zip(terms, coords):
        P = G.ydata(t)[0]
        gp = [0, 0, 0]
        for i in range(3):
            for j in range(3):
                if P >> j & 1:
                    gp[i] ^= Gm[i][j]
        inv = G.ginv(gp[0])
        a = [G.gm(inv, x) for x in gp]
        cv = [(c >> k) & 1 for k in range(nV)]
        rows.append([G.gm(a[s], x) for s in range(3) for x in cv])
    dimM = G.grank(rows)
    # binary rank of {P (x) z(t)}
    bin_rows = []
    w = 9 * m
    for t, z in zip(terms, Z):
        P = G.ydata(t)[0]
        bin_rows.append(sum(z << (i * w) for i in range(3) if P >> i & 1))
    dimPZ = G.rank2(bin_rows)
    byP = {P: [k for k, t in enumerate(terms) if G.ydata(t)[0] == P] for P in PTS}
    dimW = sum(G.rank2([Z[k] for k in byP[P]]) for P in PTS)
    Zt = {P: G.basis2([G.xvec(terms[k], m) for k in byP[P]]) for P in PTS}
    inter = None
    for P in PTS:
        inter = Zt[P] if inter is None else G.intersect2(inter, Zt[P])
    dD = len(inter)
    # Rel: (x_P) with x_P in Z~_P and sum_P P (x) x_P = 0; dimension of kernel of
    # the map (+) Z~_P -> F2^3 (x) X^3
    gens = []
    for P in PTS:
        for x in Zt[P]:
            gens.append(sum(x << (i * 3 * m) for i in range(3) if P >> i & 1))
    dRel = len(gens) - G.rank2(gens)
    return dict(dimU=dimU, dimM=dimM, dimPZ=dimPZ, dimW=dimW, dD=dD, dRel=dRel,
                ok=(dimM == dimPZ and dimW - dimM == dD and dimM - dimU == dRel - dD
                    and dimM - dimU >= 3 * dD))


def main():
    rng = random.Random(int(sys.argv[1]) if len(sys.argv) > 1 else 7)
    n = int(sys.argv[2]) if len(sys.argv) > 2 else 300
    print("Fano:", fano_facts())
    stats = {}
    bad = 0
    small_gap_with_delta = 0
    for it in range(n):
        m = rng.choice((2, 3, 4, 5))
        plant = it % 2 == 1
        per = rng.choice((1, 2, 3, 4))
        missing = set() if rng.random() < 0.7 else {rng.choice(PTS)}
        res = check(rng, m, model(rng, m, per, plant, missing))
        bad += not res["ok"]
        key = (plant, res["dD"], res["dimM"] - res["dimU"])
        stats[key] = stats.get(key, 0) + 1
        if res["dD"] > 0 and res["dimM"] - res["dimU"] <= 2:
            small_gap_with_delta += 1
    print("models=%d failures=%d" % (n, bad))
    print("models with Delta != 0 and dimM - dimU <= 2:", small_gap_with_delta)
    print("(planted, dim Delta, dimM - dimU): count")
    for k in sorted(stats):
        print("  ", k, stats[k])


if __name__ == "__main__":
    main()
