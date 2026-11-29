module

public import YangBounds.FamV0
public import YangBounds.FamBrent
public import YangBounds.FamDelta
public import YangBounds.FamRestfall

@[expose] public section

/-!
# F-13, F-14, F-15: `Θ(J³_0) ⊆ K″`, `dim K″`, and (GM) for the family

Task S8-07 (stage 8, round 3): skeleton, statements F-13, F-14 and F-15 of
`lean/prosa/s8_familie_bauplan.md` (Section 3.3, Glied 6 and Glied 3 (3c)). Proofs:
task S8-08 (stage 8, round 4), following Glied 6 and Glied 3 (3c) of the plan. F-14 uses F-02
(`S8.kpp_dim_bound_alg`, `S8KppAnwendung.lean`), F-06, F-10; F-13 uses F-06, F-07, F-12;
F-15 uses F-06, F-07, F-10, F-12, F-13, F-14. Helper lemmas carry the prefix `gm_`.
-/

namespace YangBounds
namespace Fam

open S4BedingterAusschluss K327 Module
open S8 (f0N)

universe u

variable {K : Type u} [Field K]

/-! ## Helpers (prefix `gm_`) -/

section Helpers

variable {m r : ℕ} (alg : BilinearAlgorithm K 3 2 m r)

/-- Under (SC), `a_0 = 1`. -/
theorem gm_aVec_zero (hs : Scaled alg) : aVec alg 0 = 1 := funext fun t => hs t

/-- Under (SC), `c_i = a_0·b_i − a_i·b_0`. -/
theorem gm_cVec_eq (hs : Scaled alg) (i : Fin 3) :
    cVec alg i = aVec alg 0 * bVec alg i - aVec alg i * bVec alg 0 := by
  rw [cVec, gm_aVec_zero alg hs, one_mul]

/-- The three conditions in `f_0(N) = J ∩ a_1⁻¹J ∩ a_2⁻¹J`. -/
theorem gm_mem_f0N {g : Fin r → K} (hg : g ∈ f0N alg) :
    g ∈ Jspace alg ∧ aVec alg 1 * g ∈ Jspace alg ∧ aVec alg 2 * g ∈ Jspace alg := by
  simp only [f0N, Submodule.mem_inf, Submodule.mem_comap, LinearMap.mulLeft_apply] at hg
  exact ⟨hg.1.1, hg.1.2, hg.2⟩

/-- `K′ ⊆ K″`. -/
theorem gm_Kprime_le_Kpp : Kprime alg ≤ Kpp alg :=
  le_sup_left.trans le_sup_left

/-- `a_1·K′ ⊆ K″` and `a_2·K′ ⊆ K″`. -/
theorem gm_aVec_mul_Kprime_mem {y : Fin r → K} (hy : y ∈ Kprime alg) :
    aVec alg 1 * y ∈ Kpp alg ∧ aVec alg 2 * y ∈ Kpp alg := by
  constructor
  · have h : aVec alg 1 * y ∈ (Kprime alg).map (LinearMap.mulLeft K (aVec alg 1)) :=
      Submodule.mem_map_of_mem (f := LinearMap.mulLeft K (aVec alg 1)) hy
    exact (le_sup_right.trans le_sup_left : _ ≤ Kpp alg) h
  · have h : aVec alg 2 * y ∈ (Kprime alg).map (LinearMap.mulLeft K (aVec alg 2)) :=
      Submodule.mem_map_of_mem (f := LinearMap.mulLeft K (aVec alg 2)) hy
    exact (le_sup_right : _ ≤ Kpp alg) h

/-- Glied 6 (6a), the step from 0-d (iv): for `g_0, g_1, g_2 ∈ J`,
`−(c_1·g_0 + c_2·g_1 + ω_12·g_2) ∈ K″`. -/
theorem gm_theta_term_mem (hs : Scaled alg) {g₀ g₁ g₂ : Fin r → K}
    (h₀ : g₀ ∈ Jspace alg) (h₁ : g₁ ∈ Jspace alg) (h₂ : g₂ ∈ Jspace alg) :
    -(cVec alg 1 * g₀ + cVec alg 2 * g₁ + omega12 alg * g₂) ∈ Kpp alg := by
  obtain ⟨-, -, -, -, -, -, hω⟩ := decomp_gen alg hs
  refine (Kpp alg).neg_mem ((Kpp alg).add_mem ((Kpp alg).add_mem ?_ ?_) ?_)
  · rw [gm_cVec_eq alg hs]
    exact hω 0 1 g₀ h₀
  · rw [gm_cVec_eq alg hs]
    exact hω 0 2 g₁ h₁
  · rw [omega12]
    exact hω 1 2 g₂ h₂

/-- Glied 6 (6c), the computation: if `a·y ∈ K″` and `a·h_i ∈ J`, then
`a·(y − (c_1·h_0 + c_2·h_1 + ω_12·h_2)) ∈ K″`. -/
theorem gm_mul_mem (hs : Scaled alg) {a y : Fin r → K} {h : Fin 3 → Fin r → K}
    (hy : a * y ∈ Kpp alg) (hh : ∀ i, a * h i ∈ Jspace alg) :
    a * (y + -(cVec alg 1 * h 0 + cVec alg 2 * h 1 + omega12 alg * h 2)) ∈ Kpp alg := by
  have e : a * (y + -(cVec alg 1 * h 0 + cVec alg 2 * h 1 + omega12 alg * h 2)) =
      a * y + -(cVec alg 1 * (a * h 0) + cVec alg 2 * (a * h 1) + omega12 alg * (a * h 2)) := by
    ring
  rw [e]
  exact (Kpp alg).add_mem hy (gm_theta_term_mem alg hs (hh 0) (hh 1) (hh 2))

