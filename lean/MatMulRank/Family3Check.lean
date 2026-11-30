module

public import MatMulRank.SolutionFamily3

@[expose] public section

/-!
# Check for `k = 2`: `64 ≤ R_K(⟨3,2,13⟩)` from the family theorem

Task S11-06 (stage 11, round 3): composition D-15 of `lean/prosa/s11_familie3_bauplan.md`
(Section 8.2, Section 9, item 6). The statement follows only from
`MatMulRank.lower_bound_family3` (`MatMulRank/SolutionFamily3.lean`) with `k = 2`.
No `sorry` of its own.
-/

namespace MatMulRank

universe u

/-- **D-15** (check `k = 2`). For every field `K`: `64 ≤ R_K(⟨3, 2, 13⟩)`, obtained from
`lower_bound_family3` with `k = 2`. -/
theorem lower_bound_family3_check_k_two (K : Type u) [Field K] :
    64 ≤ tensorRank K 3 2 13 := by
  have h := lower_bound_family3 K 2 le_rfl
  norm_num at h
  exact h

end MatMulRank
