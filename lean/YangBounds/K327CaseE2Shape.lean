module

public import YangBounds.K327Defs
public import YangBounds.K327Spaces
public import YangBounds.K327VectorW
public import YangBounds.K327Decomp

@[expose] public section

/-!
# G-12: the shape for e = 2 (K-30 (a), (c), (d))

Task S6-04 (stage 6, round 2): skeleton, statement G-12 of `lean/prosa/s6_327_bauplan.md`
(Section 3.3), chain link K-30 (a), (c), (d). The proof is open (`sorry`); a later proof task changes only
this file. Part (b) of K-30 (irreducibility) is not part of the short route.
-/

namespace YangBounds
namespace K327

open S4BedingterAusschluss MvPolynomial Module

universe u

variable {K : Type u} [Field K]

/-- **G-12** (K-30 (a), (c), (d)). Let `dim w·P_2 = 5` (`e = 2`).
(a) The kernel of `P_2 → K^34`, `g ↦ w·g`, is `K·g_0` with `deg g_0 = 2`, and `g_0` vanishes
at `ξ(t)` whenever `w_t ≠ 0`.
(c) There are `u_1, u_2 ∈ J` with `J = w·P_2 + K·u_1 + K·u_2`; for every such pair, from
`w·F + u_1·G_1 + u_2·G_2 = 0` with `F ∈ P_3`, `G_1, G_2 ∈ P_1` it follows that
`G_1 = G_2 = 0` and `F ∈ g_0·P_1` (as formal polynomials).
(d) `dim K″ = 21` and `K″ ∩ b_0·K′ = 0`. -/
theorem shape_e2 (alg : BilinearAlgorithm K 3 2 7 34) (hs : Scaled alg)
    (h2 : YangN3Teil3.SN2 alg) {w : Fin 34 → K} (hw : IsW alg w)
    (he : finrank K (wP alg w 2) = 5) :
    (∃ g₀ : MvPolynomial (Fin 2) K, g₀.totalDegree = 2 ∧
      (∀ g : MvPolynomial (Fin 2) K, g.totalDegree ≤ 2 →
        (w * ev (aVec alg 1) (aVec alg 2) g = 0 ↔ ∃ c : K, g = c • g₀)) ∧
      (∀ t, w t ≠ 0 → eval (aPoint alg t) g₀ = 0) ∧
      ∀ u₁ ∈ Jspace alg, ∀ u₂ ∈ Jspace alg,
        Jspace alg = wP alg w 2 ⊔ K ∙ u₁ ⊔ K ∙ u₂ →
        ∀ F G₁ G₂ : MvPolynomial (Fin 2) K, F.totalDegree ≤ 3 → G₁.totalDegree ≤ 1 →
          G₂.totalDegree ≤ 1 →
          w * ev (aVec alg 1) (aVec alg 2) F + u₁ * ev (aVec alg 1) (aVec alg 2) G₁ +
              u₂ * ev (aVec alg 1) (aVec alg 2) G₂ = 0 →
            G₁ = 0 ∧ G₂ = 0 ∧ ∃ l : MvPolynomial (Fin 2) K, l.totalDegree ≤ 1 ∧ F = g₀ * l) ∧
      (∃ u₁ ∈ Jspace alg, ∃ u₂ ∈ Jspace alg, Jspace alg = wP alg w 2 ⊔ K ∙ u₁ ⊔ K ∙ u₂) ∧
      finrank K (Kpp alg) = 21 ∧
      Kpp alg ⊓ (Kprime alg).map (LinearMap.mulLeft K (bVec alg 0)) = ⊥ := by
  sorry

end K327
end YangBounds
