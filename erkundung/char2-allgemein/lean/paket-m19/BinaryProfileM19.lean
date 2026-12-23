module

public import YangBounds.BinaryCouplingPlus

@[expose] public section

/-! # (K+) in the moving frame, the bound (B) and the profile at `m = 19`

Prose sources: `erkundung/char2-allgemein/chatgpt-f2-kopplungspreis-44-9.md`, §§1, 4, 5;
`erkundung/char2-allgemein/chatgpt-m19-f2-kopplungspreis-abschluss.md`, §1.

* `coupling_plus_of_moves`: in the binary moving frame, with `ρ_H = dim ℛ`,
  `3n ≤ m + ρ_H`, `ρ_H + ν(λ) ≤ d + q` for both coordinate directions, and
  (K+): `g = 0 ∧ ρ_H > 0 → ρ_H < d + q`.
* `binary_profile`: with `k = 5m − r'` (`r' ≤ r` the frame length) the identities
  `n = 3k + g + d + e`, `m − 8k = 2g + 3d + 3e + h*`, and
  `d > 0 → 9k + 2 ≤ m`, `d = 0 → 19k + 7g + 6e ≤ 2m`.
* `bound_B_zmod_two`: (B) `5m ≤ R + max ⌊2m/19⌋ ⌊(m−2)/9⌋` for `m ≥ 1`.
* `lower_bound_slope_44_9_add_two_zmod_two`: `44m + 2 ≤ 9R` for `m ≥ 20`.
* `profile_m19`: every binary algorithm for `⟨3,2,19⟩` of length `≤ 93` gives a moving frame
  of length exactly `93` with `(k, g, d, e, h*, n) = (2, 0, 0, 0, 3, 6)`. -/

noncomputable section

namespace YangBounds.Slope.Binary

open S4BedingterAusschluss K327 Fam Module

universe u

section Frame

variable {k : Type u} [Field k] {m r : ℕ}
variable {alg : BilinearAlgorithm k 3 2 m r}
variable {M : BilinearAlgorithm (RatFunc k) 3 2 m r}

local notation "F" => RatFunc k

/-- `ρ_H ≤ u_S`: the relation space embeds into `U_S` by `Q`. -/
theorem relKer_le_uS (hTwo : (2 : F) = 0) (hs : Scaled M) (hw : FrobWitness M)
    {C : Matrix (Fin 3) (Fin 3) F} (hC : C.det ≠ 0) (hY : FrobY M C) :
    finrank F (relKer M C) ≤ Brent.uS M := by
  have hmem : ∀ h : relKer M C, frobRel M C h ∈ Brent.USp M := by
    intro h
    have hS := frobRel_mem_S (C := C) hs h
    exact ⟨hS, (syzygy_dimension M hs).1 hS, frobRel_mem_KOn hY h.2⟩
  let f : relKer M C →ₗ[F] Brent.USp M :=
    ((frobRel M C).domRestrict (relKer M C)).codRestrict (Brent.USp M) hmem
  have hf : Function.Injective f := by
    intro a b hab
    apply Subtype.ext
    apply frobRel_injective hTwo hs hw hC
    exact congrArg Subtype.val hab
  exact LinearMap.finrank_le_finrank_of_injective hf

/-- **(K) and (K+) in the moving frame.** There is a relation space `ℛ` (for an invertible
`C`) with `3n ≤ m + ρ_H`, `ρ_H + ν(λ) ≤ d + q` for both coordinate directions `λ`, and, if
`g = 0` and `ρ_H > 0`, `ρ_H < d + q`. -/
theorem coupling_plus_of_moves (hTwo : (2 : F) = 0) (hb : BinaryFrame alg) (hm : Moves alg M)
    (hs : Scaled M) :
    ∃ ρH : ℕ, 3 * n M ≤ (m : ℤ) + ρH ∧
      (∀ i : Fin 2, (ρH : ℤ) + Brent.nu M (direction i) ≤ d M + Brent.qOm M) ∧
      (g M = 0 → 0 < ρH → (ρH : ℤ) < d M + Brent.qOm M) := by
  classical
  obtain ⟨C, A, hC, hA, hY, hK⟩ := frame_kappa hTwo hb hm hs
  have hw := frobWitness_of_moves hTwo hb hm
  have hV0 := binary_V0_eq_bot hTwo hb hm hs
  have h3 := three_n_le_m_add_relKer (C := C) hs
  have hle := relKer_le_uS hTwo hs hw hC hY
  have hU (i : Fin 2) := Brent.uS_add_nu_le hm hs (direction i)
  refine ⟨finrank F (relKer M C), ?_, ?_, ?_⟩
  · unfold n
    exact_mod_cast h3
  · intro i
    have := hU i
    omega
  · intro hg hpos
    by_contra hcon
    have h0 := hU 0
    have h1 := hU 1
    have hsat : finrank F (relKer M C) = Brent.uS M := by omega
    have hnu0 : Brent.nu M (direction 0) = 0 := by omega
    have hnu1 : Brent.nu M (direction 1) = 0 := by omega
    have hbot := saturated_relKer_eq_bot hTwo hs hw hV0 hC hA hY hK hg hsat hnu0 hnu1
    rw [hbot, finrank_bot] at hpos
    exact (lt_irrefl 0) hpos

