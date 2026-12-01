module

public import YangBounds.R328D
public import YangBounds.Fam3K1
public import YangBounds.Fam3J30

@[expose] public section

/-! # The common error space for scaled algorithms -/

noncomputable section

namespace YangBounds.Slope

open S4BedingterAusschluss K327 Fam Fam3 R328 Module
open S8 (f0N)

universe u

variable {F : Type u} [Field F] {m r : ℕ} (M : BilinearAlgorithm F 3 2 m r)

local notation "V" => (Fin r → F)
local notation "Q" => (V ⧸ Kpp M)
local notation "S" => subP1 M (Jspace M)

/-- The two coordinate vectors of `F²`. -/
def direction : Fin 2 → Fin 2 → F := ![![1, 0], ![0, 1]]

/-- The first component of `Fl` in either coordinate direction. -/
def errorMap (i : Fin 2) : f0N M →ₗ[F] V :=
  (LinearMap.fst F V V).comp (Fl M (direction i))

/-- The error map in the first coordinate direction. -/
def u₁ : f0N M →ₗ[F] V := errorMap M 0

/-- The error map in the second coordinate direction. -/
def u₂ : f0N M →ₗ[F] V := errorMap M 1

/-- The smallest subspace containing both error images. -/
def E : Submodule F V := LinearMap.range (u₁ M) ⊔ LinearMap.range (u₂ M)

/-- The projection modulo `Kpp M`. -/
def P : V →ₗ[F] Q := (Kpp M).mkQ

/-- Coordinatewise multiplication followed by projection modulo `Kpp M`. -/
def projectedMul (f : V) : V →ₗ[F] Q := (P M).comp (LinearMap.mulLeft F f)

/-- Multiplication by `b₀` on `Kprime M`, followed by projection. -/
def B : Kprime M →ₗ[F] Q := (projectedMul M (bVec M 0)).domRestrict (Kprime M)

/-- The image of `U` under multiplication by `f` followed by projection. -/
def image (f : V) (U : Submodule F V) : Submodule F Q := U.map (projectedMul M f)

/-- The restriction of the Brent correction `kappa` to `f0N M`. -/
def errorKappa (h : f0N M) : V := piN M h - bVec M 0 * (h : V)

/-- The dimension of `Kprime M` in excess of `S`. -/
def g : ℤ := (finrank F (Kprime M) : ℤ) - finrank F S

/-- The dimension of `Kpp M` in excess of `Kprime M` and the theta image. -/
def d : ℤ := (finrank F (Kpp M) : ℤ) - finrank F (Kprime M) - finrank F (J30 M)

private theorem P_eq_zero {x : V} : P M x = 0 ↔ x ∈ Kpp M :=
  Submodule.Quotient.mk_eq_zero _

/-- S-10. The projected `b₀` map is onto, and its kernel measures the excess over `3m`. -/
theorem projected_b_surjective (hs : Scaled M) :
    Function.Surjective (B M) ∧
      (finrank F (LinearMap.ker (B M)) : ℤ) = (finrank F (Kpp M) : ℤ) - 3 * m := by
  have hsurj : Function.Surjective (B M) := by
    intro q
    obtain ⟨v, rfl⟩ := (Kpp M).mkQ_surjective q
    have hv : v ∈ Kpp M ⊔ (Kprime M).map (LinearMap.mulLeft F (bVec M 0)) := by
      rw [(decomp_gen M hs).1]
      exact Submodule.mem_top
    obtain ⟨y, hy, _, ⟨x, hx, rfl⟩, rfl⟩ := Submodule.mem_sup.mp hv
    refine ⟨⟨x, hx⟩, ?_⟩
    change P M (bVec M 0 * x) = P M (y + bVec M 0 * x)
    rw [map_add, (P_eq_zero M).2 hy, zero_add]
  refine ⟨hsurj, ?_⟩
  have hB := LinearMap.finrank_range_add_finrank_ker (B M)
  rw [LinearMap.range_eq_top.mpr hsurj, finrank_top] at hB
  have hQ := (Kpp M).finrank_quotient_add_finrank
  rw [Module.finrank_fin_fun] at hQ
  have hK := decomp_finrank_Kprime M
  omega

