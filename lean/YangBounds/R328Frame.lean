module

public import YangBounds.R328Defs
public import YangBounds.FamFrame
public import YangBounds.K327APoints

@[expose] public section

/-!
# L-09, L-36, L-10: the frame with separated values of `b_0` (5R)

Task S12-10 (stage 12, round 3): skeleton, statements L-09, L-36 and L-10 of
`lean/prosa/s12_328_bauplan.md` (Section 6.2, steps (5R.1) to (5R.4); Section 11.2).

* L-09 (`pair_b0`, (5R.1) and (5R.3)): for two forms of rank 2 that are not proportional, the
  numerator of `b_0(t) − b_0(t′)` after the change of basis is a polynomial function in the 13
  entries of `(S, T)` that does not vanish everywhere.
* L-36 (`b0_change`, (5R.2), corrected wording, see the addendum to Section 6.2 of the plan):
  after the change of basis `A ↦ S·A·T` and scaling to (SC), `b_0(t)` is
  `(sᵀ M_t τ_1ᵀ) / (sᵀ M_t τ_0ᵀ)`. The denominator is the value of the changed form at `e_{00}`.
  It is **not** non-zero for every invertible `S`, `T`; the statement therefore assumes (SN1)
  for the changed algorithm (all these denominators non-zero), which is exactly the hypothesis
  under which the scaled algorithm `scaleAlg` exists, and which the choice of `(S, T)` in
  (5R.4) provides (via `K327.lemmaA_with_factor`).
* L-10 (`frame_b0`, (5R)): over an infinite field, every algorithm without zero forms gives one
  of the same length with (SC), (SN2), (FE) and (FB). Model: `Fam.frame_gen` with one more
  factor in `K327.lemmaA_with_factor`.

L-36 is proved here (task S12-10, from `K327.apoints_change_unit` and
`K327.apoints_scale_alpha_apply`). L-09 and L-10 are proved here by task S12-11 (stage 12,
round 4): L-09 from the coordinate form `b0_exists_det_ne` of (5R.1) (with `b0num` itself as
the polynomial function), L-10 by the proof of `Fam.frame_gen` with the product of the
polynomial functions of L-09 as one more factor in `K327.lemmaA_with_factor`.
-/

namespace YangBounds
namespace R328

open S4BedingterAusschluss K327 Fam Fam3 Module Matrix
open S8 (f0N)

universe u

variable {K : Type u} [Field K]

