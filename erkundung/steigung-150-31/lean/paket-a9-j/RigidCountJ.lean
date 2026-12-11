module

public import YangBounds.RigidSupportI
public import YangBounds.RigidLineJ

@[expose] public section

/-! # Profile A for ⟨3,2,9⟩: nondefective exceptional lines and their count (item 22, finite part)

A line `t ∈ Ω` is a *nondefective exception* if `U_L ≤ X_L` and `j_L > 5`
(`Exceptional`). This is the second alternative of `nondefective_line` (package H), stated
without the generator `k₀`: by `UL_le_XL_iff` (package H), `U_L ≤ X_L` is the condition
`s = 0` of `G0`. Then `dim X_L = 8` (`finrank_XL_of_exceptional`).

`eN` is the number of nondefective exceptions. Three of them would need
`3 · 8 − 3 · 2 = 18 > 17` block dimensions (`eN_le_two`). The count weights every block point
`P` with `w P = dim G P`, so that a common point of two lines is counted with its block
dimension: `Σ_{L_i} w = 8`, `Σ_{L_i ∩ L_j} w ≤ 2` (at most one common point, `w ≤ 2`), and
`Σ_{L₁ ∪ L₂ ∪ L₃} w ≤ Σ_Y w = 17`. -/

noncomputable section

namespace YangBounds.Rigid

open S4BedingterAusschluss K327 Fam Fam3 Module
open Slope Slope.Brent
open Matrix Finset

universe u

local notation "H" => S8.f0N

/-! ## Weighted inclusion–exclusion -/

section Weights

variable {α : Type*} [DecidableEq α]

/-- `Σ_A + Σ_B + Σ_C ≤ Σ_{A∪B∪C} + Σ_{A∩B} + Σ_{A∩C} + Σ_{B∩C}` for weights in `ℕ`. -/
theorem sum_three_le (w : α → ℕ) (A B C : Finset α) :
    ∑ P ∈ A, w P + ∑ P ∈ B, w P + ∑ P ∈ C, w P ≤
      ∑ P ∈ A ∪ B ∪ C, w P + ∑ P ∈ A ∩ B, w P + ∑ P ∈ A ∩ C, w P + ∑ P ∈ B ∩ C, w P := by
  have h1 := Finset.sum_union_inter (s₁ := A) (s₂ := B) (f := w)
  have h2 := Finset.sum_union_inter (s₁ := A ∪ B) (s₂ := C) (f := w)
  have h3 := Finset.sum_union_inter (s₁ := A ∩ C) (s₂ := B ∩ C) (f := w)
  rw [Finset.union_inter_distrib_right] at h2
  omega

end Weights

/-! ## Exceptional lines -/

section Nine

variable {k : Type u} [Field k]
variable {alg : BilinearAlgorithm k 3 2 9 44} {M : BilinearAlgorithm (RatFunc k) 3 2 9 44}

local notation "F" => RatFunc k

variable {f : Fin 3 → H M}

variable [CharP k 2]

/-- A nondefective exceptional line: `t ∈ Ω`, `U_L ≤ X_L` and `j_L > 5`. -/
def Exceptional (hA : CaseA alg M) (hf : DiagWitness M f) (t : Fin 44) : Prop :=
  t ∈ Om M ∧ UL hA hf t ≤ XL M f t ∧ 5 < jL M f t

open Classical in
/-- The set of nondefective exceptional lines. -/
def excSet (hA : CaseA alg M) (hf : DiagWitness M f) : Finset (Fin 44) :=
  (Om M).filter (Exceptional hA hf)

/-- `e_N`, the number of nondefective exceptional lines. -/
def eN (hA : CaseA alg M) (hf : DiagWitness M f) : ℕ := (excSet hA hf).card

theorem mem_excSet (hA : CaseA alg M) (hf : DiagWitness M f) {t : Fin 44} :
    t ∈ excSet hA hf ↔ Exceptional hA hf t := by
  classical
  simp only [excSet, Finset.mem_filter]
  exact ⟨fun h => h.2, fun h => ⟨h.1, h⟩⟩

theorem finrank_XL_of_exceptional (hA : CaseA alg M) (hf : DiagWitness M f) {t : Fin 44}
    (h : Exceptional hA hf t) : finrank F (XL M f t) = 8 := by
  rcases classify_line hA hf h.1 h.2.1 with h' | h'
  · have := h'.2.2
    have := h.2.2
    omega
  · exact h'.1

/-- An exceptional line in `G0` form: a nondefective line (`s = 0`) that is not regular. -/
theorem exceptional_of_G0At (hA : CaseA alg M) (hf : DiagWitness M f) {k₀ : rowSpace F}
    {t : Fin 44} (ht : t ∈ Om M) (h : G0At hA hf k₀ t 0) (hreg : ¬ Regular hA hf t) :
    Exceptional hA hf t := by
  rcases regular_or_exceptional hA hf ht h with h' | h'
  · exact absurd h' hreg
  · exact ⟨ht, (nondefective_line hA hf ht h).1, h'.2⟩

