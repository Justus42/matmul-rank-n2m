# antigravity-m15-qm

Programs and register for the report `../antigravity-m15-qm.md`: key register,
prerequisite audit, and exact filters for the 18 Qm rows of `<3,2,15>` over
`F_2` (`k_H = 15`, `l_0 >= 1`, `D >= 2`).

Run from any directory (POSIX `sh`, Python 3 stdlib + `g++ -std=c++17`):

```sh
PYTHONSAFEPATH=1 taskset -c 0,1 sh /path/to/antigravity-m15-qm/run.sh
```

Exit code `0` and `REFERENCE_MATCH_OK` confirm exact byte-for-byte match against
`ref/expected.txt` and that every intentionally falsified counter-check fails
as expected.

Files in `src/`:

- `qm_audit.py`: Reads `../../chatgpt-m15-theta/rows.json`, verifies all 18 Qm
  rows (`15.9`: 2, `15.10`: 16), syzygy bounds `(K_0, K_1, h, c)`, all 70
  `(P_b, T_b, S_b)` Y-block decompositions, Lemma S bounds (`f_13 = 24`,
  `f_14 = 26`), Griesmer table for Satz D (`delta = 10, 11, 12`), and per-row
  prerequisite flags. Counter-check `--false-f14` (exit 7).
- `qm_satz_d_check.py`: Independently checks Satz D cross-rank on `0012345`
  and `00112345` for both general `(x_i, y_i)` and the `m = 15` shared-`eta`
  inactive Omega structure `Q_tau(eta_i)`. Counter-check `--no-group-eqs`
  (exit 7).
- `qm_linear6.cpp`: Complete `c = 4, h = 6, K_0 = 0, dim K_1 = 1, k_H = 15`
  relation/key register (`1395` `Q`-spaces in `11` exact `GL_3 x GL_2` orbits,
  `573163` tables, `5301` with `B* >= 25`). Applies `det M(v) != 0`, universal
  `45/45` target span, `u = 0` plane filter (`7` planes), and `u = 1, l_0 = 1`
  `(n, u_0, u_1)` filter (`112` triples). Modes: `0` normal, `1` drop `det`,
  `2` drop `J_2` swap, `3` drop `Y` `g_t in {0, n}` constraint, `4` `GL_2(F_2)`
  invariance check on orbit 0, `5` full `(n, u_0, u_1)` dump for `B* >= 27`.
- `qm_verify.py`: Independent Python verifier (no shared code with C++) for
  the `xi = 0` kernel formula, all 5 surviving `u = 1, B* >= 27` tables, 5
  failing samples, and the `u = 0` plane filter witnesses. Counter-check
  `--false-u1-relax` (exit 7).
- `qm_u1_r4.py`: Tests Satz R / R4 with exact Gamma subspace
  `O_0^Gamma = ker(r | O_0)` on all 21 surviving `(T, n, u_0, u_1)` pairs of
  `nr 38: 15.10 (1,2,0)`. Counter-check `--false-r4-44` (exit 7).
- `qm_const_pencil.py`: Complete register of constant binary quadric pencils
  `(Q_0, Q_1)` for `B* >= 27` (`u = 0, h = 5, c = 5` branch of `15.10 (0,2,0)`
  and `15.9 (0,1,1)`), extending `chatgpt-m15-theta/constant.py` without the
  `4 in t` restriction. Counter-check `--false-polar2` (exit 7).
