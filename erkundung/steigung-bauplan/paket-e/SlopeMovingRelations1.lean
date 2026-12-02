module

public import YangBounds.SlopePolynomial
public import YangBounds.SlopeFrame
public import YangBounds.SlopeErrorSpace

@[expose] public section

/-! # Relations and their first derivatives in the moving frame -/

noncomputable section

namespace YangBounds.Slope

open Polynomial S4BedingterAusschluss K327 R328 Module
open Fam (V0)
open S8 (f0N)
open scoped BigOperators

universe u

variable {k : Type u} [Field k] {m r : ℕ}

local notation "F" => RatFunc k
local notation "Coefficients" => (Fin m → F)

variable {alg : BilinearAlgorithm k 3 2 m r}

/-- The affine alpha polynomial over the original field. -/
def alphaPolynomial (alg : BilinearAlgorithm k 3 2 m r) (i : Fin 3) (t : Fin r) :
    Polynomial k :=
  aff (aVec alg i t) (bVec alg i t)

/-- The affine beta coefficient over the original field. -/
def betaPolynomial (alg : BilinearAlgorithm k 3 2 m r) (j : Fin m) (t : Fin r) :
    Polynomial k :=
  aff (qVec alg j t) (-(pVec alg j t))

/-- The alpha multiplier of a relation over the rational function field. -/
def relationAlpha (alg : BilinearAlgorithm k 3 2 m r) (i : Fin 3) (t : Fin r) :
    Polynomial F :=
  (alphaPolynomial alg i t).map (algebraMap k F)

/-- The polynomial `Q_X H` over the rational function field. -/
def relationBeta (alg : BilinearAlgorithm k 3 2 m r) (H : Coefficients) (t : Fin r) :
    Polynomial F :=
  relationPolynomial (fun j => betaPolynomial alg j t) H

/-- The relation in direction `i.succ`, as a polynomial at each output coordinate. -/
def R (alg : BilinearAlgorithm k 3 2 m r) (i : Fin 2) (H K : Coefficients) :
    Fin r → Polynomial F :=
  fun t => relationAlpha alg 0 t * relationBeta alg K t -
    relationAlpha alg i.succ t * relationBeta alg H t

/-- The ordinary jets in the polynomial variable, evaluated at the moving parameter. -/
def relationJet (alg : BilinearAlgorithm k 3 2 m r) (i : Fin 2) (j : ℕ)
    (H K : Coefficients) : Fin r → F :=
  fun t => jet (z k) j (R alg i H K t)

/-- Both the value and the first partial derivative of a relation vanish. -/
def ZeroFirstJets (alg : BilinearAlgorithm k 3 2 m r) (i : Fin 2) (H K : Coefficients) :
    Prop :=
  relationJet alg i 0 H K = 0 ∧ relationJet alg i 1 H K = 0

private theorem alpha_eq_aff (alg : BilinearAlgorithm k 3 2 m r) (i : Fin 3) (t : Fin r) :
    relationAlpha alg i t = aff (Acoeff alg i t) (Bcoeff alg i t) := by
  simp [relationAlpha, alphaPolynomial, aff, Acoeff, Bcoeff]

private theorem beta_eq_aff (alg : BilinearAlgorithm k 3 2 m r) (H : Coefficients) (t : Fin r) :
    relationBeta alg H t =
      aff ((Fintype.linearCombination F (qCoeff alg)) H t) (-pLinear alg H t) := by
  have hterm (j : Fin m) :
      (betaPolynomial alg j t).map (algebraMap k F) * C (H j) =
        C (H j * qCoeff alg j t) + C (-(H j * pCoeff alg j t)) * X := by
    rw [betaPolynomial, aff, Polynomial.map_add, Polynomial.map_mul, map_C, map_C, map_X]
    simp only [map_mul, map_neg, qCoeff, pCoeff]
    ring
  simp only [relationBeta, relationPolynomial, hterm, Finset.sum_add_distrib, ← Finset.sum_mul,
    ← map_sum, ← Finset.sum_neg_distrib, aff, pLinear,
    Fintype.linearCombination_apply, Finset.sum_apply, Pi.smul_apply, smul_eq_mul]

private theorem natDegree_aff_le (a b : F) : (aff a b).natDegree ≤ 1 := by
  unfold aff
  calc
    _ ≤ max (C a).natDegree (C b * X).natDegree := natDegree_add_le _ _
    _ ≤ 1 := max_le (by simp) (natDegree_mul_le.trans (by simp))

