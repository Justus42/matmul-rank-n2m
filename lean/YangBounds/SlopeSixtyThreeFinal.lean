module

public import YangBounds.SlopeQuadraticReturn
import Mathlib.Algebra.Field.ZMod

@[expose] public section

/-! # The error cap and the slope 63/13 over every field (Lean package 24)

Prose sources: `erkundung/char2-allgemein/chatgpt-diagonalkern-2.md` (RET) §3.3, with the version
for `𝒟′` of `erkundung/char2-allgemein/opus-kette-63-13.md` §3.4. Frame: the moving frame
`Moves alg M` over `F = k(z)`; `E = HE`, `E₀ = E0`, `𝒟′ = DEprime`, `𝒟₀ = D0`,
`u₁ = uOnH M (direction 0)`, `u₂ = uOnH M (direction 1)`.

* `A₁₂ = {(u₁f, u₂f) : f ∈ E}` (`pairSpace`), `a_* = dim A₁₂` (`aStar`).
* Goal 1, RET (20) for `𝒟′` (`ret20`): `dim 𝒟′ + r₁ + r₂ ≤ dim 𝒟₀ + 3a_*`, with
  `rᵢ = rE M (direction i)`.
* Goal 2 (`finrank_E0V_add_aStar`, `finrank_HE_add_bE_n`): `dim E₀ + a_* = N`, `N + B = n`.
* Goal 3, RET (21) (`ret21`): `a_* + dim EE ≤ R + r₁ + r₂` for `R = rE M ![1, t]`, `t ≠ 0`.
* Goal 4 (`ret_v`): the hypothesis RET-v of `weighted_Z63_two` for `δ = dim 𝒟′`, from
  goals 1 to 3 and `ret0_v`, in characteristic two.
* Goal 5: `slope_63_13_moving`, `slope_63_13_algorithm_length`, `lower_bound_slope_63_13`
  over every field; the case distinction `2 = 0` or `2 ≠ 0` is inside the proof. -/

noncomputable section

namespace YangBounds.Slope.Brent

open S4BedingterAusschluss K327 Fam Fam3 Module
open scoped BigOperators

universe u

section ErrorCap

variable {k : Type u} [Field k] {m r : ℕ}
variable {alg : BilinearAlgorithm k 3 2 m r} {M : BilinearAlgorithm (RatFunc k) 3 2 m r}

local notation "F" => RatFunc k
local notation "V" => (Fin r → F)
local notation "H" => S8.f0N

variable (M) in
/-- `f ↦ (u₁ f, u₂ f)` on `H`. -/
def pairH : H M →ₗ[F] V × V := (uOnH M (direction 0)).prod (uOnH M (direction 1))

variable (M) in
/-- `A₁₂ = {(u₁ f, u₂ f) : f ∈ E}`. -/
def pairSpace : Submodule F (V × V) := (HE M).map (pairH M)

variable (M) in
/-- `a_* = dim A₁₂`. -/
def aStar : ℕ := finrank F ↥(pairSpace M)

theorem HE_inf_ker_pairH : HE M ⊓ LinearMap.ker (pairH M) = E0 M := by
  rw [pairH, LinearMap.ker_prod, ← inf_assoc]
  rfl

/-- `rᵢ = dim u_i(E)`, written as the image of `E` under `uOnH`. -/
theorem rE_eq_finrank_map (l : Fin 2 → F) :
    rE M l = finrank F ↥((HE M).map (uOnH M l)) := by
  unfold rE uOnHE
  rw [LinearMap.range_domRestrict]

/-! ## Goal 2: the counts -/

/-- Goal 2: `dim E₀ + a_* = N`, i.e. `N₀ = N − a_*`. -/
theorem finrank_E0V_add_aStar :
    finrank F ↥(E0V M) + aStar M = finrank F ↥(HE M) := by
  have h := YangN3Teil3.finrank_map_add_finrank_inf_ker (pairH M) (HE M)
  rw [HE_inf_ker_pairH] at h
  have hE : finrank F ↥(E0V M) = finrank F ↥(E0 M) := Submodule.finrank_map_subtype_eq _ _
  unfold aStar pairSpace
  omega

