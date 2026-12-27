# antigravity-14-3-h6-u-eins-zwei-rest

Outside the stages, unverified, no status.

Reproducible verifier programs for non-binary H6 in profile 14.3 (`pi' = 2`),
cases `u = 1` and `u = 2`:

1. Complete exclusion of `(rho' = 1, kappa0 = 13)` at `u = 1` and `u = 2`
   (and fixing the `b_in = b'_in - rho'_in <= f_j` nuance in `kappa0 = 14`).
2. `Satz P` (transversal point laws `(P-a)` through `(P-e)`), excluding:
   - all 120 remaining masks at `u = 2, theta = 2, delta in {112,121,211}, n = 1`
     (hence all of `u = 2, theta = 2`),
   - all of `u = 2, theta = 4` (`rho' = 1`: mask-free bound `6 < 7`;
     `rho' = 0`: Row A sumset `4 > 3`, Row B with K6: `0 / 40,795`),
   - all of `u = 2, theta = 3` (all 2,805 `T1 + Satz P` survivors have a single
     nonzero normal, `dim Delta = 2`, failing `UC1` at `n = 1` and `KMC` at `n = 2, 3`),
   - hence **all of `u = 2`**,
   - all `rho' >= 1` and all `theta = 2, n >= 2` at `u = 1`.

## Files

- `src/verify_rho1_k13.py` — verifies Lemma S on `b_in = b'_in - rho'_in`, the
  singleton count `|S_2| >= 2`, and direct `GF(2)` raw K4 on all `n = (3,3,3)`
  supports for `m in {9, 10}` (`0 / 720` and `0 / 2,268`).
- `src/verify_satzp_120.py` — standalone verification that `Satz P (P-d)` kills
  all 120 masks at `u = 2, theta = 2, delta in {112,121,211}, n = 1`.
- `src/verify_u2_th4.py` — standalone verification that `u = 2, theta = 4` is
  completely empty (pure bound `6 < 7`, Row A sumset `4 > 3`, Row B with K6
  `0 / 40,795`).
- `src/feed_t1_p.py` — streams label types, enriched budget profiles
  `(rho' class, t_c, Q_c, gap_c == 0, caps)`, and masks (deterministically
  sorted via `sorted(subspaces(B), key=sorted)`) from `../opus-14-3-h6-budget/src/`.
- `src/t1_satzp.cpp` — fast C++ checker combining `T1` (`kappa0max = (11,12,14,12)`)
  with `Satz P (P-a)` through `(P-e)`.
- `src/intersect_kmc_det.py` — deterministic intersection with `UC1` (`n = 1`)
  and `KMC` (`n >= 2`), asserting exact `(theta, n, delta)` alignment per mask ID.
- `run.sh` — POSIX shell runner. Unsets `PIP_TARGET` and `PYTHONPATH`, runs
  Python with `-I -B`, writes **only** to a temporary directory (`mktemp -d`),
  runs at most 2 parallel jobs, compares all outputs byte-for-byte with `ref/`,
  and executes 7 falsified counter-tests.

## Running

```sh
taskset -c 0,1 sh erkundung/char2-allgemein/antigravity-14-3-h6-u-eins-zwei-rest/run.sh
```

Requires only `sh`, `g++` (or `$CXX`), `python3` (standard library only), `cmp`,
`grep`, `sed`, `mktemp`. No `pip`.