end Helpers

/-- Glied 6 (6a) with Glied 5: every element of `Θ(J³_0)` is
`−(c_1·h_0 + c_2·h_1 + ω_12·h_2)` with `h_0, h_1, h_2 ∈ f_0(N)`. -/
theorem gm_theta_J30 (k : ℕ) (hk : 1 ≤ k)
    (alg : BilinearAlgorithm K 3 2 (5 * k + 2) (24 * k + 10)) (hs : Scaled alg)
    (h2 : YangN3Teil3.SN2 alg) {j : Fin 3 → Fin (24 * k + 10) → K} (hj : j ∈ J30 alg) :
    ∃ h : Fin 3 → Fin (24 * k + 10) → K, (∀ i, h i ∈ f0N alg) ∧
      Theta alg j = -(cVec alg 1 * h 0 + cVec alg 2 * h 1 + omega12 alg * h 2) := by
  rw [KS'_fam k hk alg hs h2] at hj
  obtain ⟨h, hh, rfl⟩ := Submodule.mem_map.1 hj
  exact ⟨h, mem_cube.1 hh, (delta_props alg h).2.1⟩

/-- **F-13** (Glied 6 (6a)). `Θ(J³_0) ⊆ K″`. -/
theorem theta_le_fam (k : ℕ) (hk : 1 ≤ k)
    (alg : BilinearAlgorithm K 3 2 (5 * k + 2) (24 * k + 10)) (hs : Scaled alg)
    (h2 : YangN3Teil3.SN2 alg) :
    (J30 alg).map (Theta alg) ≤ Kpp alg := by
  rintro _ ⟨j, hj, rfl⟩
  obtain ⟨h, hh, he⟩ := gm_theta_J30 k hk alg hs h2 hj
  rw [he]
  exact gm_theta_term_mem alg hs (gm_mem_f0N alg (hh 0)).1 (gm_mem_f0N alg (hh 1)).1
    (gm_mem_f0N alg (hh 2)).1

/-- **F-14** (Glied 3 (3c)). `dim K″ = 15k + 6 = 3m`. -/
theorem kpp_fam (k : ℕ) (hk : 1 ≤ k)
    (alg : BilinearAlgorithm K 3 2 (5 * k + 2) (24 * k + 10)) (hs : Scaled alg)
    (h2 : YangN3Teil3.SN2 alg) :
    finrank K (Kpp alg) = 15 * k + 6 := by
  have hb := S8.kpp_dim_bound_alg alg hs
  have hr := (decomp_gen alg hs).2.1
  obtain ⟨hK, -, hf, -⟩ := spaces_fam k hk alg hs h2
  rw [hK, hf] at hb
  rw [hK] at hr
  omega

/-- **F-15** (Glied 6, (GM) without the part `J³_0 ⊆ (w·P_2)³`). `dim K″ = 15k + 6`; `K″` is
an `𝒜`-module; `K″ = K′ ⊕ Θ(J³_0)`; `K^r = K″ + b_0·K′`. -/
theorem satzG_GM_fam (k : ℕ) (hk : 1 ≤ k)
    (alg : BilinearAlgorithm K 3 2 (5 * k + 2) (24 * k + 10)) (hs : Scaled alg)
    (h2 : YangN3Teil3.SN2 alg) :
    finrank K (Kpp alg) = 15 * k + 6 ∧
      IsAModule alg (Kpp alg) ∧
      Kpp alg = Kprime alg ⊔ (J30 alg).map (Theta alg) ∧
      Disjoint (Kprime alg) ((J30 alg).map (Theta alg)) ∧
      Kpp alg ⊔ (Kprime alg).map (LinearMap.mulLeft K (bVec alg 0)) = ⊤ := by
  obtain ⟨htop, -, -, -, hdisj, -, -⟩ := decomp_gen alg hs
  obtain ⟨hK, -, -, -, -, hT⟩ := spaces_fam k hk alg hs h2
  have hpp := kpp_fam k hk alg hs h2
  have hdisj' : Disjoint (Kprime alg) ((J30 alg).map (Theta alg)) := hdisj.symm
  have hle : Kprime alg ⊔ (J30 alg).map (Theta alg) ≤ Kpp alg :=
    sup_le (gm_Kprime_le_Kpp alg) (theta_le_fam k hk alg hs h2)
  have hfin : finrank K ↥(Kprime alg ⊔ (J30 alg).map (Theta alg)) = finrank K ↥(Kpp alg) := by
    have h := Submodule.finrank_sup_add_finrank_inf_eq (Kprime alg) ((J30 alg).map (Theta alg))
    rw [hdisj'.eq_bot, finrank_bot] at h
    omega
  have heq : Kpp alg = Kprime alg ⊔ (J30 alg).map (Theta alg) :=
    (Submodule.eq_of_le_of_finrank_eq hle hfin).symm
  refine ⟨hpp, ?_, heq, hdisj', htop⟩
  intro x hx
  rw [heq] at hx
  obtain ⟨y, hy, z, hz, rfl⟩ := Submodule.mem_sup.1 hx
  obtain ⟨j, hj, rfl⟩ := Submodule.mem_map.1 hz
  obtain ⟨h, hh, he⟩ := gm_theta_J30 k hk alg hs h2 hj
  rw [he]
  obtain ⟨hy1, hy2⟩ := gm_aVec_mul_Kprime_mem alg hy
  exact ⟨gm_mul_mem alg hs hy1 fun i => (gm_mem_f0N alg (hh i)).2.1,
    gm_mul_mem alg hs hy2 fun i => (gm_mem_f0N alg (hh i)).2.2⟩

end Fam
end YangBounds
