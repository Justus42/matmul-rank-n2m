module

public import YangBounds.E11EndtestDrei
public import YangBounds.BinaryFrameBeta
public import YangBounds.M11Rest

@[expose] public section

/-! # E₁₁: the frame with binary right factors, joined to the reduction at `m = 11`

Außerhalb der Stufen, ungeprüft, kein Status.

Order: `erkundung/char2-allgemein/auftrag-opus-lean-e11-anschluss.md`.
Report: `erkundung/char2-allgemein/opus-lean-e11-anschluss.md`.

`Slope.Binary.NoProfile11` (`paket-m11`) quantifies over frame algorithms with `BinaryFrame`,
which records only the binary left factors. `BinaryFrameAB` (`paket-m19`,
`BinaryFrameBeta.lean`) adds binary right factors for the same inner change of basis `T`.

* Part A (`NoProfile11AB`, `eleven_rank_of_noE11AB`): the reduction
  `55 ≤ R_{F₂}(⟨3,2,11⟩)` of `M11Rest.eleven_rank_of_noE11` with `BinaryFrameAB` in place of
  `BinaryFrame`. The frame built from the binary algorithm is a `BinaryFrameAB`
  (`frame_gen_binaryAB_of`), so only frames with binary left and right factors remain.
* Part B (`left_path`, `right_path`): in a `BinaryFrameAB`, the left and the right path of a term
  are binary linear forms in the same two inner variables `(s', t') = (s, t) · T`; the right
  path has the swapped order and the common factor `det T⁻¹`.

The proofs of the frame lemmas in Part A repeat the proofs of `frame_gen_binary_of`,
`binary_moving_frame_omega`, `binary_frame_omega`, `binary_rest_profile_omega` (`paket-rahmenbruecke`)
and `eleven_omega_rval`, `eleven_rank_of_noE11` (`paket-rahmenbruecke`, `paket-m11-rest`) with
one more component; those files stay unchanged. -/

noncomputable section

namespace YangBounds.Slope.Binary

open S4BedingterAusschluss K327 Fam Module Matrix
open Brent

universe u

/-! ## Part A: the reduction with binary right factors -/

section FrameOfAB

variable {K : Type u} [Field K] {m r : ℕ}

/-- `frame_gen_binary_of` with binary right coefficients: the frame is a `BinaryFrameAB`. -/
theorem frame_gen_binaryAB_of [Infinite K] (alg : BilinearAlgorithm K 3 2 m r)
    (h0 : ∀ t, alg.alpha t ≠ 0) (hbin : BinaryCoeffs alg) (hbinβ : BinaryCoeffsBeta alg) :
    ∃ alg' : BilinearAlgorithm K 3 2 m r,
      Scaled alg' ∧ YangN3Teil3.SN2 alg' ∧ FiberProp alg' ∧ BinaryFrameAB alg' ∧
        FrameOf alg alg' := by
  classical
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
  have hfo : FrameOf alg (scaleAlg (YangN3Teil2.changeBasis alg (YangN3Teil2.matS x)
      (YangN3Teil2.matT x) hS hT) h1) :=
    ⟨YangN3Teil2.matS x, YangN3Teil2.matT x,
      fun t => ((YangN3Teil2.changeBasis alg (YangN3Teil2.matS x) (YangN3Teil2.matT x) hS
        hT).alpha t (unitMatrix 0 0))⁻¹, hS.ne_zero, hT.ne_zero,
      fun t => inv_ne_zero (h1 t), fun t X => rfl⟩
  refine ⟨_, hsc, hsn2 h2, ?_, binaryFrameAB_scaleAlg_changeBasis hbin hbinβ _ _ hS hT h1, hfo⟩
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

end FrameOfAB

section OmegaAB

variable {m r : ℕ}

/-- `binary_moving_frame_omega` with `BinaryFrameAB`. -/
theorem binary_moving_frame_omega_AB (alg0 : BilinearAlgorithm (ZMod 2) 3 2 m r)
    (h0 : ∀ t, alg0.alpha t ≠ 0) :
    ∃ (alg : BilinearAlgorithm (RatFunc (ZMod 2)) 3 2 m r)
      (M : BilinearAlgorithm (RatFunc (RatFunc (ZMod 2))) 3 2 m r),
      Scaled alg ∧ FiberProp alg ∧ BinaryFrameAB alg ∧ Moves alg M ∧ Scaled M ∧ FiberProp M ∧
        (Om M).card = Fintype.card (A10.OmegaT alg0) := by
  classical
  let : Infinite (RatFunc (ZMod 2)) := infinite_ratFunc (ZMod 2)
  obtain ⟨alg, hs, -, hf, hb, hfo⟩ := frame_gen_binaryAB_of
    (alg0.baseChange (RatFunc (ZMod 2)))
    (baseChange_alpha_ne_zero alg0 · (h0 _))
    (binaryCoeffs_baseChange (binaryCoeffs_zmod_two alg0))
    (binaryCoeffsBeta_baseChange (binaryCoeffsBeta_zmod_two alg0))
  obtain ⟨M, hsM, hm⟩ := exists_moving_frame alg hs
  have hfM := moving_fiberProp hs hf hsM hm
  refine ⟨alg, M, hs, hf, hb, hm, hsM, hfM, ?_⟩
  rw [card_Om_moves hm, card_Om_frameOf hfo, card_Om_baseChange]