/-- Goal 2: `N + B = n`, i.e. `N = n − B`. -/
theorem finrank_HE_add_bE_n : (finrank F ↥(HE M) : ℤ) + bE M = n M := by
  have hrn := LinearMap.finrank_range_add_finrank_ker (psi M)
  change bE M + finrank F (HE M) = finrank F (H M) at hrn
  have hn : n M = (finrank F (H M) : ℤ) := rfl
  rw [hn]
  omega

/-- `dim(A₁₂ ∩ (0 × V)) + r₁ = a_*`. -/
theorem finrank_pairSpace_fst :
    finrank F ↥(pairSpace M ⊓ LinearMap.ker (LinearMap.fst F V V)) + rE M (direction 0) =
      aStar M := by
  have h := YangN3Teil3.finrank_map_add_finrank_inf_ker (LinearMap.fst F V V) (pairSpace M)
  have hm : (pairSpace M).map (LinearMap.fst F V V) = (HE M).map (uOnH M (direction 0)) := by
    rw [pairSpace, ← Submodule.map_comp]
    rfl
  rw [hm, ← rE_eq_finrank_map] at h
  unfold aStar
  omega

/-- `dim(A₁₂ ∩ (V × 0)) + r₂ = a_*`. -/
theorem finrank_pairSpace_snd :
    finrank F ↥(pairSpace M ⊓ LinearMap.ker (LinearMap.snd F V V)) + rE M (direction 1) =
      aStar M := by
  have h := YangN3Teil3.finrank_map_add_finrank_inf_ker (LinearMap.snd F V V) (pairSpace M)
  have hm : (pairSpace M).map (LinearMap.snd F V V) = (HE M).map (uOnH M (direction 1)) := by
    rw [pairSpace, ← Submodule.map_comp]
    rfl
  rw [hm, ← rE_eq_finrank_map] at h
  unfold aStar
  omega

/-! ## Goal 1: RET (20) for `𝒟′` -/

variable (M) in
/-- `f ↦ (u₁ fᵢ, u₂ fᵢ)` on `H³`. -/
def pairComp (i : Fin 3) : (Fin 3 → H M) →ₗ[F] V × V := (pairH M).comp (LinearMap.proj i)

theorem comp_mem_HE {f : Fin 3 → H M} (hf : f ∈ DEprime M) (i : Fin 3) : f i ∈ HE M :=
  ((mem_DE).mp (DEprime_le_DE hf)).2 i

