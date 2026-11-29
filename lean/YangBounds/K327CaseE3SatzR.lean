module

public import YangBounds.K327Defs
public import YangBounds.K327CaseE3Shape
public import YangBounds.K327Koszul

@[expose] public section

/-!
# G-11: Satz R for e = 3 (K-29)

Task S6-04 (stage 6, round 2): skeleton, statement G-11 of `lean/prosa/s6_327_bauplan.md`
(Section 3.3), chain link K-29. The proof was left as `sorry` in the skeleton.

Task S6-19 (stage 6): proof of G-11; this file contains no `sorry`.
-/

namespace YangBounds
namespace K327

open S4BedingterAusschluss MvPolynomial Module

universe u

variable {K : Type u} [Field K]

/-- **G-11** (K-29). If `dim w·P_2 = 6` (`e = 3`), then (KS) holds for `w` and `dim K″ = 21`. -/
theorem satzR_e3 (alg : BilinearAlgorithm K 3 2 7 34) (hs : Scaled alg)
    (h2 : YangN3Teil3.SN2 alg) {w : Fin 34 → K} (hw : IsW alg w)
    (he : finrank K (wP alg w 2) = 6) :
    KS alg w ∧ finrank K (Kpp alg) = 21 := by
  obtain ⟨⟨u, hu, hJ⟩, hinj, hdim⟩ := shape_e3 alg hs h2 hw he
  refine ⟨fun j hj => ?_, hdim⟩
  rw [mem_J30] at hj
  obtain ⟨hjJ, hsyz⟩ := hj
  -- `j_i = w·φ_i + s_i·u` with `deg φ_i ≤ 2` and `s_i` constant (K-28).
  choose F G hF hG hFG using fun i => mem_rep.mp (le_rep20 hJ (hjJ i))
  have hGC : ∀ i, G i = C ((G i).coeff 0) := fun i =>
    totalDegree_eq_zero_iff_eq_C.mp (Nat.le_zero.mp (hG i))
  -- `0 = Σ_i a_i·j_i = w·(φ_0 + a_1φ_1 + a_2φ_2) + u·(s_0 + s_1a_1 + s_2a_2)`.
  have hsum : w * ev (aVec alg 1) (aVec alg 2) (F 0 + X 0 * F 1 + X 1 * F 2) +
      u * ev (aVec alg 1) (aVec alg 2) (G 0 + X 0 * G 1 + X 1 * G 2) = 0 := by
    rw [← hsyz, ← hFG 0, ← hFG 1, ← hFG 2]
    simp only [map_add, map_mul, ev_X0, ev_X1]
    ring
  have hdegF : (F 0 + X 0 * F 1 + X 1 * F 2).totalDegree ≤ 3 := by
    refine (totalDegree_add _ _).trans (max_le ((totalDegree_add _ _).trans (max_le ?_ ?_)) ?_)
    · exact (hF 0).trans (by norm_num)
    · refine (totalDegree_mul _ _).trans ?_
      rw [totalDegree_X]
      have := hF 1
      omega
    · refine (totalDegree_mul _ _).trans ?_
      rw [totalDegree_X]
      have := hF 2
      omega
  have hdegG : (G 0 + X 0 * G 1 + X 1 * G 2).totalDegree ≤ 1 := by
    refine (totalDegree_add _ _).trans (max_le ((totalDegree_add _ _).trans (max_le ?_ ?_)) ?_)
    · exact (hG 0).trans (by norm_num)
    · refine (totalDegree_mul _ _).trans ?_
      rw [totalDegree_X]
      have := hG 1
      omega
    · refine (totalDegree_mul _ _).trans ?_
      rw [totalDegree_X]
      have := hG 2
      omega
  -- Injectivity of `ε` on `P_3 ⊕ P_1` (K-28 (c)).
  obtain ⟨hF0, hG0⟩ := hinj u hu hJ _ _ hdegF hdegG hsum
  -- All `s_i` vanish.
  have hs0 : ∀ i, G i = 0 := by
    have e00 := congrArg (eval ![0, 0]) hG0
    have e10 := congrArg (eval ![1, 0]) hG0
    have e01 := congrArg (eval ![0, 1]) hG0
    rw [hGC 0, hGC 1, hGC 2] at e00 e10 e01
    simp at e00 e10 e01
    intro i
    rw [hGC i]
    fin_cases i
    · simp [e00]
    · simp only [e00, zero_add] at e10
      simp [e10]
    · simp only [e00, zero_add] at e01
      simp [e01]
  -- Koszul in degree 2 (K-3) gives the `ψ_{ik}`.
  obtain ⟨ψ, hψ1, hψ2, hψ3, hψ4⟩ := koszul_deg2 F hF hF0
  refine ⟨ψ, hψ1, hψ2, hψ3, fun i => ?_⟩
  rw [← hFG i, hs0 i, ← hψ4 i, map_zero, mul_zero, add_zero]

end K327
end YangBounds
