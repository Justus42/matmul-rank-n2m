"""Case 1: C12 No. 2, single atom (Einzelstelle), degree one.

Usage:  python3 -I case1.py [seed indices ...]      (default: all seeds)
"""
import itertools
import os
import sys
import time

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

import algebra as A
import lift as L

# projected survivor (taken over from the projection step of the report):
# im M = <160, 1>, Stift coefficients (x, y) = (1, 161).  We choose the
# Lambda basis with e0 = x (lift of matrix 1) and e0 + e1 = y, e1 = lift
# of matrix 160.
M0, M1 = 1, 160
_XY = {"1,161": (0b01, 0b11), "160,161": (0b10, 0b11)}
X_, Y_ = _XY[os.environ.get("C12_XY", "1,161")]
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


def einzel(tau, ups):
    a, d = 3, 1
    q = A.vl(a, tau) ^ A.vl(d, X_)
    p = A.vl(a, ups) ^ A.vl(d, Y_)
    assert MODEL.inX(q) and MODEL.inX(p)
    return L.Prod("s", a, 0, q, p)


def tau_ups_sets():
    a, d = 3, 1
    ts = [t for t in range(32) if MODEL.inX(A.vl(a, t) ^ A.vl(d, X_))]
    us = [u for u in range(32) if MODEL.inX(A.vl(a, u) ^ A.vl(d, Y_))]
    assert len(ts) == len(us) == 8
    return ts, us


def setup():
    act, inact = omega_products()
    ts, us = tau_ups_sets()
    s0 = einzel(ts[0], us[0])
    types = sorted(k for k in act if SIGMA(*k) & 0b111000 == 0)
    # projected seed rows: (signature, fourth mod F')
    F = A.Space([v & PROJ for v in MODEL.Bmax.vectors()])
    for (a, b, eta, q, p) in inact:
        F.add(A.tensor(a, p) & PROJ)

    def row(a, b, d, p):
        return (SIGMA(a, b, d) << 45) | F.reduce(A.tensor(a, p) & PROJ)
    trow = {k: row(k[0], k[1], k[2], act[k][0][2]) for k in types}
    srow = row(3, 0, 1, s0.p)
    seeds = []
    for S in itertools.combinations(types, 5):
        sp = A.Space([srow] + [trow[k] for k in S])
        sg = A.Space([srow >> 45] + [trow[k] >> 45 for k in S])
        if sp.dim == 6 and sg.dim == 2:
            seeds.append(S)
    reps = []
    for S in seeds:
        S2 = tuple(sorted((G46(a), G46(b), G46(d)) for (a, b, d) in S))
        if min(S, S2) == S:
            reps.append(S)
    return act, inact, types, seeds, reps


def run_seed(act, inact, seed, log):
    sig_s = SIGMA(3, 0, 1)
    rtype = next(k for k in seed if SIGMA(*k) not in (0, sig_s))
    others = [k for k in seed if k != rtype]
    base_r = {e & 3: (e, q, p) for (e, q, p) in act[rtype]}
    tot = dict(states=0, nodes=0, pruned=0, hits=0, maxc=0, maxr=0,
               refs=0, full=0, fmaxc=0, fmaxr=0, witness=None)
    ts, us = tau_ups_sets()
    for (tc, uc, rc) in L.c_orbit_reps(3):
        tau, ups = ts[0] ^ tc, us[0] ^ uc
        s = einzel(tau, ups)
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
        grp = L.stabilizer([tau, ups, reta])
        prob = L.Problem(MODEL, [s, r], cands, 21,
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
            tot["witness"] = (fb[0], fb[1], rtype, (tc, uc, rc), fb[2])
        for h in prob.hits:
            log("HIT", seed, (tc, uc, rc), h)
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
          "; with signature (n,0):", len(types))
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
