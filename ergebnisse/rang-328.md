# The tensor rank of ⟨3,2,8⟩ is 40 over every field: a machine-checked proof

*30 November 2026. Approved as a result of this repository by the repository owner on 30 November 2026. No human mathematician has reviewed the proof. Registered in the Palomar registry as [PALOMAR-2026-12-03-000032](https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-03-000032&version=1) on 3 December 2026.*

## 1. Statement

Let R_K(⟨n,l,m⟩) be the tensor rank of the bilinear map that multiplies an n×l matrix by an l×m matrix over a field K, i.e. the smallest r such that there are linear forms α_t, β_t and matrices C_t (t < r) with A·B = Σ_t α_t(A) β_t(B) C_t for all A, B.

**Claim.** For every field K, R_K(⟨3,2,8⟩) = 40.

The claim is one Lean 4 theorem, verbatim (`lean/MatMulRank/Challenge328.lean`, line 97, statement; `lean/MatMulRank/Solution328.lean`, line 32, proof):

```lean
theorem rank_three_two_eight_eq_40 (K : Type u) [Field K] : tensorRank K 3 2 8 = 40
```

in namespace `MatMulRank`. The definitions `MatMulRank.BilinearAlgorithm` and `MatMulRank.tensorRank` are those of the four earlier results ([rang-444.md](rang-444.md), [rang-327.md](rang-327.md), [schranke-familie.md](schranke-familie.md), [schranke-familie-3.md](schranke-familie-3.md)); the build workflow compares the block of shared definitions and the imports of the five statement files and reports them identical. The Solution transfers the project theorem `YangBounds.R328.rank_eq_40` (`lean/YangBounds/R328Endsatz.lean`, line 65), which combines

- **Lower bound 40: to our knowledge the first proof of this bound** (literature watch of 30 November 2026 aimed at ⟨3,2,8⟩, `lit/WACHE.md`, entry at the start of stage 12). `YangBounds.R328.lower_bound_328 (K : Type u) [Field K] : 40 ≤ tensorRank K 3 2 8` (`lean/YangBounds/R328Endsatz.lean`, line 54).
- **Upper bound 40: known.** R(⟨3,2,8⟩) ≤ 40 is the value of the formula ⌈(3pn + max(n,p))/2⌉ of Hopcroft and Kerr [HK69, Theorem 1; HK71] for p = 3, n = 8. In Lean: `YangBounds.Upper3x2x8.rank_three_two_eight_le_40` (`lean/YangBounds/Upper3x2x8.lean`, line 235), an explicit algorithm with 40 products and coefficients in {−1, 0, 1} (`verfahren/3x2x8-r40-hk71.json`), built by the project along the lines of the Hopcroft–Kerr construction; its tensor identity is checked by the Lean kernel over the integers, without division, so it holds over every field, including characteristic 2; and the scheme was accepted by two independently written exact checkers (`lean/prosa/s12_03_verfahren.md`, German).

Previously known: 39 ≤ R(⟨3,2,8⟩) ≤ 40, the proved lower bound being Yang's [Yang26, Theorem 1: R(⟨3,2,m⟩) ≥ ⌈(24m+2)/5⌉ for m ≥ 3]. Hopcroft and Kerr conjectured in their technical report [HK69, pp. 27–28] that their algorithm is optimal for all p and n, which for ⟨3,2,8⟩ means 40; they proved no lower bound for this format.

**Relation to the second family.** ⟨3,2,8⟩ is the case k = 1 of ⟨3,2,5k+3⟩, which [schranke-familie-3.md](schranke-familie-3.md) left open. Together with that note the lower bound 24k + 16 ≤ R_K(⟨3,2,5k+3⟩) now holds for every k ≥ 1. In Lean this is the library theorem `YangBounds.R328.lower_bound_family3_ge_one` (`lean/YangBounds/R328Zusatz.lean`, line 24). It builds without `sorry` and the axiom report lists only the standard axioms for it, but it has no statement file, no statement check and no review status of its own.

## 2. Verification record

Lean 4.36.0, Mathlib v4.36.0 (commit `fc4f59e577feb1a4956671bc04ac18aaaf8cd842`). Machine checks in GitHub Actions on commit `14f8ea469e5f248da0f7adb6a96b9baf01b487db`, the final commit of the proof on the branch `stufe12`, which pull request 348 merges into `main`:

