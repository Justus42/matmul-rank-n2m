module

public import Mathlib

@[expose] public section

/-! # Small relations among rank-two terms over `F₂` (Fable's Satz 2, the part needed at `m = 10`)

Außerhalb der Stufen, ungeprüft, kein Status.

Prose source: `erkundung/a10-a12/fable-beweisarchitektur.md`, §5 (Lemma R2 (G), (L), Lemma R3 (S),
Satz 2 and its table), with the precision of
`erkundung/a10-a12/antigravity-gegenlesung-beweisarchitektur.md`, Teil 1, item 4.

**Encoding.** A point of the Fano plane is a nonzero element of `Fin 8`; its three bits are the
coordinates in `F₂³`, and the sum of points is `^^^`. The seven lines are `Fin 7`, the line `n`
consists of the points `pt n 0, pt n 1, pt n 2`. A *frame* is a map `f : Fin 3 → Fin 8` from the
three colours to the three points of a line (`Valid f`); `lineOf f` is its line.

**Combinatorial statement (`card_add_two_le_groups`).** Let `T` be a finite set of terms with
frames. Assume

* `|T| ≤ 7`;
* (L) the frames of `T` lie on at least six different lines;
* (G) no group has exactly one term: for every term `t` and colour `c` some other term has the
  same point at colour `c`.

Then the number `γ` of groups (pairs `(point, colour)` that occur) is at least `|T| + 2`.

Fable's table shows more (no relation with at most eight terms passes (L), (G), (S)); at `m = 10`
only `|T| ≤ 7` is needed, see `A10Tail.lean`. The proof is by hand, following the case split of
the table: if every line carries at most one term, every point has a single colour and at least six
lines are rainbow, which no 3-colouring of the Fano plane allows (`rainbow_le`, at most four). If a
line `N` carries two terms, then `|T| = 7`, exactly one line `N₀` is missed, and both points of `N`
off `N₀` carry two colours (`not_mono_end`); this gives `γ ≥ 9`. All facts about the Fano plane are
checked by `decide +kernel` on the encoding. -/

namespace YangBounds.A10

open Finset

/-! ## The encoded Fano plane -/

/-- The three points of line `n`. -/
def pt : Fin 7 → Fin 3 → Fin 8 :=
  ![![1, 2, 3], ![1, 4, 5], ![1, 6, 7], ![2, 4, 6], ![2, 5, 7], ![3, 4, 7], ![3, 5, 6]]

/-- The line through two different nonzero points (value `0` elsewhere). -/
def lineIdx : Fin 8 → Fin 8 → Fin 7 :=
  ![![0, 0, 0, 0, 0, 0, 0, 0], ![0, 0, 0, 0, 1, 1, 2, 2], ![0, 0, 0, 0, 3, 4, 3, 4],
    ![0, 0, 0, 0, 5, 6, 6, 5], ![0, 1, 3, 5, 0, 1, 3, 5], ![0, 1, 4, 6, 1, 0, 6, 4],
    ![0, 2, 3, 6, 3, 6, 0, 2], ![0, 2, 4, 5, 5, 4, 2, 0]]

/-- Incidence of point `X` and line `n`. -/
def OnL (n : Fin 7) (X : Fin 8) : Prop := X = pt n 0 ∨ X = pt n 1 ∨ X = pt n 2

instance : DecidableRel OnL := fun n X => by unfold OnL; infer_instance

/-- A frame: colours `0, 1, 2` go to two different nonzero points and their sum. -/
def Valid (f : Fin 3 → Fin 8) : Prop := f 0 ≠ 0 ∧ f 1 ≠ 0 ∧ f 0 ≠ f 1 ∧ f 2 = f 0 ^^^ f 1

instance : DecidablePred Valid := fun f => by unfold Valid; infer_instance

/-- The line of a frame. -/
def lineOf (f : Fin 3 → Fin 8) : Fin 7 := lineIdx (f 0) (f 1)

/-- The three points of line `n` have three different colours under `χ`. -/
def Rainbow (χ : Fin 8 → Fin 3) (n : Fin 7) : Prop :=
  χ (pt n 0) ≠ χ (pt n 1) ∧ χ (pt n 0) ≠ χ (pt n 2) ∧ χ (pt n 1) ≠ χ (pt n 2)

instance (χ : Fin 8 → Fin 3) : DecidablePred (Rainbow χ) := fun n => by
  unfold Rainbow; infer_instance

