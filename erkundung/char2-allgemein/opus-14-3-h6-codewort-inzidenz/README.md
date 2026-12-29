# opus-14-3-h6-codewort-inzidenz

Column-free codeword incidence test for H6, k = 1, r = 2 (report: `../opus-14-3-h6-codewort-inzidenz.md`).

- `src/support.cpp`: enumerates supports of the codeword M (weight 9..11, groups hit 0 or >= 2 times, two lines per hit group, cost <= costmax, raw K4 on the M rows) up to GL3(F2) or GL3(F2) x S3. Usage: `support wmin wmax costmax [nok4] [nolines] [s3]`.
- `src/k4check.py`: second, independent formulation of the raw K4 test.
- `src/rows.py`: applies budget, colour-0 cover, SP parity, MPreis and NK to the open rows. Flags `noSP`, `nocover` drop a condition.
- `run.sh`: rebuilds everything in a temporary directory and compares with `ref/`; exit code 0 on success.
