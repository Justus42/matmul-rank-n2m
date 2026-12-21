module

public import YangBounds.A10Lower

@[expose] public section

/-! # The end of Fable's straight chain at `m = 11`: twelve terms and the eight-term case

Außerhalb der Stufen, ungeprüft, kein Status.

Prose source: `erkundung/a10-a12/fable-beweisarchitektur.md`, §5 (Lemma R3 (S) for `T' ≠ T`,
the triangle, Satz 2 and its table) and §6 (Satz 3 at `m = 11`). Setting and notation as in
`A10Tail.lean` and `A10Lower.lean` (`paket-a10`).

At `m = 11` a tight algorithm has twelve rank-two terms. With every nonempty relation of size at
least eight (`eight_le_card_of_minRel`), two different relations `T₁, T₂` force
`|T₁| = |T₂| = |T₁ Δ T₂| = 8` (`2|T₁ ∪ T₂| ≤ 24`), and each of the three is minimal. A minimal
relation of size eight has at most nine groups (upper and lower bound of Lemma R3 for `T' = T`).
Fable's table (Satz 2) says that eight terms with (G) on at least six lines and at most nine groups
always contain a *triangle*: three terms that pairwise form a group of exactly two terms. Lemma R3
for `T' ≠ T` forbids triangles: their values span at most three dimensions, while S1 with point
directness needs four.

* `card_add_one_le_finrank_of_free`: Lemma R3, lower bound for a set `T'` that contains no nonempty
  relation, with S1: `|T'| + 1 ≤ dim U'`.
* `finrank_span_triangle_le`: the values of a triangle inside a relation span at most three
  dimensions.
* `no_triangle`: under `PointS1` no relation contains a triangle (as a proper subset).
* `EightCore`: the combinatorial statement of Fable's table for eight terms (stated here, proved
  in `M11Eight.lean` as `eightCore`).
* `no_two_relations_eleven`: with at most twelve terms, (L), `PointS1` and `EightCore` there are no
  two different nonempty relations. -/

namespace YangBounds.A10

open Finset Module

section Triangle

variable {Ω X : Type*} [DecidableEq Ω] [AddCommGroup X] [Module (ZMod 2) X]
  {fr : Ω → Fin 3 → Fin 8} {R : Ω → Fin 3 → X}

