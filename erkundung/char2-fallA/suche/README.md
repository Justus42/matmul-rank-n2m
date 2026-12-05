# Search code for case A in characteristic 2

Report (German): `../suche-bericht.md`. Task: `../auftrag-suche.md`.

- `gf.py` – GF(2^k) tables and linear algebra (numpy). Used by the search and checker (a).
- `system.py` – data format of (A*), vectors w_t, wbar_t.
- `check_ranks.py` – checker (a): side conditions, rank(w_t), rank(wbar_t), cubic rank.
- `check_brent.py` – checker (b), independent code: products from (N6), solves the output
  coefficients, verifies all Brent equations of <3,2,9>; also `--scheme file K` for schemes in
  the `verfahren/` format.
- `build_hk45.py` – length-45 scheme for <3,2,9> from `verfahren/3x2x6-r30-hk71.json` (control).
- `planted_y.py` – explicit solution of the weakened Y-only system (control K2).
- `controls.py` – positive controls and checker agreement.
- `search.py` – local search on s = rank(w_t) - rank(wbar_t); options `--cubic`, `--freeze_omega`.
- `ergebnisse_suche/` – logs, best states of each run, re-check output.

Reproduce a block-2 run: `python3 search.py --cubic --k 2 --seed 3 --patience 3000 --seconds 1770 --out x.json`
