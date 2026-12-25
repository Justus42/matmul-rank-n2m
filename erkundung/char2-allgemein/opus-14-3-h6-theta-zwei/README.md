# H6 at theta >= 2, profile 14.3, binary branch

Computation for `erkundung/char2-allgemein/opus-14-3-h6-theta-zwei.md`.
Outside the stages, unchecked, no status.

## Run

    sh run.sh

Needs `python3` (standard library only) and `g++` with C++17. Nothing is
installed with pip; `PIP_TARGET` and `PYTHONPATH` are unset. All Python runs
with `-I`. On two cores the run takes about six and a half minutes.
Exit code 0 means every check below passed.

## Files

- `src/gen.py` generates every binary row of H6 with pi' = 2 and theta >= 2:
  defect tuple u = 0, 1, 2, label type (kernel triple K_c of D = F_2^2),
  placement of the Y references, and per colour the budget data
  (dim D_c, gap beta_c - w_c, transversal labels, point bound). The colour
  options follow `chatgpt-14-3-h6/arith.py` (Lemma S, (Q), t-rules).
- `src/core.hpp` holds the local label-relation models (Satz L), the joint
  K-cut and the point price B'. The functions `models` and `joint` are taken
  over from `chatgpt-14-3-theta-zwei-binaer/src/filter.cpp` in this
  repository, with three additions: a colour carrying a full pure relation
  with dim D_c <= 12 (mode 1: no label comparison, kappa_c <= D_c - 11), the
  same with dim D_c = 13, 14 (mode 3: ordinary relations, kappa_c <= D_c - 11),
  and a colour without local constraints (mode 2: dim D_c >= 15, or a single
  colour carrying two pure relations).
- `src/search.cpp` searches, per row, over closed label masks (one per
  colour, up to GL_3(F_2)) for a jointly feasible mask that carries at least
  N_act active Omega keys with at most two classes per left matrix and whose
  classes together with the Y classes span D. N_act = |Omega| - 12 (rho = 0),
  |Omega| - 14 (rho = 1, one colour with gap >= 2 and dim D_c >= 11),
  |Omega| - 15 (rho = 2). A row is excluded iff no variant finds a mask.
  Arguments: `pointmode` (1 = omit B', used for the falsified counter-check),
  `nopoints` (1 = omit the per-label point bounds).
- `src/drive.py` runs the search with dominance: a row whose colour data are
  all at least as loose as those of an excluded row of the same group is
  excluded as well; feasibility is monotone in these data.
- `src/summary.py` prints the register per defect tuple and label type.
- `src/select.py` prints the row ids of one defect tuple and label type.
- `src/gamma.py` (not run by run.sh) computes the scalar space Gamma of
  section 4.3 of the report.
- `ref/` holds the reference hashes, the survivor list and the register.

## Checks in run.sh

1. Hashes of the generated rows and of the full result.
2. Survivor list and register equal to the reference.
3. Known positive: no binary row of u = 2, theta = 2, delta = (0,2,2) survives.
4. Deliberately falsified counter-check: the claim "this exclusion does not
   need B'" is tested by switching B' off on these rows (`pointmode 1`); the
   check passes only if survivors appear.