/-- The multiplicities of the lines when `N` is doubled and `N₀` is missed. -/
def wt (N0 N n : Fin 7) : ℕ := if n = N then 2 else if n = N0 then 0 else 1

/-- For two different lines `N₀, N`: the meet `Q` and the two other points `P, R` of `N`. -/
def Ptab : Fin 7 → Fin 7 → Fin 8 :=
  ![![0, 4, 6, 4, 5, 4, 5], ![2, 0, 6, 2, 2, 3, 3], ![2, 4, 0, 2, 2, 3, 3],
    ![1, 1, 1, 0, 5, 3, 3], ![1, 1, 1, 4, 0, 3, 3], ![1, 1, 1, 2, 2, 0, 5],
    ![1, 1, 1, 2, 2, 4, 0]]

def Qtab : Fin 7 → Fin 7 → Fin 8 :=
  ![![0, 1, 1, 2, 2, 3, 3], ![1, 0, 1, 4, 5, 4, 5], ![1, 1, 0, 6, 7, 7, 6],
    ![2, 4, 6, 0, 2, 4, 6], ![2, 5, 7, 2, 0, 7, 5], ![3, 4, 7, 4, 7, 0, 3],
    ![3, 5, 6, 6, 5, 3, 0]]

def Rtab : Fin 7 → Fin 7 → Fin 8 :=
  ![![0, 5, 7, 6, 7, 7, 6], ![3, 0, 7, 6, 7, 7, 6], ![3, 5, 0, 4, 5, 4, 5],
    ![3, 5, 7, 0, 7, 7, 5], ![3, 4, 6, 6, 0, 4, 6], ![2, 5, 6, 6, 5, 0, 6],
    ![2, 4, 7, 4, 7, 7, 0]]

/-- For two different lines `N₀, N` with meet `Q`: the third line `M` through `Q`, and its two
points `u, v` other than `Q`. -/
def Mtab : Fin 7 → Fin 7 → Fin 7 :=
  ![![0, 2, 1, 4, 3, 6, 5], ![2, 0, 0, 5, 6, 3, 4], ![1, 0, 0, 6, 5, 4, 3],
    ![4, 5, 6, 0, 0, 1, 2], ![3, 6, 5, 0, 0, 2, 1], ![6, 3, 4, 1, 2, 0, 0],
    ![5, 4, 3, 2, 1, 0, 0]]

def Utab : Fin 7 → Fin 7 → Fin 8 :=
  ![![0, 6, 4, 5, 4, 5, 4], ![6, 0, 2, 3, 3, 2, 2], ![4, 2, 0, 3, 3, 2, 2],
    ![5, 3, 3, 0, 1, 1, 1], ![4, 3, 3, 1, 0, 1, 1], ![5, 2, 2, 1, 1, 0, 1],
    ![4, 2, 2, 1, 1, 1, 0]]

def Vtab : Fin 7 → Fin 7 → Fin 8 :=
  ![![0, 7, 5, 7, 6, 6, 7], ![7, 0, 3, 7, 6, 6, 7], ![5, 3, 0, 5, 4, 5, 4],
    ![7, 7, 5, 0, 3, 5, 7], ![6, 6, 4, 3, 0, 6, 4], ![6, 6, 5, 5, 6, 0, 2],
    ![7, 7, 4, 7, 4, 2, 0]]

/-- A line other than `N₀` and `N` that misses `R`. -/
def AvoidL (N0 N : Fin 7) (R : Fin 8) (L : Fin 7) : Prop := L ≠ N0 ∧ L ≠ N ∧ ¬OnL L R

instance (N0 N : Fin 7) (R : Fin 8) : DecidablePred (AvoidL N0 N R) := fun L => by
  unfold AvoidL; infer_instance

/-- `N₀ ≠ N`, `P, R` the two points of `N` off `N₀`, `Q` the meet. -/
def Prem (N0 N : Fin 7) (P Q R : Fin 8) : Prop :=
  N0 ≠ N ∧ OnL N P ∧ ¬OnL N0 P ∧ OnL N R ∧ ¬OnL N0 R ∧ P ≠ R ∧ OnL N Q ∧ OnL N0 Q

instance (N0 N : Fin 7) (P Q R : Fin 8) : Decidable (Prem N0 N P Q R) := by
  unfold Prem; infer_instance