/-- The block weight `w P = dim G P`. -/
abbrev wt (M : BilinearAlgorithm (RatFunc k) 3 2 9 44) (f : Fin 3 → H M) (P : Fin 3 → F) : ℕ :=
  finrank F (Gsp M f P)

theorem sum_wt_exceptional (hA : CaseA alg M) (hf : DiagWitness M f) {t : Fin 44}
    (h : Exceptional hA hf t) : ∑ P ∈ ptsL M t, wt M f P = 8 := by
  rw [← finrank_XL_eq_sum hA hf t, finrank_XL_of_exceptional hA hf h]

open Classical in
/-- Two distinct lines of `Ω` share at most one block point. -/
theorem card_ptsL_inter_le_one (hA : CaseA alg M) (hf : DiagWitness M f) {t t' : Fin 44}
    (ht : t ∈ Om M) (ht' : t' ∈ Om M) (hne : t ≠ t') :
    (ptsL M t ∩ ptsL M t').card ≤ 1 := by
  rw [Finset.card_le_one]
  intro P hP P' hP'
  rw [Finset.mem_inter, mem_ptsL, mem_ptsL] at hP hP'
  by_contra hPP
  exact two_lines_two_points hA hf ht ht' hne hP.1.1 hP'.1.1 hPP hP.1.2 hP'.1.2 hP.2.2 hP'.2.2

open Classical in
theorem sum_wt_inter_le_two (hA : CaseA alg M) (hf : DiagWitness M f) {t t' : Fin 44}
    (ht : t ∈ Om M) (ht' : t' ∈ Om M) (hne : t ≠ t') :
    ∑ P ∈ ptsL M t ∩ ptsL M t', wt M f P ≤ 2 := by
  have hc := card_ptsL_inter_le_one hA hf ht ht' hne
  have hb : ∀ P ∈ ptsL M t ∩ ptsL M t', wt M f P ≤ 2 := fun P hP =>
    (Gsp_props hA hf (mem_ptsL.mp (Finset.mem_inter.mp hP).1).1).2.2
  calc ∑ P ∈ ptsL M t ∩ ptsL M t', wt M f P ≤ (ptsL M t ∩ ptsL M t').card * 2 := by
        simpa using Finset.sum_le_card_nsmul _ _ 2 hb
    _ ≤ 1 * 2 := Nat.mul_le_mul_right 2 hc
    _ = 2 := rfl

open Classical in
theorem sum_wt_union_le (hA : CaseA alg M) (hf : DiagWitness M f) (t₁ t₂ t₃ : Fin 44) :
    ∑ P ∈ ptsL M t₁ ∪ ptsL M t₂ ∪ ptsL M t₃, wt M f P ≤ 17 := by
  classical
  rw [← sum_weights hA hf]
  refine Finset.sum_le_sum_of_subset fun P hP => ?_
  simp only [Finset.mem_union] at hP
  rcases hP with (hP | hP) | hP <;> exact (mem_ptsL.mp hP).1

/-- **No three nondefective exceptions:** `3 · 8 − 3 · 2 = 18 > 17`. -/
theorem not_three_exceptional (hA : CaseA alg M) (hf : DiagWitness M f) {t₁ t₂ t₃ : Fin 44}
    (h₁ : Exceptional hA hf t₁) (h₂ : Exceptional hA hf t₂) (h₃ : Exceptional hA hf t₃)
    (h12 : t₁ ≠ t₂) (h13 : t₁ ≠ t₃) (h23 : t₂ ≠ t₃) : False := by
  classical
  have key := sum_three_le (wt M f) (ptsL M t₁) (ptsL M t₂) (ptsL M t₃)
  rw [sum_wt_exceptional hA hf h₁, sum_wt_exceptional hA hf h₂,
    sum_wt_exceptional hA hf h₃] at key
  have u := sum_wt_union_le hA hf t₁ t₂ t₃
  have i12 := sum_wt_inter_le_two hA hf h₁.1 h₂.1 h12
  have i13 := sum_wt_inter_le_two hA hf h₁.1 h₃.1 h13
  have i23 := sum_wt_inter_le_two hA hf h₂.1 h₃.1 h23
  omega

/-- `e_N ≤ 2`. -/
theorem eN_le_two (hA : CaseA alg M) (hf : DiagWitness M f) : eN hA hf ≤ 2 := by
  by_contra h
  push Not at h
  obtain ⟨a, ha, b, hb, c, hc, hab, hac, hbc⟩ := Finset.two_lt_card.mp h
  rw [mem_excSet] at ha hb hc
  exact not_three_exceptional hA hf ha hb hc hab hac hbc

end Nine

#print axioms sum_three_le
#print axioms mem_excSet
#print axioms finrank_XL_of_exceptional
#print axioms exceptional_of_G0At
#print axioms sum_wt_exceptional
#print axioms card_ptsL_inter_le_one
#print axioms sum_wt_inter_le_two
#print axioms sum_wt_union_le
#print axioms not_three_exceptional
#print axioms eN_le_two

end YangBounds.Rigid
