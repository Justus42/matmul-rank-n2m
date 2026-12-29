# opus-14-3-h6-abgleich-x-drei

Programs for the report `../opus-14-3-h6-abgleich-x-drei.md` (order `opus-14-3-h6-abgleich-x-drei`).

- `src/abgleich.py`: part A. Reads the remainder register `../opus-14-3-h6-fall-zwei/ref/register.txt`
  and assigns to every open row the quantities of Dot's x.3 theorem (theta, u, d_Omega, q, pi'),
  then the class (i) Rest 1, (ii) Rest 2, (iii) theta >= 2, (iv) not assignable. `OMEGA`, `Q`,
  `BETA`, `NOSTRAND=1` falsify the frame for counter-checks.
- `src/enum_models.cpp`: part B. Complete enumeration of the inactive models of Fall I, k = 0,
  relation colour 0 (the model and the checks of `../opus-14-3-h6-fall-zwei/src/kzero.py` and of
  `ralpha.evaluate`), type multisets up to GL3(F2) by orderly generation, all codes, all S_P.
  Pruning: >= 6 colour-0 points; flag rank (Lemma Fl of the report, switched off by `NOFLAG=1` and
  automatically by `NOK4=1`). `PARTS`/`PART` (round robin at prefix length `SPLITK`, default 5),
  `COUNTONLY=1`, `SAMPLE=k`, `TYPES="..."` (one multiset), `OUT=1` (MODEL lines for `tobrent.py`),
  `ALPHA0=1` (R = 2: early test r_alpha0 in K_loc; exact, slower).
- `src/exhaust_py.py`: second implementation of the per-multiset count in Python (uses
  `ralpha.evaluate`, `ralpha.Basis`, `ralpha.coset_reps`), no flag pruning.

Run: `sh run.sh` (return code 0 iff all checks pass; at most two jobs at a time; writes only into a
temporary directory `OUT`, default `mktemp -d`). Needs python3 (standard library only), g++ (or
`$CXX`), cmp, awk, sed, sort, uniq and sha256sum. Python runs with `-I -B`.
It reads `../opus-14-3-h6-fall-zwei/` (register, kzero sample `ref/models_9_0_3.txt`,
`src/tobrent.py`, `src/brent_n.cpp`) and `../opus-14-3-h6-r-alpha/src/` (`ralpha.py`, `common.py`).

Not in `run.sh` (reference `ref/enum_9_0_3_parts.err`, four processes, about 11 minutes wall time):

```
g++ -O2 -o enum src/enum_models.cpp
for w in 0 1 2 3; do
  ( p=$w; while [ $p -le 63 ]; do NIN=9 R=3 J=13 PARTS=64 PART=$p ./enum 2> part_$p.err; p=$((p + 4)); done ) &
done; wait; cat part_*.err > enum_9_0_3_parts.err   # order of the lines differs, the sums do not
```

SHA-256 sums of sources and references: `SHA256SUMS` (checked by `run.sh`).
