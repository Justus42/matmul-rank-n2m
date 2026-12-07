module

public import Mathlib.Algebra.Polynomial.Taylor
public import Mathlib.FieldTheory.RatFunc.AsPolynomial
public import Mathlib.RingTheory.Derivation.Basic
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.FinCases
import Mathlib.Tactic.LinearCombination

@[expose] public section

/-! # Polynomial identities and derivation for the moving frame -/

noncomputable section

namespace YangBounds.Slope

open Polynomial
open scoped BigOperators

universe u v

variable {F : Type u} [Field F]

/-- The affine polynomial with constant coefficient `a` and linear coefficient `b`. -/
def aff (a b : F) : Polynomial F := C a + C b * X

/-- Evaluate the `j`-th ordinary derivative at `z`. -/
def jet (z : F) : ℕ → Polynomial F → F
  | 0, p => p.eval z
  | j + 1, p => jet z j p.derivative

/-- S-01. The first three ordinary jets determine a polynomial of degree at most two
when two is nonzero in the coefficient field. -/
theorem eq_zero_of_quadratic_jet (hTwo : (2 : F) ≠ 0)
    (p : Polynomial F) (z : F) (hd : p.natDegree ≤ 2) (h₀ : p.eval z = 0)
    (h₁ : p.derivative.eval z = 0) (h₂ : p.derivative.derivative.eval z = 0) :
    p = 0 := by
  apply (taylor_eq_zero z p).mp
  have hc : (taylor z p).coeff 2 * 2 = 0 := by
    have h := taylor_coeff_one z p.derivative
    rw [taylor_derivative, coeff_derivative, h₂] at h
    simpa only [Nat.cast_one, one_add_one_eq_two] using h
  ext n
  rw [coeff_zero]
  match n with
  | 0 => simpa only [taylor_coeff_zero] using h₀
  | 1 => simpa only [taylor_coeff_one] using h₁
  | 2 => exact (mul_eq_zero.mp hc).resolve_right hTwo
  | n + 3 =>
    apply coeff_eq_zero_of_natDegree_lt
    rw [natDegree_taylor]
    omega

