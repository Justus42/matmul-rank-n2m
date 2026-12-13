module

public import Mathlib.Algebra.Polynomial.Roots
public import Mathlib.Algebra.Polynomial.Degree.Lemmas
public import Mathlib.Algebra.CharP.Defs
public import Mathlib.Tactic.LinearCombination
public import Mathlib.Tactic.FinCases

@[expose] public section

/-! # Profile A for ⟨3,2,9⟩: the torus bound by univariate elimination (item 31, scalar core)

Over any field `K` with `2 = 0`, consider the chart `x = (u, 1, t)` of the torus and the
coordinate cubics `f₀ = x₀² (a x₁ + b x₂)`, `f₁ = x₁² (c x₀ + d x₂)`, `f₂ = x₂² (e x₀ + f x₁)`.
The common zeros of `f₀ + f₁` and `f₀ + f₂` with `t ≠ 0` satisfy

  `u² (a + b t) = c u + d t = t² (e u + f)`.                                            (2)

With `A = a + b T`, `B = d + f T`, `D = c + e T²`, `E = c f + d e T`:
* the second equality gives `D(t) u = t B(t)` (3, `chart_fiber`);
* eliminating `u` gives `H(t) = 0` for the cubic `H = A B² + D E` (4, `elimH`,
  `eval_elimH_eq_zero`), written with the coefficients (5) of the prose;
* `H ≠ 0` as soon as `Δ = a d e + b c f ≠ 0` (`elimH_ne_zero`, identity (6) for `d ≠ 0`,
  `h₃ = b f² ≠ 0` for `d = 0`);
* a fiber with `D(t) ≠ 0` contains at most one point (`u = t B / D`);
* if some point has `D(t₀) = 0`, then `c = e t₀²`, `d = f t₀` (7), `Δ = e f t₀ A(t₀)` (8),
  `D = e (T + t₀)²` (9), the singular fiber consists of zeros of the quadric
  `Q = A(t₀) U² + c U + d t₀` (10), and `H = (T + t₀)² J` with `J = f² A + e E` of degree at most
  one and `J(t₀) = f² A(t₀) ≠ 0` (11); so at most `2 + 1` points (`torus_bound_singular`).

Main statement: `torus_bound_affine`, at most three points. No algebraic closure, no
coprimality, no division by a possibly vanishing denominator. -/

noncomputable section

namespace YangBounds.Rigid

open Polynomial

universe u v

section Core

variable {K : Type u} [Field K]

/-! ## N2: counting roots through an injective map -/

/-- **N2.** If `g` is injective on `S` and every `g i` (`i ∈ S`) is a root of `P ≠ 0`, then
`|S| ≤ natDegree P`. -/
theorem card_le_natDegree_of_injOn {ι : Type v} (S : Finset ι) (g : ι → K) {P : K[X]}
    (hP : P ≠ 0) (hinj : Set.InjOn g S) (hroot : ∀ i ∈ S, P.eval (g i) = 0) :
    S.card ≤ P.natDegree := by
  classical
  calc S.card ≤ P.roots.toFinset.card :=
        Finset.card_le_card_of_injOn g (fun i hi => by
          rw [Finset.mem_coe, Multiset.mem_toFinset, mem_roots hP, IsRoot.def]
          exact hroot i (Finset.mem_coe.mp hi)) hinj
    _ ≤ P.roots.card := Multiset.toFinset_card_le _
    _ ≤ P.natDegree := card_roots' P

/-! ## N3: the elimination polynomial -/

/-- The elimination cubic `H = h₃ T³ + h₂ T² + h₁ T + h₀` with the coefficients (5):
`h₀ = a d² + c² f`, `h₁ = b d² + c d e`, `h₂ = a f² + c e f`, `h₃ = b f² + d e²`. -/
def elimH (a b c d e f : K) : K[X] :=
  C (b * f ^ 2 + d * e ^ 2) * X ^ 3 + C (a * f ^ 2 + c * e * f) * X ^ 2 +
    C (b * d ^ 2 + c * d * e) * X + C (a * d ^ 2 + c ^ 2 * f)

