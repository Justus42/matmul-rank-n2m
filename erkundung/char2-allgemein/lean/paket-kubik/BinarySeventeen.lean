module

public import YangBounds.BinaryKubik

@[expose] public section

/-! # The length 83 for binary `⟨3,2,17⟩`

Prose sources: `erkundung/char2-allgemein/chatgpt-m17-f2-abschluss.md`, §3, and
`erkundung/char2-allgemein/fable-gegenlesung-m17-abschluss.md`, §4 (at length 83 only the
A-profile `(n, s, g, d, e, h*) = (6, 0, 0, 0, 0, 1)` survives the cubic lemma).

The proof has the structure of `binary_eighteen_length` (`paket-lemma-f`):
`binary_moving_frame` gives a moving frame of length `r' ≤ r`; Yang's bound gives
`r' ∈ {82, 83}`; `s = 0` (Lemma F, `binary_s_eq_zero`) and DIM2 exclude `r' = 82` and force
the A-profile at `r' = 83`; there `six_n_le_S` (`6n ≤ dim S` at `d = 0`) gives `36 ≤ 32`.
The A-profile is thus excluded by `six_n_le_S`, not by `3n ≤ m` as in Fable's §4.

* `binary_seventeen_length`: over a field with `2 = 0`, every algorithm for `⟨3,2,17⟩` with
  binary coefficients has length at least 84.
* `binary_seventeen_rank_zmod_two`: `84 ≤ tensorRank (ZMod 2) 3 2 17`. -/

noncomputable section

namespace YangBounds.Slope.Binary

open S4BedingterAusschluss K327 Fam Module
open Brent

universe u

section Seventeen

/-- The profile arithmetic at `m = 17`, `r ∈ {82, 83}`: with `s = 0` the second identity
excludes `r = 82` and forces `g = d = e = 0`, `h* = 1` at `r = 83`; then `6n ≤ dim S`
fails (`36 ≤ 32`). -/
private theorem no_binary_seventeen_profile {r x v g d e hStar n s kp dimS : ℤ}
    (hx : x = 5 * r - 24 * 17) (hr : r = 82 ∨ r = 83)
    (hg : 0 ≤ g) (hd : 0 ≤ d) (he : 0 ≤ e) (hh : 0 ≤ hStar) (hs : s = 0)
    (hvDim : v = n - s)
    (hDIM1 : x = v + g + 2 * d + 2 * e + hStar)
    (hDIM2 : 5 * s = 3 * 17 - 8 * x + 10 * g + 15 * d + 15 * e + 5 * hStar)
    (hKp : kp + 3 * 17 = r) (hgDef : g = kp - dimS)
    (hSix : d = 0 → 6 * n ≤ dimS) : False := by
  have hd0 : d = 0 := by omega
  have := hSix hd0
  omega

/-- Over a field with `2 = 0`, an algorithm for `⟨3,2,17⟩` with binary coefficients has length
at least 84. -/
theorem binary_seventeen_length {K : Type u} [Field K] (hTwo : (2 : K) = 0) {r : ℕ}
    (alg0 : BilinearAlgorithm K 3 2 17 r) (hbin : BinaryCoeffs alg0) : 84 ≤ r := by
  classical
  by_contra! hShort
  obtain ⟨r', hr', alg, M, hs, hf, hb, hm, hsM, hfM, hDH, hV0⟩ :=
    binary_moving_frame hTwo alg0 hbin
  have hTwo' : (2 : RatFunc (RatFunc K)) = 0 := two_eq_zero_ratFunc (two_eq_zero_ratFunc hTwo)
  -- Yang's bound over `K(x)(z)` for the moving frame: `24m + 2 ≤ 5r'`.
  have hYang := YangN3.yang_theorem_one_proof (RatFunc (RatFunc K)) 17 (by omega)
  have hLower : 24 * 17 + 2 ≤ 5 * r' :=
    (ceil_bound_iff 17 r').mp (hYang.trans (tensorRank_le M))
  have hr : (r' : ℤ) = 82 ∨ (r' : ℤ) = 83 := by omega
  have hx : x M = 5 * (r' : ℤ) - 24 * 17 := by simp [x]
  have hsZero : s M = 0 := binary_s_eq_zero hTwo' hb hm
  have hvDim : v M = n M - s M := rfl
  obtain ⟨hDIM1, hDIM2⟩ := slope_dimension_identities M hsM
  obtain ⟨-, hg, hd, he, hh⟩ := koszul_defects_nonneg M hsM
  have hKp := decomp_finrank_Kprime M
  have hKpZ : (finrank (RatFunc (RatFunc K)) (Kprime M) : ℤ) + 3 * 17 = r' := by
    exact_mod_cast hKp
  have hgDef : g M = (finrank (RatFunc (RatFunc K)) (Kprime M) : ℤ) -
      (finrank (RatFunc (RatFunc K)) (subP1 M (Jspace M)) : ℤ) := rfl
  push_cast at hDIM2
  exact no_binary_seventeen_profile hx hr hg hd he hh hsZero hvDim hDIM1 hDIM2 hKpZ hgDef
    (fun hd0 => six_n_le_S hm hsM hfM hd0 hTwo' (frobWitness_of_moves hTwo' hb hm))

/-- **Binary `⟨3,2,17⟩`.** Over `F₂` the rank of `⟨3,2,17⟩` is at least 84: the length 83
is excluded. -/
theorem binary_seventeen_rank_zmod_two : 84 ≤ YangBounds.tensorRank (ZMod 2) 3 2 17 := by
  obtain ⟨alg⟩ := tensorRank_attained (K := ZMod 2) (n := 3) (l := 2) (m := 17)
  exact binary_seventeen_length (by decide) alg (binaryCoeffs_zmod_two alg)

end Seventeen

end YangBounds.Slope.Binary

open YangBounds.Slope.Binary in
#print axioms binary_seventeen_length
open YangBounds.Slope.Binary in
#print axioms binary_seventeen_rank_zmod_two
