# opus-14-3-h6-u-null-gesaettigt: programs

Outside the stages, unchecked, no status. The report is
`../opus-14-3-h6-u-null-gesaettigt.md`.

## What it computes

Profile 14.3 (pi' = 2), H6 at u = 0, saturated situations with one point relation
(rho' = 1) and kappa0 = 13: all inactive models, both for j = 14 (every pure path
present) and j = 13 (one pure path missing).

1. Stage A (`src/stage_a.cpp`, copy of `../opus-14-3-h6-u-null-rest/src/stage_a.cpp`):
   supports of the unique group relation M of weights 9, 10, 11, with the limit
   sum_c n_c <= 14. The output must equal `../opus-14-3-h6-saettigt/ref/A*.txt`.
2. Stages B/C (`src/stage_bcg.py`, `src/model_g.py`): extension to 13 lines,
   local codes, inactive-model check (zero lines, point relations, direct sum,
   K4, f1, saturation).
   - Mode `rho1` (j = 14) and `rho1s` (j = 13) use the two-colour filter
     dim(L_c' cap L_c'') >= 4 (environment variable `TWOCOL`, default 4).
   - Mode `rho1full` (j = 14) checks every candidate in full, without the filter.
   - Mode `rho0` is the earlier search for rho' = 0, kappa0 = 12. It is used only as
     counter-check (a).
3. `src/control.py`: positive controls (a synthetic point relation is detected; column
   types of [14,2,>=9] codes).
4. `src/plane_check.py`: plane form of K4 against the direct check on random candidates.

`src/common.py` is an identical copy of the file of the same name of the
earlier report `opus-14-3-h6-saettigt`. `src/gf2.py` holds GF(2) linear algebra.

## Run

    sh run.sh

- Needs python3 (standard library only), a C++ compiler (`g++` or `$CXX`), cmp, awk.
  No pip install. `PIP_TARGET` and `PYTHONPATH` are unset.
- At most two jobs run at a time. Return code 0 means that all checks passed.
- The script compares its outputs in `build/` with `ref/`. A reviewer should also
  compare them by hand, for example `diff build/bc.txt ref/bc.txt`.

Deliberately falsified counter-checks:

- (a) "the enumeration finds no model at all": mode rho0 must find the models of the
  earlier report.
- (b) "dimension two never occurs": filter bound 2 must leave candidates.
- (c) a tampered reference must be detected.
- (d) the plane form must agree with the direct K4 check.

## Reference outputs (SHA-256)

    d67e09a149d8d0812fc804a6ada23533994c0c26cfee794f3f59ea53aaeca192  bc.txt
    267aaadb4c559fc7c504606995d4a06e0034a296115b1f343627d87f0a275c53  control.txt
    c12b97083660b133372ccf84b4ea66aba840aad1a532d5b67ce7bd923d94a518  full.txt
    61c06aec903934175f31447f04fdfbf31c54e94f8b4e1ebd0346808740da51fa  plane.txt
    8f1204637dac2225798a9310fccd12930af8bb0505292c9d35fc4a8d954a4334  stage_a.txt

## Probe run

`taskset -c 0,1 sh run.sh` (two cores), 27.12.2026: every check `OK`, last line
`run.sh: all checks passed`, return code 0, wall time 935 s. The first run, before
`ref/` was filled, took 794 s.
