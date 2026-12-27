# opus-14-3-h6-u-null-rest

Programs for the report `../opus-14-3-h6-u-null-rest.md`: the rest of the non-binary H6
at u = 0 (profile 14.3, pi' = 2). Computed here: the saturated situation with one missing
pure path (rho' = 0, kappa0 = 12, s_* = 1, j = 13, b = 24, Y points P < Q), and the budget
rows at u = 0 (occurrence of rho' >= 1).

Run: `sh run.sh` (return code 0 on success; at most two jobs at a time; about 8 minutes
on two cores). Needs python3 (standard library only) and a C++ compiler (`g++`, or set
`CXX`). No pip install; `PIP_TARGET` and `PYTHONPATH` are unset, Python runs with
`-I -B`. `FULL=1 sh run.sh` adds the Brent test for all 61 914 models (62 parts of 1000
model lines, two jobs at a time, every job below 10 minutes, a few hours on two cores).

Files in `src/`:

- `common.py`, `model.py`: unchanged copies from `../opus-14-3-h6-saettigt/src/`.
- `stage_a.cpp`: copy of stage A of `../opus-14-3-h6-saettigt/src/` with the limit
  sum_c n_c <= LIM as third argument (here 12).
- `stage_bc1.py`: stage B/C for s_* = 1: twelve lines, local codes with
  sum_c dim L_c = 12 (one or two further local words), checks dim X_in = 13, no zero
  right, directness (beta_in = 24), K4, f1.
- `brent1.cpp`: the width-zero Brent test with labels for s_* = 1. X = X_in + <z>, the
  missing pure path p_* (x) z in group (c_*, p_*), all 21 placements. Usage
  `brent1 models1.txt TARGET START STEP [PLACEMENT [LO HI]]`. Production mode
  PLACEMENT = -3: first the in-projection (Q_in, z put into every B_c, target 3,
  independent of the placement); on its survivors the full test for every placement:
  z-pre-test (model independent, over zbar in F2^4), then the flat lattice search on the
  subspaces X_in^4 + <zbar>. Output per case
  `line m support PQ ytype in-result placements flats`, placements = 21 letters
  (z: z-pre-test excludes, x: flat lattice excludes, F: not excluded).
  PLACEMENT 0..20 tests one placement directly (TARGET < 5 switches the z-pre-test off).
- `brent_ref1.py`: independent Python reference: full 56-bit search of the flat lattice,
  no in-projection, no z-pre-test, no splitting by zbar.
- `refcheck.py`: compares `brent1` (production mode) with `brent_ref1.py` on fixed models.
- `summary1.py`: counts per weight m, the verdict line, SHA-256 of all sorted lines.
- `zpre_ref.py`: independent Python version of the z-pre-test (model independent).
- `rows_u0.py`: budget rows at u = 0 (row logic imported read-only from
  `../opus-14-3-h6-budget/src/budget.py`): colour gaps, rho' bound, kappa0max.

Reference outputs in `ref/` (SHA-256):

```
e2f74f3c6b9291612949ee7f3022a494f14a5a00624238beab95fa23602e15d8  ref/e1.sample.summary.txt
c7e31a899cfad6441127e36bd77c62f119ef345e0d2b89c08af8037dfa69358c  ref/e1.summary.txt
a360e94ad81d72ef37ef40de36f901087f114e9fced6fd4a97fe3967d4389931  ref/models1.sha256
b0ccf8be905c8fcdb9c39af2c91e0dc946002326c8dd2145345be13b7ee69956  ref/rows_u0.txt
d01882e8f7b3d70d8b536325db9a954fdb80519c8c9a0ba628cd824b472d1f6d  ref/stage_a.txt
52810ed45d006fcc8a86976f3c81b9b0d1d4144c882c05a1c2c27f6a71304c9b  ref/stage_bc1.txt
7a68f129c2b667bef39f4df9da3cb9bf0aa10a1b6eccf03e84977d0d62e76974  ref/zpre.txt
```

`run.sh` checks stage A (counts; the supports are byte-identical to
`../opus-14-3-h6-saettigt/ref/A*.txt`), stage B/C (counts, SHA-256 of the model file),
the budget rows at u = 0, the Brent test on the models with running number = 0 mod 100
(`e1.sample.summary.txt`, with the SHA-256 of all sorted output lines), the agreement of
the Python reference with the C++ program on the models 0, 30000 and 50000, and with
FULL=1 the Brent test on all models (`e1.summary.txt`).

Falsified counter-checks in `run.sh`:
(a) "even the weakened target span three is never reached" must be refuted: C++ and
Python both find solutions on fixed cases and agree case by case;
(b) a reference summary claiming a surviving instance must be detected by `cmp`;
(c) "the in-projection alone excludes every instance" must be refuted by the sample;
(d) "the z-pre-test alone excludes every placement of the survivors" must be refuted.

`ref/e1.summary.txt` was computed with the same `brent1.cpp` test code in parts of index
ranges (production mode), not by the FULL=1 path of `run.sh` as a whole; the summary
does not depend on the partition (sorted lines, SHA-256).
