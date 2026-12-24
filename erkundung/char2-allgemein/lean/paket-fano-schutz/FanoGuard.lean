module

public import YangBounds.A10Dict

@[expose] public section

/-! # Protective module for the Fano combinatorics (package J0)

Außerhalb der Stufen, ungeprüft, kein Status.

Task: `erkundung/lean-machbarkeit/auftrag-opus-lean-fano-schutz.md`, which runs task L-B of
`erkundung/lean-machbarkeit/opus-f2-lean-plan-zwei.md` §6 (plan §2.3 item 1).
Prose sources: `erkundung/moonshots/claude/fable-sechzehner-satz.md` §§5–6 (groups, (G), (L),
`γ`, types, merging of twins), `erkundung/moonshots/claude/opus-sechzehner-keimpaare.md` §§1–2
(42 frames, the group `GL₃(F₂) × S₃` of order 1008, the type names `γ.|F|.i`).

This file fixes the combinatorial definitions that the later packages J2 (types up to eleven
frames), J3 (E semantically), J4 (F) and J7 (Lemma B) import. It does not prove any of their
results.

**Encoding.** Points of the Fano plane are the nonzero elements of `Fin 8` (bits = coordinates in
`F₂³`, sum = `^^^`), lines are `Fin 7`, exactly as in `A10Fano.lean`. A frame is an ordered triple
`(P₁, P₂, P₁ + P₂)` of distinct nonzero points; the 42 frames are numbered by `Fin 42` in the order
of `fano.py` and `gegen.c` (`a = 1..7`, then `b = 1..7`, `b ≠ a`). `frameAt i` is the frame as a
map colour ↦ point (the format of `A10.Valid`), `idxOf` its inverse. A frame set (a *type*) is a
`Finset (Fin 42)`; `toBits`/`ofBits` translate to `Nat` bit masks.

**Frozen definitions.** `groupsOf`, `gamma`, `condG`, `lineOfIdx`, `linesHit`, `condL`,
`symFrame`, `typeIso`. They agree by definition with `A10.groups`, `A10.GroupCond`, `A10.lines`
for the frame map `frameAt` (`groupsOf_eq`, `condG_iff`, `linesHit_eq`).

**Bridge to `A10Dict`.** For any family of terms with valid frames (in particular the rank-two
terms `OmegaT alg` of an algorithm, `frameOf alg`), `typeOf fr T` is the merged type (twins, i.e.
terms with the same frame, become one frame). Groups and lines are unchanged by merging
(`groupsOf_typeOf`, `linesHit_typeOf`). A relation stays a relation after merging, with the summed
right values (`isRel_merge`), and (G) of the merged type follows from nonzero merged right values
(`condG_typeOf_of_rel`). Without merging, (G) passes from the terms to the type when `T` is
twin-free (`condG_typeOf_of_twinFree`), and always from the type back to the terms
(`groupCond_of_condG_typeOf`).

**Symmetry.** `card`, `gamma`, `condG`, `condL` are invariant under every pair
(linear bijection of `F₂³`, permutation of the colours); there are `168 · 6 = 1008` such pairs
(`card_linOk`). The proof is generic in the pair; only facts about the 42 frames and the
168 matrices are checked by `decide +kernel`.

**Guards.** `seven_type` (the Siebener 3 + 3 + 3 passes (G), (L) with `γ = 9`), `germ_type` (the
Keim 10.9.1 passes everything), `no_type_le_six` (no frame set with at most six frames passes
(G) and (L)), and the probe `small_search` of plan §2.1 with two mutants of its filter that do
find frame sets. -/

namespace YangBounds.FanoGuard

open Finset YangBounds.A10

/-! ## 1. The 42 frames -/

/-- First point `a` of frame `i` (`i = 6 (a - 1) + j`). -/
def fa (i : Fin 42) : Fin 8 := ⟨i.val / 6 + 1, by omega⟩

/-- Second point `b` of frame `i`: the `j`-th point other than `a`. -/
def fb (i : Fin 42) : Fin 8 :=
  ⟨if i.val % 6 + 1 < i.val / 6 + 1 then i.val % 6 + 1 else i.val % 6 + 2, by split <;> omega⟩

/-- Frame `i` as a map colour ↦ point: `(a, b, a + b)`. -/
def frameAt (i : Fin 42) : Fin 3 → Fin 8 := ![fa i, fb i, fa i ^^^ fb i]

/-- The number of a frame `(a, b, a + b)` (junk for maps that are not frames). -/
def idxOf (f : Fin 3 → Fin 8) : Fin 42 :=
  ⟨(((f 0).val - 1) * 6 +
      (if (f 1).val < (f 0).val then (f 1).val - 1 else (f 1).val - 2)) % 42,
    Nat.mod_lt _ (by norm_num)⟩

theorem frameAt_valid : ∀ i, Valid (frameAt i) := by decide +kernel

theorem idxOf_frameAt : ∀ i, idxOf (frameAt i) = i := by decide +kernel

set_option maxRecDepth 10000 in
theorem frameAt_idxOf_aux : ∀ a b : Fin 8, a ≠ 0 → b ≠ 0 → a ≠ b →
    ∀ c, frameAt (idxOf ![a, b, a ^^^ b]) c = ![a, b, a ^^^ b] c := by
  decide +kernel