theorem eval_elimH (a b c d e f x : K) :
    (elimH a b c d e f).eval x =
      (b * f ^ 2 + d * e ^ 2) * x ^ 3 + (a * f ^ 2 + c * e * f) * x ^ 2 +
        (b * d ^ 2 + c * d * e) * x + (a * d ^ 2 + c ^ 2 * f) := by
  simp [elimH]

theorem natDegree_elimH_le (a b c d e f : K) : (elimH a b c d e f).natDegree ≤ 3 :=
  natDegree_cubic_le

/-- Identity (6): `e d h₀ + c f h₁ = d² Δ` in characteristic two. -/
theorem elim_identity_six (h2 : (2 : K) = 0) (a b c d e f : K) :
    e * d * (a * d ^ 2 + c ^ 2 * f) + c * f * (b * d ^ 2 + c * d * e) =
      d ^ 2 * (a * d * e + b * c * f) := by
  linear_combination (c ^ 2 * d * e * f) * h2

/-- **N3.** `H ≠ 0` if `Δ = a d e + b c f ≠ 0`. -/
theorem elimH_ne_zero (h2 : (2 : K) = 0) {a b c d e f : K} (hΔ : a * d * e + b * c * f ≠ 0) :
    elimH a b c d e f ≠ 0 := by
  intro hH
  have k0 : a * d ^ 2 + c ^ 2 * f = 0 := by
    have := congrArg (fun P => P.coeff 0) hH
    simp only [elimH, coeff_add, coeff_C_mul, coeff_X_pow, coeff_X, coeff_C, coeff_zero] at this
    norm_num at this
    exact this
  have k1 : b * d ^ 2 + c * d * e = 0 := by
    have := congrArg (fun P => P.coeff 1) hH
    simp only [elimH, coeff_add, coeff_C_mul, coeff_X_pow, coeff_X, coeff_C, coeff_zero] at this
    norm_num at this
    exact this
  have k3 : b * f ^ 2 + d * e ^ 2 = 0 := by
    have := congrArg (fun P => P.coeff 3) hH
    simp only [elimH, coeff_add, coeff_C_mul, coeff_X_pow, coeff_X, coeff_C, coeff_zero] at this
    norm_num at this
    exact this
  by_cases hd : d = 0
  · subst hd
    apply hΔ
    have hbf : b * f ^ 2 = 0 := by simpa using k3
    have hbf' : b * f = 0 := by
      rcases mul_eq_zero.mp hbf with h | h
      · rw [h, zero_mul]
      · rw [pow_eq_zero_iff two_ne_zero |>.mp h, mul_zero]
    linear_combination c * hbf'
  · apply hΔ
    have h6 := elim_identity_six h2 a b c d e f
    rw [k0, k1, mul_zero, mul_zero, add_zero] at h6
    exact (mul_eq_zero.mp h6.symm).resolve_left (pow_ne_zero 2 hd)

/-! ## N4: the chart equations, elimination and regular fibers -/

/-- (3): the second equality of (2) gives `D(t) u = t B(t)`. -/
theorem chart_fiber (h2 : (2 : K) = 0) {c d e f u t : K}
    (h : c * u + d * t = t ^ 2 * (e * u + f)) : (c + e * t ^ 2) * u = t * (d + f * t) := by
  linear_combination h + (e * t ^ 2 * u - d * t) * h2

/-- **N4.** Every solution of (2) with `t ≠ 0` gives a root `t` of `H`. -/
theorem eval_elimH_eq_zero (h2 : (2 : K) = 0) {a b c d e f u t : K} (ht : t ≠ 0)
    (h₁ : u ^ 2 * (a + b * t) = c * u + d * t) (h₂ : c * u + d * t = t ^ 2 * (e * u + f)) :
    (elimH a b c d e f).eval t = 0 := by
  have e3 := chart_fiber h2 h₂
  have key : t ^ 2 * (elimH a b c d e f).eval t = 0 := by
    rw [eval_elimH]
    linear_combination (c + e * t ^ 2) ^ 2 * h₁ +
      (c * (c + e * t ^ 2) - (a + b * t) * ((c + e * t ^ 2) * u + t * (d + f * t))) * e3 +
      (-a * d * f * t ^ 3 - b * d * f * t ^ 4 + c ^ 2 * d * t + c ^ 2 * f * t ^ 2 +
        2 * c * d * e * t ^ 3 + c * e * f * t ^ 4 + d * e ^ 2 * t ^ 5) * h2
  exact (mul_eq_zero.mp key).resolve_left (pow_ne_zero 2 ht)

