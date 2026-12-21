module

public import YangBounds.A10Fano

@[expose] public section

/-! # The end of Fable's straight chain at `m = 10`: two independent relations need twelve terms

Außerhalb der Stufen, ungeprüft, kein Status.

Prose source: `erkundung/a10-a12/fable-beweisarchitektur.md`, §5 (Lemma R3 (S) in the case
`T' = T`, Satz 2) and §6 (Satz 3), with `antigravity-gegenlesung-beweisarchitektur.md`, Teil 1,
items 4 and 5.

**Setting (abstract).** `Ω` is a finite set of terms (Fable's rank-two terms). Every term `t` has
a frame `fr t` (colour ↦ point of its Fano line, encoded as in `A10Fano.lean`) and three right
values `R t c` in an `F₂`-vector space `X` with `R t 0 + R t 1 + R t 2 = 0`, all nonzero (Fable's
(T3)). A *relation* is a set `T ⊆ Ω` such that at every point `P` and colour `c` the right values
of the terms of `T` with point `P` at colour `c` sum to zero (Fable's `Λ`). A relation is
*minimal* if it is nonempty and contains no other nonempty relation.

**Hypotheses that the linear algebra of Fable's §§1–5 has to supply** (the open part, see the
report):

* (L) every minimal relation meets at least six lines;
* (S) every minimal relation `T` has `|T| ≤ dim span {R t c : t ∈ T}` (Fable's lower bound
  `j' ≥ |T'| − λ + 1` for `T' = T`, which comes from S1 and the point directness);
* (R1) there are two different nonempty relations (`b ≥ 2`).

**Results.**

* `finrank_span_add_card_groups_le`: for a minimal relation,
  `dim span (values) + γ ≤ 2|T| + 1`, `γ` the number of groups (Fable's upper bound
  `j' ≤ 2|T'| − ρ(T')` with `ρ(T) = γ − 1`; the group relations of a minimal relation have only
  the one dependency "sum of all").
* `eight_le_card_of_minRel`: under (L) and (S) every minimal relation has at least eight terms
  (with `card_add_two_le_groups` from `A10Fano.lean`).
* `no_two_relations`: under (L), (S), `|Ω| ≤ 11`, two different nonempty relations are
  impossible (Fable's §6: `2|T₁ ∪ T₂| = |T₁| + |T₂| + |T₁ Δ T₂| ≥ 24`). -/

namespace YangBounds.A10

open Finset Module

section Relations

variable {Ω X : Type*} [DecidableEq Ω] [AddCommGroup X] [Module (ZMod 2) X]
  (fr : Ω → Fin 3 → Fin 8) (R : Ω → Fin 3 → X)

/-- A relation: at every point and colour the right values of `T` sum to zero. -/
def IsRel (T : Finset Ω) : Prop :=
  ∀ (P : Fin 8) (c : Fin 3), ∑ t ∈ T.filter (fun t => fr t c = P), R t c = 0

/-- A minimal relation. -/
def IsMinRel (T : Finset Ω) : Prop :=
  IsRel fr R T ∧ T.Nonempty ∧ ∀ T' ⊆ T, IsRel fr R T' → T'.Nonempty → T' = T

/-- The right values of the terms of `T`. -/
def values (T : Finset Ω) : Set X := {x | ∃ t ∈ T, ∃ c, R t c = x}

variable {fr R}

theorem two_smul_zmod (x : X) : x + x = 0 := by
  rw [← two_smul (ZMod 2) x]
  have : (2 : ZMod 2) = 0 := rfl
  rw [this, zero_smul]

theorem zmod_two_eq_of_add (a b : ZMod 2) (h : a + b = 0) : a = b := by
  revert a b; decide

theorem zmod_two_eq_zero_of_ne_one (a : ZMod 2) (h : a ≠ 1) : a = 0 := by
  revert a; decide

/-- The third value is the sum of the first two. -/
theorem R_two (hRsum : ∀ t, R t 0 + R t 1 + R t 2 = 0) (t : Ω) : R t 2 = R t 0 + R t 1 := by
  have h := eq_neg_of_add_eq_zero_right (hRsum t)
  rw [h, neg_eq_iff_add_eq_zero, two_smul_zmod]

/-- (G) holds for every relation: a group with one term would have a zero right value. -/
theorem groupCond_of_rel (hRne : ∀ t c, R t c ≠ 0) {T : Finset Ω} (h : IsRel fr R T) :
    GroupCond fr T := by
  intro t ht c
  by_contra hno
  push_neg at hno
  have hf : T.filter (fun s => fr s c = fr t c) = {t} := by
    ext s
    simp only [mem_filter, mem_singleton]
    constructor
    · rintro ⟨hs, hfs⟩
      by_contra hst
      exact hno s hs hst hfs
    · rintro rfl
      exact ⟨ht, rfl⟩
  have := h (fr t c) c
  rw [hf, sum_singleton] at this
  exact hRne t c this

/-- Every nonempty relation contains a minimal one. -/
theorem exists_minRel {T : Finset Ω} (h : IsRel fr R T) (hne : T.Nonempty) :
    ∃ T0 ⊆ T, IsMinRel fr R T0 := by
  classical
  let S := T.powerset.filter (fun U => IsRel fr R U ∧ U.Nonempty)
  have hS : S.Nonempty := ⟨T, mem_filter.mpr ⟨mem_powerset_self T, h, hne⟩⟩
  obtain ⟨U, hU, hmin⟩ := S.exists_min_image card hS
  rw [mem_filter, mem_powerset] at hU
  refine ⟨U, hU.1, hU.2.1, hU.2.2, fun T' hT' hrel hne' => ?_⟩
  have := hmin T' (mem_filter.mpr ⟨mem_powerset.mpr (hT'.trans hU.1), hrel, hne'⟩)
  exact eq_of_subset_of_card_le hT' this

/-- In characteristic two the sum over a symmetric difference is the sum of the two sums. -/
theorem sum_symm (A B : Finset Ω) (f : Ω → X) :
    ∑ x ∈ (A \ B) ∪ (B \ A), f x = ∑ x ∈ A, f x + ∑ x ∈ B, f x := by
  rw [sum_union disjoint_sdiff_sdiff]
  have hA := sum_sdiff (s₁ := A ∩ B) (s₂ := A) (f := f) inter_subset_left
  have hB := sum_sdiff (s₁ := A ∩ B) (s₂ := B) (f := f) inter_subset_right
  rw [sdiff_inter_self_left] at hA
  rw [sdiff_inter_self_right] at hB
  rw [← hA, ← hB]
  have h2 := two_smul_zmod (∑ x ∈ A ∩ B, f x)
  calc ∑ x ∈ A \ B, f x + ∑ x ∈ B \ A, f x
      = (∑ x ∈ A \ B, f x + ∑ x ∈ B \ A, f x) +
          (∑ x ∈ A ∩ B, f x + ∑ x ∈ A ∩ B, f x) := by rw [h2, add_zero]
    _ = _ := by abel

/-- The symmetric difference of two relations is a relation. -/
theorem isRel_symm {A B : Finset Ω} (hA : IsRel fr R A) (hB : IsRel fr R B) :
    IsRel fr R ((A \ B) ∪ (B \ A)) := by
  intro P c
  rw [sum_filter, sum_symm, ← sum_filter, ← sum_filter, hA P c, hB P c, add_zero]

/-! ## The upper bound for the span of a minimal relation -/

section Span

variable (fr R) (T : Finset Ω)

/-- Unknowns: two right values per term. -/
abbrev Idx := (↥T) × Fin 2

/-- The right values at colours `0` and `1`. -/
def vv : Idx T → X := fun i => R i.1.1 (Fin.castSucc i.2)

/-- `x ↦ Σ x_i v_i`. -/
noncomputable def Phi : (Idx T → ZMod 2) →ₗ[ZMod 2] X :=
  ∑ i, (LinearMap.proj i : (Idx T → ZMod 2) →ₗ[ZMod 2] ZMod 2).smulRight (vv R T i)

/-- The coefficients of colour `c` in terms of colours `0, 1`. -/
def coef (c : Fin 3) (j : Fin 2) : ZMod 2 := if c = 2 ∨ c = Fin.castSucc j then 1 else 0

/-- The group relation of the group `g = (P, c)`. -/
def gv (g : Fin 8 × Fin 3) : Idx T → ZMod 2 :=
  fun i => if fr i.1.1 g.2 = g.1 then coef g.2 i.2 else 0

variable {fr R T}

theorem Phi_apply (x : Idx T → ZMod 2) : Phi R T x = ∑ i, x i • vv R T i := by
  simp [Phi]

theorem coef_sum (hRsum : ∀ t, R t 0 + R t 1 + R t 2 = 0) (t : Ω) (c : Fin 3) :
    coef c 0 • R t (Fin.castSucc 0) + coef c 1 • R t (Fin.castSucc 1) = R t c := by
  have h2 := R_two hRsum t
  fin_cases c <;> simp [coef, h2] <;> decide

theorem Phi_gv (hRsum : ∀ t, R t 0 + R t 1 + R t 2 = 0) (hrel : IsRel fr R T)
    (g : Fin 8 × Fin 3) : Phi R T (gv fr T g) = 0 := by
  rw [Phi_apply, Fintype.sum_prod_type]
  have key : ∀ t : ↥T, ∑ j : Fin 2, gv fr T g (t, j) • vv R T (t, j) =
      if fr t.1 g.2 = g.1 then R t.1 g.2 else 0 := by
    intro t
    simp only [Fin.sum_univ_two, gv, vv]
    split_ifs with h
    · exact coef_sum hRsum t.1 g.2
    · simp
  rw [sum_congr rfl (fun t _ => key t)]
  rw [sum_coe_sort T (fun t => if fr t g.2 = g.1 then R t g.2 else 0)]
  rw [← sum_filter]
  exact hrel g.1 g.2

theorem vv_mem_range (i : Idx T) : vv R T i ∈ LinearMap.range (Phi R T) :=
  ⟨Pi.single i 1, by simp [Phi_apply, Pi.single_apply]⟩

theorem span_values_le (hRsum : ∀ t, R t 0 + R t 1 + R t 2 = 0) :
    Submodule.span (ZMod 2) (values R T) ≤ LinearMap.range (Phi R T) := by
  rw [Submodule.span_le]
  rintro x ⟨t, ht, c, rfl⟩
  have h0 : R t 0 ∈ LinearMap.range (Phi R T) := vv_mem_range (⟨t, ht⟩, 0)
  have h1 : R t 1 ∈ LinearMap.range (Phi R T) := vv_mem_range (⟨t, ht⟩, 1)
  fin_cases c
  · exact h0
  · exact h1
  · show R t 2 ∈ _
    rw [R_two hRsum t]
    exact add_mem h0 h1

/-- The group relations of a minimal relation, all but one, are linearly independent. -/
theorem li_gv (hmin : IsMinRel fr R T) {gs : Fin 8 × Fin 3} (hgs : gs ∈ groups fr T) :
    LinearIndependent (ZMod 2) (fun g : ↥((groups fr T).erase gs) => gv fr T g.1) := by
  classical
  rw [Fintype.linearIndependent_iff]
  intro l hl
  let L : Fin 8 × Fin 3 → ZMod 2 := fun g =>
    if h : g ∈ (groups fr T).erase gs then l ⟨g, h⟩ else 0
  have hLS : ∀ g : ↥((groups fr T).erase gs), L g.1 = l g := fun g => by
    simp only [L]; rw [dif_pos g.2]
  have hsum : ∑ g, L g • gv fr T g = 0 := by
    rw [← hl, ← sum_subset (subset_univ ((groups fr T).erase gs))]
    · rw [← sum_coe_sort ((groups fr T).erase gs)]
      exact sum_congr rfl fun g _ => by rw [hLS]
    · intro g _ hg
      simp only [L, dif_neg hg, zero_smul]
  -- the coordinates of the sum
  have hcoord : ∀ t ∈ T, ∀ j : Fin 2, ∑ c : Fin 3, L (fr t c, c) * coef c j = 0 := by
    intro t ht j
    have := congrFun hsum (⟨t, ht⟩, j)
    rw [Finset.sum_apply] at this
    simp only [Pi.smul_apply, smul_eq_mul, Pi.zero_apply, gv] at this
    rw [Fintype.sum_prod_type, sum_comm] at this
    rw [← this]
    refine sum_congr rfl fun c _ => ?_
    simp only [mul_ite, mul_zero]
    rw [sum_ite_eq]
    simp
  have hconst : ∀ t ∈ T, ∀ c, L (fr t c, c) = L (fr t 0, 0) := by
    intro t ht c
    have e0 := hcoord t ht 0
    have e1 := hcoord t ht 1
    simp only [Fin.sum_univ_three, coef] at e0 e1
    simp (config := { decide := true }) at e0 e1
    have a := zmod_two_eq_of_add _ _ e0
    have b := zmod_two_eq_of_add _ _ e1
    fin_cases c
    · rfl
    · exact b.trans a.symm
    · exact a.symm
  -- the terms with value one form a relation
  let T' := T.filter (fun t => L (fr t 0, 0) = 1)
  have hrel' : IsRel fr R T' := by
    intro P c
    by_cases hPc : L (P, c) = 1
    · have : T'.filter (fun t => fr t c = P) = T.filter (fun t => fr t c = P) := by
        ext t
        simp only [T', mem_filter]
        constructor
        · rintro ⟨⟨ht, -⟩, h⟩; exact ⟨ht, h⟩
        · rintro ⟨ht, h⟩
          refine ⟨⟨ht, ?_⟩, h⟩
          rw [← hconst t ht c, h, hPc]
      rw [this]
      exact hmin.1 P c
    · have : T'.filter (fun t => fr t c = P) = ∅ := by
        apply filter_false_of_mem
        intro t ht h
        obtain ⟨ht, h1⟩ := mem_filter.mp ht
        rw [← hconst t ht c, h] at h1
        exact hPc h1
      rw [this, sum_empty]
  have hT'sub : T' ⊆ T := filter_subset _ _
  have hzero : ∀ t ∈ T, L (fr t 0, 0) = 0 := by
    by_cases hne : T'.Nonempty
    · exfalso
      have hTT := hmin.2.2 T' hT'sub hrel' hne
      obtain ⟨⟨t, c⟩, htc, rfl⟩ := mem_image.mp hgs
      have ht : t ∈ T := (mem_product.mp htc).1
      have ht' : t ∈ T' := hTT ▸ ht
      have h1 : L (fr t 0, 0) = 1 := (mem_filter.mp ht').2
      have hgs0 : L (fr t c, c) = 0 := by simp [L]
      rw [hconst t ht c, h1] at hgs0
      exact one_ne_zero hgs0
    · intro t ht
      apply zmod_two_eq_zero_of_ne_one
      intro h1
      exact hne ⟨t, mem_filter.mpr ⟨ht, h1⟩⟩
  intro g
  obtain ⟨⟨t, c⟩, htc, hg⟩ := mem_image.mp (mem_of_mem_erase g.2)
  have ht : t ∈ T := (mem_product.mp htc).1
  rw [← hLS g, ← hg, hconst t ht c, hzero t ht]

/-- **Upper bound (Fable's `j' ≤ 2|T| − ρ(T)` with `ρ(T) = γ − 1`).** -/
theorem finrank_span_add_card_groups_le (hRsum : ∀ t, R t 0 + R t 1 + R t 2 = 0)
    (hmin : IsMinRel fr R T) :
    finrank (ZMod 2) (Submodule.span (ZMod 2) (values R T)) + (groups fr T).card ≤
      2 * T.card + 1 := by
  classical
  obtain ⟨t0, ht0⟩ := hmin.2.1
  have hgs : (fr t0 0, (0 : Fin 3)) ∈ groups fr T :=
    mem_image.mpr ⟨(t0, 0), mem_product.mpr ⟨ht0, mem_univ _⟩, rfl⟩
  have hli := li_gv hmin hgs
  have hspan_le : Submodule.span (ZMod 2)
      (Set.range (fun g : ↥((groups fr T).erase (fr t0 0, 0)) => gv fr T g.1)) ≤
        LinearMap.ker (Phi R T) := by
    rw [Submodule.span_le]
    rintro _ ⟨g, rfl⟩
    exact Phi_gv hRsum hmin.1 g.1
  have h1 := finrank_span_eq_card hli
  have h2 := Submodule.finrank_mono hspan_le
  have h3 := LinearMap.finrank_range_add_finrank_ker (Phi R T)
  have h4 : finrank (ZMod 2) (Idx T → ZMod 2) = 2 * T.card := by
    rw [Module.finrank_fintype_fun_eq_card, Fintype.card_prod, Fintype.card_coe]
    simp [mul_comm]
  have h6 := Submodule.finrank_mono (span_values_le (T := T) hRsum)
  have h7 : Fintype.card ↥((groups fr T).erase (fr t0 0, 0)) = (groups fr T).card - 1 := by
    rw [Fintype.card_coe, card_erase_of_mem hgs]
  have h8 : 1 ≤ (groups fr T).card := card_pos.mpr ⟨_, hgs⟩
  omega

end Span

/-! ## Minimal relations have at least eight terms, and the count -/

/-- Under (L) and (S) every minimal relation has at least eight terms. -/
theorem eight_le_card_of_minRel (hv : ∀ t, Valid (fr t))
    (hRsum : ∀ t, R t 0 + R t 1 + R t 2 = 0) (hRne : ∀ t c, R t c ≠ 0) {T : Finset Ω}
    (hmin : IsMinRel fr R T) (hL : 6 ≤ (lines fr T).card)
    (hS : T.card ≤ finrank (ZMod 2) (Submodule.span (ZMod 2) (values R T))) : 8 ≤ T.card := by
  by_contra h
  push_neg at h
  have hG := groupCond_of_rel hRne hmin.1
  have h1 := card_add_two_le_groups hv hG (by omega) hL
  have h2 := finrank_span_add_card_groups_le hRsum hmin
  omega

/-- **Fable's Satz 3 at `m = 10`, abstract form.** With at most eleven rank-two terms, (L) and
(S), there are no two different nonempty relations. -/
theorem no_two_relations [Fintype Ω] (hΩ : Fintype.card Ω ≤ 11) (hv : ∀ t, Valid (fr t))
    (hRsum : ∀ t, R t 0 + R t 1 + R t 2 = 0) (hRne : ∀ t c, R t c ≠ 0)
    (hL : ∀ T, IsMinRel fr R T → 6 ≤ (lines fr T).card)
    (hS : ∀ T, IsMinRel fr R T →
      T.card ≤ finrank (ZMod 2) (Submodule.span (ZMod 2) (values R T)))
    {T₁ T₂ : Finset Ω} (h₁ : IsRel fr R T₁) (h₂ : IsRel fr R T₂) (hn₁ : T₁.Nonempty)
    (hn₂ : T₂.Nonempty) (hne : T₁ ≠ T₂) : False := by
  have big : ∀ T, IsRel fr R T → T.Nonempty → 8 ≤ T.card := by
    intro T hT hTn
    obtain ⟨T0, hsub, hmin⟩ := exists_minRel hT hTn
    exact (eight_le_card_of_minRel hv hRsum hRne hmin (hL T0 hmin) (hS T0 hmin)).trans
      (card_le_card hsub)
  have hD : ((T₁ \ T₂) ∪ (T₂ \ T₁)).Nonempty := by
    rw [nonempty_iff_ne_empty]
    intro hD
    rw [union_eq_empty, sdiff_eq_empty_iff_subset, sdiff_eq_empty_iff_subset] at hD
    exact hne (Subset.antisymm hD.1 hD.2)
  have b1 := big T₁ h₁ hn₁
  have b2 := big T₂ h₂ hn₂
  have b3 := big _ (isRel_symm h₁ h₂) hD
  rw [card_union_of_disjoint disjoint_sdiff_sdiff] at b3
  have c1 := card_sdiff_add_card_inter T₁ T₂
  have c2 := card_sdiff_add_card_inter T₂ T₁
  have c3 := card_union_add_card_inter T₁ T₂
  have c4 : (T₁ ∪ T₂).card ≤ 11 := (card_le_univ _).trans hΩ
  rw [inter_comm T₂ T₁] at c2
  omega

end Relations

end YangBounds.A10