/-- `idxOf` inverts `frameAt` on frames. -/
theorem frameAt_idxOf {f : Fin 3 → Fin 8} (hf : Valid f) : frameAt (idxOf f) = f := by
  have hf' : f = ![f 0, f 1, f 0 ^^^ f 1] := by
    funext c
    fin_cases c
    · rfl
    · rfl
    · exact hf.2.2.2
  rw [hf']
  funext c
  exact frameAt_idxOf_aux _ _ (by simpa using hf.1) (by simpa using hf.2.1) (by simpa using hf.2.2.1)
    c

theorem frameAt_injective : Function.Injective frameAt := fun i j h => by
  rw [← idxOf_frameAt i, ← idxOf_frameAt j, h]

/-- Every frame has a number. -/
theorem exists_frameAt {f : Fin 3 → Fin 8} (hf : Valid f) : ∃ i, frameAt i = f :=
  ⟨idxOf f, frameAt_idxOf hf⟩

/-- The three points of a frame: any one is the sum of the other two. -/
theorem frameAt_third : ∀ i : Fin 42, ∀ x y z : Fin 3, x ≠ y → x ≠ z → y ≠ z →
    frameAt i z = frameAt i x ^^^ frameAt i y := by
  decide +kernel

/-! ## 2. Frame sets as bit masks -/

/-- A frame set as a `Nat` bit mask (bit `i` for frame `i`). -/
def toBits (F : Finset (Fin 42)) : ℕ := ∑ i ∈ F, 2 ^ (i : ℕ)

/-- The frame set of a bit mask (bits `≥ 42` are ignored). -/
def ofBits (n : ℕ) : Finset (Fin 42) := univ.filter (fun i => n.testBit i)

theorem toBits_eq_sum_map (F : Finset (Fin 42)) :
    toBits F = ∑ k ∈ F.map Fin.valEmbedding, 2 ^ k := by
  rw [toBits, sum_map]
  rfl

theorem testBit_toBits (F : Finset (Fin 42)) (k : ℕ) :
    (toBits F).testBit k = true ↔ ∃ i ∈ F, (i : ℕ) = k := by
  rw [← Nat.mem_bitIndices, ← List.mem_toFinset, toBits_eq_sum_map,
    Finset.toFinset_bitIndices_sum_two_pow, mem_map]
  rfl

theorem ofBits_toBits (F : Finset (Fin 42)) : ofBits (toBits F) = F := by
  ext i
  rw [ofBits, mem_filter, testBit_toBits]
  constructor
  · rintro ⟨-, j, hj, hji⟩
    rwa [← Fin.ext hji]
  · intro hi
    exact ⟨mem_univ _, i, hi, rfl⟩

theorem toBits_ofBits {n : ℕ} (hn : n < 2 ^ 42) : toBits (ofBits n) = n := by
  apply Nat.eq_of_testBit_eq
  intro k
  rw [Bool.eq_iff_iff, testBit_toBits]
  simp only [ofBits, mem_filter, mem_univ, true_and]
  constructor
  · rintro ⟨i, hi, rfl⟩
    exact hi
  · intro hk
    by_cases hk42 : k < 42
    · exact ⟨⟨k, hk42⟩, hk, rfl⟩
    · exfalso
      have : n < 2 ^ k := lt_of_lt_of_le hn (Nat.pow_le_pow_right (by norm_num) (by omega))
      rw [Nat.testBit_lt_two_pow this] at hk
      exact Bool.false_ne_true hk

theorem toBits_lt (F : Finset (Fin 42)) : toBits F < 2 ^ 42 := by
  apply Nat.lt_pow_two_of_testBit
  intro k hk
  by_contra h
  rw [Bool.not_eq_false, testBit_toBits] at h
  obtain ⟨i, -, rfl⟩ := h
  exact absurd hk (by omega)

/-! ## 3. The frozen definitions -/

/-- The groups of a frame set: the pairs (point, colour) that occur. -/
def groupsOf (F : Finset (Fin 42)) : Finset (Fin 8 × Fin 3) :=
  (F ×ˢ univ).image (fun p => (frameAt p.1 p.2, p.2))

/-- `γ`, the number of groups. -/
def gamma (F : Finset (Fin 42)) : ℕ := (groupsOf F).card

/-- (G) (Fable §5.1): no group consists of exactly one frame. -/
def condG (F : Finset (Fin 42)) : Prop :=
  ∀ f ∈ F, ∀ c, ∃ f' ∈ F, f' ≠ f ∧ frameAt f' c = frameAt f c

instance (F : Finset (Fin 42)) : Decidable (condG F) := by unfold condG; infer_instance

/-- The line of frame `i`. -/
def lineOfIdx (i : Fin 42) : Fin 7 := lineOf (frameAt i)

/-- The lines met by a frame set. -/
def linesHit (F : Finset (Fin 42)) : Finset (Fin 7) := F.image lineOfIdx

/-- (L): at least six lines. -/
def condL (F : Finset (Fin 42)) : Prop := 6 ≤ (linesHit F).card

instance (F : Finset (Fin 42)) : Decidable (condL F) := by unfold condL; infer_instance

theorem groupsOf_eq (F : Finset (Fin 42)) : groupsOf F = groups frameAt F := rfl

theorem condG_iff (F : Finset (Fin 42)) : condG F ↔ GroupCond frameAt F := Iff.rfl

theorem linesHit_eq (F : Finset (Fin 42)) : linesHit F = lines frameAt F := rfl

theorem mem_groupsOf {F : Finset (Fin 42)} {g : Fin 8 × Fin 3} :
    g ∈ groupsOf F ↔ ∃ i ∈ F, frameAt i g.2 = g.1 := by
  obtain ⟨P, c⟩ := g
  simp only [groupsOf, mem_image, mem_product, mem_univ, and_true, Prod.mk.injEq, Prod.exists]
  constructor
  · rintro ⟨i, c', hi, h1, rfl⟩
    exact ⟨i, hi, h1⟩
  · rintro ⟨i, hi, h⟩
    exact ⟨i, c, hi, h, rfl⟩

/-- Two frames lie on the same line iff every point of the second is a point of the first. -/
theorem lineOfIdx_eq_iff : ∀ i j : Fin 42,
    lineOfIdx i = lineOfIdx j ↔ ∀ k, ∃ k', frameAt j k = frameAt i k' := by
  decide +kernel

/-! ## 4. The symmetry group `GL₃(F₂) × S₃` -/

/-- The linear map of `F₂³` with `e₁ ↦ a`, `e₂ ↦ b`, `e₃ ↦ c` on the encoded points. -/
def lin (a b c : Fin 8) (P : Fin 8) : Fin 8 :=
  ((if P.val % 2 = 1 then a else 0) ^^^ (if P.val / 2 % 2 = 1 then b else 0)) ^^^
    (if P.val / 4 = 1 then c else 0)

/-- `lin a b c` is invertible. -/
def LinOk (a b c : Fin 8) : Prop :=
  a ≠ 0 ∧ b ≠ 0 ∧ a ≠ b ∧ c ≠ 0 ∧ c ≠ a ∧ c ≠ b ∧ c ≠ a ^^^ b

instance (a b c : Fin 8) : Decidable (LinOk a b c) := by unfold LinOk; infer_instance

/-- There are 168 invertible matrices. -/
theorem card_linOk :
    (univ.filter (fun x : Fin 8 × Fin 8 × Fin 8 => LinOk x.1 x.2.1 x.2.2)).card = 168 := by
  decide +kernel

set_option maxRecDepth 10000 in
theorem lin_xor : ∀ a b c P Q : Fin 8, lin a b c (P ^^^ Q) = lin a b c P ^^^ lin a b c Q := by
  decide +kernel

theorem lin_zero : ∀ a b c : Fin 8, lin a b c 0 = 0 := by decide +kernel

set_option maxRecDepth 10000 in
theorem lin_injective_aux : ∀ a b c : Fin 8, LinOk a b c → ∀ P Q : Fin 8,
    lin a b c P = lin a b c Q → P = Q := by
  decide +kernel

theorem lin_injective {a b c : Fin 8} (h : LinOk a b c) : Function.Injective (lin a b c) :=
  fun P Q => lin_injective_aux a b c h P Q

/-- The image of a frame under `(lin a b c, σ)`: colour `k` carries `lin (P_{σ k})`. -/
def symMap (a b c : Fin 8) (σ : Equiv.Perm (Fin 3)) (f : Fin 3 → Fin 8) : Fin 3 → Fin 8 :=
  fun k => lin a b c (f (σ k))

theorem symMap_valid {a b c : Fin 8} (h : LinOk a b c) (σ : Equiv.Perm (Fin 3)) (i : Fin 42) :
    Valid (symMap a b c σ (frameAt i)) := by
  have hv := frameAt_valid i
  have hne : ∀ k, symMap a b c σ (frameAt i) k ≠ 0 := by
    intro k hk
    rw [symMap, ← lin_zero a b c] at hk
    exact valid_ne_zero _ hv _ (lin_injective h hk)
  refine ⟨hne 0, hne 1, ?_, ?_⟩
  · intro h01
    have := valid_inj _ hv _ _ (lin_injective h h01)
    exact absurd (σ.injective this) (by decide)
  · simp only [symMap]
    rw [frameAt_third i (σ 0) (σ 1) (σ 2) (fun e => absurd (σ.injective e) (by decide))
      (fun e => absurd (σ.injective e) (by decide)) (fun e => absurd (σ.injective e) (by decide)),
      lin_xor]

/-- The action of `(lin a b c, σ)` on the 42 frames. -/
def symFrame (a b c : Fin 8) (σ : Equiv.Perm (Fin 3)) (i : Fin 42) : Fin 42 :=
  idxOf (symMap a b c σ (frameAt i))

theorem frameAt_symFrame {a b c : Fin 8} (h : LinOk a b c) (σ : Equiv.Perm (Fin 3)) (i : Fin 42)
    (k : Fin 3) : frameAt (symFrame a b c σ i) k = lin a b c (frameAt i (σ k)) := by
  rw [symFrame, frameAt_idxOf (symMap_valid h σ i)]
  rfl

theorem symFrame_injective {a b c : Fin 8} (h : LinOk a b c) (σ : Equiv.Perm (Fin 3)) :
    Function.Injective (symFrame a b c σ) := by
  intro i j hij
  apply frameAt_injective
  funext k
  have := congrArg (fun f => frameAt f (σ.symm k)) hij
  simp only [frameAt_symFrame h, Equiv.apply_symm_apply] at this
  exact lin_injective h this

/-- The image of a frame set. -/
def symImage (a b c : Fin 8) (σ : Equiv.Perm (Fin 3)) (F : Finset (Fin 42)) : Finset (Fin 42) :=
  F.image (symFrame a b c σ)

/-- `F'` is an image of `F` under `GL₃(F₂) × S₃`. -/
def typeIso (F F' : Finset (Fin 42)) : Prop :=
  ∃ a b c : Fin 8, ∃ σ : Equiv.Perm (Fin 3), LinOk a b c ∧ F' = symImage a b c σ F

/-- The group has `168 · 6 = 1008` elements. -/
theorem card_sym :
    (univ.filter (fun x : Fin 8 × Fin 8 × Fin 8 => LinOk x.1 x.2.1 x.2.2)).card *
      Fintype.card (Equiv.Perm (Fin 3)) = 1008 := by
  rw [card_linOk, Fintype.card_perm, Fintype.card_fin]
  rfl

section Symmetry

variable {a b c : Fin 8} (h : LinOk a b c) (σ : Equiv.Perm (Fin 3)) (F : Finset (Fin 42))

include h

theorem card_symImage : (symImage a b c σ F).card = F.card :=
  card_image_of_injective _ (symFrame_injective h σ)

theorem groupsOf_symImage :
    groupsOf (symImage a b c σ F) = (groupsOf F).image (fun g => (lin a b c g.1, σ.symm g.2)) := by
  ext ⟨P, k⟩
  simp only [mem_groupsOf, symImage, mem_image, Prod.mk.injEq, Prod.exists]
  constructor
  · rintro ⟨j, ⟨i, hi, rfl⟩, hj⟩
    refine ⟨frameAt i (σ k), σ k, ⟨i, hi, rfl⟩, ?_, by simp⟩
    rw [← hj, frameAt_symFrame h]
  · rintro ⟨Q, k', ⟨i, hi, hiQ⟩, rfl, rfl⟩
    refine ⟨symFrame a b c σ i, ⟨i, hi, rfl⟩, ?_⟩
    rw [frameAt_symFrame h, Equiv.apply_symm_apply, hiQ]

theorem gamma_symImage : gamma (symImage a b c σ F) = gamma F := by
  rw [gamma, groupsOf_symImage h, card_image_of_injective, gamma]
  rintro ⟨P, k⟩ ⟨Q, k'⟩ e
  simp only [Prod.mk.injEq] at e
  rw [lin_injective h e.1, σ.symm.injective e.2]

theorem condG_symImage_iff : condG (symImage a b c σ F) ↔ condG F := by
  simp only [condG, symImage, mem_image, forall_exists_index, and_imp, forall_apply_eq_imp_iff₂,
    exists_exists_and_eq_and, frameAt_symFrame h, (lin_injective h).eq_iff,
    (symFrame_injective h σ).ne_iff]
  constructor
  · intro H i hi k
    simpa using H i hi (σ.symm k)
  · intro H i hi k
    exact H i hi (σ k)

theorem lineOfIdx_symFrame_eq_iff (i j : Fin 42) :
    lineOfIdx (symFrame a b c σ i) = lineOfIdx (symFrame a b c σ j) ↔
      lineOfIdx i = lineOfIdx j := by
  rw [lineOfIdx_eq_iff, lineOfIdx_eq_iff]
  simp only [frameAt_symFrame h, (lin_injective h).eq_iff]
  constructor
  · intro H k
    obtain ⟨k', hk'⟩ := H (σ.symm k)
    exact ⟨σ k', by simpa using hk'⟩
  · intro H k
    obtain ⟨k', hk'⟩ := H (σ k)
    exact ⟨σ.symm k', by simpa using hk'⟩

omit h in
/-- If `f x = f y` forces `g x = g y` on `F`, the image of `f` is as large as that of `(f, g)`. -/
theorem card_image_eq_card_image_pair {β γ : Type} [DecidableEq β] [DecidableEq γ]
    (f : Fin 42 → β) (g : Fin 42 → γ) (H : ∀ x ∈ F, ∀ y ∈ F, f x = f y → g x = g y) :
    (F.image f).card = (F.image (fun x => (f x, g x))).card := by
  have himg : F.image f = (F.image (fun x => (f x, g x))).image Prod.fst := by
    rw [image_image]
    rfl
  rw [himg, card_image_of_injOn]
  intro p hp q hq e
  simp only [coe_image, Set.mem_image, mem_coe] at hp hq
  obtain ⟨x, hx, rfl⟩ := hp
  obtain ⟨y, hy, rfl⟩ := hq
  simp only at e
  simp only [e, H x hx y hy e]

omit h in
/-- Two maps with the same fibres on `F` have images of the same size. -/
theorem card_image_congr {β γ : Type} [DecidableEq β] [DecidableEq γ] (f : Fin 42 → β)
    (g : Fin 42 → γ) (H : ∀ x ∈ F, ∀ y ∈ F, f x = f y ↔ g x = g y) :
    (F.image f).card = (F.image g).card := by
  rw [card_image_eq_card_image_pair F f g (fun x hx y hy => (H x hx y hy).1),
    card_image_eq_card_image_pair F g f (fun x hx y hy => (H x hx y hy).2)]
  have : F.image (fun x => (g x, f x)) = (F.image (fun x => (f x, g x))).image Prod.swap := by
    rw [image_image]
    rfl
  rw [this, card_image_of_injective _ Prod.swap_injective]

theorem linesHit_card_symImage : (linesHit (symImage a b c σ F)).card = (linesHit F).card := by
  rw [linesHit, symImage, image_image]
  exact card_image_congr F _ _ fun x _ y _ => lineOfIdx_symFrame_eq_iff h σ x y

theorem condL_symImage_iff : condL (symImage a b c σ F) ↔ condL F := by
  rw [condL, condL, linesHit_card_symImage h]

end Symmetry

/-- **Invariance**: `condG`, `condL`, `gamma` and `card` are the same on isomorphic types. -/
theorem typeIso_invariant {F F' : Finset (Fin 42)} (hF : typeIso F F') :
    (condG F' ↔ condG F) ∧ (condL F' ↔ condL F) ∧ gamma F' = gamma F ∧ F'.card = F.card := by
  obtain ⟨a, b, c, σ, h, rfl⟩ := hF
  exact ⟨condG_symImage_iff h σ F, condL_symImage_iff h σ F, gamma_symImage h σ F,
    card_symImage h σ F⟩

/-! ## 5. Bridge to the terms of `A10Fano`/`A10Dict`: the merged type -/

section Bridge

variable {Ω : Type*} (fr : Ω → Fin 3 → Fin 8)

/-- The type of a set of terms: the set of its frames. Twins (terms with the same frame) merge. -/
def typeOf (T : Finset Ω) : Finset (Fin 42) := T.image (fun t => idxOf (fr t))

variable {fr}

theorem mem_typeOf {T : Finset Ω} {i : Fin 42} : i ∈ typeOf fr T ↔ ∃ t ∈ T, idxOf (fr t) = i :=
  mem_image

theorem frameAt_idxOf_fr (hv : ∀ t, Valid (fr t)) (t : Ω) : frameAt (idxOf (fr t)) = fr t :=
  frameAt_idxOf (hv t)

/-- Merging does not change the groups. -/
theorem groupsOf_typeOf (hv : ∀ t, Valid (fr t)) (T : Finset Ω) :
    groupsOf (typeOf fr T) = groups fr T := by
  ext ⟨P, c⟩
  rw [mem_groupsOf]
  simp only [groups, mem_image, mem_product, mem_univ, and_true, Prod.mk.injEq, Prod.exists,
    mem_typeOf]
  constructor
  · rintro ⟨i, ⟨t, ht, rfl⟩, h⟩
    exact ⟨t, c, ht, by rw [← h, frameAt_idxOf_fr hv], rfl⟩
  · rintro ⟨t, c', ht, h, rfl⟩
    exact ⟨idxOf (fr t), ⟨t, ht, rfl⟩, by rw [frameAt_idxOf_fr hv, h]⟩

theorem gamma_typeOf (hv : ∀ t, Valid (fr t)) (T : Finset Ω) :
    gamma (typeOf fr T) = (groups fr T).card := by
  rw [gamma, groupsOf_typeOf hv]

/-- Merging does not change the lines. -/
theorem linesHit_typeOf (hv : ∀ t, Valid (fr t)) (T : Finset Ω) :
    linesHit (typeOf fr T) = lines fr T := by
  rw [linesHit, typeOf, image_image, lines]
  apply image_congr
  intro t _
  simp only [Function.comp, lineOfIdx, frameAt_idxOf_fr hv]

theorem condL_typeOf_iff (hv : ∀ t, Valid (fr t)) (T : Finset Ω) :
    condL (typeOf fr T) ↔ 6 ≤ (lines fr T).card := by
  rw [condL, linesHit_typeOf hv]

theorem card_typeOf_le (T : Finset Ω) : (typeOf fr T).card ≤ T.card := card_image_le

theorem idxOf_injOn (hv : ∀ t, Valid (fr t)) {T : Finset Ω} (hinj : Set.InjOn fr T) :
    Set.InjOn (fun t => idxOf (fr t)) T := by
  intro s hs t ht e
  apply hinj hs ht
  rw [← frameAt_idxOf_fr hv s, ← frameAt_idxOf_fr hv t]
  exact congrArg frameAt e

/-- Without twins the type has as many frames as there are terms. -/
theorem card_typeOf (hv : ∀ t, Valid (fr t)) {T : Finset Ω} (hinj : Set.InjOn fr T) :
    (typeOf fr T).card = T.card :=
  card_image_of_injOn (idxOf_injOn hv hinj)

/-- (G) of the type gives (G) of the terms (each frame of a group stands for at least one term). -/
theorem groupCond_of_condG_typeOf (hv : ∀ t, Valid (fr t)) {T : Finset Ω}
    (hG : condG (typeOf fr T)) : GroupCond fr T := by
  intro t ht c
  obtain ⟨i, hi, hne, hc⟩ := hG (idxOf (fr t)) (mem_typeOf.mpr ⟨t, ht, rfl⟩) c
  obtain ⟨t', ht', rfl⟩ := mem_typeOf.mp hi
  refine ⟨t', ht', fun e => hne (by rw [e]), ?_⟩
  rw [frameAt_idxOf_fr hv, frameAt_idxOf_fr hv] at hc
  exact hc

/-- For twin-free `T`, (G) of the terms gives (G) of the type. -/
theorem condG_typeOf_of_twinFree (hv : ∀ t, Valid (fr t)) {T : Finset Ω}
    (hinj : Set.InjOn fr T) (hG : GroupCond fr T) : condG (typeOf fr T) := by
  intro i hi c
  obtain ⟨t, ht, rfl⟩ := mem_typeOf.mp hi
  obtain ⟨t', ht', hne, hc⟩ := hG t ht c
  refine ⟨idxOf (fr t'), mem_typeOf.mpr ⟨t', ht', rfl⟩, fun e => hne ?_, ?_⟩
  · exact idxOf_injOn hv hinj ht' ht e
  · rw [frameAt_idxOf_fr hv, frameAt_idxOf_fr hv]
    exact hc

section Merge

variable {X : Type*} [AddCommGroup X] (R : Ω → Fin 3 → X)

variable (fr) in
/-- The right values of the merged type: the sum over the twins with frame `i`. -/
def mergeR (T : Finset Ω) (i : Fin 42) (c : Fin 3) : X :=
  ∑ t ∈ T.filter (fun t => idxOf (fr t) = i), R t c

/-- The merged right values keep `ρ₀ + ρ₁ + ρ₂ = 0`. -/
theorem mergeR_sum (hRsum : ∀ t, R t 0 + R t 1 + R t 2 = 0) (T : Finset Ω) (i : Fin 42) :
    mergeR fr R T i 0 + mergeR fr R T i 1 + mergeR fr R T i 2 = 0 := by
  simp only [mergeR, ← sum_add_distrib, hRsum, sum_const_zero]

/-- **Merging of twins** (Fable §5.1): a relation of the terms is a relation of the merged type
with the merged right values. -/
theorem isRel_merge (hv : ∀ t, Valid (fr t)) {T : Finset Ω} (hT : IsRel fr R T) :
    IsRel frameAt (mergeR fr R T) (typeOf fr T) := by
  intro P c
  have hmaps : ∀ t ∈ T.filter (fun t => fr t c = P),
      idxOf (fr t) ∈ (typeOf fr T).filter (fun i => frameAt i c = P) := by
    intro t ht
    rw [mem_filter] at ht ⊢
    exact ⟨mem_typeOf.mpr ⟨t, ht.1, rfl⟩, by rw [frameAt_idxOf_fr hv, ht.2]⟩
  rw [← hT P c, ← sum_fiberwise_of_maps_to hmaps]
  apply sum_congr rfl
  intro i hi
  rw [mem_filter] at hi
  rw [mergeR, filter_filter]
  apply sum_congr _ (fun _ _ => rfl)
  ext t
  simp only [mem_filter]
  constructor
  · rintro ⟨ht, rfl⟩
    exact ⟨ht, by rw [← frameAt_idxOf_fr hv t]; exact hi.2, rfl⟩
  · rintro ⟨ht, -, h⟩
    exact ⟨ht, h⟩

/-- **(G) for the merged type** (Fable §5.1): if `T` is a relation and no merged right value
vanishes, no group of the type consists of a single frame. -/
theorem condG_typeOf_of_rel (hv : ∀ t, Valid (fr t)) {T : Finset Ω} (hT : IsRel fr R T)
    (hne : ∀ i ∈ typeOf fr T, ∀ c, mergeR fr R T i c ≠ 0) : condG (typeOf fr T) := by
  intro i hi c
  by_contra hno
  push Not at hno
  have hf : (typeOf fr T).filter (fun j => frameAt j c = frameAt i c) = {i} := by
    ext j
    simp only [mem_filter, mem_singleton]
    constructor
    · rintro ⟨hj, e⟩
      by_contra hji
      exact hno j hj hji e
    · rintro rfl
      exact ⟨hi, rfl⟩
  have := isRel_merge R hv hT (frameAt i c) c
  rw [hf, sum_singleton] at this
  exact hne i hi c this

end Merge

end Bridge

/-! ## 6. The same for the rank-two terms of an algorithm (`A10Dict`) -/

section Algorithm

variable {m r : ℕ} (alg : BilinearAlgorithm (ZMod 2) 3 2 m r) (T : Finset (OmegaT alg))

/-- For the rank-two terms of an algorithm, `groupsOf` of the merged type is `A10.groups`. -/
theorem groupsOf_typeOf_alg : groupsOf (typeOf (frameOf alg) T) = groups (frameOf alg) T :=
  groupsOf_typeOf (frame_valid alg) T

theorem linesHit_typeOf_alg : linesHit (typeOf (frameOf alg) T) = lines (frameOf alg) T :=
  linesHit_typeOf (frame_valid alg) T

theorem groupCond_of_condG_typeOf_alg (hG : condG (typeOf (frameOf alg) T)) :
    GroupCond (frameOf alg) T :=
  groupCond_of_condG_typeOf (frame_valid alg) hG

theorem condG_typeOf_of_twinFree_alg (hinj : Set.InjOn (frameOf alg) T)
    (hG : GroupCond (frameOf alg) T) : condG (typeOf (frameOf alg) T) :=
  condG_typeOf_of_twinFree (frame_valid alg) hinj hG

/-- A relation among the rank-two terms is a relation of its merged type. -/
theorem isRel_merge_alg (hT : IsRel (frameOf alg) (rval alg) T) :
    IsRel frameAt (mergeR (frameOf alg) (rval alg) T) (typeOf (frameOf alg) T) :=
  isRel_merge (rval alg) (frame_valid alg) hT

theorem mergeR_sum_alg (i : Fin 42) :
    mergeR (frameOf alg) (rval alg) T i 0 + mergeR (frameOf alg) (rval alg) T i 1 +
      mergeR (frameOf alg) (rval alg) T i 2 = 0 :=
  mergeR_sum (rval alg) (rightVal_sum alg) T i

/-- (G) of the merged type of a relation among the rank-two terms, from nonzero merged values
(for J3 these come from (T2)). -/
theorem condG_typeOf_of_rel_alg (hT : IsRel (frameOf alg) (rval alg) T)
    (hne : ∀ i ∈ typeOf (frameOf alg) T, ∀ c, mergeR (frameOf alg) (rval alg) T i c ≠ 0) :
    condG (typeOf (frameOf alg) T) :=
  condG_typeOf_of_rel (rval alg) (frame_valid alg) hT hne

end Algorithm

/-! ## 7. Guards -/

/-- The Siebener (3 + 3 + 3 points, Fable §5.2): frames 123 132 145 635 642 725 743. -/
def siebener : Finset (Fin 42) := {0, 1, 2, 32, 33, 37, 39}

/-- The Keim 10.9.1 (3 + 3 + 4 points): frames 123 132 145 624 635 642 725 734 743. -/
def keim : Finset (Fin 42) := {0, 1, 2, 31, 32, 33, 37, 38, 39}

/-- The frames of the Siebener in the notation `P₁P₂P₃` of the reports. -/
theorem siebener_frames : siebener.image (fun i => (frameAt i 0, frameAt i 1, frameAt i 2)) =
    {(1, 2, 3), (1, 3, 2), (1, 4, 5), (6, 3, 5), (6, 4, 2), (7, 2, 5), (7, 4, 3)} := by
  decide +kernel

/-- The frames of the Keim in the notation `P₁P₂P₃` of the reports. -/
theorem keim_frames : keim.image (fun i => (frameAt i 0, frameAt i 1, frameAt i 2)) =
    {(1, 2, 3), (1, 3, 2), (1, 4, 5), (6, 2, 4), (6, 3, 5), (6, 4, 2), (7, 2, 5), (7, 3, 4),
      (7, 4, 3)} := by
  decide +kernel

/-- The bit masks of the two (as in the C probe and `gegen.c`). -/
theorem toBits_siebener_keim : toBits siebener = 700079669255 ∧ toBits keim = 977105059847 := by
  decide +kernel

/-- **Guard 1.** The Siebener passes (G) and (L) and has nine groups: a checker that drops
`γ ≥ 10` lets a seven-frame set through. -/
theorem seven_type : condG siebener ∧ condL siebener ∧ gamma siebener = 9 ∧ siebener.card = 7 := by
  decide +kernel

/-- **Guard 2 (positive control).** The Keim passes (G), (L), has ten groups and nine frames
(so `max 9 (γ - 1) ≤ |F|`). -/
theorem germ_type : condG keim ∧ condL keim ∧ gamma keim = 10 ∧ keim.card = 9 := by
  decide +kernel

/-- **Guard 3.** A frame set with (G) and (L) has at least seven frames; in particular there is
no 3 + 3 + 3 type with six frames. By hand, with `A10.simple_case`: with at most six frames on
at least six lines every line carries at most one frame. -/
theorem seven_le_card {F : Finset (Fin 42)} (hG : condG F) (hL : condL F) : 7 ≤ F.card := by
  by_contra hlt
  push Not at hlt
  apply simple_case (fr := frameAt) (T := F) frameAt_valid hG hL
  intro n
  by_contra hn
  push Not at hn
  have hlow : ∑ k, ((if k ∈ lines frameAt F then 1 else 0) + (if k = n then 1 else 0)) ≤
      ∑ k, (onLine frameAt F k).card := by
    apply sum_le_sum
    intro k _
    by_cases hk : k = n
    · subst hk
      have : k ∈ lines frameAt F := (mem_lines_iff k).mpr (by omega)
      simp only [this, ite_true]
      omega
    · simp only [hk, ite_false, add_zero]
      split_ifs with h
      · exact (mem_lines_iff k).mp h
      · exact Nat.zero_le _
  rw [sum_add_distrib, sum_boole, sum_ite_eq' univ n (fun _ => 1), ite_eq_left_of_eq_true _ _ (eq_true (mem_univ n)),
    ← card_eq_sum_onLine, filter_mem_eq_inter, univ_inter] at hlow
  have hL' : 6 ≤ (lines frameAt F).card := hL
  simp only [Nat.cast_id] at hlow
  omega

theorem no_type_le_six {F : Finset (Fin 42)} (hF : F.card ≤ 6) : ¬(condG F ∧ condL F) :=
  fun h => absurd (seven_le_card h.1 h.2) (by omega)

/-- With at most seven frames, (G) and (L) give `γ ≥ |F| + 2` (`A10.card_add_two_le_groups`).
In particular the Siebener has the fewest groups possible for seven frames. -/
theorem card_add_two_le_gamma {F : Finset (Fin 42)} (hG : condG F) (hL : condL F)
    (h7 : F.card ≤ 7) : F.card + 2 ≤ gamma F :=
  card_add_two_le_groups frameAt_valid hG h7 hL

/-! ## 8. The probe of plan §2.1 as a kernel computation

A depth-first search over the 42 frames in the order of `Fin 42`; at each frame two branches,
take it or leave it. The state is three bit masks: `seen` (groups met), `multi` (groups met at
least twice), `lines` (lines met), and the number `size` of frames taken. After the decision on
frame `pos` the groups that no later frame meets (`field CM 21 pos`) are checked: one with
exactly one frame (`seen ^^^ multi`) ends the branch. A node is counted when it passes this
check; the root counts. At the leaf (after frame 41) the set is a hit if `size ≥ 1`,
`popc lines ≥ minLines` and `popc seen ≥ minGamma`. Frames are taken only while
`size < maxs`. This is the counting convention of the C probe behind plan §2.1, which gives
162 439 nodes for `maxs = 5` (and 36 522 038 nodes, 6 930 hits for `maxs = 9`).

The recursion is a bare `Nat.rec` (no `brecOn`), the cheapest of the encodings measured in the
report. The tables are literals; `field_GM`, `field_LB`, `field_CM` say what they encode. -/

/-- Number of ones among the lowest `k` bits of `n`. -/
def popc : ℕ → ℕ → ℕ
  | 0, _ => 0
  | k + 1, n => n % 2 + popc k (n / 2)

/-- The `i`-th field of width `w` of the table `T`. -/
def field (T w i : ℕ) : ℕ := (T >>> (w * i)) % 2 ^ w

/-- Number of the group `(P, c)`: `7 c + P - 1`. -/
def groupNum (i : Fin 42) (c : Fin 3) : ℕ := 7 * c.val + (frameAt i c).val - 1

/-- Bit mask of the three groups of frame `i`. -/
def gmOf (i : Fin 42) : ℕ := ∑ c : Fin 3, 2 ^ groupNum i c

/-- Group `g` closes at frame `i`: frame `i` meets it and no later frame does. -/
def ClosesAt (i : Fin 42) (g : ℕ) : Prop :=
  (∃ c, groupNum i c = g) ∧ ∀ j : Fin 42, i < j → ∀ c, groupNum j c ≠ g

instance (i : Fin 42) (g : ℕ) : Decidable (ClosesAt i g) := by unfold ClosesAt; infer_instance

/-- Group masks of the 42 frames, 21 bits each. -/
def GM : ℕ :=
  315872359622038679817566200833453836345929814090151050250339214288929603172401520000251918298638862303793074144331017754732763610838441423533055650552852804096009949327446721947417466001308029434243205685485456510298142983330066034887620408519039917475628813713665

/-- Line masks of the 42 frames, 7 bits each (line numbers of `A10.pt`). -/
def LB : ℕ :=
  1026218651444011410087541306932605949301398008655440145476648489987990367868212993884289

/-- Closing masks of the 42 frames, 21 bits each. -/
def CM : ℕ :=
  315872359152818654275728885092823056076900479121245521351019866891144994878882291653395042189909431683824135302010898002635954057726016286622385904948823698499604117586216386176437331604223309810057166321022327454054624535240149717233271501192215716283084160630784

theorem field_GM : ∀ i : Fin 42, field GM 21 i = gmOf i := by decide +kernel

theorem field_LB : ∀ i : Fin 42, field LB 7 i = 2 ^ (lineOfIdx i).val := by decide +kernel

set_option maxRecDepth 10000 in
theorem field_CM : ∀ i : Fin 42, ∀ g : Fin 21,
    (field CM 21 i).testBit g = decide (ClosesAt i g) := by
  decide +kernel

theorem field_CM_lt : ∀ i : Fin 42, field CM 21 i < 2 ^ 21 := by decide +kernel

/-- The leaf test. -/
def leafHit (minLines minGamma seen lines size : ℕ) : Bool :=
  1 ≤ size && minLines ≤ popc 7 lines && minGamma ≤ popc 21 seen

/-- The (G) test after the decision on frame `pos` (switched off by `useG = false`). -/
def closedOk (useG : Bool) (seen multi pos : ℕ) : Bool :=
  !useG || (seen ^^^ multi) &&& field CM 21 pos == 0

/-- The search from frame `pos` on, `k` frames left: (nodes, hits). -/
noncomputable def searchGo (maxs minLines minGamma : ℕ) (useG : Bool) (k : ℕ) :
    ℕ → ℕ → ℕ → ℕ → ℕ → ℕ × ℕ :=
  Nat.rec (motive := fun _ => ℕ → ℕ → ℕ → ℕ → ℕ → ℕ × ℕ)
    (fun _ seen _ lines size => (1, cond (leafHit minLines minGamma seen lines size) 1 0))
    (fun _ ih pos seen multi lines size =>
      let a := cond (closedOk useG seen multi pos) (ih (pos + 1) seen multi lines size) (0, 0)
      let b := cond (size < maxs &&
          closedOk useG (seen ||| field GM 21 pos) (multi ||| (seen &&& field GM 21 pos)) pos)
        (ih (pos + 1) (seen ||| field GM 21 pos) (multi ||| (seen &&& field GM 21 pos))
          (lines ||| field LB 7 pos) (size + 1)) (0, 0)
      (1 + a.1 + b.1, a.2 + b.2)) k

/-- The probe with its filter as parameters: (nodes, hits). -/
noncomputable def searchWith (maxs minLines minGamma : ℕ) (useG : Bool) : ℕ × ℕ :=
  searchGo maxs minLines minGamma useG 42 0 0 0 0 0

/-- The probe of plan §2.1: at most `maxs` frames, (G), (L), `γ ≥ 10`. -/
noncomputable def search (maxs : ℕ) : ℕ × ℕ := searchWith maxs 6 10 true

set_option maxRecDepth 100000 in
/-- **The probe** (plan §2.1, measuring point for the piece rule): 162 439 nodes, no hit. It is
not used for any mathematical statement; `seven_le_card` is the statement by hand. -/
theorem small_search : search 5 = (162439, 0) := by decide +kernel

set_option maxRecDepth 100000 in
/-- **Mutant of the leaf test**: with four lines and six groups instead of six and ten the same
search tree has 42 hits. The leaf test is not vacuous. -/
theorem small_search_mutant_leaf : searchWith 5 4 6 true = (162439, 42) := by decide +kernel

set_option maxRecDepth 100000 in
/-- **Mutant of (G)**, with at most three frames, three lines and nine groups: with the (G) test
no hit in 6 087 nodes ... -/
theorem tiny_search : searchWith 3 3 9 true = (6087, 0) := by decide +kernel

set_option maxRecDepth 100000 in
/-- ... and without it 2 184 hits in 136 697 nodes. The (G) test is not vacuous. -/
theorem tiny_search_mutant_G : searchWith 3 3 9 false = (136697, 2184) := by decide +kernel

end YangBounds.FanoGuard
