# Two lower bounds for the tensor rank of ⟨3,2,m⟩ over every field: one above Yang's bound for m ≥ 12, and the slope 63/13, machine-checked

*8 December 2026. Approved for public mention by the repository owner on 8 December 2026. No human mathematician has reviewed the proofs. Registered at Palomar on 10 December 2026 as one entry with both claims: [PALOMAR-2026-12-10-000009](https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-10-000009&version=1) (commit `4578e6e`).*

## 1. Statements

Let R_K(⟨n,l,m⟩) be the tensor rank of the bilinear map that multiplies an n×l matrix by an l×m matrix over a field K, i.e. the smallest r such that there are linear forms α_t, β_t and matrices C_t (t < r) with A·B = Σ_t α_t(A) β_t(B) C_t for all A, B.

**Claim A (one above Yang's bound from m = 12).** For every field K and every natural number m ≥ 12, 24m + 7 ≤ 5·R_K(⟨3,2,m⟩), i.e. R_K(⟨3,2,m⟩) ≥ ⌈(24m+7)/5⌉ = ⌈(24m+2)/5⌉ + 1.

**Claim B (slope 63/13).** For every field K and every natural number m, 63m ≤ 13·R_K(⟨3,2,m⟩).

Both claims are Lean 4 theorems, verbatim (`lean/MatMulRank/ChallengeBundle6313.lean`, lines 100 and 107, statements; `lean/MatMulRank/SolutionBundle6313.lean`, proofs):

```lean
theorem rank_three_two_yang_plus_one (K : Type u) [Field K] (m : ℕ) (hm : 12 ≤ m) :
    24 * m + 7 ≤ 5 * tensorRank K 3 2 m

theorem rank_three_two_slope_63_13 (K : Type u) [Field K] (m : ℕ) :
    63 * m ≤ 13 * tensorRank K 3 2 m
```

in namespace `MatMulRank`. Neither statement has an assumption on the characteristic of K. The definitions `MatMulRank.BilinearAlgorithm` and `MatMulRank.tensorRank` are those of the earlier results ([rang-444.md](rang-444.md), [rang-327.md](rang-327.md), [rang-328.md](rang-328.md), [schranke-familie.md](schranke-familie.md), [schranke-familie-3.md](schranke-familie-3.md)); the build workflow compares the block of shared definitions and the imports of the eight statement files and reports them identical.

What was known, and what this adds:

| | bound | m = 12 | m = 20 | m = 32 | m = 50 | m = 100 |
|---|---|---|---|---|---|---|
| Lower bound of Yang [Yang26, Theorem 1], m ≥ 3 | ⌈(24m+2)/5⌉ | 58 | 97 | 154 | 241 | 481 |
| **Claim A** (m ≥ 12) | **⌈(24m+7)/5⌉** | **59** | **98** | **155** | **242** | **482** |
| **Claim B** | **⌈63m/13⌉** | 59 | 97 | **156** | **243** | **485** |
| Upper bound, formula of Hopcroft and Kerr [HK69, Theorem 1] | 5m | 60 | 100 | 160 | 250 | 500 |

- **Size of the step.** Yang's bound, and the bound R_K > 24m/5 of Tsyganov, Parkina, Samsonov and Rakhuba [TPSR26], have slope 24/5 = 4.8 in m. Claim B has slope 63/13 ≈ 4.846, which is 3/65 above 24/5. The upper bound has slope 5. Claim B is a small step, and it holds in every characteristic.
- **Which claim is stronger where.** As integer bounds, Claim A is at least as strong as Claim B for 12 ≤ m ≤ 31. Claim B is at least as strong as Claim A from m = 32 on, and strictly stronger at m = 32, 37, 38, 42 to 45 and for every m ≥ 47.
- **No new rank is determined.** For 3 ≤ m ≤ 6, Claim B, like Yang's bound, equals the Hopcroft–Kerr value 5m; these ranks were known. For larger m a gap to 5m remains and grows with m. The upper bound 5m (m ≥ 3) is not part of the Lean statements and is not formalised in this repository for general m.
- **Nothing new is claimed for m ≤ 11.** For 3 ≤ m ≤ 11, Claim B gives Yang's value as an integer bound, and Claim A does not apply. The cases m = 9, 10, 11 stay at Yang's bound.
- **Earlier bounds of this repository.** For m ≡ 2 and 3 (mod 5), Claim A is the content of the two family bounds ([schranke-familie.md](schranke-familie.md), [schranke-familie-3.md](schranke-familie-3.md)); new in Claim A are the residues 0, 1 and 4. A Lean theorem of an earlier stage, `MatMulRank.rank_three_two_slope_1647_340` (1647m ≤ 340·R_K(⟨3,2,m⟩), B-041, in `lean/MatMulRank/ChallengeBundle.lean`), follows from Claim B, since 1647/340 < 63/13.
- **Literature.** A literature watch of 8 December 2026 (`lit/LESUNG-2026-12-08-S15.md`, German) found, in the sources it could reach outside this repository, no lower bound for ⟨3,2,m⟩ with slope above 24/5 over any field, and no bound above ⌈(24m+2)/5⌉ for any m ≥ 12. The watch is not exhaustive; whether the two bounds are new is therefore not established.
- **Earlier formalisations of the bound of slope 24/5.** Yang's bound 24m + 2 ≤ 5R was formalised in Lean, independently of and before this repository, by Sergio Alejos Zapata (github.com/Sergio280/lean-kronecker-tensor-rank). The rank of ⟨3,2,5⟩ was formalised by Tsyganov et al. (github.com/fallnlove/mm325_proof). This repository uses no code from the former; see `lit/QUELLEN.md`.

## 2. Verification record

Lean 4.36.0, Mathlib v4.36.0.

**Claim B and the pair of files** (`MatMulRank.ChallengeBundle6313`, `MatMulRank.SolutionBundle6313`, configuration `lean/comparatorBundle6313.json` with both theorem names). Machine checks in GitHub Actions on commit `f7252d9a614fcc2a799b43f64f837d5cd7ab5d34` (branch `stufe15`):

| Check | Run | Result |
|---|---|---|
| Build (`lean-project.yml`) | 48103290835, job 147608350116 | build successful; no `sorry` except the intended ones in the statement files; `MatMulRank.rank_three_two_slope_63_13` and `YangBounds.lower_bound_slope_63_13` depend only on `propext`, `Classical.choice`, `Quot.sound`; both theorems of the Solution applied to `ZMod 2` and `ZMod 3` |
| Second run (`zweitlauf.yml`) | 48103290957, job 147650325773 | fresh checkout, build, kernel re-check of the project modules with `leanchecker` (152 of 152 modules), `leanchecker --fresh` on `MatMulRank.SolutionBundle6313` with exit 0 |
| Comparator (`comparator.yml`) | 48103290864, job 147632371030 | `lake comparator` accepts `MatMulRank.SolutionBundle6313` against `MatMulRank.ChallengeBundle6313` for both theorem names with Lean's kernel and NanoDa; `con-ron` accepts the Solution export; a control run fails as expected |

Statement check: the statements of `ChallengeBundle6313.lean` (sha256 `6646fdec54960019288b93f25ec8865299d35cc2874d45ae69fbf10a45af40e2`) were compared with the claims, each theorem separately, by a reviewing model instance and by GPT 6.2 Sol, independently of each other (`pruefvermerke/S15-R2-B.md`, `pruefvermerke/openrouter/s15-abgleich-sol.md`); both confirmed both statements and the absence of an assumption on the characteristic. Status in this repository: geprüft (B-042, `pruefvermerke/B-042.md`).

**Claim A** has the status geprüft as B-040 (`pruefvermerke/B-040.md`), checked on commit `524a01153db16befde4d6dfaa6c9714e5d729554` (branch `stufe14`) for the pair `MatMulRank.ChallengeBundle`, `MatMulRank.SolutionBundle`: build 47799953302, second run 47799953871, comparator 47799953436; statement check by a reviewing model instance and by GPT 6.2 Sol. In `ChallengeBundle6313.lean` the theorem is restated character for character; it has no second status there, and the checks on `f7252d9` above cover both theorem names of the new pair.

## 3. Proof outline

Lean checks the proofs; the outline below only says where to read. The detailed accounts are in German: `lean/prosa/s14_yang_plus_one_uebersicht.md` for Claim A, and `lean/prosa/s13_steigung_weg.md`, `lean/prosa/s14_steigung_weg.md`, `lean/prosa/s15_steigung_weg.md` for Claim B. They have no review status of their own.

**Claim A** (`MatMulRank.yang_plus_one_from_twelve`, `lean/MatMulRank/YangPlusOneBundle.lean`) is a case distinction by m mod 5. The residues 2 and 3 are the two family bounds, rewritten. The residues 0, 1 and 4 use further Lean theorems of the same development; characteristic 2 is treated separately where needed.

**Claim B** (`YangBounds.lower_bound_slope_63_13`, `lean/YangBounds/SlopeSixtyThreeFinal.lean`, transported along `MatMulRank.tensorRank_eq_yangBounds`) continues the chain of inequalities for a bilinear algorithm of ⟨3,2,m⟩ from stages 13 and 14 (steps 1 to 21 in their path files); that chain builds on the formalisation of Yang's argument in `lean/YangBounds/`. The steps added here, in the names of the path file of stage 15:

1. a good direction (1, t) with t ≠ 0, and a certificate, i.e. a weighted combination of inequalities (`weighted_Z63`), with a parameter δ;
2. the conclusion when 2 ≠ 0;
3. in characteristic 2: a triangle witness, a constant input system with a Hasse lift, stability under ∇, a quotient step, a quadratic return, and a return row (RET-v);
4. the two cases put together, the passage from the length of every algorithm to the tensor rank, and the transfer to `MatMulRank.tensorRank`.

The proof splits by 2 ≠ 0 and 2 = 0 only inside; intermediate statements with an assumption on the characteristic are not results. A list of the declarations the theorem depends on, generated by Lean, is `lean/prosa/s15_abhaengigkeiten.md`.

## 4. What is not claimed

- No new exact rank, and no bound for m = 9, 10, 11 beyond Yang's.
- No slope above 63/13, and no statement that 63/13 is best possible for this method.
- No novelty: whether the bounds are new is not established (section 1, "Literature").
- Results under `erkundung/` are unchecked and are not part of this note.

## References

- [HK69] J. E. Hopcroft, L. R. Kerr, *On minimizing the number of multiplications necessary for matrix multiplication*, Technical Report 69-44, Cornell University (1969); SIAM J. Appl. Math. 20 (1971).
- [Yang26] J. Yang, *New lower bounds on tensor rank of (n,2,m) matrix multiplication with GPT-6*, arXiv:2609.14393 (v3).
- [TPSR26] A. Tsyganov, U. Parkina, S. Samsonov, M. Rakhuba, *A lower bound for ⟨3,2,m⟩ matrix multiplication*, arXiv:2609.22054; Lean: github.com/fallnlove/mm325_proof.
- S. Alejos Zapata, Lean repository github.com/Sergio280/lean-kronecker-tensor-rank (formalisation of Yang's bounds for ⟨3,2,m⟩).
