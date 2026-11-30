#!/usr/bin/env python3
"""S12-02 supplement (not part of the gegenprobe.py case list): rank-one splits.
A product alpha_t beta_t C_t with rank alpha_t = 1, alpha_t = x y^T, is replaced by
(alpha_t + gamma) beta_t C_t and (-gamma) beta_t C_t with gamma = x y'^T or x' y^T, so both new
forms have rank 1. Starting from an algorithm with |Y| = 2 dim K' this raises dim K' by one and
|Y| by one, i.e. reaches |Y| + 1 = 2 dim K' (the hypothesis of (E1)).
Normal forms (SC) are made as in gegenprobe.py (rand_inv, change, scale).
Usage: python3 erkundung/s12-02/zusatz.py [trials] [seed] [lambda_seed] [n_random_lambdas]
"""
import random
import sys
from fractions import Fraction as Fr
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import aussagen as A  # noqa: E402

gp = A.gp


def outer_factors(u):
    """u a rank-1 3x2 matrix: return x (len 3), y (len 2) with u = x y^T."""
    for j in range(2):
        col = [u[i][j] for i in range(3)]
        if any(col):
            x = col
            i0 = next(i for i in range(3) if x[i] != 0)
            y = [u[i0][jj] / x[i0] for jj in range(2)]
            assert all(u[i][jj] == x[i] * y[jj] for i in range(3) for jj in range(2))
            return x, y
    raise ValueError


def split_rank1(P, rng, count):
    P = list(P)
    for _ in range(count):
        if not any(A.rk([list(r) for r in u], 2) == 1 for u, _, _ in P):
            raise ValueError("no product with rank alpha_t = 1")
        while True:
            t = rng.randrange(len(P))
            u, v, w = P[t]
            if A.rk([list(r) for r in u], 2) == 1:
                break
        x, y = outer_factors(u)
        while True:
            if rng.random() < 0.5:
                y2 = [Fr(rng.randint(-2, 2)) for _ in range(2)]
                g = [[x[i] * y2[j] for j in range(2)] for i in range(3)]
            else:
                x2 = [Fr(rng.randint(-2, 2)) for _ in range(3)]
                g = [[x2[i] * y[j] for j in range(2)] for i in range(3)]
            s = [[u[i][j] + g[i][j] for j in range(2)] for i in range(3)]
            if any(any(r) for r in g) and any(any(r) for r in s):
                break
        P[t] = (s, v, w)
        P.append(([[-e for e in r] for r in g], v, w))
    return P


def main():
    trials = int(sys.argv[1]) if len(sys.argv) > 1 else 3
    seed = int(sys.argv[2]) if len(sys.argv) > 2 else 4711
    lseed = int(sys.argv[3]) if len(sys.argv) > 3 else 1203
    nrand = int(sys.argv[4]) if len(sys.argv) > 4 else 3
    rng = random.Random(seed)
    lrng = random.Random(lseed)
    fixed = [(Fr(1), Fr(0)), (Fr(0), Fr(1)), (Fr(1), Fr(1))]
    base = []
    for f in sorted((A.REPO / "verfahren").glob("3x2x*.json")):
        n, m, r, P = gp.load(f)
        base.append((f.name, m, P))
    for mm in (2, 3):
        base.append((f"standard-3x2x{mm}", mm, gp.standard(3, mm)))
    cases = []
    for name, m, P in base:
        for cnt in (1, 1, 2):
            cases.append((f"{name}+r1split{cnt}", m, split_rank1(P, rng, cnt)))
    print(f"trials={trials} seed={seed} lambda_seed={lseed} random_lambdas_per_normal_form={nrand}")
    print("case|trial|m|r|dimK'|Y|2dimK'|dimD|dimD_N|dimV_0|piWD|D1|D2|D3|D4|E0pre|E0|E1pre|E1"
          "|#D2|#D3|#D4|lambdas")
    tot = dict(nf=0, viol=0, E0pre=0, E1pre=0, DN=0, V0=0, cD2=0, cD3=0, cD4=0, notes=0)
    for ci, (name, m, P) in enumerate(cases):
        assert gp.brent_ok(3, m, P), name
        done = att = 0
        while done < trials and att < 50 * trials:
            att += 1
            lo = -2 if att % 2 else -3
            S, T = gp.rand_inv(3, rng, lo, -lo), gp.rand_inv(2, rng, lo, -lo)
            Q = gp.change(P, S, T)
            if any(u[0][0] == 0 for u, _, _ in Q):
                continue
            Q = gp.scale(Q)
            assert gp.brent_ok(3, m, Q)
            lams = fixed + [A.rand_lambda(lrng) for _ in range(nrand)]
            d = A.analyse(m, len(Q), Q, lams)
            tot["nf"] += 1
            tot["viol"] += bool(d["viol"])
            tot["E0pre"] += d["E0pre"]
            tot["E1pre"] += d["E1pre"]
            tot["DN"] += d["dimDN"] > 0
            tot["V0"] += d["dimV0"] > 0
            tot["cD2"] += d["cntD2"]
            tot["cD3"] += d["cntD3"]
            tot["cD4"] += d["cntD4"]
            tot["notes"] += len(d["notes"])
            print("|".join(str(x) for x in [
                f"{ci}:{name}", done, m, d["r"], d["dimKp"], d["Y"], 2 * d["dimKp"], d["dimD"], d["dimDN"],
                d["dimV0"], d["pi_welldef"], d["D1"], d["D2"], d["D3"], d["D4"], d["E0pre"], d["E0"],
                d["E1pre"], d["E1"], d["cntD2"], d["cntD3"], d["cntD4"],
                ";".join(f"({x},{y})" for x, y in lams[3:])]))
            for v in d["viol"]:
                print(f"  VIOLATION {name} trial {done}: {v}")
            for nt in sorted(set(d["notes"])):
                print(f"  NOTE {name} trial {done}: {nt}")
            sys.stdout.flush()
            done += 1
    print("summary " + " ".join(f"{k}={v}" for k, v in tot.items()))


if __name__ == "__main__":
    main()
