module

public import YangBounds.K327Defs
public import YangBounds.YangN3
public import YangBounds.K327Scale
public import YangBounds.K327PairForms
public import YangBounds.K327LemmaA
public import YangBounds.K327APoints

@[expose] public section

/-!
# G-27, G-28: no zero forms, and the frame

Task S6-04 (stage 6, round 2): skeleton, statement G-27 (Section 3.3, chain links K-18 (c),
K-9) and composition G-28 (Section 3.4, the frame) of
`lean/prosa/s6_327_bauplan.md`. G-28 is **proved** here from G-23 to G-27 (each proved in its own
file) and `YangN3Teil2.IsNonzeroPolyFun.prod`; it has no `sorry` of its own. Task S6-27
(stage 6, round 6) proves G-27 from `YangN3Teil2.removeZeroAlpha` and `YangN3.yang_n3_infinite`.
-/

namespace YangBounds
namespace K327

open S4BedingterAusschluss MvPolynomial Module Matrix

universe u

variable {K : Type u} [Field K]

/-- Helper for G-27: a filter of `Fin r` that misses some `t` has fewer than `r` elements. -/
theorem noZero_card_filter_lt {r : ℕ} (p : Fin r → Prop) [DecidablePred p] (t : Fin r)
    (ht : ¬ p t) : (Finset.univ.filter p).card < r := by
  calc (Finset.univ.filter p).card < (Finset.univ : Finset (Fin r)).card :=
        Finset.card_lt_card (Finset.filter_ssubset.mpr ⟨t, Finset.mem_univ _, ht⟩)
    _ = r := Finset.card_fin r

/-- **G-27** (K-18 (c), K-9). Over an infinite field, no form `α_t` of an algorithm of length 34
for `⟨3,2,7⟩` is zero. -/
theorem no_zero_forms [Infinite K] (alg : BilinearAlgorithm K 3 2 7 34) :
    ∀ t, alg.alpha t ≠ 0 := by
  classical
  intro t ht
  -- K-9: dropping the zero forms gives an algorithm of length `#{k | α_k ≠ 0}`, and `t` is
  -- not counted, so this length is at most 33.
  have hlt : (Finset.univ.filter fun k => alg.alpha k ≠ 0).card < 34 :=
    noZero_card_filter_lt (fun k => alg.alpha k ≠ 0) t (not_not.mpr ht)
  -- K-18 (b) over the infinite field `K`: `24 · 7 + 2 ≤ 5 r`, i.e. `34 ≤ r`.
  have h : 24 * 7 + 2 ≤ 5 * (Finset.univ.filter fun k => alg.alpha k ≠ 0).card := by
    convert YangN3.yang_n3_infinite K (by norm_num : 2 ≤ 7) _
      (YangN3Teil2.removeZeroAlpha alg)
  omega

/-- **G-28** (the frame). Over an infinite field, every algorithm of length 34 for `⟨3,2,7⟩`
gives one of length 34 that is scaled (SC), satisfies (SN2) and has the fibre property (FE):
the normal form for a point `(S, T)` at which (SN1), (SN2) hold and no minor of K-32 for a pair
without (I), (II) vanishes. -/
theorem frame [Infinite K] (alg : BilinearAlgorithm K 3 2 7 34) :
    ∃ alg' : BilinearAlgorithm K 3 2 7 34,
      Scaled alg' ∧ YangN3Teil3.SN2 alg' ∧ FiberProp alg' := by
  classical
  have h0 := no_zero_forms alg
  -- The ordered pairs that satisfy neither (I) nor (II) of K-32.
  let P : Fin 34 × Fin 34 → Prop := fun p =>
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
  let gp : Fin 34 × Fin 34 → (YangN3Teil2.Var → K) → K := fun p =>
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

end K327
end YangBounds
