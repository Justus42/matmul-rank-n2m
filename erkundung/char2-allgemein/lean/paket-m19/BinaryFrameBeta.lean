module

public import YangBounds.BinaryTightM19

@[expose] public section

/-! # The binary frame with binary right factors

Prose sources: `erkundung/char2-allgemein/opus-lean-m19.md`, §6, item 2;
`erkundung/char2-allgemein/opus-gegenlesung-m19-abschluss.md`, 1.5 (last item);
`erkundung/moonshots/3213-fanokern/chatgpt-3213-modulprofil-13-5-ausschluss.md`, §2,
first paragraph (the right path maps `R_t`).

`BinaryFrame` (`paket-lemma-f`) records only the binary structure of the left factors.
The binary descent also needs the right factors: in the frame built by `Fam.frame_gen`,
`β_t(Y) = Σ_{b,j} e_t(b,j)·(T⁻¹ Y)_{bj}` with binary `e` and the same `T` as on the left.

* `BinaryCoeffsBeta`: every `β_t(e_{bj})` satisfies `c² = c`; true over `F₂`
  (`binaryCoeffsBeta_zmod_two`), stable under base change and removal of zero forms.
* `BinaryFrameAB`: `BinaryFrame` together with binary right factors for the same `T`.
* `frame_gen_binaryAB`, `binary_moving_frame_AB`: the frame bridge with `BinaryFrameAB`.
* `tight_m19_AB`: `tight_m19` with `BinaryFrameAB` in place of `BinaryFrame`, for every
  algorithm over `ZMod 2` of length `≤ 93`.

The proofs of `frame_gen_binaryAB`, `binary_moving_frame_AB`, `frame_profile` and
`profile_m19_AB` repeat the proofs of `frame_gen_binary`, `binary_moving_frame`,
`binary_profile` and `profile_m19` with one more component; those files stay unchanged. -/

noncomputable section

namespace YangBounds.Slope.Binary

open S4BedingterAusschluss K327 Fam Module Matrix
open Brent

universe u

section Beta

variable {k : Type u} [Field k] {m r : ℕ}

theorem matrix_eq_sum_units_beta (Y : Matrix (Fin 2) (Fin m) k) :
    Y = ∑ b, ∑ j, Y b j • (unitMatrix b j : Matrix (Fin 2) (Fin m) k) := by
  ext i j
  simp [unitMatrix, Matrix.sum_apply, Finset.sum_ite_eq, ite_and]

/-- A linear form on `2 × m` matrices is determined by its values on the matrix units. -/
theorem form_expand_beta (f : Matrix (Fin 2) (Fin m) k →ₗ[k] k) (Y : Matrix (Fin 2) (Fin m) k) :
    f Y = ∑ b, ∑ j, Y b j * f (unitMatrix b j) := by
  conv_lhs => rw [matrix_eq_sum_units_beta Y]
  simp only [map_sum, map_smul, smul_eq_mul]

/-- Binary right coefficients: every `β_t(e_{bj})` satisfies `c² = c`. -/
def BinaryCoeffsBeta (A : BilinearAlgorithm k 3 2 m r) : Prop :=
  ∀ (t : Fin r) (b : Fin 2) (j : Fin m),
    A.beta t (unitMatrix b j) * A.beta t (unitMatrix b j) = A.beta t (unitMatrix b j)

theorem binaryCoeffsBeta_zmod_two (A : BilinearAlgorithm (ZMod 2) 3 2 m r) :
    BinaryCoeffsBeta A := by
  intro t b j
  exact (by decide : ∀ c : ZMod 2, c * c = c) _