private theorem piN_coordinates (h : f0N M) :
    ∃ y : Fin m → F, jv M y = (h : V) ∧ piN M h = piv M y := by
  obtain ⟨y, hy⟩ := (mem_Jspace M).mp (f0N_mul_mem_J M h.2).1
  refine ⟨y, hy, ?_⟩
  rw [piN_apply]
  exact piJ_eq M _ y hy

private theorem errorKappa_mem (hs : Scaled M) (h : f0N M) : errorKappa M h ∈ Kprime M := by
  obtain ⟨y, hy, hpi⟩ := piN_coordinates M h
  rw [errorKappa, hpi, ← hy]
  obtain ⟨-, -, -, -, -, -, hKappa, -, -, -⟩ := brent_groups_gen M hs
  exact hKappa y

/-- S-12. After multiplication by `b₀` and projection, the error is `-P(cᵢ·κ(h))`. -/
theorem error_projection_identity (hs : Scaled M) (i : Fin 2) (h : f0N M) :
    errorMap M i h ∈ Kprime M ∧
      P M (bVec M 0 * errorMap M i h) = -P M (cVec M i.succ * errorKappa M h) := by
  obtain ⟨hD, hG⟩ := d2 M hs (direction i) h
  have hcomponents : (Fl M (direction i) h).1 ∈ Kprime M ∧
      (Fl M (direction i) h).2 ∈ Kprime M := (Submodule.mem_inf.mp hD).1
  have hc : cLam M (direction i) = cVec M i.succ := by
    fin_cases i <;> simp [direction, cLam]
  obtain ⟨y, _, hpi⟩ := piN_coordinates M h
  obtain ⟨-, -, -, -, -, -, -, hbpi, -, -⟩ := brent_groups_gen M hs
  have hcpi : cVec M i.succ * piN M h ∈ Kpp M := by
    rw [hpi, cVec, sub_mul, mul_assoc]
    exact (Kpp M).sub_mem (decomp_Kprime_le_Kpp M (hbpi i.succ y))
      (decomp_mul_mem_Kpp M hs i.succ (hbpi 0 y))
  have hproj := congrArg (P M) hG
  rw [Gmap_apply, hc, map_sub,
    (P_eq_zero M).2 (decomp_Kprime_le_Kpp M hcomponents.2), sub_zero] at hproj
  change P M (bVec M 0 * errorMap M i h) = _ at hproj
  refine ⟨hcomponents.1, hproj.trans ?_⟩
  have hrewrite : cVec M i.succ * (piN M h + bVec M 0 * (h : V)) =
      (cVec M i.succ * piN M h + cVec M i.succ * piN M h) -
        cVec M i.succ * errorKappa M h := by
    unfold errorKappa
    ring
  rw [hrewrite, map_sub, map_add, (P_eq_zero M).2 hcpi, add_zero, zero_sub]

private theorem syzygy_span_le (hs : Scaled M) : S ≤ Kprime M := by
  exact sup_le (sup_le (decomp_J_le_Kprime M hs) (S8.hyp_map_mul_le_Kprime M 1))
    (S8.hyp_map_mul_le_Kprime M 2)

