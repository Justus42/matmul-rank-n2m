module

public import YangBounds.FamBasics
public import YangBounds.K327Brent
public import YangBounds.K327Decomp

@[expose] public section

/-!
# F-05, F-06: Brent groups and decomposition, arbitrary `m`, `r`

Task S8-07 (stage 8, round 3): skeleton, statements F-05 and F-06 of
`lean/prosa/s8_familie_bauplan.md` (Section 3.3, Glied 0-c and 0-d). Both proofs are `sorry`
in the skeleton; a later task proves them in this file (model: `K327.brent_groups`,
`K327.decomposition`, `K327.condition_D'`, `K327.omega_mul_J`, there for `m = 7`, `r = 34`).
-/

namespace YangBounds
namespace Fam

open S4BedingterAusschluss K327 Module
open S8 (f0N)

universe u

variable {K : Type u} [Field K]

/-- **F-05** (Glied 0-c; `K327.brent_groups` for arbitrary `m`, `r`). Brent groups (A) to (D),
`J ⊆ K′`, `κ(j) ∈ K′`, `b_i·π(j) ∈ K′`, `a_i·π(j) − b_i·j ∈ K′` and (C′). -/
theorem brent_groups_gen {m r : ℕ} (alg : BilinearAlgorithm K 3 2 m r) (hs : Scaled alg) :
    (∀ (i : Fin 3) (k : Fin m), aVec alg i * qVec alg k ∈ Kprime alg) ∧
      (∀ (i : Fin 3) (k : Fin m), bVec alg i * pVec alg k ∈ Kprime alg) ∧
      (∀ (i : Fin 3) (k : Fin m),
        aVec alg i * pVec alg k - bVec alg i * qVec alg k ∈ Kprime alg) ∧
      LinearIndependent K
        (fun ik : Fin 3 × Fin m => (Kprime alg).mkQ (bVec alg ik.1 * qVec alg ik.2)) ∧
      Kprime alg ⊔
          Submodule.span K (Set.range fun ik : Fin 3 × Fin m => bVec alg ik.1 * qVec alg ik.2) =
        ⊤ ∧
      Jspace alg ≤ Kprime alg ∧
      (∀ y : Fin m → K, kappa alg y ∈ Kprime alg) ∧
      (∀ (i : Fin 3) (y : Fin m → K), bVec alg i * piv alg y ∈ Kprime alg) ∧
      (∀ (i : Fin 3) (y : Fin m → K),
        aVec alg i * piv alg y - bVec alg i * jv alg y ∈ Kprime alg) ∧
      (∀ i : Fin 3, i ≠ 0 → ∀ y : Fin m → K,
        cVec alg i * jv alg y - aVec alg i * kappa alg y ∈ Kprime alg) := by
  sorry

/-- **F-06** (Glied 0-d; `K327.decomposition`, `K327.condition_D'`, `K327.omega_mul_J` for
arbitrary `m`, `r`). `K^r = K″ + b_0·K′` and `r ≤ dim K″ + dim K′`; on `J³_0`,
`Θ(j) = c_1·j_1 + c_2·j_2`; `Θ` is injective on `J³_0`; `Θ(J³_0) ∩ K′ = 0`;
`K′ = J + a_1·J + a_2·J` implies `dim J³_0 + dim K′ = 3m`; `ω_{ik}·j ∈ K″` for `j ∈ J`. -/
theorem decomp_gen {m r : ℕ} (alg : BilinearAlgorithm K 3 2 m r) (hs : Scaled alg) :
    Kpp alg ⊔ (Kprime alg).map (LinearMap.mulLeft K (bVec alg 0)) = ⊤ ∧
      r ≤ finrank K (Kpp alg) + finrank K (Kprime alg) ∧
      (∀ j ∈ J30 alg, Theta alg j = cVec alg 1 * j 1 + cVec alg 2 * j 2) ∧
      Set.InjOn (Theta alg) (J30 alg) ∧
      Disjoint ((J30 alg).map (Theta alg)) (Kprime alg) ∧
      (Kprime alg = subP1 alg (Jspace alg) →
        finrank K (J30 alg) + finrank K (Kprime alg) = 3 * m) ∧
      ∀ (i k : Fin 3), ∀ j ∈ Jspace alg,
        (aVec alg i * bVec alg k - aVec alg k * bVec alg i) * j ∈ Kpp alg := by
  sorry

end Fam
end YangBounds