/-- The configuration used against a single colour at `P`. -/
def Concl (N0 N : Fin 7) (P Q R : Fin 8) : Prop :=
  AvoidL N0 N R (Mtab N0 N) ∧ AvoidL N0 N R (lineIdx P (Utab N0 N)) ∧
    AvoidL N0 N R (lineIdx P (Vtab N0 N)) ∧ OnL (Mtab N0 N) Q ∧ OnL (Mtab N0 N) (Utab N0 N) ∧
    OnL (Mtab N0 N) (Vtab N0 N) ∧ Utab N0 N ≠ Vtab N0 N ∧ Utab N0 N ≠ Q ∧ Vtab N0 N ≠ Q ∧
    OnL (lineIdx P (Utab N0 N)) P ∧ OnL (lineIdx P (Utab N0 N)) (Utab N0 N) ∧
    OnL (lineIdx P (Vtab N0 N)) P ∧ OnL (lineIdx P (Vtab N0 N)) (Vtab N0 N) ∧
    Utab N0 N ≠ P ∧ Vtab N0 N ≠ P

instance (N0 N : Fin 7) (P Q R : Fin 8) : Decidable (Concl N0 N P Q R) := by
  unfold Concl; infer_instance

/-- The ends of `N` off `N₀`. -/
def Ends (N0 N : Fin 7) : Prop :=
  N0 ≠ N → Prem N0 N (Ptab N0 N) (Qtab N0 N) (Rtab N0 N) ∧
    ∀ X : Fin 8, OnL N X → ¬OnL N0 X → X = Ptab N0 N ∨ X = Rtab N0 N

instance (N0 N : Fin 7) : Decidable (Ends N0 N) := by unfold Ends; infer_instance

/-- The point count used for the single-colour points. -/
def WCount (N0 N : Fin 7) (X : Fin 8) : Prop :=
  N0 ≠ N → X ≠ 0 → ¬(OnL N X ∧ ¬OnL N0 X) →
    ∑ n ∈ univ.filter (fun n => OnL n X), wt N0 N n ≤ 3

instance (N0 N : Fin 7) (X : Fin 8) : Decidable (WCount N0 N X) := by
  unfold WCount; infer_instance

/-- The lower bound for the group count. -/
def lb (P R X : Fin 8) : ℕ := if X = 0 then 0 else if X = P ∨ X = R then 2 else 1

/-! ## Facts checked by `decide +kernel` -/

set_option maxRecDepth 100000 in
theorem onL_lineOf : ∀ f : Fin 3 → Fin 8, Valid f → ∀ c, OnL (lineOf f) (f c) := by
  decide +kernel

set_option maxRecDepth 100000 in
theorem onL_lineOf_iff : ∀ f : Fin 3 → Fin 8, Valid f → ∀ X, OnL (lineOf f) X → ∃ c, f c = X := by
  decide +kernel

set_option maxRecDepth 100000 in
theorem valid_inj : ∀ f : Fin 3 → Fin 8, Valid f → ∀ c c', f c = f c' → c = c' := by
  decide +kernel

set_option maxRecDepth 100000 in
theorem valid_ne_zero : ∀ f : Fin 3 → Fin 8, Valid f → ∀ c, f c ≠ 0 := by
  decide +kernel

theorem onL_ne_zero : ∀ n X, OnL n X → X ≠ 0 := by decide +kernel

theorem pt_onL : ∀ n i, OnL n (pt n i) := by decide +kernel

theorem pt_inj : ∀ n i j, pt n i = pt n j → i = j := by decide +kernel

theorem lines_through_le : ∀ X : Fin 8, (univ.filter (fun n => OnL n X)).card ≤ 3 := by
  decide +kernel

theorem cover : ∀ N0 : Fin 7, ∀ X : Fin 8, X ≠ 0 → ∃ n, n ≠ N0 ∧ OnL n X := by decide +kernel

set_option maxRecDepth 100000 in
theorem rainbow_le : ∀ χ : Fin 8 → Fin 3, (univ.filter (Rainbow χ)).card ≤ 4 := by
  decide +kernel

set_option maxRecDepth 100000 in
theorem geo : ∀ N0 N : Fin 7, ∀ P Q R : Fin 8, Prem N0 N P Q R → Concl N0 N P Q R := by
  decide +kernel

set_option maxRecDepth 100000 in
theorem ends : ∀ N0 N : Fin 7, Ends N0 N := by decide +kernel

set_option maxRecDepth 100000 in
theorem wcount : ∀ N0 N : Fin 7, ∀ X : Fin 8, WCount N0 N X := by decide +kernel

theorem lb_sum : ∀ P R : Fin 8, P ≠ 0 → R ≠ 0 → P ≠ R → ∑ X, lb P R X = 9 := by decide +kernel

