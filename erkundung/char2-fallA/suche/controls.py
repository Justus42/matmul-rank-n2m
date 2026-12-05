"""Positive controls (task step 3) and agreement of checkers (a) and (b).
Usage: python3 controls.py   (writes nothing; prints one JSON line per control)"""
import json, copy
import numpy as np
from gf import GF
import check_brent as B
import check_ranks as A
from search import Search

out = []
# (b) accepts the length-45 scheme for <3,2,9> and rejects perturbations
sc = json.load(open("hk45.json"))
for k in (1, 2, 3):
    out.append(("b_accepts_hk45_k%d" % k, B.check_scheme(sc, k, solve_w=False, verbose=False)["valid_scheme"],
                B.check_scheme(sc, k, solve_w=True, verbose=False)["valid_scheme"]))
rng = np.random.default_rng(7)
rej = 0
for trial in range(20):
    p = copy.deepcopy(sc)
    t = int(rng.integers(45)); M = ["u", "v", "w"][trial % 3]
    rows = p["products"][t][M]
    i = int(rng.integers(len(rows))); j = int(rng.integers(len(rows[0])))
    rows[i][j] = "0" if int(rows[i][j]) % 2 else "1"
    r1 = B.check_scheme(p, 1, solve_w=False, verbose=False)["valid_scheme"]
    rej += (not r1)
out.append(("b_rejects_single_entry_flips", rej, 20))
pert = json.load(open("hk45_perturbed.json"))
out.append(("b_rejects_hk45_perturbed", not B.check_scheme(pert, 1, verbose=False)["valid_scheme"],
            not B.check_scheme(pert, 1, solve_w=True, verbose=False)["valid_scheme"]))

# agreement of (a) and (b) on random (A*) data and on search states with s > 0
agree = 0; n = 0
for k in (2, 3, 4):
    S = Search(k, 10, 34, seed=k)
    for rep in range(4):
        S.init_state()
        for it in range(15 * rep):
            S.move(int(S.rng.integers(44)), S.score()[0])
        d = S.export()
        ra = A.check(d, verbose=False)
        rb, _ = B.check_data(d, verbose=False)
        n += 1
        agree += (ra["rank_w"] == rb["rank_products"] and ra["rank_wbar"] == rb["implied_rank_wbar"]
                  and ra["S_holds"] == rb["valid_scheme"])
out.append(("a_b_agree_random_and_search_states", agree, n))

# K1: Omega part only, full cubic condition (rank 10)
for k in (2, 3):
    F = GF(k); S = Search(k, 10, 0, seed=11)
    tries = 0
    while True:
        tries += 1
        S.init_state(); d = S.export()
        if A.cubic_rank(F, d) == 10:
            break
    out.append(("K1_omega_cubic_rank10_k%d" % k, "found after %d random draws" % tries))
for line in out:
    print(json.dumps(line))
