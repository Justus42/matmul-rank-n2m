"""Checker (a): the rank conditions of (S) directly from data of (A*).

Usage: python3 check_ranks.py data.json
Reports side conditions, rank(w_t), rank(wbar_t), and whether (S) holds.
"""
import json
import sys
from gf import GF
from system import all_vectors, orth_ok, cross, cubic_rank


def check(data, verbose=True):
    F = GF(data["k"])
    ok_side = True
    for o in data["omega"]:
        if all(c == 0 for c in cross(F, [1] + list(o["a"]), o["b"])):
            ok_side = False
    for t in data["Y"]:
        if not (orth_ok(F, t["a"], t["g"]) and orth_ok(F, t["a"], t["h"])):
            ok_side = False
    W, Wb = all_vectors(F, data)
    r1, r2 = F.rank(W), F.rank(Wb)
    nO, nY = len(data["omega"]), len(data["Y"])
    res = dict(side_conditions=ok_side, n_omega=nO, n_Y=nY, rank_w=r1, rank_wbar=r2,
               cubic_rank=cubic_rank(F, data),
               S_holds=(ok_side and nO == 10 and nY == 34 and r1 == 44 and r2 == 17))
    if verbose:
        print(json.dumps(res))
    return res


if __name__ == "__main__":
    check(json.load(open(sys.argv[1])))