theorem k4 (a b c d : Fin 3) (h1 : a ≠ b) (h2 : a ≠ c) (h3 : a ≠ d) (h4 : b ≠ c) (h5 : b ≠ d)
    (h6 : c ≠ d) : False := by
  omega

theorem prem_swap {N0 N : Fin 7} {P Q R : Fin 8} (h : Prem N0 N P Q R) : Prem N0 N R Q P := by
  obtain ⟨h1, h2, h3, h4, h5, h6, h7, h8⟩ := h
  exact ⟨h1, h4, h5, h2, h3, Ne.symm h6, h7, h8⟩

theorem rainbow_pair {χ : Fin 8 → Fin 3} {n : Fin 7} {a b : Fin 8} (h : Rainbow χ n)
    (ha : OnL n a) (hb : OnL n b) (hab : a ≠ b) : χ a ≠ χ b := by
  obtain ⟨h01, h02, h12⟩ := h
  rcases ha with rfl | rfl | rfl <;> rcases hb with rfl | rfl | rfl <;>
    first | exact absurd rfl hab | assumption | exact Ne.symm ‹_›

/-- A frame whose colours are read off by `χ` spans a rainbow line. -/
theorem rainbow_of_frame {χ : Fin 8 → Fin 3} {f : Fin 3 → Fin 8} (hf : Valid f)
    (hχ : ∀ c, χ (f c) = c) : Rainbow χ (lineOf f) := by
  have key : ∀ i j, i ≠ j → χ (pt (lineOf f) i) ≠ χ (pt (lineOf f) j) := by
    intro i j hij
    obtain ⟨ci, hci⟩ := onL_lineOf_iff f hf _ (pt_onL _ i)
    obtain ⟨cj, hcj⟩ := onL_lineOf_iff f hf _ (pt_onL _ j)
    rw [← hci, ← hcj, hχ, hχ]
    intro hc
    subst hc
    exact hij (pt_inj _ _ _ (hci.symm.trans hcj))
  exact ⟨key 0 1 (by decide), key 0 2 (by decide), key 1 2 (by decide)⟩

/-! ## Terms with frames -/

section Terms

variable {Ω : Type*} [DecidableEq Ω] (fr : Ω → Fin 3 → Fin 8) (T : Finset Ω)

/-- The lines met by `T`. -/
def lines : Finset (Fin 7) := T.image (fun t => lineOf (fr t))

/-- The terms of `T` on line `n`. -/
def onLine (n : Fin 7) : Finset Ω := T.filter (fun t => lineOf (fr t) = n)

/-- The terms of `T` through point `X`. -/
def star (X : Fin 8) : Finset Ω := T.filter (fun t => OnL (lineOf (fr t)) X)

/-- The groups: the pairs `(point, colour)` that occur in `T`. -/
def groups : Finset (Fin 8 × Fin 3) := (T ×ˢ univ).image (fun p => (fr p.1 p.2, p.2))

/-- All terms through `X` have the same colour there. -/
def Mono (X : Fin 8) : Prop := ∃ c0, ∀ t ∈ T, ∀ c, fr t c = X → c = c0

/-- (G): no group with exactly one term. -/
def GroupCond : Prop := ∀ t ∈ T, ∀ c, ∃ t' ∈ T, t' ≠ t ∧ fr t' c = fr t c

variable {fr T}

theorem mem_star_of {hv : ∀ t, Valid (fr t)} {t : Ω} (ht : t ∈ T) {c : Fin 3} {X : Fin 8}
    (h : fr t c = X) : t ∈ star fr T X := by
  rw [star, mem_filter]
  exact ⟨ht, h ▸ onL_lineOf _ (hv t) c⟩

