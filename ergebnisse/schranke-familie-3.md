# A lower bound for the tensor rank of ⟨3,2,5k+3⟩ over every field: 24k + 16, machine-checked

*30 November 2026. Approved as a result of this repository by the repository owner on 30 November 2026. No human mathematician has reviewed the proof. Registered in the Palomar registry as [PALOMAR-2026-12-03-000060](https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-03-000060&version=1) on 3 December 2026.*

*Addendum, 30 November 2026: the case k = 1 that this note leaves open, ⟨3,2,8⟩, has since been settled in this repository by a separate Lean theorem, R(⟨3,2,8⟩) = 40; see [rang-328.md](rang-328.md). The text below is unchanged and describes the state before that result.*

## 1. Statement

Let R_K(⟨n,l,m⟩) be the tensor rank of the bilinear map that multiplies an n×l matrix by an l×m matrix over a field K, i.e. the smallest r such that there are linear forms α_t, β_t and matrices C_t (t < r) with A·B = Σ_t α_t(A) β_t(B) C_t for all A, B.

**Claim.** For every field K and every natural number k ≥ 2, R_K(⟨3,2,5k+3⟩) ≥ 24k + 16.

The claim is one Lean 4 theorem, verbatim (`lean/MatMulRank/ChallengeFamily3.lean`, line 99, statement; `lean/MatMulRank/SolutionFamily3.lean`, line 33, proof):

```lean
theorem lower_bound_family3 (K : Type u) [Field K] (k : ℕ) (hk : 2 ≤ k) :
    24 * k + 16 ≤ tensorRank K 3 2 (5 * k + 3)
```

in namespace `MatMulRank`. The definitions `MatMulRank.BilinearAlgorithm` and `MatMulRank.tensorRank` are those of the three earlier results ([rang-444.md](rang-444.md), [rang-327.md](rang-327.md), [schranke-familie.md](schranke-familie.md)); the build workflow compares the block of shared definitions and the imports of the four statement files and reports them identical. The Solution transfers the project theorem `YangBounds.Fam3.lower_bound_family3` (`lean/YangBounds/Fam3Endsatz.lean`, line 40).

What was known, and what this adds:

| | m = 5k+3 | k = 1 (m = 8) | k = 2 (m = 13) | k = 3 (m = 18) |
|---|---|---|---|---|
| Lower bound of Yang [Yang26, Theorem 1], ⌈(24m+2)/5⌉ | 24k + 15 | 39 | 63 | 87 |
| **Lower bound of this note** (k ≥ 2 only) | **24k + 16** | – | **64** | **88** |
| Upper bound, formula of Hopcroft and Kerr [HK69, Theorem 1], 5m | 25k + 15 | 40 | 65 | 90 |

- For k ≥ 2 the bound is, to our knowledge, new (literature watch of 30 November 2026 aimed at this family and at ⟨3,2,8⟩, `lit/WACHE.md`, task S11-LW).
- **The rank is not determined.** The gap between this bound and the Hopcroft–Kerr formula is k − 1. The upper bound is not formalised in this repository for these formats and is not part of the Lean statement.
- **Nothing is claimed for k = 1**, i.e. for ⟨3,2,8⟩: there the argument of this note leaves two of three residual cases open (section 3), and the known bounds stay 39 ≤ R(⟨3,2,8⟩) ≤ 40.
- In Lean, the case k = 2 is spelled out as `MatMulRank.lower_bound_family3_check_k_two` (`lean/MatMulRank/Family3Check.lean`, line 22): 64 ≤ R_K(⟨3,2,13⟩).

## 2. Verification record

Lean 4.36.0, Mathlib v4.36.0 (commit `fc4f59e577feb1a4956671bc04ac18aaaf8cd842`). Machine checks in GitHub Actions on commit `ba6273fadc46c0c085cb3aee8075ae533933407e` (branch `stufe11`):

| Check | Run | Result |
|---|---|---|
| Build (`lean-project.yml`) | 46413313532, job 141829549336 | build successful; no `sorry` except the intended ones in the four statement files; `MatMulRank.lower_bound_family3`, `YangBounds.Fam3.lower_bound_family3` and `YangBounds.Fam3.satzK` depend only on `propext`, `Classical.choice`, `Quot.sound` |
| Second run (`zweitlauf.yml`) | 46413313393, job 141829548450 | fresh checkout, build, kernel re-check of the project modules with `leanchecker` (95 of 95 modules), `leanchecker --fresh` on `MatMulRank.SolutionFamily3` with exit 0 |
| Comparator (`comparator.yml`) | 46413313516, job 141829549595 | `lake comparator` accepts `MatMulRank.SolutionFamily3` against `MatMulRank.ChallengeFamily3` with Lean's kernel and NanoDa; `con-ron` accepts the Solution export; a control run without `Classical.choice` among the permitted axioms fails as expected |

