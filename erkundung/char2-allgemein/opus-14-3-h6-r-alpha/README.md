# opus-14-3-h6-r-alpha

Programs for the report `../opus-14-3-h6-r-alpha.md` (order `opus-14-3-h6-r-alpha`).

- `src/stage_bc13_fix.py`: corrected copy of
  `../opus-14-3-h6-u-null-gesaettigt-b/src/stage_bc13.py` (stage B/C for rho' = 1,
  kappa0 = 13). Changes: canonical normal form modulo K (all pivot bits of the fully reduced K
  cleared) and the point relation counted per colour. `BUGGY=1` restores the old behaviour,
  `PARTS`/`PART` split the completions, `CAP` sets the Hilfssatz 1 bound. The old files in
  `../opus-14-3-h6-u-null-gesaettigt-b/` are unchanged.
- `src/ralpha.py`: inactive models in A (x) X_in with the exact kernel
  K = K_loc + <r_alpha> (OGL Lemma K) for Fall I, slackS = 0, k = 1. For `R=0` this is
  stage B/C with K = K_loc (second implementation, also used for kappa0 = 13).
- `src/control.py`: positive control of the relation test (seven inactives, K spanned by the
  three r_alpha).
- `src/register.py`: remainder register (Lemma F and the model runs).
- `src/stage_a.cpp`, `src/common.py`: copied unchanged from
  `../opus-14-3-h6-u-null-gesaettigt-b/src/`.

Run: `sh run.sh` (return code 0 iff all checks pass; at most two jobs at a time; writes only
into a temporary directory `OUT`, default `mktemp -d`). Needs python3 (standard library only),
g++ (or `$CXX`), cmp, grep, sed, awk and sha256sum. No pip install; Python runs with `-I -B`.
It reads the supports from `../opus-14-3-h6-saettigt/ref/`, the old statistics from
`../opus-14-3-h6-u-null-gesaettigt-b/ref/` and the old register from `../opus-14-3-h6-slot/ref/`.

Not in `run.sh` (each block below 30 minutes, references in `ref/`):

```
SAT=../opus-14-3-h6-saettigt/ref
python3 -I -B src/stage_bc13_fix.py 1 $SAT/A9.txt  > m.txt 2> ref/full_fix_1_9.err        # s = 1, m = 9
PARTS=2 PART=0 python3 -I -B src/stage_bc13_fix.py 1 $SAT/A10.txt > m.txt 2> ref/full_fix_1_10_p0.err
PARTS=2 PART=1 python3 -I -B src/stage_bc13_fix.py 1 $SAT/A10.txt > m.txt 2> ref/full_fix_1_10_p1.err
NOFILTER=1 NIN=12 R=0 J=12 python3 -I -B src/ralpha.py $SAT/A9.txt  > m.txt 2> ref/full_nofilter_k12_r0_9.err
NOFILTER=1 NIN=12 R=0 J=12 python3 -I -B src/ralpha.py $SAT/A10.txt > m.txt 2> ref/full_nofilter_k12_r0_10.err
NOFILTER=1 NIN=12 R=0 J=12 python3 -I -B src/ralpha.py $SAT/A11.txt > m.txt 2> ref/full_nofilter_k12_r0_11.err
NOFILTER=1 NIN=12 R=0 J=12 python3 -I -B src/ralpha.py ref/A12_13.txt > m.txt 2> ref/full_nofilter_k12_r0_12.err   # also in run.sh
g++ -O2 -o stage_a src/stage_a.cpp && ./stage_a 12 ref/A12_13.txt 13      # about 20 min: the 90 supports with m = 12
NIN=13 R=0 J=14 python3 -I -B src/ralpha.py $SAT/A10.txt > m.txt 2> ref/full_r13_0_10.err
NIN=13 R=0 J=13 python3 -I -B src/ralpha.py $SAT/A11.txt > m.txt 2> ref/full_r13_1_11.err
```

Each of these runs writes no model (`m.txt` stays empty). SHA-256 sums of sources and
references: `SHA256SUMS` (checked by `run.sh`).
