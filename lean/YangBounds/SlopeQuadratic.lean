module

public import YangBounds.SlopeBrentMoving
public import YangBounds.SlopeDimensions
import Mathlib.LinearAlgebra.Charpoly.Basic

@[expose] public section

/-! # Quadratic relations and the two restricted Brent error spaces -/

noncomputable section

namespace YangBounds.Slope.Brent

open S4BedingterAusschluss K327 Fam Fam3 Module
open R328 (Dsp Fl Gmap cLam lVec Usp)
open scoped BigOperators

universe u

variable {K : Type u} [Field K] {m r : ℕ}

local notation "V" => (Fin r → K)
local notation "J" => S4BedingterAusschluss.Jspace
local notation "H" => S8.f0N

variable (M : BilinearAlgorithm K 3 2 m r)

/-- The defect map on H, with its output supported on Ω. -/
def psi : H M →ₗ[K] V :=
  (onSet (Om M)).comp (R328.piN M + (LinearMap.mulLeft K (bVec M 0)).comp (H M).subtype)

/-- Here H_e is represented as a submodule of H. -/
def HE : Submodule K (H M) := LinearMap.ker (psi M)

/-- The inclusion of H_e in the ambient coefficient space. -/
def heInAmbient : HE M →ₗ[K] V := (H M).subtype.comp (HE M).subtype

def bE : ℕ := finrank K (LinearMap.range (psi M))

def directionalOnH (l : Fin 2 → K) : H M →ₗ[K] V × V :=
  (directionalF M l).comp (Submodule.inclusion (f0N_le_HLambda M l))

def uOnH (l : Fin 2 → K) : H M →ₗ[K] V :=
  (directionalU M l).comp (Submodule.inclusion (f0N_le_HLambda M l))

def uOnHE (l : Fin 2 → K) : HE M →ₗ[K] V := (uOnH M l).domRestrict (HE M)

def rE (l : Fin 2 → K) : ℕ := finrank K (LinearMap.range (uOnHE M l))

def EE : Submodule K V :=
  LinearMap.range (uOnHE M ![1, 0]) ⊔ LinearMap.range (uOnHE M ![0, 1])

def qY : ℕ := finrank K (LinearMap.range ((onSet (Yset M)).comp (brentU M)))

def nu (l : Fin 2 → K) : ℕ :=
  finrank K (LinearMap.range ((onSet (Yset M)).comp (directionalU M l)))

private theorem c_zero_on_Y' (hs : Scaled M) {t : Fin r} (ht : t ∈ Yset M) (i : Fin 3) :
    cVec M i t = 0 := by
  obtain ⟨h₁, h₂⟩ := ((scaled_basics_gen M hs).2.2.2.2 t).mp (satzG_mem_Yset.mp ht)
  fin_cases i
  · simp [cVec, decomp_aVec_zero M hs]
  · exact h₁
  · exact h₂

private theorem Y_of_not_Omega (hs : Scaled M) {t : Fin r} (ht : t ∉ Om M) : t ∈ Yset M :=
  ((scaled_basics_gen M hs).2.2.2.1 t).elim satzG_mem_Yset.mpr
    (fun h => (ht (satzG_mem_Om.mpr h)).elim)

private theorem omega_of_not_Y (hs : Scaled M) {t : Fin r} (ht : t ∉ Yset M) : t ∈ Om M :=
  ((scaled_basics_gen M hs).2.2.2.1 t).elim
    (fun h => (ht (satzG_mem_Yset.mpr h)).elim) satzG_mem_Om.mpr