private theorem alpha_eval (alg : BilinearAlgorithm k 3 2 m r) (i : Fin 3) (t : Fin r) :
    (relationAlpha alg i t).eval (z k) = shearedA alg i t := by
  simp only [alpha_eq_aff, aff, eval_add, eval_mul, eval_C, eval_X, shearedA]
  ring

private theorem beta_eval (alg : BilinearAlgorithm k 3 2 m r) (H : Coefficients) (t : Fin r) :
    (relationBeta alg H t).eval (z k) = Q alg H t := by
  rw [beta_eq_aff]
  simp only [aff, eval_add, eval_mul, eval_C, eval_X, Q, LinearMap.sub_apply,
    LinearMap.smul_apply, Pi.sub_apply, Pi.smul_apply, smul_eq_mul]
  ring

private theorem alpha_derivative (alg : BilinearAlgorithm k 3 2 m r) (i : Fin 3) (t : Fin r) :
    (relationAlpha alg i t).derivative = C (Bcoeff alg i t) := by
  simp [alpha_eq_aff, aff, derivative_mul]

private theorem beta_derivative (alg : BilinearAlgorithm k 3 2 m r) (H : Coefficients)
    (t : Fin r) : (relationBeta alg H t).derivative = C (-pLinear alg H t) := by
  simp [beta_eq_aff, aff, derivative_mul]

private theorem relationJet_zero_apply (i : Fin 2) (H K : Coefficients) (t : Fin r) :
    relationJet alg i 0 H K t =
      shearedA alg 0 t * Q alg K t - shearedA alg i.succ t * Q alg H t := by
  simp only [relationJet, jet, R, eval_sub, eval_mul, alpha_eval, beta_eval]

private theorem relationJet_one_apply (i : Fin 2) (H K : Coefficients) (t : Fin r) :
    relationJet alg i 1 H K t =
      Bcoeff alg 0 t * Q alg K t - shearedA alg 0 t * pLinear alg K t -
        Bcoeff alg i.succ t * Q alg H t + shearedA alg i.succ t * pLinear alg H t := by
  simp only [relationJet, jet, R, derivative_sub, derivative_mul, alpha_derivative,
    beta_derivative, eval_sub, eval_add, eval_mul, eval_C, alpha_eval, beta_eval]
  ring

variable {M : BilinearAlgorithm (RatFunc k) 3 2 m r}

private theorem direction_a (i : Fin 2) : lVec M (direction i) = aVec M i.succ := by
  fin_cases i <;> simp [direction, lVec]

private theorem direction_c (i : Fin 2) : cLam M (direction i) = c M i.succ := by
  fin_cases i <;> simp [direction, cLam]

