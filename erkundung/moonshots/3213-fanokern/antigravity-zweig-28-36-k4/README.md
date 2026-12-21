# Exact Verification Suite for `antigravity-zweig-28-36-k4`

This directory contains the exact verification program and recorded output accompanying `../antigravity-zweig-28-36-k4.md` (branch 28/36 of `<3, 2, 13>` over `F_2`, open profiles with `K <= 4`).

## Contents

- `verify_k4.py` — Standalone Python 3.10+ script (standard library only; imports `../rand25-normalzeilen-pruefer.py` and `../antigravity-zweig-28-36-k5/verify_k5.py`) that verifies:
  1. Profile and canonical output-profile counts from `../zweig-28-36-pruefer/profile.csv` (`220` total canonical output profiles, `154` surviving adopted Satz 1, `16` open profiles and `149` canonical output profiles with `K <= 4`).
  2. Approach 1 diagnostics: generalized Step A/B (even under the optimistic assumption `cap = 0` on every slack-0 receiver) eliminates `0 / 16` profiles; the zero-projection bound eliminates `0 / 149` output profiles.
  3. Approach 2 exclusions:
     - **Satz 3** (Slack-0 `G_j`-Structure Theorem over `F_2`: `g_j <= 3*k_j`, and `h_j = 0` when `sigma_j = 0, k_j = 1, c = 1`) eliminates `10 / 149` canonical output profiles across IDs 32, 34, 43, 44.
     - **Satz 4A** (field-independent Left-Rank Bound `rk_left(F_j) <= d_j + g_j - z_j - 1`) eliminates `2 / 149` canonical output profiles (IDs 38 and 39 at `g_2 = 2`).
     - Combined: `12 / 149` canonical output profiles eliminated (`137` remaining; `0 / 16` complete profiles eliminated).
  4. Exact elimination of the minimal miniature outer-model case `m = 5, t = 2` for every `K in {0, 1, 2}` (combining Satz 3, Satz 4A, and an exhaustive enumeration over all `12` unique Color-0 solutions and all `840` unordered bases of `F_2^4` for Color 1 and Color 2 in the remaining output profile `(2, 1, 1)`).
  5. Direct verification of all adopted (Satz 1, 1B, 1C, 2) and new theorems on four explicit non-degenerate `G = H tensor U` outer models over `F_2`:
     - **M1** (`m=4, t=1, K=0`): `r_Theta = 1 > 0` and `dim N_Z = 2 = 2*r_Theta` in Color 0, plus a nonzero normal graph in Color 1.
     - **M2** (`m=3, t=1, K=1`): `constructZ` variant with `dim N_Z = dim N_1 = 1 > 0` at `sigma_2 = 0`.
     - **M3** (`m=6, t=2, K=2`): direct sum with `sigma_0 = 0`, `k_0 = 1`, `dim Z_0^ker = 1`, and `dim N_Z = 1 > 0` simultaneously in Color 0.
     - **M4** (`m=6, t=2, K=1`): direct sum with `K < t`, `g_0 = 3 > 2*k_0 = 2`, a nonzero normal graph in Color 1, and `N_Z != 0` in Color 2.
  6. Explicit `F_3` control checks pinning down where `F_2` is needed in Satz 3 (Claim 3.5) and Satz 4B, while Satz 4A holds over every field.
- `verify_k4.txt` — Complete recorded stdout from running `verify_k4.py`.

## Reproduction

Run from the repository root:

```bash
python3 erkundung/moonshots/3213-fanokern/antigravity-zweig-28-36-k4/verify_k4.py
```

Expected runtime: under 10 seconds. Exit code `0`, ending with `ALL CHECKS PASSED.`.
