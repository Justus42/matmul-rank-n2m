module

public import YangBounds.R328Defs

@[expose] public section

/-!
# L-21: the pencil lemma (5.16)

Task S12-10 (stage 12, round 3): skeleton, statement L-21 of `lean/prosa/s12_328_bauplan.md`
(Section 6.3, step (5.16); Section 11.2). Pure linear algebra over a field, for an arbitrary
vector space `E`. Proof: task S12-14 (stage 12, round 4), without `sorry`; helper lemmas
`quad_zero`, `det2_cramer`, `eq_zero_of_det2`, `det2_trans`.

Also the abbreviation `det2 p q = p 0 * q 1 − p 1 * q 0` for `p q : Fin 2 → K` (plan,
Section 11.1), used by L-21 and L-26.
-/

namespace YangBounds
namespace R328

universe u

variable {K : Type u} [Field K]

/-- `det2 p q = p_0·q_1 − p_1·q_0`, the determinant of the `2 × 2` matrix with rows `p`, `q`. -/
def det2 (p q : Fin 2 → K) : K := p 0 * q 1 - p 1 * q 0

/-- A polynomial `X²·A − X·B + C` with three distinct roots is zero. -/
theorem quad_zero (X : Fin 3 → K) (hX : Function.Injective X) (A B C : K)
    (e : ∀ i, X i ^ 2 * A - X i * B + C = 0) : A = 0 ∧ B = 0 ∧ C = 0 := by
  have d : ∀ i j : Fin 3, i ≠ j → X i - X j ≠ 0 := fun i j hij =>
    sub_ne_zero.mpr fun h => hij (hX h)
  have d01 := d 0 1 (by decide)
  have d02 := d 0 2 (by decide)
  have d12 := d 1 2 (by decide)
  have hA : A * ((X 0 - X 1) * (X 0 - X 2) * (X 1 - X 2)) = 0 := by
    linear_combination (e 0) * (X 1 - X 2) - (e 1) * (X 0 - X 2) + (e 2) * (X 0 - X 1)
  have hA0 : A = 0 := by
    rcases mul_eq_zero.mp hA with h | h
    · exact h
    · exact absurd h (mul_ne_zero (mul_ne_zero d01 d02) d12)
  have hB : B * (X 0 - X 1) = 0 := by
    linear_combination e 1 - e 0 - (X 1 ^ 2 - X 0 ^ 2) * hA0
  have hB0 : B = 0 := (mul_eq_zero.mp hB).resolve_right d01
  refine ⟨hA0, hB0, ?_⟩
  linear_combination e 0 + X 0 * hB0 - X 0 ^ 2 * hA0

/-- In `K²`: `det(p, q)·x = det(x, q)·p − det(x, p)·q`. -/
theorem det2_cramer (p q x : Fin 2 → K) (k : Fin 2) :
    det2 p q * x k = det2 x q * p k - det2 x p * q k := by
  fin_cases k <;> simp [det2] <;> ring

/-- In `K²`: if `det(p, q) ≠ 0`, `det(x, p) = 0` and `det(x, q) = 0`, then `x = 0`. -/
theorem eq_zero_of_det2 {p q x : Fin 2 → K} (hpq : det2 p q ≠ 0) (hp : det2 x p = 0)
    (hq : det2 x q = 0) : x = 0 := by
  funext k
  have e := det2_cramer p q x k
  rw [hp, hq, zero_mul, zero_mul, sub_zero] at e
  exact (mul_eq_zero.mp e).resolve_left hpq

/-- In `K²`: if `q ≠ 0`, `det(p, q) = 0` and `det(q, s) = 0`, then `det(p, s) = 0`. -/
theorem det2_trans {p q s : Fin 2 → K} (hq : q ≠ 0) (hpq : det2 p q = 0)
    (hqs : det2 q s = 0) : det2 p s = 0 := by
  have e : ∀ k, det2 p s * q k = 0 := by
    intro k
    have h1 : det2 p s * q k = det2 q s * p k + det2 p q * s k := by
      fin_cases k <;> simp [det2] <;> ring
    rw [h1, hpq, hqs, zero_mul, zero_mul, add_zero]
  by_contra hps
  apply hq
  funext k
  exact (mul_eq_zero.mp (e k)).resolve_left hps

