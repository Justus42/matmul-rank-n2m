module

public import YangBounds.SlopeBrentFixed
public import YangBounds.SlopeMovingRelations1

@[expose] public section

/-! # Brent error spaces in the moving frame -/

noncomputable section

namespace YangBounds.Slope.Brent

open S4BedingterAusschluss K327 Fam Fam3 Module
open R328 (Dsp Gmap cLam lVec)
open scoped BigOperators

universe u

/-- The rank of the first directional error on the enlarged domain. -/
def epsilon {K : Type u} [Field K] {m r : ℕ}
    (N : BilinearAlgorithm K 3 2 m r) (l : Fin 2 → K) : ℕ :=
  finrank K (LinearMap.range (directionalU N l))

/-- Embed a direction as constants for the parameter derivation. -/
def liftDirection {k : Type u} [Field k] (l : Fin 2 → k) : Fin 2 → RatFunc k :=
  fun i => algebraMap k (RatFunc k) (l i)

variable {k : Type u} [Field k] {m r : ℕ}
variable {alg : BilinearAlgorithm k 3 2 m r} {M : BilinearAlgorithm (RatFunc k) 3 2 m r}

local notation "F" => RatFunc k
local notation "V" => (Fin r → F)
local notation "Tuple" => (Fin 3 → Fin m → F)
local notation "J" => S4BedingterAusschluss.Jspace
local notation "S" => subP1 M (J M)

-- The value and first partial derivative of Σᵢ Aᵢ(X) q_X ξᵢ at z.
private def unscaledValue (alg : BilinearAlgorithm k 3 2 m r) (ξ : Tuple) : V :=
  ∑ i, shearedA alg i * Q alg (ξ i)

private def unscaledFirst (alg : BilinearAlgorithm k 3 2 m r) (ξ : Tuple) : V :=
  ∑ i, (Bcoeff alg i * Q alg (ξ i) - shearedA alg i * pLinear alg (ξ i))

private theorem fixed_beta_derivative (D : Derivation k F F) (f : Fin m → V)
    (hf : ∀ j t, D (f j t) = 0) (H : Fin m → F) (t : Fin r) :
    D (Fintype.linearCombination F f H t) = Fintype.linearCombination F f (dot D H) t := by
  simp only [Fintype.linearCombination_apply, Finset.sum_apply, Pi.smul_apply, smul_eq_mul,
    map_sum, Derivation.leibniz, hf, mul_zero, add_zero, dot, mul_comm]

private theorem p_derivative (D : Derivation k F F) (H : Fin m → F) (t : Fin r) :
    D (pLinear alg H t) = pLinear alg (dot D H) t :=
  fixed_beta_derivative D (pCoeff alg) (fun _ _ => D.map_algebraMap _) H t

private theorem Q_derivative (D : Derivation k F F) (hz : D (z k) = 1)
    (H : Fin m → F) (t : Fin r) :
    D (Q alg H t) = Q alg (dot D H) t - pLinear alg H t := by
  simp only [Q, LinearMap.sub_apply, LinearMap.smul_apply, Pi.sub_apply, Pi.smul_apply,
    smul_eq_mul, map_sub, Derivation.leibniz, hz, mul_one, p_derivative D,
    fixed_beta_derivative D (qCoeff alg) (fun _ _ => D.map_algebraMap _)]
  ring

private theorem alpha_parameter_derivative (D : Derivation k F F) (hz : D (z k) = 1)
    (i : Fin 3) (t : Fin r) : D (shearedA alg i t) = Bcoeff alg i t := by
  simp only [shearedA, Acoeff, Bcoeff, map_add, Derivation.leibniz, D.map_algebraMap, hz,
    smul_eq_mul, mul_zero, mul_one, zero_add]

private theorem total_value (D : Derivation k F F) (hz : D (z k) = 1) (ξ : Tuple) (t : Fin r) :
    D (unscaledValue alg ξ t) =
      unscaledFirst alg ξ t + unscaledValue alg (fun i => dot D (ξ i)) t := by
  simp only [unscaledValue, unscaledFirst, Finset.sum_apply, Pi.mul_apply, Pi.sub_apply, map_sum,
    Derivation.leibniz, smul_eq_mul, alpha_parameter_derivative D hz, Q_derivative D hz,
    ← Finset.sum_add_distrib]
  apply Finset.sum_congr rfl
  intro i _
  ring

