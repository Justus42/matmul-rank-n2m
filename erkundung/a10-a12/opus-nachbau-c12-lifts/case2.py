"""Case 2: C12 No. 2, triple atom (Dreieratom), degree one.

Usage:  python3 -I case2.py [-jN] [seed indices ...]   (default: all seeds)
"""
import itertools
import os
import sys
import time

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

import algebra as A
import lift as L

# projected survivor (taken over from the projection step of the report):
# im M = <160, 1>, independent projected coefficients; by the inner
# colour permutation (x, y) = (1, 160).  Lambda basis: e0 = x, e1 = y.
import os as _os
M0, M1 = 1, 160
_XY = {"1,160": (0b01, 0b10), "1,161": (0b01, 0b11), "160,1": (0b10, 0b01),
       "160,161": (0b10, 0b11), "161,1": (0b11, 0b01),
       "161,160": (0b11, 0b10)}
X_, Y_ = _XY[_os.environ.get("C12_XY", "1,160")]
MODEL = A.Model(M0, M1)
SIGMA = lambda a, b, d: A.cross(a, d) | (A.cross(b, d) << 3)
G46 = lambda P: P ^ (2 if P & 4 else 0)     # e3 -> e2 + e3 : 4<->6, 5<->7

# projection map Lambda -> Lambda / C on V (x) V (x) Lambda
PROJ = 0
for i in range(3):
    for j in range(3):
        for k in (0, 1):
            PROJ |= 1 << (15 * i + 5 * j + k)


def omega_products():
    """All degree-one Omega products: q = a(x)eta + d(x)x, p = b(x)eta + d(x)y
    in X (d = 0: inactive, eta != 0)."""
    act, inact = {}, []
    for a in range(1, 8):
        for b in range(1, 8):
            if a == b:
                continue
            for d in range(8):
                for eta in range(32):
                    if d == 0 and eta == 0:
                        continue
                    q = A.vl(a, eta) ^ (A.vl(d, X_) if d else 0)
                    p = A.vl(b, eta) ^ (A.vl(d, Y_) if d else 0)
                    if MODEL.inX(q) and MODEL.inX(p):
                        if d:
                            act.setdefault((a, b, d), []).append((eta, q, p))
                        else:
                            inact.append((a, b, eta, q, p))
    return act, inact


def dreier(tau, ups, rho):
    """The three atom products at P = 3 with rest d = 1:
    t1: left s P,     q = L,     p = M + R
    t2: left t P,     q = L + R, p = M
    t3: left (s+t) P, q = L,     p = M     (path t1 + t2, fourth + P(x)R)"""
    P, d = 3, 1
    Lv = A.vl(P, tau) ^ A.vl(d, X_)
    Mv = A.vl(P, ups) ^ A.vl(d, Y_)
    Rv = A.vl(P, rho)
    for v in (Lv, Mv, Rv):
        assert MODEL.inX(v)
    t1 = L.Prod("t1", P, 0, Lv, Mv ^ Rv)
    t2 = L.Prod("t2", 0, P, Lv ^ Rv, Mv)
    t3 = L.Prod("t3", P, P, Lv, Mv)
    assert all(t1.path[c] ^ t2.path[c] ^ t3.path[c] == 0 for c in range(3))
    assert t1.four ^ t2.four ^ t3.four == A.ppt(P, rho)
    return t1, t2, t3


def tau_ups_sets():
    P, d = 3, 1
    ts = [t for t in range(32) if MODEL.inX(A.vl(P, t) ^ A.vl(d, X_))]
    us = [u for u in range(32) if MODEL.inX(A.vl(P, u) ^ A.vl(d, Y_))]
    return ts, us


def setup():
    act, inact = omega_products()
    ts, us = tau_ups_sets()
    t1, t2, t3 = dreier(ts[0], us[0], 4)
    F = A.Space([v & PROJ for v in MODEL.Bmax.vectors()])
    for (a, b, eta, q, p) in inact:
        F.add(A.tensor(a, p) & PROJ)

    def row(a, b, d, p):
        return (SIGMA(a, b, d) << 45) | F.reduce(A.tensor(a, p) & PROJ)
    anc = [(SIGMA(3, 0, 1) << 45) | F.reduce(t1.four & PROJ),
           (SIGMA(0, 3, 1) << 45) | F.reduce(t2.four & PROJ)]
    alltypes = sorted(act)
    trow = {k: row(k[0], k[1], k[2], act[k][0][2]) for k in alltypes}
    seeds = []
    for S in itertools.combinations(alltypes, 5):
        sp = A.Space(anc + [trow[k] for k in S])
        sg = A.Space([v >> 45 for v in anc] + [trow[k] >> 45 for k in S])
        if sp.dim == 7 and sg.dim == 3:
            seeds.append(S)
    planes = set()
    for S in seeds:
        sg = A.Space([v >> 45 for v in anc] + [trow[k] >> 45 for k in S])
        planes.add(frozenset(v for v in range(64) if sg.contains(v)))
    assert len(planes) == 1
    plane = next(iter(planes))
    types = [k for k in alltypes if SIGMA(*k) in plane]
    reps = []
    for S in seeds:
        S2 = tuple(sorted((G46(a), G46(b), G46(d)) for (a, b, d) in S))
        if min(S, S2) == S:
            reps.append(S)
    return act, inact, types, seeds, reps