/-- `t` and `t'` form a group of exactly two terms of `T` (at some colour). -/
def PairGroup (fr : Ω → Fin 3 → Fin 8) (T : Finset Ω) (t t' : Ω) : Prop :=
  t ≠ t' ∧ ∃ c, fr t c = fr t' c ∧ ∀ s ∈ T, fr s c = fr t c → s = t ∨ s = t'

/-- A triangle: three terms of `T` that pairwise form a group of exactly two terms. -/
def HasTriangle (fr : Ω → Fin 3 → Fin 8) (T : Finset Ω) : Prop :=
  ∃ a ∈ T, ∃ b ∈ T, ∃ c ∈ T, PairGroup fr T a b ∧ PairGroup fr T a c ∧ PairGroup fr T b c

/-- **Lemma R3, lower bound for `T' ≠ T`.** If `T'` contains no nonempty relation, then the
summation `⊕ G'_{P,c} → U'` has a kernel of dimension at least `|T'|`. -/
theorem free_lower_bound [FiniteDimensional (ZMod 2) X] (hRsum : ∀ t, R t 0 + R t 1 + R t 2 = 0)
    (T : Finset Ω) (hfree : ∀ S ⊆ T, IsRel fr R S → S.Nonempty → False) :
    finrank (ZMod 2) (Submodule.span (ZMod 2) (values R T)) + T.card ≤
      ∑ g, finrank (ZMod 2) (Gloc fr R T g) := by
  classical
  have hU : Submodule.span (ZMod 2) (values R T) ≤ LinearMap.range (sigma fr R T) := by
    rw [Submodule.span_le]
    rintro _ ⟨t, ht, c, rfl⟩
    refine ⟨Pi.single (fr t c, c) ⟨R t c, mem_Gloc fr R T ht c⟩, ?_⟩
    rw [sigma_apply]
    rw [sum_eq_single (fr t c, c)]
    · simp
    · intro g _ hg
      simp [hg]
    · simp
  have hpsi : LinearMap.range (psi fr R T) ≤ LinearMap.ker (sigma fr R T) := by
    rintro _ ⟨x, rfl⟩
    rw [LinearMap.mem_ker]
    simp only [psi, LinearMap.sum_apply, LinearMap.smulRight_apply, map_sum, map_smul,
      sigma_phi hRsum, smul_zero, sum_const_zero]
  -- `ψ` is injective
  have hker : LinearMap.ker (psi fr R T) = ⊥ := by
    rw [eq_bot_iff]
    intro x hx
    rw [LinearMap.mem_ker] at hx
    rw [Submodule.mem_bot]
    let xe : Ω → ZMod 2 := fun t => if h : t ∈ T then x ⟨t, h⟩ else 0
    have hxe : ∀ t : ↥T, xe t.1 = x t := fun t => by simp [xe, t.2]
    have hcomp : ∀ (P : Fin 8) (c : Fin 3),
        ∑ t ∈ T.filter (fun t => fr t c = P), xe t • R t c = 0 := by
      intro P c
      have := congrArg (fun w : Wsum fr R T => (w (P, c) : X)) hx
      simp only [psi_apply, phi_coe, Pi.zero_apply, ZeroMemClass.coe_zero] at this
      have e : ∀ t : ↥T, (if fr t.1 c = P then xe t.1 • R t.1 c else 0) =
          x t • (if fr t.1 c = P then R t.1 c else 0) := by
        intro t
        rw [hxe]
        split_ifs <;> simp
      rw [sum_filter, ← sum_coe_sort T (fun t => if fr t c = P then xe t • R t c else 0)]
      simp_rw [e]
      exact this
    let T' := T.filter (fun t => xe t = 1)
    have hrel : IsRel fr R T' := by
      intro P c
      rw [← hcomp P c, filter_filter, sum_filter, sum_filter]
      refine sum_congr rfl fun t ht => ?_
      by_cases hP : fr t c = P
      · by_cases h1 : xe t = 1
        · simp [hP, h1]
        · have h0 := zmod_two_eq_zero_of_ne_one _ h1
          simp [hP, h0]
      · simp [hP]
    by_cases hne : T'.Nonempty
    · exact (hfree T' (filter_subset _ _) hrel hne).elim
    · funext t
      apply zmod_two_eq_zero_of_ne_one
      intro h1
      exact hne ⟨t.1, mem_filter.mpr ⟨t.2, by rw [hxe]; exact h1⟩⟩
  have h2 := Submodule.finrank_mono hpsi
  have h3 := LinearMap.finrank_range_add_finrank_ker (sigma fr R T)
  have h4 := LinearMap.finrank_range_add_finrank_ker (psi fr R T)
  have h1 := Submodule.finrank_mono hU
  rw [hker, finrank_bot] at h4
  have h7 : finrank (ZMod 2) (↥T → ZMod 2) = T.card := by
    rw [Module.finrank_fintype_fun_eq_card, Fintype.card_coe]
  rw [finrank_Wsum] at h3
  omega

/-- **Lemma R3 with S1 for `T' ≠ T`:** `|T'| + 1 ≤ dim U'`. -/
theorem card_add_one_le_finrank_of_free [FiniteDimensional (ZMod 2) X]
    (hRsum : ∀ t, R t 0 + R t 1 + R t 2 = 0) (hRne : ∀ t c, R t c ≠ 0)
    (hPS : PointS1 fr R) (T : Finset Ω) (hT : T.Nonempty)
    (hfree : ∀ S ⊆ T, IsRel fr R S → S.Nonempty → False) :
    T.card + 1 ≤ finrank (ZMod 2) (Submodule.span (ZMod 2) (values R T)) := by
  obtain ⟨t0, ht0⟩ := hT
  have hU : Submodule.span (ZMod 2) (values R T) ≠ ⊥ := by
    intro h
    have : R t0 0 ∈ Submodule.span (ZMod 2) (values R T) :=
      Submodule.subset_span ⟨t0, ht0, 0, rfl⟩
    rw [h, Submodule.mem_bot] at this
    exact hRne t0 0 this
  have hG : ∀ g, Gloc fr R T g ≤ Submodule.span (ZMod 2) (values R T) ⊓ Gsp fr R g.1 g.2 := by
    intro g
    apply le_inf
    · apply Submodule.span_mono
      rintro _ ⟨t, ht, -, rfl⟩
      exact ⟨t, ht, g.2, rfl⟩
    · apply Submodule.span_mono
      rintro _ ⟨t, -, hf, rfl⟩
      exact ⟨t, hf, rfl⟩
  have hup := hPS _ hU (Gloc fr R T) hG
  have hlow := free_lower_bound hRsum T hfree
  omega

/-- In a relation, the two terms of a pair group have equal values at that colour. -/
theorem pair_value_eq {T : Finset Ω} (hrel : IsRel fr R T) {a b : Ω} (ha : a ∈ T) (hb : b ∈ T)
    {c : Fin 3} (hab : a ≠ b) (hc : fr a c = fr b c)
    (honly : ∀ s ∈ T, fr s c = fr a c → s = a ∨ s = b) : R a c = R b c := by
  classical
  have hf : T.filter (fun t => fr t c = fr a c) = {a, b} := by
    ext s
    simp only [mem_filter, mem_insert, mem_singleton]
    constructor
    · rintro ⟨hs, hsc⟩; exact honly s hs hsc
    · rintro (rfl | rfl)
      · exact ⟨ha, rfl⟩
      · exact ⟨hb, hc.symm⟩
  have := hrel (fr a c) c
  rw [hf, sum_pair hab] at this
  have h2 := two_smul_zmod (R b c)
  calc R a c = R a c + (R b c + R b c) := by rw [h2, add_zero]
    _ = (R a c + R b c) + R b c := by abel
    _ = R b c := by rw [this, zero_add]

/-- Two values of a term determine the third. -/
theorem value_mem_span3 (hRsum : ∀ t, R t 0 + R t 1 + R t 2 = 0) (t : Ω) (c : Fin 3)
    (W : Submodule (ZMod 2) X) (h0 : R t 0 ∈ W) (h1 : R t 1 ∈ W) : R t c ∈ W := by
  fin_cases c
  · exact h0
  · exact h1
  · show R t 2 ∈ W
    rw [R_two hRsum]
    exact W.add_mem h0 h1

/-- Pair groups of the three sides of a triangle sit at three different colours. -/
theorem pair_colours {T : Finset Ω} {a b c : Ω} (hb : b ∈ T) (hc : c ∈ T)
    {k l : Fin 3} (hk : fr a k = fr b k ∧ ∀ s ∈ T, fr s k = fr a k → s = a ∨ s = b)
    (hl : fr a l = fr c l ∧ ∀ s ∈ T, fr s l = fr a l → s = a ∨ s = c)
    (hab : a ≠ b) (hac : a ≠ c) (hbc : b ≠ c) : k ≠ l := by
  rintro rfl
  rcases hk.2 c hc hl.1.symm with h | h
  · exact hac h.symm
  · exact hbc h.symm

/-- If two of the three values of a term `a` lie in `W` at two different colours, all do. -/
theorem all_values_of_two (hRsum : ∀ t, R t 0 + R t 1 + R t 2 = 0) (a : Ω)
    (W : Submodule (ZMod 2) X) {k l : Fin 3} (hkl : k ≠ l) (hk : R a k ∈ W) (hl : R a l ∈ W)
    (c : Fin 3) : R a c ∈ W := by
  have h2 : R a 2 = R a 0 + R a 1 := R_two hRsum a
  have h0 : R a 0 = R a 1 + R a 2 := by
    rw [h2]
    have := two_smul_zmod (R a 1)
    calc R a 0 = R a 0 + (R a 1 + R a 1) := by rw [this, add_zero]
      _ = R a 1 + (R a 0 + R a 1) := by abel
  have h1 : R a 1 = R a 0 + R a 2 := by
    rw [h2]
    have := two_smul_zmod (R a 0)
    calc R a 1 = R a 1 + (R a 0 + R a 0) := by rw [this, add_zero]
      _ = R a 0 + (R a 0 + R a 1) := by abel
  have tri : ∀ x y z : Fin 3, x ≠ y → x ≠ z → y ≠ z → R a x = R a y + R a z := by
    intro x y z hxy hxz hyz
    fin_cases x <;> fin_cases y <;> fin_cases z <;>
      first
        | (exfalso; revert hxy hxz hyz; decide)
        | exact h0 | exact h1 | exact h2
        | (rw [add_comm]; exact h0) | (rw [add_comm]; exact h1) | (rw [add_comm]; exact h2)
  by_cases hck : c = k
  · rw [hck]; exact hk
  by_cases hcl : c = l
  · rw [hcl]; exact hl
  rw [tri c k l hck hcl hkl]
  exact W.add_mem hk hl

/-- **The values of a triangle span at most three dimensions.** -/
theorem finrank_span_triangle_le [FiniteDimensional (ZMod 2) X]
    (hRsum : ∀ t, R t 0 + R t 1 + R t 2 = 0) {T : Finset Ω} (hrel : IsRel fr R T)
    {a b c : Ω} (ha : a ∈ T) (hb : b ∈ T) (hc : c ∈ T)
    (hab : PairGroup fr T a b) (hac : PairGroup fr T a c) (hbc : PairGroup fr T b c) :
    finrank (ZMod 2) (Submodule.span (ZMod 2) (values R {a, b, c})) ≤ 3 := by
  classical
  obtain ⟨nab, k, hk1, hk2⟩ := hab
  obtain ⟨nac, l, hl1, hl2⟩ := hac
  obtain ⟨nbc, p, hp1, hp2⟩ := hbc
  have hkl : k ≠ l := pair_colours hb hc ⟨hk1, hk2⟩ ⟨hl1, hl2⟩ nab nac nbc
  -- the colour `p` at `b` differs from `k`
  have hlp : l ≠ p := by
    rintro rfl
    rcases hl2 b hb (hp1.trans hl1.symm) with h | h
    · exact nab h.symm
    · exact nbc h
  have eab := pair_value_eq hrel ha hb nab hk1 hk2
  have eac := pair_value_eq hrel ha hc nac hl1 hl2
  have ebc := pair_value_eq hrel hb hc nbc hp1 hp2
  -- `W` spanned by the two values of `a` and one more value of `b`
  let W : Submodule (ZMod 2) X :=
    Submodule.span (ZMod 2) (((({R a k, R a l, R b l} : Finset X)) : Set X))
  have hW : finrank (ZMod 2) W ≤ 3 :=
    (finrank_span_finset_le_card _).trans card_le_three
  have mk : R a k ∈ W := Submodule.subset_span (by simp)
  have ml : R a l ∈ W := Submodule.subset_span (by simp)
  have mbl : R b l ∈ W := Submodule.subset_span (by simp)
  have hA : ∀ q, R a q ∈ W := all_values_of_two hRsum a W hkl mk ml
  have hbk : R b k ∈ W := eab ▸ hA k
  have hkl' : k ≠ l := hkl
  have hB : ∀ q, R b q ∈ W := all_values_of_two hRsum b W hkl hbk mbl
  have hcl : R c l ∈ W := eac ▸ hA l
  have hcp : R c p ∈ W := ebc ▸ hB p
  have hC : ∀ q, R c q ∈ W := all_values_of_two hRsum c W hlp hcl hcp
  have hle : Submodule.span (ZMod 2) (values R {a, b, c}) ≤ W := by
    rw [Submodule.span_le]
    rintro _ ⟨t, ht, q, rfl⟩
    simp only [mem_insert, mem_singleton] at ht
    rcases ht with rfl | rfl | rfl
    · exact hA q
    · exact hB q
    · exact hC q
  exact (Submodule.finrank_mono hle).trans hW

/-- **No triangles (Lemma R3 for `T' ≠ T`, Fable's triangle).** Under `PointS1`, a minimal
relation with more than three terms contains no triangle. -/
theorem no_triangle [FiniteDimensional (ZMod 2) X] (hRsum : ∀ t, R t 0 + R t 1 + R t 2 = 0)
    (hRne : ∀ t c, R t c ≠ 0) (hPS : PointS1 fr R) {T : Finset Ω} (hmin : IsMinRel fr R T)
    (hT : 3 < T.card) (htri : HasTriangle fr T) : False := by
  classical
  obtain ⟨a, ha, b, hb, c, hc, hab, hac, hbc⟩ := htri
  have hsub : ({a, b, c} : Finset Ω) ⊆ T := by
    intro x hx
    simp only [mem_insert, mem_singleton] at hx
    rcases hx with rfl | rfl | rfl <;> assumption
  have hcard : ({a, b, c} : Finset Ω).card = 3 := by
    rw [card_insert_of_notMem, card_pair hbc.1]
    simp only [mem_insert, mem_singleton, not_or]
    exact ⟨hab.1, hac.1⟩
  have hfree : ∀ S ⊆ ({a, b, c} : Finset Ω), IsRel fr R S → S.Nonempty → False := by
    intro S hS hSrel hSne
    have := hmin.2.2 S (hS.trans hsub) hSrel hSne
    have h1 := card_le_card hS
    rw [this] at h1
    omega
  have h1 := card_add_one_le_finrank_of_free hRsum hRne hPS {a, b, c} (by simp) hfree
  have h2 := finrank_span_triangle_le hRsum hmin.1 ha hb hc hab hac hbc
  omega

end Triangle

section Eleven

variable {Ω X : Type*} [DecidableEq Ω] [AddCommGroup X] [Module (ZMod 2) X]
  {fr : Ω → Fin 3 → Fin 8} {R : Ω → Fin 3 → X}

/-- **Fable's table for eight terms (Satz 2, rows with eight terms), as needed at `m = 11`.**
Eight terms with (G) on at least six lines and at most nine groups contain a triangle. -/
def EightCore : Prop :=
  ∀ (Ω : Type) [DecidableEq Ω] (fr : Ω → Fin 3 → Fin 8) (T : Finset Ω), (∀ t, Valid (fr t)) →
    GroupCond fr T → T.card = 8 → 6 ≤ (lines fr T).card → (groups fr T).card ≤ 9 →
      HasTriangle fr T

/-- A minimal relation of size eight has at most nine groups (Lemma R3 for `T' = T`). -/
theorem card_groups_le_nine [FiniteDimensional (ZMod 2) X]
    (hRsum : ∀ t, R t 0 + R t 1 + R t 2 = 0) (hRne : ∀ t c, R t c ≠ 0) (hPS : PointS1 fr R)
    {T : Finset Ω} (hmin : IsMinRel fr R T) (h8 : T.card = 8) : (groups fr T).card ≤ 9 := by
  have h1 := card_le_finrank_of_minRel hRsum hRne hPS hmin
  have h2 := finrank_span_add_card_groups_le hRsum hmin
  omega

/-- **Fable's Satz 3 at `m = 11`, abstract form.** With at most twelve terms, (L), `PointS1` and
the eight-term table there are no two different nonempty relations. -/
theorem no_two_relations_eleven {Ω : Type} [DecidableEq Ω] {fr : Ω → Fin 3 → Fin 8}
    {R : Ω → Fin 3 → X} [Fintype Ω] [FiniteDimensional (ZMod 2) X]
    (hCore : EightCore) (hΩ : Fintype.card Ω ≤ 12) (hv : ∀ t, Valid (fr t))
    (hRsum : ∀ t, R t 0 + R t 1 + R t 2 = 0) (hRne : ∀ t c, R t c ≠ 0)
    (hL : ∀ T, IsMinRel fr R T → 6 ≤ (lines fr T).card) (hPS : PointS1 fr R)
    {T₁ T₂ : Finset Ω} (h₁ : IsRel fr R T₁) (h₂ : IsRel fr R T₂) (hn₁ : T₁.Nonempty)
    (hn₂ : T₂.Nonempty) (hne : T₁ ≠ T₂) : False := by
  classical
  have big : ∀ T, IsRel fr R T → T.Nonempty →
      ∃ T0 ⊆ T, IsMinRel fr R T0 ∧ 8 ≤ T0.card := by
    intro T hT hTn
    obtain ⟨T0, hsub, hmin⟩ := exists_minRel hT hTn
    exact ⟨T0, hsub, hmin, eight_le_card_of_minRel hv hRsum hRne hmin (hL T0 hmin)
      (card_le_finrank_of_minRel hRsum hRne hPS hmin)⟩
  have hD : ((T₁ \ T₂) ∪ (T₂ \ T₁)).Nonempty := by
    rw [nonempty_iff_ne_empty]
    intro hD
    rw [union_eq_empty, sdiff_eq_empty_iff_subset, sdiff_eq_empty_iff_subset] at hD
    exact hne (Subset.antisymm hD.1 hD.2)
  obtain ⟨M1, hM1s, hM1, b1⟩ := big T₁ h₁ hn₁
  obtain ⟨M2, hM2s, hM2, b2⟩ := big T₂ h₂ hn₂
  obtain ⟨M3, hM3s, hM3, b3⟩ := big _ (isRel_symm h₁ h₂) hD
  have s1 := card_le_card hM1s
  have s2 := card_le_card hM2s
  have s3 := card_le_card hM3s
  rw [card_union_of_disjoint disjoint_sdiff_sdiff] at s3
  have c1 := card_sdiff_add_card_inter T₁ T₂
  have c2 := card_sdiff_add_card_inter T₂ T₁
  have c3 := card_union_add_card_inter T₁ T₂
  have c4 : (T₁ ∪ T₂).card ≤ 12 := (card_le_univ _).trans hΩ
  rw [inter_comm T₂ T₁] at c2
  have h8 : M1.card = 8 := by omega
  have h9 := card_groups_le_nine hRsum hRne hPS hM1 h8
  have hG := groupCond_of_rel hRne hM1.1
  have hl := hL M1 hM1
  have htri := hCore Ω fr M1 hv hG h8 hl h9
  exact no_triangle hRsum hRne hPS hM1 (by omega) htri

end Eleven

end YangBounds.A10
