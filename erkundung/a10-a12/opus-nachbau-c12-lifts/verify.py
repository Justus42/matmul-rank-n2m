"""Independent recomputation of the WITNESS lines (best full states).

For a printed full state (colour spaces Lambda_{P,c}) and its references
this script recomputes, without the shift bookkeeping of lift.py:
  * validity of the configuration,
  * the compatible Omega products by plain membership of the 135-bit path
    in  prod_c B_c  +  span(reference paths),
  * the output rank as  dim(kernel of the path map on the whole span)
    minus dim B, the span being Y pairs (prod B_c x B), the references and
    all compatible Omega products (the third Dreier product is left out,
    so the extra vector P (x) R is not counted, as in the report).
Usage: python3 -I verify.py case1|case2 FILE
"""
import ast
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

import algebra as A
import lift as L


def build(case, rtype, params):
    if case == "case1":
        import case1 as C
        tc, uc, rc = params
        ts, us = C.tau_ups_sets()
        refs0 = [C.einzel(ts[0] ^ tc, us[0] ^ uc)]
        budget, forbid = 21, None
    else:
        import case2 as C
        tc, uc, rho, rc = params
        ts, us = C.tau_ups_sets()
        tau = [t for t in ts if t & A.CMASK == tc][0]
        ups = [u for u in us if u & A.CMASK == uc][0]
        t1, t2, t3 = C.dreier(tau, ups, rho)
        refs0 = [t1, t2]
        budget, forbid = 20, (3, rho)
    act, inact = C.omega_products()
    reta = [e for (e, q, p) in act[rtype] if e & A.CMASK == rc][0]
    r = L.Prod("r", rtype[0], rtype[1],
               A.vl(rtype[0], reta) ^ A.vl(rtype[2], C.X_),
               A.vl(rtype[1], reta) ^ A.vl(rtype[2], C.Y_))
    cands = [L.Prod(("act", k, e), k[0], k[1], q, p)
             for k, lst in act.items() for (e, q, p) in lst]
    cands += [L.Prod(("ina", a, b, e), a, b, q, p)
              for (a, b, e, q, p) in inact]
    return C.MODEL, refs0 + [r], cands, budget, forbid


def check(case, rtype, params, lam):
    model, refs, cands, budget, forbid = build(case, rtype, params)
    # validity
    tot = 0
    inter = 0xFFFFFFFF
    for P in range(1, 8):
        ms = lam[3 * P - 3:3 * P]
        for m in ms:
            assert m & ~model.lamP[P] == 0, "colour space outside Lambda_P"
        W = A.span_sum(A.span_sum(ms[0], ms[1]), ms[2])
        d = sum(A.mdim(m) for m in ms)
        assert A.mdim(W) == d, "colours not direct"
        tot += d
        inter &= W
    assert inter == 1, "common vector of all point sums"
    assert tot == budget, "not a full state"
    Bc = [A.Space() for _ in range(3)]
    B = A.Space()
    for P in range(1, 8):
        for c in range(3):
            for v in A.basis_of(lam[3 * P - 3 + c]):
                Bc[c].add(A.ppt(P, v))
                B.add(A.ppt(P, v))
    assert B.dim == budget
    if forbid is not None:
        assert not B.contains(A.ppt(forbid[0], forbid[1])), "P(x)R in B"
    # path space
    pathsp = A.Space()
    for c in range(3):
        for v in Bc[c].vectors():
            pathsp.add(v << (45 * c))
    for r in refs:
        pathsp.add(r.path[0] | (r.path[1] << 45) | (r.path[2] << 90))
    assert pathsp.dim == budget + len(refs)

    def p135(w):
        return w.path[0] | (w.path[1] << 45) | (w.path[2] << 90)
    comp = [w for w in cands if pathsp.contains(p135(w))]
    # whole span, path bits above the fourth value
    S = A.Space()
    for c in range(3):
        for v in Bc[c].vectors():
            S.add(v << (45 * c + 45))
    for v in B.vectors():
        S.add(v)
    for w in refs + comp:
        S.add((p135(w) << 45) | w.four)
    kernel = [v for v in S.vectors() if v >> 45 == 0]
    return len(comp), len(kernel) - B.dim


def main(argv):
    case, fn = argv[0], argv[1]
    n = ok = 0
    for line in open(fn):
        if not line.startswith("WITNESS"):
            continue
        seed, rank, ncomp, rtype, params, lam = ast.literal_eval(
            line[len("WITNESS"):].strip())
        c2, r2 = check(case, rtype, params, lam)
        n += 1
        good = (c2, r2) == (ncomp, rank)
        ok += good
        print("%s seed %s: search rank %d / compatible %d, recomputed "
              "rank %d / compatible %d  %s" % (case, " ".join(
                  "%d%d%d" % k for k in seed), rank, ncomp, r2, c2,
                  "ok" if good else "MISMATCH"))
    print("verified %d of %d witnesses" % (ok, n))
    return n == ok


if __name__ == "__main__":
    sys.exit(0 if main(sys.argv[1:]) else 1)
