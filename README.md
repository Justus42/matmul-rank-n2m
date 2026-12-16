# matmul-rank-n2m

How many multiplications are needed, at minimum, to multiply an n×2 matrix by a 2×m matrix?

This repository works on the exact tensor rank of the small matrix multiplication formats ⟨n,2,m⟩ over arbitrary fields. Lower bounds count only as machine-checked Lean proofs whose statement was independently compared with the claim; upper bounds count only as schemes confirmed by two independent exact checkers, or as Lean theorems. No human mathematician has reviewed the results. Details of the rules: [How this project works](#how-this-project-works).

## Results

Status **geprüft** (verified by the project's rules), Lean 4.36.0 with Mathlib v4.36.0, over every field unless a condition on the field is stated:

| Format | Result | Previously proved | Lean theorem | Palomar registry | Note |
|---|---|---|---|---|---|
| ⟨4,2,4⟩ | R = **26** | 25 (Yang) | `MatMulRank.rank_four_two_four_eq_26` | [PALOMAR-2026-11-26-000064](https://palomar-registry.org/entry.html?id=PALOMAR-2026-11-26-000064&version=1) | [rang-444](ergebnisse/rang-444.md) |
| ⟨3,2,7⟩ | R = **35** | 34 (Yang) | `MatMulRank.rank_three_two_seven_eq_35` | [PALOMAR-2026-11-29-000120](https://palomar-registry.org/entry.html?id=PALOMAR-2026-11-29-000120&version=1) | [rang-327](ergebnisse/rang-327.md) |
| ⟨3,2,8⟩ | R = **40** | 39 (Yang) | `MatMulRank.rank_three_two_eight_eq_40` | [PALOMAR-2026-12-03-000032](https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-03-000032&version=1) | [rang-328](ergebnisse/rang-328.md) |
| ⟨3,2,5k+2⟩, k ≥ 1 | R ≥ **24k + 11** | 24k + 10 (Yang) | `MatMulRank.lower_bound_family` | [PALOMAR-2026-11-30-000043](https://palomar-registry.org/entry.html?id=PALOMAR-2026-11-30-000043&version=1) | [schranke-familie](ergebnisse/schranke-familie.md) |
| ⟨3,2,5k+3⟩, k ≥ 2 | R ≥ **24k + 16** | 24k + 15 (Yang) | `MatMulRank.lower_bound_family3` | [PALOMAR-2026-12-03-000060](https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-03-000060&version=1) | [schranke-familie-3](ergebnisse/schranke-familie-3.md) |
| ⟨3,2,m⟩, m ≥ 12 | R ≥ **⌈(24m+7)/5⌉** | ⌈(24m+2)/5⌉ (Yang) | `MatMulRank.rank_three_two_yang_plus_one` | [PALOMAR-2026-12-10-000009](https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-10-000009&version=1) | [schranken-32m](ergebnisse/schranken-32m.md) |
| ⟨3,2,m⟩, every m | **63·m ≤ 13·R** | slope 24/5 (Yang; Tsyganov et al.) | `MatMulRank.rank_three_two_slope_63_13` | [PALOMAR-2026-12-10-000009](https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-10-000009&version=1) | [schranken-32m](ergebnisse/schranken-32m.md) |
| ⟨3,2,16⟩ | R = **79** | 79 ≤ R ≤ 80 (B-040; Hopcroft–Kerr) | `MatMulRank.rank_16` | [PALOMAR-2026-12-16-000056](https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-16-000056&version=1) | [entry text](erkundung/stufe16/eintragstext-pappus.md) |
| ⟨3,2,13⟩, ⟨3,2,14⟩, ⟨3,2,15⟩ | R = **64, 69, 74** (fields with ≥ 3 elements) | 64–65, 69–70, 74–75 | `MatMulRank.ranks_13_to_15` | [PALOMAR-2026-12-16-000056](https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-16-000056&version=1) | [entry text](erkundung/stufe16/eintragstext-pappus.md) |
| ⟨3,2,m⟩, m ≥ 3 | R ≤ **5m − ⌊m/16⌋**; R ≤ **5m − ⌊2m/25⌋** for fields with ≥ 3 elements | 5m (Hopcroft–Kerr) | `MatMulRank.upper_floor16`, `MatMulRank.upper_floor25` | [PALOMAR-2026-12-16-000056](https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-16-000056&version=1) | [entry text](erkundung/stufe16/eintragstext-pappus.md) |
| ⟨3,2,m⟩, every m | **165·m ≤ 34·R**; **1626·m ≤ 335·R** if 2 ≠ 0 | 63·m ≤ 13·R (above) | `MatMulRank.lower_all`, `MatMulRank.lower_ne_two` | [PALOMAR-2026-12-16-000056](https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-16-000056&version=1) | [entry text](erkundung/stufe16/eintragstext-pappus.md) |
| ⟨3,2,m⟩, m → ∞ | R/m converges to a limit L with 165/34 ≤ L ≤ 79/16; L ≥ 1626/335 if 2 ≠ 0; L ≤ 54/11 for fields with ≥ 3 elements | 63/13 ≤ R/m ≤ 5 for m ≥ 3 (convergence not shown before) | `MatMulRank.limit_bounds` | [PALOMAR-2026-12-16-000056](https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-16-000056&version=1) | [entry text](erkundung/stufe16/eintragstext-pappus.md) |
| ⟨3,2,25⟩, ⟨3,2,99⟩ | R(25) ≥ 122 and R(99) ≥ 481 over every field (from `lower_all`); R(25) ≤ 123 and R(99) ≤ 486 for fields with ≥ 3 elements | 122 ≤ R(25) ≤ 125; 480 ≤ R(99) ≤ 495 (B-040, B-042; Hopcroft–Kerr) | `MatMulRank.rank_25_bounds`, `MatMulRank.rank_99_bounds` | [PALOMAR-2026-12-16-000056](https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-16-000056&version=1) | [entry text](erkundung/stufe16/eintragstext-pappus.md) |

- The upper bounds 26, 35 and 40 are the values of the formula ⌈(3pn + max(n,p))/2⌉ of Hopcroft and Kerr (technical report 1969, journal 1971); here they are Lean theorems with explicit algorithms. Hopcroft and Kerr conjectured that their algorithms are optimal for all formats p×2 by 2×n. This is false in general: Kauers and Moosbauer (arXiv:2306.00882) found a scheme with 56 products for ⟨2,6,6⟩, one below the Hopcroft–Kerr value 57, and the row ⟨4,2,5⟩ below is a further case (characteristic ≠ 2). For p = 3 the rows of the entry PALOMAR-2026-12-16-000056 are further cases: R(⟨3,2,16⟩) = 79 < 80 over every field, and the ranks at widths 13 to 15 lie below 5m over fields with at least three elements. The lower bounds in the first five rows are, to our knowledge, proved here for the first time (literature checks recorded in the notes).
- **Below 5m.** For m ≥ 3, Hopcroft and Kerr (1971) multiply a 3×2 by a 2×m matrix with 5m products; the catalogue checks and searches recorded here found no earlier scheme with fewer products for this format (they were not exhaustive). The entry PALOMAR-2026-12-16-000056 gives bilinear algorithms with fewer than 5m products for every m ≥ 16 over every field and for every m ≥ 13 over fields with at least three elements. Combined with the lower bound 5R ≥ 24m + 7 for m ≥ 12 (B-040), they give the exact ranks at widths 13 to 15 over fields with at least three elements and at width 16 over every field. The upper bounds rest on coefficient certificates for the widths 13 to 18 and 25 and on a construction theorem for m = 99, all checked in Lean. Further details are in the [entry text](erkundung/stufe16/eintragstext-pappus.md) (German) and on the registry page.
- The rows for m ≥ 12 and for the slope 63/13 improve Yang's bounds: one above Yang's bound ⌈(24m+2)/5⌉ for every m ≥ 12, and 63m ≤ 13R for every m, i.e. the slope 63/13 ≈ 4.846 in place of 24/5 = 4.8. The slope bound is a small step, 3/65 above 24/5; it holds in every characteristic, and as an integer bound it exceeds the first one for the first time at m = 32, and for every m ≥ 47. A literature watch of 8 December 2026 found no earlier bound for ⟨3,2,m⟩ with slope above 24/5 in the sources it could reach; it is not exhaustive, so whether the two bounds are new is not established. On their own, with the upper bounds then available, they settled no new rank.
- The two family bounds are one above Yang's bound ⌈(24m+2)/5⌉; for k = 2 this gives 59 ≤ R(⟨3,2,12⟩) ≤ 60 over every field. At width 13 the rank is now 64 over fields with at least three elements, while 64 ≤ R(⟨3,2,13⟩) ≤ 65 over 𝔽₂.
- Palomar entries are registrations with machine checks (Lean kernel, NanoDa, con-ron) and an AI-mediated comparison of statement and claim. Palomar states that this is neither human peer review nor a novelty certificate, and describes itself as still being in a test phase. The repository owner submits; no agent does.
- Day-to-day state of the project: [STATUS.md](STATUS.md); the log: [LOG.md](LOG.md).

### ⟨3,2,m⟩ at a glance

| m | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| R(⟨3,2,m⟩), every field | 11 | 15 | 20 | 25 | 30 | **35** | **40** | 44–45 | 49–50 | 54–55 | **59**–60 | **64**–65 | **69**–70 | **74**–75 | **79** |
| fields with ≥ 3 elements | 11 | 15 | 20 | 25 | 30 | **35** | **40** | 44–45 | 49–50 | 54–55 | **59**–60 | **64** | **69** | **74** | **79** |
| lower bound from | Alekseyev¹ | Burichenko¹ | Yang | Yang; Tsyganov et al. | Yang | here | here | Yang | Yang | Yang | here | here | here | here | here |

Upper bounds: the Hopcroft–Kerr value 5m (11 for m = 2), below 5m from m = 13 or m = 16 as in the Results. Bold marks checked improvements over the earlier bounds cited in the last row, not every entry covered by a checked theorem. Width 9 is the first without a checked exact rank: the exploration below has R = 45 over every field in Lean, without status. Width 10 is the first that the results listed here do not settle.

¹ Taken from a literature report of 5 December 2026 (`erkundung/literatur/`); DOIs and titles checked, proofs not checked here: V. B. Alekseyev, *On the complexity of some algorithms of matrix multiplication*, J. Algorithms 6 (1985) 71–85, doi:[10.1016/0196-6774(85)90019-7](https://doi.org/10.1016/0196-6774(85)90019-7), for m = 2; V. P. Burichenko, *On bilinear complexity of multiplication of a 3×2 matrix by a 2×3 matrix*, Diskretn. Mat. 36(1) (2024) 15–45, doi:[10.4213/dm1804](https://doi.org/10.4213/dm1804), for m = 3.

## Other formats

| Format | Lower bound | Upper bound | State |
|---|---|---|---|
| ⟨3,2,6⟩ | 30 | 30 | settled by Yang (v3); his lower bound is formalised in this repository (status geprüft). The theorem is Yang's |
| ⟨4,2,5⟩ | 31 (Yang) | 32 (characteristic ≠ 2, AlphaEvolve); 33 (characteristic 2, Hopcroft–Kerr formula) | The exploration below proves R ≥ 32 over every field in Lean, without status; with it, R = 32 in characteristic ≠ 2, while 32 ≤ R ≤ 33 remains in characteristic 2. Literature check: `lit/QUELLEN.md` |

The bounds cited from the literature in these rows are not all re-verified here.

## The theorems in Lean

All statements use the definitions `MatMulRank.BilinearAlgorithm` and `MatMulRank.tensorRank` of `lean/MatMulRank/Challenge.lean`, which import only Mathlib. Each Challenge file states its theorem with `sorry` on purpose (the format of the Palomar registry); the proof is in the matching Solution file. How to build: [lean/README.md](lean/README.md).

### ⟨4,2,4⟩ in Lean

The statement, in `lean/MatMulRank/Challenge.lean` (line 94), with the definitions `MatMulRank.BilinearAlgorithm` and `MatMulRank.tensorRank` of the same file, which imports only Mathlib:

```lean
theorem rank_four_two_four_eq_26 (K : Type u) [Field K] : tensorRank K 4 2 4 = 26
```

The Challenge file states the theorem with `sorry` on purpose: this is the format of the Palomar registry. The proof is in `lean/MatMulRank/Solution.lean`. It transfers the project theorem `YangBounds.Gleich444.rank_four_two_four_eq_26`, which combines

- the lower bound `YangBounds.Transponiert444.rank_four_two_four_ge_26` (`26 ≤ tensorRank K 4 2 4`, `lean/YangBounds/Transponiert444.lean`), and
- the upper bound `YangBounds.Upper4x2x4.rank_four_two_four_le_26` (`tensorRank K 4 2 4 ≤ 26`, `lean/YangBounds/Upper4x2x4.lean`): an explicit algorithm with 26 products, taken from the scheme `verfahren/4x2x4-r26-s001.json` (coefficients in {−1, 0, 1}), whose tensor identity is checked by the Lean kernel. The same scheme was accepted by two independently written exact checkers. The value 26 is the known upper bound of Hopcroft and Kerr (Cornell technical report 69-44, 1969, Theorem 1; SIAM J. Appl. Math. 1971). In that report they conjectured that their algorithm is optimal for all formats p×2 by 2×n (pp. 27–28), which for ⟨4,2,4⟩ means 26; they proved lower bounds only for 2×2 by 2×n and 3×2 by 2×3 (see [the note](ergebnisse/rang-444.md), Section 1).

<details>
<summary>Machine checks and later runs for ⟨4,2,4⟩</summary>

Machine checks on commit `a1e0deb6d5ef38032d64c5b3813ec7a96a49ace0` (Lean 4.36.0, Mathlib v4.36.0 = commit `fc4f59e577feb1a4956671bc04ac18aaaf8cd842`):

- `lean-project.yml`, run 45886015262, job 140136780218: build successful, no `sorry` except the intended one in the Challenge, and `MatMulRank.rank_four_two_four_eq_26`, `YangBounds.Gleich444.rank_four_two_four_eq_26`, `YangBounds.Upper4x2x4.rank_four_two_four_le_26` and `YangBounds.Transponiert444.rank_four_two_four_ge_26` depend only on the axioms `propext`, `Classical.choice`, `Quot.sound`.
- `zweitlauf.yml`, run 45886019141, job 140141105711: fresh checkout without build artefacts, build, kernel re-check with `leanchecker` of the Lean 4.36.0 toolchain, 32 of 32 project modules OK, the same axioms, and `leanchecker --fresh` on `YangBounds.Transponiert444` with exit 0.

Between `a1e0deb` and the commit that added these run numbers, only `README.md`, `lean/README.md`, `ergebnisse/rang-444.md` and `palomar/BELEGE.md` changed; no Lean file, no Lake file, no workflow and no other file of the Palomar entry. The first runs of the Lean 4.36.0 state were on commit `676cdf5` (run 45869038515, job 140079318183, and run 45869043624, job 140079342228); since then the import lists of `YangBounds/Basic.lean` and `YangBounds/S4BedingterAusschluss.lean` were re-determined from this project's own build (task N-06; no statement, definition or proof changed) and `lean/formalization.yaml` was revised (task N-01). The statement of the Challenge was compared with the claim "R_K(⟨4,2,4⟩) = 26 for every field K" by one reviewing model instance and, independently, by a model of another family (GPT 6.2 Sol). Both found that it matches; their reservations are recorded in `pruefvermerke/B-034.md`. Human review: none.

Runs on later commits: on `18556a7d92445399098077cdc59ecd0daa3401c5` (merge of task N-01), `lean-project.yml` run 45888679340, job 140145654900, and `zweitlauf.yml` run 45888693104, job 140145706348; on the registered commit `53e9608398bbeaaa7b9306d5b732f23ff6997171`, `lean-project.yml` run 45900126739, job 140183585299, and `zweitlauf.yml` run 45900130936, job 140183604264 ("CHECKED COMMIT: 53e9608398bbeaaa7b9306d5b732f23ff6997171", 32 of 32 modules OK, `--fresh` exit 0), all green with only the standard axioms. Between `a1e0deb` and the registered commit, apart from text files, only `lean/formalization.yaml` (page references) and comments in `lean/YangBounds/Basic.lean` and `lean/YangBounds/Endsatz444.lean` changed; no line of Lean code.

</details>

### ⟨3,2,7⟩ in Lean

The statement, in `lean/MatMulRank/Challenge327.lean` (line 95), with the same definitions as for ⟨4,2,4⟩:

```lean
theorem rank_three_two_seven_eq_35 (K : Type u) [Field K] : tensorRank K 3 2 7 = 35
```

The proof is in `lean/MatMulRank/Solution327.lean`; it transfers `YangBounds.K327.rank_eq_35`, which combines the lower bound `YangBounds.K327.lower_bound_35` and the upper bound `YangBounds.Upper3x2x7.rank_three_two_seven_le_35`. Machine checks on commit `2b72fe7` (build, second run with `leanchecker`, and `lake comparator` with Lean's kernel and NanoDa), the proof outline and what is not claimed: [ergebnisse/rang-327.md](ergebnisse/rang-327.md). Files of the second Palomar entry: `lean/comparator327.json`, `lean/palomar327/formalization.yaml`, `palomar/BELEGE-327.md`. The repository owner submitted it; it is registered as [PALOMAR-2026-11-29-000120, version 1](https://palomar-registry.org/entry.html?id=PALOMAR-2026-11-29-000120&version=1), submitted from commit `5880fa6`. No agent submits.

### ⟨3,2,8⟩ in Lean

The statement, in `lean/MatMulRank/Challenge328.lean` (line 97), with the same definitions as for ⟨4,2,4⟩:

```lean
theorem rank_three_two_eight_eq_40 (K : Type u) [Field K] : tensorRank K 3 2 8 = 40
```

The proof is in `lean/MatMulRank/Solution328.lean`; it transfers `YangBounds.R328.rank_eq_40`, which combines the lower bound `YangBounds.R328.lower_bound_328` and the upper bound `YangBounds.Upper3x2x8.rank_three_two_eight_le_40`. Machine checks on commit `14f8ea4` (build, second run with `leanchecker`, and `lake comparator` with Lean's kernel and NanoDa), the proof outline and what is not claimed: [ergebnisse/rang-328.md](ergebnisse/rang-328.md). Files of the Palomar entry: `lean/comparator328.json`, `lean/palomar328/formalization.yaml`. The repository owner submitted it; it is registered as [PALOMAR-2026-12-03-000032, version 1](https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-03-000032&version=1), submitted from commit `f67037c`. No agent submits.

### ⟨3,2,5k+2⟩ in Lean

The statement, in `lean/MatMulRank/ChallengeFamily.lean` (line 97), with the same definitions as for ⟨4,2,4⟩:

```lean
theorem lower_bound_family (K : Type u) [Field K] (k : ℕ) (hk : 1 ≤ k) :
    24 * k + 11 ≤ tensorRank K 3 2 (5 * k + 2)
```

The proof is in `lean/MatMulRank/SolutionFamily.lean`; it transfers `YangBounds.Fam.lower_bound_family`. Machine checks on commit `3781880`, repeated on `0a32d03` (build, second run with `leanchecker`, and `lake comparator` with Lean's kernel and NanoDa), the proof outline and what is not claimed: [ergebnisse/schranke-familie.md](ergebnisse/schranke-familie.md). Files of the third Palomar entry: `lean/comparatorFamily.json`, `lean/palomarFamily/formalization.yaml`. The repository owner submitted it; it is registered as [PALOMAR-2026-11-30-000043, version 1](https://palomar-registry.org/entry.html?id=PALOMAR-2026-11-30-000043&version=1), submitted from commit `34e45d2`. No agent submits.

### ⟨3,2,5k+3⟩ in Lean

The statement, in `lean/MatMulRank/ChallengeFamily3.lean` (line 99), with the same definitions as for ⟨4,2,4⟩:

```lean
theorem lower_bound_family3 (K : Type u) [Field K] (k : ℕ) (hk : 2 ≤ k) :
    24 * k + 16 ≤ tensorRank K 3 2 (5 * k + 3)
```

The proof is in `lean/MatMulRank/SolutionFamily3.lean`; it transfers `YangBounds.Fam3.lower_bound_family3`. Machine checks on commit `ba6273f`, repeated on `76fdf7c` (build, second run with `leanchecker`, and `lake comparator` with Lean's kernel and NanoDa), the proof outline and what is not claimed: [ergebnisse/schranke-familie-3.md](ergebnisse/schranke-familie-3.md). Files of the Palomar entry: `lean/comparatorFamily3.json`, `lean/palomarFamily3/formalization.yaml`. The repository owner submitted it; it is registered as [PALOMAR-2026-12-03-000060, version 1](https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-03-000060&version=1), submitted from commit `f67037c`. No agent submits.

### ⟨3,2,m⟩ for large m in Lean

Two statements in one file, `lean/MatMulRank/ChallengeBundle6313.lean` (lines 100 and 107), with the same definitions as for ⟨4,2,4⟩:

```lean
theorem rank_three_two_yang_plus_one (K : Type u) [Field K] (m : ℕ) (hm : 12 ≤ m) :
    24 * m + 7 ≤ 5 * tensorRank K 3 2 m

theorem rank_three_two_slope_63_13 (K : Type u) [Field K] (m : ℕ) :
    63 * m ≤ 13 * tensorRank K 3 2 m
```

The proofs are in `lean/MatMulRank/SolutionBundle6313.lean`; they transfer `MatMulRank.yang_plus_one_from_twelve` and `YangBounds.lower_bound_slope_63_13`. Neither statement has an assumption on the characteristic. Machine checks of the pair on commit `f7252d9` (build, second run with `leanchecker`, and `lake comparator` with Lean's kernel and NanoDa, for both theorem names), the earlier checks of the first statement on `524a011`, a short outline and what is not claimed: [ergebnisse/schranken-32m.md](ergebnisse/schranken-32m.md). Comparator configuration: `lean/comparatorBundle6313.json`. Registered at Palomar as one entry, [PALOMAR-2026-12-10-000009](https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-10-000009&version=1), from commit `4578e6e`; metadata `lean/palomarBundle6313/formalization.yaml`.

### ⟨3,2,m⟩ below 5m in Lean (entry PALOMAR-2026-12-16-000056)

The nine statements are in `lean/MatMulRank/ChallengePappus.lean`, the proofs in `lean/MatMulRank/SolutionPappus.lean`, the Comparator configuration in `lean/comparatorPappus.json` and the metadata in `lean/palomarPappus/formalization.yaml`. Every restriction on the field is an explicit hypothesis: `∃ a : K, a ≠ 0 ∧ a ≠ 1` (at least three elements) or `(2 : K) ≠ 0`. Submitted by the repository owner at commit `0599b77`, registered as version 1. Stage 16 brought these files into the main tree (see `STATUS.md` and `LOG.md`).

### Files of the first Palomar entry (⟨4,2,4⟩)

The repository owner submitted the entry; it is registered as [PALOMAR-2026-11-26-000064, version 1](https://palomar-registry.org/entry.html?id=PALOMAR-2026-11-26-000064&version=1) for commit `53e9608` (see the status above). No agent submits.

| File | Content |
|---|---|
| `lean/MatMulRank/Challenge.lean` | statement file: definitions and theorem, imports only Mathlib |
| `lean/MatMulRank/Definitions.lean` | the definitions of the Challenge, character for character, for the Solution |
| `lean/MatMulRank/Solution.lean` | proof of the Challenge theorem from the project library `YangBounds` |
| `lean/comparator.json` | Challenge module, Solution module, theorem name, permitted axioms |
| `lean/formalization.yaml` | metadata of the entry (sources, AI disclosure, review status) |
| `palomar/ANFORDERUNGEN.md` | Palomar's requirements, with references to Palomar's rules (German) |
| `palomar/BELEGE.md` | one piece of evidence (command and output) per requirement (German) |

How to check them: build `lean/` as described in [lean/README.md](lean/README.md), or read the two job logs above. `palomar/BELEGE.md` records local runs, by an agent and outside Palomar's sandbox, of `lake comparator` (Lean kernel and NanoDa), of `con-ron` on the export, and of Palomar's own check functions (sections 1.7, 2 and 8, and again in section 9 on commit `a1e0deb`), with commands and output. The same local runs on the registered commit `53e9608` are recorded, as output of task N-01, in `palomar/nacharbeit/n-01-laeufe-53e9608.md` (section 10 of `palomar/BELEGE.md`).

<details>
<summary>Earlier state (Lean 4.19.0, lower bound only)</summary>

Up to stage 5 the project ran on Lean 4.19.0 with mathlib `c44e0c8`, and the result was the lower bound `YangBounds.Transponiert444.rank_four_two_four_ge_26` alone; the equality combined it with the known upper bound outside Lean. The project then also depended on the Lean package `fallnlove/mm325_proof` (package `mm325_lower_bound`); up to commit `ce94c42` the module `YangBounds/Basic.lean` imported it; commit `62c3dc6` replaced that import by the 21 Mathlib imports of the former dependency module, after which only a separate bridge module imported the package and no module in the import chain of the final theorem did. Stage 5 removed the bridge and the dependency, and task N-06 re-determined the import list of `Basic.lean` from this project's own build (now only `Mathlib.Data.Matrix.Basic`). This state is kept on the branch [`lean-4.19`](https://github.com/Justus42/matmul-rank-n2m/tree/lean-4.19) (commit `71240f81988ae10323af035c3273a45b5038ac3a`). Its machine checks: GitHub Actions run 45699204903, job 139504538345 (source state `c3c3884`); fresh-checkout build with lean4checker v4.19.0, 27 of 27 modules OK (run 45706606136, job 139530090202, commit `667df45`); the statement in a fresh file `lean/Zweitlauf/B016Aussage.lean` (run 45708303302, job 139535849738); repeated at `62c3dc6`, 29 of 29 modules OK (run 45833618872, job 139956567190). Details in [the note](ergebnisse/rang-444.md), section 2.

One public catalogue line already states this bound without proof; see "Related claims" in [the note](ergebnisse/rang-444.md).

</details>

## Exploratory results (outside the stages, unchecked)

The following results come from the exploration outside the stages. Their Lean files live under `erkundung/`; the reports in those folders record builds in GitHub Actions without `sorry` and with standard axioms only. Some have had statement comparisons or cross-readings by other models. None has status **geprüft** under `PROTOKOLL.md` section 5. Only results with a complete Lean proof are listed here.

| Format | Claim | Fields | Lean files (exploration) | Literature baseline |
|---|---|---|---|---|
| ⟨3,2,9⟩ | R = 45 | every field | `erkundung/steigung-150-31/lean/paket-a9-o/` | 44–45 (Yang; Hopcroft–Kerr) |
| ⟨n,2,m⟩, 4 ≤ n ≤ m | R ≥ (n+2)m + n − 2 | every field | `erkundung/n2n/lean/paket-buendel/` (with `paket-rechteck`, `paket-quadrat`, `paket-n4`, `paket-425`) | (n+2)m + n − 3 (Yang) |
| ⟨4,2,5⟩ | R = 32 | characteristic ≠ 2; the lower bound 32 holds over every field | `erkundung/n2n/lean/paket-425/`, `erkundung/n2n/lean/paket-425-obergrenze/` | 31–32 in characteristic ≠ 2 (Yang; AlphaEvolve) |
| ⟨n,p,m⟩, 4 ≤ n ≤ m, p ≥ 3 | R ≥ (n+p)m + n − 1 | every field | `erkundung/format-npm/lean/paket-stapleton/` | (n+p)m + n − 2 claimed by Stapleton (Zenodo 24732045; only the author's description was consulted) |

- The bound for ⟨n,2,m⟩ is one above Yang's for every 4 ≤ n ≤ m. It is attained at ⟨4,2,4⟩ (26, every field) and ⟨4,2,5⟩ (32, characteristic ≠ 2), so its constant cannot be improved in general.
- The bound for ⟨n,p,m⟩ with p ≥ 3 is not new everywhere. Published bounds are stronger at some formats, including Peng–Wu at ⟨3,4,4⟩ and ⟨4,4,4⟩; Bläser's bound for square formats matches it at ⟨8,8,8⟩ and exceeds it at larger cubes; over ℂ, Landsberg matches or exceeds it at selected formats near the diagonal. A format-by-format comparison is in `erkundung/opus-grenzverschiebung.md` (German); it is not exhaustive and does not establish novelty elsewhere.
- Further work on ⟨n,p,m⟩ (written arguments, cross-read by other models, not machine-checked) is mapped in `erkundung/LANDKARTE.md` (German).

## Stages

0. Rebuild the existing Lean proof for ⟨3,2,5⟩ and confirm the starting table.
1. Formalize the bounds of Yang's third version in Lean.
2. Attack ⟨4,2,4⟩ from both sides: a proof of 26, or a scheme with 25.
3. A short exploration of ⟨4,2,5⟩ and ⟨3,2,7⟩: does an attack on a further format pay off?
4. A narrow attack on ⟨3,2,7⟩.
5. Port of the Lean library for the Palomar registry, and a second reading of the written ⟨3,2,7⟩ argument without Lean.
6. The ⟨3,2,7⟩ argument in Lean: rank 35.
7. A short exploration: does the core of the ⟨3,2,7⟩ proof carry further in the family ⟨3,2,m⟩?
8. The lower bound 24k + 11 for the family ⟨3,2,5k+2⟩ in Lean.
9. Follow-up: reading of sources that were not reachable, review of the files for a third registry entry, small corrections.
10. An attempt on the formats ⟨4,2,m⟩, starting with ⟨4,2,5⟩; it did not reach a result (see the log).
11. The lower bound 24k + 16 for the family ⟨3,2,5k+3⟩ in Lean.
12. The rank 40 of ⟨3,2,8⟩ in Lean.
13. A first bound with slope above 24/5 for ⟨3,2,m⟩ in Lean (see `PROTOKOLL.md`); contained in the result of stage 15.
14. One above Yang's bound for ⟨3,2,m⟩, m ≥ 12, and the slope 1647/340 in Lean.
15. The slope 63/13 for ⟨3,2,m⟩ in Lean, in one statement file with the bound of stage 14 for m ≥ 12.
16. Algorithms below 5m and the bounds of the entry PALOMAR-2026-12-16-000056 in the main tree; this stage ran without an orchestrator.

The full working rules are in [PROTOKOLL.md](PROTOKOLL.md) (German).

## How this project works

This is an experiment in AI-driven mathematical research, run by a non-mathematician.

- The mathematical work is done by AI models: an orchestrating Claude session (Anthropic) that assigns single tasks to further Claude sessions. Task sessions that reported their model reported `claude-opus-5-5` (`LOG.md`); the commit trailers mostly name Claude Opus 5.5. Models from other families are used only for cross-checks: GPT 6.2 Sol (OpenAI, via OpenRouter) for independent statement checks and second readings, and earlier a Gemini model (Google). The full AI disclosure for ⟨4,2,4⟩ is in Section 8 of [the note](ergebnisse/rang-444.md). No human mathematician has reviewed the results.
- No claim counts because a model says so. A lower bound counts only with a Lean proof that builds without `sorry`, uses only standard axioms, and whose statement was independently compared with the claim. A scheme counts only if two independently written exact-arithmetic checkers accept it.
- Failed approaches are kept in `versuche/`.

The list above describes the stages (0 to 16, up to 14 December 2026; stage 16 was coordinated by the separate chat described below instead of an orchestrator). In parallel, since 1 December 2026, the work continues as an exploration outside the stages, organised differently:

- A separate Claude chat coordinates. It writes the tasks, reads every result against its sources, recomputes what it can by hand or with small scripts, and records each step in `LOG.md`.
- Written arguments come from a ChatGPT chat, Claude Fable (Anthropic), the Gemini app and coding agents. Lean files, enumeration scripts and second readings come as pull requests from coding agents: Claude Code (Opus 5.5), Codex (GPT 6.3 Astra and GPT 6.2 Sol, OpenAI) and Antigravity (Gemini 4 Neon and Hydrogen, Google). Each agent's report names the model and the commands it ran.
- Different models read each other's arguments. A chain counts as read twice only when a second model or the coordinating chat has gone through it step by step.
- Justus decides what is merged, what is published and what is submitted. No agent contacts anyone outside the repository.
- The exploratory results have no status in the sense below. The results are listed separately under "Exploratory results"; the written arguments are in `erkundung/` (in German).
- The words "proved" and "solved" are used only for items with status **geprüft** (verified).

## Status words

| German (used in this repo) | Meaning |
|---|---|
| vermutet | idea without evidence |
| behauptet | claimed, not yet verified |
| geprüft | verified by the rules above |
| widerlegt | refuted |
| aufgegeben | stopped, with the reason recorded |

## Maintainer and citation

Maintained by Justus Jeserigk, ORCID [0000-0002-4796-075X](https://orcid.org/0000-0002-4796-075X). To cite a result, cite its Palomar entry; each entry page offers a BibTeX record under "Cite this".

## Credit

The results this project builds on belong to their authors:

- J. E. Hopcroft, L. R. Kerr, *On minimizing the number of multiplications necessary for matrix multiplication*, Technical Report 69-44, Cornell University (1969), and SIAM J. Appl. Math. 20 (1971)
- J. Yang, *New lower bounds on tensor rank of (n,2,m) matrix multiplication with GPT-6*, arXiv:2609.14393
- A. Tsyganov, U. Parkina, S. Samsonov, M. Rakhuba, *A lower bound for ⟨3,2,m⟩ matrix multiplication*, arXiv:2609.22054
- S. Alejos Zapata, Lean repository github.com/Sergio280/lean-kronecker-tensor-rank: an earlier, independent Lean formalisation of Yang's bounds for ⟨3,2,m⟩ (not used here)
- C. Wang, *Automated Lower Bounds for Bilinear Complexity over Finite Fields*, arXiv:2603.07280
- Stapleton, lower bounds for ⟨n,p,m⟩ over every field, Zenodo 24732045 (claimed; used as the reference point of the exploration above)
- M. Kauers, J. Moosbauer, *Some New Non-Commutative Matrix Multiplication Algorithms of Size (n,m,6)*, arXiv:2306.00882

A Lean formalization of someone else's theorem remains their theorem.

## License

Apache License 2.0, see [LICENSE](LICENSE). Third-party material keeps its own license.
