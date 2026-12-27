# antigravity-m15-qm-d-zwei

Reproducible verification suite for the six `15.10, D = 2` Qm rows of `<3,2,15>` over `F_2` (`nr 26, 28, 30, 34, 36, 38`).

## Run

```sh
PYTHONSAFEPATH=1 taskset -c 0,1 sh run.sh
```

- POSIX `sh` with `set -eu`, `LC_ALL=C`, `PYTHONSAFEPATH=1`, `mktemp`, `python3 -I`, `g++ -O2 -std=c++17`.
- Compiles into a temporary directory, runs all checks and four intentionally falsified counterchecks (each must exit with code `7`), and diffs output against `ref/expected.txt`.
- Returns exit code `0` and prints `REFERENCE_MATCH_OK` on exact match.

## Files

- `src/qm_d2_tables.cpp`: Full enumeration of all `1395` `Q`-spaces (`11` orbits) and `573 163` tables `T` (`c = 4, h = 6, K_0 = 0, dim K_1 = 1, B* >= 25`), dumping all `295` `u = 1` pairs (`127` tables) and `404` `u = 0` tables.
- `src/qm_d2_satz_r.cpp`: Universal `Satz R` check `Dmax + S_0 + (29 - u - P_b) >= 45` (with exact `Gamma` subspace `O_0^Gamma` for `u = 1`) on all `295` `u = 1` pairs and all `404` `u = 0` tables. Countercheck `--false-r4-44` (exit `7`).
- `src/qm_d2_theta.cpp`: Complete `ThetaEnum` + `Q`-form filter + `Satz R` on `nr 38` (`B* = 28`: `544` classes; `B* = 27` triple: `8288 (2,4,0)`, `8288 (2,4,4)` with `3657` classes, `96 (4,2,2)` with `2067` classes) and `nr 30` (`B* = 28`: `544` classes, no-`Y` bound). Counterchecks `--false-r4-44` and `--false-no-q` (exit `7`).
- `src/qm_d2_qfilter.py`: Independent Python verifier (no shared code with C++) for:
  - `dim(B_alt)` and `dim_{F_8}(B_alt cap K(v))` dichotomy (`B* >= 27` vs `B* <= 26`) plus polar rank `3` of `c_* x G_4` on all `18` `B* = 26` pairs;
  - `Q`-form filter excluding `nr 38, B* = 27, (27,0,1)` (`4/4` tables, `18/18` pairs) and `nr 30, B* = 27, (27,0,2)` (`53/53` tables, no-`Y` bound);
  - `GL_2(<e_1,e_2>)` orbit check `96 -> {96, 4128, 4192}`;
  - brute-force orbit coverage check of `ThetaEnum` for `T_0 = 8288` (`20521`) and `T_0 = 96` (`252963`).
  - Countercheck `--false-drop-q` (exit `7`).
- `ref/expected.txt`: Reference output.
