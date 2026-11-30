module

public import YangBounds.R328D
public import YangBounds.Fam3K1
public import YangBounds.Fam3K2

@[expose] public section

/-!
# L-11, L-12, L-13, L-15: fibres, the equality case of (K2), `D = U × U`, `K^Ω ⊆ K″`

Task S12-10 (stage 12, round 3): skeleton, statements L-11, L-12, L-13 and L-15 of
`lean/prosa/s12_328_bauplan.md` (Section 6.3, steps (5.1), (5.2), (5.3), (5.6); Section 11.2),
for arbitrary `m`, `r`. All four carry a `sorry`.

Models: the steps `hG0a`, `hG0b`, `hfibYO`, `hchi'`, `hcover`, `hle2`, `hOmF`, `hsumD`, `hsumT`,
`hYge` in the proof of `Fam3.k2` (`Fam3K2.lean`).

* L-11 (`fibers_YO`, (5.1)): every fibre lies in `Y` or in `Ω`; on `Ω` the form is constant
  on the fibre.
* L-12 (`k2_eq_fiber`, (5.2)): if `K″` is an `𝒜`-module and equality holds in (K2), then on
  every fibre `T ⊆ Y`, `x, b_0·x ∈ M_T = K″ ∩ K^T` forces `x = 0` ((5.2 e)). Step (5.2 b) uses
  both inclusions `K^T = M_T + b_0·M_T`; `M_T + b_0·M_T ⊆ K^T` holds because `M_T ⊆ K^T` and
  `K^T` is closed under multiplication by `b_0`.
* L-13 (`dsp_eq_prod`, (5.3)): under the same hypotheses `D = U × U`.
* L-15 (`KOn_Om_le_Kpp`, (5.6)): `K^Ω ⊆ K″` if `K″` is an `𝒜`-module.
-/

namespace YangBounds
namespace R328

open S4BedingterAusschluss K327 Fam Fam3 Module
open S8 (f0N)

universe u

variable {K : Type u} [Field K]

/-- **L-11** ((5.1)). Under (SC) and (FE), every fibre lies in `Y` or in `Ω`, and for `t ∈ Ω`
every index `t′` with the same `a`-point has the same form `α_{t′} = α_t`. -/
theorem fibers_YO {m r : ℕ} (alg : BilinearAlgorithm K 3 2 m r) (hs : Scaled alg)
    (hf : FiberProp alg) :
    (∀ ξ, fiber alg ξ ⊆ Yset alg ∨ fiber alg ξ ⊆ Om alg) ∧
      ∀ t ∈ Om alg, ∀ t', aPoint alg t = aPoint alg t' → alg.alpha t' = alg.alpha t := by
  sorry

/-- **L-12** ((5.2), equality case of (K2)). Under (SC) and (FE), if `K″` is an `𝒜`-module and
`2r = 2·dim K″ + |Y|`, then for every fibre `T ⊆ Y` and `x, y ∈ K″ ∩ K^T` with `b_0·x = y`
we have `x = 0`. -/
theorem k2_eq_fiber {m r : ℕ} (alg : BilinearAlgorithm K 3 2 m r) (hs : Scaled alg)
    (hf : FiberProp alg) (hmod : IsAModule alg (Kpp alg))
    (heq : 2 * r = 2 * finrank K (Kpp alg) + (Yset alg).card) (ξ : Fin 2 → K)
    (hT : fiber alg ξ ⊆ Yset alg) {x y : Fin r → K}
    (hx : x ∈ Kpp alg ⊓ KOn (fiber alg ξ)) (hy : y ∈ Kpp alg ⊓ KOn (fiber alg ξ))
    (hxy : bVec alg 0 * x = y) : x = 0 := by
  sorry

/-- **L-13** ((5.3)). Under the hypotheses of L-12, `D = U × U` with `U = K′ ∩ K^Ω`. -/
theorem dsp_eq_prod {m r : ℕ} (alg : BilinearAlgorithm K 3 2 m r) (hs : Scaled alg)
    (hf : FiberProp alg) (hmod : IsAModule alg (Kpp alg))
    (heq : 2 * r = 2 * finrank K (Kpp alg) + (Yset alg).card) :
    Dsp alg = (Usp alg).prod (Usp alg) := by
  sorry

/-- **L-15** ((5.6)). Under (SC) and (FE), if `K″` is an `𝒜`-module, then `K^Ω ⊆ K″`. -/
theorem KOn_Om_le_Kpp {m r : ℕ} (alg : BilinearAlgorithm K 3 2 m r) (hs : Scaled alg)
    (hf : FiberProp alg) (hmod : IsAModule alg (Kpp alg)) :
    KOn (Om alg) ≤ Kpp alg := by
  sorry

end R328
end YangBounds
