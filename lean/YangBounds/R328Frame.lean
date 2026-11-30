module

public import YangBounds.R328Defs
public import YangBounds.FamFrame
public import YangBounds.K327APoints

@[expose] public section

/-!
# L-09, L-36, L-10: the frame with separated values of `b_0` (5R)

Task S12-10 (stage 12, round 3): skeleton, statements L-09, L-36 and L-10 of
`lean/prosa/s12_328_bauplan.md` (Section 6.2, steps (5R.1) to (5R.4); Section 11.2).

* L-09 (`pair_b0`, (5R.1) and (5R.3)): for two forms of rank 2 that are not proportional, the
  numerator of `b_0(t) − b_0(t′)` after the change of basis is a polynomial function in the 13
  entries of `(S, T)` that does not vanish everywhere.
* L-36 (`b0_change`, (5R.2), corrected wording, see the addendum to Section 6.2 of the plan):
  after the change of basis `A ↦ S·A·T` and scaling to (SC), `b_0(t)` is
  `(sᵀ M_t τ_1ᵀ) / (sᵀ M_t τ_0ᵀ)`. The denominator is the value of the changed form at `e_{00}`.
  It is **not** non-zero for every invertible `S`, `T`; the statement therefore assumes (SN1)
  for the changed algorithm (all these denominators non-zero), which is exactly the hypothesis
  under which the scaled algorithm `scaleAlg` exists, and which the choice of `(S, T)` in
  (5R.4) provides (via `K327.lemmaA_with_factor`).
* L-10 (`frame_b0`, (5R)): over an infinite field, every algorithm without zero forms gives one
  of the same length with (SC), (SN2), (FE) and (FB). Model: `Fam.frame_gen` with one more
  factor in `K327.lemmaA_with_factor`.

L-09 and L-10 carry a `sorry`. L-36 is proved here (from `K327.apoints_change_unit` and
`K327.apoints_scale_alpha_apply`).
-/

namespace YangBounds
namespace R328

open S4BedingterAusschluss K327 Fam Fam3 Module Matrix
open S8 (f0N)

universe u

variable {K : Type u} [Field K]

/-- The numerator of `b_0(t) − b_0(t′)` after the change of basis with `S = matS x`,
`T = matT x` (plan, (5R.3)): with `τ_j` the row `j` of `T` and `s` the column `0` of `S`,
`(sᵀMτ_1ᵀ)(sᵀM′τ_0ᵀ) − (sᵀM′τ_1ᵀ)(sᵀMτ_0ᵀ)`. -/
def b0num (α α' : Matrix (Fin 3) (Fin 2) K →ₗ[K] K) (x : YangN3Teil2.Var → K) : K :=
  ((coeffMat α *ᵥ fun y => YangN3Teil2.matT x 1 y) ᵥ* YangN3Teil2.matS x) 0 *
      ((coeffMat α' *ᵥ fun y => YangN3Teil2.matT x 0 y) ᵥ* YangN3Teil2.matS x) 0 -
    ((coeffMat α' *ᵥ fun y => YangN3Teil2.matT x 1 y) ᵥ* YangN3Teil2.matS x) 0 *
      ((coeffMat α *ᵥ fun y => YangN3Teil2.matT x 0 y) ᵥ* YangN3Teil2.matS x) 0

/-- **L-09** ((5R.1), (5R.3)). For two forms of rank 2 that are not proportional, there is a
polynomial function in the entries of `(S, T)` that does not vanish everywhere and whose
non-vanishing forces the numerator `b0num` to be non-zero. -/
theorem pair_b0 [Infinite K] (α α' : Matrix (Fin 3) (Fin 2) K →ₗ[K] K)
    (hr : (coeffMat α).rank = 2) (hr' : (coeffMat α').rank = 2)
    (hI : ¬ ∃ c : K, c ≠ 0 ∧ α' = c • α) :
    ∃ g : (YangN3Teil2.Var → K) → K, YangN3Teil2.IsNonzeroPolyFun g ∧
      ∀ x, g x ≠ 0 → b0num α α' x ≠ 0 := by
  sorry

/-- **L-36** ((5R.2), corrected quantifier). For invertible `S`, `T` **such that the changed
algorithm satisfies (SN1)** (all values at `e_{00}` non-zero), the value at `e_{00}` of the
changed form `t` is non-zero, and after scaling to (SC) the new `b_0(t)` is
`(sᵀ M_t τ_1ᵀ) / (sᵀ M_t τ_0ᵀ)` (`τ_j` the row `j` of `T`, `s` the column `0` of `S`). -/
theorem b0_change {m r : ℕ} (alg : BilinearAlgorithm K 3 2 m r)
    (S : Matrix (Fin 3) (Fin 3) K) (T : Matrix (Fin 2) (Fin 2) K)
    (hS : IsUnit S.det) (hT : IsUnit T.det)
    (h1 : YangN3Teil3.SN1 (YangN3Teil2.changeBasis alg S T hS hT)) (t : Fin r) :
    ((coeffMat (alg.alpha t) *ᵥ fun y => T 0 y) ᵥ* S) 0 ≠ 0 ∧
      bVec (scaleAlg (YangN3Teil2.changeBasis alg S T hS hT) h1) 0 t =
        ((coeffMat (alg.alpha t) *ᵥ fun y => T 1 y) ᵥ* S) 0 /
          ((coeffMat (alg.alpha t) *ᵥ fun y => T 0 y) ᵥ* S) 0 := by
  have h00 := apoints_change_unit alg S T hS hT t 0 0
  have h01 := apoints_change_unit alg S T hS hT t 0 1
  refine ⟨?_, ?_⟩
  · rw [← h00]
    exact h1 t
  · show (scaleAlg (YangN3Teil2.changeBasis alg S T hS hT) h1).alpha t (unitMatrix 0 1) = _
    rw [apoints_scale_alpha_apply, h00, h01]

/-- **L-10** ((5R), frame with separated values of `b_0`). Over an infinite field, every
algorithm of length `r` for `⟨3,2,m⟩` without zero forms gives one of length `r` with (SC),
(SN2), (FE) and (FB). -/
theorem frame_b0 [Infinite K] {m r : ℕ} (alg : BilinearAlgorithm K 3 2 m r)
    (h0 : ∀ t, alg.alpha t ≠ 0) :
    ∃ alg' : BilinearAlgorithm K 3 2 m r,
      Scaled alg' ∧ YangN3Teil3.SN2 alg' ∧ FiberProp alg' ∧ B0Sep alg' := by
  sorry

end R328
end YangBounds
