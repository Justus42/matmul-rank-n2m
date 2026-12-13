module

public import MatMulRank.YangPlusOneBundle
public import YangBounds.PappusData13

@[expose] public section

namespace MatMulRank.Pappus

variable {K : Type*} [Field K]

noncomputable def dyadic13 (h : (2 : K) ≠ 0) : BilinearAlgorithm K 3 2 13 64 :=
  algorithm q13 (dyadic13_sound h) q13_check

noncomputable def parameter13 [CharP K 2] (a : K) (h0 : a ≠ 0) (h1 : a ≠ 1) :
    BilinearAlgorithm K 3 2 13 64 :=
  algorithm terms13 (poly_sound a denom13 (denom13_ne_zero a h0 h1)) check13

theorem exact13 (alg : BilinearAlgorithm K 3 2 13 64) : tensorRank K 3 2 13 = 64 := by
  apply le_antisymm
  · rw [tensorRank_eq_yangBounds]
    exact YangBounds.tensorRank_le alg.toYangBounds
  · have := yang_plus_one_from_twelve K 13 (by decide)
    omega

theorem rank13_ne_two (h : (2 : K) ≠ 0) : tensorRank K 3 2 13 = 64 :=
  exact13 (dyadic13 h)

/-- A third element allows specialization of the binary polynomial identity. -/
theorem rank13_of_third (h : ∃ a : K, a ≠ 0 ∧ a ≠ 1) :
    tensorRank K 3 2 13 = 64 := by
  by_cases hc : (2 : K) = 0
  · have : CharP K 2 := (CharP.charP_iff_prime_eq_zero Nat.prime_two).2 (by simpa using hc)
    obtain ⟨a, h0, h1⟩ := h
    exact exact13 (parameter13 a h0 h1)
  · exact rank13_ne_two hc

#print axioms rank13_ne_two
#print axioms rank13_of_third

end MatMulRank.Pappus
