"""Block 3: the objects of 'straffe Kette' Section 2.1 on known binary
decompositions and on random rank one rebasings of them.

For each decomposition (binary frame, no normalisation scaling; dimensions do
not depend on it):
  K'  = output kernel; checked to equal {(psi(z(t)))_t}.
  U   = K'_Y (restriction to the left rank one terms),  y = |Y|.
  W   = (+)_P pr_P(U),  computed as sum_P rank{z(t) : t in Y_P}.
  M   = U + D1 U + D2 U over GF(2^16), D_i = diag(a_i), a = G A v / (G A v)_0
        with random v, G (generic frame).
  Delta = cap_P span{x(t) : t in Y_P} in X^3  (own formula: dim W - dim M = dim Delta,
        and dim M - dim U >= 3 dim Delta).
  full = [U + b0 U == F^Y]  with b = G A w / (G A v)_0.
  Per point: D4 block numbers (s, p, c) from intersection dimensions, consistency.
  p_int = dim of sum over P, i<j of Z_{P,i} cap Z_{P,j}  (pure vectors from pairs).
  beta  = dim B, B = span of the pure vectors of V.
  Check beta >= p_int == p >= (y - 3 eps)/2 with eps = 2 dim W - y.
"""
import random
import sys

import gemein as G


def analyse(m, terms, outs, rng, verbose=False):
    r = len(terms)
    assert G.brent(m, terms, outs)
    Z = [G.path(t, m) for t in terms]
    # V and coordinates of z(t) in a basis of V
    Ve = G.Ech()
    basisV = []
    for z in Z:
        if Ve.add(z, 1 << len(basisV)):
            basisV.append(z)
    nV = len(basisV)
    coords = []
    for z in Z:
        v, tag = Ve.reduce(z)
        assert v == 0
        coords.append(tag)
    # K' = output kernel versus column space of the paths
    Kout = G.output_kernel(outs)
    Kz = G.colspace_of_paths(Z, 9 * m)
    assert len(Kout) == r - 3 * m, "outputs do not span"
    kok = len(Kz) == len(Kout) and G.rank2(Kout + Kz) == len(Kout)
    # frame
    v = (G.rnd(rng), G.rnd(rng))
    w = (G.rnd(rng), G.rnd(rng))
    Gm = [[G.rnd(rng) for _ in range(3)] for _ in range(3)]

    def ev(t, pt):
        l1, l2 = t[0], t[1]
        vec = [(G.gm(pt[0], 1) if l1 >> i & 1 else 0) ^ (G.gm(pt[1], 1) if l2 >> i & 1 else 0)
               for i in range(3)]
        out = []
        for i in range(3):
            acc = 0
            for j in range(3):
                acc ^= G.gm(Gm[i][j], vec[j])
            out.append(acc)
        return out

    a, b = [], []
    for t in terms:
        lv, lw = ev(t, v), ev(t, w)
        assert lv[0], "non generic frame"
        inv = G.ginv(lv[0])
        a.append([G.gm(inv, x) for x in lv])
        b.append([G.gm(inv, x) for x in lw])
    Y = [i for i, t in enumerate(terms) if G.ydata(t) is not None]
    Om = [i for i in range(r) if i not in set(Y)]
    y = len(Y)

    def bitvec(x, n):
        return [(x >> k) & 1 for k in range(n)]

    def rows_a(idx):
        rows = []
        for i in idx:
            cv = bitvec(coords[i], nV)
            rows.append([G.gm(a[i][s], c) for s in range(3) for c in cv])
        return rows

    dimU = G.rank2([coords[i] for i in Y])
    dimM = G.grank(rows_a(Y))
    dimC = G.grank(rows_a(range(r)))
    dimK = r - 3 * m
    u = dimK - dimU                      # dim(K' cap F^Omega)
    # b0 on Y: constant on (P, kappa), distinct over kappa at fixed P
    b0ok = True
    vals = {}
    for i in Y:
        P, kap, _ = G.ydata(terms[i])
        vals.setdefault((P, kap), set()).add(b[i][0])
    for key, s in vals.items():
        b0ok &= len(s) == 1 and 0 not in s
    for P in range(1, 8):
        got = [next(iter(vals[(P, k)])) for k in range(3) if (P, k) in vals]
        b0ok &= len(set(got)) == len(got)
    # U + b0 U
    rowsb = []
    for i in Y:
        cv = bitvec(coords[i], nV)
        rowsb.append(cv + [G.gm(b[i][0], c) for c in cv])
    full = G.grank(rowsb) == y
    # W, Delta, D4 data
    byP = {P: [i for i in Y if G.ydata(terms[i])[0] == P] for P in range(1, 8)}
    dimW = sum(G.rank2([coords[i] for i in byP[P]]) for P in range(1, 8))
    inter = None
    for P in range(1, 8):
        sp = G.basis2([G.xvec(terms[i], m) for i in byP[P]])
        inter = sp if inter is None else G.intersect2(inter, sp)
    dDelta = len(inter)
    # per point D4 numbers
    tot = {"s": 0, "p": 0, "c": 0, "eps": 0}
    d4ok = True
    pure_from_pairs = []
    for P in range(1, 8):
        idx = byP[P]
        if not idx:
            continue
        yP = len(idx)
        blk = [G.ydata(terms[i])[1] for i in idx]
        # W_P as subspace of F2^{Y_P}: columns of the coordinate matrix
        cols = []
        for j in range(nV):
            c = 0
            for k, i in enumerate(idx):
                if coords[i] >> j & 1:
                    c |= 1 << k
            cols.append(c)
        WP = G.basis2(cols)
        dW = len(WP)
        mask = [sum(1 << k for k in range(yP) if blk[k] == bb) for bb in range(3)]
        full_mask = (1 << yP) - 1

        def cap_dim(S):  # dim(W_P cap F^S) = dim W - dim pr_{S^c} W
            return dW - G.rank2([x & (full_mask ^ S) for x in WP])
        e = [bin(mask[i]).count("1") for i in range(3)]
        s = [cap_dim(mask[i]) for i in range(3)]
        wij = {(i, j): cap_dim(mask[i] | mask[j]) for i in range(3) for j in range(i + 1, 3)}
        c = sum(wij.values()) - dW - sum(s)
        pij = {k: wv - s[k[0]] - s[k[1]] - c for k, wv in wij.items()}
        ok = c >= 0 and all(x >= 0 for x in pij.values()) and all(x >= 0 for x in s)
        for i in range(3):
            ok &= e[i] == s[i] + sum(pv for k, pv in pij.items() if i in k) + c
        ok &= dW == sum(s) + sum(pij.values()) + 2 * c
        eps = 2 * dW - yP
        ok &= eps == sum(s) + c
        d4ok &= ok
        tot["s"] += sum(s)
        tot["p"] += sum(pij.values())
        tot["c"] += c
        tot["eps"] += eps
        # pure vectors from pairs: Z_{P,i} cap Z_{P,j}
        Zi = [G.basis2([Z[idx[k]] for k in range(yP) if blk[k] == bb]) for bb in range(3)]
        for i in range(3):
            for j in range(i + 1, 3):
                X = G.intersect2(Zi[i], Zi[j])
                d4ok &= len(X) == pij[(i, j)]
                pure_from_pairs += X
    p_int = G.rank2(pure_from_pairs)
    # beta: pure span of V
    w9 = 3 * m
    pure = []
    for c in range(3):
        for P in range(1, 8):
            for yv in G.kernel2([Ve.full_reduce(G.tens(P, 1 << k, m) << (c * w9)) for k in range(m)]):
                pure.append(G.tens(P, yv, m) << (c * w9))
    beta = G.rank2(pure)
    eps = 2 * dimW - y
    res = dict(r=r, m=m, y=y, Om=len(Om), dimV=nV, kok=kok, dimU=dimU, dimM=dimM,
               dimW=dimW, dDelta=dDelta, dimC=dimC, u=u, full=full, b0ok=b0ok,
               d4ok=d4ok, eps=eps, pairs=tot["p"], s=tot["s"], c=tot["c"],
               p_int=p_int, beta=beta, bound=(y - 3 * eps) / 2)
    res["formula"] = dimW - dimM == dDelta and dimM - dimU >= 3 * dDelta
    res["chain"] = beta >= p_int == tot["p"] >= (y - 3 * eps) / 2 if full else None
    return res


