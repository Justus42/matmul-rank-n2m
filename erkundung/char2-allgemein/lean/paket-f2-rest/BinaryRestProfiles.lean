module

public import YangBounds.BinaryKubik

@[expose] public section

/-! # Binary rest profiles for `⟨3,2,m⟩`, `10 ≤ m ≤ 15`, at length `5m − 1`

Prose sources: `erkundung/char2-allgemein/chatgpt-f2-kubik-m12-15.md`, §2 (Dot's rest lists at
the critical lengths 59, 64, 69, 74), `erkundung/char2-allgemein/chatgpt-restprofile-9-11.md`,
§1 (profile names `A₁₀`, `A₁₁`, `E₁₁`), `erkundung/a10-a12/opus-binaerer-schritt-m10-12.md`
(`A₁₂`, `C₁₂`).

For a binary algorithm in characteristic 2, `binary_moving_frame` (`paket-lemma-f`) gives a
moving frame `M` of length `r' ≤ r`; Lemma F gives `s = 0` (`binary_s_eq_zero`,
`paket-kubik`). With `s = 0` the two dimension identities and the nonnegativity of the
defects give, for `m ≤ 15` and `r ≤ 5m − 1`:

* `r' = 5m − 1` (shorter frames violate `3m ≤ 8x`);
* `n = 3 + g + d + e` and `h* = m − 8 − 2g − 3d − 3e`;
* at `d = 0`, `six_n_le_S` (`6n ≤ dim S = 2m − 1 − g`) gives `7g + 6e ≤ 2m − 19`.

For `10 ≤ m ≤ 15` these conditions leave exactly the finite lists `restProfiles m`, in Dot's
tuple order `(v, g, d, e, h*, n, s)`. For `m ≤ 9` they leave nothing
(`binary_length_ge_five_mul`).

* `binary_rest_profile`: the profile of the moving frame lies in `restProfiles m`.
* `binary_rest_profile_ten`, …, `binary_rest_profile_fifteen`: the same with the list written
  out.
* `binary_length_ge_five_mul`: for `m ≤ 9`, every binary algorithm has length `≥ 5m`.
* `binary_ten_length_of_no_A10`, `binary_ten_rank_zmod_two_of_no_A10`: the length 49 at
  `m = 10` is excluded as soon as the single profile `A₁₀ = (3,0,0,0,2,3,0)` is. -/

noncomputable section

namespace YangBounds.Slope.Binary

open S4BedingterAusschluss K327 Fam Module
open Brent

universe u

section RestProfiles

/-- Dot's rest lists, tuple order `(v, g, d, e, h*, n, s)`. -/
def restProfiles : ℕ → List (ℤ × ℤ × ℤ × ℤ × ℤ × ℤ × ℤ)
  | 10 => [(3, 0, 0, 0, 2, 3, 0)]
  | 11 => [(3, 0, 0, 0, 3, 3, 0), (4, 0, 1, 0, 0, 4, 0)]
  | 12 => [(3, 0, 0, 0, 4, 3, 0), (4, 0, 1, 0, 1, 4, 0)]
  | 13 => [(3, 0, 0, 0, 5, 3, 0), (4, 0, 0, 1, 2, 4, 0), (4, 0, 1, 0, 2, 4, 0),
      (4, 1, 0, 0, 3, 4, 0), (5, 1, 1, 0, 0, 5, 0)]
  | 14 => [(3, 0, 0, 0, 6, 3, 0), (4, 0, 0, 1, 3, 4, 0), (4, 0, 1, 0, 3, 4, 0),
      (4, 1, 0, 0, 4, 4, 0), (5, 0, 1, 1, 0, 5, 0), (5, 0, 2, 0, 0, 5, 0),
      (5, 1, 1, 0, 1, 5, 0)]
  | 15 => [(3, 0, 0, 0, 7, 3, 0), (4, 0, 0, 1, 4, 4, 0), (4, 0, 1, 0, 4, 4, 0),
      (4, 1, 0, 0, 5, 4, 0), (5, 0, 1, 1, 1, 5, 0), (5, 0, 2, 0, 1, 5, 0),
      (5, 1, 1, 0, 2, 5, 0), (6, 2, 1, 0, 0, 6, 0)]
  | _ => []

