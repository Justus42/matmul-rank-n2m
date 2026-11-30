module

public import YangBounds.R328Defs

@[expose] public section

/-!
# L-21: the pencil lemma (5.16)

Task S12-10 (stage 12, round 3): skeleton, statement L-21 of `lean/prosa/s12_328_bauplan.md`
(Section 6.3, step (5.16); Section 11.2). Pure linear algebra over a field, for an arbitrary
vector space `E`. Carries a `sorry`.

Also the abbreviation `det2 p q = p 0 * q 1 − p 1 * q 0` for `p q : Fin 2 → K` (plan,
Section 11.1), used by L-21 and L-26.
-/

namespace YangBounds
namespace R328

universe u

variable {K : Type u} [Field K]

/-- `det2 p q = p_0·q_1 − p_1·q_0`, the determinant of the `2 × 2` matrix with rows `p`, `q`. -/
def det2 (p q : Fin 2 → K) : K := p 0 * q 1 - p 1 * q 0

/-- **L-21** ((5.16), pencil lemma). Let `R, S : E → K²` be linear, and let `X_1, X_2, X_3`
be three distinct scalars such that for each `i` all vectors `(X_i·R − S)(v)` lie on a line
through `0` (`det2` of any two is zero). Then either (A1) some `λ ≠ 0` annihilates all values
of `R` and of `S`, or (A2) some non-zero linear form `f` on `E` has `R = S = 0` on `ker f`. -/
theorem pencil {E : Type*} [AddCommGroup E] [Module K E] (R S : E →ₗ[K] (Fin 2 → K))
    (X : Fin 3 → K) (hX : Function.Injective X)
    (h : ∀ i v w, det2 (X i • R v - S v) (X i • R w - S w) = 0) :
    (∃ l : Fin 2 → K, l ≠ 0 ∧ ∀ v, l 0 * R v 0 + l 1 * R v 1 = 0 ∧ l 0 * S v 0 + l 1 * S v 1 = 0) ∨
      (∃ f : E →ₗ[K] K, f ≠ 0 ∧ ∀ v, f v = 0 → R v = 0 ∧ S v = 0) := by
  sorry

end R328
end YangBounds
