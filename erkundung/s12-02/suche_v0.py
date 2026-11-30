#!/usr/bin/env python3
"""S12-02 supplement: random search for normal forms with V_0 != 0 or D_N != 0, built from the
stored <3,2,m> algorithms and standard algorithms by general splits (gegenprobe.split) and rank-one
splits (zusatz.split_rank1). Every hit is checked with aussagen.analyse.
Usage: python3 erkundung/s12-02/suche_v0.py [variants] [seed] [max_splits]"""
import random
import sys
from fractions import Fraction as Fr
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import aussagen as A  # noqa: E402
import zusatz as Z  # noqa: E402

gp = A.gp


def main():
    variants = int(sys.argv[1]) if len(sys.argv) > 1 else 200
    seed = int(sys.argv[2]) if len(sys.argv) > 2 else 99
    maxs = int(sys.argv[3]) if len(sys.argv) > 3 else 2
    rng = random.Random(seed)
    lrng = random.Random(seed + 1)
    base = []
    for f in sorted((A.REPO / "verfahren").glob("3x2x*.json")):
        n, m, r, P = gp.load(f)
        base.append((f.name, m, P))
    for mm in (1, 2, 3):
        base.append((f"standard-3x2x{mm}", mm, gp.standard(3, mm)))
    for mm in (1, 2):
        base.append((f"lagrange-m{mm}", mm, gp.lagrange(mm, [Fr(x) for x in range(6)])))
    fixed = [(Fr(1), Fr(0)), (Fr(0), Fr(1)), (Fr(1), Fr(1))]
    stats = {}
    hits = 0
    viol = 0
    print(f"variants={variants} seed={seed} lambda_seed={seed + 1} max_splits={maxs}")
    for i in range(variants):
        name, m, P = base[rng.randrange(len(base))]
        g1, g2 = rng.randint(0, maxs), rng.randint(0, maxs)
        P2 = gp.split(P, 3, m, rng, g1) if g1 else P
        if g2 and not any(A.rk([list(r) for r in u], 2) == 1 for u, _, _ in P2):
            g2 = 0
        P2 = Z.split_rank1(P2, rng, g2) if g2 else P2
        for _ in range(100):
            S, T = gp.rand_inv(3, rng), gp.rand_inv(2, rng)
            Q = gp.change(P2, S, T)
            if all(u[0][0] != 0 for u, _, _ in Q):
                break
        else:
            continue
        Q = gp.scale(Q)
        assert gp.brent_ok(3, m, Q)
        lams = fixed + [A.rand_lambda(lrng) for _ in range(3)]
        d = A.analyse(m, len(Q), Q, lams)
        key = (d["E0pre"], d["E1pre"], d["dimDN"] > 0, d["dimV0"] > 0)
        stats[key] = stats.get(key, 0) + 1
        viol += bool(d["viol"])
        if d["dimDN"] > 0 or d["E1pre"] or d["E0pre"] or d["viol"]:
            hits += 1
            print("|".join(str(x) for x in [
                i, f"{name}+split{g1}+r1split{g2}", m, d["r"], d["dimKp"], d["Y"], d["dimD"], d["dimDN"],
                d["dimV0"], d["D1"], d["D2"], d["D3"], d["D4"], d["E0pre"], d["E0"], d["E1pre"], d["E1"],
                d["cntD2"], d["cntD3"], d["cntD4"]]))
            for v in d["viol"]:
                print(f"  VIOLATION: {v}")
            sys.stdout.flush()
    print("stats (E0pre, E1pre, D_N!=0, V_0!=0): count")
    for k in sorted(stats):
        print(f"  {k}: {stats[k]}")
    print(f"summary variants={variants} violations={viol}")


if __name__ == "__main__":
    main()
