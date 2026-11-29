module

public import YangBounds.FamDefs

@[expose] public section

/-!
# F-07: the map `δ`

Task S8-07 (stage 8, round 3): skeleton, statement F-07 of `lean/prosa/s8_familie_bauplan.md`
(Section 3.3, Glied 0-e). Task S8-13 (stage 8, round 5): proof (a computation, plan Glied 0-e).
-/

namespace YangBounds
namespace Fam

open S4BedingterAusschluss K327 Module
open S8 (f0N)

universe u

variable {K : Type u} [Field K]

/-- **F-07** (Glied 0-e). For `h ∈ (K^r)³`: `δ(h)_0 + a_1·δ(h)_1 + a_2·δ(h)_2 = 0`;
`Θ(δ(h)) = −(c_1·h_0 + c_2·h_1 + ω_12·h_2)`; `δ(h) = 0` iff `h_0 = a_2·h_2` and
`h_1 = −a_1·h_2`; `δ` maps `f_0(N)³` into `J³`. -/
theorem delta_props {m r : ℕ} (alg : BilinearAlgorithm K 3 2 m r) (h : Fin 3 → Fin r → K) :
    syzMap alg (delta alg h) = 0 ∧
      Theta alg (delta alg h) = -(cVec alg 1 * h 0 + cVec alg 2 * h 1 + omega12 alg * h 2) ∧
      (delta alg h = 0 ↔ h 0 = aVec alg 2 * h 2 ∧ h 1 = -(aVec alg 1 * h 2)) ∧
      (h ∈ cube (f0N alg) → delta alg h ∈ cube (Jspace alg)) := by
  -- the three components of `δ(h)`
  have d0 : delta alg h 0 = aVec alg 1 * h 0 + aVec alg 2 * h 1 := by
    rw [delta_apply]; rfl
  have d1 : delta alg h 1 = -h 0 + aVec alg 2 * h 2 := by
    rw [delta_apply]; rfl
  have d2 : delta alg h 2 = -h 1 - aVec alg 1 * h 2 := by
    rw [delta_apply]; rfl
  refine ⟨?_, ?_, ?_, ?_⟩
  · -- (i) the syzygy `δ(h)_0 + a_1·δ(h)_1 + a_2·δ(h)_2 = 0`
    rw [syzMap_apply, d0, d1, d2]
    ring
  · -- (ii) `Θ(δ(h)) = −(c_1·h_0 + c_2·h_1 + ω_12·h_2)`, with `c_i = b_i − a_i·b_0`
    rw [Theta_apply, Fin.sum_univ_three, d0, d1, d2]
    simp only [cVec, omega12]
    ring
  · -- (iii) the kernel of `δ`
    constructor
    · intro hz
      have e1 : -h 0 + aVec alg 2 * h 2 = 0 := by
        rw [← d1, hz]; rfl
      have e2 : -h 1 - aVec alg 1 * h 2 = 0 := by
        rw [← d2, hz]; rfl
      exact ⟨by linear_combination -e1, by linear_combination -e2⟩
    · rintro ⟨h0, h1⟩
      funext i
      fin_cases i
      · show delta alg h 0 = 0
        rw [d0, h0, h1]
        ring
      · show delta alg h 1 = 0
        rw [d1, h0]
        ring
      · show delta alg h 2 = 0
        rw [d2, h1]
        ring
  · -- (iv) `δ(f_0(N)³) ⊆ J³`, since `f_0(N) ⊆ J` and `a_i·f_0(N) ⊆ J`
    intro hm
    rw [mem_cube] at hm ⊢
    have key : ∀ j, h j ∈ Jspace alg ∧ aVec alg 1 * h j ∈ Jspace alg ∧
        aVec alg 2 * h j ∈ Jspace alg := by
      intro j
      have hj := hm j
      simp only [S8.f0N, Submodule.mem_inf, Submodule.mem_comap,
        LinearMap.mulLeft_apply] at hj
      exact ⟨hj.1.1, hj.1.2, hj.2⟩
    intro i
    fin_cases i
    · show delta alg h 0 ∈ Jspace alg
      rw [d0]
      exact add_mem (key 0).2.1 (key 1).2.2
    · show delta alg h 1 ∈ Jspace alg
      rw [d1]
      exact add_mem (neg_mem (key 0).1) (key 2).2.2
    · show delta alg h 2 ∈ Jspace alg
      rw [d2]
      exact sub_mem (neg_mem (key 1).1) (key 2).2.1

end Fam
end YangBounds
