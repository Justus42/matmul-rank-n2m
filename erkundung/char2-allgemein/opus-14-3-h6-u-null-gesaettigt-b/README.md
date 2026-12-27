# opus-14-3-h6-u-null-gesaettigt

Programs for the report `../opus-14-3-h6-u-null-gesaettigt.md`: the saturated rest
situations of the non-binary H6 at u = 0 (profile 14.3, pi' = 2).

- `src/stage_a.cpp`: stage A (supports of the group relation M), unchanged from
  `../opus-14-3-h6-u-null-rest/src/stage_a.cpp`.
- `src/stage_bc13.py`: all inactive models with exactly one point relation for
  rho' = 1, kappa0 = 13 (s = 0: j = 14; s = 1: j = 13). With `NIN=12 RHO=0 SUML=11` it is
  stage B/C of `../opus-14-3-h6-saettigt`.
- `src/zslots.cpp`, `src/zslots.py`: model independent z-test with slots.
- `src/estimate_k11.py`, `src/model.py`, `src/common.py`: random sample for the size
  of the model list at rho' = 0, kappa0 = 11 without group relation.

Run: `sh run.sh` (return code 0 iff all checks pass; at most two jobs at a time; writes
only into a temporary directory `OUT`, default `mktemp -d`). `FULL=1 sh run.sh` also runs
s = 1 for the supports m = 10 and m = 11. Needs python3 (standard library only), a C++
compiler (`g++` or `$CXX`), cmp and grep. No pip install; `PIP_TARGET` and `PYTHONPATH`
are unset, Python runs with `-I -B`.

The checker compares the output with `ref/` itself; `run.sh` prints one OK/FAIL line per
check. SHA-256 of the reference files: see `ref/SHA256SUMS`.