| Check | Run | Result |
|---|---|---|
| Build (`lean-project.yml`) | 46487499546, job 142090899401 | build successful; no `sorry` except the intended ones in the five statement files; `MatMulRank.rank_three_two_eight_eq_40`, `YangBounds.R328.rank_eq_40`, `YangBounds.R328.lower_bound_328` and `YangBounds.Upper3x2x8.rank_three_two_eight_le_40` depend only on `propext`, `Classical.choice`, `Quot.sound` |
| Second run (`zweitlauf.yml`) | 46487499873, job 142105115844 | fresh checkout without build artefacts, build, kernel re-check with `leanchecker`: 113 of 113 project modules OK |
| Comparator (`comparator.yml`) | 46487499642, job 142090899123 | `lake comparator` accepts `MatMulRank.Solution328` against `MatMulRank.Challenge328` with Lean's kernel and NanoDa; `con-ron` accepts the Solution export; a control run without `Classical.choice` among the permitted axioms fails as expected. The four earlier pairs are accepted in the same run |

Details, commands and output: `lean/prosa/s12_17_schlusslauf.md` and `pruefvermerke/B-038.md` (German). The head of `stufe12` that is merged (`938b5a6`) differs from `14f8ea4` only in the report `lean/prosa/s12_17_schlusslauf.md`; no Lean file, no Lake file and no workflow changed.

Statement check: the statement of `Challenge328.lean` was compared with the claim independently by a reviewing model instance (`pruefer/berichte/s12-09-abgleich.md`) and by GPT 6.2 Sol (`erkundung/s12-abgleich/openrouter/antwort.md`) before the proof was complete; the file has not changed since. Status in this repository: geprüft (B-038, `pruefvermerke/B-038.md`).

## 3. Proof outline (lower bound)

For m = 8, Yang's bound is 39 = ⌈194/5⌉, and 5·39 = 24m + 2 + 1: the bound is attained up to a rest of 1, as in the family ⟨3,2,5k+3⟩ with k = 1. The proof excludes a decomposition of length 39. Notation as in [schranke-familie-3.md](schranke-familie-3.md), section 3: K′, K″, J, J³₀, Θ, V₀, the vectors a_i = (α_t(e_{i0}))_t and b_i = (α_t(e_{i1}))_t, the set Y of indices t whose form α_t has rank 1, and the properties (SC), (SN2), (FE). Let Ω be the complement of Y (forms of rank 2), and D_N = f₀(N).

1. **Lengths below 39** are excluded by Yang's Theorem 1, formalised in this repository (`YangBounds.YangN3.yang_n3_infinite`).
2. **Reduction to an infinite field** (`YangBounds.le_tensorRank_of_infinite`).
3. **Frame** (`YangBounds.R328.frame_b0`, `R328Frame.lean`, line 216). Over an infinite field, a decomposition without zero forms gives one of the same length with (SC), (SN2), (FE) and, in addition, (FB): two indices of Ω at different points (a₁(t), a₂(t)) have different values b₀(t). This is the frame of the earlier results with one more polynomial factor in the choice of the change of basis.
4. **Residual cases** (from stage 11, `YangBounds.Fam3.spaces_fam3` with k = 1, and (K2), (K3) of [schranke-familie-3.md](schranke-familie-3.md)). For a decomposition of length 39 with (SC), (SN2), (FE): dim K′ = 15, and either dim V₀ = 0 with |Y| = 30, or dim V₀ = 2 with |Y| ∈ {28, 29}.
5. **New building blocks**, stated for all m and all lengths, for decompositions with (SC). Let D be the space of pairs (u, s) ∈ K′ × K′ for which b₀·u − s vanishes on Y.
   - (D1) (`YangBounds.R328.d1`): dim D = 2·dim K′ − |Y|.
   - (D2) to (D4) (`d2`, `d3`, `d4`): for λ ∈ K² there is a map F_λ : D_N → D, an identity that recovers c²·h from F_λ(h) and F_λ(ℓ·h) for h ∈ V₀ (with ℓ = λ₁a₁ + λ₂a₂ and c = λ₁c₁ + λ₂c₂, c_i = b_i − a_i·b₀), and a cancellation rule for c.
   - (E0) (`e0`): if |Y| = 2·dim K′, then 3·dim D_N ≤ m.
   - (E1) (`e1`): if |Y| + 1 = 2·dim K′, then dim V₀ ≤ 1.
6. **The two side cases** (`nebenfall_V0`, `nebenfall_Y29`). If dim V₀ = 0, then |Y| = 30 = 2·dim K′ and dim D_N = 3, and (E0) gives 9 ≤ 8. If |Y| = 29, then dim V₀ = 2 and |Y| + 1 = 2·dim K′, against (E1).
7. **The main case |Y| = 28** (`YangBounds.R328.haupt`, `R328Haupt.lean`, line 34). Here dim V₀ = 2, dim D_N = 4, dim K″ = 25, |Ω| = 11, and (K2) holds with equality. The equality forces D = U × U with U = K′ ∩ K^Ω of dimension 1, every fibre of t ↦ (a₁(t), a₂(t)) inside Ω to be a single index, and a generator of U to be nonzero at every index of Ω. By (FB), b₀ then takes eleven distinct values on Ω. Writing F_λ in the generator of U gives linear maps R, S : D_N → K² such that X·R − S has rank at most 1 for each of these values X. A lemma on such pencils (`YangBounds.R328.pencil`, `R328Buendel.lean`, line 79; three distinct values suffice) leaves two alternatives, and each contradicts dim V₀ = 2 through (D3) and (D4).
8. **Core and bound** (`YangBounds.R328.kern_328`, `R328Kern.lean`, line 30; `no_algorithm_328`, `lower_bound_328`). No decomposition of length 39 with (SC), (SN2), (FE), (FB) exists over any field; with steps 1 to 3 this gives 40 ≤ R_K(⟨3,2,8⟩).