/-- Goal 1, RET (20) for `𝒟′`: `dim 𝒟′ + r₁ + r₂ ≤ dim 𝒟₀ + 3a_*`. Component `0` costs at most
`a_*`; components `1` and `2` already have `u₁ f₁ = 0`, `u₂ f₂ = 0` and cost at most `a_* − r₁`,
`a_* − r₂`. -/
theorem ret20 :
    finrank F ↥(DEprime M) + rE M (direction 0) + rE M (direction 1) ≤
      finrank F ↥(D0 M) + 3 * aStar M := by
  set P0 := DEprime M
  set P1 := P0 ⊓ LinearMap.ker (pairComp M 0)
  set P2 := P1 ⊓ LinearMap.ker (pairComp M 1)
  set P3 := P2 ⊓ LinearMap.ker (pairComp M 2)
  have s1 : finrank F ↥(P0.map (pairComp M 0)) + finrank F ↥P1 = finrank F ↥P0 :=
    finrank_inf_ker_add P0 (pairComp M 0)
  have s2 : finrank F ↥(P1.map (pairComp M 1)) + finrank F ↥P2 = finrank F ↥P1 :=
    finrank_inf_ker_add P1 (pairComp M 1)
  have s3 : finrank F ↥(P2.map (pairComp M 2)) + finrank F ↥P3 = finrank F ↥P2 :=
    finrank_inf_ker_add P2 (pairComp M 2)
  have hP1 : P1 ≤ P0 := inf_le_left
  have hP2 : P2 ≤ P0 := inf_le_left.trans hP1
  have b1 : finrank F ↥(P0.map (pairComp M 0)) ≤ aStar M := by
    apply Submodule.finrank_mono
    rintro _ ⟨f, hf, rfl⟩
    exact ⟨f 0, comp_mem_HE hf 0, rfl⟩
  have b2 : finrank F ↥(P1.map (pairComp M 1)) ≤
      finrank F ↥(pairSpace M ⊓ LinearMap.ker (LinearMap.fst F V V)) := by
    apply Submodule.finrank_mono
    rintro _ ⟨f, hf, rfl⟩
    have hf0 := hP1 hf
    refine Submodule.mem_inf.mpr ⟨⟨f 1, comp_mem_HE hf0 1, rfl⟩, ?_⟩
    rw [LinearMap.mem_ker]
    exact ((mem_DEprime).mp hf0).2.1
  have b3 : finrank F ↥(P2.map (pairComp M 2)) ≤
      finrank F ↥(pairSpace M ⊓ LinearMap.ker (LinearMap.snd F V V)) := by
    apply Submodule.finrank_mono
    rintro _ ⟨f, hf, rfl⟩
    have hf0 := hP2 hf
    refine Submodule.mem_inf.mpr ⟨⟨f 2, comp_mem_HE hf0 2, rfl⟩, ?_⟩
    rw [LinearMap.mem_ker]
    exact ((mem_DEprime).mp hf0).2.2.1
  have b4 : finrank F ↥P3 ≤ finrank F ↥(D0 M) := by
    apply Submodule.finrank_mono
    intro f hf
    have h3 := Submodule.mem_inf.mp hf
    have h2 := Submodule.mem_inf.mp h3.1
    have h1 := Submodule.mem_inf.mp h2.1
    have hf0 : f ∈ DEprime M := h1.1
    have hz : ∀ i, pairComp M i f = 0 := by
      intro i
      fin_cases i
      · exact LinearMap.mem_ker.mp h1.2
      · exact LinearMap.mem_ker.mp h2.2
      · exact LinearMap.mem_ker.mp h3.2
    refine mem_D0.mpr ⟨hf0, fun i => ?_⟩
    rw [← HE_inf_ker_pairH]
    exact Submodule.mem_inf.mpr ⟨comp_mem_HE hf0 i, LinearMap.mem_ker.mpr (hz i)⟩
  have e1 := finrank_pairSpace_fst (M := M)
  have e2 := finrank_pairSpace_snd (M := M)
  omega

/-! ## Goal 3: RET (21) -/

