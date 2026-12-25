"""Split of the non-binary H4 register (chatgpt-14-3-h4/ref/rest.jsonl) by compatibility with type (3,1).

Row format (README of chatgpt-14-3-h4):
[P, Q, "nonbin", beta, w, typ, t, gamma_name, delta1, delta2, hmin, hmax, "hexmask"].
P = 1, Q = 1 (equal package points) or Q = 2 (different points); delta_i are coordinates
relative to the span of the gammas (gdim bits), a value >= 2**gdim means a new direction.
Rule used (section 5 of the report): equal points are compatible with type (3,1) with a0 = P;
different points are compatible iff gamma = equal and delta1, delta2 lie in the span of gamma
(values 0, 1); then a0 = (delta2, delta1, 1) in the normalisation P = e1, Q = e2.
"""
import json
import sys
from collections import Counter


def classify(path):
    rows = [json.loads(l) for l in open(path)]
    nb = [r for r in rows if r[2] == "nonbin"]
    kinds = Counter()
    a0s = Counter()
    for r in nb:
        P, Q, g, d1, d2 = r[0], r[1], r[7], r[8], r[9]
        # ideal point price O <= 2 min_c dim D_c = 2 (min beta_c + 2) against |Omega| = 17
        kinds["minbeta%d" % min(r[3])] += 1
        if Q == 1:
            kinds["equal-points:" + g] += 1
            kinds["compatible"] += 1
            kinds["compatible:minbeta%d" % min(r[3])] += 1
            a0s["P"] += 1
        elif g == "equal" and d1 in (0, 1) and d2 in (0, 1):
            kinds["different-points:equal:delta-in-gamma"] += 1
            kinds["compatible"] += 1
            kinds["compatible:minbeta%d" % min(r[3])] += 1
            a0s[str((d2, d1, 1))] += 1
        else:
            kinds["different-points:%s:delta-new" % g] += 1
            kinds["incompatible"] += 1
    return len(rows), len(nb), kinds, a0s


def main(path):
    n, nnb, kinds, a0s = classify(path)
    print("register rows", n, "nonbinary", nnb)
    for k in sorted(kinds):
        print(" ", k, kinds[k])
    for k in sorted(a0s):
        print("  a0", k, a0s[k])
    assert kinds["compatible"] + kinds["incompatible"] == nnb


if __name__ == "__main__":
    main(sys.argv[1])
