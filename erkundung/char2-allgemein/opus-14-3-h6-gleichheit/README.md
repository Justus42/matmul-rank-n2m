# opus-14-3-h6-gleichheit

Programs and references for report `../opus-14-3-h6-gleichheit.md`.

- `src/quot.cpp`: quotient test (Brent condition modulo X_in under equality in Lemma S).
- `src/verify.py`: independent re-implementation (explicit spans, brute force over (x, y)), symmetry check.
- `src/register.py`: new remainder register from the case table of `../opus-14-3-h6-rho-eins-rest/ref/cases.txt`.
- `ref/`: reference outputs.
- `run.sh`: POSIX shell, at most two processes at a time; return code 0 only if all checks pass.
  Needs g++ (C++17), python3 (standard library only), cmp, sed, awk, sha256sum.