private theorem total_first (D : Derivation k F F) (hz : D (z k) = 1) (ξ : Tuple) (t : Fin r) :
    D (unscaledFirst alg ξ t) =
      -(2 : F) * (∑ i, Bcoeff alg i t * pLinear alg (ξ i) t) +
        unscaledFirst alg (fun i => dot D (ξ i)) t := by
  rw [Finset.mul_sum]
  simp only [unscaledFirst, Finset.sum_apply, Pi.mul_apply, Pi.sub_apply, map_sum, map_sub,
    Derivation.leibniz, smul_eq_mul, alpha_parameter_derivative D hz, Q_derivative D hz,
    p_derivative D, Bcoeff, D.map_algebraMap, mul_zero, add_zero, ← Finset.sum_add_distrib]
  apply Finset.sum_congr rfl
  intro i _
  ring

private theorem a_scaled (hm : Moves alg M) (i : Fin 3) (t : Fin r) :
    shearedA alg 0 t * aVec M i t = shearedA alg i t := by
  rw [hm.a_eq, mul_comm, div_mul_cancel₀ _ (hm.a0_ne_zero t)]

private theorem b_scaled (hm : Moves alg M) (i : Fin 3) (t : Fin r) :
    shearedA alg 0 t * bVec M i t = Bcoeff alg i t := by
  rw [hm.b_eq, mul_comm, div_mul_cancel₀ _ (hm.a0_ne_zero t)]

private theorem sum_normalized (hm : Moves alg M) (ξ : Tuple) :
    unscaledValue alg ξ = shearedA alg 0 * (∑ i, aVec M i * Q alg (ξ i)) := by
  funext t
  simp only [unscaledValue, Finset.sum_apply, Pi.mul_apply, Finset.mul_sum, ← mul_assoc, a_scaled hm]

private theorem sum_zero_iff (hm : Moves alg M) (ξ : Tuple) :
    unscaledValue alg ξ = 0 ↔ (∑ i, aVec M i * Q alg (ξ i)) = 0 := by
  rw [sum_normalized hm]
  refine ⟨?_, fun h => by rw [h, mul_zero]⟩
  intro h
  funext t
  exact (mul_eq_zero.mp (congrFun h t)).resolve_left (hm.a0_ne_zero t)

private theorem sum_syzygy (hs : Scaled M) (j : Fin 3 → V) :
    (∑ i, aVec M i * j i) = syzMap M j := by
  rw [Fin.sum_univ_three, syzMap_apply, decomp_aVec_zero M hs, one_mul]

private theorem pi_coordinates (hm : Moves alg M) (j : J30 M) (ξ : Tuple)
    (hξ : ∀ i, Q alg (ξ i) = (j : Fin 3 → V) i) (i : Fin 3) :
    piSyzygy M i j = pLinear alg (ξ i) := by
  have he : (⟨(j : Fin 3 → V) i, ((mem_J30 M).mp j.2).1 i⟩ : J M) =
      ⟨Q alg (ξ i), hm.Q_mem (ξ i)⟩ := Subtype.ext (hξ i).symm
  change piJ M ⟨(j : Fin 3 → V) i, _⟩ = _
  rw [he]
  exact (moving_frame_coordinates hm).2.2.2.1 (ξ i)

private theorem first_normalized (hm : Moves alg M) (j : J30 M) (ξ : Tuple)
    (hξ : ∀ i, Q alg (ξ i) = (j : Fin 3 → V) i) :
    unscaledFirst alg ξ = -shearedA alg 0 * brentU M j := by
  rw [brentU_apply, Theta_apply, ← Finset.sum_sub_distrib]
  funext t
  simp only [Pi.mul_apply, Pi.neg_apply, Finset.mul_sum, Finset.sum_apply, Pi.sub_apply,
    unscaledFirst, pi_coordinates hm j ξ hξ, hξ]
  apply Finset.sum_congr rfl
  intro i _
  rw [← a_scaled hm i t, ← b_scaled hm i t]
  ring

private theorem second_normalized (hm : Moves alg M) (j : J30 M) (ξ : Tuple)
    (hξ : ∀ i, Q alg (ξ i) = (j : Fin 3 → V) i) (t : Fin r) :
    (∑ i, Bcoeff alg i t * pLinear alg (ξ i) t) = shearedA alg 0 t * brentQ M j t := by
  simp only [brentQ_apply, Finset.sum_apply, Pi.mul_apply, pi_coordinates hm j ξ hξ,
    Finset.mul_sum, ← mul_assoc, b_scaled hm]

