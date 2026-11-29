module

public import YangBounds.K327Defs

@[expose] public section

/-!
# G-15, G-16: interpolation and the fibre decomposition (K-2, K-6)

Task S6-04 (stage 6, round 2): skeleton, statement G-15 and G-16 of `lean/prosa/s6_327_bauplan.md`
(Section 3.3), chain link K-2 and K-6. The proof is open (`sorry`); a later proof task changes only
this file. Both statements belong to one later proof task.
-/

namespace YangBounds
namespace K327

open S4BedingterAusschluss MvPolynomial Module

universe u

variable {K : Type u} [Field K]

/-- **G-15** (K-2, interpolation). Over any field, a function on finitely many points that is
constant on equal points is the evaluation of a polynomial. -/
theorem interpolation {r : ℕ} (ξ : Fin r → Fin 2 → K) (c : Fin r → K)
    (hc : ∀ t t', ξ t = ξ t' → c t = c t') :
    ∃ P : MvPolynomial (Fin 2) K, ∀ t, eval (ξ t) P = c t := by
  sorry

open Classical in
/-- **G-16** (K-6, decomposition of an `𝒜`-module into fibres). Let `M ⊆ K^r` with
`a_1·M ⊆ M` and `a_2·M ⊆ M`; the fibres `T_ξ` and indicators `χ_ξ` are taken for the points
`(a_1(t), a_2(t))`.
(i) `χ_ξ·M ⊆ M`, `f·M ⊆ M` for every polynomial `f`, and `χ_ξ·M = M ∩ K^{T_ξ}`.
(ii) `M` is the direct sum of the `M ∩ K^{T_ξ}`.
(iii) For a union `X` of fibres: `M|_X = M ∩ K^X`, `dim M|_X = Σ_{T_ξ ⊆ X} dim (M ∩ K^{T_ξ})`
and `M ∩ K^X = ⨆_{T_ξ ⊆ X} (M ∩ K^{T_ξ})`.
(iv) `χ_ξ·(𝒜·v) = K·(χ_ξ·v)` for every `v ∈ K^r`. -/
theorem fiber_decomposition {r : ℕ} (a₁ a₂ : Fin r → K) (M : Submodule K (Fin r → K))
    (hM : ∀ x ∈ M, a₁ * x ∈ M ∧ a₂ * x ∈ M) :
    (∀ (ξ : Fin 2 → K), ∀ v ∈ M, fiberInd a₁ a₂ ξ * v ∈ M) ∧
      (∀ P : MvPolynomial (Fin 2) K, ∀ v ∈ M, ev a₁ a₂ P * v ∈ M) ∧
      (∀ ξ : Fin 2 → K,
        M.map (LinearMap.mulLeft K (fiberInd a₁ a₂ ξ)) = M ⊓ KOn (fiberSet a₁ a₂ ξ)) ∧
      M = (⨆ ξ : Fin 2 → K, M ⊓ KOn (fiberSet a₁ a₂ ξ)) ∧
      iSupIndep (fun ξ : Fin 2 → K => M ⊓ KOn (fiberSet a₁ a₂ ξ)) ∧
      (∀ X : Finset (Fin r),
        (∀ t t', pointOf a₁ a₂ t = pointOf a₁ a₂ t' → (t ∈ X ↔ t' ∈ X)) →
          M.map (onSet X) = M ⊓ KOn X ∧
          finrank K (M.map (onSet X)) =
            ∑ ξ ∈ X.image (pointOf a₁ a₂), finrank K ↥(M ⊓ KOn (fiberSet a₁ a₂ ξ)) ∧
          M ⊓ KOn X = ⨆ ξ ∈ X.image (pointOf a₁ a₂), M ⊓ KOn (fiberSet a₁ a₂ ξ)) ∧
      ∀ (ξ : Fin 2 → K) (v : Fin r → K),
        (Submodule.span K (Set.range fun P : MvPolynomial (Fin 2) K => ev a₁ a₂ P * v)).map
            (LinearMap.mulLeft K (fiberInd a₁ a₂ ξ)) =
          K ∙ (fiberInd a₁ a₂ ξ * v) := by
  sorry

end K327
end YangBounds
