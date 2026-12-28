# antigravity-14-3-h6-endrest

Outside the stages, unverified, no status.

Reproducible verifier programs for non-binary H6 in profile 14.3 (`pi' = 2`):

1. **Part 1 — `u = 1, rho' = 0, kappa0 <= 11, theta = 2, n = 1` (zero search limit):**
   - Exact `GL3(F2)` orbit canonicalization (6 orbits per `delta in {022, 202, 220}`, 18 orbits per `delta in {112, 121, 211}`), stabilizer deduplication of `Satz P` selections and `(U_C, fx_mask)` states, and the exact pure-width projection reduction (`T <= S_pure_all` and `span_p(p x (T cap R_p)) == A x T`, with no assumption that `U_C` is pure).
   - `(1, 4, 1)` and `(2, 3, 3)` are **completely eliminated (`0 / 108`, `lim = 0`)** on each of `delta in {022, 202, 220}` without `u1-d1` and without any search limit.
   - Across all six `theta = 2` types of `u = 1, n = 1`, **every `h = 6` and every `k >= 2` pattern is now `0` (`lim = 0`)**. Only `(0, 3, 5)` and `(1, 3, 4)` remain (`84` each per `delta in {022, 202, 220}`; `192` and `144` per `delta in {112, 121, 211}`).

2. **Part 2 — Independent verification of `D1` (`f(U) = N => A x C <= U_C + Delta_f`) for H6:**
   - Unconditional proof for `u = 0` (every plane `f` through both Y-references `P, Q`): `V = B + <Pi(b_Y1), Pi(b_Y2)>` gives `f(D_c) = f(B_c)`; `tau(E) <= R` yields `W_out = f(B_0) + f(B_1) + f(B_2) = X`; linearity of the wedge sum on `Pi(R)` gives pure-path alignment `r ^ E(w) = 0`; hence `U <= A x f(U)` and `f(U) = N`. Intersecting `KM.1` (`A x N <= U + Delta_f`) with `A x C` (using `C <= N` and `Delta_f <= A x C`) yields `D1`.
   - Same proof applies at `u = 1` for the unique plane `f = <Q_0, Q_1>^perp` whenever `P in <Q_0, Q_1>`.
   - Independent Python check (`src/verify_d1_h6.py`) verifies pure-path alignment, the `pi_{f, W_out}` identity, an explicit countermodel when `f(P) = 0, f(Q) = 1`, `u = 0, n = 2` mask `id = 411`, and the `u = 1` bonus planes.

3. **Part 3 — Coupled image-space lift for `u = 0` (`|Omega| = 17`, `beta = 25`, two Y-references, unconditional `D1`):**
   - **`u = 0, n = 1` (`126` masks, `rho' in {0, 1, 2}`, zero search limit):**
     Verified explicitly on `delta = 022` (4 orbits) and `delta = 112` (8 orbits), with exact colour-permutation symmetry verified across `{022, 202, 220}` and `{112, 121, 211}` (`src/verify_color_sym.py`).
     - All `h = 6` patterns are eliminated (`0`, `lim = 0`): `(0, 4, 2): 126 -> 0`, `(1, 4, 1): 90 -> 0`, `(2, 4, 0): 0`.
     - `(2, 3, 3): 126 -> 36` (`0 / 54` at `P = Q`, `36 / 72` at `P != Q`, `lim = 0`).
     - `(0, 3, 5)` and `(1, 3, 4)` survive on all `126` masks (`lim = 0`).
   - **`u = 0, n = 2` (`465` masks, `rho' in {0, 1, 2}`):**
     - `P = Q` (`225` masks): **`0`** unconditionally via `D1`.
     - `dim J = 0` (`src/u0_n2_dj0_uc1.cpp`, `UC1 + D1`, `--max-exam 5000000`): **`72 -> 36`** (`lim = 0` on all `36` eliminated masks; `34 / 36` survivors hit with `lim = 0`, `id = 144, 349` hit `5M` and are colour permutations of confirmed survivor `id = 299`).
     - `dim J = 1` (`src/coupled_u0_n2.cpp`, `h = 6, d = 3, v = 3`):
       - `delta in {022, 202, 220}` (`max_exam = 0`): **`0 / 84` (`lim = 0`)**.
       - `delta in {112, 121, 211}` (`max_exam = 50000`): `0` passing hits, `lim = 24` (`8` per `delta`).

## Files

- `src/part1_u1_022_nolim.cpp` — zero-limit coupled lift for `u = 1, theta = 2, n = 1` with `GL3(F2)` canonicalization and exact pure-width projection reduction.
- `src/verify_d1_h6.py` — independent verification of `D1` for H6 (`u = 0` and `u = 1` bonus planes) plus sharpness countermodel (`f(P)=0, f(Q)=1`).
- `src/verify_indep_endrest.py` — independent pure-Python check of the exact pure-width projection lemma (plus explicit counterexample disproving the false `is_uc_pure(U_C)` shortcut), Y-ref keil alignment for `u = 0, n = 1, 2`, and `F2^6` pure 1-dim count.
- `src/verify_color_sym.py` — exact colour-permutation symmetry check across `{022, 202, 220}` and `{112, 121, 211}`.
- `src/feed_u0_full.py` — streams `u = 0, n = 1` and `n = 2` masks with exact Y-ref keils for both Y-references.
- `src/coupled_u0_n1.cpp` — exact coupled image-space lift for `u = 0, n = 1` (`|Omega| = 17`, two Y-refs, `D1`).
- `src/coupled_u0_n2.cpp` — exact coupled image-space lift for `u = 0, n = 2, dim J = 1` (`h = 6, d = 3, v = 3`) with `(U_C, fx_mask, need)` deduplication.
- `src/u0_n2_dj0_uc1.cpp` — exact `UC1 + D1` checker for `u = 0, n = 2, dim J = 0` (`d = 4, A x C = F2^12`).
- `run.sh` — POSIX runner (`unset PIP_TARGET PYTHONPATH`, `python3 -I -B`, `mktemp -d`, max 2 parallel jobs, bytewise `cmp` against `ref/`, and counter-checks including falsified conditions).

## Running

```sh
taskset -c 0,1 sh erkundung/char2-allgemein/antigravity-14-3-h6-endrest/run.sh
```

Verified straight-through run on 2 cores: exit code `0`, wall time `7m20.612s` (`12m39.880s` user, `0m4.181s` sys).