private theorem syzygy_coordinates (hm : Moves alg M) (j : J30 M) :
    ∃ ξ : Tuple, ∀ i, Q alg (ξ i) = (j : Fin 3 → V) i := by
  have hrange := (moving_frame_coordinates hm).2.2.1
  have hex (i : Fin 3) : ∃ ξi, Q alg ξi = (j : Fin 3 → V) i :=
    LinearMap.mem_range.mp (hrange.symm ▸ ((mem_J30 M).mp j.2).1 i)
  choose ξ hξ using hex
  exact ⟨ξ, hξ⟩

private theorem moving_scaled (hm : Moves alg M) : Scaled M := by
  intro t
  change aVec M 0 t = 1
  rw [hm.a_eq, div_self (hm.a0_ne_zero t)]

private theorem differentiated_sum (hm : Moves alg M) (D : Derivation k F F) (hz : D (z k) = 1)
    (j : J30 M) (ξ : Tuple) (hξ : ∀ i, Q alg (ξ i) = (j : Fin 3 → V) i) :
    (∑ i, aVec M i * Q alg (dot D (ξ i))) = brentU M j := by
  have hzero : unscaledValue alg ξ = 0 := (sum_zero_iff hm ξ).2 (by
    simp only [hξ, sum_syzygy (moving_scaled hm), syzMap_apply, ((mem_J30 M).mp j.2).2])
  funext t
  have h := total_value (alg := alg) D hz ξ t
  rw [hzero, Pi.zero_apply, map_zero, first_normalized hm j ξ hξ, sum_normalized hm] at h
  have hcancel : shearedA alg 0 t * ((∑ i, aVec M i * Q alg (dot D (ξ i))) t -
      brentU M j t) = 0 := by
    simp only [Pi.mul_apply, Pi.neg_apply] at h
    linear_combination -h
  exact sub_eq_zero.mp ((mul_eq_zero.mp hcancel).resolve_left (hm.a0_ne_zero t))

/-- T-14, L2. The first Brent error lies in the sum space in the moving frame. -/
theorem moving_brent_range (hm : Moves alg M) :
    LinearMap.range (brentU M) ≤ subP1 M (S4BedingterAusschluss.Jspace M) := by
  obtain ⟨D, hz⟩ := exists_parameter_derivation k
  rintro _ ⟨j, rfl⟩
  obtain ⟨ξ, hξ⟩ := syzygy_coordinates hm j
  rw [← differentiated_sum hm D hz j ξ hξ, Fin.sum_univ_three,
    decomp_aVec_zero M (moving_scaled hm), one_mul]
  exact Submodule.add_mem_sup
    (Submodule.add_mem_sup (hm.Q_mem _) ⟨_, hm.Q_mem _, rfl⟩) ⟨_, hm.Q_mem _, rfl⟩

private theorem projected_error_budget (hs : Scaled M) (E : Submodule F V) (hE : E ≤ S)
    (C : Submodule F (V ⧸ Kpp M)) (hC : E.map (projectedMul M (bVec M 0)) ≤ C) :
    (finrank F E : ℤ) ≤ finrank F C + d M := by
  have hS := (syzygy_dimension M hs).1
  have hK : E ⊓ LinearMap.ker (projectedMul M (bVec M 0)) ≤ S ⊓ L0 M := by
    intro w hw
    have hu : w ∈ S := hE hw.1
    have hzero : P M (bVec M 0 * w) = 0 := hw.2
    exact ⟨hu, hS hu, (Submodule.Quotient.mk_eq_zero (Kpp M)).1 hzero⟩
  have hKer := Submodule.finrank_mono hK
  have hImage := Submodule.finrank_mono hC
  have hRank := YangN3Teil3.finrank_map_add_finrank_inf_ker (projectedMul M (bVec M 0)) E
  have hL1 : (finrank F ↥(S ⊓ L0 M) : ℤ) = d M := finrank_S_inf_L0 M hs
  omega

