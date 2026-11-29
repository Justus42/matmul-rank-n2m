# The tensor rank of ⟨3,2,7⟩ is 35 over every field: a machine-checked proof

*29 November 2026. Approved as a result of this repository by the repository owner on 29 November 2026. No human mathematician has reviewed the proof.*

## 1. Statement

Let R_K(⟨n,l,m⟩) be the tensor rank of the bilinear map that multiplies an n×l matrix by an l×m matrix over a field K, i.e. the smallest r such that there are linear forms α_t, β_t and matrices C_t (t < r) with A·B = Σ_t α_t(A) β_t(B) C_t for all A, B.

**Claim.** For every field K, R_K(⟨3,2,7⟩) = 35.

The claim is one Lean 4 theorem, verbatim (`lean/MatMulRank/Challenge327.lean`, line 95, statement; `lean/MatMulRank/Solution327.lean`, line 33, proof):

```lean
theorem rank_three_two_seven_eq_35 (K : Type u) [Field K] : tensorRank K 3 2 7 = 35
```

in namespace `MatMulRank`. The definitions `MatMulRank.BilinearAlgorithm` and `MatMulRank.tensorRank` are those of the first result of this repository ([rang-444.md](rang-444.md)): the block of shared definitions of `Challenge327.lean` is character for character that of `Challenge.lean`. The Solution transfers the project theorem `YangBounds.K327.rank_eq_35` (`lean/YangBounds/K327Endsatz.lean`, line 51), which combines

- **Lower bound 35: to our knowledge the first proof of this bound (literature checks of 26 and 29 November 2026, `lit/`).** `YangBounds.K327.lower_bound_35 (K : Type u) [Field K] : 35 ≤ tensorRank K 3 2 7` (`lean/YangBounds/K327Endsatz.lean`, line 40).
- **Upper bound 35: known.** R(⟨3,2,7⟩) ≤ 35 is the value of the formula ⌈(3pn + max(n,p))/2⌉ of Hopcroft and Kerr [HK69, Theorem 1; HK71] for p = 3, n = 7. In Lean: `YangBounds.Upper3x2x7.rank_three_two_seven_le_35` (`lean/YangBounds/Upper3x2x7.lean`, line 224), an explicit algorithm with 35 products and integer coefficients in {−2, …, 2} (`verfahren/3x2x7-r35-hk71.json`), built by the project along the lines of the Hopcroft–Kerr construction; its tensor identity is checked by the Lean kernel over the integers, without division, so it holds over every field, including characteristic 2; and the scheme was accepted by two independently written exact checkers.

Previously known: 34 ≤ R(⟨3,2,7⟩) ≤ 35, the proved lower bound being Yang's [Yang26, Theorem 1: R(⟨3,2,m⟩) ≥ ⌈(24m+2)/5⌉ for m ≥ 3]. Hopcroft and Kerr conjectured in their technical report [HK69, pp. 27–28] that their algorithm is optimal for all p and n, which for ⟨3,2,7⟩ means 35; they proved no lower bound for this format.

## 2. Verification record

Lean 4.36.0, Mathlib v4.36.0 (commit `fc4f59e577feb1a4956671bc04ac18aaaf8cd842`). Machine checks in GitHub Actions on commit `2b72fe7` (the merge of the proof into `main`):

| Check | Run | Result |
|---|---|---|
| Build (`lean-project.yml`) | 46264702341, job 141351960730 | build successful; no `sorry` except the intended ones in the two statement files; `MatMulRank.rank_three_two_seven_eq_35` and `YangBounds.K327.rank_eq_35` depend only on `propext`, `Classical.choice`, `Quot.sound` |
| Second run (`zweitlauf.yml`) | 46264702335, job 141351960673 | fresh checkout, build, kernel re-check of the project modules with `leanchecker` |
| Comparator (`comparator.yml`) | 46264702337, job 141351960595 | `lake comparator` accepts `MatMulRank.Solution327` against `MatMulRank.Challenge327` with Lean's kernel and NanoDa; `con-ron` accepts the Solution export; a control run without `Classical.choice` among the permitted axioms fails as expected |

Details, commands and output: `palomar/BELEGE-327.md` (German). Between `2b72fe7` and the commit that added this note, no Lean file, no Lake file and no workflow changed.

An earlier version (commit `866ea29`) of the metadata file for a second Palomar entry (`lean/palomar327/formalization.yaml`) was read against the Lean files and these records by a reviewing model instance (`palomar/nacharbeit/n-08-bericht.md`); its remarks were worked in afterwards, and no reviewer has read the resulting changes.

Statement check: the statement of `Challenge327.lean` was compared with the claim independently by a reviewing model instance and by GPT 6.2 Sol before the proof was written (`pruefvermerke/S6-05-abgleich-endsatz-327.md`, `pruefvermerke/S6-FM1-abgleich-endsatz-327.md`); the file has not changed since. Status in this repository: geprüft (B-035, `pruefvermerke/B-035.md`).

## 3. Proof outline (lower bound)

For m = 7 the number (24m+2)/5 = 34 is an integer, so a decomposition of length 34 would turn every inequality of Yang's argument into an equality. The proof excludes this equality case.

