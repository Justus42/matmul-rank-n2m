module

public import MatMulRank.YangPlusOneBundle
public import YangBounds.PappusData14

@[expose] public section

namespace MatMulRank.Pappus

variable {K : Type*} [Field K]

noncomputable def dyadic14 (h : ringChar K ≠ 2) : BilinearAlgorithm K 3 2 14 69 :=
  algorithm q14 (dyadic_sound h) q14_check

noncomputable def parameter14 [CharP K 2] (a : K) (h0 : a ≠ 0) (h1 : a ≠ 1) :
    BilinearAlgorithm K 3 2 14 69 :=
  algorithm terms14 (poly_sound a denom (denom_ne_zero a h0 h1)) check14

theorem exact14 (alg : BilinearAlgorithm K 3 2 14 69) : tensorRank K 3 2 14 = 69 := by
  apply le_antisymm
  · rw [tensorRank_eq_yangBounds]
    exact YangBounds.tensorRank_le alg.toYangBounds
  · have := yang_plus_one_from_twelve K 14 (by decide)
    omega

/-- A third element is sufficient in every characteristic. -/
theorem rank14_of_third (h : ∃ a : K, a ≠ 0 ∧ a ≠ 1) :
    tensorRank K 3 2 14 = 69 := by
  by_cases hc : ringChar K = 2
  · have : CharP K 2 := ringChar.of_eq hc
    obtain ⟨a, h0, h1⟩ := h
    exact exact14 (parameter14 a h0 h1)
  · exact exact14 (dyadic14 hc)

end MatMulRank.Pappus