private theorem projected_brent_mem (hs : Scaled M) (j : J30 M) :
    projectedMul M (bVec M 0) (brentU M j) ∈
      image M (cVec M 1) (Kprime M) ⊔ image M (cVec M 2) (Kprime M) := by
  have hj := ((mem_J30 M).mp j.2).1
  choose ξ hξ using fun i => (mem_Jspace M).mp (hj i)
  have hπ (i : Fin 3) : piSyzygy M i j = piv M (ξ i) := piJ_eq M _ _ (hξ i)
  obtain ⟨-, -, -, -, -, -, hκ, hbp, -, -⟩ := brent_groups_gen M hs
  let κ (i : Fin 3) := piSyzygy M i j - bVec M 0 * (j : Fin 3 → V) i
  have hk (i : Fin 3) : κ i ∈ Kprime M := by
    dsimp only [κ]
    rw [hπ, ← hξ]
    exact hκ _
  have hcπ (i : Fin 3) : cVec M i * piSyzygy M i j ∈ Kpp M := by
    rw [hπ, cVec, sub_mul, mul_assoc]
    exact (Kpp M).sub_mem (decomp_Kprime_le_Kpp M (hbp i _))
      (decomp_mul_mem_Kpp M hs i (hbp 0 _))
  have hP (w : V) (hw : w ∈ Kpp M) : P M w = 0 :=
    (Submodule.Quotient.mk_eq_zero (Kpp M)).2 hw
  have hpart (i : Fin 3) :
      P M (cVec M i * (piSyzygy M i j + bVec M 0 * (j : Fin 3 → V) i)) =
        -P M (cVec M i * κ i) := by
    dsimp only [κ]
    rw [mul_add, mul_sub, map_add, map_sub, hP _ (hcπ i), zero_add, zero_sub, neg_neg]
  have hw : brentQ M j ∈ Kprime M := (Submodule.mem_inf.mp (brent_pair_mem M hs j)).1.2
  have hf := congrArg (P M) (brent_G_formula M hs j)
  rw [R328.Gmap_apply, map_sub, hP _ (decomp_Kprime_le_Kpp M hw), sub_zero,
    map_neg, map_sum] at hf
  simp only [hpart, Finset.sum_neg_distrib, neg_neg, Fin.sum_univ_three] at hf
  have hc₀ : cVec M 0 = 0 := by
    rw [cVec, decomp_aVec_zero M hs, one_mul, sub_self]
  rw [hc₀, zero_mul, map_zero, zero_add] at hf
  change P M (bVec M 0 * brentU M j) ∈ _
  rw [hf]
  exact Submodule.add_mem_sup ⟨κ 1, hk 1, rfl⟩ ⟨κ 2, hk 2, rfl⟩

/-- T-15, L3a. Bounds for the full first error and its restriction to Ω. -/
theorem moving_brent_bound (hm : Moves alg M) (hs : Scaled M) :
    (finrank (RatFunc k) (LinearMap.range (brentU M)) : ℤ) ≤ 2 * g M + 3 * d M ∧
    (finrank (RatFunc k) (LinearMap.range ((onSet (Om M)).comp (brentU M))) : ℤ) ≤
      2 * g M + 3 * d M := by
  let C := image M (cVec M 1) (Kprime M) ⊔ image M (cVec M 2) (Kprime M)
  have hC : (LinearMap.range (brentU M)).map (projectedMul M (bVec M 0)) ≤ C := by
    rintro _ ⟨_, ⟨j, rfl⟩, rfl⟩
    exact projected_brent_mem hs j
  have h := projected_error_budget hs _ (moving_brent_range hm) C hC
  have hCdim : (finrank F C : ℤ) ≤ 2 * d M + 2 * g M := projected_c_span_bound M hs
  have hΩ : finrank F (LinearMap.range ((onSet (Om M)).comp (brentU M))) ≤
      finrank F (LinearMap.range (brentU M)) := by
    rw [LinearMap.range_comp]
    exact Submodule.finrank_map_le _ _
  omega

private theorem directional_first_factor (hs : Scaled M) (l : Fin 2 → F) (h : HLambda M l) :
    directionalU M l h = -brentU M (directionSyzygy M l h) :=
  congrArg Prod.fst (directional_factor M hs l h)

private theorem directional_second_factor (hs : Scaled M) (l : Fin 2 → F) (h : HLambda M l) :
    directionalW M l h = -brentQ M (directionSyzygy M l h) :=
  congrArg Prod.snd (directional_factor M hs l h)

