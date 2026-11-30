module

public import YangBounds.R328Defs
public import YangBounds.Fam3K1
public import YangBounds.Fam3K2
public import YangBounds.Fam3K3
public import YangBounds.Fam3Kpp
public import YangBounds.Fam3Spaces

@[expose] public section

/-!
# L-24, L-25: the numbers and the support in the main case `|Y| = 28`

Task S12-10 (stage 12, round 3): skeleton, statements L-24 and L-25 of
`lean/prosa/s12_328_bauplan.md` (Section 6.3, steps (5.0), (5.4), (5.12); Section 11.2), for an
algorithm of length 39 for `⟨3,2,8⟩`. Both carry a `sorry`.

* L-24 (`haupt_data`, (5.0)): case 1 of (V1), equality in (V3), `K″ = K′ + Z`, `|Ω| = 11`.
  From `Fam3.spaces_fam3`, `Fam3.kpp_fam3` (`k = 1`), `Fam3.k1`, `Fam3.k2`, `Fam.decomp_gen`.
* L-25 (`haupt_support`, (5.4), (5.12)): `U = K·x`, `x` non-zero on all of `Ω`, every fibre in
  `Ω` has one element. From (D1) (`R328.d1`), L-13, L-14, L-15, L-16, L-17, L-18, L-19, L-20.
-/

namespace YangBounds
namespace R328

open S4BedingterAusschluss K327 Fam Fam3 Module
open S8 (f0N)

universe u

variable {K : Type u} [Field K]

/-- **L-24** ((5.0)). For an algorithm of length 39 for `⟨3,2,8⟩` with (SC), (SN2), (FE) and
`|Y| = 28`: `dim K′ = 15`, `dim D_N = 4`, `dim V_0 = 2`, `dim J³_0 = 10`, `dim K″ = 25`, `K″` is
an `𝒜`-module, `K″ = K′ + Θ(J³_0)` and `|Ω| = 11`. -/
theorem haupt_data (alg : BilinearAlgorithm K 3 2 8 39) (hs : Scaled alg)
    (h2 : YangN3Teil3.SN2 alg) (hf : FiberProp alg) (hY : (Yset alg).card = 28) :
    finrank K (Kprime alg) = 15 ∧ finrank K (f0N alg) = 4 ∧ finrank K (V0 alg) = 2 ∧
      finrank K (J30 alg) = 10 ∧ finrank K (Kpp alg) = 25 ∧ IsAModule alg (Kpp alg) ∧
      Kpp alg = Kprime alg ⊔ (J30 alg).map (Theta alg) ∧ (Om alg).card = 11 := by
  sorry

/-- **L-25** ((5.4), (5.12)). Under the hypotheses of L-24 there is `x` with `U = K·x`,
`x(z) ≠ 0` for every `z ∈ Ω`, and every fibre through a point of `Ω` is a single index. -/
theorem haupt_support (alg : BilinearAlgorithm K 3 2 8 39) (hs : Scaled alg)
    (h2 : YangN3Teil3.SN2 alg) (hf : FiberProp alg) (hY : (Yset alg).card = 28) :
    ∃ x : Fin 39 → K, Usp alg = K ∙ x ∧
      ∀ z ∈ Om alg, x z ≠ 0 ∧ fiber alg (aPoint alg z) = {z} := by
  sorry

end R328
end YangBounds
