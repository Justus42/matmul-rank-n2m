# Prüfer: 14.3 H5 θ=1, Ein-Fremdpunkt-Lemma

Commit efa0e60b341bf6d7ff3bd8dae3032b3a6c82a3c9 (main).

Run `sh run.sh` (Python 3 standard library + POSIX utilities and sha256sum).
The run verifies the inputs, recomputes all references, and checks that two
deliberately false exclusion attempts return exit 7. The normal run returns
0 only when all byte comparisons succeed.

- input/: two own preceding necessary-mask registers from pinned main.
- foreign_bound.py: enumerate all allowable choices of the one foreign point
  per color and label; exact capacity and cross-quotient ranks.
- independent.py: independent maximal-compatible-set search, matrix Gaussian
  elimination, independently decoded cross columns.
- local_check.py: complete affine K-relation search, two-collision kernel
  costs and a valid one-foreign-point local example.
- ref/: actual output and SHA hashes. Empty surviving index files are intentional.
  No foreign prose or CLAUDE.md copies.

Neither input is an actual decomposition list. The algebraic exclusion
uses the assumptions and lemmas identified in the accompanying report.