/-- `binary_frame_omega` with `BinaryFrameAB`. -/
theorem binary_frame_omega_AB (alg0 : BilinearAlgorithm (ZMod 2) 3 2 m r)
    (hI : A10.IndepProducts alg0) :
    ∃ (alg : BilinearAlgorithm (RatFunc (ZMod 2)) 3 2 m r)
      (M : BilinearAlgorithm (RatFunc (RatFunc (ZMod 2))) 3 2 m r),
      BinaryFrameAB alg ∧ Moves alg M ∧ Scaled M ∧ FiberProp M ∧
        (Fintype.card (A10.OmegaT alg0) : ℤ) + r ≤ 6 * m + 4 * g M + 4 * d M := by
  obtain ⟨alg, M, -, -, hb, hm, hsM, hfM, hc⟩ :=
    binary_moving_frame_omega_AB alg0 (A10.alpha_ne_zero_of_indep alg0 hI)
  refine ⟨alg, M, hb, hm, hsM, hfM, ?_⟩
  have := card_Om_add_le hm hsM
  rw [hc] at this
  exact this

/-- The arithmetic of `binary_rest_profile_omega` (a copy; the original is private). -/
private theorem rb_rest_arith' {m r x v g d e hStar n s kp dimS : ℤ}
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

/-- The profile list of `binary_rest_profile_omega` (a copy; the original is private). -/
private theorem rb_rest_list' {m : ℕ} {v g d e hStar n s : ℤ} (hm10 : 10 ≤ m) (hm15 : m ≤ 15)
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

/-- `binary_rest_profile_omega` with `BinaryFrameAB`. -/
theorem binary_rest_profile_omega_AB (hm10 : 10 ≤ m) (hm15 : m ≤ 15) (hr : r + 1 = 5 * m)
    (alg0 : BilinearAlgorithm (ZMod 2) 3 2 m r) (hI : A10.IndepProducts alg0) :
    ∃ (alg : BilinearAlgorithm (RatFunc (ZMod 2)) 3 2 m r)
      (M : BilinearAlgorithm (RatFunc (RatFunc (ZMod 2))) 3 2 m r),
      BinaryFrameAB alg ∧ Moves alg M ∧ Scaled M ∧ FiberProp M ∧
        (v M, g M, d M, e M, hStar M, n M, s M) ∈ restProfiles m ∧
        (Fintype.card (A10.OmegaT alg0) : ℤ) + r ≤ 6 * m + 4 * g M + 4 * d M := by
  classical
  obtain ⟨alg, M, hbAB, hm, hsM, hfM, hc⟩ := binary_frame_omega_AB alg0 hI
  have hb := hbAB.binaryFrame
  have hTwo' : (2 : RatFunc (RatFunc (ZMod 2))) = 0 :=
    two_eq_zero_ratFunc (two_eq_zero_ratFunc (by decide))
  have hx : x M = 5 * (r : ℤ) - 24 * (m : ℤ) := by simp [x]
  have hsZero : s M = 0 := binary_s_eq_zero hTwo' hb hm
  have hvDim : v M = n M - s M := rfl
  obtain ⟨hDIM1, hDIM2⟩ := slope_dimension_identities M hsM
  obtain ⟨-, hg, hd, he, hh⟩ := koszul_defects_nonneg M hsM
  have hKpZ : (finrank (RatFunc (RatFunc (ZMod 2))) (Kprime M) : ℤ) + 3 * (m : ℤ) = r := by
    exact_mod_cast decomp_finrank_Kprime M
  have hgDef : g M = (finrank (RatFunc (RatFunc (ZMod 2))) (Kprime M) : ℤ) -
      (finrank (RatFunc (RatFunc (ZMod 2))) (subP1 M (Jspace M)) : ℤ) := rfl
  have hSix : d M = 0 → 6 * n M ≤
      (finrank (RatFunc (RatFunc (ZMod 2))) (subP1 M (Jspace M)) : ℤ) :=
    fun hd0 => six_n_le_S hm hsM hfM hd0 hTwo' (frobWitness_of_moves hTwo' hb hm)
  obtain ⟨-, hn, hH, hSix'⟩ := rb_rest_arith' (m := (m : ℤ)) (r := (r : ℤ))
    (by exact_mod_cast hm15) (by omega) hx hg hd he hh hsZero hvDim hDIM1 hDIM2 hKpZ hgDef hSix
  exact ⟨alg, M, hbAB, hm, hsM, hfM,
    rb_rest_list' hm10 hm15 hg hd he hh hsZero hvDim hn hH hSix', hc⟩