/-- **N4.** On a regular fiber (`D(t) ≠ 0`) the coordinate `u` is determined by `t`. -/
theorem regular_fiber_unique (h2 : (2 : K) = 0) {c d e f u u' t : K}
    (hD : c + e * t ^ 2 ≠ 0) (h : c * u + d * t = t ^ 2 * (e * u + f))
    (h' : c * u' + d * t = t ^ 2 * (e * u' + f)) : u = u' :=
  mul_left_cancel₀ hD ((chart_fiber h2 h).trans (chart_fiber h2 h').symm)

/-! ## N5, N6: the singular fiber -/

/-- (7): a point with `D(t₀) = 0` and `t₀ ≠ 0` forces `c = e t₀²` and `d = f t₀`. -/
theorem singular_parameter (h2 : (2 : K) = 0) {c d e f u t : K} (ht : t ≠ 0)
    (hD : c + e * t ^ 2 = 0) (h : c * u + d * t = t ^ 2 * (e * u + f)) :
    c = e * t ^ 2 ∧ d = f * t := by
  have e3 := chart_fiber h2 h
  rw [hD, zero_mul] at e3
  have hB : d + f * t = 0 := (mul_eq_zero.mp e3.symm).resolve_left ht
  exact ⟨by linear_combination hD + (-e * t ^ 2) * h2,
    by linear_combination hB + (-f * t) * h2⟩

/-- The linear factor `J = f² A + e E = (f² b + d e²) T + (f² a + c e f)` of (11). -/
def elimJ (a b c d e f : K) : K[X] := C (f ^ 2 * b + d * e ^ 2) * X + C (f ^ 2 * a + c * e * f)

/-- **N5, N6.** The bound when a singular point exists. Stated with `c = e t₀²`, `d = f t₀`. -/
theorem torus_bound_singular (h2 : (2 : K) = 0) {a b c d e f t₀ : K}
    (hc : c = e * t₀ ^ 2) (hd : d = f * t₀) (hΔ : a * d * e + b * c * f ≠ 0)
    {ι : Type v} (S : Finset ι) (u t : ι → K) (ht : ∀ i ∈ S, t i ≠ 0)
    (h₁ : ∀ i ∈ S, u i ^ 2 * (a + b * t i) = c * u i + d * t i)
    (h₂ : ∀ i ∈ S, c * u i + d * t i = t i ^ 2 * (e * u i + f))
    (hinj : ∀ i ∈ S, ∀ j ∈ S, u i = u j → t i = t j → i = j) : S.card ≤ 3 := by
  classical
  -- `H(t) = 0` at every point, before substituting (7)
  have hH : ∀ i ∈ S, (elimH a b c d e f).eval (t i) = 0 := fun i hi =>
    eval_elimH_eq_zero h2 (ht i hi) (h₁ i hi) (h₂ i hi)
  subst hc hd
  -- (8)
  have h8 : e * f * t₀ * (a + b * t₀) ≠ 0 := by
    have : a * (f * t₀) * e + b * (e * t₀ ^ 2) * f = e * f * t₀ * (a + b * t₀) := by ring
    rwa [this] at hΔ
  have hA0 : a + b * t₀ ≠ 0 := right_ne_zero_of_mul h8
  have hef : e * f ≠ 0 := left_ne_zero_of_mul (left_ne_zero_of_mul h8)
  have he : e ≠ 0 := left_ne_zero_of_mul hef
  have hf : f ≠ 0 := right_ne_zero_of_mul hef
  -- (9): `D(T) = e (T + t₀)²`
  have h9 : ∀ x : K, e * t₀ ^ 2 + e * x ^ 2 = e * (x + t₀) ^ 2 := fun x => by
    linear_combination (-e * x * t₀) * h2
  -- split `S` into the singular and the regular fiber
  set Ss := S.filter (fun i => e * t₀ ^ 2 + e * t i ^ 2 = 0) with hSs
  set Sr := S.filter (fun i => ¬ e * t₀ ^ 2 + e * t i ^ 2 = 0) with hSr
  have hsplit : Ss.card + Sr.card = S.card := Finset.card_filter_add_card_filter_not _
  -- the singular fiber lies over `t₀`
  have hsing : ∀ i ∈ Ss, t i = t₀ := by
    intro i hi
    rw [Finset.mem_filter] at hi
    rw [h9] at hi
    have hsq : (t i + t₀) ^ 2 = 0 := (mul_eq_zero.mp hi.2).resolve_left he
    have hlin : t i + t₀ = 0 := pow_eq_zero_iff two_ne_zero |>.mp hsq
    linear_combination hlin + (-t₀) * h2
  -- (10): the quadric `Q`
  set Q : K[X] := C (a + b * t₀) * X ^ 2 + C (e * t₀ ^ 2) * X + C (f * t₀ * t₀) with hQ
  have hQdeg : Q.natDegree = 2 := natDegree_quadratic hA0
  have hQ0 : Q ≠ 0 := by
    intro h0
    rw [h0, natDegree_zero] at hQdeg
    exact absurd hQdeg (by decide)
  have hcardS : Ss.card ≤ 2 := by
    rw [← hQdeg]
    refine card_le_natDegree_of_injOn Ss u hQ0 ?_ ?_
    · intro i hi j hj huij
      have hi' := (Finset.mem_filter.mp hi).1
      have hj' := (Finset.mem_filter.mp hj).1
      exact hinj i hi' j hj' huij ((hsing i hi).trans (hsing j hj).symm)
    · intro i hi
      have hi' := (Finset.mem_filter.mp hi).1
      have e1 := h₁ i hi'
      rw [hsing i hi] at e1
      simp only [hQ, eval_add, eval_mul, eval_C, eval_pow, eval_X]
      linear_combination e1 + (e * t₀ ^ 2 * u i + f * t₀ * t₀) * h2
  -- (11): `H = (T + t₀)² J` and `J(t₀) = f² A(t₀) ≠ 0`
  set J := elimJ a b (e * t₀ ^ 2) (f * t₀) e f with hJ
  have hJeval : ∀ x : K, J.eval x =
      (f ^ 2 * b + f * t₀ * e ^ 2) * x + (f ^ 2 * a + e * t₀ ^ 2 * e * f) := fun x => by
    simp [hJ, elimJ]
  have h11 : ∀ x : K, (elimH a b (e * t₀ ^ 2) (f * t₀) e f).eval x = (x + t₀) ^ 2 * J.eval x :=
    fun x => by
      rw [eval_elimH, hJeval]
      linear_combination (-a * f ^ 2 * x * t₀ - b * f ^ 2 * x ^ 2 * t₀ -
        e ^ 2 * f * x ^ 2 * t₀ ^ 2 - e ^ 2 * f * x * t₀ ^ 3) * h2
  have hJt0 : J.eval t₀ = f ^ 2 * (a + b * t₀) := by
    rw [hJeval]
    linear_combination (e ^ 2 * f * t₀ ^ 2) * h2
  have hJ0 : J ≠ 0 := by
    intro h0
    rw [h0, eval_zero] at hJt0
    exact mul_ne_zero (pow_ne_zero 2 hf) hA0 hJt0.symm
  have hJdeg : J.natDegree ≤ 1 := natDegree_linear_le
  have hcardR : Sr.card ≤ 1 := by
    refine le_trans ?_ hJdeg
    refine card_le_natDegree_of_injOn Sr t hJ0 ?_ ?_
    · intro i hi j hj htij
      have hi' := Finset.mem_filter.mp hi
      have hj' := Finset.mem_filter.mp hj
      have hD : e * t₀ ^ 2 + e * t i ^ 2 ≠ 0 := hi'.2
      have h2j := h₂ j hj'.1
      rw [← show t i = t j from htij] at h2j
      exact hinj i hi'.1 j hj'.1 (regular_fiber_unique h2 hD (h₂ i hi'.1) h2j) htij
    · intro i hi
      have hi' := Finset.mem_filter.mp hi
      have hD : e * (t i + t₀) ^ 2 ≠ 0 := by rw [← h9]; exact hi'.2
      have hne : (t i + t₀) ^ 2 ≠ 0 := right_ne_zero_of_mul hD
      have := hH i hi'.1
      rw [h11] at this
      exact (mul_eq_zero.mp this).resolve_left hne
  omega

/-! ## N7: the affine torus bound -/

/-- **N7 (`torus_bound_affine`).** Over a field with `2 = 0`, let `Δ = a d e + b c f ≠ 0`. A
finite family of points `(u_i, t_i)`, pairwise distinct, with `t_i ≠ 0` and
`u² (a + b t) = c u + d t = t² (e u + f)` has at most three members. -/
theorem torus_bound_affine (h2 : (2 : K) = 0) {a b c d e f : K}
    (hΔ : a * d * e + b * c * f ≠ 0) {ι : Type v} (S : Finset ι) (u t : ι → K)
    (ht : ∀ i ∈ S, t i ≠ 0)
    (h₁ : ∀ i ∈ S, u i ^ 2 * (a + b * t i) = c * u i + d * t i)
    (h₂ : ∀ i ∈ S, c * u i + d * t i = t i ^ 2 * (e * u i + f))
    (hinj : ∀ i ∈ S, ∀ j ∈ S, u i = u j → t i = t j → i = j) : S.card ≤ 3 := by
  by_cases hs : ∃ i ∈ S, c + e * t i ^ 2 = 0
  · obtain ⟨i₀, hi₀, hD⟩ := hs
    obtain ⟨hc, hd⟩ := singular_parameter h2 (ht i₀ hi₀) hD (h₂ i₀ hi₀)
    exact torus_bound_singular h2 hc hd hΔ S u t ht h₁ h₂ hinj
  · push Not at hs
    refine le_trans ?_ (natDegree_elimH_le a b c d e f)
    refine card_le_natDegree_of_injOn S t (elimH_ne_zero h2 hΔ) ?_ ?_
    · intro i hi j hj htij
      have h2j := h₂ j hj
      rw [← show t i = t j from htij] at h2j
      exact hinj i hi j hj (regular_fiber_unique h2 (hs i hi) (h₂ i hi) h2j) htij
    · intro i hi
      exact eval_elimH_eq_zero h2 (ht i hi) (h₁ i hi) (h₂ i hi)

/-- `torus_bound_affine` with the characteristic as an instance. -/
theorem torus_bound_affine_charP [CharP K 2] {a b c d e f : K}
    (hΔ : a * d * e + b * c * f ≠ 0) {ι : Type v} (S : Finset ι) (u t : ι → K)
    (ht : ∀ i ∈ S, t i ≠ 0)
    (h₁ : ∀ i ∈ S, u i ^ 2 * (a + b * t i) = c * u i + d * t i)
    (h₂ : ∀ i ∈ S, c * u i + d * t i = t i ^ 2 * (e * u i + f))
    (hinj : ∀ i ∈ S, ∀ j ∈ S, u i = u j → t i = t j → i = j) : S.card ≤ 3 :=
  torus_bound_affine (by exact_mod_cast CharP.cast_eq_zero K 2) hΔ S u t ht h₁ h₂ hinj

end Core

end YangBounds.Rigid

#print axioms YangBounds.Rigid.card_le_natDegree_of_injOn
#print axioms YangBounds.Rigid.eval_elimH
#print axioms YangBounds.Rigid.natDegree_elimH_le
#print axioms YangBounds.Rigid.elim_identity_six
#print axioms YangBounds.Rigid.elimH_ne_zero
#print axioms YangBounds.Rigid.chart_fiber
#print axioms YangBounds.Rigid.eval_elimH_eq_zero
#print axioms YangBounds.Rigid.regular_fiber_unique
#print axioms YangBounds.Rigid.singular_parameter
#print axioms YangBounds.Rigid.torus_bound_singular
#print axioms YangBounds.Rigid.torus_bound_affine
#print axioms YangBounds.Rigid.torus_bound_affine_charP
