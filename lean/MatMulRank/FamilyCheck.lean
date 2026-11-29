module

public import MatMulRank.SolutionFamily

@[expose] public section

/-!
# Check for `k = 1`: `35 ≤ R_K(⟨3,2,7⟩)` from the family theorem

Task S8-07 (stage 8, round 3): composition F-25 of `lean/prosa/s8_familie_bauplan.md`
(Section 4). The statement follows only from `MatMulRank.lower_bound_family`
(`MatMulRank/SolutionFamily.lean`) with `k = 1`, not from the `K327` files. No `sorry` of its own.
-/

namespace MatMulRank

universe u

/-- **F-25** (check `k = 1`). For every field `K`: `35 ≤ R_K(⟨3, 2, 7⟩)`, obtained from
`lower_bound_family` with `k = 1`. -/
theorem lower_bound_family_check_k_one (K : Type u) [Field K] :
    35 ≤ tensorRank K 3 2 7 := by
  have h := lower_bound_family K 1 le_rfl
  norm_num at h
  exact h

end MatMulRank
