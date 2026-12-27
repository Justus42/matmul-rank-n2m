# antigravity-14-3-h6-n-eins

Outside the stages, unverified, no status.

Reproducible verifier programs for non-binary H6 in profile 14.3 (`pi' = 2`):

1. **`u = 1, rho' = 0, kappa0 <= 11, n = 1`** (coupled image-space lift from H5NB §5 adapted to H6: `beta = 25, |Omega| = 18`, single Y-reference, `alive` filter with `need = 7` + `is_ref` + `UC1`, `normal-cover`, and exact Brent image inclusion with `uint64_t` `tensAh64`):
   - `theta = 3, n = 1` (`2,484` `UC1` inputs / `2,268` after `T3 + Satz P`):
     **completely eliminated (`0 / 2,484`, `lim = 0`)** across all three `delta in {122, 212, 221}`.
     The Brent image check alone drives this elimination (`--no-brent` leaves `756` spurious survivors for `delta = 122`).
   - `theta = 2, n = 1, delta in {112, 121, 211}` (`576` surviving masks, `lim = 0`):
     `(0, 4, 2)`, `(2, 3, 3)`, `(3, 3, 2)` are **completely eliminated (`0`)**; `(1, 3, 4)` shrinks `192 -> 144` per `delta`. Only `(0, 3, 5): 192` and `(1, 3, 4): 144` remain per `delta` (no `h = 6`, no `k >= 2`).
   - `theta = 2, n = 1, delta in {022, 202, 220}` (`252` surviving masks, `--max-exam 5000`):
     `(0, 4, 2)` and `(3, 3, 2)` are **completely eliminated (`0`, `lim = 0`)**; `(0, 3, 5)` and `(1, 3, 4)` survive (`84` each, `lim = 0`); `(1, 4, 1)` and `(2, 3, 3)` hit the `5,000`-lift limit (`lim = 84` each) and are kept conservatively.

2. **`u = 0, n = 2` (`465` masks) and `u = 0, n = 1` (`126` masks)** across all `rho' in {0, 1, 2}` budget profiles (exact per-colour `Satz P` where `gap_c <= 1`, per-profile `need = 17 - kappa_max(rho')`):
   - `u = 0, n = 2` (`V_vis = C` verified on all `465` masks):
     - `KMC-f + Satz P` (no `D1`): **`465 -> 174`** (`62.6%` eliminated; `rho' = 0` alone gives the same `174`).
     - `KMC-f + Satz P + D1` (mandatory plane `f` through `P, Q`, depending on `H5 §5` / `H5NB §3`): **`465 -> 72`** (`84.5%` eliminated; **`P = Q` completely empty: `0 / 225`**!).
     - `UC1-UC3 + D1` on `dim J = 1`: **`72 -> 36`** (`skipped_uc = 0`; `dim J = 0` remains open for all `72`).
   - `u = 0, n = 1` (`126` masks):
     - `T3 + Satz P` (no `D1`): `(1, 4, 1)` shrinks **`90 -> 54`** (all `126` masks survive).
     - `T3 + Satz P + D1`: `(0, 4, 2)` shrinks **`126 -> 36`**, `(1, 4, 1)` shrinks **`90 -> 24`** (both `0` at `P = Q`).

## Files

- `src/satzp_h6.hpp` — shared exact `Satz P` DFS collector for `u = 0, 1` with per-colour `gap_c <= 1` guard and Pareto domination.
- `src/feed_u1_n1.py` — streams `u = 1, rho' = 0, n = 1` masks with Y-ref keils (`wval(Sb[0], c, 1)`).
- `src/feed_u0.py` — streams `u = 0, n = 2` and `n = 1` masks with all `rho' in {0, 1, 2}` budget profiles.
- `src/coupled_u1_n1.cpp` — exact coupled image-space lift verifier (with `tensAh64`) and counter-test flags.
- `src/u0_n2.cpp` — exact `KMC-f + Satz P` (+ optional `--d1`, `--only-dj1`) verifier for `u = 0, n = 2`.
- `src/u0_n1.cpp` — exact `T3 + Satz P` (+ optional `--d1`) verifier for `u = 0, n = 1`.
- `src/verify_indep_py.py` — independent pure-Python strict-RREF certificate verifier (`u = 0, n = 2` `id = 0` and `id = 411`, and `u = 1, theta = 3, delta = 122, id = 0` Brent failure `tau_miss = 4`).
- `run.sh` — POSIX runner (`unset PIP_TARGET PYTHONPATH`, `python3 -I -B`, `mktemp -d`, max 2 parallel jobs, bytewise `cmp` against `ref/`, and 6 falsified counter-tests).

## Running

```sh
taskset -c 0,1 sh erkundung/char2-allgemein/antigravity-14-3-h6-n-eins/run.sh
```
