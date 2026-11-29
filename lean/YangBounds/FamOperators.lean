module

public import YangBounds.FamSatzG
public import YangBounds.FamGM
public import YangBounds.FamBrent
public import YangBounds.FamRestfall
public import YangBounds.K327Operators

@[expose] public section

/-!
# F-18: the operators `τ`, `ν` for the family

Task S8-07 (stage 8, round 3): skeleton, statement F-18 of `lean/prosa/s8_familie_bauplan.md`
(Section 3.3, Glied 9). The proof is `sorry` in the skeleton; a later task proves it in this
file (model: `K327.operators` in `K327Operators.lean`, there for `m = 7`, `r = 34` and with
the hypothesis `IsW`, which is dropped here).
-/

namespace YangBounds
namespace Fam

open S4BedingterAusschluss K327 Module
open S8 (f0N)

universe u

variable {K : Type u} [Field K]

/-- **F-18** (Glied 9). With `K_Y = K″|_Y`: `dim K_Y = 9k + 4`; `K_Y` is an `𝒜`-module; there
are linear `τ`, `ν` on `K^r` that map `K_Y` into itself, commute with `a_1·`, `a_2·` on `K_Y`,
satisfy `b_0²·m = b_0·τ(m) − ν(m)` on `K_Y`, and `κ(j)|_Y = −τ(j|_Y)`,
`(b_0·π(j))|_Y = −ν(j|_Y)` for `j = Σ y_k q_k`. -/
theorem operators_fam (k : ℕ) (hk : 1 ≤ k)
    (alg : BilinearAlgorithm K 3 2 (5 * k + 2) (24 * k + 10)) (hs : Scaled alg)
    (h2 : YangN3Teil3.SN2 alg) (hf : FiberProp alg) :
    finrank K ((Kpp alg).map (onSet (Yset alg))) = 9 * k + 4 ∧
      IsAModule alg ((Kpp alg).map (onSet (Yset alg))) ∧
      ∃ τ ν : (Fin (24 * k + 10) → K) →ₗ[K] (Fin (24 * k + 10) → K),
        (∀ m ∈ (Kpp alg).map (onSet (Yset alg)),
          τ m ∈ (Kpp alg).map (onSet (Yset alg)) ∧ ν m ∈ (Kpp alg).map (onSet (Yset alg))) ∧
        (∀ m ∈ (Kpp alg).map (onSet (Yset alg)), ∀ i : Fin 3, i ≠ 0 →
          τ (aVec alg i * m) = aVec alg i * τ m ∧ ν (aVec alg i * m) = aVec alg i * ν m) ∧
        (∀ m ∈ (Kpp alg).map (onSet (Yset alg)),
          bVec alg 0 * bVec alg 0 * m = bVec alg 0 * τ m - ν m) ∧
        ∀ y : Fin (5 * k + 2) → K,
          onSet (Yset alg) (kappa alg y) = -τ (onSet (Yset alg) (jv alg y)) ∧
          onSet (Yset alg) (bVec alg 0 * piv alg y) = -ν (onSet (Yset alg) (jv alg y)) := by
  sorry

end Fam
end YangBounds
