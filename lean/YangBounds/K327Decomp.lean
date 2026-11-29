module

public import YangBounds.K327Defs
public import YangBounds.K327Basics
public import YangBounds.K327Spaces
public import YangBounds.K327Brent

@[expose] public section

/-!
# G-06, G-07, G-08: decomposition, condition (D′), ω·J ⊆ K″ (K-24, K-25, K-26)

Task S6-04 (stage 6, round 2): skeleton, statement G-06, G-07 and G-08 of `lean/prosa/s6_327_bauplan.md`
(Section 3.3), chain link K-24, K-25 and K-26. The proof is open (`sorry`); a later proof task changes only
this file. All three statements belong to one later proof task.
-/

namespace YangBounds
namespace K327

open S4BedingterAusschluss MvPolynomial Module

universe u

variable {K : Type u} [Field K]

/-- **G-06** (K-24, decomposition). `K^34 = K″ + b_0·K′` and `dim K″ ≥ 21`. -/
theorem decomposition (alg : BilinearAlgorithm K 3 2 7 34) (hs : Scaled alg)
    (h2 : YangN3Teil3.SN2 alg) :
    Kpp alg ⊔ (Kprime alg).map (LinearMap.mulLeft K (bVec alg 0)) = ⊤ ∧
      21 ≤ finrank K (Kpp alg) := by
  sorry

/-- **G-07** (K-25, condition (D′)). `dim J³_0 = 8`; on `J³_0`,
`Θ(j) = c_1·j_1 + c_2·j_2`; `Θ` is injective on `J³_0`; `Θ(J³_0) ∩ K′ = 0`;
`dim Θ(J³_0) = 8`. -/
theorem condition_D' (alg : BilinearAlgorithm K 3 2 7 34) (hs : Scaled alg)
    (h2 : YangN3Teil3.SN2 alg) :
    finrank K (J30 alg) = 8 ∧
      (∀ j ∈ J30 alg, Theta alg j = cVec alg 1 * j 1 + cVec alg 2 * j 2) ∧
      Set.InjOn (Theta alg) (J30 alg) ∧
      Disjoint ((J30 alg).map (Theta alg)) (Kprime alg) ∧
      finrank K ((J30 alg).map (Theta alg)) = 8 := by
  sorry

/-- **G-08** (K-26). `ω_{ik}·j ∈ K″` for `j ∈ J`, with `ω_{ik} = a_i·b_k − a_k·b_i`
(and `a_0 = 1` by (SC)). -/
theorem omega_mul_J (alg : BilinearAlgorithm K 3 2 7 34) (hs : Scaled alg) :
    ∀ (i k : Fin 3), ∀ j ∈ Jspace alg,
      (aVec alg i * bVec alg k - aVec alg k * bVec alg i) * j ∈ Kpp alg := by
  sorry

end K327
end YangBounds
