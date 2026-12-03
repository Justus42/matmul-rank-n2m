module

public import YangBounds.SlopeQuadraticBound
public import YangBounds.FamFrame
public import YangBounds.R328Fasern
public import YangBounds.YangN4Haupt

@[expose] public section

/-! # Fibres and vanishing Brent errors -/

noncomputable section

namespace YangBounds.Slope.Brent

open S4BedingterAusschluss K327 Fam Fam3 Module
open R328 (Dsp Gmap cLam Usp)
open scoped BigOperators

universe u

local notation "J" => S4BedingterAusschluss.Jspace
local notation "H" => S8.f0N
local notation "S" => fun A => Fam.subP1 A (J A)

section Moving

variable {k : Type u} [Field k] {m r : ℕ}
variable {alg : BilinearAlgorithm k 3 2 m r}
variable {M : BilinearAlgorithm (RatFunc k) 3 2 m r}
local notation "F" => RatFunc k
local notation "V" => (Fin r → F)

/-- T-64. Equality of moved points specializes back to equality of the original points. -/
theorem moving_aPoint_eq_imp (hs : Scaled alg) (hm : Moves alg M)
    {t t' : Fin r} (h : aPoint M t = aPoint M t') :
    aPoint alg t = aPoint alg t' := by
  let A (i : Fin 3) (j : Fin r) : Polynomial k :=
    Polynomial.C (aVec alg i j) + Polynomial.X * Polynomial.C (bVec alg i j)
  have hemb (i : Fin 3) (j : Fin r) :
      algebraMap (Polynomial k) F (A i j) = shearedA alg i j := by
    simp only [A, map_add, map_mul, RatFunc.algebraMap_C, RatFunc.algebraMap_X,
      shearedA, Acoeff, Bcoeff, z, RatFunc.algebraMap_eq_C]
  have hcol (i : Fin 3) (hd : aVec M i t = aVec M i t') :
      aVec alg i t = aVec alg i t' := by
    rw [hm.a_eq, hm.a_eq] at hd
    have hc := (div_eq_div_iff (hm.a0_ne_zero t) (hm.a0_ne_zero t')).mp hd
    have hp : A i t * A 0 t' = A i t' * A 0 t :=
      (RatFunc.algebraMap_injective k) (by simpa only [map_mul, hemb] using hc)
    have hv := congrArg (Polynomial.eval (0 : k)) hp
    have h₀ : aVec alg 0 t = 1 := hs t
    have h₀' : aVec alg 0 t' = 1 := hs t'
    simpa [A, h₀, h₀'] using hv
  funext i
  fin_cases i
  · exact hcol 1 (congrFun h (0 : Fin 2))
  · exact hcol 2 (congrFun h (1 : Fin 2))

private theorem unitMatrix_single {K : Type u} [Field K] {n l : ℕ}
    (i : Fin n) (j : Fin l) :
    (Matrix.single i j 1 : Matrix (Fin n) (Fin l) K) = unitMatrix i j := by
  ext a b
  by_cases ha : a = i <;> by_cases hb : b = j <;> simp [Matrix.single, unitMatrix, ha, hb, eq_comm]

/-- T-65. The fibre property is preserved by the shear and scaling. -/
theorem moving_fiberProp (hs : Scaled alg) (hf : FiberProp alg)
    (hsM : Scaled M) (hm : Moves alg M) :
    FiberProp M := by
  intro t t' ht he
  rcases hf t t' ht (moving_aPoint_eq_imp hs hm he) with hα | ⟨ht1, ht'1⟩
  · left
    have ha (i : Fin 3) : aVec alg i t = aVec alg i t' :=
      DFunLike.congr_fun hα (unitMatrix i 0)
    have hb (i : Fin 3) : bVec alg i t = bVec alg i t' :=
      DFunLike.congr_fun hα (unitMatrix i 1)
    have hA (i : Fin 3) : shearedA alg i t = shearedA alg i t' := by
      simp only [shearedA, Acoeff, Bcoeff, ha, hb]
    apply Matrix.ext_linearMap
    intro i j
    apply LinearMap.ext_ring
    simp only [LinearMap.comp_apply, Matrix.singleLinearMap_apply, unitMatrix_single]
    fin_cases j
    · change aVec M i t = aVec M i t'
      simp only [hm.a_eq, hA]
    · change bVec M i t = bVec M i t'
      simp only [hm.b_eq, Bcoeff, hb, hA]
  · right
    have transfer (j : Fin r) (hj : (coeffMat (alg.alpha j)).rank = 1) :
        (coeffMat (M.alpha j)).rank = 1 := by
      obtain ⟨h₁, h₂⟩ := ((scaled_basics_gen alg hs).2.2.2.2 j).mp hj
      have hzero (i : Fin 3) (hc : cVec alg i j = 0) : cVec M i j = 0 := by
        have hmin := congrFun ((moving_frame_coordinates hm).2.2.2.2 i) j
        have h₀ : aVec alg 0 j = 1 := hs j
        have heq : shearedA alg 0 j ^ 2 * cVec M i j =
            algebraMap k F (cVec alg i j) := by
          simpa [Acoeff, Bcoeff, cVec, Pi.pow_apply, Pi.mul_apply, Pi.sub_apply, h₀, c]
            using hmin
        rw [hc, map_zero] at heq
        exact (mul_eq_zero.mp heq).resolve_left (pow_ne_zero _ (hm.a0_ne_zero j))
      exact ((scaled_basics_gen M hsM).2.2.2.2 j).mpr ⟨hzero 1 h₁, hzero 2 h₂⟩
    exact ⟨transfer t ht1, transfer t' ht'1⟩

end Moving

section Fixed

variable {K : Type u} [Field K] {m r : ℕ}
variable (M : BilinearAlgorithm K 3 2 m r)
local notation "V" => (Fin r → K)

/-- T-66. Equality in the dimension bound gives the module structure on K″. -/
theorem zero_d_isAModule (hs : Scaled M) (hd : d M = 0) :
    IsAModule M (Kpp M) := by
  apply (Fam3.k1 M hs).2.2.2
  unfold d at hd
  omega

/-- T-67. At zero defect K″ contains the full space supported on Ω. -/
theorem zero_d_omega_le_Kpp (hs : Scaled M)
    (hf : FiberProp M) (hd : d M = 0) :
    KOn (Om M) ≤ Kpp M :=
  R328.KOn_Om_le_Kpp M hs hf (zero_d_isAModule M hs hd)

private theorem Gmap_mem_omega (hs : Scaled M) {p : V × V} (hp : p ∈ Dsp M) :
    Gmap M p ∈ KOn (Om M) := by
  apply mem_KOn.mpr
  intro t ht
  have htY := (R328.fas_mem_Y_or_Om M hs t).resolve_right ht
  have hzero : onSet (Yset M) (Gmap M p) = 0 := hp.2
  simpa only [onSet_apply, htY, ite_true, Pi.zero_apply] using congrFun hzero t

/-- T-68. The first coordinate of the error pair belongs to L₀. -/
theorem dsp_fst_mem_L0 (hs : Scaled M)
    (hOm : KOn (Om M) ≤ Kpp M)
    {p : V × V} (hp : p ∈ R328.Dsp M) :
    p.1 ∈ L0 M := by
  refine ⟨hp.1.1, ?_⟩
  have hg := hOm (Gmap_mem_omega M hs hp)
  rw [R328.Gmap_apply] at hg
  have hp₂ := decomp_Kprime_le_Kpp M hp.1.2
  change bVec M 0 * p.1 ∈ Kpp M
  simpa only [sub_add_cancel] using (Kpp M).add_mem hg hp₂

private theorem zero_d_inf_eq_bot (hs : Scaled M) (hd : d M = 0) : S M ⊓ L0 M = ⊥ := by
  have he := finrank_S_inf_L0 M hs
  rw [hd] at he
  exact Submodule.finrank_eq_zero.mp (by exact_mod_cast he)

end Fixed

section Moving

variable {k : Type u} [Field k] {m r : ℕ}
variable {alg : BilinearAlgorithm k 3 2 m r}
variable {M : BilinearAlgorithm (RatFunc k) 3 2 m r}
local notation "F" => RatFunc k

/-- T-69. The first Brent error vanishes at zero defect. -/
theorem zero_d_brentU (hm : Moves alg M) (hs : Scaled M)
    (hf : FiberProp M) (hd : d M = 0) :
    brentU M = 0 := by
  ext j : 1
  change brentU M j = 0
  have hS := moving_brent_range hm (LinearMap.mem_range_self (brentU M) j)
  have hL := dsp_fst_mem_L0 M hs (zero_d_omega_le_Kpp M hs hf hd) (brent_pair_mem M hs j)
  have hz : brentU M j ∈ S M ⊓ L0 M := ⟨hS, hL⟩
  rwa [zero_d_inf_eq_bot M hs hd, Submodule.mem_bot] at hz

/-- T-70. In characteristic different from two the second error vanishes as well. -/
theorem zero_brentU_brentQ (hm : Moves alg M) (hs : Scaled M)
    (hTwo : (2 : F) ≠ 0) (hu : brentU M = 0) :
    brentQ M = 0 := by
  have h := moving_second_brent_range hm hs hTwo
  rw [hu, LinearMap.ker_zero, Submodule.map_top, LinearMap.range_zero, bot_inf_eq] at h
  exact LinearMap.range_eq_bot.mp (le_bot_iff.mp h)

end Moving

section Fixed

variable {K : Type u} [Field K] {m r : ℕ}
variable (M : BilinearAlgorithm K 3 2 m r)
local notation "V" => (Fin r → K)

private theorem first_direction_zero (hs : Scaled M) (hu : brentU M = 0)
    (l : Fin 2 → K) : directionalU M l = 0 := by
  ext h : 1
  have hz := congrArg Prod.fst (directional_factor M hs l h)
  simpa [hu, directionalF] using hz

/-- T-71a. The two global vanishings imply the directional vanishings. -/
theorem zero_brent_directional (hs : Scaled M)
    (hu : brentU M = 0) (hq : brentQ M = 0)
    (l : Fin 2 → K) :
    directionalU M l = 0 ∧ directionalW M l = 0 := by
  refine ⟨first_direction_zero M hs hu l, ?_⟩
  ext h : 1
  have hz := congrArg Prod.snd (directional_factor M hs l h)
  simpa [hq, directionalF] using hz

/-- T-71b. The quadratic dimension budgets vanish. -/
theorem zero_brent_quadratic_budgets (hs : Scaled M)
    (hu : brentU M = 0) (hq : brentQ M = 0)
    (l : Fin 2 → K) (hnz : ∀ t ∈ Om M, cLam M l t ≠ 0) :
    bE M = 0 ∧ EE M = ⊥ ∧ qY M = 0 := by
  obtain ⟨hU, hW⟩ := zero_brent_directional M hs hu hq l
  have hzero : directionalOnH M l = 0 := by
    ext h : 1
    simp [directionalOnH, directionalF, hU, hW]
  have hrank := rank_directional_H_eq M hs l hnz
  rw [hzero, LinearMap.range_zero, finrank_bot] at hrank
  have hHE (a : Fin 2 → K) : uOnHE M a = 0 := by
    ext h : 1
    simp [uOnHE, uOnH, first_direction_zero M hs hu a]
  exact ⟨by omega, by simp [EE, hHE], by simp [qY, hu]⟩

/-- T-72. Quadratic evaluation on H takes values in S. -/
theorem HP2_le_S (hs : Scaled M) :
    HP2 M ≤ subP1 M (J M) := by
  have hj : J M ≤ S M := le_sup_left.trans le_sup_left
  have h₁ {v : V} (hv : v ∈ J M) : aVec M 1 * v ∈ S M :=
    Submodule.mem_sup_left (Submodule.mem_sup_right ⟨v, hv, rfl⟩)
  have h₂ {v : V} (hv : v ∈ J M) : aVec M 2 * v ∈ S M :=
    Submodule.mem_sup_right ⟨v, hv, rfl⟩
  rintro _ ⟨p, rfl⟩
  simp only [quadraticEval, LinearMap.sum_apply, LinearMap.comp_apply, LinearMap.proj_apply,
    LinearMap.mulLeft_apply, Submodule.subtype_apply]
  apply (S M).sum_mem
  intro i _
  fin_cases i
  · change (1 : V) * (p 0 : V) ∈ S M
    rw [one_mul]
    exact hj (famV0_f0N_le_J M (p 0).2)
  · exact h₁ (famV0_f0N_le_J M (p 1).2)
  · exact h₂ (famV0_f0N_le_J M (p 2).2)
  · change (aVec M 1 * aVec M 1) * (p 3 : V) ∈ S M
    rw [mul_assoc]
    exact h₁ (a_mul_H_mem_J M hs 1 (p 3))
  · change (aVec M 1 * aVec M 2) * (p 4 : V) ∈ S M
    rw [mul_assoc]
    exact h₁ (a_mul_H_mem_J M hs 2 (p 4))
  · change (aVec M 2 * aVec M 2) * (p 5 : V) ∈ S M
    rw [mul_assoc]
    exact h₂ (a_mul_H_mem_J M hs 2 (p 5))

end Fixed

section Moving

variable {k : Type u} [Field k] {m r : ℕ}
variable {alg : BilinearAlgorithm k 3 2 m r}
variable {M : BilinearAlgorithm (RatFunc k) 3 2 m r}
local notation "F" => RatFunc k

/-- T-73, K52. At zero defect the six copies of H fit in S. -/
theorem zero_d_quadratic_bound (hm : Moves alg M) (hs : Scaled M)
    (hf : FiberProp M) (hTwo : (2 : F) ≠ 0) (hd : d M = 0)
    (l : Fin 2 → F) (hnz : ∀ t ∈ Om M, cLam M l t ≠ 0) :
    6 * n M ≤ (finrank F (subP1 M (J M)) : ℤ) := by
  have hu := zero_d_brentU hm hs hf hd
  have hq := zero_brentU_brentQ hm hs hTwo hu
  obtain ⟨hb, hE, hY⟩ := zero_brent_quadratic_budgets M hs hu hq l hnz
  have h := quadratic_dimension_budget M hs hTwo
  have hS := Submodule.finrank_mono (HP2_le_S M hs)
  rw [hb, hE, hY, finrank_bot] at h
  omega

end Moving

section Fixed

variable {K : Type u} [Field K] {m r : ℕ}
variable (M : BilinearAlgorithm K 3 2 m r)
local notation "V" => (Fin r → K)

/-- T-78. At zero defect the Ω-supported part of K′ costs at most g dimensions. -/
theorem usp_le_g (hs : Scaled M) (hf : FiberProp M) (hd : d M = 0) :
    (finrank K (Usp M) : ℤ) ≤ g M := by
  have hOm := zero_d_omega_le_Kpp M hs hf hd
  have hUL : Usp M ≤ L0 M := by
    intro w hw
    refine ⟨hw.1, hOm (mem_KOn.mpr ?_)⟩
    intro t ht
    change bVec M 0 t * w t = 0
    rw [mem_KOn.mp hw.2 t ht, mul_zero]
  have hInf : S M ⊓ Usp M = ⊥ := by
    apply le_bot_iff.mp
    rw [← zero_d_inf_eq_bot M hs hd]
    exact inf_le_inf_left _ hUL
  have hSum := Submodule.finrank_sup_add_finrank_inf_eq (S M) (Usp M)
  rw [hInf, finrank_bot, add_zero] at hSum
  have hLe : S M ⊔ Usp M ≤ Kprime M :=
    sup_le (syzygy_dimension M hs).1 inf_le_left
  have hdim := Submodule.finrank_mono hLe
  unfold g
  change _ = finrank K ↥(subP1 M (J M)) + finrank K (Usp M) at hSum
  omega

/-- T-80. The two minor multiples have independent H-inputs. -/
theorem c_comb_injective (hs : Scaled M) {h₁ h₂ : V}
    (hh₁ : h₁ ∈ H M) (hh₂ : h₂ ∈ H M)
    (hz : cVec M 1 * h₁ + cVec M 2 * h₂ = 0) : h₁ = 0 ∧ h₂ = 0 := by
  let j : Fin 3 → V := ![-(aVec M 1 * h₁ + aVec M 2 * h₂), h₁, h₂]
  have hj : j ∈ J30 M := by
    apply (mem_J30 M).2
    refine ⟨?_, ?_⟩
    · intro i
      fin_cases i
      · exact (J M).neg_mem ((J M).add_mem (a_mul_H_mem_J M hs 1 ⟨h₁, hh₁⟩)
          (a_mul_H_mem_J M hs 2 ⟨h₂, hh₂⟩))
      · exact famV0_f0N_le_J M hh₁
      · exact famV0_f0N_le_J M hh₂
    · change -(aVec M 1 * h₁ + aVec M 2 * h₂) + aVec M 1 * h₁ + aVec M 2 * h₂ = 0
      abel
  have htheta := (decomp_gen M hs).2.2.1 j hj
  change Theta M j = cVec M 1 * h₁ + cVec M 2 * h₂ at htheta
  rw [hz] at htheta
  have hzero : j = 0 :=
    (decomp_gen M hs).2.2.2.1 hj ((J30 M).zero_mem) (by rwa [map_zero])
  exact ⟨congrFun hzero (1 : Fin 3), congrFun hzero (2 : Fin 3)⟩

end Fixed

section Moving

variable {k : Type u} [Field k] {m r : ℕ}
variable {alg : BilinearAlgorithm k 3 2 m r}
variable {M : BilinearAlgorithm (RatFunc k) 3 2 m r}
local notation "F" => RatFunc k
local notation "V" => (Fin r → F)

local notation "asDir" => fun A l => Submodule.inclusion (f0N_le_HLambda A l)

/-- T-79. At zero defect the second directional error on H is supported on Ω in K′. -/
theorem w_mem_Usp (hm : Moves alg M) (hs : Scaled M) (hf : FiberProp M)
    (hd : d M = 0) (l : Fin 2 → F) (h : H M) :
    directionalW M l (asDir M l h) ∈ Usp M := by
  let p := directionalF M l (asDir M l h)
  have hD : p ∈ Dsp M := (directional_d2 M hs l _).1
  have hG := Gmap_mem_omega M hs hD
  have hu : p.1 = 0 := by
    change directionalU M l (asDir M l h) = 0
    rw [first_direction_zero M hs (zero_d_brentU hm hs hf hd) l]
    rfl
  change p.2 ∈ Usp M
  rw [R328.Gmap_apply, hu, mul_zero, zero_sub] at hG
  refine ⟨hD.1.2, mem_KOn.mpr ?_⟩
  intro t ht
  exact neg_eq_zero.mp (mem_KOn.mp hG t ht)

private theorem bE_le_usp (hm : Moves alg M) (hs : Scaled M) (hf : FiberProp M)
    (hd : d M = 0) : bE M ≤ finrank F (Usp M) := by
  classical
  obtain ⟨I, hI, hdim⟩ := YangN4Haupt.exists_coords (Usp M) (finrank F (Usp M)) le_rfl
  have hbot : Usp M ⊓ YangN4Haupt.coordZero I = ⊥ := by
    apply Submodule.finrank_eq_zero.mp
    omega
  let restriction : LinearMap.range (psi M) →ₗ[F] (I → F) :=
    LinearMap.pi fun i => (LinearMap.proj i.val).comp (LinearMap.range (psi M)).subtype
  let : Infinite F := infinite_ratFunc k
  obtain ⟨t, hgood⟩ := exists_good_direction M (k := F) hs
  let l : Fin 2 → F := ![1, algebraMap F F t]
  have hu := first_direction_zero M hs (zero_d_brentU hm hs hf hd) l
  have hker (y : LinearMap.range (psi M)) (hy : restriction y = 0) : y = 0 := by
    obtain ⟨h, hh⟩ := y.2
    let w := directionalW M l (asDir M l h)
    have hw : w ∈ Usp M := w_mem_Usp hm hs hf hd l h
    let a := R328.piN M h + bVec M 0 * (h : V)
    have hD := (directional_d2 M hs l (asDir M l h)).2
    rw [R328.Gmap_apply] at hD
    change bVec M 0 * directionalU M l (asDir M l h) - w = cLam M l * a at hD
    rw [hu, LinearMap.zero_apply, mul_zero, zero_sub] at hD
    have hwI : w ∈ YangN4Haupt.coordZero I := by
      intro i hi
      by_cases hOm : i ∈ Om M
      · have hyI := congrFun hy ⟨i, hi⟩
        change (y : V) i = 0 at hyI
        rw [← hh] at hyI
        change onSet (Om M) a i = 0 at hyI
        rw [onSet_apply, ite_eq_left hOm] at hyI
        have hAt := congrFun hD i
        rw [Pi.mul_apply, hyI, mul_zero, Pi.neg_apply] at hAt
        exact neg_eq_zero.mp hAt
      · exact mem_KOn.mp hw.2 i hOm
    have hw0 : w = 0 := by
      have hh' : w ∈ Usp M ⊓ YangN4Haupt.coordZero I := ⟨hw, hwI⟩
      rwa [hbot, Submodule.mem_bot] at hh'
    rw [hw0, neg_zero] at hD
    apply Subtype.ext
    rw [← hh]
    funext i
    change onSet (Om M) a i = 0
    rw [onSet_apply]
    split_ifs with hi
    · exact (mul_eq_zero.mp (congrFun hD.symm i)).resolve_left (hgood.1 i hi)
    · rfl
  have hInj : Function.Injective restriction := by
    intro x y heq
    have hSub : restriction (x - y) = 0 := by rw [map_sub, heq, sub_self]
    exact sub_eq_zero.mp (hker _ hSub)
  have hc := LinearMap.finrank_le_finrank_of_injective hInj
  simpa [bE, Module.finrank_pi, hI] using hc

private theorem c_square_mem_usp (hm : Moves alg M) (hs : Scaled M) (hf : FiberProp M)
    (hd : d M = 0) (h : H M) (hV0 : (h : V) ∈ V0 M) (hE : psi M h = 0) :
    cVec M 1 * cVec M 1 * (h : V) ∈ Usp M := by
  let l : Fin 2 → F := ![1, 0]
  let h' : H M := ⟨aVec M 1 * (h : V), ((famV0_mem_V0 M).mp hV0).2.1⟩
  have hl : R328.lVec M l = aVec M 1 := by simp [R328.lVec, l]
  have hc : cLam M l = cVec M 1 := by simp [cLam, l]
  have hu := first_direction_zero M hs (zero_d_brentU hm hs hf hd) l
  have hπ : piAlong M l (asDir M l h) = R328.piN M h' := by
    change piJ M _ = piJ M _
    congr 1
    apply Subtype.ext
    change R328.lVec M l * (h : V) = aVec M 1 * (h : V)
    rw [hl]
  have hU : directionalU M l (asDir M l h) = 0 := by rw [hu]; rfl
  change piAlong M l (asDir M l h) - R328.lVec M l * R328.piN M h +
    cLam M l * (h : V) = 0 at hU
  rw [hπ, hl, hc] at hU
  have hC : cVec M 1 * (R328.piN M h + bVec M 0 * (h : V)) = 0 := by
    funext t
    by_cases ht : t ∈ Om M
    · have hAt := congrFun hE t
      change onSet (Om M) (R328.piN M h + bVec M 0 * (h : V)) t = 0 at hAt
      rw [onSet_apply, ite_eq_left ht] at hAt
      rw [Pi.mul_apply, hAt, mul_zero, Pi.zero_apply]
    · have hy := (R328.fas_mem_Y_or_Om M hs t).resolve_right ht
      have hAt := ((scaled_basics_gen M hs).2.2.2.2 t).mp (satzG_mem_Yset.mp hy)
      rw [Pi.mul_apply, hAt.1, zero_mul, Pi.zero_apply]
  have hD := (directional_d2 M hs l (asDir M l h')).2
  rw [R328.Gmap_apply] at hD
  change bVec M 0 * directionalU M l (asDir M l h') - directionalW M l (asDir M l h') =
    cLam M l * (R328.piN M h' + bVec M 0 * (aVec M 1 * (h : V))) at hD
  rw [hu, LinearMap.zero_apply, mul_zero, zero_sub, hc] at hD
  have hz : directionalW M l (asDir M l h') = cVec M 1 * cVec M 1 * (h : V) := by
    linear_combination -hD - cVec M 1 * hU - aVec M 1 * hC
  exact hz ▸ w_mem_Usp hm hs hf hd l h'

/-- T-81. At zero defect the residual s-dimension is at most twice the Ω-supported rank. -/
theorem zero_d_s_bound (hm : Moves alg M) (hs : Scaled M) (hf : FiberProp M)
    (hd : d M = 0) : s M ≤ 2 * (finrank F (Usp M) : ℤ) := by
  let P := (V0 M).comap (H M).subtype
  let T : Submodule F (H M) := P ⊓ HE M
  let f : T →ₗ[F] V :=
    (LinearMap.mulLeft F (cVec M 1 * cVec M 1)).comp ((H M).subtype.comp T.subtype)
  have hle : LinearMap.range f ≤ Usp M := by
    rintro _ ⟨h, rfl⟩
    exact c_square_mem_usp hm hs hf hd h.1 h.2.1 h.2.2
  have hker (h : T) (hz : f h = 0) : h = 0 := by
    have hc : cVec M 1 * (h.1 : V) = 0 := by
      funext t
      have ht := congrFun hz t
      change (cVec M 1 t * cVec M 1 t) * (h.1 : V) t = 0 at ht
      change cVec M 1 t * (h.1 : V) t = 0
      rw [mul_assoc] at ht
      rcases mul_eq_zero.mp ht with hzero | hzero
      · rw [hzero, zero_mul]
      · exact hzero
    have hv := (c_comb_injective M hs h.1.2 ((H M).zero_mem) (by simpa using hc)).1
    exact Subtype.ext (Subtype.ext hv)
  have hinj : Function.Injective f := by
    intro x y heq
    have hSub : f (x - y) = 0 := by
      change (cVec M 1 * cVec M 1) * ((x.1 : V) - (y.1 : V)) = 0
      rw [mul_sub]
      exact sub_eq_zero.mpr heq
    exact sub_eq_zero.mp (hker _ hSub)
  have hT : finrank F T ≤ finrank F (Usp M) := by
    rw [← LinearMap.finrank_range_of_inj hinj]
    exact Submodule.finrank_mono hle
  have hb := bE_le_usp hm hs hf hd
  have hP : finrank F P = finrank F (V0 M) :=
    (Submodule.comapSubtypeEquivOfLe (famV0_V0_le_f0N M)).finrank_eq
  have hdim : finrank F (P.map (psi M)) + finrank F T = finrank F P :=
    YangN3Teil3.finrank_map_add_finrank_inf_ker (psi M) P
  have hMap : finrank F (P.map (psi M)) ≤ bE M :=
    Submodule.finrank_mono LinearMap.map_le_range
  unfold s
  omega

end Moving

#print axioms moving_aPoint_eq_imp
#print axioms moving_fiberProp
#print axioms zero_d_isAModule
#print axioms zero_d_omega_le_Kpp
#print axioms dsp_fst_mem_L0
#print axioms zero_d_brentU
#print axioms zero_brentU_brentQ
#print axioms zero_brent_directional
#print axioms zero_brent_quadratic_budgets
#print axioms HP2_le_S
#print axioms zero_d_quadratic_bound
#print axioms usp_le_g
#print axioms w_mem_Usp
#print axioms c_comb_injective
#print axioms zero_d_s_bound

end YangBounds.Slope.Brent
