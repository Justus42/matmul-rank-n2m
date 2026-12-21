module

public import Mathlib

@[expose] public section

/-! # Profile A for ⟨3,2,9⟩: the finite incidence count behind `D ≠ ⊥` (item 15)

A purely combinatorial statement. There are points `pts` with weights `w P ∈ {1, 2}` of total
weight `17` (the block dimensions), ten lines with an incidence relation `on` and a marking
relation `mk ⊆ on`. The hypotheses of `IncidenceCount` are:

* two distinct lines share at most one point of `pts`;
* a point of weight one is marked by at most one line;
* at most four lines pass through a point;
* two distinct lines meet in some point (not necessarily in `pts`);
* no three points cover all ten lines (the cubic condition: a product of three linear forms
  does not vanish at the ten normals);
* every line is *regular* (exactly three marked points) or *exceptional* (its points have total
  weight eight).

`IncidenceCount.false`: these hypotheses are contradictory. The cases are three or more
exceptional lines (weight at least `24 − 6 = 18 > 17`), exactly two (at most `2 · 3 = 6`
markings outside, eight needed), exactly one (at most `17` markings outside, eighteen needed;
the outside weight `9` is odd) and none (thirty markings, at most `29`, resp. `27` if five points
carry four markings). -/

noncomputable section

namespace YangBounds.Rigid

open Finset

section Incidence

variable {α β : Type*}

open Classical in
/-- The hypotheses of the incidence count. -/
structure IncidenceCount (pts : Finset α) (lines : Finset β) (on mk : β → α → Prop)
    (w : α → ℕ) (pt : α → Prop) : Prop where
  card_lines : #lines = 10
  w_mem : ∀ P ∈ pts, w P = 1 ∨ w P = 2
  sum_w : ∑ P ∈ pts, w P = 17
  pt_pts : ∀ P ∈ pts, pt P
  mk_on : ∀ l P, mk l P → on l P
  two : ∀ l ∈ lines, ∀ l' ∈ lines, l ≠ l' → ∀ P ∈ pts, ∀ P' ∈ pts, P ≠ P' →
    on l P → on l P' → on l' P → on l' P' → False
  one : ∀ P ∈ pts, w P = 1 → ∀ l ∈ lines, ∀ l' ∈ lines, mk l P → mk l' P → l = l'
  four : ∀ P ∈ pts, #{l ∈ lines | on l P} ≤ 4
  meet : ∀ l ∈ lines, ∀ l' ∈ lines, l ≠ l' → ∃ Q, pt Q ∧ on l Q ∧ on l' Q
  cubic : ∀ X₁ X₂ X₃, pt X₁ → pt X₂ → pt X₃ →
    ∃ l ∈ lines, ¬ on l X₁ ∧ ¬ on l X₂ ∧ ¬ on l X₃
  dich : ∀ l ∈ lines, #{P ∈ pts | mk l P} = 3 ∨ ∑ P ∈ pts with on l P, w P = 8

namespace IncidenceCount

variable {pts : Finset α} {lines : Finset β} {on mk : β → α → Prop} {w : α → ℕ}
  {pt : α → Prop}

open Classical

/-- Double counting of incidences. -/
theorem double_count (S : Finset α) (L : Finset β) (R : β → α → Prop)
    [∀ l P, Decidable (R l P)] :
    ∑ l ∈ L, #{P ∈ S | R l P} = ∑ P ∈ S, #{l ∈ L | R l P} := by
  simp only [card_filter]
  exact sum_comm

variable (h : IncidenceCount pts lines on mk w pt)
include h

