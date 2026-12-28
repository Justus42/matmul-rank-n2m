# opus-14-3-h6-rho-eins-rest: programs and references

Report: `../opus-14-3-h6-rho-eins-rest.md` (German). All programs are standalone.

- `src/csp.cpp` – exhaustive search over span assignments of column configurations modulo a subspace W
  of A = F2^3 (report §7, §8). Usage: `csp W N relmin [part=i/m] [budget=B] [total=T] [list=K] [orbit=idx]`.
  W is an 8-bit mask of the elements of the subspace (1 = zero space, 3 = a point, 15 = a plane).
  Prints a summary line, the first K configurations (`S ...`) and a histogram (`H total=t cap=c count=n`).
- `src/gensearch.cpp` – second, independent implementation with explicit type lists and a tensor-rank
  test per group; slow, used for cross-checks of survivor counts.
- `src/verify.py` – (a) `di`: injectivity test (Lemma T') by brute force over all linear maps, by
  tensor rank and in line form; (b) `surv`: re-checks listed configurations with its own type list.
- `src/cases.py` – case table (Lemma G of the report) evaluated on the histograms.
- `run.sh` – default checks (about 3 minutes on two cores); `FULL=a` and `FULL=b` recompute the four
  quarters of the full search for W = 0 (about 17 minutes each on two cores).
- `ref/` – reference outputs; `SHA256SUMS` covers sources and references.

Requirements: g++ (C++17), python3 (standard library only), POSIX sh, cmp, sed, awk, grep, sha256sum.
