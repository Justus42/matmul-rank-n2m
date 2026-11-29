module

public import YangBounds.FamV0
public import YangBounds.FamBrent
public import YangBounds.FamDelta
public import YangBounds.FamRestfall

@[expose] public section

/-!
# F-13, F-14, F-15: `Θ(J³_0) ⊆ K″`, `dim K″`, and (GM) for the family

Task S8-07 (stage 8, round 3): skeleton, statements F-13, F-14 and F-15 of
`lean/prosa/s8_familie_bauplan.md` (Section 3.3, Glied 6 and Glied 3 (3c)). All three proofs
are `sorry` in the skeleton; a later task proves them in this file. F-14 uses F-02
(`S8.kpp_dim_bound_alg`, `S8KppAnwendung.lean`, already without `sorry`).
-/

namespace YangBounds
namespace Fam

open S4BedingterAusschluss K327 Module
open S8 (f0N)

universe u

variable {K : Type u} [Field K]

/-- **F-13** (Glied 6 (6a)). `Θ(J³_0) ⊆ K″`. -/
theorem theta_le_fam (k : ℕ) (hk : 1 ≤ k)
    (alg : BilinearAlgorithm K 3 2 (5 * k + 2) (24 * k + 10)) (hs : Scaled alg)
    (h2 : YangN3Teil3.SN2 alg) :
    (J30 alg).map (Theta alg) ≤ Kpp alg := by
  sorry

/-- **F-14** (Glied 3 (3c)). `dim K″ = 15k + 6 = 3m`. -/
theorem kpp_fam (k : ℕ) (hk : 1 ≤ k)
    (alg : BilinearAlgorithm K 3 2 (5 * k + 2) (24 * k + 10)) (hs : Scaled alg)
    (h2 : YangN3Teil3.SN2 alg) :
    finrank K (Kpp alg) = 15 * k + 6 := by
  sorry

/-- **F-15** (Glied 6, (GM) without the part `J³_0 ⊆ (w·P_2)³`). `dim K″ = 15k + 6`; `K″` is
an `𝒜`-module; `K″ = K′ ⊕ Θ(J³_0)`; `K^r = K″ + b_0·K′`. -/
theorem satzG_GM_fam (k : ℕ) (hk : 1 ≤ k)
    (alg : BilinearAlgorithm K 3 2 (5 * k + 2) (24 * k + 10)) (hs : Scaled alg)
    (h2 : YangN3Teil3.SN2 alg) :
    finrank K (Kpp alg) = 15 * k + 6 ∧
      IsAModule alg (Kpp alg) ∧
      Kpp alg = Kprime alg ⊔ (J30 alg).map (Theta alg) ∧
      Disjoint (Kprime alg) ((J30 alg).map (Theta alg)) ∧
      Kpp alg ⊔ (Kprime alg).map (LinearMap.mulLeft K (bVec alg 0)) = ⊤ := by
  sorry

end Fam
end YangBounds
