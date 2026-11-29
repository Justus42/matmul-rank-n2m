module

public import YangBounds.FamDefs
public import YangBounds.K327Basics
public import YangBounds.K327Spaces

@[expose] public section

/-!
# F-03, F-04: basics and spaces of a scaled algorithm, arbitrary `m`, `r`

Task S8-07 (stage 8, round 3): skeleton, statements F-03 and F-04 of
`lean/prosa/s8_familie_bauplan.md` (Section 3.3, Glied 0-a and 0-b). Both proofs are `sorry`
in the skeleton; a later task proves them in this file (model: `K327.scaled_basics` in
`K327Basics.lean` and the lemmas of `K327Spaces.lean`, there for `m = 7`, `r = 34`).
-/

namespace YangBounds
namespace Fam

open S4BedingterAusschluss K327 Module
open S8 (f0N)

universe u

variable {K : Type u} [Field K]

/-- **F-03** (Glied 0-a; `K327.scaled_basics` for arbitrary `m`, `r`). For a scaled algorithm:
(SN1); `f_i(x) = a_i·ℬ(x)`; `φ_0(y) = Σ_k y_k q_k`; every coefficient matrix of `α_t` has
rank 1 or 2, and rank 1 iff `c_1(t) = c_2(t) = 0`. -/
theorem scaled_basics_gen {m r : ℕ} (alg : BilinearAlgorithm K 3 2 m r) (hs : Scaled alg) :
    YangN3Teil3.SN1 alg ∧
      (∀ (i : Fin 3) (x : Matrix (Fin 2) (Fin m) K),
        YangN3Teil3.f alg i x = aVec alg i * YangN3Teil3.bvec alg x) ∧
      (∀ y : Fin m → K, YangN3Teil3.φ alg 0 y = jv alg y) ∧
      (∀ t, (coeffMat (alg.alpha t)).rank = 1 ∨ (coeffMat (alg.alpha t)).rank = 2) ∧
      (∀ t, (coeffMat (alg.alpha t)).rank = 1 ↔ cVec alg 1 t = 0 ∧ cVec alg 2 t = 0) := by
  sorry

/-- **F-04** (Glied 0-b; `K327.spaces` for arbitrary `m`, `r`). For a scaled algorithm:
`J = span q_k`, the `q_k` are linearly independent, `dim J = m`, `φ_0(N) = f_0(N)`,
`φ_0(Ŝ) = V_0`, `φ_0` preserves dimensions, and `rk L = dim Q` implies
`K′ = J + a_1·J + a_2·J`. -/
theorem spaces_gen {m r : ℕ} (alg : BilinearAlgorithm K 3 2 m r) (hs : Scaled alg) :
    YangN3Teil3.J alg = Jspace alg ∧
      LinearIndependent K (qVec alg) ∧
      finrank K (Jspace alg) = m ∧
      (YangN3Teil3.N alg).map (YangN3Teil3.φ alg 0) = f0N alg ∧
      (YangN3Teil3.Ssub alg).map (YangN3Teil3.φ alg 0) = V0 alg ∧
      (∀ p : Submodule K (Fin m → K),
        finrank K (p.map (YangN3Teil3.φ alg 0)) = finrank K p) ∧
      (finrank K (LinearMap.range (YangN3Teil3.L alg)) = finrank K (YangN3Teil3.Kbar alg) →
        Kprime alg = subP1 alg (Jspace alg)) := by
  sorry

end Fam
end YangBounds
