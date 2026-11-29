module

public import YangBounds.K327Defs
public import YangBounds.K327VectorW
public import YangBounds.K327Decomp
public import YangBounds.K327Closing
public import YangBounds.K327CaseE3SatzR
public import YangBounds.K327CaseE2SatzR

@[expose] public section

/-!
# G-17: Satz G, part (GM) (K-35, step 0)

Task S6-04 (stage 6, round 2): skeleton, composition G-17 of `lean/prosa/s6_327_bauplan.md`
(Section 3.4), chain link K-35 (GM). This statement is **proved** here from G-05, G-06, G-09,
G-11 and G-13 (each proved in its own file); it has no `sorry` of its own.
-/

namespace YangBounds
namespace K327

open S4BedingterAusschluss MvPolynomial Module

universe u

variable {K : Type u} [Field K]

/-- **G-17** (K-35 (GM)). For a scaled algorithm with (SN2) and `w` as in K-23:
`dim K″ = 21`, `K″` is an `𝒜`-module, `K″ = K′ ⊕ Θ(J³_0)`, `J³_0 ⊆ (w·P_2)³` and
`K^34 = K″ + b_0·K′`. -/
theorem satzG_GM (alg : BilinearAlgorithm K 3 2 7 34) (hs : Scaled alg)
    (h2 : YangN3Teil3.SN2 alg) {w : Fin 34 → K} (hw : IsW alg w) :
    finrank K (Kpp alg) = 21 ∧ IsAModule alg (Kpp alg) ∧
      Kpp alg = Kprime alg ⊔ (J30 alg).map (Theta alg) ∧
      Disjoint (Kprime alg) ((J30 alg).map (Theta alg)) ∧
      (∀ j ∈ J30 alg, ∀ i, j i ∈ wP alg w 2) ∧
      Kpp alg ⊔ (Kprime alg).map (LinearMap.mulLeft K (bVec alg 0)) = ⊤ := by
  have hKS : KS alg w ∧ finrank K (Kpp alg) = 21 := by
    obtain ⟨-, -, -, -, -, -, he⟩ := (vector_w alg hs h2).2.1 w hw
    rcases he with he | he
    · exact satzR_e2 alg hs h2 hw he
    · exact satzR_e3 alg hs h2 hw he
  obtain ⟨hsum, hdisj, hmod, hJ⟩ := closing_lemma alg hs h2 hw hKS.2 hKS.1
  exact ⟨hKS.2, hmod, hsum, hdisj, hJ, (decomposition alg hs h2).1⟩

end K327
end YangBounds