/-- S-14. Degree, value and first partial derivative of a moving relation. -/
theorem relation_jets (hm : Moves alg M) (i : Fin 2) (H K : Coefficients) :
    (∀ t, (R alg i H K t).natDegree ≤ 2) ∧
      (relationJet alg i 0 H K = 0 ↔ Q alg K = aVec M i.succ * Q alg H) ∧
      (∀ hD : Q alg H ∈ f0N M, relationJet alg i 0 H K = 0 →
        relationJet alg i 1 H K = -shearedA alg 0 * errorMap M i ⟨Q alg H, hD⟩) := by
  have hAlpha (a : Fin 3) (t : Fin r) :
      shearedA alg 0 t * aVec M a t = shearedA alg a t := by
    rw [hm.a_eq, mul_comm]
    exact div_mul_cancel₀ _ (hm.a0_ne_zero t)
  have hValue (t : Fin r) : relationJet alg i 0 H K t =
      shearedA alg 0 t * (Q alg K t - aVec M i.succ t * Q alg H t) := by
    rw [relationJet_zero_apply, mul_sub, ← mul_assoc, hAlpha]
  have hZero : relationJet alg i 0 H K = 0 ↔ Q alg K = aVec M i.succ * Q alg H := by
    constructor
    · intro h
      funext t
      have ht := congrFun h t
      rw [hValue] at ht
      exact sub_eq_zero.mp ((mul_eq_zero.mp ht).resolve_left (hm.a0_ne_zero t))
    · intro h
      funext t
      rw [hValue, congrFun h t]
      simp
  refine ⟨?_, hZero, ?_⟩
  · intro t
    rw [R, alpha_eq_aff, alpha_eq_aff, beta_eq_aff, beta_eq_aff]
    exact (natDegree_sub_le _ _).trans (max_le
      (natDegree_mul_le.trans (Nat.add_le_add (natDegree_aff_le _ _) (natDegree_aff_le _ _)))
      (natDegree_mul_le.trans (Nat.add_le_add (natDegree_aff_le _ _) (natDegree_aff_le _ _))))
  · intro hD h
    have hCoordinates := hZero.mp h
    obtain ⟨-, -, -, hPi, -⟩ := moving_frame_coordinates hm
    let hSub : f0N M := ⟨Q alg H, hD⟩
    have hPi0 : piN M hSub = pLinear alg H := by
      rw [piN_apply]
      exact hPi H
    have hPiI : piNl M (direction i) hSub = pLinear alg K := by
      rw [piNl_apply, ← hPi K]
      apply congrArg (π M)
      apply Subtype.ext
      change lVec M (direction i) * Q alg H = Q alg K
      rw [direction_a]
      exact hCoordinates.symm
    have hError : errorMap M i hSub =
        pLinear alg K - aVec M i.succ * pLinear alg H + c M i.succ * Q alg H := by
      change (Fl M (direction i) hSub).1 = _
      rw [Fl_fst, hPiI, hPi0, direction_a, direction_c]
    have hBeta (a : Fin 3) (t : Fin r) :
        shearedA alg 0 t * bVec M a t = Bcoeff alg a t := by
      rw [hm.b_eq, mul_comm]
      exact div_mul_cancel₀ _ (hm.a0_ne_zero t)
    change relationJet alg i 1 H K = -shearedA alg 0 * errorMap M i hSub
    rw [hError]
    funext t
    rw [relationJet_one_apply, congrFun hCoordinates t, ← hAlpha i.succ t,
      ← hBeta 0 t, ← hBeta i.succ t]
    simp only [Pi.mul_apply, Pi.neg_apply, Pi.add_apply, Pi.sub_apply, c, cVec]
    ring

/-- S-15. Two polynomial identities in the first direction force the initial tuple to vanish. -/
theorem identical_chain_zero (hm : Moves alg M) (H K L : Coefficients)
    (hh : Q alg H ∈ f0N M) : R alg 0 H K = 0 → R alg 0 K L = 0 → H = 0 := by
  intro hHK hKL
  obtain ⟨-, hQinj, -, -, hDet⟩ := moving_frame_coordinates hm
  have hz : c M 1 * Q alg H = 0 := by
    funext t
    change c M 1 t * Q alg H t = 0
    by_cases hc : c M 1 t = 0
    · rw [hc, zero_mul]
    have hdet : Acoeff alg 0 t * Bcoeff alg 1 t - Acoeff alg 1 t * Bcoeff alg 0 t ≠ 0 := by
      have he := congrFun (hDet 1) t
      simp only [Pi.mul_apply, Pi.pow_apply, Pi.sub_apply] at he
      rw [← he]
      exact mul_ne_zero (pow_ne_zero _ (hm.a0_ne_zero t)) hc
    have h₁ : relationAlpha alg 0 t * relationBeta alg K t =
        relationAlpha alg 1 t * relationBeta alg H t := sub_eq_zero.mp (congrFun hHK t)
    have h₂ : relationAlpha alg 0 t * relationBeta alg L t =
        relationAlpha alg 1 t * relationBeta alg K t := sub_eq_zero.mp (congrFun hKL t)
    rw [alpha_eq_aff, alpha_eq_aff] at h₁ h₂
    have hb (Y : Coefficients) : (relationBeta alg Y t).natDegree ≤ 1 := by
      rw [beta_eq_aff]
      exact natDegree_aff_le _ _
    have hPoly := linear_form_chain_zero _ _ _ _ _ _ _ (hb H) (hb L) hdet h₁ h₂
    have hEval := congrArg (eval (z k)) hPoly
    rw [beta_eval, eval_zero] at hEval
    rw [hEval, mul_zero]
  have hDirection : (direction (0 : Fin 2) : Fin 2 → F) ≠ 0 := by
    intro he
    simpa [direction] using congrFun he 0
  have hDz : cLam M (direction 0) * Q alg H = 0 := by
    rw [direction_c]
    exact hz
  have hSub := (d4 M (direction 0) hDirection ⟨Q alg H, hh⟩).1 hDz
  apply hQinj
  rw [map_zero]
  exact congrArg Subtype.val hSub

/-- The pullback of `V0 M` to the coefficient space of `Q alg`. -/
def V (alg : BilinearAlgorithm k 3 2 m r) (M : BilinearAlgorithm F 3 2 m r) :
    Submodule F Coefficients :=
  (V0 M).comap (Q alg)

