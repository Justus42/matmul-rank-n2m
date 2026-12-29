# opus-14-3-h6-fall-zwei

Programs for the report `../opus-14-3-h6-fall-zwei.md` (order `opus-14-3-h6-fall-zwei`).

- `src/kzero.py`: random sampler of inactive models for Fall I, k = 0 (K = K_loc + <r_alpha>,
  relation colour 0, checks as `../opus-14-3-h6-r-alpha/src/ralpha.py`). A sampler: it shows that
  models exist and excludes nothing. `MODE=target` (for r = 2) puts r_alpha0 into L_1 cap L_2.
  `CHECK=file` re-checks stored models. `NOK4=1` drops K4 (falsified condition).
- `src/tobrent.py`: turns sampled models into model lines for `brent_n` (j = 13, one slot z outside
  X_in, all slot positions allowed by Hilfssatz 1).
- `src/brent_n.cpp`: the Brent test of `../opus-14-3-h6-saettigt/src/brent.cpp`, generalised to any
  number of inactives and dim Q <= 8 (`QD`); `run.sh` checks that it equals the original on the
  saturated models.
- `src/fall2.py`: Fall II, j = 13, slackS = 0 (row (12,1,1,II,13)): inactive models with K = K_loc and
  the extra value s1 = w_{P1} (Lemma Z2 of the report), over the supports of stage A. `NA`, `WMIN`
  falsify conditions; `CAP` sets the Hilfssatz 1 bound.
- `src/control_f2.py`: positive control of the relation test with s1.
- `src/register.py`: remainder register (Lemma F (i) with k = 0, Lemma P, fall2).

Run: `sh run.sh` (return code 0 iff all checks pass; at most two jobs at a time; writes only into a
temporary directory `OUT`, default `mktemp -d`). Needs python3 (standard library only), g++ (or
`$CXX`), cmp, awk, sed, sort, uniq and sha256sum. No pip install; Python runs with `-I -B`.
It reads the supports and `stage_bc.py`, `brent.cpp` from `../opus-14-3-h6-saettigt/`, the support
file `ref/A12_13.txt`, the register and `ralpha.py`, `common.py` from `../opus-14-3-h6-r-alpha/`.

`ref/models_10_0_2.txt` holds 77 models for (10,0,2,I,13): 75 from runs of a predecessor of
`kzero.py` (the same target procedure, with a time limit instead of a trial count; seeds 1, 2, 3) and the two models of
`MODE=target TRIALS=3000000 SEED=1`. `run.sh` re-checks every one of them (`CHECK=`) and reproduces
the seed-1 run byte for byte.

Not in `run.sh` (reference in `ref/`, below 30 minutes):

```
SAT=../opus-14-3-h6-saettigt/ref
CAP=12 python3 -I -B src/fall2.py $SAT/A9.txt > m1.txt 2> e1.err &
CAP=12 python3 -I -B src/fall2.py $SAT/A10.txt $SAT/A11.txt ../opus-14-3-h6-r-alpha/ref/A12_13.txt > m2.txt 2> e2.err
wait; cat e1.err e2.err > ref/fall2_nocap.err   # m1.txt, m2.txt stay empty (no model)
```

SHA-256 sums of sources and references: `SHA256SUMS` (checked by `run.sh`).