1. **Lengths below 34** are excluded by Yang's Theorem 1, formalised in this repository (`YangBounds.YangN3.yang_n3_infinite`).
2. **Reduction to an infinite field.** A lower bound for all infinite extension fields gives the bound over K (`le_tensorRank_of_infinite`, with the field of rational functions K(X)).
3. **Frame** (`YangBounds.K327.frame`, `K327Frame.lean`, line 58). Over an infinite field, a decomposition of length 34 has no zero form α_t. A change of basis at a point outside the zero set of finitely many nonzero polynomials, followed by a rescaling, gives a decomposition of length 34 that satisfies Yang's normalisation, has α_t(e₀₀) = 1 for every t (e_ij are the standard matrix units), and has the fibre property: two indices with the same point (α_t(e₁₀), α_t(e₂₀)) have equal forms α_t, or both forms have rank 1 as 3×2 matrices.
4. **Core** (`YangBounds.K327.kern`, `K327Kern.lean`, line 30). Once a decomposition is in this form, the field no longer matters: no decomposition with these three properties exists, over any field. (The infinite field of step 2 is needed only for the frame.)
   - the equality case fixes the ranks of Yang's maps L and H (6 and 4) and gives a three-dimensional space N and a one-dimensional space S, hence a distinguished vector w ∈ K³⁴;
   - the kernel K′ of the map x ↦ Σ_t x_t C_t (dimension 13) and K″ = K′ + a₁K′ + a₂K′ (dimension 21; entrywise products in K³⁴, with a_i = (α_t(e_{i0}))_t) are described through w and polynomials of bounded degree in a₁, a₂, in two cases; in both, K″ is a module over the polynomial functions in a₁, a₂;
   - decomposing K″ along the fibres of t ↦ (a₁(t), a₂(t)) shows that exactly 26 of the forms α_t have rank 1 and 8 have rank 2, and that w is nonzero at every index of rank 2;
   - a local computation with the Brent equations at such an index shows that w vanishes there.

The list of the 32 Lean statements with their dependencies is `lean/prosa/s6_327_bauplan.md` (German). An earlier prose version is `lean/prosa/s5_327_kette.md`. The Lean proof formalises a shorter route through the links of that prose; its correctness rests on the Lean kernel, not on the prose.

## 4. What the result depends on

Lean's kernel, Mathlib v4.36.0, the axioms `propext`, `Classical.choice`, `Quot.sound`, and the definitions in the block of shared definitions of `Challenge327.lean`. The upper bound uses `decide +kernel` (kernel evaluation; no `native_decide`, no `Lean.ofReduceBool`).

## 5. What is not claimed

- No human mathematician has reviewed the proof. The intermediate Lean statements were not reviewed separately; only the final statement was compared with the claim.
- Novelty is "to our knowledge": it rests on the literature checks recorded in `lit/`.
- Nothing is claimed for other formats. In particular, the argument uses that Yang's bound is attained without rounding for m = 7; for ⟨3,2,m⟩ with larger m the gap between Yang's bound and the Hopcroft–Kerr formula grows with m.
- The result is registered in the Palomar registry as [PALOMAR-2026-11-29-000120, version 1](https://palomar-registry.org/entry.html?id=PALOMAR-2026-11-29-000120&version=1), registered on 29 November 2026 (added to this note the same day). The repository owner submitted it from commit `5880fa6fa84c4462b3fe8c2f993aaf220c37ff89`. According to the registry page, as shown in screenshots by the repository owner, Palomar's comparator run accepted the Solution against the Challenge with Lean's kernel and the independent kernels nanoda and con-ron, and an automated review compared the formal statement with the informal claim. The registry page says of itself that this is "not human peer review or a novelty certificate". No agent of this project read the registry record directly.

## 6. Sources

- [Yang26] J. Yang, *New lower bounds on tensor rank of (n,2,m) matrix multiplication with GPT-6*, arXiv:2609.14393, version 3 of 12 October 2026.
- [HK69] J. E. Hopcroft, L. R. Kerr, *On minimizing the number of multiplications necessary for matrix multiplication*, Cornell University, Department of Computer Science, Technical Report 69-44 (September 1969), hdl:1813/5902.
- [HK71] The same, SIAM J. Appl. Math. 20(1) (1971), 30–36, doi:10.1137/0120004. The journal article itself was not read.
- Tsyganov, Parkina, Samsonov, Rakhuba, *A lower bound for ⟨3,2,m⟩ matrix multiplication*, arXiv:2609.22054 (rank of ⟨3,2,5⟩; related work, not used in this proof).

## 7. AI disclosure

This work was done by AI models, directed by the repository owner, who is not a mathematician. An orchestrating Claude session (Anthropic) assigned single tasks to further Claude sessions, which wrote the prose proofs, the Lean formalisation, the statement and solution files, the reviews and the literature checks. Model names are given only where the repository records them; see [rang-444.md](rang-444.md), section 8. For stage 6 (the Lean proof of this result) the project log records no model names of the task sessions; commit trailers of a separate Claude session, which prepared the rules of stages 6 and 7 and this note, name "Claude Fable 5.2". GPT 6.2 Sol (OpenAI) was used for the independent check of the statement.

All rules, failed attempts and review records are in the repository (`PROTOKOLL.md`, `versuche/`, `pruefvermerke/`, `LOG.md`, `archiv/`).
