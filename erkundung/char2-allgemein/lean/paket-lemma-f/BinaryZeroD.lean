module

public import YangBounds.BinaryFrameBridge
public import YangBounds.SlopeHasse
public import YangBounds.SlopeSixtyThreeCharTwo
public import YangBounds.YangN3
public import YangBounds.CeilBound

@[expose] public section

/-! # Lemma F at zero defect and the length 88 for binary `⟨3,2,18⟩`

Prose sources: `erkundung/char2-allgemein/opus-gegenlesung-m18.md`, Teil 1 A.1–A.4 and
Teil 2 Punkt 1; `erkundung/a10-a12/opus-binaerer-schritt-m10-12.md`, §1.3 and §2.2.

* `frame_gen_binary`: `Fam.frame_gen` with the additional conclusion `BinaryFrame` (the proof
  of `frame_gen`, unchanged, with one more component in the final `refine`).
* `binary_moving_frame`: from an algorithm with binary coefficients over a field with `2 = 0`,
  base change to `K(x)`, removal of the zero forms, `frame_gen_binary` and
  `exists_moving_frame` give a moving frame `M` with `Moves`, `Scaled`, `FiberProp`,
  `D_H = ⊥` and `V₀ = ⊥` (the frame bridge).
* `six_n_le_S`: at `d = 0`, `quadratic_budget_two`, `HP2_le_S`, `zero_d_brentU`,
  `zero_d_brentQ`, `zero_brent_quadratic_budgets` and Lemma F give `6n ≤ dim S`.
* `binary_eighteen_length`: every algorithm for `⟨3,2,18⟩` with binary coefficients over a
  field with `2 = 0` has length at least 89; `binary_eighteen_rank_zmod_two`: `89 ≤ R_{F₂}`. -/

noncomputable section

namespace YangBounds.Slope.Binary

open S4BedingterAusschluss K327 Fam Module Matrix
open Brent

universe u

section FrameGen

variable {K : Type u} [Field K]

