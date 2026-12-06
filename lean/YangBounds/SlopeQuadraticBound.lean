module

public import YangBounds.SlopeQuadratic

@[expose] public section

/-! # The quadratic kernel inequality -/

noncomputable section

namespace YangBounds.Slope.Brent

open K327 Module

universe u

variable {K : Type u} [Field K] {m r : ℕ} (M : BilinearAlgorithm K 3 2 m r)

/-- T-49. Rank–nullity for the quadratic evaluation on the defect kernel. -/
theorem quadratic_dimension_budget (hs : Scaled M) (hTwo : (2 : K) ≠ 0) :
    6 * (n M - (bE M : ℤ)) ≤
      (finrank K (HP2 M) : ℤ) + (qY M : ℤ) + 3 * (finrank K (EE M) : ℤ) := by
  let f := quadraticEval M (heInAmbient M)
  have hImage : LinearMap.range f ≤ HP2 M := by
    rintro _ ⟨z, rfl⟩
    refine ⟨fun i => (z i).1, ?_⟩
    simp only [f, quadraticEval, LinearMap.sum_apply, LinearMap.comp_apply, LinearMap.proj_apply]
    rfl
  have hEval := LinearMap.finrank_range_add_finrank_ker
    (K := K) (V := Fin 6 → ↥(HE M)) (V₂ := Fin r → K) f
  have hFree : ∀ _ : Fin 6, Module.Free K ↥(HE M) :=
    fun _ => Module.Free.of_basis (Basis.ofVectorSpace K ↥(HE M))
  have hPi := @Module.finrank_pi_fintype K _ _ (Fin 6) _ (fun _ => ↥(HE M)) _ _ hFree _
  rw [hPi] at hEval
  simp only [Finset.sum_const, Finset.card_univ, Fintype.card_fin, smul_eq_mul] at hEval
  change finrank K (LinearMap.range f) + finrank K (K2 M) = 6 * finrank K (HE M) at hEval
  have hHE := LinearMap.finrank_range_add_finrank_ker (psi M)
  change bE M + finrank K (HE M) = finrank K (S8.f0N M) at hHE
  have hDim := Submodule.finrank_mono hImage
  have hKer := quadratic_kernel_bound M hs hTwo
  unfold n
  omega

/-- T-50. The dimension identity for H. -/
theorem quadratic_dim_three (hs : Scaled M) :
    5 * n M = 3 * (m : ℤ) - 3 * x M + 5 * (g M + d M + e M) := by
  obtain ⟨h₁, h₂⟩ := slope_dimension_identities M hs
  have hv : v M = n M - s M := rfl
  omega

/-- The kernel inequality obtained by charging the two restricted error images together. -/
theorem quadratic_kernel_inequality (hs : Scaled M) (hTwo : (2 : K) ≠ 0)
    (l : Fin 2 → K) (hgood : GoodDirection M l)
    (hbudget : bE M + rE M l ≤ 2 * epsilon M l - nu M l)
    (hL3 : (epsilon M l : ℤ) ≤ g M + 2 * d M) :
    5 * (s M : ℤ) ≤ 12 * g M + 24 * d M + hStar M - 2 * (nu M l : ℤ) := by
  have hν : nu M l ≤ epsilon M l := by
    rw [nu, LinearMap.range_comp, epsilon]
    exact Submodule.finrank_map_le _ _
  have hbudgetZ : (bE M : ℤ) + rE M l ≤ 2 * (epsilon M l : ℤ) - (nu M l : ℤ) := by
    have h : bE M + rE M l + nu M l ≤ 2 * epsilon M l := by omega
    have hz : (bE M : ℤ) + (rE M l : ℤ) + (nu M l : ℤ) ≤ 2 * (epsilon M l : ℤ) := by
      exact_mod_cast h
    omega
  have hCount := quadratic_dimension_budget M hs hTwo
  have hTarget := quadratic_target_bound M
  have hEE := rank_EE_le M l hgood
  have hY := Y_error_bound M hs l hgood
  have hIntermediate : 5 * n M ≤
      5 * v M + 12 * g M + 24 * d M + hStar M - 2 * (nu M l : ℤ) := by
    omega
  have hv : v M = n M - s M := rfl
  omega

#print axioms quadratic_dimension_budget
#print axioms quadratic_dim_three
#print axioms quadratic_kernel_inequality

end YangBounds.Slope.Brent
