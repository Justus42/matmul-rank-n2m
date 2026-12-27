# antigravity-14-3-h6-u-eins-zwei

Programs and reference outputs for the report `../antigravity-14-3-h6-u-eins-zwei.md`:
non-binary H6 at `u = 1` and `u = 2` (profile 14.3, `pi' = 2`, `|Omega| = 18, 19`).

## Running

Default verification (runs well within 30 minutes on two cores, at most two parallel jobs, exit code 0):

```sh
taskset -c 0,1 sh run.sh
```

Full 37,396-model `s_* = 0` Brent sweeps for both `u = 1` (32,983,272 cases) and `u = 2` (33,768,588 cases):

```sh
FULL=1 sh run.sh
```

Requirements: `g++` (C++17), `python3` (standard library only), `cmp`, `sha256sum`, `awk`, `grep`, `sed`. No `pip` installs; `PIP_TARGET` and `PYTHONPATH` are unset and Python runs with `-I -B`.

## Source files (`src/`)

- `brent_u12.cpp`: optimized width-zero Brent test with labels for saturated H6 (`rho' = 0, kappa0 = 12, s_* = 0, j = 14, b = 25`) at `u = 0` (modes 0, 3), `u = 1` (mode 1: 882 placements/model), and `u = 2` (mode 2: 903 unordered Omega-reference pairs/model).
- `brent_u12_ref.py`: independent Python reference using explicit 84-column GF(2) row matrices and nullspace computation.
- `verify_qz_s1.py`: exact check of the `Q_z` direct-sum splitting exclusion for `s_* = 1` (`j = 13, b = 24, rho' = 0`) at `u = 0` (same Y point), `u = 1`, and `u = 2`, including the single-Omega identity and the `K6` non-reference key count bound (`max = 2 < 5`).
- `verify_rho12.py`: finite verification of the analytical exclusions for `(rho' = 1, kappa0 = 14)`, `(rho' = 2, kappa0 = 15)`, and `rho'_c = 2` with `kappa0 >= 13` (code multiplicities `[14,2,9]`/`[15,2,9]`, `(Q)+Lemma B` lower bounds, affine overlap in `F2^k` for `k <= 4`, and Lemma S).
- `feed_t1.py`, `t1_fast.cpp`, `t1_filter.cpp`, `intersect_kmc.py`: fast C++ T1 budget capacity test comparing baseline `kappa0max = (12, 14, 15, 15)` against tightened `kappa0max = (11, 13, 14, 12)` across all four `rho'` classes `{(0,0,0), (1,0,0), (1,1,0), (2,0,0)}`, intersected with exact `UC1` (`n = 1`) and `KMC` (`n >= 2`) from `../opus-14-3-h6-budget/src/`.

## Counter-tests in `run.sh`

- `verify_qz_s1.py --false-pq`: allowing `p == q` yields `u2=40/882` and breaks `forced_unique` at `u = 1`.
- `verify_qz_s1.py --false-drop`: dropping `c != c*` equations yields `u2=882/882`.
- `verify_rho12.py --false-k5`: at `k = 5`, the worst-case nonzero overlap of two 3D subspaces minus two vectors drops to `0` (showing `k <= 4` is required).
- `brent_u12_ref.py`: weakened target `2` produces `FOUND` solutions at both `u = 1` and `u = 2`.
- Tampered reference summary (`other=0` replaced with `other=1`) rejected by `cmp`.

## References (`ref/`)

Reference outputs are compared byte-for-byte in `run.sh`. Full-run `ref/s0_u1.parts.txt` and `ref/s0_u2.parts.txt` are checked under `FULL=1`.

```
28608fc4e72cde477da68f7f4fd592ce3cdaab75e2cd8ae60f369b173b2a692f  ref/brent_ref.txt
a7fa22ea8d9632af8b059456bbc074c3037b2b7685e2b89cb0738fb88340b30b  ref/qz_s1.txt
a6a2d8352d495439c7480232ffa48463e186bb4646d67a74b605e51c18d47ac1  ref/rho12.txt
d3613f3fa81c08246c2ead7f08b24bb3bd1e78f5c70c2d04f9f8760cf7dd1e2f  ref/s0_u0_sample.txt
b5f4b3775a2110568bc41d40bd2ae94ca53540d1e7cb59969775353342c3ca1c  ref/s0_u1.parts.txt
081c1e436f409a0a85b8c604678f42df1c9815f78a3fc531096c781c4daadd05  ref/s0_u1_sample.txt
e76127d95835e89540609ce310a1972006767ad9807495899af9009336fbf048  ref/s0_u2.parts.txt
05076c335333ac661f50f9826ff1d28b4c3f7e530d8cb3353138a82181af160f  ref/s0_u2_sample.txt
d1d7b7c0cf04c74b64d463507d8b6a3528b14260da5ca97e6c2faee880d2d9fc  ref/t1_kmc_u1.txt
9bc201d19289fbcc5a7139bd9e62793d0f9e4fb4ceefbfd9d807701b31f03e29  ref/t1_kmc_u2.txt
14a8cccfb575220fa922b2a2e9fc02ae685f001df094a5d672017f4f0500118f  ref/t1_u1.txt
8b740949a89cc3959a3a7df5895a6dbdde0d2846251582d69b750bd5243389f6  ref/t1_u1_k12.txt
1744763ac1e55b06195a127dd574215228d15c1f59e34d3aa387ab7e16a4ef79  ref/t1_u2.txt
2bc9d6eb461dd14c9fd41a50f5f30f11c0b6234e8d34ef9ab5d31f4bbd76ba8c  ref/t1_u2_k12.txt
```
