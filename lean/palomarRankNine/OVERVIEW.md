# Overview of the statement `R_K(⟨3,2,9⟩) = 45`

Not a status. This file lists what the Lean files state and where. The statement below is quoted from the Lean files; the descriptions of how the proof is assembled are prose, not checked by Lean, and follow the Lean sources and the dependency list `lean/prosa/s18_abhaengigkeiten.md`.

Links point to the final-run commit [`9a61d1eb2b9d934271d58f07184fea7539b8a1ef`](https://github.com/Justus42/matmul-rank-n2m/tree/9a61d1eb2b9d934271d58f07184fea7539b8a1ef/lean) of the branch `stufe18`. Up to the merge of the red-team corrections, no `.lean` file has changed on `stufe18` since this commit; later commits change only `formalization.yaml`, this overview and reports under `lean/prosa/`, and, with task S18-11, add files outside `lean/` that `formalization.yaml` names: unchanged from `main`, except version 4 of the entry text (`erkundung/stufe18/eintragstext-a9-fassung4.md`), which is new. If the submission commit changes no `.lean` file either, the links and line numbers also hold there.

## The statement

The statement file is [`lean/MatMulRank/ChallengeRankNine.lean`](https://github.com/Justus42/matmul-rank-n2m/blob/9a61d1eb2b9d934271d58f07184fea7539b8a1ef/lean/MatMulRank/ChallengeRankNine.lean#L91), the proof is in [`lean/MatMulRank/SolutionRankNine.lean`](https://github.com/Justus42/matmul-rank-n2m/blob/9a61d1eb2b9d934271d58f07184fea7539b8a1ef/lean/MatMulRank/SolutionRankNine.lean#L45):

```lean
theorem rank_three_two_nine_eq_45_all (K : Type u) [Field K] :
    tensorRank K 3 2 9 = 45
```

in the namespace `MatMulRank`. Here [`tensorRank K n l m`](https://github.com/Justus42/matmul-rank-n2m/blob/9a61d1eb2b9d934271d58f07184fea7539b8a1ef/lean/MatMulRank/ChallengeRankNine.lean#L78) is `sInf {r : ℕ | Nonempty (BilinearAlgorithm K n l m r)}`, the least `r` such that a bilinear algorithm with `r` products for the product of an `n × l` and an `l × m` matrix over `K` exists. A `BilinearAlgorithm K n l m r` consists of linear forms `alpha k` on `n × l` matrices, linear forms `beta k` on `l × m` matrices and `n × m` matrices `coeff k` with `A * B = ∑ k, (alpha k A * beta k B) • coeff k` for all `A`, `B`.

**Scope.** The single format `⟨3,2,9⟩` (a `3 × 2` matrix times a `2 × 9` matrix); every field `K`, of any characteristic, finite or infinite. The statement is about tensor rank (bilinear algorithms), not about border rank or about other formats.

## How the proof is assembled

The proof in `SolutionRankNine.lean` is

```lean
  rw [tensorRank_eq_yangBounds]
  exact le_antisymm (YangBounds.Upper3x2x9.rank_three_two_nine_le_45 K)
    (YangBounds.rank_3_2_9_all K)
```

| Part | Lean name (link) | Statement | Field |
|---|---|---|---|
| bridge | [`MatMulRank.tensorRank_eq_yangBounds`](https://github.com/Justus42/matmul-rank-n2m/blob/9a61d1eb2b9d934271d58f07184fea7539b8a1ef/lean/MatMulRank/Solution.lean#L63) | `tensorRank K n l m = YangBounds.tensorRank K n l m` | every field |
| upper bound | [`YangBounds.Upper3x2x9.rank_three_two_nine_le_45`](https://github.com/Justus42/matmul-rank-n2m/blob/9a61d1eb2b9d934271d58f07184fea7539b8a1ef/lean/YangBounds/Upper3x2x9.lean#L111) | `YangBounds.tensorRank K 3 2 9 ≤ 45` | every field |
| lower bound, `2 ≠ 0` | [`YangBounds.rank_3_2_9`](https://github.com/Justus42/matmul-rank-n2m/blob/9a61d1eb2b9d934271d58f07184fea7539b8a1ef/lean/YangBounds/SmallRanksNine.lean#L109) | `(2 : K) ≠ 0 → 45 ≤ YangBounds.tensorRank K 3 2 9` | `(2 : K) ≠ 0` |
| lower bound, reduction | [`YangBounds.rank_3_2_9_of_noCaseA`](https://github.com/Justus42/matmul-rank-n2m/blob/9a61d1eb2b9d934271d58f07184fea7539b8a1ef/lean/YangBounds/NineShortAnyChar.lean#L106) | `NoCaseA (RatFunc K) → 45 ≤ YangBounds.tensorRank K 3 2 9` | every field |
| characteristic 2 | [`YangBounds.noCaseA_charTwo`](https://github.com/Justus42/matmul-rank-n2m/blob/9a61d1eb2b9d934271d58f07184fea7539b8a1ef/lean/YangBounds/RankNineAllO.lean#L33) | `[Field k] [CharP k 2] : NoCaseA k` | characteristic 2 |
| combination | [`YangBounds.rank_3_2_9_all`](https://github.com/Justus42/matmul-rank-n2m/blob/9a61d1eb2b9d934271d58f07184fea7539b8a1ef/lean/YangBounds/RankNineAllO.lean#L38) | `45 ≤ YangBounds.tensorRank K 3 2 9` | every field |

**Bridge.** The statement file and `MatMulRank/Definitions.lean` share the same block of definitions; `tensorRank_eq_yangBounds` identifies this `tensorRank` with the one of the library `YangBounds`, in which all lemmas below are stated.

**Upper bound.** [`Upper3x2x9.algorithm`](https://github.com/Justus42/matmul-rank-n2m/blob/9a61d1eb2b9d934271d58f07184fea7539b8a1ef/lean/YangBounds/Upper3x2x9.lean#L107) is a bilinear algorithm of length 45 for `⟨3,2,9⟩` over every field: the 30-product algorithm for `⟨3,2,6⟩` of [`Upper3x2x6`](https://github.com/Justus42/matmul-rank-n2m/blob/9a61d1eb2b9d934271d58f07184fea7539b8a1ef/lean/YangBounds/Upper3x2x6.lean#L175) (construction of Hopcroft–Kerr, tables in part from Lacelle, arXiv:2606.13408v3; provenance under `sources` in `formalization.yaml`; its identity over `ℤ`, [`Upper3x2x6.tensor_identity`](https://github.com/Justus42/matmul-rank-n2m/blob/9a61d1eb2b9d934271d58f07184fea7539b8a1ef/lean/YangBounds/Upper3x2x6.lean#L154), is checked with `decide +kernel`) on six columns, and a 15-product algorithm for `⟨3,2,3⟩` ([`algorithmThree`](https://github.com/Justus42/matmul-rank-n2m/blob/9a61d1eb2b9d934271d58f07184fea7539b8a1ef/lean/YangBounds/Upper3x2x9.lean#L80): the first 15 products of the same integer data, restricted to the first three columns; its identity is also checked with `decide +kernel`) on the remaining three columns, joined by [`appendColumns`](https://github.com/Justus42/matmul-rank-n2m/blob/9a61d1eb2b9d934271d58f07184fea7539b8a1ef/lean/YangBounds/Upper3x2x9.lean#L29). The integer coefficients are mapped into `K`, so no assumption on `K` is needed.

**Lower bound, `(2 : K) ≠ 0`.** [`nine_algorithm_length_bound`](https://github.com/Justus42/matmul-rank-n2m/blob/9a61d1eb2b9d934271d58f07184fea7539b8a1ef/lean/YangBounds/SmallRanksNine.lean#L82) passes to the field of rational functions `RatFunc K` (an infinite field), drops the products with zero left form and uses the bound `44 ≤ r` from [`YangN3.yang_theorem_one_proof`](https://github.com/Justus42/matmul-rank-n2m/blob/9a61d1eb2b9d934271d58f07184fea7539b8a1ef/lean/YangBounds/YangN3.lean#L79) (`⌈(24·9 + 2)/5⌉ = 44`). It remains to exclude length exactly 44. After normalising the algorithm ([`Fam.frame_gen`](https://github.com/Justus42/matmul-rank-n2m/blob/9a61d1eb2b9d934271d58f07184fea7539b8a1ef/lean/YangBounds/FamFrame.lean#L55)) and passing to a moving frame ([`exists_moving_frame`](https://github.com/Justus42/matmul-rank-n2m/blob/9a61d1eb2b9d934271d58f07184fea7539b8a1ef/lean/YangBounds/SlopeFrame.lean#L142)), the arithmetic of [`nine_short_profiles`](https://github.com/Justus42/matmul-rank-n2m/blob/9a61d1eb2b9d934271d58f07184fea7539b8a1ef/lean/YangBounds/SmallRanksNine.lean#L24) leaves two profiles, and [`exclude_nine_short_scaled`](https://github.com/Justus42/matmul-rank-n2m/blob/9a61d1eb2b9d934271d58f07184fea7539b8a1ef/lean/YangBounds/SmallRanksNine.lean#L55) excludes both with the quadratic bound [`zero_d_quadratic_bound`](https://github.com/Justus42/matmul-rank-n2m/blob/9a61d1eb2b9d934271d58f07184fea7539b8a1ef/lean/YangBounds/SlopeFiberK52.lean#L256). The hypothesis `2 ≠ 0`, transferred to the field of the moving frame, is used there and in [`moving_joint_budget`](https://github.com/Justus42/matmul-rank-n2m/blob/9a61d1eb2b9d934271d58f07184fea7539b8a1ef/lean/YangBounds/SlopeQuadratic.lean#L559) and [`quadratic_kernel_inequality`](https://github.com/Justus42/matmul-rank-n2m/blob/9a61d1eb2b9d934271d58f07184fea7539b8a1ef/lean/YangBounds/SlopeQuadraticBound.lean#L52). This branch does not use the rigidity argument of the characteristic-2 part.

**Lower bound, reduction without `2 ≠ 0`.** [`nine_algorithm_length_bound_of_noCaseA`](https://github.com/Justus42/matmul-rank-n2m/blob/9a61d1eb2b9d934271d58f07184fea7539b8a1ef/lean/YangBounds/NineShortAnyChar.lean#L78) runs the same chain without the hypothesis on `2`. There, [`nine_short_profile_any`](https://github.com/Justus42/matmul-rank-n2m/blob/9a61d1eb2b9d934271d58f07184fea7539b8a1ef/lean/YangBounds/NineShortAnyChar.lean#L42) and [`nine_short_scaled_caseA`](https://github.com/Justus42/matmul-rank-n2m/blob/9a61d1eb2b9d934271d58f07184fea7539b8a1ef/lean/YangBounds/NineShortAnyChar.lean#L61) leave only one profile, called profile A (`v = 3, g = 0, d = 0, e = 0, h* = 1, n = 3, s = 0`). The hypothesis [`NoCaseA (RatFunc K)`](https://github.com/Justus42/matmul-rank-n2m/blob/9a61d1eb2b9d934271d58f07184fea7539b8a1ef/lean/YangBounds/NineShortAnyChar.lean#L72) says that this profile never occurs for a length-44 algorithm over `RatFunc K`.

**Characteristic 2.** `noCaseA_charTwo` proves `NoCaseA k` for every field `k` of characteristic 2:

```lean
theorem noCaseA_charTwo (k : Type u) [Field k] [CharP k 2] : NoCaseA k :=
  Rigid.noCaseA_iff.mpr fun _ _ hA =>
    (Rigid.diagonal_witness hA).elim fun _ hf => Rigid.caseA_contradiction hA hf
```

[`Rigid.noCaseA_iff`](https://github.com/Justus42/matmul-rank-n2m/blob/9a61d1eb2b9d934271d58f07184fea7539b8a1ef/lean/YangBounds/RigidFrameA.lean#L51) restates `NoCaseA` with the bundled data `CaseA alg M`. From such data, [`Rigid.diagonal_witness`](https://github.com/Justus42/matmul-rank-n2m/blob/9a61d1eb2b9d934271d58f07184fea7539b8a1ef/lean/YangBounds/RigidWitnessB.lean#L457) constructs a diagonal witness (this step uses `(2 : RatFunc k) = 0`, which follows from `[CharP k 2]`; the moving frame `M` in `CaseA alg M` lies over `RatFunc k`), and [`Rigid.caseA_contradiction`](https://github.com/Justus42/matmul-rank-n2m/blob/9a61d1eb2b9d934271d58f07184fea7539b8a1ef/lean/YangBounds/TorusBoundN.lean#L215) derives `False` from `CaseA` and the witness.

**Combination.** `rank_3_2_9_all` splits on `(2 : K) = 0`. If `2 = 0`, then `K` has characteristic 2 (`CharTwo.of_one_ne_zero_of_two_eq_zero`), hence so has `RatFunc K` (a Mathlib instance), and `rank_3_2_9_of_noCaseA K (noCaseA_charTwo (RatFunc K))` gives the bound; here the moving frames lie over `RatFunc (RatFunc K)`. Otherwise `rank_3_2_9 K hTwo` gives it.

## Checks

The runs on the final-run commit, the axiom report for the Solution theorem and the Comparator result are listed in `lean/prosa/s18_06_schlusslauf.md` and in `review.notes` of `formalization.yaml`. The dependency list of the statement is `lean/prosa/s18_abhaengigkeiten.md`.
