# opus-14-3-h6-nichtbinaer

Programs for the report `../opus-14-3-h6-nichtbinaer.md` (non-binary part of H6 at
theta >= 2, profile 14.3, pi' = 2). Python 3 standard library only.

Run: `sh run.sh` (return code 0 on success). Measured: about 260 s wall time
with two cores (`taskset -c 0,1 sh run.sh`). No pip install; `PIP_TARGET` and
`PYTHONPATH` are unset, Python runs with `-I`.

Files in `src/`:

- `sol.py`: label types (local kernels K_c, theta >= 2, Y conditions), reference
  placements, linear system for the weighted scalar keil w (18 bits: w_c(d) in A*
  for c = 0, 1, 2 and d = 1, 2).
- `masks.py`: Fano cross product, normals N_b, the 126 keys (p, q; d), allowed keys
  of a mask S, the common-normal test, the capacity (at most two independent labels
  per left matrix).
- `kmc.py`: relation types J (Dot), tensors in A (x) C, visible span V_vis from the
  references, Delta and Delta_f from all allowed keys, quotient dimensions.
- `uc1.py`: UC1 test for n = 1 (all subspaces U_C of A (x) C, all k, v).
- `kmcrun.py`: mask register and KMC short test; prints counts per
  (u, theta, delta, n) and one witness per surviving class.
- `uc1run.py`: UC1 for the masks with n = 1.
- `jcount.py`: counts of relation types (1, 7, 225).
- `p1k4.py`: alpha = 0 case of point directness for k = 4.

Reference outputs in `ref/`: `kmc.txt` (capacity filter |Omega| - 15),
`kmc.free.txt` (no capacity filter), `uc1.txt`. SHA-256:

```
2fd26a4583ebbfb312ef3da7237d0d87f6bedd15c39a15622fbfb802c475ae67  ref/kmc.txt
cf069ad385510b76cda1d5243df7fca515020d2045d98439e8cd072b3a4be2f0  ref/kmc.free.txt
f7cb1e8427e3ab71d812ce370c744f739cae1810527343c3e0e5ddc281f1c71b  ref/uc1.txt
```

Witness notation in `kmc.txt`: `K=a/b/c` lists the non-zero labels in K_0, K_1, K_2
(`0` for the zero space); `w=xy,xy,xy` gives for each colour c the values
w_c(1), w_c(2) in A* as numbers 0..7 (bit j = coordinate j); `place` is the reference
placement of `sol.refsets`.

Falsified counter-checks in `run.sh`:
(a) Delta in place of Delta_f in UC1 must lose all UC1 exclusions;
(b) keeping masks with a common binary normal must raise the number of KMC
survivors at u = 0;
(c) a reference file in which every survivor is marked excluded must differ from
the computed output.
