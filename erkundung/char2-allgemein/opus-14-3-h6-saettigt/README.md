# opus-14-3-h6-saettigt

Programs for the report `../opus-14-3-h6-saettigt.md`: the saturated H6 situation
at u = 0 (profile 14.3, pi' = 2, rho' = 0, kappa0 = 12, s_* = 0). All inactive models are
enumerated, then the width-zero Brent test with labels is run on every model.

Run: `sh run.sh` (return code 0 on success; two parallel jobs at most; about
20 minutes on two cores). Needs python3 (standard library only) and a C++
compiler (`g++`, or set `CXX`). No pip install; `PIP_TARGET` and `PYTHONPATH` are
unset, Python runs with `-I -B`. `FULL=1 sh run.sh` adds the Brent test at two
different Y points for all models (32 parts, two jobs at a time, every job well
below 30 minutes, about 80 minutes in total on two cores).

Files in `src/`:

- `common.py`: points of F2^3, GL3(F2), the 42 oriented lines (p, q, p+q), the
  1008 transformations of GL3(F2) x S3 on them.
- `model.py`: an inactive model (twelve oriented lines, local codes L_c),
  X = F2^24 / K with K = (L_0, 0) + (0, L_1) + diag(L_2), and the checks
  (no zero right, B^E direct, K4, f1).
- `stage_a.cpp`: stage A, supports of the unique group relation M (weight 9 to 12),
  canonical under GL3(F2) x S3. Usage `stage_a m outfile`.
- `stage_bc.py`: stage B/C, completion of every support to twelve lines (modulo
  its stabiliser) and the local codes; writes one model per line.
- `betas.py`: colour data beta_c, w_c of all models.
- `brent.cpp`: stage E, the width-zero Brent test with labels. For every key
  (p, q; t) the label system is solved and its graph {(u, e)} (Y rights u, Brent
  vector e in Q = E / (B^E + C_in)) is formed. Then the flat lattice of the
  solvability spaces U_k is searched with the potential bound and the image test.
  Usage `brent models.txt TARGET START STEP MODE` (models with running number
  = START mod STEP; MODE 0: both Y at one point, MODE 1: Y points P < Q; TARGET 5
  is the Brent condition, smaller targets are weakenings).
  Output per case: `line m support PQ ytype result flats` with result `sup`
  (span pre-test), `excl` (flat lattice), or `FOUND...` (a solution of the
  weakened system).
- `brent_ref.py`: independent Python implementation of the same test (explicit
  rows, kernel by row echelon), used on fixed models.
- `summary.py`: counts per weight, point type, Y type and result; the line
  `every instance excluded: yes|no`; SHA-256 of all sorted output lines.

Reference outputs in `ref/` (SHA-256):

```
df8220bf1993ac9b6c96c01db2e07511b5f2fbccc98af411bb32faa7f3bce892  ref/A10.txt
8c9852df9f375b5b96b617e5d987b6db3aa294780bcd5628c8e2adcc758e89fc  ref/A11.txt
62ef4d2004e986d842a0f4c0239d3dd84681bdc4e4bb5ce0032444adf3d1ee49  ref/A12.txt
47e8c0b9a8002f20577d0f1a33ad98112a2ac62794228b6187656b6184105333  ref/A9.txt
1c349efe5fc17edc961ca18dd784b2d201ee10dd869ac30ef321111620e0d370  ref/betas.txt
04b068553715366add77f20c83c8babc0ef9e2025bb02485da11d89b733fd63b  ref/e0.summary.txt
cc99fc4187150e3b84643b8776d6c28bbf16863357e74902f6c695ad7cd52dd2  ref/e1.sample.summary.txt
33a42287bba272239aa09463611b3cb8163719dc2c3e868702d652c86afad6cc  ref/e1.summary.txt
b7d3b31a2153931b4fa1dc30a7d47b4cb4e0efbc8429cdce4f445b8db9d886b1  ref/models.sha256
f2e42f2a4c8e4de9a8fba25eb53559b6193669cac7895dae36b1a65082d82068  ref/stage_a.txt
b736ecfbcdcd61071cc1337e747ffa22e537c92ba3d40470f1f869274b5e53fb  ref/stage_bc.txt
```

`run.sh` checks stage A, stage B/C (counts, SHA-256 of the model file, colour
data), the Brent test at one Y point for all models (`e0.summary.txt`, which
contains the SHA-256 of all sorted output lines), the Brent test at two Y points
on the models with running number = 0 mod 100 (`e1.sample.summary.txt`), the
agreement of the Python reference with the C++ program on fixed models, and
with FULL=1 the Brent test at two Y points for all models (`e1.summary.txt`).

Falsified counter-checks in `run.sh`:
(a) "even the weakened target span three is never reached" must be refuted:
with target 3 the C++ program and the Python reference both find solutions on
three fixed models, and they agree case by case;
(b) a reference summary in which one exclusion is replaced by a solution must be
detected by `cmp`.