/-- Goal 3, RET (21): for `t ≠ 0`, `a_* + dim EE ≤ R + r₁ + r₂` with `R = rE M ![1, t]`.
The map `(x, y) ↦ x + t y` on `A₁₂` has image in `u_{(1,t)}(E)`; its kernel embeds into
`I₁ ∩ I₂` by `(x, y) ↦ y`. -/
theorem ret21 (t : F) (ht : t ≠ 0) :
    aStar M + finrank F ↥(EE M) ≤ rE M ![1, t] + rE M (direction 0) + rE M (direction 1) := by
  set L : V × V →ₗ[F] V := LinearMap.fst F V V + t • LinearMap.snd F V V
  set I0 := LinearMap.range (uOnHE M (direction 0))
  set I1 := LinearMap.range (uOnHE M (direction 1))
  have h := YangN3Teil3.finrank_map_add_finrank_inf_ker L (pairSpace M)
  have hmap : (pairSpace M).map L ≤ LinearMap.range (uOnHE M ![1, t]) := by
    rintro _ ⟨_, ⟨f, hf, rfl⟩, rfl⟩
    refine ⟨⟨f, hf⟩, ?_⟩
    rw [uOnHE_pencil]
    rfl
  have b1 := Submodule.finrank_mono hmap
  have hker := finrank_inf_ker_add (pairSpace M ⊓ LinearMap.ker L) (LinearMap.snd F V V)
  have hbot : pairSpace M ⊓ LinearMap.ker L ⊓ LinearMap.ker (LinearMap.snd F V V) = ⊥ := by
    rw [eq_bot_iff]
    rintro ⟨x, y⟩ hxy
    have h3 := Submodule.mem_inf.mp hxy
    have h2 := Submodule.mem_inf.mp h3.1
    have hy : y = 0 := LinearMap.mem_ker.mp h3.2
    have hL : x + t • y = 0 := LinearMap.mem_ker.mp h2.2
    rw [hy, smul_zero, add_zero] at hL
    rw [Submodule.mem_bot, hy, hL]
    rfl
  rw [hbot, finrank_bot] at hker
  have hsub : (pairSpace M ⊓ LinearMap.ker L).map (LinearMap.snd F V V) ≤ I0 ⊓ I1 := by
    rintro _ ⟨⟨x, y⟩, hxy, rfl⟩
    have h2 := Submodule.mem_inf.mp hxy
    obtain ⟨f, hf, hfe⟩ := h2.1
    have hL : x + t • y = 0 := LinearMap.mem_ker.mp h2.2
    have hx : uOnH M (direction 0) f = x := congrArg Prod.fst hfe
    have hy : uOnH M (direction 1) f = y := congrArg Prod.snd hfe
    have hx0 : x ∈ I0 := ⟨⟨f, hf⟩, hx⟩
    refine Submodule.mem_inf.mpr ⟨?_, ⟨⟨f, hf⟩, hy⟩⟩
    have e : y = (-t⁻¹) • x := by
      have h1 : t • y = -x := eq_neg_of_add_eq_zero_right hL
      calc y = t⁻¹ • (t • y) := by rw [smul_smul, inv_mul_cancel₀ ht, one_smul]
        _ = (-t⁻¹) • x := by rw [h1, smul_neg, neg_smul]
    rw [e]
    exact I0.smul_mem _ hx0
  have b2 := Submodule.finrank_mono hsub
  have hEE := Submodule.finrank_sup_add_finrank_inf_eq I0 I1
  have hEEdef : EE M = I0 ⊔ I1 := rfl
  have hr0 : rE M (direction 0) = finrank F ↥I0 := rfl
  have hr1 : rE M (direction 1) = finrank F ↥I1 := rfl
  have hR : rE M ![1, t] = finrank F ↥(LinearMap.range (uOnHE M ![1, t])) := rfl
  rw [hEEdef]
  unfold aStar
  omega

/-! ## Goal 4: RET-v -/

/-- Goal 4: the hypothesis RET-v of `weighted_Z63_two` for `δ = dim 𝒟′`, for a good direction
`(1, t)` with `t ≠ 0`. Characteristic two. The summand `2ν` is not needed; it stays in the
statement only to match `weighted_Z63_two`. -/
theorem ret_v (hm : Moves alg M) (hTwo : (2 : F) = 0) (t : F) (ht : t ≠ 0)
    (hgood : GoodDirection M ![1, t]) :
    (finrank F (DEprime M) : ℤ) ≤ (n M - (bE M : ℤ)) + 4 * v M + (qY M : ℤ) +
      4 * (rE M ![1, t] : ℤ) - 2 * (finrank F (EE M) : ℤ) + 2 * (nu M ![1, t] : ℤ) := by
  have h20 := ret20 (M := M)
  have h21 := ret21 (M := M) t ht
  have hc := finrank_E0V_add_aStar (M := M)
  have hN := finrank_HE_add_bE_n (M := M)
  have h0 := ret0_v hm hTwo
  have hr0 := hgood.2.1 0
  have hr1 := hgood.2.1 1
  have hnu : (0 : ℤ) ≤ nu M ![1, t] := Int.natCast_nonneg _
  omega

/-- The slope 63/13 in the moving frame for `2 = 0`. -/
theorem slope_63_13_moving_two (hm : Moves alg M) (hs : Scaled M) (hTwo : (2 : k) = 0) :
    63 * (m : ℤ) ≤ 13 * (r : ℤ) := by
  let : Infinite F := infinite_ratFunc k
  have hTwo' : (2 : F) = 0 := by
    rw [← map_ofNat (algebraMap k F) 2, hTwo, map_zero]
  obtain ⟨t, ht, hgood⟩ := exists_good_direction' M (k := F) hs
  have ht' : algebraMap F F t ≠ 0 := by
    rwa [Algebra.algebraMap_self, RingHom.id_apply]
  exact weighted_Z63_two hm hs hTwo' ![1, algebraMap F F t] (by simp) hgood
    (ret_v hm hTwo' _ ht' hgood)

