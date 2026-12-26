# opus-14-3-h6-budget

Programs for the report `../opus-14-3-h6-budget.md` (non-binary part of H6 at
theta >= 2, profile 14.3, pi' = 2): budget rows of `gen.py` joined with the mask
register of `../opus-14-3-h6-nichtbinaer/`. Python 3 standard library only.

Run: `sh run.sh` (return code 0 on success; two parallel jobs at most). No pip
install; `PIP_TARGET` and `PYTHONPATH` are unset, Python runs with `-I`.
`FULL=1 sh run.sh` adds the full runs at u = 1, 2 (several hours on two cores,
every single job below 30 minutes).

Files in `src/`:

- `sol.py`, `masks.py`, `kmc.py`, `uc1.py`: unchanged copies from
  `../opus-14-3-h6-nichtbinaer/src/` (label types, references, scalar keil, masks,
  keys, normals, capacity, KMC short test, UC1).
- `budget.py`: budget rows (Lemma S, (Q), sum w >= 14, transversal kernels Q_c as
  in `gen.py`), point capacities per local class, kappa0max (Griesmer, Delta =
  11 + rho', rho' <= sum floor(gap/2)), selections of usable keys.
- `uc23.py`: UC2 solution space S_L, UC3 per key, the C-part of N (Gamma).
- `t1.py`: T1, budget capacity alone (all n).
- `t2.py`: T2, UC1 with Delta_f from the selections (n = 1).
- `t3.py`: T3, UC1, UC2, UC3 (greatest fixpoint over the keys) and C in N with
  the selections (n = 1). Per-mask lines on stderr; options `--all-keys`,
  `--no-gamma`, `--no-uc3`, `--no-frank`, `--part I/M`.
- `t4.py`: T4, n >= 2: budget capacity, KMC with selections, KMC with the mixed
  terms of the selected keys in V_vis.
- `agg.py`: summary of the per-mask lines of `t3.py` (masks per label type and
  register status, surviving patterns (k, v, dim U_C)).
- `rel2.py`: Lemma B, two kernel relations at k <= 4.
- `sumres.py`: sums the counts of runs in parts.

Reference outputs in `ref/` (SHA-256):

```
ae73595876cb28c8ca2f8c6d643f2d469194997df4fcd764ab1fd6272ce625b4  ref/rel2.txt
ada68cdb1c71d8b511eb7e45bd37eb92bf95ffa98bde4554321fa18e253cd98f  ref/t1.u0.txt
48cdf559df9a642f802f84e15f131331a7f08dd7442c40753640e03e9671fc09  ref/t1.u1.txt
7791ec3e222b6176a45cf1808ac3d73a93bf2c8ca1d06e61f45b60bff064955a  ref/t2.u0.txt
b854fd0646248264d06698e56ddb421852466f989761a2c0f5ef50931b8d4883  ref/t3.u0.res.txt
6e361aa844cc336652b8f721cb51e84b21146bba6ef1e8824dcc7ba65fb2062a  ref/t3.u0.txt
b6badb023c6763be76f99dc26a4c4de216b576b51755d1cd34e49f04dd490161  ref/t3.u1.sample.txt
0741f6e148a4438b200c7978052c44a1482fa39d140f852c0aadbb75ba4b8157  ref/t3.u1.txt
e364bbacc706ee16868abbe5b1dab13957a269c71043f366653fa5bb28aa8fbc  ref/t3.u2.sample.txt
bf7f1716e94e111cb1f1f3c3c75c4236c13fefce8dd77b24e264a7ee34731495  ref/t3.u2.txt
765e5f36f4c592c62dc71c53296113341a3efcaee029c693f4be07f4956e33e2  ref/t4.u0.txt
60dd78f3a7e6d6a3f72801c1c3a48c77a44723b4cfd73356eb77f9cb4712239e  ref/t4.u1.txt
fa9595d37163ce4ee1181724d4befc0a2fa3b834a279904d4890153fac889022  ref/t4.u2.txt
```

`run.sh` checks `rel2`, `t1.u0`, `t2.u0`, `t3.u0`, `t3.u0.res`, `t4.u0` and the
samples `t3.u1.sample`, `t3.u2.sample` (masks with running number = 0 mod 32)
byte for byte; the full files `t1.u1`, `t3.u1`, `t3.u2`, `t4.u1`, `t4.u2` only with
FULL=1.

Falsified counter-checks in `run.sh`:
(a) "with all allowed keys the pattern (2,4,0) falls as well" must be refuted:
(2,4,0) survives in some mask with `--all-keys`;
(b) "C in N alone excludes (2,4,0)" must be refuted: (2,4,0) survives in some mask
with `--no-uc3`;
(c) a reference in which (2,4,0) survives must differ from the computed output.

Line format of `agg.py`: `MASKS ... register=old|new total survive` counts masks;
`register=old` means the mask survived capacity |Omega| - 15 and UC1 with all keys
in `../opus-14-3-h6-nichtbinaer/`. `PAT ... pattern=(k,v,d) masks=N` counts the
masks in which the pattern survives.
