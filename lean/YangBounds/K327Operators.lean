module

public import YangBounds.K327Defs
public import YangBounds.K327Brent
public import YangBounds.K327Fibers
public import YangBounds.K327SatzGM
public import YangBounds.K327SatzG

@[expose] public section

/-!
# G-20: the operators τ and ν on Y (K-36)

Task S6-04 (stage 6, round 2): skeleton, statement G-20 of `lean/prosa/s6_327_bauplan.md`
(Section 3.3), chain link K-36. The proof is open (`sorry`); a later proof task changes only
this file. The space `K″|_Y` is embedded in `K^34` (vectors vanishing outside `Y`, `onSet`), and `τ`, `ν` are linear maps of `K^34` whose properties are stated on `K″|_Y` only.
-/

namespace YangBounds
namespace K327

open S4BedingterAusschluss MvPolynomial Module

universe u

variable {K : Type u} [Field K]

/-- **G-20** (K-36). For a scaled algorithm with (SN2), (FE) and `w` as in K-23, let
`K″|_Y = onSet Y (K″)`. Then `dim K″|_Y = 13`, `K″|_Y` is an `𝒜`-module, and there are linear
maps `τ`, `ν` that map `K″|_Y` into itself, commute there with `a_1·` and `a_2·`, satisfy
`b_0²·m = b_0·τ(m) − ν(m)` for `m ∈ K″|_Y`, and for every `j = Σ y_k q_k`:
`κ(j)|_Y = −τ(j|_Y)` and `(b_0·π(j))|_Y = −ν(j|_Y)`. -/
theorem operators (alg : BilinearAlgorithm K 3 2 7 34) (hs : Scaled alg)
    (h2 : YangN3Teil3.SN2 alg) (hf : FiberProp alg) {w : Fin 34 → K} (hw : IsW alg w) :
    finrank K ((Kpp alg).map (onSet (Yset alg))) = 13 ∧
      IsAModule alg ((Kpp alg).map (onSet (Yset alg))) ∧
      ∃ τ ν : (Fin 34 → K) →ₗ[K] (Fin 34 → K),
        (∀ m ∈ (Kpp alg).map (onSet (Yset alg)),
          τ m ∈ (Kpp alg).map (onSet (Yset alg)) ∧ ν m ∈ (Kpp alg).map (onSet (Yset alg))) ∧
        (∀ m ∈ (Kpp alg).map (onSet (Yset alg)), ∀ i : Fin 3, i ≠ 0 →
          τ (aVec alg i * m) = aVec alg i * τ m ∧ ν (aVec alg i * m) = aVec alg i * ν m) ∧
        (∀ m ∈ (Kpp alg).map (onSet (Yset alg)),
          bVec alg 0 * bVec alg 0 * m = bVec alg 0 * τ m - ν m) ∧
        ∀ y : Fin 7 → K,
          onSet (Yset alg) (kappa alg y) = -τ (onSet (Yset alg) (jv alg y)) ∧
          onSet (Yset alg) (bVec alg 0 * piv alg y) = -ν (onSet (Yset alg) (jv alg y)) := by
  sorry

end K327
end YangBounds