end OmegaAB

/-- The open profile exclusion at `m = 11`, length 54, over `K`, for frames with binary left
**and right** factors: no `BinaryFrameAB` has a moving frame with profile `P`. -/
def NoProfile11AB (K : Type u) [Field K] (P : ℤ × ℤ × ℤ × ℤ × ℤ × ℤ × ℤ) : Prop :=
  ∀ (alg : BilinearAlgorithm (RatFunc K) 3 2 11 54)
    (M : BilinearAlgorithm (RatFunc (RatFunc K)) 3 2 11 54),
    BinaryFrameAB alg → Moves alg M → Scaled M → FiberProp M →
      (v M, g M, d M, e M, hStar M, n M, s M) ≠ P

/-- `NoProfile11` is the stronger statement. -/
theorem noProfile11AB_of_noProfile11 {K : Type u} [Field K] {P : ℤ × ℤ × ℤ × ℤ × ℤ × ℤ × ℤ}
    (h : NoProfile11 K P) : NoProfile11AB K P :=
  fun alg M hb hm hs hf => h alg M hb.binaryFrame hm hs hf

end YangBounds.Slope.Binary

namespace YangBounds.A10

open Finset Module

/-- `eleven_omega_rval` with `BinaryFrameAB`: every algorithm of length 54 for `⟨3,2,11⟩` over
`ZMod 2` has twelve rank-two terms with nonzero right values, or a frame with binary left and
right factors of profile `E₁₁`. -/
theorem eleven_omega_rval_AB (alg : BilinearAlgorithm (ZMod 2) 3 2 11 54) :
    (Fintype.card (OmegaT alg) = 12 ∧ ∀ t c, rval alg t c ≠ 0) ∨
      ∃ (alg' : BilinearAlgorithm (RatFunc (ZMod 2)) 3 2 11 54)
        (M : BilinearAlgorithm (RatFunc (RatFunc (ZMod 2))) 3 2 11 54),
        Slope.Binary.BinaryFrameAB alg' ∧ Slope.Moves alg' M ∧ K327.Scaled M ∧
          K327.FiberProp M ∧
          (Slope.v M, Slope.g M, Slope.d M, Slope.e M, Slope.hStar M, Slope.n M, Slope.s M) =
            Slope.Binary.profileE11 := by
  have hI := indepProducts_of_le alg Slope.Binary.binary_eleven_rank_ge_54
  obtain ⟨alg', M, hb, hm, hs, hf, hP, hc⟩ :=
    Slope.Binary.binary_rest_profile_omega_AB (by norm_num) (by norm_num) (by norm_num) alg hI
  simp only [Slope.Binary.restProfiles, List.mem_cons, List.not_mem_nil, or_false] at hP
  rcases hP with hP | hP
  · left
    simp only [Prod.mk.injEq] at hP
    obtain ⟨-, hg, hd, -⟩ := hP
    have hlow := six_mul_le alg hI
    rw [hg, hd] at hc
    have hle : Fintype.card (OmegaT alg) + 54 ≤ 6 * 11 := by omega
    exact ⟨by omega, rightVal_ne_zero_of_card_le alg hI hle⟩
  · right
    exact ⟨alg', M, hb, hm, hs, hf, hP⟩

/-- **Reduction of `55 ≤ R_{F₂}(⟨3,2,11⟩)` to `E₁₁` for frames with binary right factors**:
`eleven_rank_of_noE11` with `NoProfile11AB` in place of `NoProfile11`. -/
theorem eleven_rank_of_noE11AB
    (hE : Slope.Binary.NoProfile11AB (ZMod 2) Slope.Binary.profileE11) :
    55 ≤ tensorRank (ZMod 2) 3 2 11 := by
  have h54 := Slope.Binary.binary_eleven_rank_ge_54
  by_contra h
  have heq : tensorRank (ZMod 2) 3 2 11 = 54 := by omega
  obtain ⟨alg⟩ := tensorRank_attained (K := ZMod 2) (n := 3) (l := 2) (m := 11)
  rw [heq] at alg
  rcases eleven_omega_rval_AB alg with ⟨h1, -⟩ | ⟨alg', M, hb, hm, hs, hf, hP⟩
  · exact eleven_not_A11 alg h1
  · exact hE alg' M hb hm hs hf hP

end YangBounds.A10

/-! ## Part B: left and right paths of a `BinaryFrameAB`

For a term `t` and an inner vector `(s, t)` the left path is `s·aᵗ + t·bᵗ` (the columns of the
coefficient matrix of `α_t`) and the right path is `s·qᵗ + t·pᵗ` (rows one and zero of `β_t`,
swapped). In a frame `α_t(X) = ν_t·Σ c_t(a,b)(S X T)_{ab}`, `β_t(Y) = Σ e_t(b,j)(T⁻¹ Y)_{bj}`,
in the moving frame (`Moves`, inner vector `(1, z)`):

* `shearedA alg i t = ν_t · Σ_a S_{ai} · ℓ(c_t(a,0), c_t(a,1))` (`sheared_path`),
* `qVec M j t = (det T)⁻¹ · ℓ(e_t(1,j), e_t(0,j))` (`q_path`, characteristic two),

where `ℓ(c₀, c₁) = c₀ s' + c₁ t'` with `s' = T₀₀ + z T₁₀`, `t' = T₀₁ + z T₁₁` is the binary form
with label `lab c₀ c₁` (`lfK_lab`). So both paths are binary linear forms in the same inner
variables `s'`, `t'`; the right path has the two inner variables swapped and the common factor
`(det T)⁻¹`. -/

namespace YangBounds.E11Anschluss

open Module S4BedingterAusschluss K327
open E11EndtestZwei (lfK lf lin c0 c1)

section Path

variable {k : Type*} [Field k]

local notation "ι" => algebraMap k (RatFunc k)

theorem bin_cases {c : k} (h : c * c = c) : c = 0 ∨ c = 1 := by
  have e : c * (c - 1) = 0 := by rw [mul_sub, h, mul_one, sub_self]
  rcases mul_eq_zero.mp e with h0 | h1
  · exact Or.inl h0
  · exact Or.inr (sub_eq_zero.mp h1)

open Classical in
/-- The label of a binary pair `(c₀, c₁)`: bit 0 for `c₀ ≠ 0`, bit 1 for `c₁ ≠ 0`. -/
def lab (c₀ c₁ : k) : ℕ := (if c₀ = 0 then 0 else 1) + 2 * (if c₁ = 0 then 0 else 1)

theorem lab_lt (c₀ c₁ : k) : lab c₀ c₁ < 4 := by
  unfold lab; split_ifs <;> norm_num

theorem lfK_apply (s₀ s₁ t₀ t₁ : k) (l : ℕ) :
    lfK s₀ s₁ t₀ t₁ l = ι (c0 s₀ t₀ l) + ι (c1 s₁ t₁ l) * RatFunc.X := by
  simp [lfK, lf, lin, RatFunc.algebraMap_C, RatFunc.algebraMap_eq_C]

/-- `c₀ s' + c₁ t'` is the binary form with label `lab c₀ c₁`. -/
theorem lfK_lab (s₀ s₁ t₀ t₁ : k) {c₀ c₁ : k} (h0 : c₀ * c₀ = c₀) (h1 : c₁ * c₁ = c₁) :
    ι c₀ * (ι s₀ + RatFunc.X * ι s₁) + ι c₁ * (ι t₀ + RatFunc.X * ι t₁) =
      lfK s₀ s₁ t₀ t₁ (lab c₀ c₁) := by
  rw [lfK_apply]
  rcases bin_cases h0 with rfl | rfl <;> rcases bin_cases h1 with rfl | rfl <;>
    simp [lab, c0, c1] <;> ring

variable {m r : ℕ} {alg : BilinearAlgorithm k 3 2 m r}
  {M : BilinearAlgorithm (RatFunc k) 3 2 m r}
  {c : Fin r → Fin 3 → Fin 2 → k} {S : Matrix (Fin 3) (Fin 3) k}
  {T : Matrix (Fin 2) (Fin 2) k} {ν : Fin r → k} {e : Fin r → Fin 2 → Fin m → k}

theorem alpha_unit
    (hα : ∀ (t : Fin r) (X : Matrix (Fin 3) (Fin 2) k),
      alg.alpha t X = ν t * ∑ a, ∑ b, c t a b * (S * X * T) a b)
    (t : Fin r) (i : Fin 3) (j : Fin 2) :
    alg.alpha t (unitMatrix i j) = ν t * ∑ a, ∑ b, c t a b * (S a i * T j b) := by
  rw [hα]
  simp only [Slope.Binary.mul_unit_mul]

/-- **The left path** of a frame term in the moving frame. -/
theorem sheared_path
    (hα : ∀ (t : Fin r) (X : Matrix (Fin 3) (Fin 2) k),
      alg.alpha t X = ν t * ∑ a, ∑ b, c t a b * (S * X * T) a b)
    (hc : ∀ t a b, c t a b * c t a b = c t a b) (i : Fin 3) (t : Fin r) :
    Slope.shearedA alg i t =
      ι (ν t) * ∑ a, ι (S a i) * lfK (T 0 0) (T 1 0) (T 0 1) (T 1 1) (lab (c t a 0) (c t a 1)) := by
  simp only [← lfK_lab _ _ _ _ (hc t _ 0) (hc t _ 1)]
  simp only [Slope.shearedA, Slope.Acoeff, Slope.Bcoeff, aVec, bVec, alpha_unit hα, Slope.z,
    Fin.sum_univ_two, Fin.sum_univ_three, map_add, map_mul]
  ring

theorem beta_unit
    (hβ : ∀ (t : Fin r) (Y : Matrix (Fin 2) (Fin m) k),
      alg.beta t Y = ∑ b, ∑ j, e t b j * (T⁻¹ * Y) b j)
    (t : Fin r) (b₀ : Fin 2) (j₀ : Fin m) :
    alg.beta t (unitMatrix b₀ j₀) = ∑ b, e t b j₀ * T⁻¹ b b₀ := by
  rw [hβ]
  refine Finset.sum_congr rfl fun b _ => ?_
  rw [Finset.sum_eq_single j₀]
  · simp [Matrix.mul_apply, unitMatrix]
  · intro j _ hj
    simp [Matrix.mul_apply, unitMatrix, hj]
  · simp

/-- **The right path** of a frame term in the moving frame: `q_M = q − z p` is the binary form
`e_t(1,j) s' + e_t(0,j) t'`, times `(det T)⁻¹`. -/
theorem q_path (h2 : (2 : k) = 0) (hT : T.det ≠ 0)
    (hβ : ∀ (t : Fin r) (Y : Matrix (Fin 2) (Fin m) k),
      alg.beta t Y = ∑ b, ∑ j, e t b j * (T⁻¹ * Y) b j)
    (he : ∀ t b j, e t b j * e t b j = e t b j) (hm : Slope.Moves alg M) (j : Fin m) (t : Fin r) :
    qVec M j t = (ι T.det)⁻¹ *
      lfK (T 0 0) (T 1 0) (T 0 1) (T 1 1) (lab (e t 1 j) (e t 0 j)) := by
  rw [← lfK_lab _ _ _ _ (he t 1 j) (he t 0 j), hm.q_eq]
  simp only [Slope.qCoeff, Slope.pCoeff, qVec, pVec, beta_unit hβ, Fin.sum_univ_two,
    Matrix.inv_def, Matrix.adjugate_fin_two, Matrix.smul_apply, smul_eq_mul, Slope.z,
    Ring.inverse_eq_inv']
  have h2' : (2 : RatFunc k) = 0 := by rw [← map_ofNat ι 2, h2, map_zero]
  have hD : ι T.det ≠ 0 := (map_ne_zero ι).2 hT
  simp only [Matrix.of_apply, Matrix.cons_val', Matrix.cons_val_zero, Matrix.cons_val_one,
    Matrix.empty_val', Matrix.cons_val_fin_one, map_add, map_mul, map_neg,
    map_inv₀]
  field_simp
  linear_combination (-(ι (e t 0 j) * ι (T 0 1) + RatFunc.X * ι (e t 0 j) * ι (T 1 1))) * h2'

/-- `q_path` with the form written out. -/
theorem q_path' (h2 : (2 : k) = 0) (hT : T.det ≠ 0)
    (hβ : ∀ (t : Fin r) (Y : Matrix (Fin 2) (Fin m) k),
      alg.beta t Y = ∑ b, ∑ j, e t b j * (T⁻¹ * Y) b j)
    (he : ∀ t b j, e t b j * e t b j = e t b j) (hm : Slope.Moves alg M) (j : Fin m) (t : Fin r) :
    qVec M j t = (ι T.det)⁻¹ * (ι (e t 1 j) * (ι (T 0 0) + RatFunc.X * ι (T 1 0)) +
      ι (e t 0 j) * (ι (T 0 1) + RatFunc.X * ι (T 1 1))) := by
  rw [q_path h2 hT hβ he hm, ← lfK_lab _ _ _ _ (he t 1 j) (he t 0 j)]

/-- A right functional `Λ` applied to the right path: `Σ_j Λ_j q_M(j)` at `t`. -/
theorem sum_q_path (h2 : (2 : k) = 0) (hT : T.det ≠ 0)
    (hβ : ∀ (t : Fin r) (Y : Matrix (Fin 2) (Fin m) k),
      alg.beta t Y = ∑ b, ∑ j, e t b j * (T⁻¹ * Y) b j)
    (he : ∀ t b j, e t b j * e t b j = e t b j) (hm : Slope.Moves alg M) (Λ : Fin m → k)
    (t : Fin r) :
    ∑ j, ι (Λ j) * qVec M j t = (ι T.det)⁻¹ *
      (ι (∑ j, Λ j * e t 1 j) * (ι (T 0 0) + RatFunc.X * ι (T 1 0)) +
        ι (∑ j, Λ j * e t 0 j) * (ι (T 0 1) + RatFunc.X * ι (T 1 1))) := by
  simp only [q_path' h2 hT hβ he hm, map_sum, map_mul, Finset.sum_mul, Finset.mul_sum,
    ← Finset.sum_add_distrib]
  refine Finset.sum_congr rfl fun j _ => ?_
  ring

/-- In characteristic two a sum of binary elements is binary. -/
theorem sum_bin (h2 : (2 : k) = 0) {n : ℕ} (x : Fin n → k) (hx : ∀ j, x j * x j = x j) :
    (∑ j, x j) * (∑ j, x j) = ∑ j, x j := by
  have key : ∀ s : Finset (Fin n), (∑ j ∈ s, x j) * (∑ j ∈ s, x j) = ∑ j ∈ s, x j := by
    intro s
    induction s using Finset.induction_on with
    | empty => simp
    | insert a s ha ih =>
      rw [Finset.sum_insert ha]
      have e2 : (2 : k) * (x a * ∑ j ∈ s, x j) = 0 := by rw [h2, zero_mul]
      linear_combination hx a + ih + e2
  exact key Finset.univ

/-- `s'`, `t'` are independent over `k`. -/
theorem st_indep (hT : T.det ≠ 0) {a b : k}
    (h : ι a * (ι (T 0 0) + RatFunc.X * ι (T 1 0)) +
      ι b * (ι (T 0 1) + RatFunc.X * ι (T 1 1)) = 0) : a = 0 ∧ b = 0 := by
  have h' : algebraMap (Polynomial k) (RatFunc k)
      (lin (a * T 0 0 + b * T 0 1) (a * T 1 0 + b * T 1 1)) = 0 := by
    rw [← h]
    simp only [lin, map_add, map_mul, RatFunc.algebraMap_C, RatFunc.algebraMap_X,
      RatFunc.algebraMap_eq_C]
    ring
  rw [map_eq_zero_iff _ (RatFunc.algebraMap_injective k), E11EndtestZwei.lin_eq_zero] at h'
  obtain ⟨hu, hv⟩ := h'
  rw [Matrix.det_fin_two] at hT
  have ha : a * (T 0 0 * T 1 1 - T 0 1 * T 1 0) = 0 := by
    linear_combination T 1 1 * hu - T 0 1 * hv
  have hb : b * (T 0 0 * T 1 1 - T 0 1 * T 1 0) = 0 := by
    linear_combination T 0 0 * hv - T 1 0 * hu
  exact ⟨(mul_eq_zero.1 ha).resolve_right hT, (mul_eq_zero.1 hb).resolve_right hT⟩

/-- **The label of a binary right functional**: for binary `Λ`, `Σ_j Λ_j q_M(j)` at `t` is the
binary form with label `lab (Σ_j Λ_j e_t(1,j)) (Σ_j Λ_j e_t(0,j))`, times `(det T)⁻¹`. This is
Dot's `J` (`chatgpt-e11-endtests-kurz.md`, §2.1) for the carrier `j = Λ`. -/
theorem carrier_label (h2 : (2 : k) = 0) (hT : T.det ≠ 0)
    (hβ : ∀ (t : Fin r) (Y : Matrix (Fin 2) (Fin m) k),
      alg.beta t Y = ∑ b, ∑ j, e t b j * (T⁻¹ * Y) b j)
    (he : ∀ t b j, e t b j * e t b j = e t b j) (hm : Slope.Moves alg M) {Λ : Fin m → k}
    (hΛ : ∀ j, Λ j * Λ j = Λ j) (t : Fin r) :
    ∑ j, ι (Λ j) * qVec M j t = (ι T.det)⁻¹ * lfK (T 0 0) (T 1 0) (T 0 1) (T 1 1)
      (lab (∑ j, Λ j * e t 1 j) (∑ j, Λ j * e t 0 j)) := by
  have hb : ∀ b j, Λ j * e t b j * (Λ j * e t b j) = Λ j * e t b j := by
    intro b j
    calc Λ j * e t b j * (Λ j * e t b j) = (Λ j * Λ j) * (e t b j * e t b j) := by ring
      _ = _ := by rw [hΛ, he]
  rw [sum_q_path h2 hT hβ he hm, lfK_lab _ _ _ _ (sum_bin h2 _ (hb 1)) (sum_bin h2 _ (hb 0))]

/-- **The labels of the left path**: the numerator `w_a = Σ_b c_t(a,b)·g_b` of the frame
coordinate `ã_a = w_a / ℓ` (`E11Rahmen.aT`) is the binary form with label
`lab (c_t(a,0)) (c_t(a,1))`. These are Dot's `x, y, z'` in the outer basis of the frame. -/
theorem wv_label (hc : ∀ t a b, c t a b * c t a b = c t a b) (a : Fin 3) (t : Fin r) :
    E11Rahmen.wv c T a t = lfK (T 0 0) (T 1 0) (T 0 1) (T 1 1) (lab (c t a 0) (c t a 1)) := by
  rw [← lfK_lab _ _ _ _ (hc t a 0) (hc t a 1)]
  simp only [E11Rahmen.wv, Slope.Binary.gRow, Fin.sum_univ_two, Slope.z]

end Path

/-! ## Part C: the carrier `j` is binary (Astra §5.1, first paragraph)

Astra §5.1: "Da die W_P fest und binär sind, wähle j binär". With binary right factors the
vanishing of `Σ_j Λ_j q_M(j)` at a place `t` means two binary linear equations on `Λ`
(`sum_q_path`, `st_indep`). A system with binary coefficients that has a nonzero solution over
`k` has a nonzero solution over `F₂` (`E11Festigkeit.exists_ne_zero_of_map`). -/

section Carrier

universe u

open scoped Matrix

variable {k : Type u} [Field k] {alg : BilinearAlgorithm k 3 2 11 54}
  {M : BilinearAlgorithm (RatFunc k) 3 2 11 54}
  {c : Fin 54 → Fin 3 → Fin 2 → k} {S : Matrix (Fin 3) (Fin 3) k}
  {T : Matrix (Fin 2) (Fin 2) k} {ν : Fin 54 → k} {e : Fin 54 → Fin 2 → Fin 11 → k}

local notation "F" => RatFunc k
local notation "ι" => algebraMap k (RatFunc k)
local notation "HP₁ᴱ" => MovingFrame.mulP1 (aVec M) (MovingFrame.Hsp (aVec M) (Jspace M))

/-- The binary right equations of a carrier: for `t ∈ X` and `b`, `Σ_j E_t(b,j) x_j = 0`. -/
def carrierSys {K : Type*} [Field K] (X : Finset (Fin 54)) (E : Fin 54 → Fin 2 → Fin 11 → K) :
    Matrix (Fin 54 × Fin 2) (Fin 11) K :=
  Matrix.of fun tb j => if tb.1 ∈ X then E tb.1 tb.2 j else 0

theorem carrierSys_map {K L : Type*} [Field K] [Field L] (φ : K →+* L) (X : Finset (Fin 54))
    (E : Fin 54 → Fin 2 → Fin 11 → K) :
    (carrierSys X E).map φ = carrierSys X (fun t b j => φ (E t b j)) := by
  ext tb j
  simp only [carrierSys, Matrix.map_apply, Matrix.of_apply]
  split_ifs <;> simp

theorem carrierSys_mulVec {K : Type*} [Field K] (X : Finset (Fin 54))
    (E : Fin 54 → Fin 2 → Fin 11 → K) (x : Fin 11 → K) (t : Fin 54) (b : Fin 2) (ht : t ∈ X) :
    (carrierSys X E *ᵥ x) (t, b) = ∑ j, x j * E t b j := by
  simp only [carrierSys, Matrix.mulVec, dotProduct, Matrix.of_apply, ht, ite_true]
  exact Finset.sum_congr rfl fun j _ => mul_comm _ _

/-- **A binary carrier** (Astra §5.1, first paragraph): in a frame with binary right factors
there is a nonzero form `j = Σ_j Λ_j q_j ∈ J` with binary `Λ` that is carried on `Y` only at
one point class `Y_p`. -/
theorem exists_binary_carrier (h2 : (2 : k) = 0) (hF : E11Rahmen.IsFrame alg c S T ν)
    (hβ : ∀ (t : Fin 54) (Y : Matrix (Fin 2) (Fin 11) k),
      alg.beta t Y = ∑ b, ∑ j, e t b j * (T⁻¹ * Y) b j)
    (he : ∀ t b j, e t b j * e t b j = e t b j)
    (hm : Slope.Moves alg M) (hs : Scaled M)
    (hP : (Slope.v M, Slope.g M, Slope.d M, Slope.e M, Slope.hStar M, Slope.n M, Slope.s M) =
      Slope.Binary.profileE11) (hk : finrank F HP₁ᴱ = 11) (hu : Slope.Brent.uDim M = 2) :
    ∃ p : Fin 7, ∃ Λ : Fin 11 → k, (∀ j, Λ j * Λ j = Λ j) ∧
      (∑ j, ι (Λ j) • qVec M j) ≠ 0 ∧
      E11Festigkeit.CarriedAt M S p (∑ j, ι (Λ j) • qVec M j) := by
  classical
  have hT : T.det ≠ 0 := hF.2.2.1
  obtain ⟨p, Λ, hne, hcar⟩ := E11Festigkeit.exists_fixed_carrier h2 hF hm hs hP hk hu
  set X : Finset (Fin 54) := (Yset M).filter fun t => t ∉ E11Festigkeit.Ys M S p with hX
  set eb : Fin 54 → Fin 2 → Fin 11 → ZMod 2 := fun t b j => if e t b j = 0 then 0 else 1
    with heb_def
  have heb : ∀ t b j, E11RangEins.phi h2 (eb t b j) = e t b j := by
    intro t b j
    rcases bin_cases (he t b j) with h | h <;> simp [heb_def, h]
  have hcompat : ∀ x : Fin 11 → ZMod 2,
      (carrierSys X e).mulVecLin (fun i => E11RangEins.phi h2 (x i)) =
        fun j => E11RangEins.phi h2 ((carrierSys X eb).mulVecLin x j) := by
    intro x
    have hE : (fun t b j => E11RangEins.phi h2 (eb t b j)) = e := by
      funext t b j; exact heb t b j
    funext tb
    simp only [Matrix.mulVecLin_apply]
    rw [RingHom.map_mulVec, carrierSys_map, hE]
    rfl
  -- the value of a functional at a place
  have hval : ∀ (L : Fin 11 → k) (t : Fin 54), (∑ j, ι (L j) • qVec M j) t = (ι T.det)⁻¹ *
      (ι (∑ j, L j * e t 1 j) * (ι (T 0 0) + RatFunc.X * ι (T 1 0)) +
        ι (∑ j, L j * e t 0 j) * (ι (T 0 1) + RatFunc.X * ι (T 1 1))) := by
    intro L t
    rw [Finset.sum_apply, ← sum_q_path h2 hT hβ he hm L t]
    rfl
  -- `Λ` solves the system over `k`
  have hΛ0 : Λ ≠ 0 := by
    intro h; apply hne; simp [h]
  have hsolve : (carrierSys X e).mulVecLin Λ = 0 := by
    funext tb
    obtain ⟨t, b⟩ := tb
    by_cases ht : t ∈ X
    · obtain ⟨htY, htp⟩ := Finset.mem_filter.1 ht
      have h0 := hcar t htY htp
      rw [hval Λ t] at h0
      have hD : (ι T.det)⁻¹ ≠ 0 := inv_ne_zero ((map_ne_zero ι).2 hT)
      have h1 := st_indep hT ((mul_eq_zero.1 h0).resolve_left hD)
      simp only [Matrix.mulVecLin_apply, Pi.zero_apply]
      rw [carrierSys_mulVec X e Λ t b ht]
      fin_cases b
      · exact h1.2
      · exact h1.1
    · simp [carrierSys, Matrix.mulVec, dotProduct, ht]
  obtain ⟨x, hx0, hx⟩ := E11Festigkeit.exists_ne_zero_of_map (E11RangEins.phi h2)
    (carrierSys X eb).mulVecLin (carrierSys X e).mulVecLin hcompat hΛ0 hsolve
  refine ⟨p, fun j => E11RangEins.phi h2 (x j), ?_, ?_, ?_⟩
  · intro j
    rw [← map_mul]
    congr 1
    exact (by decide : ∀ y : ZMod 2, y * y = y) (x j)
  · obtain ⟨-, -, -, -, -, -, dJ, -⟩ := E11Bridge.e11_data hm hs hP
    have hli : LinearIndependent F (qVec M) := by
      rw [linearIndependent_iff_card_eq_finrank_span, Set.finrank]
      change Fintype.card (Fin 11) = finrank F (Jspace M)
      rw [dJ]; simp
    intro h
    apply hx0
    funext j
    have h1 := Fintype.linearIndependent_iff.1 hli _ h j
    have h2' : E11RangEins.phi h2 (x j) = 0 := (map_eq_zero_iff ι (algebraMap k F).injective).1 h1
    exact (map_eq_zero_iff _ (E11RangEins.phi h2).injective).1 h2'
  · intro t htY htp
    have ht : t ∈ X := Finset.mem_filter.2 ⟨htY, htp⟩
    have hx' := congrArg (fun v => E11RangEins.phi h2 (v (t, 0))) hx
    have hx'' := congrArg (fun v => E11RangEins.phi h2 (v (t, 1))) hx
    simp only [Matrix.mulVecLin_apply, Pi.zero_apply, map_zero] at hx' hx''
    rw [carrierSys_mulVec X eb x t 0 ht, map_sum] at hx'
    rw [carrierSys_mulVec X eb x t 1 ht, map_sum] at hx''
    simp only [map_mul, heb] at hx' hx''
    rw [hval, hx', hx'']
    simp

end Carrier

end YangBounds.E11Anschluss