The three checks were repeated on the head of the branch, `76fdf7cae11fa5f88da67e374d5bc62c7398724e` (build 46419778989, comparator 46419778915, second run 46419779203, all successful); between the two commits only the report `lean/prosa/s11_14_schlusslauf.md` changed. Details and output: `lean/prosa/s11_14_schlusslauf.md` and `pruefvermerke/B-037.md` (German).

Statement check: the statement of `ChallengeFamily3.lean` was compared with the claim independently by a reviewing model instance and by GPT 6.2 Sol (`pruefer/berichte/s11-08-abgleich.md`, `erkundung/s11-abgleich/openrouter/antwort.md`); the file has not changed since (sha256 `8a9e9b6faa6231ddaa1219130af5ef6d68bc29a4a7dbde731e874e72d0a9adfb`). Status in this repository: geprüft (B-037, `pruefvermerke/B-037.md`).

## 3. Proof outline

Write m = 5k+3 and r = 24k+15. Then 24m + 2 = 5r − 1: Yang's bound is attained up to a rest of 1, not with equality as for m = 5k+2. A decomposition of length r therefore does not fix all quantities of Yang's argument; it leaves three residual cases. The proof excludes all three for k ≥ 2.

1. **Lengths below r** are excluded by Yang's Theorem 1, formalised in this repository (`YangBounds.YangN3.yang_n3_infinite`).
2. **Reduction to an infinite field** (`YangBounds.le_tensorRank_of_infinite`), as in [schranke-familie.md](schranke-familie.md).
3. **Frame** (`YangBounds.Fam.frame_gen`, reused; `no_zero_forms_fam3`). Over an infinite field, a decomposition of length r gives one of the same length with Yang's normalisation (SN2), with α_t(e₀₀) = 1 for every t (SC), and with the fibre property (FE): two indices with the same point (α_t(e₁₀), α_t(e₂₀)) have equal forms α_t, or both forms have rank 1.
4. **Residual cases** (`YangBounds.Fam3.restfall_fam3`, `spaces_fam3`). With K′ the kernel of x ↦ Σ_t x_t C_t (dimension 9k+6), Yang's maps L and H, the space N and V₀ = f₀(Ŝ):

   | Case | rk L | rk H | dim N | dim V₀ |
   |---|---|---|---|---|
   | 1 | 4k + 2 | 2k + 2 | 3k + 1 | 3k − 1 |
   | 2a | 4k + 3 | 2k + 3 | 3k | 3k − 3 |
   | 2b | 4k + 3 | 2k + 3 | 3k | 3k − 2 |

5. **Dimension of K″** (`kpp_fam3`). Let K″ = K′ + a₁K′ + a₂K′ (entrywise products in K^r, a_i = (α_t(e_{i0}))_t), J the span of the vectors (β_t(e_{1k}))_t, J³₀ the space of triples (j₀, j₁, j₂) ∈ J³ with j₀ + a₁j₁ + a₂j₂ = 0, and Θ(j) = b₀j₀ + b₁j₁ + b₂j₂ with b_i = (α_t(e_{i1}))_t. In each residual case, dim K″ = dim K′ + dim J³₀. The lower bound is part of (K1) below; the upper bound is the dimension bound dim K″ + 3m ≤ 3·dim K′ + dim f₀(N) of the first family (`YangBounds.S8.kpp_dim_bound_alg`).
6. **Theorem (K)** (`YangBounds.Fam3.satzK`, `Fam3SatzK.lean`, line 35), stated for all m and all lengths: for a decomposition of ⟨3,2,m⟩ with (SC) and (FE), if dim K″ = dim K′ + dim J³₀, then dim V₀ + 12m ≤ 4·dim K″. It has three parts:
   - **(K1)** (`k1`): for j ∈ J³₀ and l = 0, 1, 2, a_l·Θ(j) lies in K″, because a_l·Θ(j) = Σ_i (a_l b_i − a_i b_l)·j_i; K′ and Θ(J³₀) meet only in 0; hence dim K′ + dim J³₀ ≤ dim K″, and in the case of equality K″ = K′ ⊕ Θ(J³₀) is a module over the polynomial functions in a₁, a₂.
   - **(K2)** (`k2`): if K″ is such a module and (FE) holds, then 2·(r − dim K″) ≤ |Y|, where Y is the set of indices t whose form α_t has rank 1.
   - **(K3)** (`k3`): dim V₀ + 2·|Y| ≤ 4·dim K′.

   Together with r = dim K′ + 3m this gives (K).