/-- The profile arithmetic with `s = 0`: for `m ≤ 15` and `r ≤ 5m − 1` the frame has length
`5m − 1`, `n = 3 + g + d + e`, `h* = m − 8 − 2g − 3d − 3e`, and at `d = 0`,
`7g + 6e ≤ 2m − 19`. -/
private theorem rest_arith {m r x v g d e hStar n s kp dimS : ℤ}
    (hm : m ≤ 15) (hrle : r ≤ 5 * m - 1)
    (hx : x = 5 * r - 24 * m)
    (hg : 0 ≤ g) (hd : 0 ≤ d) (he : 0 ≤ e) (hh : 0 ≤ hStar) (hs : s = 0)
    (hvDim : v = n - s)
    (hDIM1 : x = v + g + 2 * d + 2 * e + hStar)
    (hDIM2 : 5 * s = 3 * m - 8 * x + 10 * g + 15 * d + 15 * e + 5 * hStar)
    (hKp : kp + 3 * m = r) (hgDef : g = kp - dimS)
    (hSix : d = 0 → 6 * n ≤ dimS) :
    r = 5 * m - 1 ∧ n = 3 + g + d + e ∧ hStar = m - 8 - 2 * g - 3 * d - 3 * e ∧
      (d = 0 → 7 * g + 6 * e ≤ 2 * m - 19) := by
  have hr : r = 5 * m - 1 := by omega
  refine ⟨hr, by omega, by omega, fun hd0 => ?_⟩
  have := hSix hd0
  omega

/-- For `m ≤ 9` the profile arithmetic has no solution. -/
private theorem small_arith {m r x v g d e hStar n s kp dimS : ℤ}
    (hm : m ≤ 9) (hrle : r ≤ 5 * m - 1)
    (hx : x = 5 * r - 24 * m)
    (hg : 0 ≤ g) (hd : 0 ≤ d) (he : 0 ≤ e) (hh : 0 ≤ hStar) (hs : s = 0)
    (hvDim : v = n - s)
    (hDIM1 : x = v + g + 2 * d + 2 * e + hStar)
    (hDIM2 : 5 * s = 3 * m - 8 * x + 10 * g + 15 * d + 15 * e + 5 * hStar)
    (hKp : kp + 3 * m = r) (hgDef : g = kp - dimS)
    (hSix : d = 0 → 6 * n ≤ dimS) : False := by
  have hd0 : d = 0 := by omega
  have := hSix hd0
  omega

/-- The finite enumeration: the solutions of the profile arithmetic for `10 ≤ m ≤ 15` are
exactly the entries of `restProfiles m` (here only the inclusion is needed). -/
private theorem rest_list {m : ℕ} {v g d e hStar n s : ℤ} (hm10 : 10 ≤ m) (hm15 : m ≤ 15)
    (hg : 0 ≤ g) (hd : 0 ≤ d) (he : 0 ≤ e) (hh : 0 ≤ hStar) (hs : s = 0) (hv : v = n - s)
    (hn : n = 3 + g + d + e) (hH : hStar = (m : ℤ) - 8 - 2 * g - 3 * d - 3 * e)
    (hSix : d = 0 → 7 * g + 6 * e ≤ 2 * (m : ℤ) - 19) :
    (v, g, d, e, hStar, n, s) ∈ restProfiles m := by
  have hg3 : g ≤ 3 := by omega
  have hd2 : d ≤ 2 := by omega
  have he2 : e ≤ 2 := by omega
  subst hs
  subst hv
  subst hn
  subst hH
  interval_cases m <;> interval_cases g <;> interval_cases d <;> interval_cases e <;>
    first | (exfalso; omega) | simp [restProfiles]

