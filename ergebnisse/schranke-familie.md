# A lower bound for the tensor rank of ⟨3,2,5k+2⟩ over every field: 24k + 11, machine-checked

*29 November 2026, revised 30 November 2026. Approved as a result of this repository by the repository owner on 29 November 2026. No human mathematician has reviewed the proof.*

## 1. Statement

Let R_K(⟨n,l,m⟩) be the tensor rank of the bilinear map that multiplies an n×l matrix by an l×m matrix over a field K, i.e. the smallest r such that there are linear forms α_t, β_t and matrices C_t (t < r) with A·B = Σ_t α_t(A) β_t(B) C_t for all A, B.

**Claim.** For every field K and every natural number k ≥ 1, R_K(⟨3,2,5k+2⟩) ≥ 24k + 11.

The claim is one Lean 4 theorem, verbatim (`lean/MatMulRank/ChallengeFamily.lean`, line 97, statement; `lean/MatMulRank/SolutionFamily.lean`, line 33, proof):

```lean
theorem lower_bound_family (K : Type u) [Field K] (k : ℕ) (hk : 1 ≤ k) :
    24 * k + 11 ≤ tensorRank K 3 2 (5 * k + 2)
```

in namespace `MatMulRank`. The definitions `MatMulRank.BilinearAlgorithm` and `MatMulRank.tensorRank` are those of the two earlier results ([rang-444.md](rang-444.md), [rang-327.md](rang-327.md)): the block of shared definitions of `ChallengeFamily.lean` is character for character that of `Challenge.lean` and `Challenge327.lean`. The Solution transfers the project theorem `YangBounds.Fam.lower_bound_family` (`lean/YangBounds/FamEndsatz.lean`, line 39).

What was known, and what this adds:

| | m = 5k+2 | k = 1 (m = 7) | k = 2 (m = 12) |
|---|---|---|---|
| Lower bound of Yang [Yang26, Theorem 1], ⌈(24m+2)/5⌉ | 24k + 10 | 34 | 58 |
| **Lower bound of this note** | **24k + 11** | 35 | **59** |
| Upper bound, formula of Hopcroft and Kerr [HK69, Theorem 1], 5m | 25k + 10 | 35 | 60 |

- For k = 1 the claim is the lower bound of [rang-327.md](rang-327.md) (there with the upper bound, so the rank is 35). It is reached here by a different route, without the case distinction of that proof. In Lean: `MatMulRank.lower_bound_family_check_k_one` (`lean/MatMulRank/FamilyCheck.lean`, line 21).
- For k ≥ 2 the bound is, to our knowledge, new (literature checks of 29 November 2026 aimed at the family, `lit/WACHE.md` and `lit/LESUNG-2026-11-29-S9.md`; earlier checks of 26 November 2026 concerned ⟨3,2,7⟩ and ⟨4,2,4⟩). Tsyganov et al. [TPSR26] prove R(⟨3,2,m⟩) > 24m/5, which for m = 5k+2 gives the same 24k + 10 as Yang's bound.
- **The rank is not determined for k ≥ 2.** The gap between this bound and the Hopcroft–Kerr formula is k − 1. The upper bound is not formalised in this repository for k ≥ 2 and is not part of the Lean statement.

## 2. Verification record

Lean 4.36.0, Mathlib v4.36.0 (commit `fc4f59e577feb1a4956671bc04ac18aaaf8cd842`). Machine checks in GitHub Actions on commit `378188088db29f26bae6f5ffe5763daf282e3200` (branch `stufe8`):

| Check | Run | Result |
|---|---|---|
| Build (`lean-project.yml`) | 46292329777, job 141438483618 | build successful; no `sorry` except the intended ones in the three statement files; `MatMulRank.lower_bound_family` and `YangBounds.Fam.lower_bound_family` depend only on `propext`, `Classical.choice`, `Quot.sound` |
| Second run (`zweitlauf.yml`) | 46292329779, job 141439182642 | fresh checkout, build, kernel re-check of the project modules with `leanchecker` (80 of 80 modules) |
| Comparator (`comparator.yml`) | 46292329751, job 141438483348 | `lake comparator` accepts `MatMulRank.SolutionFamily` against `MatMulRank.ChallengeFamily` with Lean's kernel and NanoDa; `con-ron` accepts the Solution export; a control run without `Classical.choice` among the permitted axioms fails as expected |

