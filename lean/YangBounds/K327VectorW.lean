module

public import YangBounds.K327Defs
public import YangBounds.K327Restfall
public import YangBounds.K327Basics
public import YangBounds.K327Spaces

@[expose] public section

/-!
# G-05: the vector w and the number e (K-23)

Task S6-04 (stage 6, round 2): skeleton, statement G-05 of `lean/prosa/s6_327_bauplan.md`
(Section 3.3), chain link K-23. The proof is open (`sorry`); a later proof task changes only
this file.
-/

namespace YangBounds
namespace K327

open S4BedingterAusschluss MvPolynomial Module

universe u

variable {K : Type u} [Field K]

/-- **G-05** (K-23). For a scaled algorithm with (SN2) there is a `w` as in K-23 (`w = f_0(v)`,
`0 ≠ v ∈ Ŝ`). Every such `w` lies in `J`, is not zero, `f_0(N) = w·P_1` has dimension 3,
`w·P_2 ⊆ J`, `w·P_3 ⊆ K′`, and `dim w·P_2 ∈ {5, 6}` (that is `e = dim w·P_2 − 3 ∈ {2, 3}`).
Two such `w` differ by a nonzero factor (so `e` does not depend on the choice). -/
theorem vector_w (alg : BilinearAlgorithm K 3 2 7 34) (hs : Scaled alg)
    (h2 : YangN3Teil3.SN2 alg) :
    (∃ w, IsW alg w) ∧
      (∀ w, IsW alg w →
        w ∈ Jspace alg ∧ w ≠ 0 ∧
          (YangN3Teil3.N alg).map (YangN3Teil3.φ alg 0) = wP alg w 1 ∧
          finrank K (wP alg w 1) = 3 ∧
          wP alg w 2 ≤ Jspace alg ∧ wP alg w 3 ≤ Kprime alg ∧
          (finrank K (wP alg w 2) = 5 ∨ finrank K (wP alg w 2) = 6)) ∧
      ∀ w w', IsW alg w → IsW alg w' → ∃ c : K, c ≠ 0 ∧ w' = c • w := by
  sorry

end K327
end YangBounds
