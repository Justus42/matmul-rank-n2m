# opus-omega-inaktivseite: programs and references

Report: `../opus-omega-inaktivseite.md`. Python 3 (standard library only) and g++ (C++17).
Run `sh run.sh` (POSIX). It writes only to a temporary directory and exits with code 0 iff
all comparisons and counter-checks pass, also with `PYTHONSAFEPATH` set. Wall time about 40 s.

| File | Purpose |
|---|---|
| `register.py` | Translates the u = 1 register rows of AGU (`../antigravity-14-3-h6-u-eins-zwei/ref/t1_kmc_u1.txt`) and AG2 (`../antigravity-14-3-h6-u-eins-zwei-rest/ref/t1p_kmc_u1.txt`) into admissible inactive tuples (rho', kappa, k0, j, b', rho'_in) with slot data s, v and the threshold tau = 7 - 7v + 4s for sum_n d_n^in. Also the Klein-type bound of approach 1 (`--lemma-k`: NR form under Lemma K, conditional). |
| `gf2.py` | GF(2) linear algebra on integers. |
| `inactive.py` | Inactive models (lines, formal kernel K) and all invariants: j, b, directness (rho' = 0), K4, zero rights, f_1, local code dimension Tot, ker T, d_n^in, r_n^in, the identity. |
| `identity.py` | Checks sum d^in = 7j - 4b + sum r^in on random models; `--false` uses coefficient 3 (falsified). |
| `model.py` | Prints the invariants of a stored model; `--false-klein` uses a deliberately falsified Klein bound. |
| `f2dump.py`, `f2.cpp` | Lemma S at j = 1, 2: f_1 and f_2 of B^E for a stored model (enumerates all 2^b elements of B^E). |
| `relax.py` | Runs the closure C-Omega of the NOmega report (`../opus-omega-normalenquotient/oq.py`, unchanged) on model A at every reference placement with d_n <= i_n; `--false-d` raises D_N to 8 (must fail). |
| `search.py`, `climb.py` | Random search and hill climbing that produced the models (not run by `run.sh`; seeds in the model files). |
| `ref/` | Stored models A, B, C and all reference outputs. |
