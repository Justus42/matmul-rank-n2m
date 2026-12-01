module

public import YangBounds.Fam3J30
public import YangBounds.Fam3K1
public import YangBounds.FamV0

@[expose] public section

/-! # Dimension identities and Koszul defects for scaled algorithms -/

noncomputable section

namespace YangBounds.Slope

open S4BedingterAusschluss K327 Fam Fam3 Module
open S8 (f0N)

universe u

variable {F : Type u} [Field F] {m r : ℕ} (M : BilinearAlgorithm F 3 2 m r)

local notation "S" => subP1 M (Jspace M)

/-- The dimension of `Kprime M`. -/
def «k′» : ℤ := (finrank F (Kprime M) : ℤ)

/-- The dimension of `Kpp M`. -/
def ℓ : ℤ := (finrank F (Kpp M) : ℤ)

/-- The dimension of `J30 M`. -/
def ρ : ℤ := (finrank F (J30 M) : ℤ)

/-- The dimension of `f0N M`. -/
def n : ℤ := (finrank F (f0N M) : ℤ)

/-- The dimension of `V0 M`. -/
def s : ℤ := (finrank F (V0 M) : ℤ)

/-- The dimension of `f0N M` in excess of `V0 M`. -/
def v : ℤ := n M - s M

-- Kopie aus Paket D, bei der Integration zu entfernen.
/-- The dimension of `Kprime M` in excess of `S`. -/
def g : ℤ := (finrank F (Kprime M) : ℤ) - finrank F S

/-- The dimension of `Kpp M` in excess of `Kprime M` and the theta image. -/
def d : ℤ := (finrank F (Kpp M) : ℤ) - finrank F (Kprime M) - finrank F (J30 M)

/-- The slack in the dimension bound for `Kpp M`. -/
def e : ℤ := 3 * «k′» M - 3 * (m : ℤ) + n M - ℓ M

/-- The slack in the bound `3n ≤ ρ + s` from the Koszul map on `f0N M`. -/
def hStar : ℤ := ρ M - 3 * n M + s M

/-- The dimension of `Kpp M` in excess of `3m`. -/
def δ : ℤ := ℓ M - 3 * (m : ℤ)

/-- The length excess `5r - 24m`. -/
def x (_M : BilinearAlgorithm F 3 2 m r) : ℤ := 5 * (r : ℤ) - 24 * (m : ℤ)

-- Kopie aus Paket D, bei der Integration zu entfernen.
private theorem syzygy_span_le (hs : Scaled M) : S ≤ Kprime M := by
  exact sup_le (sup_le (decomp_J_le_Kprime M hs) (S8.hyp_map_mul_le_Kprime M 1))
    (S8.hyp_map_mul_le_Kprime M 2)

/-- S-07. The image of the sum map is `S`, and its kernel on `J³` is `J³₀`. -/
theorem syzygy_dimension (hs : Scaled M) :
    S ≤ Kprime M ∧ finrank F (J30 M) + finrank F S = 3 * m := by
  refine ⟨syzygy_span_le M hs, ?_⟩
  have hImage : (cube (Jspace M)).map (syzMap M) = S := by
    apply le_antisymm
    · rintro _ ⟨j, hj, rfl⟩
      rw [syzMap_apply]
      have hj' := mem_cube.mp hj
      exact Submodule.add_mem_sup (Submodule.add_mem_sup (hj' 0) ⟨j 1, hj' 1, rfl⟩)
        ⟨j 2, hj' 2, rfl⟩
    · intro x hx
      unfold subP1 at hx
      obtain ⟨x01, hx01, _, ⟨x₂, hx₂, rfl⟩, rfl⟩ := Submodule.mem_sup.mp hx
      obtain ⟨x₀, hx₀, _, ⟨x₁, hx₁, rfl⟩, rfl⟩ := Submodule.mem_sup.mp hx01
      refine ⟨![x₀, x₁, x₂], mem_cube.mpr (fun i => ?_), rfl⟩
      fin_cases i <;> assumption
  have h := YangN3Teil3.finrank_map_add_finrank_inf_ker (syzMap M) (cube (Jspace M))
  change finrank F ((cube (Jspace M)).map (syzMap M)) + finrank F (J30 M) = _ at h
  rw [hImage, j30_finrank_cube, S8.finrank_Jspace, add_comm] at h
  exact h

/-- S-09. The two integer dimension identities under scaling. -/
theorem slope_dimension_identities (hs : Scaled M) :
    x M = v M + g M + 2 * d M + 2 * e M + hStar M ∧
      5 * s M = 3 * (m : ℤ) - 8 * x M + 10 * g M + 15 * d M + 15 * e M + 5 * hStar M := by
  have hKprime := decomp_finrank_Kprime M
  have hSyzygy := (syzygy_dimension M hs).2
  simp only [x, v, g, d, e, hStar, «k′», ℓ, ρ, n, s]
  constructor <;> omega

/-- S-08. All five dimension defects are nonnegative under scaling. -/
theorem koszul_defects_nonneg (hs : Scaled M) :
    0 ≤ v M ∧ 0 ≤ g M ∧ 0 ≤ d M ∧ 0 ≤ e M ∧ 0 ≤ hStar M := by
  refine ⟨?_, ?_, ?_, ?_, ?_⟩
  · have hV0 := Submodule.finrank_mono (famV0_V0_le_f0N M)
    unfold v n s
    omega
  · have hSpan := Submodule.finrank_mono (syzygy_dimension M hs).1
    unfold g
    omega
  · obtain ⟨-, -, hK1, -⟩ := k1 M hs
    unfold d
    omega
  · have hKpp := S8.kpp_dim_bound_alg M hs
    simp only [e, «k′», n, ℓ]
    omega
  · have hImage : (cube (f0N M)).map (Fam.delta M) ≤ J30 M := by
      rintro _ ⟨h, hh, rfl⟩
      obtain ⟨hSyz, -, -, hCube⟩ := delta_props M h
      exact (mem_J30 M).mpr ⟨mem_cube.mp (hCube hh), by rwa [← syzMap_apply]⟩
    have hImageDim := Submodule.finrank_mono hImage
    have hKer := famV0_finrank_ker_le M
    have hRank := LinearMap.finrank_range_add_finrank_ker
      ((Fam.delta M).domRestrict (cube (f0N M)))
    rw [LinearMap.range_domRestrict, j30_finrank_cube] at hRank
    simp only [hStar, ρ, n, s]
    omega

/-- S-09 corollary. The length excess bounds `g + 2d`. -/
theorem g_add_two_d_le_x (hs : Scaled M) : g M + 2 * d M ≤ x M := by
  have hx := (slope_dimension_identities M hs).1
  obtain ⟨hv, -, -, he, hhStar⟩ := koszul_defects_nonneg M hs
  omega

#print axioms syzygy_dimension
#print axioms slope_dimension_identities
#print axioms koszul_defects_nonneg
#print axioms g_add_two_d_le_x

end YangBounds.Slope
