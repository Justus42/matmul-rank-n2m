# matmul-rank-n2m

How many multiplications are needed, at minimum, to multiply small matrices?

This repository works on the exact **tensor rank** R_K(⟨n,p,m⟩) of multiplying an n×p by a p×m matrix over a field K, that is, the least number of products in a bilinear algorithm. The main focus is ⟨n,2,m⟩, above all ⟨3,2,m⟩. Results count only as Lean 4 proofs checked under the project's rules. The research and the formalization are done by AI models; **no human mathematician was involved** in writing or reviewing the mathematics (see [How the work is done](#how-the-work-is-done)).

## Results

Only statements with status **geprüft** (verified under [`PROTOKOLL.md`](PROTOKOLL.md), Section 5) that are registered at the Palomar registry. Lean 4.36.0, Mathlib v4.36.0. All theorems are in the namespace `MatMulRank` and use the definitions of [`lean/MatMulRank/Challenge.lean`](lean/MatMulRank/Challenge.lean). "Every field" means no assumption beyond `[Field K]`; "≥ 3 elements" is the hypothesis `∃ a : K, a ≠ 0 ∧ a ≠ 1`; "2 ≠ 0" is `(2 : K) ≠ 0`. R(m) is short for R(⟨3,2,m⟩).

| Format | Statement | Fields | Previously | Lean theorem | Palomar entry | Details |
|---|---|---|---|---|---|---|
| ⟨4,2,4⟩ | R = **26** | every field | 25 ≤ R ≤ 26 (Yang; Hopcroft–Kerr) | `rank_four_two_four_eq_26` | [2026-11-26-000064](https://palomar-registry.org/entry.html?id=PALOMAR-2026-11-26-000064&version=1) | [note](ergebnisse/rang-444.md) |
| ⟨3,2,7⟩ | R = **35** | every field | 34 ≤ R ≤ 35 | `rank_three_two_seven_eq_35` | [2026-11-29-000120](https://palomar-registry.org/entry.html?id=PALOMAR-2026-11-29-000120&version=1) | [note](ergebnisse/rang-327.md) |
| ⟨3,2,8⟩ | R = **40** | every field | 39 ≤ R ≤ 40 | `rank_three_two_eight_eq_40` | [2026-12-03-000032](https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-03-000032&version=1) | [note](ergebnisse/rang-328.md) |
| ⟨3,2,5k+2⟩, k ≥ 1 | R ≥ **24k + 11** | every field | 24k + 10 (Yang) | `lower_bound_family` | [2026-11-30-000043](https://palomar-registry.org/entry.html?id=PALOMAR-2026-11-30-000043&version=1) | [note](ergebnisse/schranke-familie.md) |
| ⟨3,2,5k+3⟩, k ≥ 2 | R ≥ **24k + 16** | every field | 24k + 15 (Yang) | `lower_bound_family3` | [2026-12-03-000060](https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-03-000060&version=1) | [note](ergebnisse/schranke-familie-3.md) |
| ⟨3,2,m⟩, m ≥ 12 | 5R ≥ **24m + 7** | every field | 5R ≥ 24m + 2 (Yang) | `rank_three_two_yang_plus_one` | [2026-12-10-000009](https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-10-000009&version=1) | [note](ergebnisse/schranken-32m.md) |
| ⟨3,2,m⟩, every m | **63m ≤ 13R** | every field | slope 24/5 (Yang; Tsyganov et al.) | `rank_three_two_slope_63_13` | same entry | [note](ergebnisse/schranken-32m.md) |
| ⟨3,2,16⟩ | R = **79** | every field | 79 ≤ R ≤ 80 | `rank_16` | [2026-12-16-000056](https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-16-000056&version=1) | [metadata](lean/palomarPappus/formalization.yaml) |
| ⟨3,2,13⟩ to ⟨3,2,15⟩ | R = **64, 69, 74** | ≥ 3 elements | 64–65, 69–70, 74–75 | `ranks_13_to_15` | same entry | same |
| ⟨3,2,m⟩, m ≥ 3 | R ≤ **5m − ⌊m/16⌋**; R ≤ **5m − ⌊2m/25⌋** | every field; ≥ 3 elements | 5m (Hopcroft–Kerr) | `upper_floor16`, `upper_floor25` | same entry | same |
| ⟨3,2,m⟩, every m | **165m ≤ 34R**; **1626m ≤ 335R** | every field; 2 ≠ 0 | 63m ≤ 13R | `lower_all`, `lower_ne_two` | same entry | same |
| ⟨3,2,25⟩, ⟨3,2,99⟩ | 122 ≤ R(25) ≤ 123; 481 ≤ R(99) ≤ 486 | ≥ 3 elements (lower bounds: every field) | 122–125; 480–495 | `rank_25_bounds`, `rank_99_bounds` | same entry | same |
| ⟨3,2,m⟩, m → ∞ | R/m → L, 165/34 ≤ L ≤ 79/16; L ≥ 1626/335 if 2 ≠ 0; L ≤ 54/11 for ≥ 3 elements | every field | 63/13 ≤ R/m ≤ 5 for m ≥ 3; convergence not shown | `limit_bounds` | same entry | same |
| ⟨n,2,m⟩, 4 ≤ n ≤ m | R ≥ **(n+2)m + n − 2** | every field | (n+2)m + n − 3 (Yang) | `yang_plus_one_all` | [2026-12-19-000180](https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-19-000180&version=1) | [overview](lean/palomarPlusOne/OVERVIEW.md) |
| ⟨n,p,m⟩, 4 ≤ n ≤ m, p ≥ 3 | R ≥ **(n+p)m + n − 1** | every field | (n+p)m + n − 2 (Stapleton); not new at every format | `stapleton_plus_one_all`; both rows in one formula: `plus_one_bundle` | same entry | same |
| ⟨3,3,m⟩, m ≥ 5 | R ≥ **6m + 2** | every field | 6m + 1 (Stapleton) | `three_three_plus_one_ge_five` | same entry | same |
| ⟨4,2,5⟩ | R = **32** | 2 ≠ 0 (R ≥ 32 over every field, from `yang_plus_one_all`) | 31 ≤ R ≤ 32 (Yang; AlphaEvolve) | `rank_four_two_five_eq_32` | same entry | same |

The column "Previously" gives the best bounds the project's literature checks found before; those checks are not exhaustive, so novelty is claimed only "to our knowledge". The upper bounds 26, 35 and 40 are the Hopcroft–Kerr values, here with explicit algorithms checked in Lean. Remarks on each row, the files of each entry and the submitted commits: [`ergebnisse/einzelheiten-lean.md`](ergebnisse/einzelheiten-lean.md) (German). Status and the verification record of every statement: [`pruefvermerke/README.md`](pruefvermerke/README.md) (German).

Palomar entries are registrations with machine checks (Lean kernel, NanoDa, con-ron) and an AI-mediated comparison of statement and claim. Palomar states that this is neither human peer review nor a novelty certificate. To cite a result, cite its Palomar entry.

Also verified here, but not new: formalizations of Yang's bounds R(⟨3,2,m⟩) ≥ ⌈(24m+2)/5⌉ for m ≥ 3 and R(⟨n,2,m⟩) ≥ (n+2)m + n − 3 for 4 ≤ n ≤ m, of R(⟨3,2,6⟩) = 30, and of R(⟨3,2,5⟩) = 25 (lower bound of Tsyganov et al., upper bound by an algorithm checked over ℤ); claim numbers B-002, B-003, B-006 and B-001 in [`pruefvermerke/README.md`](pruefvermerke/README.md). A Lean formalization of someone else's theorem remains their theorem.

### ⟨3,2,m⟩ at a glance

| m | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| R, every field | 11 | 15 | 20 | 25 | 30 | **35** | **40** | 44–45 | 49–50 | 54–55 | **59**–60 | **64**–65 | **69**–70 | **74**–75 | **79** |
| R, ≥ 3 elements | 11 | 15 | 20 | 25 | 30 | **35** | **40** | 44–45 | 49–50 | 54–55 | **59**–60 | **64** | **69** | **74** | **79** |

Bold: improved here over the earlier bounds. Lower bounds for m ≤ 6 and 9 ≤ m ≤ 11 are from the literature (sources in [`ergebnisse/einzelheiten-lean.md`](ergebnisse/einzelheiten-lean.md), Section 3); upper bounds are 5m (Hopcroft–Kerr; 11 for m = 2) except where the table above improves them. At m = 12, 59 follows from the family bound with k = 2 and from 5R ≥ 24m + 7.

## Where we stand

**Next submission.** Stage 18 ([`PROTOKOLL.md`](PROTOKOLL.md) version 0.22, Section 3) is to bring an existing Lean proof of **R(⟨3,2,9⟩) = 45 over every field** from the exploration into the main tree `lean/` and check it under Section 5.1. Until then it has no status; the checked range is 44 ≤ R(⟨3,2,9⟩) ≤ 45.

**Open questions** (no results claimed):

- the exact rank of ⟨3,2,m⟩ at m = 9 to 12, and at m = 13 to 15 over 𝔽₂;
- R(⟨4,2,5⟩) in characteristic 2: 32 or 33;
- the limit L of R(⟨3,2,m⟩)/m, now between 165/34 and 79/16;
- how far the "plus one" bounds for ⟨n,p,m⟩ and ⟨3,3,m⟩ (one above Yang's and Stapleton's) can be raised, and where the Hopcroft–Kerr algorithms are optimal.

Work on such questions outside the stages is mapped in [`erkundung/LANDKARTE.md`](erkundung/LANDKARTE.md) and [`erkundung/stand.yml`](erkundung/stand.yml) (German); none of it has status. Day-to-day state: [`STATUS.md`](STATUS.md); full log: [`LOG.md`](LOG.md); earlier stages: [`archiv/`](archiv/) (all German).

## How to check

- **Build.** [`lean/README.md`](lean/README.md) gives the layout and the commands (`lake exe cache get`, `lake build`, axiom report); its text still describes the state of the first entry, ⟨4,2,4⟩, so a build today shows more Challenge files with `sorry` and more theorems in the axiom report. Every Challenge file contains its theorem with `sorry` on purpose, as Palomar requires; the proof is in the matching Solution file.
- **Workflows** in [`.github/workflows/`](.github/workflows/): `lean-project.yml` (build, no unintended `sorry`, only the axioms `propext`, `Classical.choice`, `Quot.sound`), `zweitlauf.yml` (fresh checkout and kernel re-check with `leanchecker`), `comparator.yml` (`lake comparator` with the Lean kernel and NanoDa for each Challenge/Solution pair, configured by the `lean/comparator*.json` files: one per entry, plus two for statements of stages 13 and 14 that were not submitted).
- **Run numbers and reports** for each statement: the notes under [`ergebnisse/`](ergebnisse/), the final-run reports under [`lean/prosa/`](lean/prosa/), and `review.notes` in each `lean/palomar*/formalization.yaml`.

## How the work is done

This is an experiment in AI-driven mathematical research, coordinated by a non-mathematician.

- **AI models do the research and the checking** under the rules of [`PROTOKOLL.md`](PROTOKOLL.md) (German). Up to stage 15 an orchestrating Claude session (Anthropic) assigned single tasks to further Claude sessions; task sessions that recorded their model name Claude Opus 5.5, the orchestrator's model is not recorded ([AI disclosure](ergebnisse/rang-444.md#8-ai-disclosure)). Since stage 16 a coordinating Claude chat writes the tasks. Models of other families are used for cross-checks: GPT 6.2 Sol (OpenAI) for independent statement comparisons; for second readings, red-team readings and literature watches ChatGPT and GPT 6.3 Astra (OpenAI; Astra through the coding agent Codex) and Gemini models (Google; Gemini 4 Neon, Hydrogen and Helium through the coding agent Antigravity, others in the Gemini app). In the exploration outside the stages, these models and Claude Fable also contribute written arguments and Lean files; each report names its model.
- **Justus Jeserigk coordinates.** He decides what is merged, sets the status since stage 16, and alone submits to Palomar. No agent contacts anyone outside the repository.
- **No human mathematician was involved.** No person with training in the field wrote or reviewed the proofs.
- **No claim counts because a model says so.** A proof counts only if Lean builds it without `sorry` and with standard axioms only, in GitHub Actions, and if two independent readers (a fresh Claude session without the authors' history, often the same model, and a model of another family) confirm that the Lean statement is the claimed one. An algorithm counts only if two independently written exact-arithmetic checkers accept it (for the entry of 16 December the second checker read the JSON certificates; their agreement with the coefficient tables in Lean was not checked separately).
- Failed approaches are kept in [`versuche/`](versuche/).

### Status words

| German (used in this repo) | Meaning |
|---|---|
| vermutet | idea without evidence |
| behauptet | claimed, not yet verified |
| geprüft | verified under the rules above |
| widerlegt | refuted |
| aufgegeben | stopped, with the reason recorded |

The words "proved" and "solved" are used only for statements with status **geprüft**.

## Maintainer and citation

Maintained by Justus Jeserigk, ORCID [0000-0002-4796-075X](https://orcid.org/0000-0002-4796-075X). To cite a result, cite its Palomar entry; each entry page offers a BibTeX record under "Cite this".

## Credit

The results this project builds on belong to their authors:

- J. E. Hopcroft, L. R. Kerr, *On minimizing the number of multiplications necessary for matrix multiplication*, Technical Report 69-44, Cornell University (1969), and SIAM J. Appl. Math. 20 (1971)
- J. Yang, *New lower bounds on tensor rank of (n,2,m) matrix multiplication with GPT-6*, arXiv:2609.14393
- A. Tsyganov, U. Parkina, S. Samsonov, M. Rakhuba, *A lower bound for ⟨3,2,m⟩ matrix multiplication*, arXiv:2609.22054
- M. Drake Stapleton, *Universal Arbitrary-Field Matrix Multiplication Tensor Rank Lower Bounds: R_K(⟨3,3,m⟩) ≥ 6m + 1 and R_K(⟨n,l,m⟩) ≥ (n+l)m + n − 2*, Paper 68, doi:10.5281/zenodo.24732045
- S. Alejos Zapata, Lean repository github.com/Sergio280/lean-kronecker-tensor-rank: an earlier, independent Lean formalisation of Yang's bounds for ⟨3,2,m⟩ (not used here)
- C. Wang, *Automated Lower Bounds for Bilinear Complexity over Finite Fields*, arXiv:2603.07280 (title of version 11)
- M. Kauers, J. Moosbauer, *Some New Non-Commutative Matrix Multiplication Algorithms of Size (n,m,6)*, arXiv:2306.00882
- A. Novikov et al., *AlphaEvolve: A coding agent for scientific and algorithmic discovery*, arXiv:2506.13131: the decomposition of ⟨2,4,5⟩ with 32 products and coefficients in ℤ[1/2], permuted here to give R(⟨4,2,5⟩) ≤ 32 when 2 ≠ 0

A Lean formalization of someone else's theorem remains their theorem.

## License

Apache License 2.0, see [LICENSE](LICENSE). Third-party material keeps its own license.