/-- The coordinate isomorphism furnished by S-06. -/
def movingCoordinates (hm : Moves alg M) : Coefficients ≃ₗ[F] Jspace M :=
  (LinearEquiv.ofInjective (Q alg) (moving_frame_coordinates hm).2.1).trans
    (LinearEquiv.ofEq _ _ (moving_frame_coordinates hm).2.2.1)

/-- The initial vector in `D_N` of a tuple in `V`. -/
def initialDN (alg : BilinearAlgorithm k 3 2 m r) (M : BilinearAlgorithm F 3 2 m r) :
    V alg M →ₗ[F] f0N M :=
  ((Q alg).domRestrict (V alg M)).codRestrict (f0N M)
    (fun H => Fam.famV0_V0_le_f0N M H.2)

/-- The vector in `D_N` after multiplying the initial vector by `a₁`. -/
def shiftedDN (alg : BilinearAlgorithm k 3 2 m r) (M : BilinearAlgorithm F 3 2 m r) :
    V alg M →ₗ[F] f0N M :=
  ((LinearMap.mulLeft F (aVec M 1)).comp ((Q alg).domRestrict (V alg M))).codRestrict
    (f0N M) (fun H => ((Fam.famV0_mem_V0 M).mp H.2).2.1)

private theorem directional_mul_mem_J (i : Fin 2) (h : f0N M) :
    aVec M i.succ * (h : Fin r → F) ∈ Jspace M := by
  have hmem := lVec_mul_mem_J M (direction i) h.2
  rwa [direction_a] at hmem

/-- Recover the coefficients of `aᵢ h ∈ J` from `h ∈ D_N`. -/
def multipliedCoordinates (hm : Moves alg M) (i : Fin 2) : f0N M →ₗ[F] Coefficients :=
  (movingCoordinates hm).symm.toLinearMap.comp
    (((LinearMap.mulLeft F (aVec M i.succ)).comp (f0N M).subtype).codRestrict (Jspace M)
      (fun h => by exact directional_mul_mem_J i h))

private theorem Q_multipliedCoordinates (hm : Moves alg M) (i : Fin 2) (h : f0N M) :
    Q alg (multipliedCoordinates hm i h) = aVec M i.succ * (h : Fin r → F) :=
  congrArg Subtype.val
    ((movingCoordinates hm).apply_symm_apply ⟨_, directional_mul_mem_J i h⟩)

/-- The coefficients of `aᵢ Q H` for `H ∈ V`. -/
def K (hm : Moves alg M) (i : Fin 2) : V alg M →ₗ[F] Coefficients :=
  (multipliedCoordinates hm i).comp (initialDN alg M)

/-- The coefficients of `aᵢ a₁ Q H` for `H ∈ V`. -/
def L (hm : Moves alg M) (i : Fin 2) : V alg M →ₗ[F] Coefficients :=
  (multipliedCoordinates hm i).comp (shiftedDN alg M)

/-- The coordinate identity for the first step. -/
theorem Q_K (hm : Moves alg M) (i : Fin 2) (H : V alg M) :
    Q alg (K hm i H) = aVec M i.succ * Q alg (H : Coefficients) :=
  Q_multipliedCoordinates hm i (initialDN alg M H)

/-- The coordinate identity for the second step. -/
theorem Q_L (hm : Moves alg M) (i : Fin 2) (H : V alg M) :
    Q alg (L hm i H) = aVec M i.succ * Q alg (K hm 0 H) := by
  rw [Q_K]
  exact Q_multipliedCoordinates hm i (shiftedDN alg M H)

/-- The directional error with its range restricted to the common error space. -/
def errorInE (M : BilinearAlgorithm F 3 2 m r) (i : Fin 2) : f0N M →ₗ[F] E M :=
  (errorMap M i).codRestrict (E M) (fun h => by
    fin_cases i
    · exact Submodule.mem_sup_left (LinearMap.mem_range_self (u₁ M) h)
    · exact Submodule.mem_sup_right (LinearMap.mem_range_self (u₂ M) h))

/-- The two directional errors at each of the two steps, with target `E⁴`. -/
def firstErrorMap (alg : BilinearAlgorithm k 3 2 m r) (M : BilinearAlgorithm F 3 2 m r) :
    V alg M →ₗ[F] (Fin 2 → E M) × (Fin 2 → E M) :=
  (LinearMap.pi fun i => (errorInE M i).comp (initialDN alg M)).prod
    (LinearMap.pi fun i => (errorInE M i).comp (shiftedDN alg M))