/-- S-11. The two projected `c` images have a common bound of `2d + 2g`. -/
theorem projected_c_span_bound (hs : Scaled M) :
    (finrank F ↥(image M (cVec M 1) (Kprime M) ⊔ image M (cVec M 2) (Kprime M)) : ℤ) ≤
      2 * d M + 2 * g M := by
  obtain ⟨-, -, -, hInj, -, -, hOmega⟩ := decomp_gen M hs
  obtain ⟨hTheta, hDisjoint, -, -⟩ := k1 M hs
  have hcJ (i : Fin 3) {x : V} (hx : x ∈ Jspace M) : cVec M i * x ∈ Kpp M := by
    have h := hOmega 0 i x hx
    rw [decomp_aVec_zero M hs, one_mul] at h
    exact h
  -- On K′ + Θ(J³₀), multiplication by any a_j lands in K″.
  let T := Kprime M ⊔ (J30 M).map (Theta M)
  have hT : T ≤ Kpp M := by
    refine sup_le (decomp_Kprime_le_Kpp M) ?_
    rintro _ ⟨j, hj, rfl⟩
    simpa only [decomp_aVec_zero M hs, one_mul] using hTheta j hj 0
  have hTdim : finrank F T = finrank F (Kprime M) + finrank F (J30 M) := by
    have hThetaInj : Function.Injective ((Theta M).domRestrict (J30 M)) :=
      fun x y h => Subtype.ext (hInj x.2 y.2 h)
    have hDim := LinearMap.finrank_range_of_inj hThetaInj
    rw [LinearMap.range_domRestrict] at hDim
    have h := Submodule.finrank_sup_add_finrank_inf_eq (Kprime M) ((J30 M).map (Theta M))
    rw [hDisjoint.eq_bot, finrank_bot, hDim, add_zero] at h
    exact h
  have hAdim (j : Fin 3) : (finrank F (image M (aVec M j) (Kpp M)) : ℤ) ≤ d M := by
    have hTker : T ≤ LinearMap.ker (projectedMul M (aVec M j)) := by
      refine sup_le ?_ ?_
      · intro x hx
        exact (P_eq_zero M).2 (decomp_mul_mem_Kpp M hs j hx)
      · rintro _ ⟨x, hx, rfl⟩
        exact (P_eq_zero M).2 (hTheta x hx j)
    have hker := Submodule.finrank_mono (le_inf hT hTker)
    have hRank := YangN3Teil3.finrank_map_add_finrank_inf_ker (projectedMul M (aVec M j)) (Kpp M)
    change finrank F (image M (aVec M j) (Kpp M)) + _ = _ at hRank
    unfold d
    omega
  -- Intersect an ambient complement with K′ to get a complement of S inside K′.
  obtain ⟨G₀, hG₀⟩ := (subP1 M (Jspace M)).exists_isCompl
  let G := G₀ ⊓ Kprime M
  have hSG : S ⊔ G = Kprime M := by
    change S ⊔ G₀ ⊓ Kprime M = Kprime M
    rw [← sup_inf_assoc_of_le _ (syzygy_span_le M hs), hG₀.sup_eq_top, top_inf_eq]
  have hGdim : (finrank F G : ℤ) = g M := by
    have hDisj : Disjoint S G := hG₀.disjoint.mono_right inf_le_left
    have h := Submodule.finrank_sup_add_finrank_inf_eq (subP1 M (Jspace M)) G
    rw [hSG, hDisj.eq_bot, finrank_bot, add_zero] at h
    unfold g
    omega
  -- The images of S for both directions lie in the same sum of two a-images.
  let A₁ := image M (aVec M 1) (Kpp M)
  let A₂ := image M (aVec M 2) (Kpp M)
  have hComm (i j : Fin 3) {x : V} (hx : x ∈ Jspace M) :
      projectedMul M (cVec M i) (aVec M j * x) ∈ image M (aVec M j) (Kpp M) := by
    refine ⟨cVec M i * x, hcJ i hx, ?_⟩
    change P M (aVec M j * (cVec M i * x)) = P M (cVec M i * (aVec M j * x))
    rw [mul_left_comm]
  have hSimage (i : Fin 3) : image M (cVec M i) S ≤ A₁ ⊔ A₂ := by
    rintro _ ⟨x, hx, rfl⟩
    unfold subP1 at hx
    obtain ⟨x01, hx01, _, ⟨x₂, hx₂, rfl⟩, rfl⟩ := Submodule.mem_sup.mp hx
    obtain ⟨x₀, hx₀, _, ⟨x₁, hx₁, rfl⟩, rfl⟩ := Submodule.mem_sup.mp hx01
    have hzero : projectedMul M (cVec M i) x₀ = 0 := (P_eq_zero M).2 (hcJ i hx₀)
    change projectedMul M (cVec M i) (x₀ + aVec M 1 * x₁ + aVec M 2 * x₂) ∈ A₁ ⊔ A₂
    rw [map_add, map_add, hzero, zero_add]
    exact Submodule.add_mem_sup (hComm i 1 hx₁) (hComm i 2 hx₂)
  let C₁ := image M (cVec M 1) G
  let C₂ := image M (cVec M 2) G
  have hImage (i : Fin 3) : image M (cVec M i) (Kprime M) ≤
      (A₁ ⊔ A₂) ⊔ image M (cVec M i) G := by
    rw [← hSG, image, Submodule.map_sup]
    exact sup_le_sup (hSimage i) le_rfl
  have hTotal : image M (cVec M 1) (Kprime M) ⊔ image M (cVec M 2) (Kprime M) ≤
      (A₁ ⊔ A₂) ⊔ (C₁ ⊔ C₂) :=
    sup_le ((hImage 1).trans (sup_le_sup le_rfl le_sup_left))
      ((hImage 2).trans (sup_le_sup le_rfl le_sup_right))
  have hTotaldim := Submodule.finrank_mono hTotal
  have hSum := Submodule.finrank_add_le_finrank_add_finrank (A₁ ⊔ A₂) (C₁ ⊔ C₂)
  have hAsum := Submodule.finrank_add_le_finrank_add_finrank A₁ A₂
  have hCsum := Submodule.finrank_add_le_finrank_add_finrank C₁ C₂
  have hA₁ : (finrank F A₁ : ℤ) ≤ d M := hAdim 1
  have hA₂ : (finrank F A₂ : ℤ) ≤ d M := hAdim 2
  have hC₁ : finrank F C₁ ≤ finrank F G := Submodule.finrank_map_le _ _
  have hC₂ : finrank F C₂ ≤ finrank F G := Submodule.finrank_map_le _ _
  omega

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