/-- **Rest profiles.** Over a field with `2 = 0`, let `alg0` be an algorithm for `⟨3,2,m⟩`,
`10 ≤ m ≤ 15`, of length `r = 5m − 1` with binary coefficients. Then there are a binary frame
`alg` and its moving frame `M`, both of length `r`, and the profile
`(v, g, d, e, h*, n, s)` of `M` lies in `restProfiles m`. -/
theorem binary_rest_profile {K : Type u} [Field K] (hTwo : (2 : K) = 0) {m r : ℕ}
    (hm10 : 10 ≤ m) (hm15 : m ≤ 15) (hr : r + 1 = 5 * m)
    (alg0 : BilinearAlgorithm K 3 2 m r) (hbin : BinaryCoeffs alg0) :
    ∃ (alg : BilinearAlgorithm (RatFunc K) 3 2 m r)
      (M : BilinearAlgorithm (RatFunc (RatFunc K)) 3 2 m r),
      BinaryFrame alg ∧ Moves alg M ∧ Scaled M ∧ FiberProp M ∧
        (v M, g M, d M, e M, hStar M, n M, s M) ∈ restProfiles m := by
  classical
  obtain ⟨r', hr', alg, M, -, -, hb, hm, hsM, hfM, -, -⟩ := binary_moving_frame hTwo alg0 hbin
  have hTwo' : (2 : RatFunc (RatFunc K)) = 0 := two_eq_zero_ratFunc (two_eq_zero_ratFunc hTwo)
  have hx : x M = 5 * (r' : ℤ) - 24 * (m : ℤ) := by simp [x]
  have hsZero : s M = 0 := binary_s_eq_zero hTwo' hb hm
  have hvDim : v M = n M - s M := rfl
  obtain ⟨hDIM1, hDIM2⟩ := slope_dimension_identities M hsM
  obtain ⟨-, hg, hd, he, hh⟩ := koszul_defects_nonneg M hsM
  have hKpZ : (finrank (RatFunc (RatFunc K)) (Kprime M) : ℤ) + 3 * (m : ℤ) = r' := by
    exact_mod_cast decomp_finrank_Kprime M
  have hgDef : g M = (finrank (RatFunc (RatFunc K)) (Kprime M) : ℤ) -
      (finrank (RatFunc (RatFunc K)) (subP1 M (Jspace M)) : ℤ) := rfl
  have hSix : d M = 0 → 6 * n M ≤
      (finrank (RatFunc (RatFunc K)) (subP1 M (Jspace M)) : ℤ) :=
    fun hd0 => six_n_le_S hm hsM hfM hd0 hTwo' (frobWitness_of_moves hTwo' hb hm)
  obtain ⟨hrEq, hn, hH, hSix'⟩ := rest_arith (m := (m : ℤ)) (r := (r' : ℤ))
    (by exact_mod_cast hm15) (by omega) hx hg hd he hh hsZero hvDim hDIM1 hDIM2 hKpZ hgDef hSix
  have hrr : r' = r := by omega
  subst hrr
  exact ⟨alg, M, hb, hm, hsM, hfM,
    rest_list hm10 hm15 hg hd he hh hsZero hvDim hn hH hSix'⟩

/-- `m = 10`, length 49: only `A₁₀`. -/
theorem binary_rest_profile_ten {K : Type u} [Field K] (hTwo : (2 : K) = 0)
    (alg0 : BilinearAlgorithm K 3 2 10 49) (hbin : BinaryCoeffs alg0) :
    ∃ (alg : BilinearAlgorithm (RatFunc K) 3 2 10 49)
      (M : BilinearAlgorithm (RatFunc (RatFunc K)) 3 2 10 49),
      BinaryFrame alg ∧ Moves alg M ∧ Scaled M ∧ FiberProp M ∧
        (v M, g M, d M, e M, hStar M, n M, s M) = (3, 0, 0, 0, 2, 3, 0) := by
  obtain ⟨alg, M, h1, h2, h3, h4, h5⟩ :=
    binary_rest_profile hTwo (by norm_num) (by norm_num) (by norm_num) alg0 hbin
  exact ⟨alg, M, h1, h2, h3, h4, by simpa [restProfiles] using h5⟩

/-- `m = 11`, length 54: `A₁₁` or `E₁₁`. -/
theorem binary_rest_profile_eleven {K : Type u} [Field K] (hTwo : (2 : K) = 0)
    (alg0 : BilinearAlgorithm K 3 2 11 54) (hbin : BinaryCoeffs alg0) :
    ∃ (alg : BilinearAlgorithm (RatFunc K) 3 2 11 54)
      (M : BilinearAlgorithm (RatFunc (RatFunc K)) 3 2 11 54),
      BinaryFrame alg ∧ Moves alg M ∧ Scaled M ∧ FiberProp M ∧
        (v M, g M, d M, e M, hStar M, n M, s M) ∈
          [(3, 0, 0, 0, 3, 3, 0), (4, 0, 1, 0, 0, 4, 0)] :=
  binary_rest_profile hTwo (by norm_num) (by norm_num) (by norm_num) alg0 hbin

/-- `m = 12`, length 59: `A₁₂` or `C₁₂`. -/
theorem binary_rest_profile_twelve {K : Type u} [Field K] (hTwo : (2 : K) = 0)
    (alg0 : BilinearAlgorithm K 3 2 12 59) (hbin : BinaryCoeffs alg0) :
    ∃ (alg : BilinearAlgorithm (RatFunc K) 3 2 12 59)
      (M : BilinearAlgorithm (RatFunc (RatFunc K)) 3 2 12 59),
      BinaryFrame alg ∧ Moves alg M ∧ Scaled M ∧ FiberProp M ∧
        (v M, g M, d M, e M, hStar M, n M, s M) ∈
          [(3, 0, 0, 0, 4, 3, 0), (4, 0, 1, 0, 1, 4, 0)] :=
  binary_rest_profile hTwo (by norm_num) (by norm_num) (by norm_num) alg0 hbin