Later runs: stage 9 corrected a comment in `MatMulRank/SolutionFamily.lean` and extended the workflow check of the shared definitions to all three statement files; no statement and no proof changed. On commit `0a32d03b849b9edd4520cd3fac2432e6348d9310` (`main`) the three checks were repeated with the same results: build 46316022955 (job 141513048618), second run 46316020050 (job 141513619777, 80 of 80 modules), comparator 46315994252 (job 141516470965); record in `LOG.md`.

Details and output: `lean/prosa/s8_19_schlusslauf.md` and `pruefvermerke/B-036.md` (German). The branch was merged into `main` as commit `7701b36f676af0d3b718647ed263253eff994958`; between `3781880` and that merge, no file under `lean/` other than the report `lean/prosa/s8_19_schlusslauf.md` and no workflow changed.

Statement check: the statement of `ChallengeFamily.lean` was compared with the claim independently by a reviewing model instance and by GPT 6.2 Sol (`erkundung/s8-06-aussagen-abgleich.md`, `erkundung/s8-abgleich/openrouter/antwort-sol.md`); the file has not changed since. Status in this repository: geprüft (B-036, `pruefvermerke/B-036.md`).

## 3. Proof outline

Write m = 5k+2 and r = 24k+10. Then (24m+2)/5 = r is an integer, so a decomposition of length r would turn every inequality of Yang's argument into an equality. The proof excludes this equality case.

1. **Lengths below r** are excluded by Yang's Theorem 1, formalised in this repository (`YangBounds.YangN3.yang_n3_infinite`).
2. **Reduction to an infinite field.** A lower bound for all infinite extension fields gives the bound over K (`YangBounds.le_tensorRank_of_infinite`, with the field of rational functions K(X)).
3. **Frame** (`YangBounds.Fam.frame_gen`, `FamFrame.lean`, line 55, stated for all m and all lengths). Over an infinite field, a decomposition of length r has no zero form α_t (`no_zero_forms_fam`). A change of basis and a rescaling give a decomposition of the same length that satisfies Yang's normalisation, has α_t(e₀₀) = 1 for every t, and has the fibre property: two indices with the same point (α_t(e₁₀), α_t(e₂₀)) have equal forms α_t, or both forms have rank 1 as 3×2 matrices.
4. **Core** (`YangBounds.Fam.kern_fam`, `FamKern.lean`, line 30). No decomposition with these three properties exists, over any field:
   - the equality case fixes the ranks of Yang's maps L and H (4k+2 and 2k+2) and the dimensions of two further spaces N and S (3k and 3k−2); the kernel K′ of x ↦ Σ_t x_t C_t has dimension 9k+4 (`restfall_fam`, `spaces_fam`);
   - **the dimension bound** (`YangBounds.S8.kpp_dim_bound_alg`, `S8KppAnwendung.lean`, line 83): for K″ = K′ + a₁K′ + a₂K′ (entrywise products in K^r, with a_i = (α_t(e_{i0}))_t) and every decomposition of ⟨3,2,m⟩ of any length with α_t(e₀₀) = 1 for all t, dim K″ + 3m ≤ 3·dim K′ + dim f₀(N). Here it gives dim K″ ≤ 15k+6; together with r ≤ dim K″ + dim K′ this fixes dim K″ = 15k+6 = 3m (`kpp_fam`). This step replaces the description of K′ and K″ in two cases in the proof for m = 7;
   - K″ is a module over the polynomial functions in a₁, a₂. Decomposing it along the fibres of t ↦ (a₁(t), a₂(t)) shows that exactly 18k+8 of the forms α_t have rank 1 and 6k+2 have rank 2 (`satzG_G0_G3_fam`);
   - in place of the single vector w of the proof for m = 7 there is a space V₀ = f₀(S) of dimension 3k−2. For every index z of rank 2 some v ∈ V₀ is nonzero at z (`G4'_fam`), while a local computation with the Brent equations at z shows that every v ∈ V₀ vanishes at z (`local_fam`). Since 6k+2 > 0, this is a contradiction.