/-- The numerator of `b_0(t) − b_0(t′)` after the change of basis with `S = matS x`,
`T = matT x` (plan, (5R.3)): with `τ_j` the row `j` of `T` and `s` the column `0` of `S`,
`(sᵀMτ_1ᵀ)(sᵀM′τ_0ᵀ) − (sᵀM′τ_1ᵀ)(sᵀMτ_0ᵀ)`. -/
def b0num (α α' : Matrix (Fin 3) (Fin 2) K →ₗ[K] K) (x : YangN3Teil2.Var → K) : K :=
  ((coeffMat α *ᵥ fun y => YangN3Teil2.matT x 1 y) ᵥ* YangN3Teil2.matS x) 0 *
      ((coeffMat α' *ᵥ fun y => YangN3Teil2.matT x 0 y) ᵥ* YangN3Teil2.matS x) 0 -
    ((coeffMat α' *ᵥ fun y => YangN3Teil2.matT x 1 y) ᵥ* YangN3Teil2.matS x) 0 *
      ((coeffMat α *ᵥ fun y => YangN3Teil2.matT x 0 y) ᵥ* YangN3Teil2.matS x) 0

/-! ### Helper lemmas for L-09 ((5R.1) and (5R.3)) -/

/-- For a matrix of rank 2, `s ↦ sᵀ·M` is surjective onto `K²`. -/
theorem b0_vecMul_surj (M : Matrix (Fin 3) (Fin 2) K) (hr : M.rank = 2) (v : Fin 2 → K) :
    ∃ s : Fin 3 → K, s ᵥ* M = v := by
  have h : LinearMap.range Mᵀ.mulVecLin = ⊤ := by
    apply Submodule.eq_top_of_finrank_eq
    change Mᵀ.rank = _
    rw [Matrix.rank_transpose, hr, Module.finrank_fin_fun]
  have hv : v ∈ LinearMap.range Mᵀ.mulVecLin := by rw [h]; exact Submodule.mem_top
  obtain ⟨s, hs⟩ := hv
  exact ⟨s, by rw [← Matrix.mulVec_transpose]; exact hs⟩

/-- **(5R.1)** in coordinates. Let `M, M′ ∈ K^{3×2}` have rank 2 and let there be no `c ≠ 0`
with `M′ = c·M`. Then there is `s ∈ K³` for which the rows `sᵀM` and `sᵀM′` are linearly
independent, i.e. `det(sᵀM; sᵀM′) ≠ 0`. -/
theorem b0_exists_det_ne (M M' : Matrix (Fin 3) (Fin 2) K) (hr : M.rank = 2)
    (hr' : M'.rank = 2) (hI : ¬ ∃ c : K, c ≠ 0 ∧ M' = c • M) :
    ∃ s : Fin 3 → K, (s ᵥ* M) 0 * (s ᵥ* M') 1 - (s ᵥ* M) 1 * (s ᵥ* M') 0 ≠ 0 := by
  by_contra H
  push Not at H
  -- Polarization: `det(sᵀM; tᵀM′) = −det(tᵀM; sᵀM′)`.
  have hanti : ∀ s t : Fin 3 → K,
      (s ᵥ* M) 0 * (t ᵥ* M') 1 - (s ᵥ* M) 1 * (t ᵥ* M') 0 =
        -((t ᵥ* M) 0 * (s ᵥ* M') 1 - (t ᵥ* M) 1 * (s ᵥ* M') 0) := by
    intro s t
    have h := H (s + t)
    simp only [Matrix.add_vecMul, Pi.add_apply] at h
    linear_combination h - H s - H t
  obtain ⟨s0, hs0⟩ := b0_vecMul_surj M hr ![1, 0]
  obtain ⟨s1, hs1⟩ := b0_vecMul_surj M hr ![0, 1]
  have hp1 : (s0 ᵥ* M') 1 = 0 := by
    have h := H s0
    rw [hs0] at h
    simpa using h
  have hq0 : (s1 ᵥ* M') 0 = 0 := by
    have h := H s1
    rw [hs1] at h
    simpa using h
  have hq1 : (s1 ᵥ* M') 1 = (s0 ᵥ* M') 0 := by
    have h := H (s0 + s1)
    simp only [Matrix.add_vecMul, Pi.add_apply] at h
    rw [hs0, hs1] at h
    simp only [Matrix.cons_val_zero, Matrix.cons_val_one, Matrix.cons_val_fin_one] at h
    linear_combination h - hp1 + hq0
  -- `ker φ ⊆ ker ψ`, and hence `ψ = p₀·φ`.
  have hall : ∀ (s : Fin 3 → K) (j : Fin 2), (s ᵥ* M') j = (s0 ᵥ* M') 0 * (s ᵥ* M) j := by
    intro s
    set k : Fin 3 → K := s - (s ᵥ* M) 0 • s0 - (s ᵥ* M) 1 • s1 with hk
    have hkM : k ᵥ* M = 0 := by
      funext j
      fin_cases j <;>
        simp [hk, Matrix.sub_vecMul, Matrix.smul_vecMul, hs0, hs1, Matrix.vecHead, Matrix.vecTail]
    have hkM'1 : (k ᵥ* M') 1 = 0 := by
      have h := hanti k s0
      rw [hkM, hs0] at h
      simpa using h
    have hkM'0 : (k ᵥ* M') 0 = 0 := by
      have h := hanti k s1
      rw [hkM, hs1] at h
      simp at h
      exact h.symm
    have hsplit : ∀ j, (s ᵥ* M') j =
        (k ᵥ* M') j + (s ᵥ* M) 0 * (s0 ᵥ* M') j + (s ᵥ* M) 1 * (s1 ᵥ* M') j := by
      intro j
      simp [hk, Matrix.sub_vecMul, Matrix.smul_vecMul]
      ring
    intro j
    fin_cases j
    · simp only [Fin.zero_eta]
      rw [hsplit 0, hkM'0, hq0]
      ring
    · simp only [Fin.mk_one]
      rw [hsplit 1, hkM'1, hp1, hq1]
      ring
  have hM : M' = (s0 ᵥ* M') 0 • M := by
    ext i j
    have h := hall (Pi.single i 1) j
    simpa [Matrix.single_one_vecMul] using h
  by_cases hc : (s0 ᵥ* M') 0 = 0
  · rw [hc, zero_smul] at hM
    rw [hM, Matrix.rank_zero] at hr'
    exact absurd hr' (by norm_num)
  · exact hI ⟨_, hc, hM⟩

/-- Each factor `sᵀ·M·τ_jᵀ` of `b0num` is a polynomial function in the entries of `(S, T)`. -/
theorem b0_entry_isPolyFun (M : Matrix (Fin 3) (Fin 2) K) (j : Fin 2) :
    YangN3Teil2.IsPolyFun (fun x : YangN3Teil2.Var → K =>
      ((M *ᵥ fun y => YangN3Teil2.matT x j y) ᵥ* YangN3Teil2.matS x) 0) := by
  have e : (fun x : YangN3Teil2.Var → K =>
      ((M *ᵥ fun y => YangN3Teil2.matT x j y) ᵥ* YangN3Teil2.matS x) 0) =
      fun x => ∑ i, (∑ y, (fun _ => M i y) x * x (Sum.inr (j, y))) * x (Sum.inl (i, 0)) := by
    funext x
    rfl
  rw [e]
  exact YangN3Teil2.IsPolyFun.sum _ fun i _ =>
    (YangN3Teil2.IsPolyFun.sum _ fun y _ =>
      (YangN3Teil2.IsPolyFun.const _).mul (YangN3Teil2.IsPolyFun.coord _)).mul
      (YangN3Teil2.IsPolyFun.coord _)

/-- At the point with `S` = (column 0 equal to `s`, other columns 0) and `T = 1`, the factor
`sᵀ·M·τ_jᵀ` is `(sᵀM)_j`. -/
theorem b0_entry_at (M : Matrix (Fin 3) (Fin 2) K) (s : Fin 3 → K) (j : Fin 2) :
    ((M *ᵥ fun y => YangN3Teil2.matT
        (Sum.elim (fun ab : Fin 3 × Fin 3 => if ab.2 = 0 then s ab.1 else 0)
          (fun ab : Fin 2 × Fin 2 => if ab.1 = ab.2 then (1 : K) else 0)) j y) ᵥ*
      YangN3Teil2.matS
        (Sum.elim (fun ab : Fin 3 × Fin 3 => if ab.2 = 0 then s ab.1 else 0)
          (fun ab : Fin 2 × Fin 2 => if ab.1 = ab.2 then (1 : K) else 0))) 0 = (s ᵥ* M) j := by
  simp [Matrix.vecMul, Matrix.mulVec, dotProduct, YangN3Teil2.matS, YangN3Teil2.matT, mul_comm]

/-- **L-09** ((5R.1), (5R.3)). For two forms of rank 2 that are not proportional, there is a
polynomial function in the entries of `(S, T)` that does not vanish everywhere and whose
non-vanishing forces the numerator `b0num` to be non-zero. -/
theorem pair_b0 [Infinite K] (α α' : Matrix (Fin 3) (Fin 2) K →ₗ[K] K)
    (hr : (coeffMat α).rank = 2) (hr' : (coeffMat α').rank = 2)
    (hI : ¬ ∃ c : K, c ≠ 0 ∧ α' = c • α) :
    ∃ g : (YangN3Teil2.Var → K) → K, YangN3Teil2.IsNonzeroPolyFun g ∧
      ∀ x, g x ≠ 0 → b0num α α' x ≠ 0 := by
  -- (5R.1): a column `s` with `det(sᵀM; sᵀM′) ≠ 0`.
  have hI' : ¬ ∃ c : K, c ≠ 0 ∧ coeffMat α' = c • coeffMat α := by
    rintro ⟨c, hc, h⟩
    refine hI ⟨c, hc, K327.pairForms_eq_smul_form α α' c fun i j => ?_⟩
    rw [h]
    rfl
  obtain ⟨s, hs⟩ := b0_exists_det_ne _ _ hr hr' hI'
  -- (5R.3): `g = b0num` itself.
  refine ⟨b0num α α', ⟨?_, ?_⟩, fun x hx => hx⟩
  · exact K327.pairForms_isPolyFun_sub
      ((b0_entry_isPolyFun _ 1).mul (b0_entry_isPolyFun _ 0))
      ((b0_entry_isPolyFun _ 1).mul (b0_entry_isPolyFun _ 0))
  · refine ⟨Sum.elim (fun ab : Fin 3 × Fin 3 => if ab.2 = 0 then s ab.1 else 0)
      (fun ab : Fin 2 × Fin 2 => if ab.1 = ab.2 then (1 : K) else 0), ?_⟩
    simp only [b0num, b0_entry_at]
    intro h
    apply hs
    linear_combination -h

/-- **L-36** ((5R.2), corrected quantifier). For invertible `S`, `T` **such that the changed
algorithm satisfies (SN1)** (all values at `e_{00}` non-zero), the value at `e_{00}` of the
changed form `t` is non-zero, and after scaling to (SC) the new `b_0(t)` is
`(sᵀ M_t τ_1ᵀ) / (sᵀ M_t τ_0ᵀ)` (`τ_j` the row `j` of `T`, `s` the column `0` of `S`). -/
theorem b0_change {m r : ℕ} (alg : BilinearAlgorithm K 3 2 m r)
    (S : Matrix (Fin 3) (Fin 3) K) (T : Matrix (Fin 2) (Fin 2) K)
    (hS : IsUnit S.det) (hT : IsUnit T.det)
    (h1 : YangN3Teil3.SN1 (YangN3Teil2.changeBasis alg S T hS hT)) (t : Fin r) :
    ((coeffMat (alg.alpha t) *ᵥ fun y => T 0 y) ᵥ* S) 0 ≠ 0 ∧
      bVec (scaleAlg (YangN3Teil2.changeBasis alg S T hS hT) h1) 0 t =
        ((coeffMat (alg.alpha t) *ᵥ fun y => T 1 y) ᵥ* S) 0 /
          ((coeffMat (alg.alpha t) *ᵥ fun y => T 0 y) ᵥ* S) 0 := by
  have h00 := apoints_change_unit alg S T hS hT t 0 0
  have h01 := apoints_change_unit alg S T hS hT t 0 1
  refine ⟨?_, ?_⟩
  · rw [← h00]
    exact h1 t
  · show (scaleAlg (YangN3Teil2.changeBasis alg S T hS hT) h1).alpha t (unitMatrix 0 1) = _
    rw [apoints_scale_alpha_apply, h00, h01]

/-- **L-10** ((5R), frame with separated values of `b_0`). Over an infinite field, every
algorithm of length `r` for `⟨3,2,m⟩` without zero forms gives one of length `r` with (SC),
(SN2), (FE) and (FB). -/
theorem frame_b0 [Infinite K] {m r : ℕ} (alg : BilinearAlgorithm K 3 2 m r)
    (h0 : ∀ t, alg.alpha t ≠ 0) :
    ∃ alg' : BilinearAlgorithm K 3 2 m r,
      Scaled alg' ∧ YangN3Teil3.SN2 alg' ∧ FiberProp alg' ∧ B0Sep alg' := by
  classical
  -- The proof of `Fam.frame_gen`, with one more factor (5R.4): the product of the
  -- polynomial functions of L-09 over the pairs of (5R.3).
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
  let gp : Fin r × Fin r → (YangN3Teil2.Var → K) → K := fun p =>
    if hp : P p then Classical.choose (hex p hp) else fun _ => 1
  have hgp : ∀ p, YangN3Teil2.IsNonzeroPolyFun (gp p) := by
    intro p
    by_cases hp : P p
    · simp only [gp, hp, dite_true]
      exact (Classical.choose_spec (hex p hp)).1
    · simp only [gp, hp, dite_false]
      exact ⟨YangN3Teil2.IsPolyFun.const 1, 0, one_ne_zero⟩
  -- The pairs of (5R.3): both forms of rank 2, not proportional.
  let Q : Fin r × Fin r → Prop := fun p =>
    (coeffMat (alg.alpha p.1)).rank = 2 ∧ (coeffMat (alg.alpha p.2)).rank = 2 ∧
      ¬ ∃ c : K, c ≠ 0 ∧ alg.alpha p.2 = c • alg.alpha p.1
  have hexQ : ∀ p, Q p → ∃ g : (YangN3Teil2.Var → K) → K, YangN3Teil2.IsNonzeroPolyFun g ∧
      ∀ x, g x ≠ 0 → b0num (alg.alpha p.1) (alg.alpha p.2) x ≠ 0 :=
    fun p hp => pair_b0 _ _ hp.1 hp.2.1 hp.2.2
  let gq : Fin r × Fin r → (YangN3Teil2.Var → K) → K := fun p =>
    if hp : Q p then Classical.choose (hexQ p hp) else fun _ => 1
  have hgq : ∀ p, YangN3Teil2.IsNonzeroPolyFun (gq p) := by
    intro p
    by_cases hp : Q p
    · simp only [gq, hp, dite_true]
      exact (Classical.choose_spec (hexQ p hp)).1
    · simp only [gq, hp, dite_false]
      exact ⟨YangN3Teil2.IsPolyFun.const 1, 0, one_ne_zero⟩
  have hg := (YangN3Teil2.IsNonzeroPolyFun.prod Finset.univ (fun p _ => hgp p)).mul
    (YangN3Teil2.IsNonzeroPolyFun.prod Finset.univ (fun p _ => hgq p))
  obtain ⟨x, hS, hT, hgx, hSN⟩ := lemmaA_with_factor alg h0 _ hg
  have hgx1 : ∏ p ∈ Finset.univ, gp p x ≠ 0 := left_ne_zero_of_mul hgx
  have hgx2 : ∏ p ∈ Finset.univ, gq p x ≠ 0 := right_ne_zero_of_mul hgx
  have h1 : YangN3Teil3.SN1
      (YangN3Teil2.changeBasis alg (YangN3Teil2.matS x) (YangN3Teil2.matT x) hS hT) := hSN.1
  have h2 := YangN3.sn2_of_stronglyNormalized hSN
  obtain ⟨hsc, hsn2, hrk⟩ := scale_props _ h1
  obtain ⟨hv, hiv, hrk'⟩ := apoint_change alg h0 x hS hT h1
  refine ⟨_, hsc, hsn2 h2, ?_, ?_⟩
  · -- (FE), as in `Fam.frame_gen`.
    intro t t' _ hpt
    by_cases hp : P (t, t')
    · exfalso
      have hne : gp (t, t') x ≠ 0 := by
        rw [Finset.prod_ne_zero_iff] at hgx1
        exact hgx1 _ (Finset.mem_univ _)
      simp only [gp, hp, dite_true] at hne
      exact ((hv t t').mp hpt) ((Classical.choose_spec (hex (t, t') hp)).2 x hne)
    · rcases not_and_or.mp hp with hI | hII
      · exact Or.inl (hiv t t' (not_not.mp hI)).symm
      · obtain ⟨hr1, hr2, -⟩ := not_not.mp hII
        exact Or.inr ⟨by rw [hrk, hrk', hr1], by rw [hrk, hrk', hr2]⟩
  · -- (FB), (5R.4).
    intro t ht t' ht' hpt
    have hrt : (coeffMat (alg.alpha t)).rank = 2 := by
      have h := (Finset.mem_filter.mp ht).2
      rwa [hrk, hrk'] at h
    have hrt' : (coeffMat (alg.alpha t')).rank = 2 := by
      have h := (Finset.mem_filter.mp ht').2
      rwa [hrk, hrk'] at h
    by_cases hpr : ∃ c : K, c ≠ 0 ∧ alg.alpha t' = c • alg.alpha t
    · -- Proportional forms become equal after scaling, so the `a`-points agree.
      exfalso
      apply hpt
      have he := hiv t t' hpr
      simp only [aPoint, aVec, he]
    · have hq : Q (t, t') := ⟨hrt, hrt', hpr⟩
      have hne : gq (t, t') x ≠ 0 := by
        rw [Finset.prod_ne_zero_iff] at hgx2
        exact hgx2 _ (Finset.mem_univ _)
      simp only [gq, hq, dite_true] at hne
      have hb := (Classical.choose_spec (hexQ (t, t') hq)).2 x hne
      obtain ⟨hd, hb0⟩ := b0_change alg _ _ hS hT h1 t
      obtain ⟨hd', hb0'⟩ := b0_change alg _ _ hS hT h1 t'
      rw [hb0, hb0']
      intro heq
      rw [div_eq_div_iff hd hd'] at heq
      apply hb
      simp only [b0num]
      linear_combination heq

end R328
end YangBounds
