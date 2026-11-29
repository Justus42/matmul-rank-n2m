module

public import YangBounds.FamDefs
public import YangBounds.YangN3
public import YangBounds.K327Frame

@[expose] public section

/-!
# F-08, F-21: the frame for arbitrary `m`, `r`, and no zero forms for the family

Task S8-07 (stage 8, round 3): skeleton, composition F-08 and statement F-21 of
`lean/prosa/s8_familie_bauplan.md` (Section 3.3, Glied 1).

* F-08 (`frame_gen`) is **composed** here: the proof of `K327.frame` (`K327Frame.lean`) with
  `Fin r` in place of `Fin 34` and the hypothesis `h0` (no zero form) in place of
  `K327.no_zero_forms`. It uses only theorems that are already stated for arbitrary `m`, `r`
  (`pair_forms`, `IsNonzeroPolyFun.prod`, `lemmaA_with_factor`, `sn2_of_stronglyNormalized`,
  `scale_props`, `apoint_change`). It has no `sorry` of its own.
* F-21 (`no_zero_forms_fam`): proved by task S8-18 (stage 8, round 6) from
  `YangN3Teil2.removeZeroAlpha`, `K327.noZero_card_filter_lt` and `YangN3.yang_n3_infinite`
  (model: `K327.no_zero_forms`).
-/

namespace YangBounds
namespace Fam

open S4BedingterAusschluss K327 Module Matrix

universe u

variable {K : Type u} [Field K]

/-- **F-21** (Glied 1 (1b)). Over an infinite field, no form `α_t` of an algorithm of length
`24k + 10` for `⟨3,2,5k+2⟩` is zero. -/
theorem no_zero_forms_fam [Infinite K] (k : ℕ) (hk : 1 ≤ k)
    (alg : BilinearAlgorithm K 3 2 (5 * k + 2) (24 * k + 10)) :
    ∀ t, alg.alpha t ≠ 0 := by
  classical
  intro t ht
  -- Dropping the zero forms gives an algorithm of length `#{j | α_j ≠ 0}`, and `t` is not
  -- counted, so this length is at most `24k + 9`.
  have hlt : (Finset.univ.filter fun j => alg.alpha j ≠ 0).card < 24 * k + 10 :=
    noZero_card_filter_lt (fun j => alg.alpha j ≠ 0) t (not_not.mpr ht)
  -- Yang over the infinite field `K` (`m = 5k + 2 ≥ 2`): `24m + 2 ≤ 5r`.
  have h : 24 * (5 * k + 2) + 2 ≤ 5 * (Finset.univ.filter fun j => alg.alpha j ≠ 0).card := by
    convert YangN3.yang_n3_infinite K (by omega : 2 ≤ 5 * k + 2) _
      (YangN3Teil2.removeZeroAlpha alg)
  -- `5 (24k + 9) = 120k + 45 < 120k + 50`.
  omega

/-- **F-08** (Glied 1 (1a), the frame for arbitrary `m`, `r`). Over an infinite field, every
algorithm of length `r` for `⟨3,2,m⟩` without zero forms gives one of length `r` that is scaled
(SC), satisfies (SN2) and has the fibre property (FE). -/
theorem frame_gen [Infinite K] {m r : ℕ} (alg : BilinearAlgorithm K 3 2 m r)
    (h0 : ∀ t, alg.alpha t ≠ 0) :
    ∃ alg' : BilinearAlgorithm K 3 2 m r,
      Scaled alg' ∧ YangN3Teil3.SN2 alg' ∧ FiberProp alg' := by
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
  refine ⟨_, hsc, hsn2 h2, ?_⟩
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

end Fam
end YangBounds
