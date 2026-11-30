module

public import YangBounds.R328D
public import YangBounds.FamV0

@[expose] public section

/-!
# L-19, L-20, L-22, L-23: restrictions to fibres in `Ω`, linearity in `λ`, the key step

Task S12-10 (stage 12, round 3): skeleton, statements L-19, L-20, L-22 and L-23 of
`lean/prosa/s12_328_bauplan.md` (Section 6.3, steps (5.10), (5.11), (5.14), (5.17);
Section 11.2), for arbitrary `m`, `r`. All four carry a `sorry`.

* L-19 (`chi_Z_le`, (5.10)): on a fibre `T ⊆ Ω`, `χ_T·Z ⊆ χ_T·V_0`, given `J³_0 = δ(D_N³)` and
  `D_N = V_0 + a_1·V_0 + a_2·V_0` (L-17, L-18); with `Fam.delta_props`.
* L-20 (`chi_V0_le`, (5.11)): on a fibre `T ⊆ Ω`, `χ_T·V_0 ⊆ χ_T·U`, given `D ⊆ U × U` (L-13);
  with (D2), (D3).
* L-22 (`fl_linear`, (5.14)): `F_λ(h) = λ_1·F_{e_1}(h) + λ_2·F_{e_2}(h)`. Linearity of `F_λ` in
  `h` is part of the definition (`Fl alg l` is a linear map on `D_N`).
* L-23 (`key_zero`, (5.17)): `λ ≠ 0`, `h, ℓ·h ∈ D_N`, `F_λ(h) = F_λ(ℓ·h) = 0` give `h = 0`; with
  (D3), (D4).
-/

namespace YangBounds
namespace R328

open S4BedingterAusschluss K327 Fam Fam3 Module
open S8 (f0N)

universe u

variable {K : Type u} [Field K]

/-- **L-19** ((5.10)). Under (SC) and (FE), for every fibre `T_ξ ⊆ Ω`: if `J³_0 = δ(D_N³)` and
`D_N = V_0 + a_1·V_0 + a_2·V_0`, then `χ_ξ·Θ(J³_0) ⊆ χ_ξ·V_0`. -/
theorem chi_Z_le {m r : ℕ} (alg : BilinearAlgorithm K 3 2 m r) (hs : Scaled alg)
    (hf : FiberProp alg) (ξ : Fin 2 → K) (hT : fiber alg ξ ⊆ Om alg)
    (hJ : J30 alg = (cube (f0N alg)).map (delta alg))
    (hN : f0N alg = subP1 alg (V0 alg)) :
    ((J30 alg).map (Theta alg)).map (LinearMap.mulLeft K (chi alg ξ)) ≤
      (V0 alg).map (LinearMap.mulLeft K (chi alg ξ)) := by
  sorry

/-- **L-20** ((5.11)). Under (SC) and (FE), if `D ⊆ U × U`, then for every fibre `T_ξ ⊆ Ω`:
`χ_ξ·V_0 ⊆ χ_ξ·U`. -/
theorem chi_V0_le {m r : ℕ} (alg : BilinearAlgorithm K 3 2 m r) (hs : Scaled alg)
    (hf : FiberProp alg) (hD : Dsp alg ≤ (Usp alg).prod (Usp alg)) (ξ : Fin 2 → K)
    (hT : fiber alg ξ ⊆ Om alg) :
    (V0 alg).map (LinearMap.mulLeft K (chi alg ξ)) ≤
      (Usp alg).map (LinearMap.mulLeft K (chi alg ξ)) := by
  sorry

/-- **L-22** ((5.14)). `F_λ` is linear in `λ`: `F_λ(h) = λ_1·F_{(1,0)}(h) + λ_2·F_{(0,1)}(h)`. -/
theorem fl_linear {m r : ℕ} (alg : BilinearAlgorithm K 3 2 m r) (l : Fin 2 → K)
    (h : ↥(f0N alg)) :
    Fl alg l h = l 0 • Fl alg (Pi.single 0 1) h + l 1 • Fl alg (Pi.single 1 1) h := by
  sorry

/-- **L-23** ((5.17)). For `λ ≠ 0` and `h, w ∈ D_N` with `w = ℓ_λ·h`: if `F_λ(h) = 0` and
`F_λ(w) = 0`, then `h = 0`. -/
theorem key_zero {m r : ℕ} (alg : BilinearAlgorithm K 3 2 m r) (l : Fin 2 → K) (hl : l ≠ 0)
    (h w : ↥(f0N alg)) (hw : (w : Fin r → K) = lVec alg l * h)
    (h1 : Fl alg l h = 0) (h2 : Fl alg l w = 0) : h = 0 := by
  sorry

end R328
end YangBounds
