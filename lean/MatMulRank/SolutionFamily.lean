module

public import MatMulRank.Definitions
public import MatMulRank.Solution
public import YangBounds.FamEndsatz

@[expose] public section

/-!
# Solution: proof of the statement `MatMulRank.lower_bound_family`

Task S8-07 (stage 8, round 3): composition F-24 of `lean/prosa/s8_familie_bauplan.md`
(Section 3.3, 3.5 and Section 4), after the model of `MatMulRank/Solution327.lean`.

The definitions `MatMulRank.BilinearAlgorithm` and `MatMulRank.tensorRank` come from
`MatMulRank/Definitions.lean`, whose block of shared definitions is character for character
the block of `MatMulRank/ChallengeFamily.lean` (checked by the job `lean-project.yml`). This file
does not import `MatMulRank.ChallengeFamily` (it declares the same theorem name). It proves the
statement of `MatMulRank.lower_bound_family` from the project's theorem
`YangBounds.Fam.lower_bound_family` (`YangBounds/FamEndsatz.lean`), transported along the bridge
`MatMulRank.tensorRank_eq_yangBounds` (`MatMulRank/Solution.lean`).

This file has no `sorry` of its own. Its comparator configuration is `lean/comparatorFamily.json`.
-/

namespace MatMulRank

universe u

/-- **A lower bound for the tensor rank of `⟨3, 2, 5k + 2⟩`** (statement of
`MatMulRank/ChallengeFamily.lean`). For every field `K` and every `k ≥ 1`:
`24 * k + 11 ≤ R_K(⟨3, 2, 5k + 2⟩)`. -/
theorem lower_bound_family (K : Type u) [Field K] (k : ℕ) (hk : 1 ≤ k) :
    24 * k + 11 ≤ tensorRank K 3 2 (5 * k + 2) := by
  rw [tensorRank_eq_yangBounds]
  exact YangBounds.Fam.lower_bound_family K k hk

end MatMulRank