/-- `m = 13`, length 64: Dot's rows 13.1, 13.2, 13.3, 13.5, 13.7. -/
theorem binary_rest_profile_thirteen {K : Type u} [Field K] (hTwo : (2 : K) = 0)
    (alg0 : BilinearAlgorithm K 3 2 13 64) (hbin : BinaryCoeffs alg0) :
    ∃ (alg : BilinearAlgorithm (RatFunc K) 3 2 13 64)
      (M : BilinearAlgorithm (RatFunc (RatFunc K)) 3 2 13 64),
      BinaryFrame alg ∧ Moves alg M ∧ Scaled M ∧ FiberProp M ∧
        (v M, g M, d M, e M, hStar M, n M, s M) ∈
          [(3, 0, 0, 0, 5, 3, 0), (4, 0, 0, 1, 2, 4, 0), (4, 0, 1, 0, 2, 4, 0),
            (4, 1, 0, 0, 3, 4, 0), (5, 1, 1, 0, 0, 5, 0)] :=
  binary_rest_profile hTwo (by norm_num) (by norm_num) (by norm_num) alg0 hbin

/-- `m = 14`, length 69: Dot's rows 14.1, 14.2, 14.3, 14.5, 14.7, 14.8, 14.9. -/
theorem binary_rest_profile_fourteen {K : Type u} [Field K] (hTwo : (2 : K) = 0)
    (alg0 : BilinearAlgorithm K 3 2 14 69) (hbin : BinaryCoeffs alg0) :
    ∃ (alg : BilinearAlgorithm (RatFunc K) 3 2 14 69)
      (M : BilinearAlgorithm (RatFunc (RatFunc K)) 3 2 14 69),
      BinaryFrame alg ∧ Moves alg M ∧ Scaled M ∧ FiberProp M ∧
        (v M, g M, d M, e M, hStar M, n M, s M) ∈
          [(3, 0, 0, 0, 6, 3, 0), (4, 0, 0, 1, 3, 4, 0), (4, 0, 1, 0, 3, 4, 0),
            (4, 1, 0, 0, 4, 4, 0), (5, 0, 1, 1, 0, 5, 0), (5, 0, 2, 0, 0, 5, 0),
            (5, 1, 1, 0, 1, 5, 0)] :=
  binary_rest_profile hTwo (by norm_num) (by norm_num) (by norm_num) alg0 hbin

/-- `m = 15`, length 74: Dot's rows 15.1, 15.2, 15.3, 15.6, 15.9, 15.10, 15.12, 15.17. -/
theorem binary_rest_profile_fifteen {K : Type u} [Field K] (hTwo : (2 : K) = 0)
    (alg0 : BilinearAlgorithm K 3 2 15 74) (hbin : BinaryCoeffs alg0) :
    ∃ (alg : BilinearAlgorithm (RatFunc K) 3 2 15 74)
      (M : BilinearAlgorithm (RatFunc (RatFunc K)) 3 2 15 74),
      BinaryFrame alg ∧ Moves alg M ∧ Scaled M ∧ FiberProp M ∧
        (v M, g M, d M, e M, hStar M, n M, s M) ∈
          [(3, 0, 0, 0, 7, 3, 0), (4, 0, 0, 1, 4, 4, 0), (4, 0, 1, 0, 4, 4, 0),
            (4, 1, 0, 0, 5, 4, 0), (5, 0, 1, 1, 1, 5, 0), (5, 0, 2, 0, 1, 5, 0),
            (5, 1, 1, 0, 2, 5, 0), (6, 2, 1, 0, 0, 6, 0)] :=
  binary_rest_profile hTwo (by norm_num) (by norm_num) (by norm_num) alg0 hbin

end RestProfiles

section Small

