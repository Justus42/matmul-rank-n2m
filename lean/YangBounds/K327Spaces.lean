module

public import YangBounds.K327Defs
public import YangBounds.K327Restfall
public import YangBounds.K327Basics

@[expose] public section

/-!
# G-03: the spaces J, K′, f_0(N), f_0(Ŝ) (K-21)

Task S6-04 (stage 6, round 2): skeleton, statement G-03 of `lean/prosa/s6_327_bauplan.md`
(Section 3.3), chain link K-21. The proof is open (`sorry`); a later proof task changes only
this file.
-/

namespace YangBounds
namespace K327

open S4BedingterAusschluss MvPolynomial Module

universe u

variable {K : Type u} [Field K]

/-- **G-03** (K-21). For a scaled algorithm with (SN2): `J = f_0(U)` is `span q_k`, the `q_k` are
linearly independent, `dim K′ = 13`, `K′ = J + a_1·J + a_2·J`,
`f_0(N) = {j ∈ J : a_1·j ∈ J, a_2·j ∈ J}` of dimension 3 and
`f_0(Ŝ) = {j ∈ f_0(N) : a_1·j ∈ f_0(N), a_2·j ∈ f_0(N)}` of dimension 1. -/
theorem spaces (alg : BilinearAlgorithm K 3 2 7 34) (hs : Scaled alg)
    (h2 : YangN3Teil3.SN2 alg) :
    YangN3Teil3.J alg = Jspace alg ∧
      LinearIndependent K (qVec alg) ∧
      finrank K (Kprime alg) = 13 ∧
      Kprime alg = Jspace alg ⊔ (Jspace alg).map (LinearMap.mulLeft K (aVec alg 1)) ⊔
        (Jspace alg).map (LinearMap.mulLeft K (aVec alg 2)) ∧
      (YangN3Teil3.N alg).map (YangN3Teil3.φ alg 0) =
        Jspace alg ⊓ (Jspace alg).comap (LinearMap.mulLeft K (aVec alg 1)) ⊓
          (Jspace alg).comap (LinearMap.mulLeft K (aVec alg 2)) ∧
      finrank K ((YangN3Teil3.N alg).map (YangN3Teil3.φ alg 0)) = 3 ∧
      (YangN3Teil3.Ssub alg).map (YangN3Teil3.φ alg 0) =
        (YangN3Teil3.N alg).map (YangN3Teil3.φ alg 0) ⊓
          ((YangN3Teil3.N alg).map (YangN3Teil3.φ alg 0)).comap
            (LinearMap.mulLeft K (aVec alg 1)) ⊓
          ((YangN3Teil3.N alg).map (YangN3Teil3.φ alg 0)).comap
            (LinearMap.mulLeft K (aVec alg 2)) ∧
      finrank K ((YangN3Teil3.Ssub alg).map (YangN3Teil3.φ alg 0)) = 1 := by
  sorry

end K327
end YangBounds
