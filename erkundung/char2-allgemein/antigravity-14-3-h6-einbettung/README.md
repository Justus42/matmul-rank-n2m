# antigravity-14-3-h6-einbettung

Exact width-zero Brent test with labels (Satz 1) for H6, profile 14.3, `rho' = 0, kappa0 = 12, s_* = 0` (`j = 14, b = 25`), covering `u = 1, theta = 2` (all 15 valid K-triples, mask-free) and linking `u = 0` to `opus-14-3-h6-saettigt`.

## Files

- `src/brent_u1.cpp`: exact C++17 width-zero Brent test for `u = 1, theta = 2` over the 37 396 inactive models from `../opus-14-3-h6-saettigt/`.
- `src/brent_u1_ref.py`: independent Python reference (row-wise annihilators, integer nullspace, both raw `(L) + U0` and reduced-mod-`K_c` `(L) + U0`).
- `src/verify_models_and_ktypes.py`: verifies the 8-for-8 histogram match between OHS `models.txt` and `antigravity-14-3-h6-fuenf/ref/h6_sat_enum.txt` (`k = 1, j = 14, dim = 5, dc = (0,0,0)`), coverage of all 15 valid `u = 1, theta = 2` K-triples by `ktype in {0, 1, 2}` and `S3`, `S3` invariance of `Q`, `swap(c1, c2)` symmetry for `ktype = 0`, and the OHS `u = 0` summaries.
- `src/summary_u1.py`: deterministic aggregator for `brent_u1` shard outputs.
- `ref/`: reference outputs for all checks (`verify_models_and_ktypes.txt`, `k0_full.txt`, `k1_full.txt`, `k2_full.txt`, `k1_sample.txt`, `k2_sample.txt`, `brent_u1_ref.txt`).
- `run.sh`: POSIX shell runner (2 jobs, `< 30` min on 2 cores, writes only to `mktemp -d`).

## Usage

```sh
taskset -c 0,1 sh erkundung/char2-allgemein/antigravity-14-3-h6-einbettung/run.sh
```

Set `FULL=1` to also recompute all 37 396 models for `ktype = 1` and `ktype = 2`.
