module

public import YangBounds.PappusRank
public import YangBounds.PappusData15
public import YangBounds.PappusData16
public import YangBounds.PappusData17
public import Mathlib.Data.Fintype.EquivFin

@[expose] public section

namespace MatMulRank.Pappus

variable {K : Type*} [Field K]

noncomputable def parameter15 [CharP K 2] (a : K) (h0 : a ≠ 0) (h1 : a ≠ 1) :
    BilinearAlgorithm K 3 2 15 74 :=
  algorithm terms15 (poly_sound a denom (denom_ne_zero a h0 h1)) check15

noncomputable def parameter16 [CharP K 2] (a : K) (h0 : a ≠ 0) (h1 : a ≠ 1) :
    BilinearAlgorithm K 3 2 16 79 :=
  algorithm terms16 (poly_sound a denom (denom_ne_zero a h0 h1)) check16

theorem rank15_parameter [CharP K 2] (a : K) (h0 : a ≠ 0) (h1 : a ≠ 1) :
    tensorRank K 3 2 15 = 74 :=
  exact15 (parameter15 a h0 h1)

theorem rank16_parameter [CharP K 2] (a : K) (h0 : a ≠ 0) (h1 : a ≠ 1) :
    tensorRank K 3 2 16 = 79 :=
  exact16 (parameter16 a h0 h1)

/-- A third element is sufficient in every characteristic. -/
theorem ranks_of_third (h : ∃ a : K, a ≠ 0 ∧ a ≠ 1) :
    tensorRank K 3 2 15 = 74 ∧ tensorRank K 3 2 16 = 79 := by
  by_cases hc : ringChar K = 2
  · have : CharP K 2 := ringChar.of_eq hc
    obtain ⟨a, h0, h1⟩ := h
    exact ⟨rank15_parameter a h0 h1, rank16_parameter a h0 h1⟩
  · exact ⟨rank15_ne_two hc, rank16_ne_two hc⟩

theorem ranks_finite [Fintype K] (h : 2 < Fintype.card K) :
    tensorRank K 3 2 15 = 74 ∧ tensorRank K 3 2 16 = 79 := by
  classical
  have lt : ({0, 1} : Finset K).card < (Finset.univ : Finset K).card := by
    simpa [zero_ne_one] using h
  obtain ⟨a, _, ha⟩ := Finset.exists_mem_notMem_of_card_lt_card lt
  exact ranks_of_third ⟨a, by simpa using ha⟩

theorem ranks_infinite (K : Type*) [Field K] [Infinite K] :
    tensorRank K 3 2 15 = 74 ∧ tensorRank K 3 2 16 = 79 := by
  classical
  obtain ⟨a, ha⟩ := Infinite.exists_notMem_finset ({0, 1} : Finset K)
  exact ranks_of_third ⟨a, by simpa using ha⟩

noncomputable def binary17 (K : Type*) [Field K] [CharP K 2] :
    BilinearAlgorithm K 3 2 17 84 :=
  algorithm terms17 (poly_sound (0 : K) [1] (by simp [value])) check17

theorem rank17_upper (K : Type*) [Field K] [CharP K 2] :
    tensorRank K 3 2 17 ≤ 84 := by
  rw [tensorRank_eq_yangBounds]
  exact YangBounds.tensorRank_le (binary17 K).toYangBounds

theorem rank17_lower (K : Type*) [Field K] :
    83 ≤ tensorRank K 3 2 17 := by
  have := yang_plus_one_from_twelve K 17 (by decide)
  omega

end MatMulRank.Pappus