/-- Goal 5: the slope 63/13 in the moving frame, over every field. -/
theorem slope_63_13_moving (hm : Moves alg M) (hs : Scaled M) :
    63 * (m : ℤ) ≤ 13 * (r : ℤ) := by
  by_cases hTwo : (2 : k) = 0
  · exact slope_63_13_moving_two hm hs hTwo
  · exact slope_63_13_moving_ne_two hm hs hTwo

end ErrorCap

end YangBounds.Slope.Brent

namespace YangBounds

open Slope Slope.Brent K327 Module

universe u

/-- Goal 5: every algorithm for `⟨3,2,m⟩` over a field has length `r` with `63 m ≤ 13 r`. -/
theorem slope_63_13_algorithm_length (K : Type u) [Field K] {m r : ℕ}
    (alg : BilinearAlgorithm K 3 2 m r) : 63 * m ≤ 13 * r := by
  classical
  let : Infinite (RatFunc K) := infinite_ratFunc K
  let base := alg.baseChange (RatFunc K)
  let r' := (Finset.univ.filter fun i => base.alpha i ≠ 0).card
  let trimmed : BilinearAlgorithm (RatFunc K) 3 2 m r' := YangN3Teil2.removeZeroAlpha base
  have htrimmed : ∀ i, trimmed.alpha i ≠ 0 := YangN3Teil2.removeZeroAlpha_alpha_ne_zero base
  have hUpper : r' ≤ r := YangN3Teil2.removeZeroAlpha_length_le base
  obtain ⟨scaled, hs, -, -⟩ := Fam.frame_gen trimmed htrimmed
  obtain ⟨M, hsM, hMoves⟩ := exists_moving_frame scaled hs
  have h := slope_63_13_moving hMoves hsM
  omega

/-- Goal 5: `63 m ≤ 13 R_K(⟨3,2,m⟩)` over every field. -/
theorem lower_bound_slope_63_13 (K : Type u) [Field K] (m : ℕ) :
    63 * m ≤ 13 * YangBounds.tensorRank K 3 2 m := by
  obtain ⟨alg⟩ := tensorRank_attained (K := K) (n := 3) (l := 2) (m := m)
  exact slope_63_13_algorithm_length K alg

/-- Instance over `ZMod 2`. -/
example (m : ℕ) : 63 * m ≤ 13 * YangBounds.tensorRank (ZMod 2) 3 2 m :=
  lower_bound_slope_63_13 (ZMod 2) m

/-- Instance over `ZMod 3`. -/
example (m : ℕ) : 63 * m ≤ 13 * YangBounds.tensorRank (ZMod 3) 3 2 m :=
  lower_bound_slope_63_13 (ZMod 3) m

end YangBounds

open YangBounds.Slope.Brent in
#print axioms HE_inf_ker_pairH
open YangBounds.Slope.Brent in
#print axioms rE_eq_finrank_map
open YangBounds.Slope.Brent in
#print axioms finrank_E0V_add_aStar
open YangBounds.Slope.Brent in
#print axioms finrank_HE_add_bE_n
open YangBounds.Slope.Brent in
#print axioms finrank_pairSpace_fst
open YangBounds.Slope.Brent in
#print axioms finrank_pairSpace_snd
open YangBounds.Slope.Brent in
#print axioms comp_mem_HE
open YangBounds.Slope.Brent in
#print axioms ret20
open YangBounds.Slope.Brent in
#print axioms ret21
open YangBounds.Slope.Brent in
#print axioms ret_v
open YangBounds.Slope.Brent in
#print axioms slope_63_13_moving_two
open YangBounds.Slope.Brent in
#print axioms slope_63_13_moving
#print axioms YangBounds.slope_63_13_algorithm_length
#print axioms YangBounds.lower_bound_slope_63_13
