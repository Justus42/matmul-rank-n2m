module

public import YangBounds.PappusData18
public import YangBounds.PappusPolynomial
public import YangBounds.PappusRank

@[expose] public section

namespace MatMulRank.Pappus

set_option maxHeartbeats 64000000 in
theorem binary18_check : check (polyOps [1]) 18 binaryTerms18 = true := by
  unfold check
  apply checkInputs <;> decide +kernel

noncomputable def binary18 (K : Type*) [Field K] [CharP K 2] :
    BilinearAlgorithm K 3 2 18 89 :=
  algorithm binaryTerms18 (poly_sound (0 : K) [1] (by simp [value])) binary18_check

theorem rank18_upper_char2 (K : Type*) [Field K] [CharP K 2] :
    tensorRank K 3 2 18 ≤ 89 := by
  rw [tensorRank_eq_yangBounds]
  exact YangBounds.tensorRank_le (binary18 K).toYangBounds

end MatMulRank.Pappus