/-- T-16, L3b. The first directional error costs at most g + 2d. -/
theorem moving_direction_bound (hm : Moves alg M) (hs : Scaled M)
    (l : Fin 2 → RatFunc k) :
    (epsilon M l : ℤ) ≤ g M + 2 * d M := by
  let E := LinearMap.range (directionalU M l)
  have hS : E ≤ S := by
    rintro _ ⟨h, rfl⟩
    rw [directional_first_factor hs]
    exact (S).neg_mem (moving_brent_range hm (LinearMap.mem_range_self _ _))
  let C := image M (cLam M l) (Kprime M)
  have hC : E.map (projectedMul M (bVec M 0)) ≤ C := by
    rintro _ ⟨_, ⟨h, rfl⟩, rfl⟩
    obtain ⟨hκ, hP⟩ := directional_projected M hs l h
    change P M (bVec M 0 * directionalU M l h) ∈ C
    rw [hP]
    exact C.neg_mem ⟨_, hκ, rfl⟩
  have h := projected_error_budget hs E hS C hC
  have hc : (finrank F C : ℤ) ≤ g M + d M := projected_direction_bound M hs l
  change (finrank F E : ℤ) ≤ _
  omega

private theorem differentiated_second (hm : Moves alg M)
    (D : Derivation k F F) (hz : D (z k) = 1) (j : J30 M) (ξ : Tuple)
    (hξ : ∀ i, Q alg (ξ i) = (j : Fin 3 → V) i) (hu : brentU M j = 0) :
    ∃ j' : J30 M, (∀ i, (j' : Fin 3 → V) i = Q alg (dot D (ξ i))) ∧
      (2 : F) • brentQ M j = -brentU M j' := by
  let ξ' : Tuple := fun i => dot D (ξ i)
  have hsum : (∑ i, aVec M i * Q alg (ξ' i)) = 0 :=
    (differentiated_sum hm D hz j ξ hξ).trans hu
  let j' : J30 M := ⟨fun i => Q alg (ξ' i),
    (mem_J30 M).2 ⟨fun i => hm.Q_mem (ξ' i), by
      rwa [sum_syzygy (moving_scaled hm), syzMap_apply] at hsum⟩⟩
  have hzero : unscaledFirst alg ξ = 0 := by
    rw [first_normalized hm j ξ hξ, hu, mul_zero]
  refine ⟨j', fun _ => rfl, ?_⟩
  funext t
  have h := total_first (alg := alg) D hz ξ t
  change _ = _ + unscaledFirst alg ξ' t at h
  rw [hzero, Pi.zero_apply, map_zero, second_normalized hm j ξ hξ t,
    first_normalized hm j' ξ' (fun _ => rfl)] at h
  simp only [Pi.mul_apply, Pi.neg_apply] at h
  have hcancel : shearedA alg 0 t * ((2 : F) * brentQ M j t + brentU M j' t) = 0 := by
    linear_combination h
  change (2 : F) * brentQ M j t = -brentU M j' t
  linear_combination (mul_eq_zero.mp hcancel).resolve_left (hm.a0_ne_zero t)

private theorem second_mem_U (hs : Scaled M) {u w : V} (h : (u, w) ∈ Dsp M)
    (hu : u = 0) : w ∈ R328.Usp M := by
  obtain ⟨hK, hY⟩ := Submodule.mem_inf.mp h
  refine ⟨hK.2, mem_KOn.mpr ?_⟩
  intro t ht
  have htY : t ∈ Yset M :=
    ((scaled_basics_gen M hs).2.2.2.1 t).elim satzG_mem_Yset.mpr
      (fun he => (ht (satzG_mem_Om.mpr he)).elim)
  have he : onSet (Yset M) (Gmap M (u, w)) = 0 := hY
  have ht' := congrFun he t
  simpa [onSet_apply, htY, R328.Gmap_apply, hu] using ht'

private theorem mem_of_two_smul_mem (hTwo : (2 : F) ≠ 0) (E : Submodule F V) {w : V}
    (hw : (2 : F) • w ∈ E) : w ∈ E := by
  simpa only [smul_smul, inv_mul_cancel₀ hTwo, one_smul] using E.smul_mem (2 : F)⁻¹ hw

/-- T-17, L4. The second Brent error on the kernel is in the first image and supported on Ω. -/
theorem moving_second_brent_range (hm : Moves alg M) (hs : Scaled M)
    (hTwo : (2 : RatFunc k) ≠ 0) :
    (LinearMap.ker (brentU M)).map (brentQ M) ≤
      LinearMap.range (brentU M) ⊓ R328.Usp M := by
  obtain ⟨D, hz⟩ := exists_parameter_derivation k
  rintro _ ⟨j, hu, rfl⟩
  obtain ⟨ξ, hξ⟩ := syzygy_coordinates hm j
  obtain ⟨j', -, hrel⟩ := differentiated_second hm D hz j ξ hξ hu
  refine ⟨mem_of_two_smul_mem hTwo _ ?_, second_mem_U hs (brent_pair_mem M hs j) hu⟩
  rw [hrel]
  exact (LinearMap.range (brentU M)).neg_mem (LinearMap.mem_range_self _ j')

private theorem dot_neg (D : Derivation k F F) (η : Fin m → F) :
    dot D (-η) = -dot D η := by
  funext t
  exact map_neg D (η t)

private theorem dot_constant_smul (D : Derivation k F F) (l : Fin 2 → k) (i : Fin 2)
    (ξ : Fin m → F) : dot D (liftDirection l i • ξ) = liftDirection l i • dot D ξ := by
  funext t
  simp only [dot, liftDirection, Pi.smul_apply, smul_eq_mul, Derivation.leibniz,
    D.map_algebraMap, mul_zero, add_zero]

/-- T-18, L4. For a constant direction, the second error on the kernel remains directional. -/
theorem moving_second_direction_range (hm : Moves alg M) (hs : Scaled M)
    (hTwo : (2 : RatFunc k) ≠ 0) (l : Fin 2 → k) :
    (LinearMap.ker (directionalU M (liftDirection l))).map
        (directionalW M (liftDirection l)) ≤
      LinearMap.range (directionalU M (liftDirection l)) ⊓ R328.Usp M := by
  obtain ⟨D, hz⟩ := exists_parameter_derivation k
  let lF : Fin 2 → F := liftDirection l
  have hcoords {v : V} (hv : v ∈ J M) : ∃ ξ, Q alg ξ = v :=
    LinearMap.mem_range.mp ((moving_frame_coordinates hm).2.2.1.symm ▸ hv)
  rintro _ ⟨h, hu, rfl⟩
  change directionalU M lF h = 0 at hu
  obtain ⟨ξ, hξ⟩ := hcoords h.2.1
  obtain ⟨η, hη⟩ := hcoords h.2.2
  change Q alg η = lVec M lF * (h : V) at hη
  let j := directionSyzygy M lF h
  have hj : brentU M j = 0 := by
    have hu' := directional_first_factor hs lF h
    rw [hu, eq_comm, neg_eq_zero] at hu'
    exact hu'
  let X : Tuple := ![-η, lF 0 • ξ, lF 1 • ξ]
  have hX (i : Fin 3) : Q alg (X i) = (j : Fin 3 → V) i := by
    fin_cases i
    · change Q alg (-η) = -(lVec M lF * (h : V))
      rw [map_neg, hη]
    · change Q alg (lF 0 • ξ) = lF 0 • (h : V)
      rw [map_smul, hξ]
    · change Q alg (lF 1 • ξ) = lF 1 • (h : V)
      rw [map_smul, hξ]
  obtain ⟨j', hj', hrel⟩ := differentiated_second hm D hz j X hX hj
  have hd₀ : (j' : Fin 3 → V) 0 = -Q alg (dot D η) := by
    rw [hj' 0]
    change Q alg (dot D (-η)) = _
    rw [dot_neg, map_neg]
  have hd₁ : (j' : Fin 3 → V) 1 = lF 0 • Q alg (dot D ξ) := by
    rw [hj' 1]
    change Q alg (dot D (liftDirection l 0 • ξ)) = _
    rw [dot_constant_smul, map_smul]
  have hd₂ : (j' : Fin 3 → V) 2 = lF 1 • Q alg (dot D ξ) := by
    rw [hj' 2]
    change Q alg (dot D (liftDirection l 1 • ξ)) = _
    rw [dot_constant_smul, map_smul]
  have hη' : Q alg (dot D η) = lVec M lF * Q alg (dot D ξ) := by
    have he := ((mem_J30 M).mp j'.2).2
    rw [hd₀, hd₁, hd₂] at he
    funext t
    have ht := congrFun he t
    simp only [lVec, Pi.mul_apply, Pi.neg_apply, Pi.add_apply, Pi.smul_apply, Pi.zero_apply, smul_eq_mul] at ht ⊢
    linear_combination -ht
  let h' : HLambda M lF := ⟨Q alg (dot D ξ), hm.Q_mem _, by
    change lVec M lF * Q alg (dot D ξ) ∈ J M
    rw [← hη']
    exact hm.Q_mem _⟩
  have hEq : j' = directionSyzygy M lF h' := by
    apply Subtype.ext
    funext i
    fin_cases i
    · exact hd₀.trans (congrArg Neg.neg hη')
    · exact hd₁
    · exact hd₂
  have htwo : (2 : F) • directionalW M lF h = -directionalU M lF h' := by
    rw [directional_second_factor hs, smul_neg, hrel, neg_neg, hEq,
      directional_first_factor hs, neg_neg]
  refine ⟨mem_of_two_smul_mem hTwo _ ?_, ?_⟩
  · rw [htwo]
    exact (LinearMap.range (directionalU M lF)).neg_mem (LinearMap.mem_range_self _ h')
  · exact second_mem_U hs (directional_d2 M hs lF h).1 hu

private theorem finrank_pair_eq {A : Type u} [AddCommGroup A] [Module F A]
    (f g : A →ₗ[F] V) :
    finrank F (LinearMap.range (f.prod g)) =
      finrank F (LinearMap.range f) + finrank F ((LinearMap.ker f).map g) := by
  let B := LinearMap.range (f.prod g)
  let first := LinearMap.fst F V V
  let second := LinearMap.snd F V V
  let N := B ⊓ LinearMap.ker first
  have hfirst : B.map first = LinearMap.range f := by
    change (LinearMap.range (f.prod g)).map first = _
    rw [← LinearMap.range_comp]
    rfl
  have hsecond : N.map second = (LinearMap.ker f).map g := by
    apply le_antisymm
    · rintro w ⟨p, hp, rfl⟩
      obtain ⟨h, rfl⟩ : p ∈ B := hp.1
      exact ⟨h, hp.2, rfl⟩
    · rintro _ ⟨h, hh, rfl⟩
      exact ⟨(f.prod g) h, ⟨LinearMap.mem_range_self _ _, hh⟩, rfl⟩
  have hinj : Function.Injective (second.domRestrict N) := by
    intro x y he
    have hx : (x : V × V).1 = 0 := x.2.2
    have hy : (y : V × V).1 = 0 := y.2.2
    exact Subtype.ext (Prod.ext (hx.trans hy.symm) he)
  have hdim : finrank F N = finrank F ((LinearMap.ker f).map g) := by
    rw [← hsecond, ← LinearMap.range_domRestrict]
    exact (LinearMap.finrank_range_of_inj hinj).symm
  have h := YangN3Teil3.finrank_map_add_finrank_inf_ker first B
  change _ + finrank F N = finrank F B at h
  rw [hfirst, hdim] at h
  exact h.symm

/-- The Brent pair Φ_D with the ambient product as codomain. -/
def brentPair {K : Type u} [Field K] {m r : ℕ} (N : BilinearAlgorithm K 3 2 m r) :
    J30 N →ₗ[K] (Fin r → K) × (Fin r → K) :=
  (brentU N).prod (brentQ N)

/-- The restriction to Ω of both components of the Brent pair. -/
def brentPairOnOmega (M : BilinearAlgorithm F 3 2 m r) : J30 M →ₗ[F] V × V :=
  ((onSet (Om M)).prodMap (onSet (Om M))).comp (brentPair M)

/-- The theta parametrization of the input space Z of the restricted block. -/
def thetaToZ (M : BilinearAlgorithm F 3 2 m r) (hs : Scaled M) : J30 M ≃ₗ[F] Z M :=
  (LinearEquiv.ofInjective ((Theta M).domRestrict (J30 M))
    (fun x y h => Subtype.ext ((decomp_gen M hs).2.2.2.1 x.2 y.2 h))).trans
      (LinearEquiv.ofEq _ _ (LinearMap.range_domRestrict _ _))

/-- The embedded Ω-output block on Z, with the sign from GEM-2. -/
def brentBlockOnZ (M : BilinearAlgorithm F 3 2 m r) (hs : Scaled M) : Z M →ₗ[F] V × V :=
  -((brentPairOnOmega M).comp (thetaToZ M hs).symm.toLinearMap)

/-- On Z the transported pair has the explicit block formula of §2.1. -/
theorem brent_block_on_Z_formula (hs : Scaled M) (v : Z M) :
    let j := (thetaToZ M hs).symm v
    brentBlockOnZ M hs v =
      (onSet (Om M) ((v : V) - ∑ i, aVec M i * piSyzygy M i j),
        onSet (Om M) (-brentQ M j)) := by
  let j := (thetaToZ M hs).symm v
  have hv : Theta M j = (v : V) := congrArg Subtype.val ((thetaToZ M hs).apply_symm_apply v)
  change -((onSet (Om M)) (brentU M j), (onSet (Om M)) (brentQ M j)) = _
  rw [brentU_apply, hv]
  apply Prod.ext
  · change -onSet (Om M) (_ - (v : V)) = _
    rw [← map_neg, neg_sub]
  · change -onSet (Om M) (brentQ M j) = _
    rw [map_neg]

/-- Reparametrization by theta and the GEM-2 sign preserve the range. -/
theorem brent_block_on_Z_range (hs : Scaled M) :
    LinearMap.range (brentBlockOnZ M hs) = LinearMap.range (brentPairOnOmega M) := by
  rw [brentBlockOnZ, LinearMap.range_neg]
  exact LinearMap.range_comp_of_range_eq_top _
    (LinearMap.range_eq_top.mpr (thetaToZ M hs).symm.surjective)

/-- The pair rank before restriction to Ω, as in §5.5. -/
theorem moving_brent_pair_bound (hm : Moves alg M) (hs : Scaled M)
    (hTwo : (2 : F) ≠ 0) :
    finrank F (LinearMap.range (brentPair M)) ≤
      finrank F (LinearMap.range (brentU M)) +
        finrank F ↥(LinearMap.range (brentU M) ⊓ R328.Usp M) := by
  unfold brentPair
  rw [finrank_pair_eq]
  exact Nat.add_le_add_left (Submodule.finrank_mono (moving_second_brent_range hm hs hTwo)) _

/-- RANK. The first bound uses the Ω-restriction of Φ_D, the pair-side rank in GEM-2. -/
theorem moving_rank_bounds (hm : Moves alg M) (hs : Scaled M) (hTwo : (2 : F) ≠ 0) :
    (finrank F (LinearMap.range (brentBlockOnZ M hs)) : ℤ) ≤ 4 * g M + 6 * d M ∧
    (finrank F (LinearMap.range ((onSet (Om M)).comp ((Gmap M).comp (brentPair M)))) : ℤ) ≤
      4 * g M + 6 * d M ∧
    (finrank F (LinearMap.range ((onSet (Om M)).comp (brentU M))) : ℤ) ≤ 2 * g M + 3 * d M := by
  obtain ⟨hL3, hQ⟩ := moving_brent_bound hm hs
  have hpair := moving_brent_pair_bound hm hs hTwo
  have hInter := Submodule.finrank_mono
    (inf_le_left : LinearMap.range (brentU M) ⊓ R328.Usp M ≤ _)
  have hΩ : finrank F (LinearMap.range (brentBlockOnZ M hs)) ≤
      finrank F (LinearMap.range (brentPair M)) := by
    rw [brent_block_on_Z_range hs, brentPairOnOmega, LinearMap.range_comp]
    exact Submodule.finrank_map_le _ _
  have hG : finrank F (LinearMap.range ((onSet (Om M)).comp ((Gmap M).comp (brentPair M)))) ≤
      finrank F (LinearMap.range (brentPair M)) := by
    rw [← LinearMap.comp_assoc, LinearMap.range_comp]
    exact Submodule.finrank_map_le _ _
  exact ⟨by omega, by omega, hQ⟩

/-- PAIR. Both directional errors share the budget from the first error and its kernel. -/
theorem moving_direction_pair_bound (hm : Moves alg M) (hs : Scaled M)
    (hTwo : (2 : F) ≠ 0) (l : Fin 2 → k) :
    finrank F (LinearMap.range (directionalF M (liftDirection l))) ≤
      epsilon M (liftDirection l) +
        finrank F ↥(LinearMap.range (directionalU M (liftDirection l)) ⊓ R328.Usp M) ∧
    epsilon M (liftDirection l) +
        finrank F ↥(LinearMap.range (directionalU M (liftDirection l)) ⊓ R328.Usp M) ≤
      2 * epsilon M (liftDirection l) := by
  constructor
  · unfold directionalF epsilon
    rw [finrank_pair_eq]
    exact Nat.add_le_add_left (Submodule.finrank_mono (moving_second_direction_range hm hs hTwo l)) _
  · have hInter := Submodule.finrank_mono
      (inf_le_left : LinearMap.range (directionalU M (liftDirection l)) ⊓ R328.Usp M ≤ _)
    change _ ≤ epsilon M (liftDirection l) at hInter
    omega

#print axioms moving_brent_range
#print axioms moving_brent_bound
#print axioms moving_direction_bound
#print axioms moving_second_brent_range
#print axioms moving_second_direction_range
#print axioms brent_block_on_Z_formula
#print axioms brent_block_on_Z_range
#print axioms moving_brent_pair_bound
#print axioms moving_rank_bounds
#print axioms moving_direction_pair_bound

end YangBounds.Slope.Brent
