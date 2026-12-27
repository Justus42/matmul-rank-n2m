# opus-14-3-h6-punktrelation-rest

Programs for the report `../opus-14-3-h6-punktrelation-rest.md` (H6 at u = 0, profile 14.3:
rho' = 1, kappa0 = 12, ker T = 0, the remaining cases (B), (C) and j = 13).

- `src/colsearch.py`: exhaustive search over column configurations (colour-0 data up to
  GL3(F2), span assignments for the colour-1 and colour-2 groups, maximal type set).
  Usage: `colsearch.py j dimL0 [relmin=K] [budget+K] [part=i/n] [noDI]`; the options
  falsify a condition (`relmin`, `budget+`, `noDI`) or split the run (`part`).
  Output: one statistics line, then one line `T (key, types)` per survivor (at most 200).
- `src/verify.py`: `verify.py di SEED N` compares the tensor test for D-injectivity with a
  brute force over all 512 linear maps of F2^3; `verify.py surv FILE BUDGET RELMIN`
  re-checks the survivor lines of a colsearch output with the brute-force test and an
  independent span computation.

Run: `sh run.sh` (return code 0 iff all checks pass; at most two jobs at a time; writes only
into `OUT`, default `mktemp -d`). Needs python3 (standard library only), cmp, grep, sed.
No pip install; `PIP_TARGET` and `PYTHONPATH` are unset, Python runs with `-I -B`.

The checker compares the output with `ref/` itself. SHA-256 of the reference files:
`ref/SHA256SUMS`.