end Frame

section Profile

/-- The profile arithmetic of §5: from DIM1/DIM2 with `s = 0`, (K), (K+) and the zero-defect
bound. -/
private theorem profile_arith {m r x v g d e hStar n s ρH nu q kp dimS : ℤ}
    (hx : x = 5 * r - 24 * m) (hvDim : v = n - s) (hs0 : s = 0)
    (hDIM1 : x = v + g + 2 * d + 2 * e + hStar)
    (hDIM2 : 5 * s = 3 * m - 8 * x + 10 * g + 15 * d + 15 * e + 5 * hStar)
    (hK : 3 * n ≤ m + ρH) (hρ0 : 0 ≤ ρH) (hU : ρH + nu ≤ d + q) (hnu : 0 ≤ nu)
    (hq : q ≤ g + d) (hKp : g = 0 → 0 < ρH → ρH < d + q)
    (hg : 0 ≤ g) (_hd : 0 ≤ d) (he : 0 ≤ e)
    (hKpr : kp + 3 * m = r) (hgDef : g = kp - dimS) (hSix : d = 0 → 6 * n ≤ dimS) :
    n = 3 * (5 * m - r) + g + d + e ∧
      m - 8 * (5 * m - r) = 2 * g + 3 * d + 3 * e + hStar ∧
      (0 < d → 9 * (5 * m - r) + 2 ≤ m) ∧
      (d = 0 → 19 * (5 * m - r) + 7 * g + 6 * e ≤ 2 * m) := by
  subst hs0
  refine ⟨by omega, by omega, fun hd1 => ?_, fun hd0 => ?_⟩
  · rcases (show g = 0 ∨ 0 < g by omega) with hg0 | hgpos
    · rcases (show ρH = 0 ∨ 0 < ρH by omega) with hr0 | hrpos
      · omega
      · have := hKp hg0 hrpos
        omega
    · omega
  · have := hSix hd0
    omega

variable {K : Type u} [Field K]

