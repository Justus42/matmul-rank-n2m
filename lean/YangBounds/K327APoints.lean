module

public import YangBounds.K327Defs
public import YangBounds.K327Scale

@[expose] public section

/-!
# G-26: a-points under change of basis (K-33 (iv), (v); K-10, rank)

Task S6-04 (stage 6, round 2): skeleton, statement G-26 of `lean/prosa/s6_327_bauplan.md`
(Section 3.3, frame), chain link K-33 (iv), (v) and K-10 (rank). The proof is open (`sorry`); a later proof task changes
only this file.
-/

namespace YangBounds
namespace K327

open S4BedingterAusschluss MvPolynomial Module Matrix

universe u

variable {K : Type u} [Field K]

/-- **G-26** (K-33 (iv), (v); K-10, rank). Let no `α_t` be zero, `x` a point with `det S ≠ 0`,
`det T ≠ 0`, `alg′` the change of basis by `(S, T) = (matS x, matT x)` with (SN1), and `â` its
scaling (the normal form). Then
(v) `t` and `t′` have the same `a`-point in `â` exactly when `α_t·pᵀ`, `α_{t′}·pᵀ` are linearly
dependent (`p` the first row of `T`);
(iv) if `α_{t′} = c·α_t` with `c ≠ 0`, then `â` has equal forms at `t` and `t′`;
(rank) the forms of `alg′` have the ranks of the forms of `alg`. -/
theorem apoint_change {m r : ℕ} (alg : BilinearAlgorithm K 3 2 m r)
    (h0 : ∀ t, alg.alpha t ≠ 0) (x : YangN3Teil2.Var → K)
    (hS : IsUnit (YangN3Teil2.matS x).det) (hT : IsUnit (YangN3Teil2.matT x).det)
    (h1 : YangN3Teil3.SN1
      (YangN3Teil2.changeBasis alg (YangN3Teil2.matS x) (YangN3Teil2.matT x) hS hT)) :
    (∀ t t', aPoint (scaleAlg (YangN3Teil2.changeBasis alg (YangN3Teil2.matS x)
          (YangN3Teil2.matT x) hS hT) h1) t =
        aPoint (scaleAlg (YangN3Teil2.changeBasis alg (YangN3Teil2.matS x)
          (YangN3Teil2.matT x) hS hT) h1) t' ↔
      ¬ LinearIndependent K ![coeffMat (alg.alpha t) *ᵥ YangN3Teil2.rowT x,
        coeffMat (alg.alpha t') *ᵥ YangN3Teil2.rowT x]) ∧
    (∀ t t', (∃ c : K, c ≠ 0 ∧ alg.alpha t' = c • alg.alpha t) →
      (scaleAlg (YangN3Teil2.changeBasis alg (YangN3Teil2.matS x)
          (YangN3Teil2.matT x) hS hT) h1).alpha t' =
        (scaleAlg (YangN3Teil2.changeBasis alg (YangN3Teil2.matS x)
          (YangN3Teil2.matT x) hS hT) h1).alpha t) ∧
    ∀ t, (coeffMat ((YangN3Teil2.changeBasis alg (YangN3Teil2.matS x)
          (YangN3Teil2.matT x) hS hT).alpha t)).rank = (coeffMat (alg.alpha t)).rank := by
  sorry

end K327
end YangBounds
