# H6 at theta >= 2, profile 14.3, binary residue: point price for non-direct colour hulls

Computation for `erkundung/char2-allgemein/opus-14-3-h6-ungesaettigt.md`.
Outside the stages, unchecked, no status.

## Run

    sh run.sh

Needs `python3` (standard library only), `g++` with C++17, `awk`, `sort` and
`sha256sum`. Nothing is installed with pip; `PIP_TARGET` and `PYTHONPATH` are
unset. All Python runs with `-I`. The script uses two processes; the wall
time is printed at the end. Exit code 0 means every check below passed.

Input from the repository: `../opus-14-3-h6-theta-zwei/ref/survivors.txt`
(the survivor list of the earlier run). The rows themselves are regenerated
by `src/gen.py` (copied unchanged from `../opus-14-3-h6-theta-zwei/src/`) and
compared by hash.

## Files

- `src/core.hpp`, `src/search.cpp`: the search of `opus-14-3-h6-theta-zwei`
  with a new terminal test in `joint`. Before, an unsaturated witness
  (kernel sum below 3 + theta) was accepted without further test. Now every
  witness goes through `b2feasible`: for every completion of the lower
  K-graphs by rank-one tensors within the caps kappa_c <= dim D_c - 6
  (dim D_c - 11 for a colour with a full pure relation), with
  eps = 3 + theta - sum kappa_c, it checks the K-cut conditions and the
  price B'' of the report (`boundB2`), plus the injectivity defect (`wdim`).
  A witness is accepted only if some completion passes. Arguments:
  `pointmode nopoints b2mode`; `b2mode 1` restores the old acceptance of
  unsaturated witnesses (used by the falsified counter-check). With the
  environment variable `B2DEBUG` set, every passing completion is printed;
  with `PRINTEXTRA` the incidence tables are printed.
- `src/evtab.cpp` computes the scalar incidence tables: for every subspace of
  Z = {(z0,z1,z2) in S^3 : z0+z1+z2 = 0} spanned by special elements, of
  dimension up to the argument, the vector (sum_r dim(N cap Im_r^(c)))_c, and
  the Pareto set; then the M-valued table by sums over at most four parts.
  `ref/evtab.txt` is its output for argument 4; `src/mkev.py` turns it into
  `src/ev.hpp`.
- `src/lines.py`: the line-constant pair spaces P_r and the shape of
  R(X) = {r : X in P_r} (report section 2.3).
- `src/types.py`: for every nonzero z in Z the sets R_c(z) of points whose
  image space contains z, by zero pattern (report section 2.4).
- `src/par2.sh`: runs the search with two processes.
- `src/regsub.py`: register (per defect tuple and label type) of the rows in
  a result file.
- `src/select.py`, `src/gen.py`: unchanged from `opus-14-3-h6-theta-zwei`.
- `ref/`: survivor list, register, hashes, tables.

## Checks in run.sh

1. The generated rows equal those of `opus-14-3-h6-theta-zwei` (hash).
2. Survivor list, register and result hash of the rerun equal the reference;
   no survivor at theta = 2.
3. The incidence tables recomputed from scratch equal `ref/evtab.txt`, and
   the header made from them equals `src/ev.hpp`.
4. Line facts and element types equal the reference.
5. Falsified counter-check: the claim "the theta = 2, u = 0 rows are excluded
   even without B''" is run with `b2mode 1`; the check passes only if
   survivors appear.

The rows with theta = 4 (nine in the old register) are not rerun; they stay
in the register.