The list of the Lean statements L-01 to L-36 with their dependencies is `lean/prosa/s12_328_bauplan.md` (German). The exploration that led to the main case (`erkundung/astra-erweiterung-4/`) has no review status; the correctness of the result rests on the Lean kernel, not on that prose. The building blocks and the other intermediate statements have no review status of their own.

## 4. What the result depends on

Lean's kernel, Mathlib v4.36.0, the axioms `propext`, `Classical.choice`, `Quot.sound`, and the definitions in the block of shared definitions of `Challenge328.lean`. The upper bound uses `decide +kernel` (kernel evaluation; no `native_decide`, no `Lean.ofReduceBool`).

## 5. What is not claimed

- No human mathematician has reviewed the proof. The intermediate Lean statements were not reviewed separately; only the final statement was compared with the claim.
- Novelty is "to our knowledge": it rests on the literature checks recorded in `lit/`, which are not a complete survey.
- Nothing is claimed for other formats. For ⟨3,2,m⟩ with m ≥ 9 the rank is not determined here: every proved lower bound stays below the Hopcroft–Kerr value 5m, and the lower bounds of this repository improve on Yang's bound only for m ≡ 2, 3 mod 5.
- A computer cross-check of the building blocks on known decompositions (`erkundung/s12-02-gegenprobe.md`) found no violation, but it could not test (D3) on any vector, because V₀ was zero in every decomposition tried, and it reached the hypothesis of (E1) only in an additional search. It is not part of the proof.
- Registered in the Palomar registry as [PALOMAR-2026-12-03-000032, version 1](https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-03-000032&version=1) on 3 December 2026, submitted by the repository owner from commit `f67037cec70e5164d8e637f07d1e0e9590ce7183` (Comparator configuration `lean/comparator328.json`, metadata `lean/palomar328/formalization.yaml`). Palomar's machine check passed and its automated review reported no problems. This is a registration with machine checks, not a peer review or a novelty certificate. Not submitted to any other registry or archive. No agent submits.

## 6. Sources

- [Yang26] J. Yang, *New lower bounds on tensor rank of (n,2,m) matrix multiplication with GPT-6*, arXiv:2609.14393, version 3 of 12 October 2026.
- [HK69] J. E. Hopcroft, L. R. Kerr, *On minimizing the number of multiplications necessary for matrix multiplication*, Cornell University, Department of Computer Science, Technical Report 69-44 (September 1969), hdl:1813/5902.
- [HK71] The same, SIAM J. Appl. Math. 20(1) (1971), 30–36, doi:10.1137/0120004. The journal article itself was not read.
- [TPSR26] Tsyganov, Parkina, Samsonov, Rakhuba, *A lower bound for ⟨3,2,m⟩ matrix multiplication*, arXiv:2609.22054 (related work, not used in this proof).

## 7. AI disclosure

This work was done by AI models, directed by the repository owner, who is not a mathematician. An orchestrating Claude session (Anthropic) assigned single tasks to further Claude sessions, which wrote the plan of the proof, the Lean formalisation, the scheme with 40 products, the statement and solution files, the reviews and the literature watch (stage 12; rules in `PROTOKOLL.md`, record in `LOG.md`). Model names are given only where the repository records them; see [rang-444.md](rang-444.md), section 8.

The route for the main case came out of an exchange outside the stages, recorded under `erkundung/astra-erweiterung-4/`:

- GPT 6.2 Sol (OpenAI), asked about the last residual case for ⟨3,2,8⟩ at length 39, proposed in prose the space D, the maps F_λ and the pencil argument.
- A separate Claude session (commit trailers: "Claude Fable 5.2"), which also prepared the rules of the stage and wrote this note, recomputed that answer by hand (`nachrechnung.md`).
- In stage 12, GPT 6.2 Astra (OpenAI) read the route of the main case for gaps; its remark on the quantifier in the frame step led to the separate lemma `YangBounds.R328.b0_change`. GPT 6.2 Sol compared the statement with the claim.

None of this prose counts as proof here; every step of the result is a Lean theorem. No reviewer has read this note.

All rules, failed attempts and review records are in the repository (`PROTOKOLL.md`, `versuche/`, `pruefvermerke/`, `LOG.md`, `archiv/`).