/-- Tuples whose four first errors vanish. -/
def W (alg : BilinearAlgorithm k 3 2 m r) (M : BilinearAlgorithm F 3 2 m r) :
    Submodule F (V alg M) :=
  LinearMap.ker (firstErrorMap alg M)

private theorem jets_of_error_zero (hm : Moves alg M) (i : Fin 2) {H K : Coefficients}
    (hD : Q alg H ∈ f0N M) (hQ : Q alg K = aVec M i.succ * Q alg H)
    (he : errorMap M i ⟨Q alg H, hD⟩ = 0) : ZeroFirstJets alg i H K := by
  obtain ⟨-, hValue, hFirst⟩ := relation_jets hm i H K
  have hZero := hValue.mpr hQ
  exact ⟨hZero, by rw [hFirst hD hZero, he, mul_zero]⟩

/-- S-16. The four first errors bound the loss of dimension and force the first jets to vanish. -/
theorem first_error_kernel (hm : Moves alg M) :
    finrank F (V alg M) = finrank F (V0 M) ∧
      finrank F (V0 M) ≤ finrank F (W alg M) + 4 * finrank F (E M) ∧
      ∀ (H : W alg M) (i : Fin 2),
        ZeroFirstJets alg i (H.1 : Coefficients) (K hm i H.1) ∧
        ZeroFirstJets alg i (K hm 0 H.1) (L hm i H.1) := by
  obtain ⟨-, hQinj, hQrange, -, -⟩ := moving_frame_coordinates hm
  let toV0 := ((Q alg).domRestrict (V alg M)).codRestrict (V0 M) (fun H => H.2)
  have hV : Function.Bijective toV0 := by
    constructor
    · intro x y he
      exact Subtype.ext (hQinj (congrArg Subtype.val he))
    · intro y
      have hy : (y : Fin r → F) ∈ (Q alg).range := by
        rw [hQrange]
        exact Fam.famV0_f0N_le_J M (Fam.famV0_V0_le_f0N M y.2)
      obtain ⟨H, hH⟩ := LinearMap.mem_range.mp hy
      have hVmem : H ∈ V alg M := by
        change Q alg H ∈ V0 M
        rw [hH]
        exact y.2
      exact ⟨⟨H, hVmem⟩, Subtype.ext hH⟩
  have hVdim := (LinearEquiv.ofBijective toV0 hV).finrank_eq
  refine ⟨hVdim, ?_, ?_⟩
  · have hDim : finrank F ((Fin 2 → E M) × (Fin 2 → E M)) = 4 * finrank F (E M) := by
      simp only [Module.finrank_prod, Module.finrank_pi_fintype, Finset.sum_const,
        Finset.card_univ, Fintype.card_fin, smul_eq_mul]
      omega
    have hRange := (Submodule.finrank_le (LinearMap.range (firstErrorMap alg M))).trans_eq hDim
    have hRank := LinearMap.finrank_range_add_finrank_ker (firstErrorMap alg M)
    change _ + finrank F (W alg M) = finrank F (V alg M) at hRank
    omega
  · intro H i
    have hZero : firstErrorMap alg M H.1 = 0 := H.2
    have he₀ : errorMap M i (initialDN alg M H.1) = 0 :=
      congrArg (fun y : (Fin 2 → E M) × (Fin 2 → E M) => (y.1 i : Fin r → F)) hZero
    have he₁ : errorMap M i (shiftedDN alg M H.1) = 0 :=
      congrArg (fun y : (Fin 2 → E M) × (Fin 2 → E M) => (y.2 i : Fin r → F)) hZero
    have hD₀ : Q alg (H.1 : Coefficients) ∈ f0N M := (initialDN alg M H.1).2
    have hD₁ : Q alg (K hm 0 H.1) ∈ f0N M := by
      rw [Q_K]
      exact (shiftedDN alg M H.1).2
    refine ⟨jets_of_error_zero hm i hD₀ (Q_K hm i H.1) he₀, ?_⟩
    apply jets_of_error_zero hm i hD₁ (Q_L hm i H.1)
    have hInput : (⟨Q alg (K hm 0 H.1), hD₁⟩ : f0N M) = shiftedDN alg M H.1 :=
      Subtype.ext (Q_K hm 0 H.1)
    rwa [hInput]

