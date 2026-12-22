"""Positive control for the pivot branching (case 1 or case 2).

For every start state of the given seeds (all reference orbits) we
  (a) enumerate ALL states reachable by adding rank-raising products
      (no pruning except validity) and record the maximal rank k of
      Z modulo Bmax that is reached;
  (b) run the pivot branching with the target space T = Z + Bmax of a
      best state of (a) (must find a hit), and with T enlarged by one
      further direction of E (must not find one, k being maximal).
The pivot branching is complete for every fixed target space T, not
for a bare rank goal; therefore the control uses target spaces.
Usage: python3 -I control.py [case1|case2] [seed indices ...]
       (default: case1, seeds 0 12)
"""
import os
import sys
import time

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

import algebra as A
import lift as L

CASE = "case1"
if len(sys.argv) > 1 and sys.argv[1] in ("case1", "case2"):
    CASE = sys.argv.pop(1)
if CASE == "case1":
    import case1 as C
else:
    import case2 as C


def problems(act, inact, seed):
    if CASE == "case1":
        sig_s = C.SIGMA(3, 0, 1)
        rtype = next(k for k in seed if C.SIGMA(*k) not in (0, sig_s))
        ts, us = C.tau_ups_sets()
        orbits = [(o, (C.einzel(ts[0] ^ o[0], us[0] ^ o[1]),), o[2], 21,
                   (), None) for o in L.c_orbit_reps(3)]
    else:
        anc = A.Space([C.SIGMA(3, 0, 1), C.SIGMA(0, 3, 1)])
        rtype = next(k for k in seed if not anc.contains(C.SIGMA(*k)))
        ts, us = C.tau_ups_sets()
        orbits = []
        for o in L.c_orbit_reps(4, nonzero=(2,)):
            tc, uc, rho, rc = o
            tau = [t for t in ts if t & A.CMASK == tc][0]
            ups = [u for u in us if u & A.CMASK == uc][0]
            t1, t2, t3 = C.dreier(tau, ups, rho)
            orbits.append((o, (t1, t2), rc, 20, [A.ppt(3, rho)], (3, rho)))
    others = [k for k in seed if k != rtype]
    for (ref, refs0, rc, budget, extra, forbid) in orbits:
        reta = [e for (e, q, p) in act[rtype] if e & A.CMASK == rc][0]
        r = L.Prod("r", rtype[0], rtype[1],
                   A.vl(rtype[0], reta) ^ A.vl(rtype[2], C.X_),
                   A.vl(rtype[1], reta) ^ A.vl(rtype[2], C.Y_))

        def make(refs0=refs0, r=r, budget=budget, extra=extra,
                 forbid=forbid):
            cands = [L.Prod(("act", k, e), k[0], k[1], q, p)
                     for k, lst in act.items() for (e, q, p) in lst]
            cands += [L.Prod(("ina", a, b, e), a, b, q, p)
                      for (a, b, e, q, p) in inact]
            return L.Problem(C.MODEL, list(refs0) + [r], cands, budget,
                             extra=extra, forbid=forbid)
        prob = make()
        byname = {w.name: w for w in prob.cands}
        start = [tuple([1] * 21)]
        for k in others:
            nxt = set()
            for st in start:
                for (e, q, p) in act[k]:
                    w = byname.get(("act", k, e))
                    if w is not None:
                        nxt.update(prob.options(st, w))
            start = sorted(nxt)
        yield ref, make, start


def main(argv):
    act, inact, types, seeds, reps = C.setup()
    idx = [int(a) for a in argv] if argv else [0, 12]
    nstart = nok = 0
    hist = {}
    for i in idx:
        t0 = time.time()
        for ref, make, start in problems(act, inact, reps[i]):
            for st in start:
                pa = make()
                pa.mode = "all"
                pa.search(st)
                k = pa.max_rank
                hist[k] = hist.get(k, 0) + 1
                # (b) target = the span reached by a best state: must hit
                pb = make()
                pb.T = pa.best
                pb.search(st)
                good = len(pb.hits) > 0
                # (c) that span plus one more direction of E: never hit,
                #     because k is the maximum
                outside = [e for e in C.MODEL.E.vectors()
                           if not pa.best.contains(e)][:2]
                for e in outside:
                    T = pa.best.copy()
                    T.add(e)
                    pc = make()
                    pc.T = T
                    pc.search(st)
                    good = good and len(pc.hits) == 0
                nstart += 1
                nok += good
                if not good:
                    print("CONTROL FAILED", i, ref, st, k, len(pb.hits))
        print("seed %d checked, %.0fs" % (i, time.time() - t0), flush=True)
    print("control: start states %d, consistent %d, histogram of max rank "
          "mod Bmax %s" % (nstart, nok, dict(sorted(hist.items()))))
    return nstart == nok


if __name__ == "__main__":
    sys.exit(0 if main(sys.argv[1:]) else 1)