/-- **L-21** ((5.16), pencil lemma). Let `R, S : E → K²` be linear, and let `X_1, X_2, X_3`
be three distinct scalars such that for each `i` all vectors `(X_i·R − S)(v)` lie on a line
through `0` (`det2` of any two is zero). Then either (A1) some `λ ≠ 0` annihilates all values
of `R` and of `S`, or (A2) some non-zero linear form `f` on `E` has `R = S = 0` on `ker f`. -/
theorem pencil {E : Type*} [AddCommGroup E] [Module K E] (R S : E →ₗ[K] (Fin 2 → K))
    (X : Fin 3 → K) (hX : Function.Injective X)
    (h : ∀ i v w, det2 (X i • R v - S v) (X i • R w - S w) = 0) :
    (∃ l : Fin 2 → K, l ≠ 0 ∧ ∀ v, l 0 * R v 0 + l 1 * R v 1 = 0 ∧ l 0 * S v 0 + l 1 * S v 1 = 0) ∨
      (∃ f : E →ₗ[K] K, f ≠ 0 ∧ ∀ v, f v = 0 → R v = 0 ∧ S v = 0) := by
  -- (i), (ii), (iii): the three coefficients of the quadratic polynomial vanish
  have hc : ∀ v w, det2 (R v) (R w) = 0 ∧
      det2 (R v) (S w) + det2 (S v) (R w) = 0 ∧ det2 (S v) (S w) = 0 := by
    intro v w
    apply quad_zero X hX
    intro i
    have := h i v w
    simp only [det2, Pi.sub_apply, Pi.smul_apply, smul_eq_mul] at this ⊢
    linear_combination this
  -- `λ = (p_1, −p_0)` annihilates every `y` with `det(p, y) = 0`
  have hlin : ∀ p y : Fin 2 → K, det2 p y = 0 → p 1 * y 0 + -p 0 * y 1 = 0 := by
    intro p y hy
    simp only [det2] at hy
    linear_combination -hy
  have hne : ∀ p : Fin 2 → K, p ≠ 0 → (![p 1, -p 0] : Fin 2 → K) ≠ 0 := by
    intro p hp h0
    apply hp
    funext k
    have e0 := congrFun h0 0
    have e1 := congrFun h0 1
    simp at e0 e1
    fin_cases k
    · simpa using e1
    · simpa using e0
  by_cases hR : ∀ v, R v = 0
  · by_cases hS : ∀ v, S v = 0
    · refine Or.inl ⟨![1, 0], fun h0 => by simpa using congrFun h0 0, fun v => ?_⟩
      simp [hR v, hS v]
    · push Not at hS
      obtain ⟨w0, hw0⟩ := hS
      refine Or.inl ⟨![S w0 1, -S w0 0], hne _ hw0, fun v => ?_⟩
      simp only [Matrix.cons_val_zero, Matrix.cons_val_one]
      refine ⟨by simp [hR v], hlin _ _ (hc w0 v).2.2⟩
  push Not at hR
  obtain ⟨v0, hv0⟩ := hR
  by_cases hS : ∀ v, S v = 0
  · refine Or.inl ⟨![R v0 1, -R v0 0], hne _ hv0, fun v => ?_⟩
    simp only [Matrix.cons_val_zero, Matrix.cons_val_one]
    refine ⟨hlin _ _ (hc v0 v).1, by simp [hS v]⟩
  push Not at hS
  obtain ⟨w0, hw0⟩ := hS
  by_cases hpq : det2 (R v0) (S w0) = 0
  · refine Or.inl ⟨![R v0 1, -R v0 0], hne _ hv0, fun v => ?_⟩
    simp only [Matrix.cons_val_zero, Matrix.cons_val_one]
    exact ⟨hlin _ _ (hc v0 v).1, hlin _ _ (det2_trans hw0 hpq (hc w0 v).2.2)⟩
  -- (A2) with `f(v) = det(R(v), S(w_0))`
  let f : E →ₗ[K] K := S w0 1 • (LinearMap.proj 0 ∘ₗ R) - S w0 0 • (LinearMap.proj 1 ∘ₗ R)
  have hf : ∀ v, f v = det2 (R v) (S w0) := by
    intro v
    simp only [f, det2, LinearMap.sub_apply, LinearMap.smul_apply, LinearMap.comp_apply,
      LinearMap.proj_apply, smul_eq_mul]
    ring
  refine Or.inr ⟨f, fun h0 => hpq ?_, fun v hv => ?_⟩
  · rw [← hf, h0, LinearMap.zero_apply]
  rw [hf] at hv
  have hRv : R v = 0 := eq_zero_of_det2 hpq (hc v v0).1 hv
  refine ⟨hRv, eq_zero_of_det2 hpq ?_ (hc v w0).2.2⟩
  have := (hc v v0).2.1
  rw [hRv] at this
  simpa [det2] using this

end R328
end YangBounds
