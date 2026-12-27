# opus-14-3-h6-punktrelation

Programs for the report `../opus-14-3-h6-punktrelation.md` (H6 at u = 0, profile 14.3:
point relation and K4).

- `src/f2.py`, `src/inactive.py`: linear algebra over F2; inactive models (oriented lines and
  local codes), per-colour point relations, total relations, K4 defect, local K4 criterion.
- `src/twolines.py`: point-line step of Satz 1 and the counts for the open cases (B) and (C).
- `src/lemma_check.py`: random check of Lemma L and Lemma W with a positive control.
- `src/k13_reanalyse.py`: re-analysis of the kappa0 = 13 candidates of
  `../opus-14-3-h6-u-null-gesaettigt-b` that are counted there as "exactly one relation".

Run: `sh run.sh` (return code 0 iff all checks pass; at most two jobs at a time; writes only
into `OUT`, default `mktemp -d`). `FULL=1 sh run.sh` also re-analyses s = 1, m = 9 (long).
Needs python3 (standard library only), a C++ compiler (`g++` or `$CXX`), sed, cmp, grep.
No pip install; `PIP_TARGET` and `PYTHONPATH` are unset, Python runs with `-I -B`.
`run.sh` reads `stage_a.cpp`, `stage_bc13.py`, `common.py` and two reference files from
`../opus-14-3-h6-u-null-gesaettigt-b/` and changes nothing there; the two patched copies of
`stage_bc13.py` are written into `OUT`.

The checker compares the output with `ref/` itself. SHA-256 of the reference files:
`ref/SHA256SUMS`.