/-- S-13. The common error space has dimension at most `3(g + d)`. -/
theorem error_space_dimension (hs : Scaled M) : (finrank F (E M) : ℤ) ≤ 3 * (g M + d M) := by
  let C := image M (cVec M 1) (Kprime M) ⊔ image M (cVec M 2) (Kprime M)
  have hE : E M ≤ Kprime M := by
    apply sup_le
    · rintro _ ⟨h, rfl⟩
      exact (error_projection_identity M hs 0 h).1
    · rintro _ ⟨h, rfl⟩
      exact (error_projection_identity M hs 1 h).1
  have hImage (i : Fin 2) (h : f0N M) :
      projectedMul M (bVec M 0) (errorMap M i h) ∈ image M (cVec M i.succ) (Kprime M) := by
    change P M (bVec M 0 * errorMap M i h) ∈ _
    rw [(error_projection_identity M hs i h).2]
    exact (image M (cVec M i.succ) (Kprime M)).neg_mem ⟨_, errorKappa_mem M hs h, rfl⟩
  have hAmbientImage : (E M).map (projectedMul M (bVec M 0)) ≤ C := by
    rw [E, Submodule.map_sup]
    apply sup_le
    · rintro _ ⟨_, ⟨h, rfl⟩, rfl⟩
      exact Submodule.mem_sup_left (hImage 0 h)
    · rintro _ ⟨_, ⟨h, rfl⟩, rfl⟩
      exact Submodule.mem_sup_right (hImage 1 h)
  let U := (E M).comap (Kprime M).subtype
  have hU : U.map (Kprime M).subtype = E M := by
    apply Submodule.map_comap_eq_of_le
    rwa [Submodule.range_subtype]
  have hUdim : finrank F U = finrank F (E M) := by
    rw [← hU, Submodule.finrank_map_subtype_eq]
  have hMap : U.map (B M) ≤ C := by
    change U.map ((projectedMul M (bVec M 0)).comp (Kprime M).subtype) ≤ C
    rw [Submodule.map_comp, hU]
    exact hAmbientImage
  have hMapdim := Submodule.finrank_mono hMap
  have hKer := Submodule.finrank_mono (inf_le_right : U ⊓ LinearMap.ker (B M) ≤ _)
  have hRank := YangN3Teil3.finrank_map_add_finrank_inf_ker (B M) U
  have hCdim : (finrank F C : ℤ) ≤ 2 * d M + 2 * g M := projected_c_span_bound M hs
  have hB := (projected_b_surjective M hs).2
  have hSyzygy := (syzygy_dimension M hs).2
  have hBudget : (finrank F (Kpp M) : ℤ) - 3 * m = g M + d M := by
    unfold g d
    omega
  rw [hUdim] at hRank
  rw [hBudget] at hB
  omega

#print axioms projected_b_surjective
#print axioms error_projection_identity
#print axioms projected_c_span_bound
#print axioms syzygy_dimension
#print axioms error_space_dimension

end YangBounds.Slope