The list of the 25 Lean statements with their dependencies is `lean/prosa/s8_familie_bauplan.md` (German). The exploration that led to it is `erkundung/s7-einschaetzung.md`; it has no review status, and the correctness of the result rests on the Lean kernel, not on that prose.

## 4. What the result depends on

Lean's kernel, Mathlib v4.36.0, the axioms `propext`, `Classical.choice`, `Quot.sound`, and the definitions in the block of shared definitions of `ChallengeFamily.lean`. No `native_decide`, no `Lean.ofReduceBool`.

## 5. What is not claimed

- No human mathematician has reviewed the proof. The intermediate Lean statements were not reviewed separately; only the final statement was compared with the claim.
- Novelty is "to our knowledge": it rests on the literature checks recorded in `lit/`, which are not a complete survey. Four sources that could not be reached at first (Burichenko 2024; Alekseev 2014 and 2015; Alekseev and Smirnov 2013) treat ⟨3,2,3⟩, ⟨m,2,2⟩, ⟨4,2,2⟩ and ⟨5,2,2⟩ and no format of this note (`lit/LESUNG-2026-11-29-S9.md`).
- The rank of ⟨3,2,5k+2⟩ is not determined for k ≥ 2 (section 1). Nothing is claimed for m not of the form 5k+2: the argument uses that Yang's bound is attained without rounding.
- The upper bound 25k + 10 is quoted from [HK69], not proved here for k ≥ 2.
- The result is registered in the Palomar registry as [PALOMAR-2026-11-30-000043, version 1](https://palomar-registry.org/entry.html?id=PALOMAR-2026-11-30-000043&version=1) (added to this note on 30 November 2026). The repository owner submitted it on 30 November 2026 from commit `34e45d2a0e24d2a855e5a5e1efa89273cc0d42a5`, with `lean/comparatorFamily.json` and `lean/palomarFamily/formalization.yaml`. This is a registration with machine checks and an automated review, not human peer review and not a certificate of novelty. No agent of this project read the registry record directly; the identifier is taken from screenshots by the repository owner. No agent submits.

## 6. Sources

- [Yang26] J. Yang, *New lower bounds on tensor rank of (n,2,m) matrix multiplication with GPT-6*, arXiv:2609.14393, version 3 of 12 October 2026.
- [HK69] J. E. Hopcroft, L. R. Kerr, *On minimizing the number of multiplications necessary for matrix multiplication*, Cornell University, Department of Computer Science, Technical Report 69-44 (September 1969), hdl:1813/5902.
- [TPSR26] Tsyganov, Parkina, Samsonov, Rakhuba, *A lower bound for ⟨3,2,m⟩ matrix multiplication*, arXiv:2609.22054 (R(⟨3,2,m⟩) > 24m/5 and the rank of ⟨3,2,5⟩; related work, not used in this proof).

## 7. AI disclosure

This work was done by AI models, directed by the repository owner, who is not a mathematician. An orchestrating Claude session (Anthropic) assigned single tasks to further Claude sessions, which wrote the exploration, the plan of the proof, the Lean formalisation, the statement and solution files, the reviews and the literature checks. Model names are given only where the repository records them; see [rang-444.md](rang-444.md), section 8. For stages 7 and 8 the project log records no model names of the task sessions, except a literature watch of stage 7 that reports claude-opus-5-5 (`lit/WACHE.md`); commit trailers of a separate Claude session, which prepared the rules of these stages and this note, name "Claude Fable 5.2". Two requests went to models of another family: GPT 6.2 Astra (OpenAI) read a prose version of one stretch of the proof with the question at which step an inference fails, and GPT 6.2 Sol (OpenAI) compared the statement with the claim.

All rules, failed attempts and review records are in the repository (`PROTOKOLL.md`, `versuche/`, `pruefvermerke/`, `LOG.md`, `archiv/`).