/-- S-02. Two successive affine relations force `U` to vanish if the two
multipliers are independent and both end polynomials have degree at most one. -/
theorem linear_form_chain_zero (a b c d : F) (U V W : Polynomial F)
    (hU : U.natDegree ≤ 1) (hW : W.natDegree ≤ 1) (hdet : a * d - c * b ≠ 0) :
    aff a b * V = aff c d * U → aff a b * W = aff c d * V → U = 0 := by
  intro hUV hVW
  by_contra hU₀
  by_cases hb : b = 0
  · -- The first multiplier is constant, while the second has degree one.
    have hd : d ≠ 0 := by
      intro hd
      exact hdet (by simp [hb, hd])
    have hBdeg : (aff c d).natDegree = 1 := by
      rw [aff, add_comm, natDegree_add_C, natDegree_C_mul_X _ hd]
    have hB : aff c d ≠ 0 := by
      intro h
      simp [h] at hBdeg
    have hchain : aff a b ^ 2 * W = aff c d ^ 2 * U := by
      linear_combination aff a b * hVW + aff c d * hUV
    have hAdeg : (aff a b ^ 2).natDegree = 0 := by
      simp [aff, hb, ← map_pow]
    have hleft : (aff a b ^ 2 * W).natDegree ≤ (aff a b ^ 2).natDegree + W.natDegree :=
      natDegree_mul_le
    rw [hAdeg, zero_add, hchain, natDegree_mul (pow_ne_zero _ hB) hU₀,
      natDegree_pow, hBdeg] at hleft
    omega
  · -- At the root of the first multiplier, the second is nonzero.
    let x := -a / b
    have hx : b * x = -a := by rw [mul_comm]; exact div_mul_cancel₀ _ hb
    have hAeval : (aff a b).eval x = 0 := by simp [aff, hx]
    have hBeval : (aff c d).eval x ≠ 0 := by
      intro h
      have he : c + d * x = 0 := by simpa [aff] using h
      apply hdet
      calc
        a * d - c * b = -(b * (c + d * x)) := by linear_combination d * hx
        _ = 0 := by rw [he, mul_zero, neg_zero]
    have hUeval : U.eval x = 0 := by
      have h := congrArg (eval x) hUV
      rw [eval_mul, eval_mul, hAeval, zero_mul] at h
      exact (mul_eq_zero.mp h.symm).resolve_left hBeval
    have hVeval : V.eval x = 0 := by
      have h := congrArg (eval x) hVW
      rw [eval_mul, eval_mul, hAeval, zero_mul] at h
      exact (mul_eq_zero.mp h.symm).resolve_left hBeval
    obtain ⟨A', hA⟩ := dvd_iff_isRoot.mpr (show IsRoot (aff a b) x from hAeval)
    obtain ⟨U', hU'⟩ := dvd_iff_isRoot.mpr (show IsRoot U x from hUeval)
    have hcancel : A' * V = aff c d * U' := by
      apply mul_left_cancel₀ (X_sub_C_ne_zero x)
      calc
        (X - C x) * (A' * V) = aff a b * V := by rw [hA, mul_assoc]
        _ = aff c d * U := hUV
        _ = (X - C x) * (aff c d * U') := by rw [hU', mul_left_comm]
    have hU'eval : U'.eval x = 0 := by
      have h := congrArg (eval x) hcancel
      rw [eval_mul, eval_mul, hVeval, mul_zero] at h
      exact (mul_eq_zero.mp h.symm).resolve_left hBeval
    obtain ⟨U'', hU''⟩ := dvd_iff_isRoot.mpr (show IsRoot U' x from hU'eval)
    have hdiv : (X - C x) ^ 2 ∣ U := ⟨U'', by rw [hU', hU'', pow_two, mul_assoc]⟩
    have hdegree := natDegree_le_of_dvd hdiv hU₀
    rw [natDegree_pow, natDegree_X_sub_C] at hdegree
    omega

section MovingCoefficients

variable {k : Type u} [Field k] {I : Type v} [Fintype I]

/-- Form the relation polynomial after extending the fixed coefficients to `RatFunc k`. -/
def relationPolynomial (M : I → Polynomial k) (Y : I → RatFunc k) : Polynomial (RatFunc k) :=
  ∑ i, (M i).map (algebraMap k (RatFunc k)) * C (Y i)

/-- S-04. The total derivative of an evaluated jet is the next jet plus the
same jet evaluated with differentiated coordinates. -/
theorem differentiate_evaluated_relation (D : Derivation k (RatFunc k) (RatFunc k))
    (hz : D RatFunc.X = 1) (M : I → Polynomial k) (Y : I → RatFunc k) (j : Fin 2) :
    D (jet RatFunc.X j.val (relationPolynomial M Y)) =
      jet RatFunc.X (j.val + 1) (relationPolynomial M Y) +
        jet RatFunc.X j.val (relationPolynomial M fun i => D (Y i)) := by
  have hEval (N : I → Polynomial k) (Z : I → RatFunc k) :
      (relationPolynomial N Z).eval RatFunc.X = ∑ i, aeval RatFunc.X (N i) * Z i := by
    simp only [relationPolynomial, eval_finsetSum, eval_mul, eval_C,
      aeval_def, eval₂_eq_eval_map]
  have hDerivative (N : I → Polynomial k) (Z : I → RatFunc k) :
      (relationPolynomial N Z).derivative = relationPolynomial (fun i => (N i).derivative) Z := by
    simp only [relationPolynomial, derivative_sum, derivative_mul, derivative_C,
      mul_zero, add_zero, derivative_map]
  have hFirst (N : I → Polynomial k) :
      D ((relationPolynomial N Y).eval RatFunc.X) =
        (relationPolynomial N Y).derivative.eval RatFunc.X +
          (relationPolynomial N fun i => D (Y i)).eval RatFunc.X := by
    simp only [hDerivative, hEval, map_sum, Derivation.leibniz, D.map_aeval, hz,
      smul_eq_mul, mul_one, ← Finset.sum_add_distrib]
    apply Finset.sum_congr rfl
    intro i _
    ring
  fin_cases j
  · exact hFirst M
  · simpa only [jet, hDerivative] using hFirst (fun i => (M i).derivative)

end MovingCoefficients

section RationalFunctions

variable {k : Type u} [Field k]

local notation "ι" => algebraMap (Polynomial k) (RatFunc k)

/-- The quotient rule on polynomial representatives. -/
private def quotientDerivative (p q : Polynomial k) : RatFunc k :=
  (ι p.derivative * ι q - ι p * ι q.derivative) / (ι q) ^ 2

private theorem quotientDerivative_scale {p q a : Polynomial k} (hq : q ≠ 0) (ha : a ≠ 0) :
    quotientDerivative (a * p) (a * q) = quotientDerivative p q := by
  have ha' := RatFunc.algebraMap_ne_zero ha
  have hq' := RatFunc.algebraMap_ne_zero hq
  simp only [quotientDerivative, derivative_mul, map_add, map_mul]
  field_simp [ha', hq']
  ring

/-- Extend formal differentiation by the quotient rule. -/
private def ratFuncDerivative (x : RatFunc k) : RatFunc k :=
  x.liftOn' quotientDerivative fun hq ha => quotientDerivative_scale hq ha

private theorem ratFuncDerivative_div (p q : Polynomial k) :
    ratFuncDerivative (ι p / ι q) = quotientDerivative p q := by
  unfold ratFuncDerivative
  exact RatFunc.liftOn'_div p q quotientDerivative (fun a => by simp [quotientDerivative])
    (fun hq ha => quotientDerivative_scale hq ha)

private theorem ratFuncDerivative_add (x y : RatFunc k) :
    ratFuncDerivative (x + y) = ratFuncDerivative x + ratFuncDerivative y := by
  induction x using RatFunc.induction_on with | _ p q hq
  induction y using RatFunc.induction_on with | _ r s hs
  have hq' := RatFunc.algebraMap_ne_zero hq
  have hs' := RatFunc.algebraMap_ne_zero hs
  have hadd : ι p / ι q + ι r / ι s = ι (p * s + q * r) / ι (q * s) := by
    simp only [map_add, map_mul, div_add_div _ _ hq' hs']
  rw [hadd, ratFuncDerivative_div (p * s + q * r) (q * s),
    ratFuncDerivative_div p q, ratFuncDerivative_div r s]
  simp only [quotientDerivative, derivative_mul, map_add, map_mul]
  field_simp [hq', hs']
  ring

private theorem ratFuncDerivative_mul (x y : RatFunc k) :
    ratFuncDerivative (x * y) = x * ratFuncDerivative y + y * ratFuncDerivative x := by
  induction x using RatFunc.induction_on with | _ p q hq
  induction y using RatFunc.induction_on with | _ r s hs
  have hq' := RatFunc.algebraMap_ne_zero hq
  have hs' := RatFunc.algebraMap_ne_zero hs
  have hmul : (ι p / ι q) * (ι r / ι s) = ι (p * r) / ι (q * s) := by
    rw [map_mul, map_mul, div_mul_div_comm]
  rw [hmul, ratFuncDerivative_div (p * r) (q * s),
    ratFuncDerivative_div p q, ratFuncDerivative_div r s]
  simp only [quotientDerivative, derivative_mul, map_add, map_mul]
  field_simp [hq', hs']
  ring

private theorem ratFuncDerivative_algebraMap (p : Polynomial k) :
    ratFuncDerivative (ι p) = ι p.derivative := by
  simpa [quotientDerivative] using ratFuncDerivative_div p (1 : Polynomial k)

private def parameterDerivation : Derivation k (RatFunc k) (RatFunc k) where
  toFun := ratFuncDerivative
  map_add' := ratFuncDerivative_add
  map_smul' c x := by
    change ratFuncDerivative (c • x) = c • ratFuncDerivative x
    have hc : ratFuncDerivative (algebraMap k (RatFunc k) c) = 0 := by
      change ratFuncDerivative (RatFunc.C c) = 0
      rw [← RatFunc.algebraMap_C, ratFuncDerivative_algebraMap, derivative_C, map_zero]
    rw [Algebra.smul_def, Algebra.smul_def, ratFuncDerivative_mul, hc, mul_zero, add_zero]
  map_one_eq_zero' := by
    simpa using ratFuncDerivative_algebraMap (1 : Polynomial k)
  leibniz' x y := by
    change ratFuncDerivative (x * y) = x * ratFuncDerivative y + y * ratFuncDerivative x
    exact ratFuncDerivative_mul x y

end RationalFunctions

/-- S-03. The rational parameter admits a derivation sending it to one over any field. -/
theorem exists_parameter_derivation (k : Type u) [Field k] :
    ∃ D : Derivation k (RatFunc k) (RatFunc k), D RatFunc.X = 1 := by
  refine ⟨parameterDerivation, ?_⟩
  change ratFuncDerivative (RatFunc.X : RatFunc k) = 1
  rw [← RatFunc.algebraMap_X, ratFuncDerivative_algebraMap, derivative_X, map_one]

#print axioms eq_zero_of_quadratic_jet
#print axioms linear_form_chain_zero
#print axioms differentiate_evaluated_relation
#print axioms exists_parameter_derivation

end YangBounds.Slope
