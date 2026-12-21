module

public import YangBounds.BinaryZeroD
public import YangBounds.SlopeBrentImage
public import YangBounds.SlopeFifteen

@[expose] public section

/-! # The cubic lemma for binary algorithms in the moving frame

Prose sources: `erkundung/char2-allgemein/chatgpt-m17-f2-abschluss.md`, §2 (the lemma
`3s − w ≤ u_S ≤ g + 2d`), `erkundung/char2-allgemein/fable-gegenlesung-m17-abschluss.md`,
§§1–4, and `erkundung/char2-allgemein/opus-kubik-fq.md`, §3.4 (the sharper right-hand side
`g + 2d − q_Y` through `first_budget`).

The prose proves `3s − w ≤ u_S` with the three Fano cubics `X_i X_j (X_i + X_j)`. In the
binary moving frame this inequality is already implied by Lemma F of `paket-lemma-f`:
`binary_V0_eq_bot` gives `V₀ = ⊥`, so `s = 0` and `w = dim I = 0` (`I ⊆ V₀`). The cubic
mechanism itself is therefore not formalized here. The right half is the main-tree theorem
`first_budget` (`SlopeBrentImage.lean`): `u_S + q_Y ≤ g + 2d` for every moving frame.

* `binary_s_eq_zero`, `binary_w_eq_zero`: `s = 0` and `w = 0` for a binary frame in
  characteristic 2.
* `binary_kubik_uS`: `3s − w ≤ u_S`.
* `binary_kubik`: `3s − w + q_Y ≤ g + 2d` (strong form); `binary_kubik_weak`: `2s ≤ g + 2d`.
* `binary_slope`: with `s = 0` the second dimension identity gives `3m ≤ 8x`, hence
  `39m ≤ 8r` for every binary algorithm in characteristic 2. -/

noncomputable section

namespace YangBounds.Slope.Binary

open S4BedingterAusschluss K327 Fam Module
open Brent

universe u

section Kubik

variable {k : Type u} [Field k] {m r : ℕ}
variable {alg : BilinearAlgorithm k 3 2 m r}
variable {M : BilinearAlgorithm (RatFunc k) 3 2 m r}

local notation "F" => RatFunc k

/-- Lemma F gives `s = dim V₀ = 0` for a binary frame in characteristic 2. -/
theorem binary_s_eq_zero (hTwo : (2 : F) = 0) (hb : BinaryFrame alg) (hm : Moves alg M) :
    s M = 0 := by
  have hV0 := binary_V0_eq_bot hTwo hb hm (scaled_of_moves' hm)
  change (finrank F (Fam.V0 M) : ℤ) = 0
  rw [hV0, finrank_bot, Nat.cast_zero]

/-- `w = dim I = 0`, because `I ⊆ V₀ = ⊥`. -/
theorem binary_w_eq_zero (hTwo : (2 : F) = 0) (hb : BinaryFrame alg) (hm : Moves alg M) :
    finrank F (Isp M) = 0 := by
  have hV0 := binary_V0_eq_bot hTwo hb hm (scaled_of_moves' hm)
  have hle : Isp M ≤ ⊥ := by
    rw [← hV0]
    exact Isp_le_V0
  rw [le_bot_iff.mp hle, finrank_bot]

/-- **Cubic lemma, left half**: `3s − w ≤ u_S = dim(S ∩ U)`. -/
theorem binary_kubik_uS (hTwo : (2 : F) = 0) (hb : BinaryFrame alg) (hm : Moves alg M) :
    3 * s M - (finrank F (Isp M) : ℤ) ≤ (uS M : ℤ) := by
  rw [binary_s_eq_zero hTwo hb hm, binary_w_eq_zero hTwo hb hm]
  simp

/-- **Cubic lemma, strong form**: `3s − w + q_Y ≤ g + 2d`. -/
theorem binary_kubik (hTwo : (2 : F) = 0) (hb : BinaryFrame alg) (hm : Moves alg M) :
    3 * s M - (finrank F (Isp M) : ℤ) + qY M ≤ g M + 2 * d M := by
  have h1 := binary_kubik_uS hTwo hb hm
  have h2 := (first_budget hm (scaled_of_moves' hm)).2
  linarith

/-- **Cubic lemma, weak form**: `2s ≤ g + 2d`. -/
theorem binary_kubik_weak (hTwo : (2 : F) = 0) (hb : BinaryFrame alg) (hm : Moves alg M) :
    2 * s M ≤ g M + 2 * d M := by
  have h := binary_kubik hTwo hb hm
  have hw : (finrank F (Isp M) : ℤ) ≤ s M := by
    change (finrank F (Isp M) : ℤ) ≤ (finrank F (Fam.V0 M) : ℤ)
    exact_mod_cast Submodule.finrank_mono Isp_le_V0
  have hq : (0 : ℤ) ≤ qY M := by positivity
  linarith

end Kubik

section Slope

/-- With `s = 0`, the second dimension identity gives `3m ≤ 8x`, so `39m ≤ 8r`: over a field
with `2 = 0`, every algorithm for `⟨3,2,m⟩` with binary coefficients has length `r` with
`39m ≤ 8r`. -/
theorem binary_slope {K : Type u} [Field K] (hTwo : (2 : K) = 0) {m r : ℕ}
    (alg0 : BilinearAlgorithm K 3 2 m r) (hbin : BinaryCoeffs alg0) : 39 * m ≤ 8 * r := by
  obtain ⟨r', hr', alg, M, -, -, hb, hm, hsM, -, -, -⟩ := binary_moving_frame hTwo alg0 hbin
  have hTwo' : (2 : RatFunc (RatFunc K)) = 0 := two_eq_zero_ratFunc (two_eq_zero_ratFunc hTwo)
  have hs := binary_s_eq_zero hTwo' hb hm
  obtain ⟨-, hDIM2⟩ := slope_dimension_identities M hsM
  obtain ⟨-, hg, hd, he, hh⟩ := koszul_defects_nonneg M hsM
  have hx : x M = 5 * (r' : ℤ) - 24 * (m : ℤ) := by simp [x]
  have : (39 * m : ℤ) ≤ 8 * r' := by omega
  omega

end Slope

end YangBounds.Slope.Binary

open YangBounds.Slope.Binary in
#print axioms binary_s_eq_zero
open YangBounds.Slope.Binary in
#print axioms binary_w_eq_zero
open YangBounds.Slope.Binary in
#print axioms binary_kubik_uS
open YangBounds.Slope.Binary in
#print axioms binary_kubik
open YangBounds.Slope.Binary in
#print axioms binary_kubik_weak
open YangBounds.Slope.Binary in
#print axioms binary_slope