/-- Two distinct lines share at most one point. -/
theorem card_inter_le_one {l l' : β} (hl : l ∈ lines) (hl' : l' ∈ lines) (hne : l ≠ l')
    (p : α → Prop) [DecidablePred p] (hp : ∀ P, p P → on l P ∧ on l' P) :
    #{P ∈ pts | p P} ≤ 1 := by
  rw [card_le_one]
  intro P hP P' hP'
  rw [mem_filter] at hP hP'
  by_contra hPP
  exact h.two l hl l' hl' hne P hP.1 P' hP'.1 hPP (hp P hP.2).1 (hp P' hP'.2).1 (hp P hP.2).2
    (hp P' hP'.2).2

/-- Two distinct points lie on at most one common line. -/
theorem card_lines_le_one {P P' : α} (hP : P ∈ pts) (hP' : P' ∈ pts) (hne : P ≠ P')
    (q : β → Prop) [DecidablePred q] (hq : ∀ l, q l → on l P ∧ on l P') :
    #{l ∈ lines | q l} ≤ 1 := by
  rw [card_le_one]
  intro l hl l' hl'
  rw [mem_filter] at hl hl'
  by_contra hll
  exact h.two l hl.1 l' hl'.1 hll P hP P' hP' hne (hq l hl.2).1 (hq l hl.2).2 (hq l' hl'.2).1
    (hq l' hl'.2).2

/-- The weight of the common points of two distinct lines is at most two. -/
theorem weight_inter_le_two {l l' : β} (hl : l ∈ lines) (hl' : l' ∈ lines) (hne : l ≠ l') :
    ∑ P ∈ pts, (if on l P ∧ on l' P then w P else 0) ≤ 2 := by
  rw [← sum_filter]
  calc ∑ P ∈ pts with on l P ∧ on l' P, w P ≤ #{P ∈ pts | on l P ∧ on l' P} • 2 := by
        refine sum_le_card_nsmul _ _ _ fun P hP => ?_
        rcases h.w_mem P (mem_filter.mp hP).1 with e | e <;> omega
    _ ≤ 1 • 2 := by
        gcongr
        exact h.card_inter_le_one hl hl' hne (fun P => on l P ∧ on l' P) fun P hP => hP
    _ = 2 := rfl

/-- The number of lines marking a point. -/
abbrev cap (P : α) : ℕ := #{l ∈ lines | mk l P}

/-- The number of lines through a point. -/
abbrev deg (P : α) : ℕ := #{l ∈ lines | on l P}

omit h in
theorem cap_le_deg (hmk : ∀ l P, mk l P → on l P) (P : α) :
    #{l ∈ lines | mk l P} ≤ #{l ∈ lines | on l P} :=
  card_le_card fun l hl => by
    rw [mem_filter] at hl ⊢
    exact ⟨hl.1, hmk l P hl.2⟩

theorem cap_le_one {P : α} (hP : P ∈ pts) (hw : w P = 1) : #{l ∈ lines | mk l P} ≤ 1 := by
  rw [card_le_one]
  intro l hl l' hl'
  rw [mem_filter] at hl hl'
  exact h.one P hP hw l hl.1 l' hl'.1 hl.2 hl'.2

theorem cap_le_four {P : α} (hP : P ∈ pts) : #{l ∈ lines | mk l P} ≤ 4 :=
  (cap_le_deg h.mk_on P).trans (h.four P hP)

/-- `cap P + [w P = 1] ≤ 2 w P`. -/
theorem cap_add_le {P : α} (hP : P ∈ pts) :
    #{l ∈ lines | mk l P} + (if w P = 1 then 1 else 0) ≤ 2 * w P := by
  rcases h.w_mem P hP with e | e
  · have := h.cap_le_one hP e
    have h1 : (if w P = 1 then 1 else 0) = 1 := by simp [e]
    rw [h1]
    omega
  · have := h.cap_le_four hP
    have h0 : (if w P = 1 then 1 else 0) = 0 := by simp [e]
    rw [h0]
    omega

/-- A regular line has at most one marked point on another line. -/
theorem card_mk_on_le_one {l E : β} (hl : l ∈ lines) (hE : E ∈ lines) (hne : l ≠ E) :
    #{P ∈ pts | mk l P ∧ on E P} ≤ 1 :=
  h.card_inter_le_one hl hE hne (fun P => mk l P ∧ on E P) fun P hP => ⟨h.mk_on l P hP.1, hP.2⟩

/-! ### Three or more exceptional lines -/

theorem not_three_exc {E₁ E₂ E₃ : β} (h₁ : E₁ ∈ lines) (h₂ : E₂ ∈ lines) (h₃ : E₃ ∈ lines)
    (h12 : E₁ ≠ E₂) (h13 : E₁ ≠ E₃) (h23 : E₂ ≠ E₃)
    (e₁ : ∑ P ∈ pts with on E₁ P, w P = 8) (e₂ : ∑ P ∈ pts with on E₂ P, w P = 8)
    (e₃ : ∑ P ∈ pts with on E₃ P, w P = 8) : False := by
  rw [sum_filter] at e₁ e₂ e₃
  have i12 := h.weight_inter_le_two h₁ h₂ h12
  have i13 := h.weight_inter_le_two h₁ h₃ h13
  have i23 := h.weight_inter_le_two h₂ h₃ h23
  have key : ∑ P ∈ pts, ((if on E₁ P then w P else 0) + (if on E₂ P then w P else 0) +
      (if on E₃ P then w P else 0)) ≤
      ∑ P ∈ pts, (w P + (if on E₁ P ∧ on E₂ P then w P else 0) +
        (if on E₁ P ∧ on E₃ P then w P else 0) + (if on E₂ P ∧ on E₃ P then w P else 0)) := by
    refine sum_le_sum fun P _ => ?_
    by_cases a : on E₁ P <;> by_cases b : on E₂ P <;> by_cases c : on E₃ P <;> simp [a, b, c]
  simp only [sum_add_distrib, e₁, e₂, e₃, h.sum_w] at key
  omega

/-! ### Exactly two exceptional lines -/

theorem not_two_exc {E₁ E₂ : β} (h₁ : E₁ ∈ lines) (h₂ : E₂ ∈ lines) (h12 : E₁ ≠ E₂)
    (e₁ : ∑ P ∈ pts with on E₁ P, w P = 8) (e₂ : ∑ P ∈ pts with on E₂ P, w P = 8)
    (Rg : Finset β) (hRg : Rg ⊆ lines) (hcard : #Rg = 8) (hE : ∀ l ∈ Rg, l ≠ E₁ ∧ l ≠ E₂)
    (hreg : ∀ l ∈ Rg, #{P ∈ pts | mk l P} = 3) : False := by
  set o : α → Prop := fun P => ¬ on E₁ P ∧ ¬ on E₂ P with ho
  rw [sum_filter] at e₁ e₂
  have i12 := h.weight_inter_le_two h₁ h₂ h12
  -- the outside weight is at most three
  have hout : ∑ P ∈ pts, (if o P then w P else 0) ≤ 3 := by
    have key : ∑ P ∈ pts, ((if on E₁ P then w P else 0) + (if on E₂ P then w P else 0) +
        (if o P then w P else 0)) ≤
        ∑ P ∈ pts, (w P + (if on E₁ P ∧ on E₂ P then w P else 0)) := by
      refine sum_le_sum fun P _ => ?_
      by_cases a : on E₁ P <;> by_cases b : on E₂ P <;> simp [ho, a, b]
    simp only [sum_add_distrib, e₁, e₂, h.sum_w] at key
    omega
  -- every regular line has a marked point outside
  have hline : ∀ l ∈ Rg, 1 ≤ #{P ∈ pts | mk l P ∧ o P} := by
    intro l hl
    have a1 := h.card_mk_on_le_one (hRg hl) h₁ (hE l hl).1
    have a2 := h.card_mk_on_le_one (hRg hl) h₂ (hE l hl).2
    have h3 := hreg l hl
    have key : #{P ∈ pts | mk l P} ≤ #{P ∈ pts | mk l P ∧ on E₁ P} +
        #{P ∈ pts | mk l P ∧ on E₂ P} + #{P ∈ pts | mk l P ∧ o P} := by
      simp only [card_filter, ← sum_add_distrib]
      refine sum_le_sum fun P _ => ?_
      by_cases m : mk l P <;> by_cases a : on E₁ P <;> by_cases b : on E₂ P <;> simp [ho, m, a, b]
    omega
  have hsum : 8 ≤ ∑ l ∈ Rg, #{P ∈ pts | mk l P ∧ o P} := by
    calc 8 = ∑ l ∈ Rg, 1 := by rw [sum_const, hcard, smul_eq_mul, mul_one]
      _ ≤ _ := sum_le_sum hline
  rw [double_count] at hsum
  have hcap : ∑ P ∈ pts, #{l ∈ Rg | mk l P ∧ o P} ≤ ∑ P ∈ pts, 2 * (if o P then w P else 0) := by
    refine sum_le_sum fun P hP => ?_
    by_cases hoP : o P
    · have c1 : #{l ∈ Rg | mk l P ∧ o P} ≤ #{l ∈ lines | mk l P} :=
        card_le_card fun l hl => by
          rw [mem_filter] at hl ⊢
          exact ⟨hRg hl.1, hl.2.1⟩
      have c2 := h.cap_add_le hP
      have e1 : (if o P then w P else 0) = w P := by simp [hoP]
      rw [e1]
      split_ifs at c2 <;> omega
    · have : #{l ∈ Rg | mk l P ∧ o P} = 0 := by
        rw [card_eq_zero, filter_eq_empty_iff]
        exact fun l _ hl => hoP hl.2
      rw [this]
      exact Nat.zero_le _
  rw [← mul_sum] at hcap
  omega

/-! ### Exactly one exceptional line -/

theorem not_one_exc {E : β} (hE : E ∈ lines) (e : ∑ P ∈ pts with on E P, w P = 8)
    (Rg : Finset β) (hRg : Rg ⊆ lines) (hcard : #Rg = 9) (hne : ∀ l ∈ Rg, l ≠ E)
    (hreg : ∀ l ∈ Rg, #{P ∈ pts | mk l P} = 3) : False := by
  rw [sum_filter] at e
  have hout : ∑ P ∈ pts, (if ¬ on E P then w P else 0) = 9 := by
    have key : ∑ P ∈ pts, ((if on E P then w P else 0) + (if ¬ on E P then w P else 0)) =
        ∑ P ∈ pts, w P :=
      sum_congr rfl fun P _ => by by_cases a : on E P <;> simp [a]
    rw [sum_add_distrib, e, h.sum_w] at key
    omega
  have hline : ∀ l ∈ Rg, 2 ≤ #{P ∈ pts | mk l P ∧ ¬ on E P} := by
    intro l hl
    have a1 := h.card_mk_on_le_one (hRg hl) hE (hne l hl)
    have h3 := hreg l hl
    have key : #{P ∈ pts | mk l P} ≤ #{P ∈ pts | mk l P ∧ on E P} +
        #{P ∈ pts | mk l P ∧ ¬ on E P} := by
      simp only [card_filter, ← sum_add_distrib]
      refine sum_le_sum fun P _ => ?_
      by_cases m : mk l P <;> by_cases a : on E P <;> simp [m, a]
    omega
  have hsum : 18 ≤ ∑ l ∈ Rg, #{P ∈ pts | mk l P ∧ ¬ on E P} := by
    calc 18 = ∑ l ∈ Rg, 2 := by rw [sum_const, hcard, smul_eq_mul]
      _ ≤ _ := sum_le_sum hline
  rw [double_count] at hsum
  -- `cap + [w = 1] ≤ 2 w` outside `E`
  have hcap : ∑ P ∈ pts, #{l ∈ Rg | mk l P ∧ ¬ on E P} +
      ∑ P ∈ pts, (if ¬ on E P ∧ w P = 1 then 1 else 0) ≤
      ∑ P ∈ pts, 2 * (if ¬ on E P then w P else 0) := by
    rw [← sum_add_distrib]
    refine sum_le_sum fun P hP => ?_
    by_cases hoP : on E P
    · simp [hoP]
    · have c1 : #{l ∈ Rg | mk l P ∧ ¬ on E P} ≤ #{l ∈ lines | mk l P} :=
        card_le_card fun l hl => by
          rw [mem_filter] at hl ⊢
          exact ⟨hRg hl.1, hl.2.1⟩
      have c2 := h.cap_add_le hP
      have e1 : (if ¬ on E P then w P else 0) = w P := by simp [hoP]
      have e2 : (if ¬ on E P ∧ w P = 1 then 1 else 0) = (if w P = 1 then 1 else 0) := by
        simp [hoP]
      rw [e1, e2]
      omega
  -- parity: `w + [w = 1] = 2`
  have hpar : ∑ P ∈ pts, (if ¬ on E P then w P else 0) +
      ∑ P ∈ pts, (if ¬ on E P ∧ w P = 1 then 1 else 0) =
      2 * ∑ P ∈ pts, (if ¬ on E P then 1 else 0) := by
    rw [← sum_add_distrib, mul_sum]
    refine sum_congr rfl fun P hP => ?_
    rcases h.w_mem P hP with e1 | e1 <;> by_cases a : on E P <;> simp [a, e1]
  rw [← mul_sum, hout] at hcap
  rw [hout] at hpar
  omega

/-! ### No exceptional line: points with four markings -/

/-- A point with four markings has four lines through it, all marking it, and weight two. -/
theorem four_props {P : α} (hP : P ∈ pts) (h4 : #{l ∈ lines | mk l P} = 4) :
    #{l ∈ lines | on l P} = 4 ∧ (∀ l ∈ lines, on l P → mk l P) ∧ w P = 2 := by
  have hle := cap_le_deg h.mk_on (lines := lines) P
  have hd := h.four P hP
  have hdeg : #{l ∈ lines | on l P} = 4 := by omega
  refine ⟨hdeg, fun l hl hon => ?_, ?_⟩
  · have hsub : ({l ∈ lines | mk l P} : Finset β) ⊆ {l ∈ lines | on l P} := fun l hl => by
      rw [mem_filter] at hl ⊢
      exact ⟨hl.1, h.mk_on l P hl.2⟩
    have heq := eq_of_subset_of_card_le hsub (by omega)
    have : l ∈ ({l ∈ lines | on l P} : Finset β) := mem_filter.mpr ⟨hl, hon⟩
    rw [← heq] at this
    exact (mem_filter.mp this).2
  · rcases h.w_mem P hP with e | e
    · have := h.cap_le_one hP e
      omega
    · exact e

/-- Two points of degree four are joined by a line. -/
theorem join {P P' : α} (hP : P ∈ pts) (hP' : P' ∈ pts)
    (d : #{l ∈ lines | on l P} = 4) (d' : #{l ∈ lines | on l P'} = 4) :
    ∃ l ∈ lines, on l P ∧ on l P' := by
  by_contra hno
  simp only [not_exists, not_and] at hno
  have hB : #{l ∈ lines | ¬ on l P ∧ ¬ on l P'} = 2 := by
    have key : #{l ∈ lines | on l P} + #{l ∈ lines | on l P'} +
        #{l ∈ lines | ¬ on l P ∧ ¬ on l P'} = #lines := by
      rw [card_eq_sum_ones lines]
      simp only [card_filter, ← sum_add_distrib]
      refine sum_congr rfl fun l hl => ?_
      by_cases a : on l P <;> by_cases b : on l P' <;> simp [a, b]
      exact hno l hl a b
    rw [d, d', h.card_lines] at key
    omega
  obtain ⟨l₁, l₂, hl12, hB⟩ := card_eq_two.mp hB
  have m₁ : l₁ ∈ ({l ∈ lines | ¬ on l P ∧ ¬ on l P'} : Finset β) := hB ▸ mem_insert_self _ _
  have m₂ : l₂ ∈ ({l ∈ lines | ¬ on l P ∧ ¬ on l P'} : Finset β) :=
    hB ▸ mem_insert_of_mem (mem_singleton_self _)
  obtain ⟨Q, hQ, hQ₁, hQ₂⟩ := h.meet l₁ (mem_filter.mp m₁).1 l₂ (mem_filter.mp m₂).1 hl12
  obtain ⟨l, hl, n1, n2, n3⟩ := h.cubic P P' Q (h.pt_pts P hP) (h.pt_pts P' hP') hQ
  have : l ∈ ({l ∈ lines | ¬ on l P ∧ ¬ on l P'} : Finset β) := mem_filter.mpr ⟨hl, n1, n2⟩
  rw [hB, mem_insert, mem_singleton] at this
  rcases this with rfl | rfl
  · exact n3 hQ₁
  · exact n3 hQ₂

/-- No three distinct points of degree four lie on a common line. -/
theorem not_collinear {P₁ P₂ P₃ : α} (h₁ : P₁ ∈ pts) (h₂ : P₂ ∈ pts) (h₃ : P₃ ∈ pts)
    (h12 : P₁ ≠ P₂) (h13 : P₁ ≠ P₃) (h23 : P₂ ≠ P₃)
    (d₁ : #{l ∈ lines | on l P₁} = 4) (d₂ : #{l ∈ lines | on l P₂} = 4)
    (d₃ : #{l ∈ lines | on l P₃} = 4) {l₀ : β} (hl₀ : l₀ ∈ lines)
    (o₁ : on l₀ P₁) (o₂ : on l₀ P₂) (o₃ : on l₀ P₃) : False := by
  have pair : ∀ {A B : α}, A ∈ pts → B ∈ pts → A ≠ B → on l₀ A → on l₀ B →
      #{l ∈ lines | on l A ∧ on l B} = 1 := by
    intro A B hA hB hAB oA oB
    have le := h.card_lines_le_one hA hB hAB (fun l => on l A ∧ on l B) fun l hl => hl
    have ge : 1 ≤ #{l ∈ lines | on l A ∧ on l B} :=
      card_pos.mpr ⟨l₀, mem_filter.mpr ⟨hl₀, oA, oB⟩⟩
    omega
  have c12 := pair h₁ h₂ h12 o₁ o₂
  have c13 := pair h₁ h₃ h13 o₁ o₃
  have c23 := pair h₂ h₃ h23 o₂ o₃
  have c123 : #{l ∈ lines | on l P₁ ∧ on l P₂ ∧ on l P₃} = 1 := by
    have le : #{l ∈ lines | on l P₁ ∧ on l P₂ ∧ on l P₃} ≤ #{l ∈ lines | on l P₁ ∧ on l P₂} :=
      card_le_card fun l hl => by
        rw [mem_filter] at hl ⊢
        exact ⟨hl.1, hl.2.1, hl.2.2.1⟩
    have ge : 1 ≤ #{l ∈ lines | on l P₁ ∧ on l P₂ ∧ on l P₃} :=
      card_pos.mpr ⟨l₀, mem_filter.mpr ⟨hl₀, o₁, o₂, o₃⟩⟩
    omega
  have key : #{l ∈ lines | on l P₁ ∨ on l P₂ ∨ on l P₃} + #{l ∈ lines | on l P₁ ∧ on l P₂} +
      #{l ∈ lines | on l P₁ ∧ on l P₃} + #{l ∈ lines | on l P₂ ∧ on l P₃} =
      #{l ∈ lines | on l P₁} + #{l ∈ lines | on l P₂} + #{l ∈ lines | on l P₃} +
      #{l ∈ lines | on l P₁ ∧ on l P₂ ∧ on l P₃} := by
    simp only [card_filter, ← sum_add_distrib]
    refine sum_congr rfl fun l _ => ?_
    by_cases a : on l P₁ <;> by_cases b : on l P₂ <;> by_cases c : on l P₃ <;> simp [a, b, c]
  rw [c12, c13, c23, c123, d₁, d₂, d₃] at key
  have hall : ({l ∈ lines | on l P₁ ∨ on l P₂ ∨ on l P₃} : Finset β) = lines :=
    eq_of_subset_of_card_le (filter_subset _ _) (by rw [h.card_lines]; omega)
  obtain ⟨l, hl, n1, n2, n3⟩ :=
    h.cubic P₁ P₂ P₃ (h.pt_pts P₁ h₁) (h.pt_pts P₂ h₂) (h.pt_pts P₃ h₃)
  rw [← hall, mem_filter] at hl
  rcases hl.2 with a | a | a
  · exact n1 a
  · exact n2 a
  · exact n3 a

/-- At most five points have degree four. -/
theorem card_deg_four_le (S : Finset α) (hS : S ⊆ pts)
    (hd : ∀ P ∈ S, #{l ∈ lines | on l P} = 4) : #S ≤ 5 := by
  by_contra hlt
  rw [not_le] at hlt
  obtain ⟨P, hP⟩ : S.Nonempty := card_pos.mp (by omega)
  have : Nonempty β := by
    obtain ⟨l, -⟩ : lines.Nonempty := card_pos.mp (by rw [h.card_lines]; omega)
    exact ⟨l⟩
  have hjoin : ∀ Q ∈ S.erase P, ∃ l ∈ lines, on l P ∧ on l Q := by
    intro Q hQ
    have hQ' := mem_erase.mp hQ
    exact h.join (hS hP) (hS hQ'.2) (hd P hP) (hd Q hQ'.2)
  choose! g hg using hjoin
  have hmaps : ∀ Q ∈ S.erase P, g Q ∈ ({l ∈ lines | on l P} : Finset β) := fun Q hQ =>
    mem_filter.mpr ⟨(hg Q hQ).1, (hg Q hQ).2.1⟩
  have hinj : Set.InjOn g (S.erase P : Set α) := by
    intro Q hQ Q' hQ' hgg
    by_contra hne
    have hQ1 := mem_erase.mp hQ
    have hQ2 := mem_erase.mp hQ'
    have a := hg Q hQ
    have b := hg Q' hQ'
    rw [← hgg] at b
    exact h.not_collinear (hS hP) (hS hQ1.2) (hS hQ2.2) (Ne.symm hQ1.1) (Ne.symm hQ2.1) hne
      (hd P hP) (hd Q hQ1.2) (hd Q' hQ2.2) a.1 a.2.1 a.2.2 b.2.2
  have hc := card_le_card_of_injOn g hmaps hinj
  rw [card_erase_of_mem hP, hd P hP] at hc
  omega

/-- If five points have degree four, every other point lies on at most two lines. -/
theorem deg_le_two_of_five (S : Finset α) (hS : S ⊆ pts)
    (hd : ∀ P ∈ S, #{l ∈ lines | on l P} = 4) (h5 : #S = 5) {R : α} (hR : R ∈ pts)
    (hRS : R ∉ S) : #{l ∈ lines | on l R} ≤ 2 := by
  -- every line carries at most two points of `S`
  have hle2 : ∀ l ∈ lines, #{P ∈ S | on l P} ≤ 2 := by
    intro l hl
    by_contra hlt
    rw [not_le] at hlt
    obtain ⟨A, hA, B, hB, C, hC, hAB, hAC, hBC⟩ := two_lt_card.mp hlt
    rw [mem_filter] at hA hB hC
    exact h.not_collinear (hS hA.1) (hS hB.1) (hS hC.1) hAB hAC hBC (hd A hA.1) (hd B hB.1)
      (hd C hC.1) hl hA.2 hB.2 hC.2
  -- hence exactly two
  have htot : ∑ l ∈ lines, #{P ∈ S | on l P} = 20 := by
    rw [double_count, sum_congr rfl hd, sum_const, h5, smul_eq_mul]
  have heq2 : ∀ l ∈ lines, #{P ∈ S | on l P} = 2 := by
    intro l hl
    by_contra hne
    have hlt : ∑ l ∈ lines, #{P ∈ S | on l P} < ∑ l ∈ lines, 2 :=
      sum_lt_sum hle2 ⟨l, hl, lt_of_le_of_ne (hle2 l hl) hne⟩
    rw [htot, sum_const, h.card_lines, smul_eq_mul] at hlt
    omega
  by_contra hlt
  rw [not_le] at hlt
  obtain ⟨l₁, hl₁, l₂, hl₂, l₃, hl₃, h12, h13, h23⟩ := two_lt_card.mp hlt
  rw [mem_filter] at hl₁ hl₂ hl₃
  have disj : ∀ {l l' : β}, l ∈ lines → l' ∈ lines → l ≠ l' → on l R → on l' R →
      Disjoint ({P ∈ S | on l P} : Finset α) {P ∈ S | on l' P} := by
    intro l l' hl hl' hll' oR oR'
    rw [disjoint_left]
    intro P hP hP'
    rw [mem_filter] at hP hP'
    have hPR : P ≠ R := fun e => hRS (e ▸ hP.1)
    exact h.two l hl l' hl' hll' P (hS hP.1) R hR hPR hP.2 oR hP'.2 oR'
  have hsub : ({P ∈ S | on l₁ P} ∪ {P ∈ S | on l₂ P} ∪ {P ∈ S | on l₃ P} : Finset α) ⊆ S := by
    intro P hP
    simp only [mem_union, mem_filter] at hP
    rcases hP with (hP | hP) | hP <;> exact hP.1
  have hc := card_le_card hsub
  rw [card_union_of_disjoint, card_union_of_disjoint (disj hl₁.1 hl₂.1 h12 hl₁.2 hl₂.2),
    heq2 l₁ hl₁.1, heq2 l₂ hl₂.1, heq2 l₃ hl₃.1, h5] at hc
  · omega
  · exact disjoint_union_left.mpr ⟨disj hl₁.1 hl₃.1 h13 hl₁.2 hl₃.2,
      disj hl₂.1 hl₃.1 h23 hl₂.2 hl₃.2⟩

theorem not_zero_exc (hreg : ∀ l ∈ lines, #{P ∈ pts | mk l P} = 3) : False := by
  set S : Finset α := {P ∈ pts | #{l ∈ lines | mk l P} = 4} with hSdef
  have hS : S ⊆ pts := filter_subset _ _
  have hSprops : ∀ P ∈ S, #{l ∈ lines | on l P} = 4 ∧ (∀ l ∈ lines, on l P → mk l P) ∧
      w P = 2 := fun P hP => h.four_props (mem_filter.mp hP).1 (mem_filter.mp hP).2
  -- thirty markings
  have h30 : ∑ P ∈ pts, #{l ∈ lines | mk l P} = 30 := by
    rw [← double_count, sum_congr rfl hreg, sum_const, h.card_lines, smul_eq_mul]
  -- at least nine points
  have hcard : 9 ≤ #pts := by
    have : ∑ P ∈ pts, w P ≤ ∑ P ∈ pts, 2 :=
      sum_le_sum fun P hP => by rcases h.w_mem P hP with e | e <;> omega
    rw [h.sum_w, sum_const, smul_eq_mul] at this
    omega
  -- `cap ≤ 2 w - 1 + [P ∈ S]`
  have hbound : ∑ P ∈ pts, #{l ∈ lines | mk l P} + ∑ P ∈ pts, 1 ≤
      ∑ P ∈ pts, 2 * w P + ∑ P ∈ pts, (if P ∈ S then 1 else 0) := by
    rw [← sum_add_distrib, ← sum_add_distrib]
    refine sum_le_sum fun P hP => ?_
    have c4 := h.cap_le_four hP
    rcases h.w_mem P hP with e | e
    · have := h.cap_le_one hP e
      split_ifs <;> omega
    · by_cases hPS : P ∈ S
      · simp only [hPS, ite_true]
        omega
      · have : #{l ∈ lines | mk l P} ≠ 4 := fun e4 => hPS (mem_filter.mpr ⟨hP, e4⟩)
        simp only [hPS, ite_false]
        omega
  have hSsum : ∑ P ∈ pts, (if P ∈ S then 1 else 0) = #S := by
    rw [← sum_filter, filter_mem_eq_inter, inter_eq_right.mpr hS, card_eq_sum_ones]
  rw [h30, ← mul_sum, h.sum_w, hSsum, ← card_eq_sum_ones] at hbound
  have hS5 := h.card_deg_four_le S hS fun P hP => (hSprops P hP).1
  have h5 : #S = 5 := by omega
  -- with five such points: `cap ≤ w + 2 [P ∈ S]`
  have hbound' : ∑ P ∈ pts, #{l ∈ lines | mk l P} ≤
      ∑ P ∈ pts, w P + ∑ P ∈ pts, 2 * (if P ∈ S then 1 else 0) := by
    rw [← sum_add_distrib]
    refine sum_le_sum fun P hP => ?_
    by_cases hPS : P ∈ S
    · have := (hSprops P hPS).2.2
      have e4 := (mem_filter.mp hPS).2
      simp only [hPS, ite_true]
      omega
    · simp only [hPS, ite_false, mul_zero, add_zero]
      rcases h.w_mem P hP with e | e
      · have := h.cap_le_one hP e
        omega
      · have hd2 := h.deg_le_two_of_five S hS (fun P hP => (hSprops P hP).1) h5 hP hPS
        have := cap_le_deg h.mk_on (lines := lines) P
        omega
  rw [h30, h.sum_w, ← mul_sum, hSsum, h5] at hbound'
  omega

/-- **The incidence count is contradictory.** -/
theorem false : False := by
  set Ex : Finset β := {l ∈ lines | #{P ∈ pts | mk l P} ≠ 3} with hEx
  have hexc : ∀ l ∈ Ex, l ∈ lines ∧ ∑ P ∈ pts with on l P, w P = 8 := by
    intro l hl
    rw [mem_filter] at hl
    exact ⟨hl.1, (h.dich l hl.1).resolve_left hl.2⟩
  have hreg : ∀ l ∈ lines, l ∉ Ex → #{P ∈ pts | mk l P} = 3 := by
    intro l hl hlE
    by_contra hne
    exact hlE (mem_filter.mpr ⟨hl, hne⟩)
  have hEsub : Ex ⊆ lines := filter_subset _ _
  have hRg : #(lines \ Ex) = 10 - #Ex := by rw [card_sdiff_of_subset hEsub, h.card_lines]
  have hRreg : ∀ l ∈ lines \ Ex, #{P ∈ pts | mk l P} = 3 := fun l hl =>
    hreg l (mem_sdiff.mp hl).1 (mem_sdiff.mp hl).2
  rcases lt_trichotomy #Ex 2 with hlt | heq | hgt
  · interval_cases hc : #Ex
    · -- no exceptional line
      refine h.not_zero_exc fun l hl => hreg l hl ?_
      rw [card_eq_zero] at hc
      rw [hc]
      exact Finset.notMem_empty l
    · -- one exceptional line
      obtain ⟨E, hE⟩ := card_eq_one.mp hc
      have hEm : E ∈ Ex := hE ▸ mem_singleton_self E
      refine h.not_one_exc (hexc E hEm).1 (hexc E hEm).2 (lines \ Ex) sdiff_subset
        (by rw [hRg]) (fun l hl e => (mem_sdiff.mp hl).2 (e ▸ hEm)) hRreg
  · -- two exceptional lines
    obtain ⟨E₁, E₂, h12, hE⟩ := card_eq_two.mp heq
    have m₁ : E₁ ∈ Ex := hE ▸ mem_insert_self _ _
    have m₂ : E₂ ∈ Ex := hE ▸ mem_insert_of_mem (mem_singleton_self _)
    refine h.not_two_exc (hexc E₁ m₁).1 (hexc E₂ m₂).1 h12 (hexc E₁ m₁).2 (hexc E₂ m₂).2
      (lines \ Ex) sdiff_subset (by rw [hRg, heq]) (fun l hl => ⟨fun e => (mem_sdiff.mp hl).2
        (e ▸ m₁), fun e => (mem_sdiff.mp hl).2 (e ▸ m₂)⟩) hRreg
  · -- three or more
    obtain ⟨E₁, h₁, E₂, h₂, E₃, h₃, h12, h13, h23⟩ := two_lt_card.mp hgt
    exact h.not_three_exc (hexc E₁ h₁).1 (hexc E₂ h₂).1 (hexc E₃ h₃).1 h12 h13 h23
      (hexc E₁ h₁).2 (hexc E₂ h₂).2 (hexc E₃ h₃).2

end IncidenceCount

end Incidence

end YangBounds.Rigid

#print axioms YangBounds.Rigid.IncidenceCount.double_count
#print axioms YangBounds.Rigid.IncidenceCount.false