theorem binaryCoeffsBeta_baseChange {L : Type u} [Field L] [Algebra k L]
    {A : BilinearAlgorithm k 3 2 m r} (h : BinaryCoeffsBeta A) :
    BinaryCoeffsBeta (A.baseChange L) := by
  intro t b j
  have hu : (unitMatrix b j : Matrix (Fin 2) (Fin m) L) =
      (unitMatrix b j : Matrix (Fin 2) (Fin m) k).map (algebraMap k L) := by
    ext i j'
    simp only [Matrix.map_apply, unitMatrix, Matrix.of_apply]
    split <;> simp
  rw [hu, A.baseChange_beta_map, ← map_mul, h]

theorem binaryCoeffsBeta_removeZeroAlpha {A : BilinearAlgorithm k 3 2 m r}
    (h : BinaryCoeffsBeta A) : BinaryCoeffsBeta (YangN3Teil2.removeZeroAlpha A) := by
  intro t b j
  exact h _ b j

/-- The binary frame with binary right factors: `α_t(X) = ν_t · Σ c_t(a,b)·(S X T)_{ab}` and
`β_t(Y) = Σ e_t(b,j)·(T⁻¹ Y)_{bj}` with binary `c`, `e`, `det S ≠ 0`, `det T ≠ 0`. -/
def BinaryFrameAB (alg : BilinearAlgorithm k 3 2 m r) : Prop :=
  ∃ (c : Fin r → Fin 3 → Fin 2 → k) (S : Matrix (Fin 3) (Fin 3) k)
    (T : Matrix (Fin 2) (Fin 2) k) (ν : Fin r → k) (e : Fin r → Fin 2 → Fin m → k),
    (∀ t a b, c t a b * c t a b = c t a b) ∧ S.det ≠ 0 ∧ T.det ≠ 0 ∧
      (∀ (t : Fin r) (X : Matrix (Fin 3) (Fin 2) k),
        alg.alpha t X = ν t * ∑ a, ∑ b, c t a b * (S * X * T) a b) ∧
      (∀ t b j, e t b j * e t b j = e t b j) ∧
      ∀ (t : Fin r) (Y : Matrix (Fin 2) (Fin m) k),
        alg.beta t Y = ∑ b, ∑ j, e t b j * (T⁻¹ * Y) b j

theorem BinaryFrameAB.binaryFrame {alg : BilinearAlgorithm k 3 2 m r} (h : BinaryFrameAB alg) :
    BinaryFrame alg := by
  obtain ⟨c, S, T, ν, -, hc, hS, hT, hα, -, -⟩ := h
  exact ⟨c, S, T, ν, hc, hS, hT, hα⟩

/-- The frame built by `Fam.frame_gen` from an algorithm with binary left and right
coefficients is a `BinaryFrameAB`. -/
theorem binaryFrameAB_scaleAlg_changeBasis {A : BilinearAlgorithm k 3 2 m r}
    (h : BinaryCoeffs A) (hβ : BinaryCoeffsBeta A)
    (S : Matrix (Fin 3) (Fin 3) k) (T : Matrix (Fin 2) (Fin 2) k) (hS : IsUnit S.det)
    (hT : IsUnit T.det) (h1 : YangN3Teil3.SN1 (YangN3Teil2.changeBasis A S T hS hT)) :
    BinaryFrameAB (scaleAlg (YangN3Teil2.changeBasis A S T hS hT) h1) := by
  refine ⟨fun t a b => A.alpha t (unitMatrix a b), S, T,
    fun t => ((YangN3Teil2.changeBasis A S T hS hT).alpha t (unitMatrix 0 0))⁻¹,
    fun t b j => A.beta t (unitMatrix b j),
    fun t a b => h t a b, hS.ne_zero, hT.ne_zero, ?_, fun t b j => hβ t b j, ?_⟩
  · intro t X
    change ((YangN3Teil2.changeBasis A S T hS hT).alpha t (unitMatrix 0 0))⁻¹ *
        A.alpha t (S * X * T) = _
    rw [form_expand (A.alpha t) (S * X * T)]
    congr 1
    exact Finset.sum_congr rfl fun a _ => Finset.sum_congr rfl fun b _ => mul_comm _ _
  · intro t Y
    change A.beta t (T⁻¹ * Y) = _
    rw [form_expand_beta (A.beta t) (T⁻¹ * Y)]
    exact Finset.sum_congr rfl fun b _ => Finset.sum_congr rfl fun j _ => mul_comm _ _

