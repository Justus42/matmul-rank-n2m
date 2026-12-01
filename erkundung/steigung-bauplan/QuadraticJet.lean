import Mathlib.Algebra.Polynomial.Taylor

namespace SlopeExploration

open Polynomial

/-- Wert und die beiden gewöhnlichen Ableitungen bestimmen ein Polynom vom Grad
höchstens zwei, sofern zwei im Grundkörper invertierbar ist. -/
theorem eq_zero_of_quadratic_jet {K : Type*} [Field K] (hTwo : (2 : K) ≠ 0)
    (p : Polynomial K) (z : K) (hd : p.natDegree ≤ 2) (h₀ : p.eval z = 0)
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

end SlopeExploration