/-- Apply the derivation to each entry of a coefficient tuple. -/
def dot (D : Derivation k F F) (H : Coefficients) : Coefficients :=
  fun j => D (H j)

private def fixedRelationCoefficient (alg : BilinearAlgorithm k 3 2 m r) (i : Fin 2) (t : Fin r) :
    Fin m ⊕ Fin m → Polynomial k :=
  Sum.elim (fun j => -(alphaPolynomial alg i.succ t * betaPolynomial alg j t))
    (fun j => alphaPolynomial alg 0 t * betaPolynomial alg j t)

private theorem relation_eq_sum (i : Fin 2) (H K : Coefficients) (t : Fin r) :
    R alg i H K t = relationPolynomial (fixedRelationCoefficient alg i t) (Sum.elim H K) := by
  simp only [R, relationBeta, relationPolynomial, fixedRelationCoefficient, Fintype.sum_sum_type,
    Sum.elim_inl, Sum.elim_inr, Polynomial.map_neg, Polynomial.map_mul, neg_mul,
    Finset.sum_neg_distrib, relationAlpha, Finset.mul_sum, mul_assoc, sub_eq_add_neg]
  rw [add_comm]

private theorem dotted_value_zero (D : Derivation k F F) (hz : D (z k) = 1)
    (i : Fin 2) {H K : Coefficients} (h : ZeroFirstJets alg i H K) :
    relationJet alg i 0 (dot D H) (dot D K) = 0 := by
  funext t
  have hDot : (fun j => D (Sum.elim H K j)) = Sum.elim (dot D H) (dot D K) := by
    funext j
    cases j <;> rfl
  have hDerivative :=
    differentiate_evaluated_relation D hz (fixedRelationCoefficient alg i t) (Sum.elim H K)
      (0 : Fin 2)
  change D (jet (z k) 0 (relationPolynomial _ _)) =
    jet (z k) 1 (relationPolynomial _ _) + jet (z k) 0 (relationPolynomial _ _) at hDerivative
  rw [hDot, ← relation_eq_sum, ← relation_eq_sum] at hDerivative
  change D (relationJet alg i 0 H K t) =
    relationJet alg i 1 H K t + relationJet alg i 0 (dot D H) (dot D K) t at hDerivative
  rw [congrFun h.1 t, congrFun h.2 t] at hDerivative
  simpa only [Pi.zero_apply, map_zero, zero_add] using hDerivative.symm

private theorem mem_f0N_of_product_mem (hm : Moves alg M) (X : Coefficients)
    (h : ∀ i : Fin 2, aVec M i.succ * Q alg X ∈ Jspace M) : Q alg X ∈ f0N M :=
  ⟨⟨hm.Q_mem X, h 0⟩, h 1⟩

/-- S-17. Differentiated tuples satisfy both moving relations and give vectors in `D_N`. -/
theorem dotted_relations (hm : Moves alg M) (D : Derivation k F F) (hz : D (z k) = 1)
    (H : W alg M) :
    (∀ i : Fin 2,
      Q alg (dot D (K hm i H.1)) = aVec M i.succ * Q alg (dot D (H.1 : Coefficients)) ∧
      Q alg (dot D (L hm i H.1)) = aVec M i.succ * Q alg (dot D (K hm 0 H.1))) ∧
    Q alg (dot D (H.1 : Coefficients)) ∈ f0N M ∧
    Q alg (dot D (K hm 0 H.1)) ∈ f0N M := by
  have hRelations (i : Fin 2) :
      Q alg (dot D (K hm i H.1)) = aVec M i.succ * Q alg (dot D (H.1 : Coefficients)) ∧
      Q alg (dot D (L hm i H.1)) = aVec M i.succ * Q alg (dot D (K hm 0 H.1)) := by
    obtain ⟨h₀, h₁⟩ := (first_error_kernel hm).2.2 H i
    exact ⟨(relation_jets hm i _ _).2.1.mp (dotted_value_zero D hz i h₀),
      (relation_jets hm i _ _).2.1.mp (dotted_value_zero D hz i h₁)⟩
  refine ⟨hRelations, mem_f0N_of_product_mem hm _ ?_, mem_f0N_of_product_mem hm _ ?_⟩
  · intro i
    rw [← (hRelations i).1]
    exact hm.Q_mem _
  · intro i
    rw [← (hRelations i).2]
    exact hm.Q_mem _

#print axioms relation_jets
#print axioms identical_chain_zero
#print axioms first_error_kernel
#print axioms dotted_relations

end YangBounds.Slope
