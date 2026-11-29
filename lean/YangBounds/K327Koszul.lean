module

public import YangBounds.K327Defs

@[expose] public section

/-!
# G-14: Koszul in degree 2, dehomogenised (K-3)

Task S6-04 (stage 6, round 2): skeleton, statement G-14 of `lean/prosa/s6_327_bauplan.md`
(Section 3.3), chain link K-3. The proof is open (`sorry`); a later proof task changes only
this file.
-/

namespace YangBounds
namespace K327

open S4BedingterAusschluss MvPolynomial Module

universe u

variable {K : Type u} [Field K]

/-- **G-14** (K-3, dehomogenised form). Over any field: if `φ_0, φ_1, φ_2` have degree `≤ 2` and
`φ_0 + a_1·φ_1 + a_2·φ_2 = 0` as a polynomial, then `φ_i = Σ_k ψ_{ik}·a_k` (`a_0 = 1`) with
`ψ_{ik}` of degree `≤ 1`, `ψ_{ii} = 0` and `ψ_{ki} = −ψ_{ik}`. -/
theorem koszul_deg2 (φ : Fin 3 → MvPolynomial (Fin 2) K) (hφ : ∀ i, (φ i).totalDegree ≤ 2)
    (h : φ 0 + X 0 * φ 1 + X 1 * φ 2 = 0) :
    ∃ ψ : Fin 3 → Fin 3 → MvPolynomial (Fin 2) K,
      (∀ i k, (ψ i k).totalDegree ≤ 1) ∧ (∀ i, ψ i i = 0) ∧ (∀ i k, ψ k i = -ψ i k) ∧
        ∀ i, φ i = ∑ k, ψ i k * Xa k := by
  sorry

end K327
end YangBounds