private theorem theta_Y_zero (hs : Scaled M) {j : Fin 3 → V} (hj : j ∈ J30 M)
    {t : Fin r} (ht : t ∈ Yset M) : Theta M j t = 0 := by
  rw [(decomp_gen M hs).2.2.1 j hj]
  simp [Pi.add_apply, Pi.mul_apply, c_zero_on_Y' M hs ht]

theorem a_mul_H_mem_J (hs : Scaled M) (i : Fin 3) (h : H M) :
    aVec M i * (h : V) ∈ J M := by
  obtain ⟨h₀, h₁, h₂⟩ := R328.f0N_mul_mem_J M h.2
  fin_cases i
  · change aVec M 0 * (h : V) ∈ J M
    simpa only [decomp_aVec_zero M hs, one_mul] using h₀
  · exact h₁
  · exact h₂

private theorem H_mul_mem_HP1 (i : Fin 2) (h : H M) :
    aVec M i.succ * (h : V) ∈ subP1 M (H M) := by
  fin_cases i
  · exact Submodule.mem_sup_left (Submodule.mem_sup_right ⟨_, h.2, rfl⟩)
  · exact Submodule.mem_sup_right ⟨_, h.2, rfl⟩

private theorem rank_add_map (P A B : Submodule K V) (f : V →ₗ[K] V)
    (hBA : B ≤ A) (hBP : B.map f ≤ P) :
    finrank K ↥(P ⊔ A.map f) + finrank K B ≤ finrank K P + finrank K A := by
  let g := P.mkQ.comp f
  have hb : B ≤ LinearMap.ker g := by
    intro w hw
    exact (Submodule.Quotient.mk_eq_zero P).2 (hBP ⟨w, hw, rfl⟩)
  have hker := Submodule.finrank_mono (le_inf hBA hb)
  have hrank := YangN3Teil3.finrank_map_add_finrank_inf_ker g A
  have hp := YangN3Teil3.finrank_map_mkQ_add (P ⊔ A.map f) P le_sup_left
  rw [Submodule.map_sup] at hp
  have hzero : P.map P.mkQ = ⊥ := by simp
  rw [hzero, bot_sup_eq, ← Submodule.map_comp] at hp
  change finrank K (A.map g) + _ = _ at hp
  omega

/-- The six quadratic evaluation weights in upper-triangular order. -/
def quadWeight : Fin 6 → V :=
  ![1, aVec M 1, aVec M 2, aVec M 1 * aVec M 1, aVec M 1 * aVec M 2, aVec M 2 * aVec M 2]

/-- Evaluation of six coefficients against the quadratic weights. -/
def quadraticEval {A : Type u} [AddCommMonoid A] [Module K A] (incl : A →ₗ[K] V) :
    (Fin 6 → A) →ₗ[K] V :=
  ∑ i : Fin 6, (LinearMap.mulLeft K (quadWeight M i)).comp (incl.comp (LinearMap.proj i))

def HP2 : Submodule K V := LinearMap.range (quadraticEval M (H M).subtype)

def K2 : Submodule K (Fin 6 → HE M) := LinearMap.ker (quadraticEval M (heInAmbient M))

private theorem quadraticEval_apply {A : Type u} [AddCommMonoid A] [Module K A]
    (incl : A →ₗ[K] V) (x : Fin 6 → A) :
    quadraticEval M incl x = ∑ i, quadWeight M i * incl (x i) := by
  simp [quadraticEval, LinearMap.sum_apply]

private theorem HP2_le_iterated :
    HP2 M ≤ subP1 M (H M) ⊔ (H M).map (LinearMap.mulLeft K (aVec M 1 * aVec M 1)) ⊔
      (H M).map (LinearMap.mulLeft K (aVec M 1 * aVec M 2)) ⊔
      (H M).map (LinearMap.mulLeft K (aVec M 2 * aVec M 2)) := by
  rintro _ ⟨x, rfl⟩
  rw [quadraticEval_apply]
  apply Submodule.sum_mem
  intro i _
  fin_cases i
  · change 1 * (x 0 : V) ∈ _
    rw [one_mul]
    exact Submodule.mem_sup_left (Submodule.mem_sup_left (Submodule.mem_sup_left (Submodule.mem_sup_left (Submodule.mem_sup_left (x 0).2))))
  · exact Submodule.mem_sup_left (Submodule.mem_sup_left (Submodule.mem_sup_left (H_mul_mem_HP1 M 0 (x 1))))
  · exact Submodule.mem_sup_left (Submodule.mem_sup_left (Submodule.mem_sup_left (H_mul_mem_HP1 M 1 (x 2))))
  · exact Submodule.mem_sup_left (Submodule.mem_sup_left (Submodule.mem_sup_right ⟨_, (x 3).2, rfl⟩))
  · exact Submodule.mem_sup_left (Submodule.mem_sup_right ⟨_, (x 4).2, rfl⟩)
  · exact Submodule.mem_sup_right ⟨_, (x 5).2, rfl⟩

/-- T-40, Q12. The second-degree evaluation grows by at most five codimensions. -/
theorem quadratic_target_bound :
    (finrank K (HP2 M) : ℤ) ≤ n M + 5 * v M := by
  let B := V0 M
  let P1 := subP1 M (H M)
  let A1 := LinearMap.mulLeft K (aVec M 1)
  let A2 := LinearMap.mulLeft K (aVec M 2)
  let A11 := LinearMap.mulLeft K (aVec M 1 * aVec M 1)
  let A12 := LinearMap.mulLeft K (aVec M 1 * aVec M 2)
  let A22 := LinearMap.mulLeft K (aVec M 2 * aVec M 2)
  let P11 := P1 ⊔ (H M).map A11
  let P12 := P11 ⊔ (H M).map A12
  have hB := famV0_V0_le_f0N M
  have h1 : B.map A1 ≤ H M := by
    rintro _ ⟨w, hw, rfl⟩
    exact ((famV0_mem_V0 M).mp hw).2.1
  have h2 : B.map A2 ≤ H M := by
    rintro _ ⟨w, hw, rfl⟩
    exact ((famV0_mem_V0 M).mp hw).2.2
  have hProd (a b : Fin 2) :
      B.map (LinearMap.mulLeft K (aVec M a.succ * aVec M b.succ)) ≤ P1 := by
    rintro _ ⟨w, hw, rfl⟩
    have hh := (famV0_mem_V0 M).mp hw
    have hb : aVec M b.succ * w ∈ H M := by
      fin_cases b
      · exact hh.2.1
      · exact hh.2.2
    change (aVec M a.succ * aVec M b.succ) * w ∈ P1
    rw [mul_assoc]
    exact H_mul_mem_HP1 M a ⟨_, hb⟩
  have d1 := rank_add_map (H M) (H M) B A1 hB h1
  have d2 := rank_add_map (H M ⊔ (H M).map A1) (H M) B A2 hB (h2.trans le_sup_left)
  have d11 := rank_add_map P1 (H M) B A11 hB (hProd 0 0)
  have d12 := rank_add_map P11 (H M) B A12 hB ((hProd 0 1).trans le_sup_left)
  have d22 := rank_add_map P12 (H M) B A22 hB ((hProd 1 1).trans (le_sup_left.trans le_sup_left))
  have hdim : finrank K (HP2 M) ≤ finrank K ↥(P12 ⊔ (H M).map A22) :=
    Submodule.finrank_mono (HP2_le_iterated M)
  change finrank K P1 + _ ≤ _ at d2
  change finrank K P11 + _ ≤ _ at d11
  change finrank K P12 + _ ≤ _ at d12
  unfold n v s
  change _ ≤ (finrank K (H M) : ℤ) + 5 * ((finrank K (H M) : ℤ) - finrank K B)
  omega

private theorem direction_alpha (i : Fin 2) : lVec M (direction i) = aVec M i.succ := by
  fin_cases i <;> simp [direction, lVec]

private theorem direction_c (i : Fin 2) : cLam M (direction i) = cVec M i.succ := by
  fin_cases i <;> simp [direction, cLam]

private theorem uOnH_formula (l : Fin 2 → K) (h : H M) :
    uOnH M l h = R328.piNl M l h - lVec M l * R328.piN M h + cLam M l * (h : V) := by
  have he := congrArg (fun f : H M →ₗ[K] V × V => (f h).1) (directionalF_restrict M l)
  change uOnH M l h = (Fl M l h).1 at he
  rw [he, R328.Fl_fst]

def alphaInJ (hs : Scaled M) (i : Fin 3) : H M →ₗ[K] J M :=
  ((LinearMap.mulLeft K (aVec M i)).comp (H M).subtype).codRestrict (J M)
    (a_mul_H_mem_J M hs i)

def rowInJ (hs : Scaled M) : (Fin 3 → H M) →ₗ[K] J M :=
  ∑ i, (alphaInJ M hs i).comp (LinearMap.proj i)

private theorem rowInJ_apply (hs : Scaled M) (w : Fin 3 → H M) :
    (rowInJ M hs w : V) = ∑ i, aVec M i * (w i : V) := by
  simp only [rowInJ, LinearMap.sum_apply, LinearMap.comp_apply, LinearMap.proj_apply,
    Submodule.coe_sum]
  rfl

private theorem pi_alpha (hs : Scaled M) (i : Fin 2) (h : H M) :
    piJ M (alphaInJ M hs i.succ h) = R328.piNl M (direction i) h := by
  rw [R328.piNl_apply]
  apply congrArg (piJ M)
  apply Subtype.ext
  change aVec M i.succ * (h : V) = lVec M (direction i) * (h : V)
  rw [direction_alpha]

private theorem psi_zero_at (h : HE M) {t : Fin r} (ht : t ∈ Om M) :
    R328.piN M h.1 t + bVec M 0 t * heInAmbient M h t = 0 := by
  have hz : psi M h.1 = 0 := h.2
  have he := congrFun hz t
  change onSet (Om M) (R328.piN M h.1 + bVec M 0 * heInAmbient M h) t = (0 : V) t at he
  simpa only [onSet_apply, ht, ite_true, Pi.add_apply, Pi.mul_apply, Pi.zero_apply] using he

private theorem pi_alpha_on_Omega (hs : Scaled M) (i : Fin 2) (h : HE M)
    {t : Fin r} (ht : t ∈ Om M) :
    piJ M (alphaInJ M hs i.succ h.1) t + bVec M i.succ t * heInAmbient M h t =
      uOnHE M (direction i) h t := by
  have he := congrFun (uOnH_formula M (direction i) h.1) t
  rw [direction_alpha, direction_c, ← pi_alpha M hs i h.1] at he
  have hz := psi_zero_at M h ht
  change _ = uOnH M (direction i) h.1 t
  simp only [Pi.add_apply, Pi.sub_apply, Pi.mul_apply, cVec] at he
  change R328.piN M h.1 t + bVec M 0 t * (h.1 : V) t = 0 at hz
  change _ + bVec M i.succ t * (h.1 : V) t = _
  linear_combination -he + aVec M i.succ t * hz

def symmSix : (Fin 6 → HE M) →ₗ[K] (Fin 3 → Fin 3 → HE M) :=
  LinearMap.pi ![
    LinearMap.pi ![(2 : K) • LinearMap.proj 0, LinearMap.proj 1, LinearMap.proj 2],
    LinearMap.pi ![LinearMap.proj 1, (2 : K) • LinearMap.proj 3, LinearMap.proj 4],
    LinearMap.pi ![LinearMap.proj 2, LinearMap.proj 4, (2 : K) • LinearMap.proj 5]]

private theorem symmSix_apply (x : Fin 6 → HE M) :
    symmSix M x =
      ![![(2 : K) • x 0, x 1, x 2], ![x 1, (2 : K) • x 3, x 4], ![x 2, x 4, (2 : K) • x 5]] := by
  funext i j
  fin_cases i <;> fin_cases j <;> rfl

private theorem symmSix_symmetric (x : Fin 6 → HE M) (i j : Fin 3) :
    symmSix M x i j = symmSix M x j i := by
  rw [symmSix_apply]
  fin_cases i <;> fin_cases j <;> rfl

def rowHE (hs : Scaled M) : (Fin 3 → HE M) →ₗ[K] J M :=
  (rowInJ M hs).comp (LinearMap.pi fun i => (HE M).subtype.comp (LinearMap.proj i))

def qRows (hs : Scaled M) : (Fin 6 → HE M) →ₗ[K] (Fin 3 → V) :=
  LinearMap.pi fun i =>
    (J M).subtype.comp ((rowHE M hs).comp ((LinearMap.proj i).comp (symmSix M)))

private theorem qRows_apply (hs : Scaled M) (x : Fin 6 → HE M) (i : Fin 3) :
    qRows M hs x i = ∑ j, aVec M j * heInAmbient M (symmSix M x i j) :=
  rowInJ_apply M hs (fun j => (symmSix M x i j : H M))

private theorem sum_fin_six {A : Type*} [AddCommMonoid A] (f : Fin 6 → A) :
    (∑ i, f i) = f 0 + f 1 + f 2 + f 3 + f 4 + f 5 := by
  simp only [Fin.sum_univ_succ, Fin.sum_univ_zero]
  change f 0 + (f 1 + (f 2 + (f 3 + (f 4 + (f 5 + 0))))) = _
  abel

private theorem sum_alpha_rows (hs : Scaled M) (x : Fin 6 → HE M) :
    syzMap M (qRows M hs x) = (2 : K) • quadraticEval M (heInAmbient M) x := by
  funext t
  rw [syzMap_apply, quadraticEval_apply, sum_fin_six]
  simp only [qRows_apply, Fin.sum_univ_three, symmSix_apply, Pi.mul_apply, Pi.add_apply, Pi.smul_apply,
    smul_eq_mul, decomp_aVec_zero M hs, Pi.one_apply, quadWeight, Matrix.cons_val,
    Matrix.cons_val_zero, map_smul]
  ring

def qSyzygy (hs : Scaled M) : K2 M →ₗ[K] J30 M :=
  ((qRows M hs).domRestrict (K2 M)).codRestrict (J30 M) fun x =>
    (mem_J30 M).mpr ⟨fun i => (rowHE M hs (symmSix M x.1 i)).2, by
      have hx : quadraticEval M (heInAmbient M) x.1 = 0 := x.2
      have h := sum_alpha_rows M hs x.1
      rwa [hx, smul_zero, syzMap_apply] at h⟩

def rowError : (Fin 3 → HE M) →ₗ[K] V :=
  (uOnHE M (direction 0)).comp (LinearMap.proj 1) +
    (uOnHE M (direction 1)).comp (LinearMap.proj 2)

private theorem row_error_mem (w : Fin 3 → HE M) : rowError M w ∈ EE M :=
  Submodule.add_mem_sup (LinearMap.mem_range_self _ _) (LinearMap.mem_range_self _ _)

private theorem row_error_identity (hs : Scaled M) (w : Fin 3 → HE M)
    {t : Fin r} (ht : t ∈ Om M) :
    piJ M (rowHE M hs w) t + Theta M (fun j => heInAmbient M (w j)) t = rowError M w t := by
  have h₀ : piJ M (alphaInJ M hs 0 (w 0).1) t = R328.piN M (w 0).1 t := by
    apply congrFun
    rw [R328.piN_apply]
    apply congrArg (piJ M)
    apply Subtype.ext
    change aVec M 0 * heInAmbient M (w 0) = _
    rw [decomp_aVec_zero M hs, one_mul]
    rfl
  change piJ M (∑ i, alphaInJ M hs i (w i).1) t + _ = _
  have h₁ := pi_alpha_on_Omega M hs 0 (w 1) ht
  have h₂ := pi_alpha_on_Omega M hs 1 (w 2) ht
  change piJ M (alphaInJ M hs 1 (w 1).1) t + bVec M 1 t * heInAmbient M (w 1) t = _ at h₁
  change piJ M (alphaInJ M hs 2 (w 2).1) t + bVec M 2 t * heInAmbient M (w 2) t = _ at h₂
  simp only [Theta_apply, Fin.sum_univ_three, map_add, Pi.add_apply, Pi.mul_apply,
    rowError, LinearMap.add_apply, LinearMap.comp_apply, LinearMap.proj_apply, h₀]
  linear_combination psi_zero_at M (w 0) ht + h₁ + h₂

/-- The witness in Q17, with three row errors on Ω and the syzygy error on Y. -/
def quadraticWitness (hs : Scaled M) : K2 M →ₗ[K] (Fin 3 → V) × V :=
  ((LinearMap.pi fun i => (onSet (Om M)).comp ((rowError M).comp
      ((LinearMap.proj i).comp (symmSix M)))).domRestrict (K2 M)).prod
    ((onSet (Yset M)).comp ((brentU M).comp (qSyzygy M hs)))

private theorem quadratic_coupling (hs : Scaled M) (x : K2 M) {t : Fin r} (ht : t ∈ Om M) :
    (∑ i, aVec M i t * rowError M (symmSix M x.1 i) t) =
      brentU M (qSyzygy M hs x) t + 2 * Theta M (qSyzygy M hs x) t := by
  let j := qSyzygy M hs x
  have hp (i : Fin 3) : piSyzygy M i j = piJ M (rowHE M hs (symmSix M x.1 i)) := rfl
  have hsym :
      (∑ i, aVec M i t * Theta M (fun a => heInAmbient M (symmSix M x.1 i a)) t) =
        Theta M j t := by
    have hj (i : Fin 3) : (j : Fin 3 → V) i = ∑ a, aVec M a * heInAmbient M (symmSix M x.1 i a) :=
      qRows_apply M hs x.1 i
    simp only [Theta_apply, hj, Finset.sum_apply, Pi.mul_apply, Finset.mul_sum]
    rw [Finset.sum_comm]
    apply Finset.sum_congr rfl
    intro i _
    apply Finset.sum_congr rfl
    intro a _
    rw [symmSix_symmetric M x.1 a i]
    ring
  change _ = brentU M j t + 2 * Theta M j t
  rw [brentU_apply]
  simp only [Pi.sub_apply, Finset.sum_apply, Pi.mul_apply, hp, ← hsym,
    ← row_error_identity M hs _ ht, mul_add, Finset.sum_add_distrib]
  ring

private theorem theta_inj_zero (hs : Scaled M) {j : Fin 3 → V} (hj : j ∈ J30 M)
    (hz : Theta M j = 0) : j = 0 := by
  apply (decomp_gen M hs).2.2.2.1 hj ((J30 M).zero_mem)
  rwa [map_zero]

/-- T-41, Q17. The three Ω-row errors together with the Y-error detect every relation. -/
theorem quadratic_witness_injective (hs : Scaled M) (hTwo : (2 : K) ≠ 0) :
    Function.Injective (quadraticWitness M hs) := by
  have hz : ∀ x : K2 M, quadraticWitness M hs x = 0 → x = 0 := by
    intro x hx
    let j := qSyzygy M hs x
    have hrow (i : Fin 3) {t : Fin r} (ht : t ∈ Om M) :
        rowError M (symmSix M x.1 i) t = 0 := by
      have he := congrArg (fun p : (Fin 3 → V) × V => p.1 i t) hx
      change onSet (Om M) (rowError M (symmSix M x.1 i)) t = 0 at he
      simpa only [onSet_apply, ht, ite_true] using he
    have hY {t : Fin r} (ht : t ∈ Yset M) : brentU M j t = 0 := by
      have he := congrArg (fun p : (Fin 3 → V) × V => p.2 t) hx
      change onSet (Yset M) (brentU M j) t = 0 at he
      simpa only [onSet_apply, ht, ite_true] using he
    have hEq : brentU M j = -(2 : K) • Theta M j := by
      funext t
      by_cases ht : t ∈ Yset M
      · simp [hY ht, theta_Y_zero M hs j.2 ht]
      · have hO := omega_of_not_Y M hs ht
        have h := quadratic_coupling M hs x hO
        simp only [hrow _ hO, mul_zero, Finset.sum_const_zero] at h
        change brentU M j t = -(2 : K) * Theta M j t
        linear_combination -h
    have hK : brentU M j ∈ Kprime M := (Submodule.mem_inf.mp (brent_pair_mem M hs j)).1.1
    have hZ : brentU M j ∈ Z M := by
      rw [hEq]
      exact (Z M).smul_mem _ ⟨j, j.2, rfl⟩
    have hu := Submodule.disjoint_def.mp (decomp_gen M hs).2.2.2.2.1 (brentU M j) hZ hK
    have hTheta : Theta M j = 0 := by
      funext t
      have he := congrFun (hEq.symm.trans hu) t
      exact (mul_eq_zero.mp he).resolve_left (neg_ne_zero.mpr hTwo)
    have hj0 := theta_inj_zero M hs j.2 hTheta
    have hrows (i : Fin 3) : rowHE M hs (symmSix M x.1 i) = 0 :=
      Subtype.ext (congrFun hj0 i)
    have hzero (i a : Fin 3) : symmSix M x.1 i a = 0 := by
      let row : Fin 3 → V := fun b => heInAmbient M (symmSix M x.1 i b)
      have hsum : ∑ b, aVec M b * row b = 0 := (qRows_apply M hs x.1 i).symm.trans (congrFun hj0 i)
      rw [Fin.sum_univ_three, decomp_aVec_zero M hs, one_mul] at hsum
      have hjr : row ∈ J30 M := (mem_J30 M).mpr
        ⟨fun b => famV0_f0N_le_J M (symmSix M x.1 i b).1.2, hsum⟩
      have hz : Theta M row = 0 := by
        funext t
        by_cases ht : t ∈ Yset M
        · exact theta_Y_zero M hs hjr ht
        · have ho := omega_of_not_Y M hs ht
          have h := row_error_identity M hs (symmSix M x.1 i) ho
          rw [hrows i, map_zero, Pi.zero_apply, zero_add, hrow i ho] at h
          exact h
      exact Subtype.ext (Subtype.ext (congrFun (theta_inj_zero M hs hjr hz) a))
    have h00 := hzero 0 0
    have h01 := hzero 0 1
    have h02 := hzero 0 2
    have h11 := hzero 1 1
    have h12 := hzero 1 2
    have h22 := hzero 2 2
    simp only [symmSix_apply, Matrix.cons_val_zero] at h00 h01 h02 h11 h12 h22
    apply Subtype.ext
    funext i
    fin_cases i
    · exact (smul_eq_zero.mp h00).resolve_left hTwo
    · exact h01
    · exact h02
    · exact (smul_eq_zero.mp h11).resolve_left hTwo
    · exact h12
    · exact (smul_eq_zero.mp h22).resolve_left hTwo
  intro x y he
  have hw := hz (x + (-1 : K) • y) (by rw [map_add, map_smul, he, neg_one_smul, add_neg_cancel])
  apply Subtype.ext
  funext i
  apply Subtype.ext
  apply Subtype.ext
  have hi : heInAmbient M (x.1 i + (-1 : K) • y.1 i) = 0 :=
    congrArg (fun w : K2 M => heInAmbient M (w.1 i)) hw
  rw [map_add, map_smul, neg_one_smul, ← sub_eq_add_neg] at hi
  exact sub_eq_zero.mp hi

/-- T-42, Q18. The rank budget for quadratic relations on H_e. -/
theorem quadratic_kernel_bound (hs : Scaled M) (hTwo : (2 : K) ≠ 0) :
    finrank K (K2 M) ≤ qY M + 3 * finrank K (EE M) := by
  let EΩ := (EE M).map (onSet (Om M))
  let EY := LinearMap.range ((onSet (Yset M)).comp (brentU M))
  let f := quadraticWitness M hs
  let rows : K2 M →ₗ[K] (Fin 3 → EΩ) := LinearMap.pi fun i =>
    (((LinearMap.proj i).comp (LinearMap.fst K (Fin 3 → V) V)).comp f).codRestrict EΩ
      (fun x => ⟨_, row_error_mem M (symmSix M x.1 i), rfl⟩)
  let err : K2 M →ₗ[K] EY :=
    ((LinearMap.snd K (Fin 3 → V) V).comp f).codRestrict EY
      (fun x => ⟨qSyzygy M hs x, rfl⟩)
  have hinj : Function.Injective (rows.prod err) := by
    intro x y he
    apply quadratic_witness_injective M hs hTwo
    exact Prod.ext (funext fun i => congrArg (fun z : (Fin 3 → EΩ) × EY => (z.1 i : V)) he)
      (congrArg (fun z : (Fin 3 → EΩ) × EY => (z.2 : V)) he)
  have hdim := LinearMap.finrank_le_finrank_of_injective hinj
  rw [Module.finrank_prod, Module.finrank_pi_fintype] at hdim
  simp only [Finset.sum_const, Finset.card_univ, Fintype.card_fin, smul_eq_mul] at hdim
  have he : finrank K EΩ ≤ finrank K (EE M) := Submodule.finrank_map_le _ _
  change finrank K (K2 M) ≤ finrank K EY + 3 * finrank K (EE M)
  omega

private theorem directional_G_on_H (hs : Scaled M) (l : Fin 2 → K) (h : H M) :
    Gmap M (directionalOnH M l h) =
      cLam M l * (R328.piN M h + bVec M 0 * (h : V)) :=
  (directional_d2 M hs l (Submodule.inclusion (f0N_le_HLambda M l) h)).2

private theorem directional_zero_iff (hs : Scaled M) (l : Fin 2 → K)
    (hnz : ∀ t ∈ Om M, cLam M l t ≠ 0) (h : H M) :
    directionalOnH M l h = 0 ↔ uOnH M l h = 0 ∧ psi M h = 0 := by
  let w := R328.piN M h + bVec M 0 * (h : V)
  have hg := directional_G_on_H M hs l h
  change _ = cLam M l * w at hg
  constructor
  · intro hx
    refine ⟨congrArg Prod.fst hx, ?_⟩
    rw [hx, map_zero] at hg
    funext t
    change onSet (Om M) w t = 0
    rw [onSet_apply]
    split_ifs with ht
    · exact (mul_eq_zero.mp (congrFun hg.symm t)).resolve_left (hnz t ht)
    · rfl
  · rintro ⟨hu, hpsi⟩
    have hz : cLam M l * w = 0 := by
      funext t
      by_cases ht : t ∈ Om M
      · have ht' := congrFun hpsi t
        change onSet (Om M) w t = (0 : V) t at ht'
        rw [onSet_apply, ite_eq_left ht, Pi.zero_apply] at ht'
        change cLam M l t * w t = 0
        rw [ht', mul_zero]
      · have hy := Y_of_not_Omega M hs ht
        simp [cLam, Pi.add_apply, Pi.mul_apply, Pi.smul_apply, c_zero_on_Y' M hs hy]
    rw [hz, R328.Gmap_apply] at hg
    change (directionalOnH M l h).1 = 0 at hu
    rw [hu, mul_zero, zero_sub, neg_eq_zero] at hg
    exact Prod.ext hu hg

/-- T-43, L5. The first directional error on H_e and the defect map share H. -/
theorem rank_directional_H_eq (hs : Scaled M) (l : Fin 2 → K)
    (hnz : ∀ t ∈ Om M, cLam M l t ≠ 0) :
    bE M + rE M l = finrank K (LinearMap.range (directionalOnH M l)) := by
  have he : LinearMap.ker (directionalOnH M l) =
      (LinearMap.ker (uOnHE M l)).map (HE M).subtype := by
    apply le_antisymm
    · intro h hh
      obtain ⟨hu, hp⟩ := (directional_zero_iff M hs l hnz h).mp hh
      exact ⟨⟨h, hp⟩, hu, rfl⟩
    · rintro _ ⟨h, hh, rfl⟩
      exact (directional_zero_iff M hs l hnz h.1).mpr ⟨hh, h.2⟩
  have h := LinearMap.finrank_range_add_finrank_ker (directionalOnH M l)
  have hp := LinearMap.finrank_range_add_finrank_ker (psi M)
  have hu := LinearMap.finrank_range_add_finrank_ker (K := K) («V» := ↥(HE M)) (V₂ := V) (uOnHE M l)
  rw [he, Submodule.finrank_map_subtype_eq] at h
  change bE M + finrank K (HE M) = finrank K (H M) at hp
  change rE M l + _ = finrank K (HE M) at hu
  omega

private theorem ker_Y_eq_support (hs : Scaled M) :
    LinearMap.ker (onSet (Yset M) : V →ₗ[K] V) = KOn (Om M) := by
  apply le_antisymm
  · intro w hw
    apply mem_KOn.mpr
    intro t ht
    have he := congrFun (LinearMap.mem_ker.mp hw) t
    simpa [onSet_apply, Y_of_not_Omega M hs ht] using he
  · intro w hw
    apply LinearMap.mem_ker.mpr
    funext t
    rw [onSet_apply]
    split_ifs with ht
    · have hnot : t ∉ Om M := by
        intro h
        have h1 := satzG_mem_Yset.mp ht
        have h2 := satzG_mem_Om.mp h
        omega
      exact mem_KOn.mp hw t hnot
    · rfl

/-- T-44, Q19. The first error supported on Ω has dimension ε - ν. -/
theorem directional_omega_rank (hs : Scaled M) (l : Fin 2 → K) :
    finrank K ↥(LinearMap.range (directionalU M l) ⊓ Usp M) = epsilon M l - nu M l := by
  let E := LinearMap.range (directionalU M l)
  have hE : E ≤ Kprime M := by
    rintro _ ⟨h, rfl⟩
    exact (Submodule.mem_inf.mp (directional_d2 M hs l h).1).1.1
  have hinf : E ⊓ Usp M = E ⊓ KOn (Om M) := by
    change E ⊓ (Kprime M ⊓ KOn (Om M)) = _
    rw [← inf_assoc, inf_eq_left.mpr hE]
  have hr := YangN3Teil3.finrank_map_add_finrank_inf_ker (onSet (Yset M)) E
  rw [ker_Y_eq_support M hs, ← hinf] at hr
  have hn : nu M l = finrank K (E.map (onSet (Yset M))) := by
    rw [nu, LinearMap.range_comp]
  change finrank K ↥(E ⊓ Usp M) = finrank K E - nu M l
  omega

section Moving

variable {k : Type u} [Field k] {alg : BilinearAlgorithm k 3 2 m r}
variable {N : BilinearAlgorithm (RatFunc k) 3 2 m r}

/-- T-45, Q19. The rank on Y is unavailable to the second directional error. -/
theorem moving_joint_budget (hm : Moves alg N) (hs : Scaled N) (hTwo : (2 : RatFunc k) ≠ 0)
    (l : Fin 2 → k) (hnz : ∀ t ∈ Om N, cLam N (liftDirection l) t ≠ 0) :
    bE N + rE N (liftDirection l) ≤ 2 * epsilon N (liftDirection l) - nu N (liftDirection l) := by
  let L := liftDirection l
  have h := (moving_direction_pair_bound hm hs hTwo l).1
  rw [directional_omega_rank N hs] at h
  have hr : finrank (RatFunc k) (LinearMap.range (directionalOnH N L)) ≤
      finrank (RatFunc k) (LinearMap.range (directionalF N L)) :=
    Submodule.finrank_mono (LinearMap.range_comp_le_range _ _)
  have hν : nu N L ≤ epsilon N L := by
    rw [nu, LinearMap.range_comp, epsilon]
    exact Submodule.finrank_map_le _ _
  have hF := rank_directional_H_eq N hs L hnz
  change bE N + rE N L ≤ 2 * epsilon N L - nu N L
  change finrank (RatFunc k) (LinearMap.range (directionalF N L)) ≤
    epsilon N L + (epsilon N L - nu N L) at h
  omega

end Moving

/-- The directional pencil conditions on the fixed domains H_e and H. -/
def GoodDirection (l : Fin 2 → K) : Prop :=
  (∀ t ∈ Om M, cLam M l t ≠ 0) ∧
  (∀ i : Fin 2, rE M (direction i) ≤ rE M l) ∧
  ∀ i : Fin 2, finrank K (LinearMap.range ((onSet (Yset M)).comp (uOnH M (direction i)))) ≤
    finrank K (LinearMap.range ((onSet (Yset M)).comp (uOnH M l)))

/-- T-46. The common space E_e has dimension at most twice the generic rank. -/
theorem rank_EE_le (l : Fin 2 → K) (hgood : GoodDirection M l) :
    finrank K (EE M) ≤ 2 * rE M l := by
  have h := Submodule.finrank_add_le_finrank_add_finrank
    (LinearMap.range (uOnHE M (direction 0))) (LinearMap.range (uOnHE M (direction 1)))
  change finrank K (EE M) ≤ rE M (direction 0) + rE M (direction 1) at h
  have h₀ := hgood.2.1 0
  have h₁ := hgood.2.1 1
  omega

def koszulOnH : cube (H M) →ₗ[K] J30 M :=
  ((delta M).domRestrict (cube (H M))).codRestrict (J30 M) fun h =>
    (mem_J30 M).mpr ⟨mem_cube.mp ((delta_props M h.1).2.2.2 h.2),
      by have hzero := (delta_props M h.1).1; rwa [syzMap_apply] at hzero⟩

private def cubeHCoordinate (h : cube (H M)) (i : Fin 3) : H M := ⟨h.1 i, mem_cube.mp h.2 i⟩

private theorem koszul_first_error (hs : Scaled M) (h : cube (H M)) :
    brentU M (koszulOnH M h) =
      uOnH M (direction 0) (cubeHCoordinate M h 0) + uOnH M (direction 1) (cubeHCoordinate M h 1) +
        aVec M 1 * uOnH M (direction 1) (cubeHCoordinate M h 2) -
          aVec M 2 * uOnH M (direction 0) (cubeHCoordinate M h 2) := by
  let j := koszulOnH M h
  let w := cubeHCoordinate M h
  have hj₀ : (j : Fin 3 → V) 0 = aVec M 1 * (w 0 : V) + aVec M 2 * (w 1 : V) := by
    change delta M h.1 0 = _
    rw [delta_apply]
    rfl
  have hj₁ : (j : Fin 3 → V) 1 = -(w 0 : V) + aVec M 2 * (w 2 : V) := by
    change delta M h.1 1 = _
    rw [delta_apply]
    rfl
  have hj₂ : (j : Fin 3 → V) 2 = -(w 1 : V) - aVec M 1 * (w 2 : V) := by
    change delta M h.1 2 = _
    rw [delta_apply]
    rfl
  have hp₀ : piSyzygy M 0 j = R328.piNl M (direction 0) (w 0) + R328.piNl M (direction 1) (w 1) := by
    rw [← pi_alpha M hs 0, ← pi_alpha M hs 1, ← map_add]
    apply congrArg (piJ M) (Subtype.ext ?_)
    exact hj₀
  have hp₁ : piSyzygy M 1 j = -R328.piN M (w 0) + R328.piNl M (direction 1) (w 2) := by
    rw [← pi_alpha M hs 1, R328.piN_apply, ← map_neg, ← map_add]
    apply congrArg (piJ M) (Subtype.ext ?_)
    exact hj₁
  have hp₂ : piSyzygy M 2 j = -R328.piN M (w 1) - R328.piNl M (direction 0) (w 2) := by
    rw [← pi_alpha M hs 0, R328.piN_apply, ← map_neg, ← map_sub]
    apply congrArg (piJ M) (Subtype.ext ?_)
    exact hj₂
  change brentU M j = uOnH M (direction 0) (w 0) + uOnH M (direction 1) (w 1) +
    aVec M 1 * uOnH M (direction 1) (w 2) - aVec M 2 * uOnH M (direction 0) (w 2)
  rw [brentU_apply, Theta_apply, Fin.sum_univ_three, Fin.sum_univ_three,
    hp₀, hp₁, hp₂, hj₀, hj₁, hj₂, decomp_aVec_zero M hs, one_mul]
  simp only [uOnH_formula, direction_alpha, direction_c, Fin.succ_zero_eq_one,
    show (1 : Fin 2).succ = (2 : Fin 3) from rfl, cVec]
  ring

private theorem onSet_mul_right (I : Finset (Fin r)) (a w : V) :
    onSet I (a * w) = a * onSet I w := by
  funext t
  by_cases ht : t ∈ I <;> simp [onSet_apply, ht, Pi.mul_apply]

/-- T-47, Q20. The remaining syzygies contribute at most h_* to the first error on Y. -/
theorem Y_error_bound (hs : Scaled M) (l : Fin 2 → K) (hgood : GoodDirection M l) :
    (qY M : ℤ) ≤ 4 * (nu M l : ℤ) + hStar M := by
  let R : V →ₗ[K] V := onSet (Yset M)
  let A (i : Fin 2) := LinearMap.range (R.comp (uOnH M (direction i)))
  let f := R.comp (brentU M)
  let L := LinearMap.range (koszulOnH M)
  let B₁ := (A 1).map (LinearMap.mulLeft K (aVec M 1))
  let B₂ := (A 0).map (LinearMap.mulLeft K (aVec M 2))
  have hA (i : Fin 2) : finrank K (A i) ≤ nu M l := by
    have hc : LinearMap.range (R.comp (uOnH M l)) ≤
        LinearMap.range (R.comp (directionalU M l)) := by
      change LinearMap.range (R.comp ((directionalU M l).comp
        (Submodule.inclusion (f0N_le_HLambda M l)))) ≤ _
      rw [← LinearMap.comp_assoc]
      exact LinearMap.range_comp_le_range _ _
    exact (hgood.2.2 i).trans (Submodule.finrank_mono hc)
  have hC : L.map f ≤ A 0 ⊔ A 1 ⊔ B₁ ⊔ B₂ := by
    rintro _ ⟨_, ⟨h, rfl⟩, rfl⟩
    change R (brentU M (koszulOnH M h)) ∈ _
    rw [koszul_first_error M hs h, map_sub, map_add, map_add]
    simp only [R, onSet_mul_right]
    have hx₀ (x : H M) : R (uOnH M (direction 0) x) ∈ A 0 :=
      LinearMap.mem_range_self (R.comp (uOnH M (direction 0))) x
    have hx₁ (x : H M) : R (uOnH M (direction 1) x) ∈ A 1 :=
      LinearMap.mem_range_self (R.comp (uOnH M (direction 1))) x
    have h₁ : aVec M 1 * R (uOnH M (direction 1) (cubeHCoordinate M h 2)) ∈ B₁ :=
      ⟨_, hx₁ _, rfl⟩
    have h₂ : aVec M 2 * R (uOnH M (direction 0) (cubeHCoordinate M h 2)) ∈ B₂ :=
      ⟨_, hx₀ _, rfl⟩
    exact (A 0 ⊔ A 1 ⊔ B₁ ⊔ B₂).sub_mem
      (Submodule.mem_sup_left (Submodule.add_mem_sup (Submodule.add_mem_sup (hx₀ _) (hx₁ _)) h₁))
      (Submodule.mem_sup_right h₂)
  have hCdim := Submodule.finrank_mono hC
  have hC₁ := Submodule.finrank_add_le_finrank_add_finrank (A 0) (A 1)
  have hC₂ := Submodule.finrank_add_le_finrank_add_finrank (A 0 ⊔ A 1) B₁
  have hC₃ := Submodule.finrank_add_le_finrank_add_finrank (A 0 ⊔ A 1 ⊔ B₁) B₂
  have hB₁ : finrank K B₁ ≤ finrank K (A 1) := Submodule.finrank_map_le _ _
  have hB₂ : finrank K B₂ ≤ finrank K (A 0) := Submodule.finrank_map_le _ _
  have hker : LinearMap.ker (koszulOnH M) =
      LinearMap.ker ((delta M).domRestrict (cube (H M))) := by
    ext x
    simp only [LinearMap.mem_ker]
    exact ⟨fun h => congrArg Subtype.val h, fun h => Subtype.ext h⟩
  have hK := LinearMap.finrank_range_add_finrank_ker (koszulOnH M)
  rw [hker] at hK
  change finrank K L + _ = _ at hK
  have hKD := famV0_finrank_ker_le M
  have hCube := famV0_finrank_cube_ge (H M)
  have hrL := YangN3Teil3.finrank_map_add_finrank_inf_ker f L
  have hr := LinearMap.finrank_range_add_finrank_ker f
  have hk := Submodule.finrank_mono (inf_le_right : L ⊓ LinearMap.ker f ≤ _)
  have h0 := hA 0
  have h1 := hA 1
  change (finrank K (LinearMap.range f) : ℤ) ≤ _
  unfold hStar ρ n s
  change 3 * finrank K (H M) ≤ _ at hCube
  omega

private theorem uOnH_pencil (t : K) :
    uOnH M ![1, t] = uOnH M (direction 0) + t • uOnH M (direction 1) := by
  apply LinearMap.ext
  intro h
  have hp : R328.piNl M ![1, t] h =
      R328.piNl M (direction 0) h + t • R328.piNl M (direction 1) h := by
    rw [R328.piNl_apply, R328.piNl_apply, R328.piNl_apply, ← map_smul, ← map_add]
    apply congrArg (piJ M)
    apply Subtype.ext
    change lVec M ![1, t] * (h : V) =
      lVec M (direction 0) * (h : V) + t • (lVec M (direction 1) * (h : V))
    rw [direction_alpha, direction_alpha]
    simp [lVec, add_mul]
  simp only [LinearMap.add_apply, LinearMap.smul_apply, uOnH_formula, hp]
  funext i
  simp [direction, lVec, cLam, Pi.mul_apply, Pi.add_apply, Pi.sub_apply, Pi.smul_apply, smul_eq_mul]
  ring

private theorem uOnHE_pencil (t : K) :
    uOnHE M ![1, t] = uOnHE M (direction 0) + t • uOnHE M (direction 1) := by
  apply LinearMap.ext
  intro h
  exact LinearMap.congr_fun (uOnH_pencil M t) h.1

section Pencil

variable {F A B : Type u} [Field F] [AddCommGroup A] [Module F A]
  [AddCommGroup B] [Module F B] [FiniteDimensional F B]

private theorem second_rank_polynomial (f g : A →ₗ[F] B) :
    ∃ p : Polynomial F, p ≠ 0 ∧ ∀ t, p.eval t ≠ 0 →
      finrank F (LinearMap.range g) ≤ finrank F (LinearMap.range (f + t • g)) := by
  let R := LinearMap.range g
  obtain ⟨j, hj⟩ := g.rangeRestrict.exists_rightInverse_of_surjective g.range_rangeRestrict
  obtain ⟨q, hq⟩ := R.subtype.exists_leftInverse_of_injective
    (LinearMap.ker_eq_bot.mpr Subtype.val_injective)
  let c : Module.End F R := (q.comp f).comp j
  have hgj : g.comp j = R.subtype := by
    apply LinearMap.ext
    intro x
    exact congrArg Subtype.val (LinearMap.congr_fun hj x)
  refine ⟨(-c).charpoly, (LinearMap.charpoly_monic (-c)).ne_zero, ?_⟩
  intro t ht
  let a := f + t • g
  let b := (q.comp a).comp j
  have hb : b = algebraMap F (Module.End F R) t - (-c) := by
    apply LinearMap.ext
    intro x
    have hgx : q (g (j x)) = x := LinearMap.congr_fun
      (show q.comp (g.comp j) = LinearMap.id by rw [hgj, hq]) x
    simp [b, a, c, Algebra.algebraMap_eq_smul_one, hgx, add_comm]
  rw [LinearMap.eval_charpoly, ← hb] at ht
  have hbi : Function.Injective b :=
    LinearMap.ker_eq_bot.mp (not_ne_iff.mp (fun h => ht (LinearMap.det_eq_zero_iff_ker_ne_bot.mpr h)))
  have hi : Function.Injective (a.comp j) := by
    intro x y he
    exact hbi (congrArg q he)
  rw [← LinearMap.finrank_range_of_inj hi]
  exact Submodule.finrank_mono (LinearMap.range_comp_le_range _ _)

variable {k : Type u} [Field k] [Algebra k F]

private theorem finite_bad_second (f g : A →ₗ[F] B) :
    { t : k | ¬finrank F (LinearMap.range g) ≤
      finrank F (LinearMap.range (f + (algebraMap k F t) • g)) }.Finite := by
  obtain ⟨p, hp, hgood⟩ := second_rank_polynomial f g
  refine ((Polynomial.finite_setOfPred_isRoot hp).preimage
    (RingHom.injective (algebraMap k F)).injOn).subset ?_
  intro t ht
  by_contra ht'
  exact ht (hgood _ ht')

private theorem finite_bad_pencil (f g : A →ₗ[F] B) :
    { t : k | ¬ (finrank F (LinearMap.range f) ≤
      finrank F (LinearMap.range (f + (algebraMap k F t) • g)) ∧
      finrank F (LinearMap.range g) ≤ finrank F (LinearMap.range (f + (algebraMap k F t) • g))) }.Finite := by
  let B₁ : Set k := { t | ¬finrank F (LinearMap.range f) ≤
      finrank F (LinearMap.range (g + (algebraMap k F t) • f)) }
  let B₂ : Set k := { t | ¬finrank F (LinearMap.range g) ≤
      finrank F (LinearMap.range (f + (algebraMap k F t) • g)) }
  have hb₁ : B₁.Finite := finite_bad_second g f
  have hb₂ : B₂.Finite := finite_bad_second f g
  refine (((Set.finite_singleton (0 : k)).union (hb₁.preimage inv_injective.injOn)).union hb₂).subset ?_
  intro t ht
  by_contra hbad
  have ht0 : t ≠ 0 := fun h => hbad (Or.inl (Or.inl h))
  have ha0 : algebraMap k F t ≠ 0 := (map_ne_zero (algebraMap k F)).mpr ht0
  have hf : finrank F (LinearMap.range f) ≤
      finrank F (LinearMap.range (g + (algebraMap k F t⁻¹) • f)) :=
    Decidable.not_not.mp (fun h => hbad (Or.inl (Or.inr h)))
  have hg : finrank F (LinearMap.range g) ≤
      finrank F (LinearMap.range (f + (algebraMap k F t) • g)) :=
    Decidable.not_not.mp (fun h => hbad (Or.inr h))
  have ha : (algebraMap k F t) • (g + (algebraMap k F t⁻¹) • f) =
      f + (algebraMap k F t) • g := by
    rw [smul_add, smul_smul, ← map_mul, mul_inv_cancel₀ ht0, map_one, one_smul, add_comm]
  have hr := LinearMap.range_smul (g + (algebraMap k F t⁻¹) • f) _ ha0
  rw [ha] at hr
  exact ht ⟨by rwa [← hr] at hf, hg⟩

end Pencil

private theorem finite_bad_coset {k : Type u} [Field k] [Algebra k K] (hs : Scaled M)
    (i : ↥(Om M)) : { t : k | cLam M ![1, algebraMap k K t] i = 0 }.Finite := by
  have he (t : k) : cLam M ![1, algebraMap k K t] i =
      cVec M 1 i + algebraMap k K t * cVec M 2 i := by
    change (1 : K) * cVec M 1 i + algebraMap k K t * cVec M 2 i = _
    rw [one_mul]
  by_cases h : cVec M 2 i = 0
  · have hn : cVec M 1 i ≠ 0 := by
      intro h1
      have hY := ((scaled_basics_gen M hs).2.2.2.2 i).mpr ⟨h1, h⟩
      have hO := satzG_mem_Om.mp i.2
      omega
    refine Set.finite_empty.subset ?_
    intro t ht
    change cLam M ![1, algebraMap k K t] i = 0 at ht
    exact (hn (by simpa only [he, h, mul_zero, add_zero] using ht)).elim
  · refine ((Set.finite_singleton (-cVec M 1 i / cVec M 2 i)).preimage
      (RingHom.injective (algebraMap k K)).injOn).subset ?_
    intro t ht
    change algebraMap k K t = _
    apply (eq_div_iff h).mpr
    change cLam M ![1, algebraMap k K t] i = 0 at ht
    rw [he] at ht
    linear_combination ht

section JointPencils

variable {F A B C : Type u} [Field F] [AddCommGroup A] [Module F A]
  [AddCommGroup B] [Module F B] [AddCommGroup C] [Module F C] [FiniteDimensional F C]

private def pencilRanks (f g : A →ₗ[F] C) (t : F) : Prop :=
  finrank F (LinearMap.range f) ≤ finrank F (LinearMap.range (f + t • g)) ∧
  finrank F (LinearMap.range g) ≤ finrank F (LinearMap.range (f + t • g))

private theorem choose_pencils {k : Type u} [Field k] [Infinite k] [Algebra k F]
    (f g : A →ₗ[F] C) (f' g' : B →ₗ[F] C)
    (Zbad : Set k) (hZ : Zbad.Finite) :
    ∃ t : k, t ∉ Zbad ∧ pencilRanks f g (algebraMap k F t) ∧
      pencilRanks f' g' (algebraMap k F t) := by
  classical
  let D : Set k := {t | ¬pencilRanks f g (algebraMap k F t)}
  let E : Set k := {t | ¬pencilRanks f' g' (algebraMap k F t)}
  let bad : Set k := Zbad ∪ D ∪ E
  have hD : D.Finite := finite_bad_pencil f g
  have hE : E.Finite := finite_bad_pencil f' g'
  have hb : bad.Finite := (hZ.union hD).union hE
  have hn : bad ≠ Set.univ := by
    intro he
    exact Set.infinite_univ.not_finite (he ▸ hb)
  obtain ⟨t, ht⟩ := Set.nonempty_compl.mpr hn
  change t ∉ bad at ht
  have h₀ : t ∉ Zbad := fun h => ht (Or.inl (Or.inl h))
  have h₁ : t ∉ D := fun h => ht (Or.inl (Or.inr h))
  have h₂ : t ∉ E := fun h => ht (Or.inr h)
  exact ⟨t, h₀, not_not.mp h₁, not_not.mp h₂⟩

end JointPencils

/-- T-48. One constant satisfies the nonvanishing and both generic rank conditions. -/
theorem exists_good_direction {k : Type u} [Field k] [Infinite k] [Algebra k K] (hs : Scaled M) :
    ∃ t : k, GoodDirection M ![1, algebraMap k K t] := by
  classical
  let f (i : Fin 2) : HE M →ₗ[K] V := uOnHE M (direction i)
  let y (i : Fin 2) : H M →ₗ[K] V := (onSet (Yset M)).comp (uOnH M (direction i))
  let C (i : ↥(Om M)) : Set k := {t | cLam M ![1, algebraMap k K t] i = 0}
  have hC : (⋃ i, C i).Finite := Set.finite_iUnion (f := C) (finite_bad_coset M hs)
  obtain ⟨t, ht, hD, hE⟩ := choose_pencils (k := k) (F := K)
    (A := ↥(HE M)) (B := ↥(H M)) (C := V) (f 0) (f 1) (y 0) (y 1) _ hC
  have hy : (onSet (Yset M)).comp (uOnH M ![1, algebraMap k K t]) =
      y 0 + (algebraMap k K t) • y 1 := by
    rw [uOnH_pencil, LinearMap.comp_add, LinearMap.comp_smul]
  refine ⟨t, ?_, ?_, ?_⟩
  · intro i hi h
    exact ht (Set.mem_iUnion.mpr ⟨⟨i, hi⟩, h⟩)
  · intro i
    unfold rE
    rw [uOnHE_pencil]
    fin_cases i
    · exact hD.1
    · exact hD.2
  · intro i
    rw [hy]
    fin_cases i
    · exact hE.1
    · exact hE.2

#print axioms quadratic_target_bound
#print axioms quadratic_witness_injective
#print axioms quadratic_kernel_bound
#print axioms rank_directional_H_eq
#print axioms directional_omega_rank
#print axioms moving_joint_budget
#print axioms rank_EE_le
#print axioms Y_error_bound
#print axioms exists_good_direction
#print axioms a_mul_H_mem_J

end YangBounds.Slope.Brent
