"""Block C: (K1)-(K4), (K6)-(K8) on padded product spans with g = 0, theta >= 1.

The statements do not use r = 64 or m = 13 except through the numbers
25 = dim V and 14 + 2 pi' = r - 2 beta; here dim V and r are general.
"""
import random
import sys
import time
from collections import Counter

import eigen as E
import paare as Pq


def analyse(m, Ve, spaces, rng):
    w = 3 * m
    dimV = len(Ve)
    r = dimV + 3 * m
    W = Pq.pure_spaces(m, Ve)
    pb = Pq.pure_basis(m, W)
    beta = len(pb)
    pi = dimV - beta
    D, V0 = Pq.colour_dims(m, Ve)
    theta = sum(D) - dimV
    res = {}
    # B (paths) and B^E
    Bp = E.Ech()
    BE = E.Ech()
    for P, y, c in pb:
        Bp.add(E.tens(P, y, m) << (c * w))
        BE.add(E.tens(P, y, m))
    res["K1 dim B^E = beta"] = len(BE) == beta
    # pair products
    pe = E.Ech()
    pairs = []
    for P, y, c in pb:
        for t in Pq.pair_terms(P, y, c):
            pairs.append(t)
            pe.add(E.product(t, m))
    res["K2 2beta pair products independent"] = len(pe) == 2 * beta
    res["K2 tau(B^E) in pair span"] = all(pe.contains(E.tau(E.tens(P, y, m), m)) for P, y, c in pb)
    # inactive candidates per left matrix: {B in Y_A : z(A,B) in B}
    inact, act_dim = {}, {}
    k3_ok = True
    for key, sols in spaces.items():
        # kernel of Y_A -> V / B
        e = E.Ech()
        ker = []
        for j, (b0, b1) in enumerate(sols):
            z = Bp.full_reduce(E.path((key[0], key[1], b0, b1), m))
            rr, tag = e.reduce(z, 1 << j)
            if rr:
                e.rows[rr.bit_length()] = (rr, tag)
            else:
                B0 = B1 = 0
                for jj in range(len(sols)):
                    if tag >> jj & 1:
                        B0 ^= sols[jj][0]
                        B1 ^= sols[jj][1]
                ker.append((B0, B1))
        inact[key] = ker
        act_dim[key] = len(sols) - len(ker)
        if not E.is_omega((key[0], key[1], 0, 0)):
            for b0, b1 in ker:
                if not pe.contains(E.product((key[0], key[1], b0, b1), m)):
                    k3_ok = False
    res["K3 Y with path in B lies in pair span"] = k3_ok
    res["K6 dim Y_A mod inactive <= pi'"] = max(act_dim.values()) <= pi

    def complete(order_inactive_first):
        e = E.Ech()
        for t in pairs:
            e.add(E.product(t, m))
        kern = []
        if order_inactive_first:
            for key, ker in inact.items():
                for b0, b1 in ker:
                    t = (key[0], key[1], b0, b1)
                    if e.add(E.product(t, m)):
                        kern.append(t)
        rest = E.random_basis(m, spaces, rng)
        for t in rest:
            if e.add(E.product(t, m)):
                kern.append(t)
        assert len(e) == r
        return kern

    out = []
    for mode in (True, False, False):
        kern = complete(mode)
        inactive = [t for t in kern if Bp.contains(E.path(t, m))]
        active = [t for t in kern if t not in inactive]
        k0 = len(inactive)
        cls = E.Ech()
        for v, _ in BE.rows.values():
            cls.add(v)
        L, Rr = None, None
        indep = True
        for t in inactive:
            Lc, Rc = E.colours(t)
            if not cls.add(E.tens(Lc[0], Rc[1], m)):
                indep = False
        per_A = Counter((t[0], t[1]) for t in active)
        tt = pairs + kern
        p = E.profile(m, tt, seed=rng.randrange(10**6))
        # C-vectors of the pair members alone
        heads = sorted(Ve.rows)
        be = E.Ech()
        for i, h in enumerate(heads):
            be.add(Ve.rows[h][0], 1 << i)
        out.append(dict(mode=mode, nkern=len(kern), k0=k0,
                        K3=all(E.is_omega(t) for t in inactive),
                        K4=indep, maxA=max(per_A.values()) if per_A else 0,
                        nA=len(per_A), nact=len(active), d=p["d"], g=p["g"]))
    return dict(m=m, r=r, beta=beta, pi=pi, theta=theta, res=res, bases=out)


def main():
    rng = random.Random(int(sys.argv[1]) if len(sys.argv) > 1 else 1)
    t0 = time.time()
    spans = Pq.padded_spans(rng, ["verfahren/3x2x5-r25-hk71.json", "verfahren/3x2x6-r30-hk71.json"], 70)
    agg = Counter()
    rows = Counter()
    for name, m, Ve, spaces in spans:
        a = analyse(m, Ve, spaces, rng)
        if a["bases"][0]["g"] != 0 or a["theta"] == 0:
            continue
        for k, v in a["res"].items():
            agg[(k, v)] += 1
        agg[("K7 theta <= 2 pi'", a["theta"] <= 2 * a["pi"])] += 1
        for b in a["bases"]:
            tag = "maxk0" if b["mode"] else "random"
            agg[(f"K3 inactive kernel terms are Omega [{tag}]", b["K3"])] += 1
            agg[(f"K4 classes independent mod B^E [{tag}]", b["K4"])] += 1
            agg[(f"K8 d <= pi' [{tag}]", b["d"] <= a["pi"])] += 1
            agg[(f"K6 active per A <= pi' [{tag}]", b["maxA"] <= a["pi"])] += 1
            agg[(f"kernel count = r - 2beta [{tag}]", b["nkern"] == a["r"] - 2 * a["beta"])] += 1
        b0 = a["bases"][0]
        rows[(a["m"], a["r"], a["theta"], a["pi"], b0["d"], b0["k0"],
              max(b["k0"] for b in a["bases"][1:]), b0["nact"], b0["nA"])] += 1
    print("checks (statement, result): count")
    for (k, v), c in sorted(agg.items()):
        print(f"  {k}: {v}  x{c}")
    print("m r theta pi' d(maxk0 basis) k0(maxk0) k0(random,max) #active #distinct A : count")
    for key, c in sorted(rows.items()):
        print("  ", *key, ":", c)
    print(f"({time.time()-t0:.0f}s)")


if __name__ == "__main__":
    main()