end Beta

section FrameGen

variable {K : Type u} [Field K]

/-- `frame_gen_binary` with binary right coefficients: the frame is a `BinaryFrameAB`. -/
theorem frame_gen_binaryAB [Infinite K] {m r : ℕ} (alg : BilinearAlgorithm K 3 2 m r)
    (h0 : ∀ t, alg.alpha t ≠ 0) (hbin : BinaryCoeffs alg) (hbinβ : BinaryCoeffsBeta alg) :
    ∃ alg' : BilinearAlgorithm K 3 2 m r,
      Scaled alg' ∧ YangN3Teil3.SN2 alg' ∧ FiberProp alg' ∧ BinaryFrameAB alg' := by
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
  refine ⟨_, hsc, hsn2 h2, ?_, binaryFrameAB_scaleAlg_changeBasis hbin hbinβ _ _ hS hT h1⟩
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

/-- `binary_moving_frame` with `BinaryFrameAB`. -/
theorem binary_moving_frame_AB (hTwo : (2 : K) = 0) {m r : ℕ}
    (alg0 : BilinearAlgorithm K 3 2 m r) (hbin : BinaryCoeffs alg0)
    (hbinβ : BinaryCoeffsBeta alg0) :
    ∃ r' ≤ r, ∃ (alg : BilinearAlgorithm (RatFunc K) 3 2 m r')
      (M : BilinearAlgorithm (RatFunc (RatFunc K)) 3 2 m r'),
      Scaled alg ∧ FiberProp alg ∧ BinaryFrameAB alg ∧ Moves alg M ∧ Scaled M ∧ FiberProp M ∧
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
  have hbinβT : BinaryCoeffsBeta trimmed :=
    binaryCoeffsBeta_removeZeroAlpha (binaryCoeffsBeta_baseChange hbinβ)
  obtain ⟨alg, hs, -, hf, hb⟩ := frame_gen_binaryAB trimmed htrimmed hbinT hbinβT
  obtain ⟨M, hsM, hm⟩ := exists_moving_frame alg hs
  have hfM := moving_fiberProp hs hf hsM hm
  have hTwo' : (2 : RatFunc (RatFunc K)) = 0 := two_eq_zero_ratFunc (two_eq_zero_ratFunc hTwo)
  exact ⟨r', hUpper, alg, M, hs, hf, hb, hm, hsM, hfM,
    binary_DH_eq_bot hTwo' hb.binaryFrame hm hsM, binary_V0_eq_bot hTwo' hb.binaryFrame hm hsM⟩

end FrameGen

section Profile

variable {K : Type u} [Field K]

/-- The profile arithmetic of `binary_profile` (a copy; the original is private). -/
private theorem profile_arith' {m r x v g d e hStar n s ρH nu q kp dimS : ℤ}
    (hx : x = 5 * r - 24 * m) (hv : v = n - s) (hs0 : s = 0)
    (h1 : x = v + g + 2 * d + 2 * e + hStar)
    (h2 : 5 * s = 3 * m - 8 * x + 10 * g + 15 * d + 15 * e + 5 * hStar)
    (hK : 3 * n ≤ m + ρH) (hρ : 0 ≤ ρH) (hU : ρH + nu ≤ d + q) (hnu : 0 ≤ nu)
    (hq : q ≤ g + d) (hKp : g = 0 → 0 < ρH → ρH < d + q)
    (hg : 0 ≤ g) (_hd : 0 ≤ d) (he : 0 ≤ e)
    (hKpr : kp + 3 * m = r) (hgDef : g = kp - dimS) (hSix : d = 0 → 6 * n ≤ dimS) :
    n = 3 * (5 * m - r) + g + d + e ∧ m - 8 * (5 * m - r) = 2 * g + 3 * d + 3 * e + hStar ∧
      (0 < d → 9 * (5 * m - r) + 2 ≤ m) ∧ (d = 0 → 19 * (5 * m - r) + 7 * g + 6 * e ≤ 2 * m) := by
  subst hs0
  refine ⟨by omega, by omega, ?_, ?_⟩
  · intro hdpos
    by_cases hg0 : g = 0
    · by_cases hρ0 : ρH = 0
      · omega
      · have := hKp hg0 (by omega)
        omega
    · omega
  · intro hd0
    have := hSix hd0
    omega

/-- `binary_profile` with `BinaryFrameAB`. -/
theorem binary_profile_AB (hTwo : (2 : K) = 0) {m r : ℕ}
    (alg0 : BilinearAlgorithm K 3 2 m r) (hbin : BinaryCoeffs alg0)
    (hbinβ : BinaryCoeffsBeta alg0) :
    ∃ r' ≤ r, ∃ (alg : BilinearAlgorithm (RatFunc K) 3 2 m r')
      (M : BilinearAlgorithm (RatFunc (RatFunc K)) 3 2 m r'),
      BinaryFrameAB alg ∧ Moves alg M ∧ Scaled M ∧ FiberProp M ∧ V0 M = ⊥ ∧
      n M = 3 * (5 * (m : ℤ) - r') + g M + d M + e M ∧
      (m : ℤ) - 8 * (5 * (m : ℤ) - r') = 2 * g M + 3 * d M + 3 * e M + hStar M ∧
      0 ≤ g M ∧ 0 ≤ d M ∧ 0 ≤ e M ∧ 0 ≤ hStar M ∧
      (0 < d M → 9 * (5 * (m : ℤ) - r') + 2 ≤ m) ∧
      (d M = 0 → 19 * (5 * (m : ℤ) - r') + 7 * g M + 6 * e M ≤ 2 * m) := by
  classical
  obtain ⟨r', hr', alg, M, hs, hf, hbAB, hm, hsM, hfM, hDH, hV0⟩ :=
    binary_moving_frame_AB hTwo alg0 hbin hbinβ
  have hb := hbAB.binaryFrame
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
  obtain ⟨h1, h2, h3, h4⟩ := profile_arith' hx hvDim hs0 hDIM1 hDIM2 hK (Int.natCast_nonneg _)
    (hU 0) hnu hq (fun hg0 hp => hKp hg0 (by exact_mod_cast hp)) hg hd he hKpZ hgDef hSix
  exact ⟨r', hr', alg, M, hbAB, hm, hsM, hfM, hV0, h1, h2, hg, hd, he, hh, h3, h4⟩

/-- `profile_m19` with `BinaryFrameAB`. -/
theorem profile_m19_AB (hTwo : (2 : K) = 0) {r : ℕ} (hr : r ≤ 93)
    (alg0 : BilinearAlgorithm K 3 2 19 r) (hbin : BinaryCoeffs alg0)
    (hbinβ : BinaryCoeffsBeta alg0) :
    ∃ (alg : BilinearAlgorithm (RatFunc K) 3 2 19 93)
      (M : BilinearAlgorithm (RatFunc (RatFunc K)) 3 2 19 93),
      BinaryFrameAB alg ∧ Moves alg M ∧ Scaled M ∧ FiberProp M ∧ V0 M = ⊥ ∧
      g M = 0 ∧ d M = 0 ∧ e M = 0 ∧ hStar M = 3 ∧ n M = 6 ∧
      finrank (RatFunc (RatFunc K)) (subP1 M (Jspace M)) = 36 := by
  classical
  obtain ⟨r', hr', alg, M, hb, hm, hsM, hfM, hV0, h1, h2, hg, hd, he, hh, h3, h4⟩ :=
    binary_profile_AB hTwo alg0 hbin hbinβ
  have hr'Z : (r' : ℤ) ≤ 93 := by exact_mod_cast hr'.trans hr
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

/-- **`tight_m19` with binary right factors**, for every algorithm over `ZMod 2` of length
`≤ 93`. -/
theorem tight_m19_AB {r : ℕ} (hr : r ≤ 93) (alg0 : BilinearAlgorithm (ZMod 2) 3 2 19 r) :
    ∃ (alg : BilinearAlgorithm (RatFunc (ZMod 2)) 3 2 19 93)
      (M : BilinearAlgorithm (RatFunc (RatFunc (ZMod 2))) 3 2 19 93),
      BinaryFrameAB alg ∧ Moves alg M ∧ Scaled M ∧ FiberProp M ∧ V0 M = ⊥ ∧
      g M = 0 ∧ d M = 0 ∧ e M = 0 ∧ hStar M = 3 ∧ n M = 6 ∧
      finrank (RatFunc (RatFunc (ZMod 2))) (subP1 M (Jspace M)) = 36 ∧
      HP2 M = subP1 M (Jspace M) ∧ Function.Injective (quadraticEval M (S8.f0N M).subtype) ∧
      Function.Injective (linEval (M := M)) ∧
      finrank (RatFunc (RatFunc (ZMod 2))) (subP1 M (S8.f0N M)) = 18 ∧
      subP1 M (S8.f0N M) ≤ Jspace M ∧ finrank (RatFunc (RatFunc (ZMod 2))) (Jspace M) = 19 ∧
      (Om M).card = 21 ∧ finrank (RatFunc (RatFunc (ZMod 2))) (J30 M) = 21 ∧
      (Yset M).card = 72 ∧
      (J30 M).map (Theta M) = KOn (Om M) ∧ Disjoint (subP1 M (Jspace M)) (KOn (Om M)) ∧
      Kpp M = subP1 M (Jspace M) ⊔ KOn (Om M) := by
  have hTwo : (2 : ZMod 2) = 0 := by decide
  obtain ⟨alg, M, hbAB, hm, hs, hf, hV0, hg, hd, he, hh, hn, hS⟩ :=
    profile_m19_AB hTwo hr alg0 (binaryCoeffs_zmod_two alg0) (binaryCoeffsBeta_zmod_two alg0)
  have hTwo' : (2 : RatFunc (RatFunc (ZMod 2))) = 0 :=
    two_eq_zero_ratFunc (two_eq_zero_ratFunc hTwo)
  have hw := frobWitness_of_moves hTwo' hbAB.binaryFrame hm
  have hS' : (finrank (RatFunc (RatFunc (ZMod 2))) (subP1 M (Jspace M)) : ℤ) = 6 * n M := by
    rw [hS, hn]; norm_num
  obtain ⟨hHP2, hquad⟩ := tight_quadratic hm hs hf hd hTwo' hw hS'
  obtain ⟨hlin, hHP1, hHP1J, -⟩ := tight_linear hm hs hf hd hTwo' hw hS'
  obtain ⟨hcard, h3m, hTheta, hdisj, hKpp⟩ := tight_omega hm hs hg hd
  have hYO := card_Y_add_card_Om hs
  have hJ : finrank (RatFunc (RatFunc (ZMod 2))) (Jspace M) = 19 := S8.finrank_Jspace M
  refine ⟨alg, M, hbAB, hm, hs, hf, hV0, hg, hd, he, hh, hn, hS, hHP2, hquad, hlin, ?_, hHP1J,
    hJ, ?_, ?_, ?_, hTheta, hdisj, hKpp⟩
  · rw [hn] at hHP1; omega
  · omega
  · omega
  · omega

end Profile

#print axioms binaryFrameAB_scaleAlg_changeBasis
#print axioms frame_gen_binaryAB
#print axioms binary_moving_frame_AB
#print axioms binary_profile_AB
#print axioms profile_m19_AB
#print axioms tight_m19_AB

end YangBounds.Slope.Binary
