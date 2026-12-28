# opus-14-3-h6-slot

Programs and references for report `../opus-14-3-h6-slot.md`.

- `src/slot.cpp`: quotient test (Satz Q of `../opus-14-3-h6-gleichheit.md`) with an orbit enumeration
  in GL(Qbar)-normal form, canonical forms under GL(A) x GL(Qbar), and a tabulated test; option `disj`
  imposes Lemma A. The test function of `../opus-14-3-h6-gleichheit/src/quot.cpp` is included verbatim
  (option `quottest`) as a cross-check. Usage in the header of the file.
- `src/register.py`: remainder register after the run for j = 10.
- `ref/`: reference outputs.
- `run.sh`: POSIX shell, at most two processes at a time, about 20 minutes on two cores;
  return code 0 only if all checks pass. Needs g++ (C++17), python3 (standard library only), cmp,
  sed, awk, sha256sum. Uses `verify.py` and the references in `../opus-14-3-h6-gleichheit/`.

The run for j = 10 without Lemma A is not part of `run.sh` (it needs more than 30 minutes).
To repeat it, in blocks of at most 30 minutes each:

    g++ -O2 -std=c++17 -o slot src/slot.cpp
    ./slot 4 1 enum list=0 out=r4nd.txt              # about 11 minutes, 181000 lines
    sha256sum r4nd.txt                               # compare with ref/r4nd_sha256.txt
    ./slot 4 1 in=r4nd.txt part=0/4 list=0           # then parts 1/4, 2/4, 3/4, two at a time
                                                     # compare with ref/d4nd_p0.txt ... d4nd_p3.txt
