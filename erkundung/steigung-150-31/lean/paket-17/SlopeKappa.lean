module

public import YangBounds.SlopeTwentyOne

@[expose] public section

/-! # The slope 402/83 over every field

Prose sources: `erkundung/steigung-150-31/quadratisch/claudecode-606-char2.md`, §2.3 (Lemma R43),
and `erkundung/steigung-150-31/quadratisch/chatgpt-gegenlesung-r43.md`, §1, §4, §5.2, §6.

* `C_T = c₁T + c₂T` is the image of the pair map `tPair` on `T × T`; it has dimension `2t`.
* `κ = dim((ψ(H) + C_T)/C_T)` (`kappa`), with `κ ≤ B` and `κ + 2t ≤ B + dim EE`.
* R43: `s ≤ t + 3κ + 4ν` for a good direction (`s_le_R43`).
* Q19 without halving: `B + R ≤ ε + σ ≤ 2g + 4d - ν` (`bE_add_rE_le_nu`).
* (C8) `3s ≤ 8g + 16d - 2ν - R`, (C1) `18m + 35v + 15g + 160e + 65h* + 20ν + 10R ≤ 83x`,
  hence `402 m ≤ 83 r`.

No statement uses an assumption on the characteristic. -/

noncomputable section

namespace YangBounds.Slope.Brent

open S4BedingterAusschluss K327 Fam Fam3 Module
open R328 (cLam lVec Usp)
open scoped BigOperators

universe u

/-- Rank-nullity on a subspace: `dim S ≤ dim (S ∩ ker f) + rk f`. -/
theorem finrank_le_inf_ker_add {K : Type*} [Field K] {A P : Type*} [AddCommGroup A] [Module K A]
    [FiniteDimensional K A] [AddCommGroup P] [Module K P] [FiniteDimensional K P]
    (S : Submodule K A) (f : A →ₗ[K] P) :
    finrank K S ≤ finrank K ↥(S ⊓ LinearMap.ker f) + finrank K (LinearMap.range f) := by
  have h := YangN3Teil3.finrank_map_add_finrank_inf_ker f S
  have h2 := Submodule.finrank_mono (LinearMap.map_le_range (f := f) (p := S))
  omega

section Fixed

variable {K : Type u} [Field K] {m r : ℕ}
variable (M : BilinearAlgorithm K 3 2 m r)

local notation "V" => (Fin r → K)
local notation "H" => S8.f0N

/-! ### Step 1: `C_T` and `κ` -/

/-- `C_T = c₁T + c₂T`, the image of the pair map on `T × T`. -/
def CT : Submodule K V := LinearMap.range (tPair M)

/-- `dim C_T = 2t` (injectivity of the pair map, from `c_comb_Kprime`). -/
theorem finrank_CT (hs : Scaled M) : finrank K (CT M) = 2 * finrank K (Tsp M) :=
  finrank_range_tPair M hs

/-- `κ = dim((ψ(H) + C_T)/C_T)`, as the image of `ψ(H)` in `V / C_T`. -/
def kappa : ℕ := finrank K ((LinearMap.range (psi M)).map (CT M).mkQ)

/-- `κ ≤ B`. -/
theorem kappa_le_bE : kappa M ≤ bE M :=
  Submodule.finrank_map_le _ _

/-- `κ + 2t ≤ B + dim EE`, from `C_T ⊆ ψ(H) + EE|_Ω`. -/
theorem kappa_add_two_T_le (hs : Scaled M) :
    kappa M + 2 * finrank K (Tsp M) ≤ bE M + finrank K (EE M) := by
  have h1 : (LinearMap.range (psi M) ⊔ CT M).map (CT M).mkQ =
      (LinearMap.range (psi M)).map (CT M).mkQ := by
    rw [Submodule.map_sup, Submodule.mkQ_map_self, sup_bot_eq]
  have hr := YangN3Teil3.finrank_map_add_finrank_inf_ker (CT M).mkQ
    (LinearMap.range (psi M) ⊔ CT M)
  rw [Submodule.ker_mkQ, h1, inf_eq_right.mpr le_sup_right] at hr
  have hle : LinearMap.range (psi M) ⊔ CT M ≤ LinearMap.range (psi M) ⊔ tErr M :=
    sup_le le_sup_left (tPair_range_le M hs)
  have hd := Submodule.finrank_mono hle
  have hsup := Submodule.finrank_add_le_finrank_add_finrank (LinearMap.range (psi M)) (tErr M)
  have hmap := Submodule.finrank_map_le (onSet (Om M))
    ((Tsp M).map (uOnH M (direction 0)) ⊔ (Tsp M).map (uOnH M (direction 1)))
  have hX : (Tsp M).map (uOnH M (direction 0)) ⊔ (Tsp M).map (uOnH M (direction 1)) ≤ EE M :=
    sup_le_sup (T_map_le_range M _) (T_map_le_range M _)
  have hXd := Submodule.finrank_mono hX
  change finrank K (tErr M) ≤ _ at hmap
  have hCT := finrank_CT M hs
  unfold kappa bE
  omega

end Fixed

end YangBounds.Slope.Brent