def run_seed(act, inact, seed, log):
    anc_sig = A.Space([SIGMA(3, 0, 1), SIGMA(0, 3, 1)])
    rtype = next(k for k in seed if not anc_sig.contains(SIGMA(*k)))
    others = [k for k in seed if k != rtype]
    ts, us = tau_ups_sets()
    tot = dict(states=0, nodes=0, pruned=0, hits=0, maxc=0, maxr=0,
               refs=0, full=0, fmaxc=0, fmaxr=0, witness=None)
    for (tc, uc, rho, rc) in L.c_orbit_reps(4, nonzero=(2,)):
        tau = [t for t in ts if t & A.CMASK == tc][0]
        ups = [u for u in us if u & A.CMASK == uc][0]
        t1, t2, t3 = dreier(tau, ups, rho)
        reta = [e for (e, q, p) in act[rtype] if e & A.CMASK == rc][0]
        rq = A.vl(rtype[0], reta) ^ A.vl(rtype[2], X_)
        rp = A.vl(rtype[1], reta) ^ A.vl(rtype[2], Y_)
        r = L.Prod("r", rtype[0], rtype[1], rq, rp)
        cands = []
        for k, lst in act.items():
            for (e, q, p) in lst:
                cands.append(L.Prod(("act", k, e), k[0], k[1], q, p))
        for (a, b, e, q, p) in inact:
            cands.append(L.Prod(("ina", a, b, e), a, b, q, p))
        grp = L.stabilizer([tau, ups, rho, reta])
        prob = L.Problem(MODEL, [t1, t2, r], cands, 20,
                         extra=[A.ppt(3, rho)], forbid=(3, rho),
                         group=grp if len(grp) > 1 else None)
        byname = {w.name: w for w in prob.cands}
        start = [tuple([1] * 21)]
        for k in others:
            nxt = set()
            for st in start:
                for (e, q, p) in act[k]:
                    w = byname.get(("act", k, e))
                    if w is None:
                        continue
                    for l2 in prob.options(st, w):
                        nxt.add(prob.canon(l2))
            start = sorted(nxt)
        tot["refs"] += 1
        tot["states"] += len(start)
        for st in start:
            prob.search(st)
        tot["nodes"] += prob.nodes
        tot["pruned"] += prob.pruned
        tot["hits"] += len(prob.hits)
        tot["maxc"] = max(tot["maxc"], prob.max_compat)
        tot["maxr"] = max(tot["maxr"], prob.max_rank)
        tot["full"] += prob.full_states
        tot["fmaxc"] = max(tot["fmaxc"], prob.full_max_compat)
        tot["fmaxr"] = max(tot["fmaxr"], prob.full_max_rank)
        fb = prob.full_best
        if fb is not None and (tot["witness"] is None
                               or fb[:2] > tot["witness"][:2]):
            tot["witness"] = (fb[0], fb[1], rtype, (tc, uc, rho, rc), fb[2])
        for h in prob.hits:
            log("HIT", seed, (tc, uc, rho, rc), h)
    if tot["witness"] is not None:
        log("WITNESS", repr((seed,) + tot["witness"]))
    return tot


def _work(i):
    act, inact, types, seeds, reps = SETUP
    t0 = time.time()
    lines = []
    res = run_seed(act, inact, reps[i], lambda *a: lines.append(" ".join(map(str, a))))
    lines.append("seed %2d %s start-states %d nodes %d pruned %d hits %d "
                 "max-compatible %d max-rank-mod-Bmax %d full-states %d "
                 "full-max-compatible %d full-max-rank %d  %.0fs"
                 % (i, " ".join("%d%d%d" % k for k in reps[i]), res["states"],
                    res["nodes"], res["pruned"], res["hits"], res["maxc"],
                    res["maxr"], res["full"], res["fmaxc"], res["fmaxr"],
                    time.time() - t0))
    return i, res, lines


def main(argv):
    global SETUP
    jobs = 1
    if argv and argv[0].startswith("-j"):
        jobs = int(argv[0][2:])
        argv = argv[1:]
    SETUP = setup()
    act, inact, types, seeds, reps = SETUP
    print("active frame types (a,b,d) with q,p in X:", len(act),
          "; in the signature plane:", len(types))
    print("active products:", sum(len(act[k]) for k in types),
          " inactive products:", len(inact))
    print("seeds:", len(seeds), " modulo 4<->6:", len(reps))
    idx = [int(a) for a in argv] if argv else list(range(len(reps)))
    grand = dict(nodes=0, hits=0, maxc=0, maxr=0, full=0, fmaxc=0, fmaxr=0)
    if jobs > 1:
        import multiprocessing as mp
        with mp.get_context("fork").Pool(jobs) as pool:
            results = list(pool.imap_unordered(_work, idx))
    else:
        results = map(_work, idx)
    out = []
    for i, res, lines in results:
        for ln in lines:
            print(ln, flush=True)
        grand["nodes"] += res["nodes"]
        grand["hits"] += res["hits"]
        grand["maxc"] = max(grand["maxc"], res["maxc"])
        grand["maxr"] = max(grand["maxr"], res["maxr"])
        grand["full"] += res["full"]
        grand["fmaxc"] = max(grand["fmaxc"], res["fmaxc"])
        grand["fmaxr"] = max(grand["fmaxr"], res["fmaxr"])
    print("total seeds %d nodes %d hits %d max-compatible %d "
          "max-rank-mod-Bmax %d full-states %d full-max-compatible %d "
          "full-max-rank %d" % (len(idx), grand["nodes"], grand["hits"],
                                grand["maxc"], grand["maxr"], grand["full"],
                                grand["fmaxc"], grand["fmaxr"]))
    return grand


if __name__ == "__main__":
    main(sys.argv[1:])