def main():
    rng = random.Random(int(sys.argv[1]) if len(sys.argv) > 1 else 20261221)
    nreb = int(sys.argv[2]) if len(sys.argv) > 2 else 12
    keys = ["r", "y", "dimU", "dimM", "dimW", "dDelta", "dimC", "u", "eps", "s", "pairs", "c",
            "p_int", "beta", "bound"]
    print("name | rebase | " + " ".join(keys) + " | kok full b0ok d4ok formula chain")
    agg = {"n": 0, "bad": 0, "hyp": 0, "hyp_eq": 0, "notfull": 0}
    for name, kind, rel in G.ALGS:
        m, terms, outs = G.load(kind, rel)
        if not G.brent(m, terms, outs):
            print(name, "BRENT FAILS")
            continue
        decs = [("orig", terms, outs)]
        for k in range(nreb):
            got = G.rank_one_rebase(m, terms, outs, rng)
            if got:
                decs.append(("reb%d" % k, got[0], got[1]))
        for lab, t, o in decs:
            res = analyse(m, t, o, rng)
            agg["n"] += 1
            flags = [res["kok"], res["full"], res["b0ok"], res["d4ok"], res["formula"], res["chain"]]
            bad = not (res["kok"] and res["b0ok"] and res["d4ok"] and res["formula"]
                       and res["chain"] is not False)
            agg["bad"] += bad
            agg["notfull"] += not res["full"]
            if res["dimM"] - res["dimU"] <= 1:
                agg["hyp"] += 1
                agg["hyp_eq"] += res["dimW"] == res["dimM"]
            print(name, "|", lab, "|", " ".join(str(res[k]) for k in keys), "|",
                  " ".join("1" if f else ("-" if f is None else "0") for f in flags))
    print("SUMMARY decompositions=%(n)d failures=%(bad)d not_full=%(notfull)d "
          "with dimM-dimU<=1: %(hyp)d, of these dimW==dimM: %(hyp_eq)d" % agg)


if __name__ == "__main__":
    main()