/-- **The profile.** Over a field with `2 = 0`, every algorithm for `⟨3,2,m⟩` with binary
coefficients and length `r` gives a moving frame `M` of length `r' ≤ r`; with `k = 5m − r'`:
`n = 3k + g + d + e`, `m − 8k = 2g + 3d + 3e + h*`, `0 ≤ g, d, e, h*`,
`d > 0 → 9k + 2 ≤ m` and `d = 0 → 19k + 7g + 6e ≤ 2m`. -/
theorem binary_profile (hTwo : (2 : K) = 0) {m r : ℕ}
    (alg0 : BilinearAlgorithm K 3 2 m r) (hbin : BinaryCoeffs alg0) :
    ∃ r' ≤ r, ∃ (alg : BilinearAlgorithm (RatFunc K) 3 2 m r')
      (M : BilinearAlgorithm (RatFunc (RatFunc K)) 3 2 m r'),
      BinaryFrame alg ∧ Moves alg M ∧ Scaled M ∧ FiberProp M ∧ V0 M = ⊥ ∧
      n M = 3 * (5 * (m : ℤ) - r') + g M + d M + e M ∧
      (m : ℤ) - 8 * (5 * (m : ℤ) - r') = 2 * g M + 3 * d M + 3 * e M + hStar M ∧
      0 ≤ g M ∧ 0 ≤ d M ∧ 0 ≤ e M ∧ 0 ≤ hStar M ∧
      (0 < d M → 9 * (5 * (m : ℤ) - r') + 2 ≤ m) ∧
      (d M = 0 → 19 * (5 * (m : ℤ) - r') + 7 * g M + 6 * e M ≤ 2 * m) := by
  classical
  obtain ⟨r', hr', alg, M, hs, hf, hb, hm, hsM, hfM, hDH, hV0⟩ :=
    binary_moving_frame hTwo alg0 hbin
  have hTwo' : (2 : RatFunc (RatFunc K)) = 0 := two_eq_zero_ratFunc (two_eq_zero_ratFunc hTwo)
  obtain ⟨ρH, hK, hU, hKp⟩ := coupling_plus_of_moves hTwo' hb hm hsM
  have hq := Brent.qOm_le hsM
  obtain ⟨hDIM1, hDIM2⟩ := slope_dimension_identities M hsM
  obtain ⟨-, hg, hd, he, hh⟩ := koszul_defects_nonneg M hsM
  have hx : x M = 5 * (r' : ℤ) - 24 * (m : ℤ) := rfl
  have hvDim : v M = n M - s M := rfl
  have hs0 : s M = 0 := by
    unfold s
    rw [hV0, finrank_bot]
    rfl
  have hnu : (0 : ℤ) ≤ (Brent.nu M (direction 0) : ℤ) := Int.natCast_nonneg _
  have hKpr := decomp_finrank_Kprime M
  have hKpZ : (finrank (RatFunc (RatFunc K)) (Kprime M) : ℤ) + 3 * (m : ℤ) = r' := by
    exact_mod_cast hKpr
  have hgDef : g M = (finrank (RatFunc (RatFunc K)) (Kprime M) : ℤ) -
      (finrank (RatFunc (RatFunc K)) (subP1 M (Jspace M)) : ℤ) := rfl
  have hSix : d M = 0 →
      6 * n M ≤ (finrank (RatFunc (RatFunc K)) (subP1 M (Jspace M)) : ℤ) :=
    fun hd0 => six_n_le_S hm hsM hfM hd0 hTwo' (frobWitness_of_moves hTwo' hb hm)
  obtain ⟨h1, h2, h3, h4⟩ := profile_arith hx hvDim hs0 hDIM1 hDIM2 hK (Int.natCast_nonneg _)
    (hU 0) hnu hq (fun hg0 hp => hKp hg0 (by exact_mod_cast hp)) hg hd he hKpZ hgDef hSix
  exact ⟨r', hr', alg, M, hb, hm, hsM, hfM, hV0, h1, h2, hg, hd, he, hh, h3, h4⟩

/-- **(B) for an algorithm.** With binary coefficients over a field with `2 = 0`:
`19 (5m − r) ≤ 2m` or `9 (5m − r) + 2 ≤ m`. -/
theorem binary_bound_B (hTwo : (2 : K) = 0) {m r : ℕ}
    (alg0 : BilinearAlgorithm K 3 2 m r) (hbin : BinaryCoeffs alg0) :
    19 * (5 * (m : ℤ) - r) ≤ 2 * m ∨ 9 * (5 * (m : ℤ) - r) + 2 ≤ m := by
  obtain ⟨r', hr', alg, M, -, -, -, -, -, -, -, hg, hd, he, -, h3, h4⟩ :=
    binary_profile hTwo alg0 hbin
  have hr'Z : (r' : ℤ) ≤ r := by exact_mod_cast hr'
  rcases (show d M = 0 ∨ 0 < d M by omega) with hd0 | hd1
  · have := h4 hd0
    left
    omega
  · have := h3 hd1
    right
    omega

/-- **(B) over `F₂`.** For `m ≥ 1`, every algorithm of length `r` for `⟨3,2,m⟩` over
`ZMod 2` satisfies `5m ≤ r + max ⌊2m/19⌋ ⌊(m−2)/9⌋`. -/
theorem bound_B_zmod_two {m r : ℕ} (alg : BilinearAlgorithm (ZMod 2) 3 2 m r) :
    5 * (m : ℤ) ≤ r + max (2 * (m : ℤ) / 19) (((m : ℤ) - 2) / 9) := by
  rcases binary_bound_B (by decide) alg (binaryCoeffs_zmod_two alg) with h | h
  · have : 5 * (m : ℤ) - r ≤ 2 * (m : ℤ) / 19 := by omega
    have := le_max_left (2 * (m : ℤ) / 19) (((m : ℤ) - 2) / 9)
    omega
  · have : 5 * (m : ℤ) - r ≤ ((m : ℤ) - 2) / 9 := by omega
    have := le_max_right (2 * (m : ℤ) / 19) (((m : ℤ) - 2) / 9)
    omega

/-- (B) for the rank over `F₂`. -/
theorem lower_bound_B_zmod_two (m : ℕ) :
    5 * (m : ℤ) ≤ YangBounds.tensorRank (ZMod 2) 3 2 m +
      max (2 * (m : ℤ) / 19) (((m : ℤ) - 2) / 9) := by
  obtain ⟨alg⟩ := tensorRank_attained (K := ZMod 2) (n := 3) (l := 2) (m := m)
  exact bound_B_zmod_two alg

/-- **`44m + 2 ≤ 9r` for `m ≥ 20`**, for every algorithm over `ZMod 2`. -/
theorem slope_44_9_add_two_zmod_two {m r : ℕ} (hm : 20 ≤ m)
    (alg : BilinearAlgorithm (ZMod 2) 3 2 m r) : 44 * m + 2 ≤ 9 * r := by
  have := binary_bound_B (by decide) alg (binaryCoeffs_zmod_two alg)
  omega

/-- `44m + 2 ≤ 9 R_{F₂}(⟨3,2,m⟩)` for every `m ≥ 20`. -/
theorem lower_bound_slope_44_9_add_two_zmod_two {m : ℕ} (hm : 20 ≤ m) :
    44 * m + 2 ≤ 9 * YangBounds.tensorRank (ZMod 2) 3 2 m := by
  obtain ⟨alg⟩ := tensorRank_attained (K := ZMod 2) (n := 3) (l := 2) (m := m)
  exact slope_44_9_add_two_zmod_two hm alg

/-- **The profile at `m = 19`.** Over a field with `2 = 0`, every algorithm for `⟨3,2,19⟩`
with binary coefficients and length `r ≤ 93` gives a moving frame `M` of length exactly `93`
with `k = 2`, `g = d = e = 0`, `h* = 3`, `n = 6` and `dim S = 36`. -/
theorem profile_m19 (hTwo : (2 : K) = 0) {r : ℕ} (hr : r ≤ 93)
    (alg0 : BilinearAlgorithm K 3 2 19 r) (hbin : BinaryCoeffs alg0) :
    ∃ (alg : BilinearAlgorithm (RatFunc K) 3 2 19 93)
      (M : BilinearAlgorithm (RatFunc (RatFunc K)) 3 2 19 93),
      BinaryFrame alg ∧ Moves alg M ∧ Scaled M ∧ FiberProp M ∧ V0 M = ⊥ ∧
      g M = 0 ∧ d M = 0 ∧ e M = 0 ∧ hStar M = 3 ∧ n M = 6 ∧
      finrank (RatFunc (RatFunc K)) (subP1 M (Jspace M)) = 36 := by
  classical
  obtain ⟨r', hr', alg, M, hb, hm, hsM, hfM, hV0, h1, h2, hg, hd, he, hh, h3, h4⟩ :=
    binary_profile hTwo alg0 hbin
  have hr'Z : (r' : ℤ) ≤ 93 := by exact_mod_cast hr'.trans hr
  -- `d > 0` would give `9k + 2 ≤ 19`, i.e. `r' ≥ 94`.
  have hd0 : d M = 0 := by
    by_contra hne
    have := h3 (by omega)
    push_cast at this
    omega
  have h4' := h4 hd0
  push_cast at h1 h2 h4'
  have hr93 : r' = 93 := by omega
  subst hr93
  have hg0 : g M = 0 := by omega
  have he0 : e M = 0 := by omega
  have hKpr := decomp_finrank_Kprime M
  have hgDef : g M = (finrank (RatFunc (RatFunc K)) (Kprime M) : ℤ) -
      (finrank (RatFunc (RatFunc K)) (subP1 M (Jspace M)) : ℤ) := rfl
  refine ⟨alg, M, hb, hm, hsM, hfM, hV0, hg0, hd0, he0, by omega, by omega, ?_⟩
  have : (finrank (RatFunc (RatFunc K)) (subP1 M (Jspace M)) : ℤ) = 36 := by
    have : (finrank (RatFunc (RatFunc K)) (Kprime M) : ℤ) + 3 * 19 = 93 := by
      exact_mod_cast hKpr
    omega
  exact_mod_cast this

end Profile

end YangBounds.Slope.Binary

open YangBounds.Slope.Binary in
#print axioms coupling_plus_of_moves
open YangBounds.Slope.Binary in
#print axioms binary_profile
open YangBounds.Slope.Binary in
#print axioms lower_bound_B_zmod_two
open YangBounds.Slope.Binary in
#print axioms lower_bound_slope_44_9_add_two_zmod_two
open YangBounds.Slope.Binary in
#print axioms profile_m19
