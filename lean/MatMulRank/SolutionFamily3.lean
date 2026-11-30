module

public import MatMulRank.Definitions
public import MatMulRank.Solution
public import YangBounds.Fam3Endsatz

@[expose] public section

/-!
# Solution: proof of the statement `MatMulRank.lower_bound_family3`

Task S11-06 (stage 11, round 3): composition D-13 of `lean/prosa/s11_familie3_bauplan.md`
(Section 8.2, Section 9, item 5), after the model of `MatMulRank/SolutionFamily.lean`.

The definitions `MatMulRank.BilinearAlgorithm` and `MatMulRank.tensorRank` come from
`MatMulRank/Definitions.lean`, whose block of shared definitions is character for character
the block of `MatMulRank/ChallengeFamily3.lean` (checked by the job `lean-project.yml`). This file
does not import `MatMulRank.ChallengeFamily3` (it declares the same theorem name). It proves the
statement of `MatMulRank.lower_bound_family3` from the project's theorem
`YangBounds.Fam3.lower_bound_family3` (`YangBounds/Fam3Endsatz.lean`), transported along the
bridge `MatMulRank.tensorRank_eq_yangBounds` (`MatMulRank/Solution.lean`).

This file has no `sorry` of its own. Its comparator configuration is `lean/comparatorFamily3.json`.
-/

namespace MatMulRank

universe u

/-- **A lower bound for the tensor rank of `⟨3, 2, 5k + 3⟩`** (statement of
`MatMulRank/ChallengeFamily3.lean`). For every field `K` and every `k ≥ 2`:
`24 * k + 16 ≤ R_K(⟨3, 2, 5k + 3⟩)`. -/
theorem lower_bound_family3 (K : Type u) [Field K] (k : ℕ) (hk : 2 ≤ k) :
    24 * k + 16 ≤ tensorRank K 3 2 (5 * k + 3) := by
  rw [tensorRank_eq_yangBounds]
  exact YangBounds.Fam3.lower_bound_family3 K k hk

end MatMulRank