7. **Core** (`YangBounds.Fam3.kern_fam3`, `Fam3Kern.lean`, line 35). In the three residual cases, 4·dim K″ − 12m is 4, 0 and 0, while dim V₀ is 3k − 1, 3k − 3 and 3k − 2. For k ≥ 2 each case contradicts (K). For k = 1 only case 2b does; cases 1 and 2a stay open there.

As a test of Theorem (K), the core of the first family is proved a second time from it (`YangBounds.Fam3.kern_fam_via_K`, same statement as `YangBounds.Fam.kern_fam`).

The list of the 15 Lean statements with their dependencies is `lean/prosa/s11_familie3_bauplan.md` (German). The explorations that led to it (`erkundung/astra-erweiterung/`, `erkundung/astra-erweiterung-3/`, `erkundung/gemini-frage/`, `erkundung/s10-einschaetzung.md`) have no review status; the correctness of the result rests on the Lean kernel, not on that prose. Theorem (K) and the other intermediate statements have no review status of their own.

## 4. What the result depends on

Lean's kernel, Mathlib v4.36.0, the axioms `propext`, `Classical.choice`, `Quot.sound`, and the definitions in the block of shared definitions of `ChallengeFamily3.lean`. No `native_decide`, no `Lean.ofReduceBool`.

## 5. What is not claimed

- No human mathematician has reviewed the proof. The intermediate Lean statements were not reviewed separately; only the final statement was compared with the claim.
- Novelty is "to our knowledge": it rests on the literature checks recorded in `lit/`, which are not a complete survey.
- The rank of ⟨3,2,5k+3⟩ is not determined (section 1). Nothing is claimed for k = 1 (⟨3,2,8⟩) and nothing for m ≡ 0, 1, 4 mod 5. An unreviewed survey of what the method of this note leaves open in those classes is `erkundung/s11-restklassen.md` (German).
- The upper bound 25k + 15 is quoted from [HK69], not proved here.
- Registered in the Palomar registry as [PALOMAR-2026-12-03-000060, version 1](https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-03-000060&version=1) on 3 December 2026, submitted by the repository owner from commit `f67037cec70e5164d8e637f07d1e0e9590ce7183` (Comparator configuration `lean/comparatorFamily3.json`, metadata `lean/palomarFamily3/formalization.yaml`). Palomar's machine check passed and its automated review reported no problems. This is a registration with machine checks, not a peer review or a novelty certificate. Not submitted to any other registry or archive. No agent submits.

## 6. Sources

- [Yang26] J. Yang, *New lower bounds on tensor rank of (n,2,m) matrix multiplication with GPT-6*, arXiv:2609.14393, version 3 of 12 October 2026.
- [HK69] J. E. Hopcroft, L. R. Kerr, *On minimizing the number of multiplications necessary for matrix multiplication*, Cornell University, Department of Computer Science, Technical Report 69-44 (September 1969), hdl:1813/5902.
- [TPSR26] Tsyganov, Parkina, Samsonov, Rakhuba, *A lower bound for ⟨3,2,m⟩ matrix multiplication*, arXiv:2609.22054 (R(⟨3,2,m⟩) > 24m/5 and the rank of ⟨3,2,5⟩; related work, not used in this proof).

## 7. AI disclosure

This work was done by AI models, directed by the repository owner, who is not a mathematician. An orchestrating Claude session (Anthropic) assigned single tasks to further Claude sessions, which wrote the plan of the proof, the Lean formalisation, the statement and solution files, the reviews and the literature watch (stage 11; rules in `PROTOKOLL.md`, record in `LOG.md`). Model names are given only where the repository records them; see [rang-444.md](rang-444.md), section 8.

The route came out of exchanges outside the stages, all recorded under `erkundung/`:

- GPT 6.2 Astra (OpenAI), asked how the proof of the first family might be extended, proposed a lemma on V₀ and an inequality on the excess Σ_t rk α_t − 6m (`erkundung/astra-erweiterung/`).
- A Gemini model (Google), used by the repository owner in his own app, analysed the residual cases for m = 5k+3 in prose and left one of them open (`erkundung/gemini-frage/`; the model name is not recorded in the repository).
- A separate Claude session (commit trailers: "Claude Fable 5.2"), which also prepared the rules of the stages and this note, conjectured that K″ is a module as soon as dim K″ = dim K′ + dim J³₀, and tested this on 31 known decompositions in exact arithmetic. GPT 6.2 Astra proved the conjecture in prose by the identity of (K1) and refuted a second, quantitative conjecture of that session (`erkundung/astra-erweiterung-3/`).
- In stage 11, GPT 6.2 Sol (OpenAI) read the route for gaps and compared the statement with the claim (two requests).

None of this prose counts as proof here; every step of the result is a Lean theorem.

All rules, failed attempts and review records are in the repository (`PROTOKOLL.md`, `versuche/`, `pruefvermerke/`, `LOG.md`, `archiv/`).