/-- For `m ≤ 9`, over a field with `2 = 0`, every algorithm for `⟨3,2,m⟩` with binary
coefficients has length at least `5m`. -/
theorem binary_length_ge_five_mul {K : Type u} [Field K] (hTwo : (2 : K) = 0) {m r : ℕ}
    (hm9 : m ≤ 9) (alg0 : BilinearAlgorithm K 3 2 m r) (hbin : BinaryCoeffs alg0) :
    5 * m ≤ r := by
  classical
  by_contra! hShort
  obtain ⟨r', hr', alg, M, -, -, hb, hm, hsM, hfM, -, -⟩ := binary_moving_frame hTwo alg0 hbin
  have hTwo' : (2 : RatFunc (RatFunc K)) = 0 := two_eq_zero_ratFunc (two_eq_zero_ratFunc hTwo)
  have hx : x M = 5 * (r' : ℤ) - 24 * (m : ℤ) := by simp [x]
  have hsZero : s M = 0 := binary_s_eq_zero hTwo' hb hm
  have hvDim : v M = n M - s M := rfl
  obtain ⟨hDIM1, hDIM2⟩ := slope_dimension_identities M hsM
  obtain ⟨-, hg, hd, he, hh⟩ := koszul_defects_nonneg M hsM
  have hKpZ : (finrank (RatFunc (RatFunc K)) (Kprime M) : ℤ) + 3 * (m : ℤ) = r' := by
    exact_mod_cast decomp_finrank_Kprime M
  have hgDef : g M = (finrank (RatFunc (RatFunc K)) (Kprime M) : ℤ) -
      (finrank (RatFunc (RatFunc K)) (subP1 M (Jspace M)) : ℤ) := rfl
  exact small_arith (m := (m : ℤ)) (r := (r' : ℤ)) (by exact_mod_cast hm9) (by omega) hx hg hd
    he hh hsZero hvDim hDIM1 hDIM2 hKpZ hgDef
    (fun hd0 => six_n_le_S hm hsM hfM hd0 hTwo' (frobWitness_of_moves hTwo' hb hm))

/-- Over `F₂`, `45 ≤ tensorRank (ZMod 2) 3 2 9`, without B-045. -/
theorem binary_nine_rank_zmod_two : 45 ≤ YangBounds.tensorRank (ZMod 2) 3 2 9 := by
  obtain ⟨alg⟩ := tensorRank_attained (K := ZMod 2) (n := 3) (l := 2) (m := 9)
  exact binary_length_ge_five_mul (by decide) (by norm_num) alg (binaryCoeffs_zmod_two alg)

end Small

section TenReduction

/-- **Reduction of `A₁₀`.** Over a field with `2 = 0`: if no binary frame of length 49 at
`m = 10` has a moving frame with profile `A₁₀ = (3,0,0,0,2,3,0)`, then every algorithm for
`⟨3,2,10⟩` with binary coefficients has length at least 50. -/
theorem binary_ten_length_of_no_A10 {K : Type u} [Field K] (hTwo : (2 : K) = 0)
    (hA : ∀ (alg : BilinearAlgorithm (RatFunc K) 3 2 10 49)
      (M : BilinearAlgorithm (RatFunc (RatFunc K)) 3 2 10 49),
      BinaryFrame alg → Moves alg M → Scaled M → FiberProp M →
        (v M, g M, d M, e M, hStar M, n M, s M) ≠ (3, 0, 0, 0, 2, 3, 0))
    {r : ℕ} (alg0 : BilinearAlgorithm K 3 2 10 r) (hbin : BinaryCoeffs alg0) : 50 ≤ r := by
  by_contra! hShort
  have hSlope := binary_slope hTwo alg0 hbin
  have hr : r = 49 := by omega
  subst hr
  obtain ⟨alg, M, h1, h2, h3, h4, h5⟩ := binary_rest_profile_ten hTwo alg0 hbin
  exact hA alg M h1 h2 h3 h4 h5

/-- Over `F₂`: `50 ≤ tensorRank (ZMod 2) 3 2 10`, under the hypothesis that the profile
`A₁₀` does not occur. -/
theorem binary_ten_rank_zmod_two_of_no_A10
    (hA : ∀ (alg : BilinearAlgorithm (RatFunc (ZMod 2)) 3 2 10 49)
      (M : BilinearAlgorithm (RatFunc (RatFunc (ZMod 2))) 3 2 10 49),
      BinaryFrame alg → Moves alg M → Scaled M → FiberProp M →
        (v M, g M, d M, e M, hStar M, n M, s M) ≠ (3, 0, 0, 0, 2, 3, 0)) :
    50 ≤ YangBounds.tensorRank (ZMod 2) 3 2 10 := by
  obtain ⟨alg⟩ := tensorRank_attained (K := ZMod 2) (n := 3) (l := 2) (m := 10)
  exact binary_ten_length_of_no_A10 (by decide) hA alg (binaryCoeffs_zmod_two alg)

end TenReduction

end YangBounds.Slope.Binary
