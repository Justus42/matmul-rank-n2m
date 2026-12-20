# Verification for `antigravity-zweig-28-36-k5`

Python 3.10+, standard library only. Cross-checks against `../zweig-28-36-pruefer/profile.csv` and `../rand25-normalzeilen-pruefer.py`.

## Reproduction

Run from this directory:

```bash
python3 verify_k5.py > verify_k5.txt
```

## Contents

- `verify_k5.py`:
  1. Checks all 24 `K=5` profiles from `../zweig-28-36-pruefer/profile.csv`, confirming the 19 eliminated by adopted Satz 1 and eliminating all 5 remaining profiles (**ID 5, 9, 19** via Step A / Satz 1C; **ID 12, 23** via Step B / Satz 2 + Satz 1C).
  2. Directly checks every intermediate subspace identity of Satz 1C and Satz 2 on four explicit `G = H tensor U` outer models (`m=3` rank-15, `m=3` `constructZ`, `m=6` Option A, and `m=6` Option B with a nontrivial slack-0 color having `dim(Z_0^ker) = 1`).
  3. Verifies the explicit `F_3` counterexample demonstrating that the 3-summand equivalence in Satz 2 fails over fields with `|F| >= 3`.
- `verify_k5.txt`: complete recorded stdout of `python3 verify_k5.py`.