/-- `Fam.frame_gen` with binary coefficients: the frame it builds is a `BinaryFrame`. -/
theorem frame_gen_binary [Infinite K] {m r : ℕ} (alg : BilinearAlgorithm K 3 2 m r)
    (h0 : ∀ t, alg.alpha t ≠ 0) (hbin : BinaryCoeffs alg) :
    ∃ alg' : BilinearAlgorithm K 3 2 m r,
      Scaled alg' ∧ YangN3Teil3.SN2 alg' ∧ FiberProp alg' ∧ BinaryFrame alg' := by
  classical
  -- The ordered pairs that satisfy neither (I) nor (II) of K-32.
  let P : Fin r × Fin r → Prop := fun p =>
    (¬ ∃ c : K, c ≠ 0 ∧ alg.alpha p.2 = c • alg.alpha p.1) ∧
      ¬ ((coeffMat (alg.alpha p.1)).rank = 1 ∧ (coeffMat (alg.alpha p.2)).rank = 1 ∧
        LinearMap.range (coeffMat (alg.alpha p.1)).mulVecLin =
          LinearMap.range (coeffMat (alg.alpha p.2)).mulVecLin)
  have hex : ∀ p, P p → ∃ g : (YangN3Teil2.Var → K) → K, YangN3Teil2.IsNonzeroPolyFun g ∧
      ∀ x, g x ≠ 0 →
        LinearIndependent K ![coeffMat (alg.alpha p.1) *ᵥ YangN3Teil2.rowT x,
          coeffMat (alg.alpha p.2) *ᵥ YangN3Teil2.rowT x] :=
    fun p hp => pair_forms _ _ (h0 p.1) (h0 p.2) hp.1 hp.2
  -- One polynomial function per bad pair, the constant 1 for the other pairs.
  let gp : Fin r × Fin r → (YangN3Teil2.Var → K) → K := fun p =>
    if hp : P p then Classical.choose (hex p hp) else fun _ => 1
  have hgp : ∀ p, YangN3Teil2.IsNonzeroPolyFun (gp p) := by
    intro p
    by_cases hp : P p
    · simp only [gp, hp, dite_true]
      exact (Classical.choose_spec (hex p hp)).1
    · simp only [gp, hp, dite_false]
      exact ⟨YangN3Teil2.IsPolyFun.const 1, 0, one_ne_zero⟩
  have hg := YangN3Teil2.IsNonzeroPolyFun.prod Finset.univ (fun p _ => hgp p)
  obtain ⟨x, hS, hT, hgx, hSN⟩ := lemmaA_with_factor alg h0 _ hg
  have h1 : YangN3Teil3.SN1
      (YangN3Teil2.changeBasis alg (YangN3Teil2.matS x) (YangN3Teil2.matT x) hS hT) := hSN.1
  have h2 := YangN3.sn2_of_stronglyNormalized hSN
  obtain ⟨hsc, hsn2, hrk⟩ := scale_props _ h1
  obtain ⟨hv, hiv, hrk'⟩ := apoint_change alg h0 x hS hT h1
  refine ⟨_, hsc, hsn2 h2, ?_, binaryFrame_scaleAlg_changeBasis hbin _ _ hS hT h1⟩
  intro t t' _ hpt
  by_cases hp : P (t, t')
  · exfalso
    have hne : gp (t, t') x ≠ 0 := by
      have hgx' : ∏ p ∈ Finset.univ, gp p x ≠ 0 := hgx
      rw [Finset.prod_ne_zero_iff] at hgx'
      exact hgx' _ (Finset.mem_univ _)
    simp only [gp, hp, dite_true] at hne
    exact ((hv t t').mp hpt) ((Classical.choose_spec (hex (t, t') hp)).2 x hne)
  · rcases not_and_or.mp hp with hI | hII
    · exact Or.inl (hiv t t' (not_not.mp hI)).symm
    · obtain ⟨hr1, hr2, -⟩ := not_not.mp hII
      exact Or.inr ⟨by rw [hrk, hrk', hr1], by rw [hrk, hrk', hr2]⟩

/-- `2 = 0` passes to the rational function field. -/
theorem two_eq_zero_ratFunc (hTwo : (2 : K) = 0) : (2 : RatFunc K) = 0 := by
  rw [← map_ofNat (algebraMap K (RatFunc K)) 2, hTwo, map_zero]

/-- **The frame bridge.** An algorithm with binary coefficients over a field with `2 = 0`
gives, after base change to `K(x)`, removal of the zero forms and the frame, a scaled frame
`alg` with the fibre property and a moving frame `M` over `K(x)(z)` with `Moves alg M`,
`Scaled M`, `FiberProp M`, `D_H = ⊥` and `V₀ = ⊥`; the length does not grow. -/
theorem binary_moving_frame (hTwo : (2 : K) = 0) {m r : ℕ}
    (alg0 : BilinearAlgorithm K 3 2 m r) (hbin : BinaryCoeffs alg0) :
    ∃ r' ≤ r, ∃ (alg : BilinearAlgorithm (RatFunc K) 3 2 m r')
      (M : BilinearAlgorithm (RatFunc (RatFunc K)) 3 2 m r'),
      Scaled alg ∧ FiberProp alg ∧ BinaryFrame alg ∧ Moves alg M ∧ Scaled M ∧ FiberProp M ∧
        DH M = ⊥ ∧ V0 M = ⊥ := by
  classical
  let : Infinite (RatFunc K) := infinite_ratFunc K
  let base := alg0.baseChange (RatFunc K)
  let r' := (Finset.univ.filter fun i => base.alpha i ≠ 0).card
  let trimmed : BilinearAlgorithm (RatFunc K) 3 2 m r' := YangN3Teil2.removeZeroAlpha base
  have htrimmed : ∀ i, trimmed.alpha i ≠ 0 := YangN3Teil2.removeZeroAlpha_alpha_ne_zero base
  have hUpper : r' ≤ r := YangN3Teil2.removeZeroAlpha_length_le base
  have hbinT : BinaryCoeffs trimmed :=
    binaryCoeffs_removeZeroAlpha (binaryCoeffs_baseChange hbin)
  obtain ⟨alg, hs, -, hf, hb⟩ := frame_gen_binary trimmed htrimmed hbinT
  obtain ⟨M, hsM, hm⟩ := exists_moving_frame alg hs
  have hfM := moving_fiberProp hs hf hsM hm
  have hTwo' : (2 : RatFunc (RatFunc K)) = 0 := two_eq_zero_ratFunc (two_eq_zero_ratFunc hTwo)
  exact ⟨r', hUpper, alg, M, hs, hf, hb, hm, hsM, hfM, binary_DH_eq_bot hTwo' hb hm hsM,
    binary_V0_eq_bot hTwo' hb hm hsM⟩

end FrameGen

section ZeroD

variable {k : Type u} [Field k] {m r : ℕ}
variable {alg : BilinearAlgorithm k 3 2 m r}
variable {M : BilinearAlgorithm (RatFunc k) 3 2 m r}

local notation "F" => RatFunc k

/-- **Lemma F at `d = 0`.** With a Frobenius witness, `6n ≤ dim S` at zero defect in
characteristic 2 (`quadratic_budget_two` with `𝒟′ ⊆ D_H = 0`, the vanishing budgets at
`d = 0` and `HP₂ ⊆ S`). -/
theorem six_n_le_S (hm : Moves alg M) (hs : Scaled M) (hf : FiberProp M) (hd : d M = 0)
    (hTwo : (2 : F) = 0) (hw : FrobWitness M) :
    6 * n M ≤ (finrank F (subP1 M (Jspace M)) : ℤ) := by
  have hu := zero_d_brentU hm hs hf hd
  have hq := zero_d_brentQ hm hs hf hd
  let : Infinite F := infinite_ratFunc k
  obtain ⟨t, hgood⟩ := exists_good_direction M (k := F) hs
  obtain ⟨hb, hE, hY⟩ := zero_brent_quadratic_budgets M hs hu hq _ hgood.1
  have hQ := quadratic_budget_two hm hs hTwo
  have hD : DEprime M = ⊥ := by
    rw [eq_bot_iff]
    intro f hf'
    have hDE : f ∈ DE M := hf'.1
    have hDH : f ∈ DH M := DE_le_DH hDE
    rwa [DH_eq_bot hs hw] at hDH
  have hS := Submodule.finrank_mono (HP2_le_S M hs)
  rw [hb, hE, hY, hD, finrank_bot, finrank_bot] at hQ
  have hS' : (finrank F (HP2 M) : ℤ) ≤ (finrank F (subP1 M (Jspace M)) : ℤ) := by
    exact_mod_cast hS
  push_cast at hQ
  linarith

end ZeroD

section Eighteen

/-- The profile arithmetic at `m = 18`, `5r − 24m ∈ {3, 8}` (i.e. `r ∈ {87, 88}`): with
`s = 0` the second identity forces `d = 0`, and then `6n ≤ dim S = r − 3m − g` fails. -/
private theorem no_binary_eighteen_profile {r x v g d e hStar n s kp dimS : ℤ}
    (hx : x = 5 * r - 24 * 18) (hr : r = 87 ∨ r = 88)
    (hg : 0 ≤ g) (hd : 0 ≤ d) (he : 0 ≤ e) (hh : 0 ≤ hStar) (hs : s = 0)
    (hvDim : v = n - s)
    (hDIM1 : x = v + g + 2 * d + 2 * e + hStar)
    (hDIM2 : 5 * s = 3 * 18 - 8 * x + 10 * g + 15 * d + 15 * e + 5 * hStar)
    (hKp : kp + 3 * 18 = r) (hgDef : g = kp - dimS)
    (hSix : d = 0 → 6 * n ≤ dimS) : False := by
  have hd0 : d = 0 := by omega
  have := hSix hd0
  omega

/-- Over a field with `2 = 0`, an algorithm for `⟨3,2,18⟩` with binary coefficients has length
at least 89. -/
theorem binary_eighteen_length {K : Type u} [Field K] (hTwo : (2 : K) = 0) {r : ℕ}
    (alg0 : BilinearAlgorithm K 3 2 18 r) (hbin : BinaryCoeffs alg0) : 89 ≤ r := by
  classical
  by_contra! hShort
  obtain ⟨r', hr', alg, M, hs, hf, hb, hm, hsM, hfM, hDH, hV0⟩ :=
    binary_moving_frame hTwo alg0 hbin
  have hTwo' : (2 : RatFunc (RatFunc K)) = 0 := two_eq_zero_ratFunc (two_eq_zero_ratFunc hTwo)
  -- Yang's bound over `K(x)(z)` for the moving frame: `24m + 2 ≤ 5r'`.
  have hYang := YangN3.yang_theorem_one_proof (RatFunc (RatFunc K)) 18 (by omega)
  have hLower : 24 * 18 + 2 ≤ 5 * r' :=
    (ceil_bound_iff 18 r').mp (hYang.trans (tensorRank_le M))
  have hr : (r' : ℤ) = 87 ∨ (r' : ℤ) = 88 := by omega
  have hx : x M = 5 * (r' : ℤ) - 24 * 18 := by simp [x]
  have hsZero : s M = 0 := by
    have h0 : finrank (RatFunc (RatFunc K)) (Fam.V0 M) = 0 := by
      rw [Submodule.finrank_eq_zero]
      exact hV0
    change (finrank (RatFunc (RatFunc K)) (Fam.V0 M) : ℤ) = 0
    rw [h0, Nat.cast_zero]
  have hvDim : v M = n M - s M := rfl
  obtain ⟨hDIM1, hDIM2⟩ := slope_dimension_identities M hsM
  obtain ⟨-, hg, hd, he, hh⟩ := koszul_defects_nonneg M hsM
  have hKp := decomp_finrank_Kprime M
  have hKpZ : (finrank (RatFunc (RatFunc K)) (Kprime M) : ℤ) + 3 * 18 = r' := by
    exact_mod_cast hKp
  have hgDef : g M = (finrank (RatFunc (RatFunc K)) (Kprime M) : ℤ) -
      (finrank (RatFunc (RatFunc K)) (subP1 M (Jspace M)) : ℤ) := rfl
  push_cast at hDIM2
  exact no_binary_eighteen_profile hx hr hg hd he hh hsZero hvDim hDIM1 hDIM2 hKpZ hgDef
    (fun hd0 => six_n_le_S hm hsM hfM hd0 hTwo' (frobWitness_of_moves hTwo' hb hm))

/-- **Binary `⟨3,2,18⟩`.** Over `F₂` the rank of `⟨3,2,18⟩` is at least 89: the length 88
is excluded. -/
theorem binary_eighteen_rank_zmod_two : 89 ≤ YangBounds.tensorRank (ZMod 2) 3 2 18 := by
  obtain ⟨alg⟩ := tensorRank_attained (K := ZMod 2) (n := 3) (l := 2) (m := 18)
  exact binary_eighteen_length (by decide) alg (binaryCoeffs_zmod_two alg)

end Eighteen

end YangBounds.Slope.Binary

open YangBounds.Slope.Binary in
#print axioms frame_gen_binary
open YangBounds.Slope.Binary in
#print axioms binary_moving_frame
open YangBounds.Slope.Binary in
#print axioms six_n_le_S
open YangBounds.Slope.Binary in
#print axioms binary_eighteen_length
open YangBounds.Slope.Binary in
#print axioms binary_eighteen_rank_zmod_two
