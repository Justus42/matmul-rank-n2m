module

public import YangBounds.K327Defs
public import YangBounds.K327Spaces
public import YangBounds.K327VectorW
public import YangBounds.K327Decomp

@[expose] public section

/-!
# G-09: the closing lemma (K-27)

Task S6-04 (stage 6, round 2): skeleton, statement G-09 of `lean/prosa/s6_327_bauplan.md`
(Section 3.3), chain link K-27. The proof is open (`sorry`); a later proof task changes only
this file.
-/

namespace YangBounds
namespace K327

open S4BedingterAusschluss MvPolynomial Module

universe u

variable {K : Type u} [Field K]

/-- **G-09** (K-27, closing lemma). If `dim K″ = 21` and (KS) holds for `w`, then
`K″ = K′ ⊕ Θ(J³_0)`, `K″` is an `𝒜`-module, and `J³_0 ⊆ (w·P_2)³`. -/
theorem closing_lemma (alg : BilinearAlgorithm K 3 2 7 34) (hs : Scaled alg)
    (h2 : YangN3Teil3.SN2 alg) {w : Fin 34 → K} (hw : IsW alg w)
    (h21 : finrank K (Kpp alg) = 21) (hKS : KS alg w) :
    Kpp alg = Kprime alg ⊔ (J30 alg).map (Theta alg) ∧
      Disjoint (Kprime alg) ((J30 alg).map (Theta alg)) ∧
      IsAModule alg (Kpp alg) ∧
      ∀ j ∈ J30 alg, ∀ i, j i ∈ wP alg w 2 := by
  sorry

end K327
end YangBounds