/-- At most three terms through `X` and (G): a single colour at `X`. -/
theorem mono_of_star_le (hv : ∀ t, Valid (fr t)) (hG : GroupCond fr T) (X : Fin 8)
    (h : (star fr T X).card ≤ 3) : Mono fr T X := by
  by_contra hM
  simp only [Mono, not_exists, not_forall] at hM
  obtain ⟨t1, ht1, c1, h1, -⟩ := hM 0
  obtain ⟨t2, ht2, c2, h2, hc⟩ := hM c1
  obtain ⟨t1', ht1', hne1, h1'⟩ := hG t1 ht1 c1
  obtain ⟨t2', ht2', hne2, h2'⟩ := hG t2 ht2 c2
  rw [h1] at h1'
  rw [h2] at h2'
  have uniq : ∀ {s : Ω} {a b : Fin 3}, fr s a = X → fr s b = X → a = b := fun ha hb =>
    valid_inj _ (hv _) _ _ (ha.trans hb.symm)
  have d12 : t1 ≠ t2 := by rintro rfl; exact hc (uniq h2 h1)
  have d12' : t1 ≠ t2' := by rintro rfl; exact hc (uniq h2' h1)
  have d1'2 : t1' ≠ t2 := by rintro rfl; exact hc (uniq h2 h1')
  have d1'2' : t1' ≠ t2' := by rintro rfl; exact hc (uniq h2' h1')
  have hsub : ({t1, t1', t2, t2'} : Finset Ω) ⊆ star fr T X := by
    intro s hs
    simp only [mem_insert, mem_singleton] at hs
    rcases hs with rfl | rfl | rfl | rfl
    · exact mem_star_of (hv := hv) ht1 h1
    · exact mem_star_of (hv := hv) ht1' h1'
    · exact mem_star_of (hv := hv) ht2 h2
    · exact mem_star_of (hv := hv) ht2' h2'
  have hcard : ({t1, t1', t2, t2'} : Finset Ω).card = 4 := by
    rw [card_insert_of_notMem, card_insert_of_notMem, card_pair hne2.symm]
    · simp only [mem_insert, mem_singleton, not_or]; exact ⟨d1'2, d1'2'⟩
    · simp only [mem_insert, mem_singleton, not_or]; exact ⟨Ne.symm hne1, d12, d12'⟩
  have := card_le_card hsub
  omega

/-- Counting the terms through `X` line by line. -/
theorem card_star (X : Fin 8) :
    (star fr T X).card = ∑ n ∈ univ.filter (fun n => OnL n X), (onLine fr T n).card := by
  rw [card_eq_sum_card_fiberwise (f := fun t => lineOf (fr t))
    (t := univ.filter (fun n => OnL n X))]
  · refine sum_congr rfl fun n hn => ?_
    rw [mem_filter] at hn
    congr 1
    ext t
    simp only [star, onLine, mem_filter]
    constructor
    · rintro ⟨⟨h1, -⟩, h2⟩; exact ⟨h1, h2⟩
    · rintro ⟨h1, h2⟩; exact ⟨⟨h1, h2 ▸ hn.2⟩, h2⟩
  · intro t ht
    simp only [star, coe_filter, Set.mem_setOf_eq, mem_univ, true_and] at ht ⊢
    exact ht.2

/-- Counting the terms line by line. -/
theorem card_eq_sum_onLine : T.card = ∑ n, (onLine fr T n).card := by
  rw [card_eq_sum_card_fiberwise (f := fun t => lineOf (fr t)) (t := univ)
    (fun _ _ => mem_univ _)]
  rfl

theorem mem_lines_iff (n : Fin 7) : n ∈ lines fr T ↔ 0 < (onLine fr T n).card := by
  rw [lines, mem_image, card_pos]
  constructor
  · rintro ⟨t, ht, rfl⟩; exact ⟨t, by simp [onLine, ht]⟩
  · rintro ⟨t, ht⟩; simp only [onLine, mem_filter] at ht; exact ⟨t, ht⟩

/-- In a single-colour point the colour of every term there is read off by `χ`. -/
noncomputable def chi (X : Fin 8) : Fin 3 := by
  classical
  exact if h : Mono fr T X then h.choose else 0

theorem chi_spec {X : Fin 8} (h : Mono fr T X) {t : Ω} (ht : t ∈ T) {c : Fin 3}
    (hc : fr t c = X) : chi (fr := fr) (T := T) X = c := by
  classical
  have := h.choose_spec t ht c hc
  simp only [chi, dite_eq_left_iff, h, not_true_eq_false, IsEmpty.forall_iff, dif_pos]
  exact this.symm

/-- A term all of whose points are single-coloured gives a rainbow line for `χ`. -/
theorem rainbow_of_term (hv : ∀ t, Valid (fr t)) {s : Ω} (hs : s ∈ T)
    (hm : ∀ c, Mono fr T (fr s c)) : Rainbow (chi (fr := fr) (T := T)) (lineOf (fr s)) :=
  rainbow_of_frame (hv s) fun c => chi_spec (hm c) hs rfl

/-! ### Every line carries at most one term -/

theorem simple_case (hv : ∀ t, Valid (fr t)) (hG : GroupCond fr T)
    (hL : 6 ≤ (lines fr T).card) (h1 : ∀ n, (onLine fr T n).card ≤ 1) : False := by
  have hmono : ∀ X, Mono fr T X := by
    intro X
    apply mono_of_star_le hv hG
    rw [card_star]
    calc ∑ n ∈ univ.filter (fun n => OnL n X), (onLine fr T n).card
        ≤ ∑ n ∈ univ.filter (fun n => OnL n X), 1 := sum_le_sum fun n _ => h1 n
      _ = (univ.filter (fun n => OnL n X)).card := by simp
      _ ≤ 3 := lines_through_le X
  have hsub : lines fr T ⊆ univ.filter (Rainbow (chi (fr := fr) (T := T))) := by
    intro n hn
    obtain ⟨s, hs, rfl⟩ := mem_image.mp hn
    rw [mem_filter]
    exact ⟨mem_univ _, rainbow_of_term hv hs fun c => hmono _⟩
  have := card_le_card hsub
  have := rainbow_le (chi (fr := fr) (T := T))
  omega

/-! ### One line carries two terms -/

/-- With the multiplicities `wt N₀ N`, the ends `P, R` of `N` carry two colours. -/
theorem not_mono_end (hv : ∀ t, Valid (fr t)) {N0 N : Fin 7} {P Q R : Fin 8}
    (hP : Prem N0 N P Q R) (hw : ∀ n, (onLine fr T n).card = wt N0 N n)
    (hmono : ∀ X, X ≠ 0 → ¬(OnL N X ∧ ¬OnL N0 X) → Mono fr T X)
    (hends : ∀ X, OnL N X → ¬OnL N0 X → X = P ∨ X = R) : ¬Mono fr T P := by
  intro hMP
  obtain ⟨hNN, hNP, hN0P, hNR, hN0R, hPR, hNQ, hN0Q⟩ := hP
  -- every point other than `R` has a single colour
  have hall : ∀ X, X ≠ R → Mono fr T X := by
    intro X hXR
    by_cases h0 : X = 0
    · subst h0
      exact ⟨0, fun t _ c hc => absurd hc (valid_ne_zero _ (hv t) c)⟩
    by_cases hX : OnL N X ∧ ¬OnL N0 X
    · rcases hends X hX.1 hX.2 with rfl | rfl
      · exact hMP
      · exact absurd rfl hXR
    · exact hmono X h0 hX
  -- a line avoiding `N₀`, `N` and `R` is rainbow
  have hrain : ∀ L, AvoidL N0 N R L → Rainbow (chi (fr := fr) (T := T)) L := by
    rintro L ⟨hL0, hLN, hLR⟩
    have hpos : 0 < (onLine fr T L).card := by
      rw [hw]; simp [wt, hLN, hL0]
    obtain ⟨s, hs⟩ := card_pos.mp hpos
    simp only [onLine, mem_filter] at hs
    rw [← hs.2]
    refine rainbow_of_term hv hs.1 fun c => hall _ ?_
    intro hcR
    exact hLR (hs.2 ▸ hcR ▸ onL_lineOf _ (hv s) c)
  -- `χ P ≠ χ Q`, read off a term on `N`
  have hPQ : chi (fr := fr) (T := T) P ≠ chi (fr := fr) (T := T) Q := by
    have hpos : 0 < (onLine fr T N).card := by rw [hw]; simp [wt]
    obtain ⟨a, ha⟩ := card_pos.mp hpos
    simp only [onLine, mem_filter] at ha
    obtain ⟨c1, hc1⟩ := onL_lineOf_iff _ (hv a) P (ha.2 ▸ hNP)
    obtain ⟨c2, hc2⟩ := onL_lineOf_iff _ (hv a) Q (ha.2 ▸ hNQ)
    have hQR : Q ≠ R := by rintro rfl; exact hN0R hN0Q
    rw [chi_spec hMP ha.1 hc1, chi_spec (hall Q hQR) ha.1 hc2]
    rintro rfl
    rw [hc1] at hc2
    exact hN0P (hc2 ▸ hN0Q)
  obtain ⟨hM, hLu, hLv, hMQ, hMu, hMv, huv, huQ, hvQ, hLuP, hLuu, hLvP, hLvv, huP, hvP⟩ :=
    geo N0 N P Q R ⟨hNN, hNP, hN0P, hNR, hN0R, hPR, hNQ, hN0Q⟩
  exact k4 _ _ _ _ hPQ (rainbow_pair (hrain _ hLu) hLuP hLuu (Ne.symm huP))
    (rainbow_pair (hrain _ hLv) hLvP hLvv (Ne.symm hvP))
    (rainbow_pair (hrain _ hM) hMQ hMu (Ne.symm huQ))
    (rainbow_pair (hrain _ hM) hMQ hMv (Ne.symm hvQ))
    (rainbow_pair (hrain _ hM) hMu hMv huv)

/-- A covered point that is not single-coloured carries two groups. -/
theorem two_le_fiber_of_not_mono {X : Fin 8} (hX : ¬Mono fr T X) :
    2 ≤ ((groups fr T).filter (fun g => g.1 = X)).card := by
  simp only [Mono, not_exists, not_forall] at hX
  obtain ⟨t1, ht1, c1, h1, -⟩ := hX 0
  obtain ⟨t2, ht2, c2, h2, hc⟩ := hX c1
  have hsub : ({(X, c1), (X, c2)} : Finset (Fin 8 × Fin 3)) ⊆
      (groups fr T).filter (fun g => g.1 = X) := by
    intro g hg
    simp only [mem_insert, mem_singleton] at hg
    rcases hg with rfl | rfl
    · exact mem_filter.mpr ⟨mem_image.mpr ⟨(t1, c1), mem_product.mpr ⟨ht1, mem_univ _⟩,
        by simp [h1]⟩, rfl⟩
    · exact mem_filter.mpr ⟨mem_image.mpr ⟨(t2, c2), mem_product.mpr ⟨ht2, mem_univ _⟩,
        by simp [h2]⟩, rfl⟩
  have hcard : ({(X, c1), (X, c2)} : Finset (Fin 8 × Fin 3)).card = 2 := by
    rw [card_pair]; intro h; exact hc (Prod.ext_iff.mp h).2.symm
  have := card_le_card hsub
  omega

theorem one_le_fiber {X : Fin 8} {t : Ω} (ht : t ∈ T) {c : Fin 3} (h : fr t c = X) :
    1 ≤ ((groups fr T).filter (fun g => g.1 = X)).card := by
  apply card_pos.mpr
  exact ⟨(X, c), mem_filter.mpr ⟨mem_image.mpr ⟨(t, c), mem_product.mpr ⟨ht, mem_univ _⟩,
    by simp [h]⟩, rfl⟩⟩

/-- The lower bound for the line multiplicities when `N` carries two terms. -/
def gW (L : Finset (Fin 7)) (N n : Fin 7) : ℕ := (if n ∈ L then 1 else 0) + if n = N then 1 else 0

theorem double_case (hv : ∀ t, Valid (fr t)) (hG : GroupCond fr T) (hT : T.card ≤ 7)
    (hL : 6 ≤ (lines fr T).card) {N : Fin 7} (hN : 2 ≤ (onLine fr T N).card) :
    T.card + 2 ≤ (groups fr T).card := by
  classical
  -- the multiplicities
  have hNl : N ∈ lines fr T := (mem_lines_iff N).mpr (by omega)
  have hge : ∀ n ∈ (univ : Finset (Fin 7)), gW (lines fr T) N n ≤ (onLine fr T n).card := by
    intro n _
    by_cases hn : n = N
    · rw [hn]; simp only [gW, hNl, ite_true]; omega
    · by_cases hl : n ∈ lines fr T
      · have := (mem_lines_iff n).mp hl
        simp only [gW, hl, hn, ite_true, ite_false]; omega
      · simp [gW, hl, hn]
  have hsumg : ∑ n, gW (lines fr T) N n = (lines fr T).card + 1 := by
    have hf : (univ.filter (fun n => n ∈ lines fr T)) = lines fr T := by ext; simp
    simp only [gW, sum_add_distrib, sum_boole, sum_ite_eq', mem_univ, ite_true, hf]
    simp [filter_eq']
  have hT' := card_eq_sum_onLine (fr := fr) (T := T)
  have hle := sum_le_sum hge
  have hsum_eq : ∑ n, gW (lines fr T) N n = ∑ n, (onLine fr T n).card := by omega
  have heq : ∀ n, gW (lines fr T) N n = (onLine fr T n).card := fun n =>
    (sum_eq_sum_iff_of_le hge).mp hsum_eq n (mem_univ n)
  have hT7 : T.card = 7 := by omega
  have hL6 : (lines fr T).card = 6 := by omega
  -- the missed line
  have hcomp : (univ \ lines fr T).card = 1 := by
    rw [card_univ_sdiff]; simp [hL6]
  obtain ⟨N0, hN0⟩ := card_eq_one.mp hcomp
  have hlines : ∀ n, n ∈ lines fr T ↔ n ≠ N0 := by
    intro n
    constructor
    · intro hn hn0
      have : n ∈ univ \ lines fr T := by rw [hN0]; simp [hn0]
      exact (mem_sdiff.mp this).2 hn
    · intro hn
      by_contra hn'
      have : n ∈ univ \ lines fr T := mem_sdiff.mpr ⟨mem_univ _, hn'⟩
      rw [hN0, mem_singleton] at this
      exact hn this
  have hNN : N0 ≠ N := by
    intro h
    have : N ∈ lines fr T := (mem_lines_iff N).mpr (by omega)
    exact (hlines N).mp this h.symm
  have hw : ∀ n, (onLine fr T n).card = wt N0 N n := by
    intro n
    rw [← heq n]
    simp only [gW, wt, hlines]
    by_cases hn : n = N
    · subst hn; simp [Ne.symm hNN]
    · by_cases hn0 : n = N0
      · subst hn0; simp [hn]
      · simp [hn, hn0]
  -- single colours away from the ends of `N`
  have hmono : ∀ X, X ≠ 0 → ¬(OnL N X ∧ ¬OnL N0 X) → Mono fr T X := by
    intro X hX0 hX
    apply mono_of_star_le hv hG
    rw [card_star]
    simp_rw [hw]
    exact wcount N0 N X hNN hX0 hX
  obtain ⟨hPrem, hends⟩ := ends N0 N hNN
  have hnP := not_mono_end hv hPrem hw hmono hends
  have hnR := not_mono_end hv (prem_swap hPrem) hw hmono
    (fun X h1 h2 => (hends X h1 h2).symm)
  -- the group count
  have hcov : ∀ X, X ≠ 0 → ∃ t ∈ T, ∃ c, fr t c = X := by
    intro X hX
    obtain ⟨n, hn0, hn⟩ := cover N0 X hX
    have hpos : 0 < (onLine fr T n).card := (mem_lines_iff n).mp ((hlines n).mpr hn0)
    obtain ⟨s, hs⟩ := card_pos.mp hpos
    simp only [onLine, mem_filter] at hs
    obtain ⟨c, hc⟩ := onL_lineOf_iff _ (hv s) X (hs.2 ▸ hn)
    exact ⟨s, hs.1, c, hc⟩
  obtain ⟨-, hNP, -, hNR, -, hPR, -, -⟩ := hPrem
  have hP0 := onL_ne_zero _ _ hNP
  have hR0 := onL_ne_zero _ _ hNR
  have hfib : ∀ X ∈ (univ : Finset (Fin 8)),
      lb (Ptab N0 N) (Rtab N0 N) X ≤ ((groups fr T).filter (fun g => g.1 = X)).card := by
    intro X _
    simp only [lb]
    by_cases hX : X = 0
    · simp [hX]
    · simp only [hX, ite_false]
      by_cases hPRX : X = Ptab N0 N ∨ X = Rtab N0 N
      · simp only [hPRX, ite_true]
        rcases hPRX with rfl | rfl
        · exact two_le_fiber_of_not_mono hnP
        · exact two_le_fiber_of_not_mono hnR
      · simp only [hPRX, ite_false]
        obtain ⟨t, ht, c, hc⟩ := hcov X hX
        exact one_le_fiber ht hc
  have hgc : (groups fr T).card =
      ∑ X, ((groups fr T).filter (fun g => g.1 = X)).card :=
    card_eq_sum_card_fiberwise (fun _ _ => mem_univ _)
  have := sum_le_sum hfib
  rw [lb_sum _ _ hP0 hR0 hPR] at this
  omega

/-- **Combinatorial core.** At most seven terms on at least six lines with (G) have at least
`|T| + 2` groups. -/
theorem card_add_two_le_groups (hv : ∀ t, Valid (fr t)) (hG : GroupCond fr T)
    (hT : T.card ≤ 7) (hL : 6 ≤ (lines fr T).card) : T.card + 2 ≤ (groups fr T).card := by
  by_cases h1 : ∀ n, (onLine fr T n).card ≤ 1
  · exact (simple_case hv hG hL h1).elim
  · push_neg at h1
    obtain ⟨N, hN⟩ := h1
    exact double_case hv hG hT hL hN

end Terms

end YangBounds.A10
