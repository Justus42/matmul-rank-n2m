# antigravity-14-3-h6-rho-null

Outside the stages, unverified, no status.

Reproducible verifier programs for non-binary H6 in profile 14.3 (`pi' = 2`),
case `u = 1, rho' = 0, kappa0 <= 11` (`need = 7` active Omega), covering all
four remaining registers directly across **all** `delta` types (no `S_3` shortcut,
no magic profile tables):

1. `u = 1, theta = 3, n = 3` (`702` masks, `234` per `delta in {122,212,221}`):
   **completely excluded (`0 / 702`)** by the strengthened `KMC-f` inequality:
   `A (x) C0 <= U_C + (Delta_f cap A (x) C0) + A (x) f(Delta cap A (x) C0)`.
2. `u = 1, theta = 3, n = 2` (`10,260` masks, `3,420` per `delta in {122,212,221}`):
   - `KMC-f` reduces `3,420 -> 2,772` per `delta`, forcing `dim J = 1` and
     `C0 = C` (`dim C = 3`, `dim(A (x) C) = 9`, `dim U_C <= 5`) in **all** survivors.
   - `UC1 + UC2 + (C <= N) + UC3` (fixpoint, `need = 7`) then excludes **all**
     remaining masks (**`0 / 10,260`**; even without `C <= N`, `UC3` alone yields `0`).
3. `u = 1, theta = 3, n = 1` (`2,484` masks, `828` per `delta in {122,212,221}`):
   `T3` (`UC1 + UC2 + UC3 + C <= N + F-rank`) with exact `Satz P` selections
   and `need = 7` reduces `2,484 -> 2,268` (`756` per `delta`) and collapses **all**
   surviving patterns to the single tuple `(k, v, dim U_C) = (0, 3, 5)`.
4. `u = 1, theta = 2, n = 1` (`828` masks):
   `828` survive `T3 + Satz P` (`delta in {022,202,220}`: `84` each, all patterns;
   `delta in {112,121,211}`: `192` each, `(1,4,1)` eliminated and `(0,4,2),(2,3,3),(3,3,2)`
   reduced to `144` each).

## Files

- `src/feed_rho0_raw.py` — streams all `rho' = 0` budget profiles (`gap_c in {0,1}`
  in every colour) and masks from `../opus-14-3-h6-budget/src/` (read-only),
  pre-filtered only by standard `KMC` (`n >= 2`) or `UC1` (`n = 1`).
- `src/rho0_satzp.hpp` — shared exact `Satz P (P-a..P-e)` maximal-selection
  collector using 128-bit key masks.
- `src/kmcf_n23.cpp` — exact `KMC-f` verifier for `n in {2, 3}` with strict
  back-substituted RREF and Zassenhaus subspace intersection.
- `src/uc123_n2.cpp` — exact `UC1 + UC2 + (C <= N) + UC3` fixpoint verifier for
  `u = 1, theta = 3, n = 2` (`dim J = 1, C0 = C`).
- `src/t3_satzp_n1.cpp` — exact `T3` verifier for `u = 1, n = 1` with `Satz P`
  selections and `need = 7`.
- `src/verify_indep_py.py` — independent pure-Python strict-RREF certificate
  verifier for `n = 3` (`KMC-f`) and `n = 2` (`id = 4`, `UC3` dropping 7/8 keys).
- `run.sh` — POSIX shell runner. Unsets `PIP_TARGET` and `PYTHONPATH`, runs
  Python with `-I -B`, writes **only** to a temporary `mktemp -d` directory,
  runs at most 2 parallel jobs, checks all outputs byte-for-byte against `ref/`,
  and executes 6 falsified counter-tests.

## Running

```sh
taskset -c 0,1 sh erkundung/char2-allgemein/antigravity-14-3-h6-rho-null/run.sh
```

Requires only `sh`, `g++` (or `$CXX`), `python3` (standard library only), `cmp`,
`grep`, `sed`, `mktemp`. No `pip`.
