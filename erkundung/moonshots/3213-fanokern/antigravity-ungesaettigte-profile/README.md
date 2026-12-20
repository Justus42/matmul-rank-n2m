# Verification for `antigravity-ungesaettigte-profile`

Python 3.10+, standard library only. Cross-checks against `../zweig-28-36-pruefer/profile.csv` and `../rand25-normalzeilen-pruefer.py`.

## Reproduction

Run from this directory:

```bash
python3 verify_28_36.py > verify_28_36.txt
```

## Contents

- `verify_28_36.py`: checks Theorem 1 (`d_j >= 5 + 2*k_j`) on all 48 `(r_j, k_j)` profiles and 220 `(r_j, k_j, g_j)` output profiles, evaluates Theorem 1B (Slack-0 rigidity) on the 5 surviving `K=5` profiles and the `m=5` toy shared-helper case, verifies all intermediate subspace identities of Theorems 1, 1B, and 2A (`dim(S_H) = 2*m`) on explicit outer models (`m=3`, `m=6`, `m=13`), and checks Approach 2's Shitov dual-code weight bounds and `4xStrassen` example.
- `verify_28_36.txt`: recorded stdout of `python3 verify_28_36.py`.
