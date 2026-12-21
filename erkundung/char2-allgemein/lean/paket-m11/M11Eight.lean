module

public import YangBounds.M11Tail

@[expose] public section

/-! # Eight terms with at most nine groups contain a triangle (`EightCore`)

Außerhalb der Stufen, ungeprüft, kein Status.

Prose source: `erkundung/a10-a12/fable-beweisarchitektur.md`, §5, Satz 2, the rows with eight
terms of the table (checked there by enumeration, `relationen.py`). Here a proof by hand, in the
encoding of `A10Fano.lean`; the Fano facts are checked by `decide +kernel`.

**Statement.** Eight terms with (G) on at least six lines and with at most nine groups contain a
triangle (three terms that pairwise form a group of exactly two terms).

**Proof.**

1. At most one line `N₀` carries no term; every point is covered. With `γ ≤ 9` groups at the
   seven points, at most two points `U, V` carry more than one colour; every other point `X` has a
   single colour `χ(X)`. Two single-coloured points `X ≠ Y` that do not both lie on `N₀` lie on a
   line with a term, so `χ(X) ≠ χ(Y)` (`chi_ne`).
2. Two different lines other than `N₀` that avoid `U` and `V` are impossible (`twoLines`, checked
   over all colourings). The two lines avoiding `U ≠ V` meet in `O = U + V`, so one of them is
   `N₀ ∋ O`, the other is `L* = {O, b₁, b₂}` (`twoAvoid`).
3. Let `a ∈ N₀`, `a ≠ O`, `a' = a + O`, `b_U = a + U`, `b_V = a + V`. Then `χ(O), χ(b_U), χ(b_V)`
   are different and `χ(a) = χ(O)`; `N₀` carries no term. The frames of the terms on the lines
   `aU = {a, b_U, U}` and `aV = {a, b_V, V}` are forced; on `OUV` a term has `U` at `χ(b_V)` (set
   `τ(a)`) or at `χ(b_U)` (set `τ(a')`).
4. (G) gives `|aU| ≥ 2 ∨ |τ(a)| ≥ 1` and `|aV| ≥ 2 ∨ |τ(a)| ≥ 1`, for `a` and for `a'`. The seven
   lines `N₀, L*, OUV, aU, aV, a'U, a'V` are all lines, so their multiplicities add up to eight.
   Hence for `a` or for `a'`: `|aU| = |aV| = |τ| = 1`, and the three terms form a triangle. -/

namespace YangBounds.A10

open Finset

/-! ## Fano facts -/

theorem line_through : ∀ X Y : Fin 8, X ≠ 0 → Y ≠ 0 → X ≠ Y →
    OnL (lineIdx X Y) X ∧ OnL (lineIdx X Y) Y ∧ OnL (lineIdx X Y) (X ^^^ Y) := by
  decide +kernel

theorem line_unique : ∀ (n n' : Fin 7) (X Y : Fin 8), X ≠ Y → OnL n X → OnL n Y → OnL n' X →
    OnL n' Y → n = n' := by
  decide +kernel

theorem fin3_eq (a b c d : Fin 3) : a ≠ b → a ≠ c → b ≠ c → d ≠ b → d ≠ c → d = a := by
  omega

/-- Two different nonzero points not both on `N₀`, and two points of `n ≠ N₀`. -/
theorem not_both_of_line : ∀ (N0 n : Fin 7) (i j : Fin 3), n ≠ N0 → i ≠ j →
    ¬(OnL N0 (pt n i) ∧ OnL N0 (pt n j)) := by
  decide +kernel

/-- The two lines avoiding `U` and `V`. -/
def AvoidUV (U V : Fin 8) (n : Fin 7) : Prop := ¬OnL n U ∧ ¬OnL n V

instance (U V : Fin 8) : DecidablePred (AvoidUV U V) := fun n => by
  unfold AvoidUV; infer_instance

/-- The shape of `N₀` relative to the two many-coloured points. -/
def ShapeUV (N0 : Fin 7) (U V : Fin 8) : Prop :=
  U ≠ 0 ∧ V ≠ 0 ∧ U ≠ V ∧ OnL N0 (U ^^^ V) ∧ ¬OnL N0 U ∧ ¬OnL N0 V

instance (N0 : Fin 7) (U V : Fin 8) : Decidable (ShapeUV N0 U V) := by
  unfold ShapeUV; infer_instance

set_option synthInstance.maxSize 4096 in
set_option synthInstance.maxHeartbeats 400000 in
set_option maxRecDepth 100000 in
theorem twoAvoid : ∀ (N0 : Fin 7) (U V : Fin 8),
    (∃ n1 n2 : Fin 7, n1 ≠ n2 ∧ n1 ≠ N0 ∧ n2 ≠ N0 ∧ AvoidUV U V n1 ∧ AvoidUV U V n2) ∨
      ShapeUV N0 U V := by
  decide +kernel

set_option synthInstance.maxSize 4096 in
set_option synthInstance.maxHeartbeats 400000 in
set_option maxRecDepth 100000 in
/-- Two lines other than `N₀` whose five points are single-coloured cannot be coloured. -/
theorem twoLines : ∀ (N0 n1 n2 : Fin 7), n1 ≠ n2 → n1 ≠ N0 → n2 ≠ N0 →
    ∀ y : Fin 3 → Fin 3, (∀ i j, i ≠ j → y i ≠ y j) → ∀ z : Fin 3 → Fin 3,
      (∀ i j, i ≠ j → z i ≠ z j) → (∀ i j, pt n1 i = pt n2 j → y i = z j) →
        (∀ i j, pt n1 i ≠ pt n2 j → ¬(OnL N0 (pt n1 i) ∧ OnL N0 (pt n2 j)) → y i ≠ z j) →
          False := by
  decide +kernel

theorem xor_facts : ∀ a U V : Fin 8, a ^^^ (U ^^^ V) ^^^ U = a ^^^ V ∧
    a ^^^ (U ^^^ V) ^^^ V = a ^^^ U ∧ a ^^^ (U ^^^ V) ^^^ (U ^^^ V) = a := by
  decide +kernel

/-- Facts about the points of the configuration. -/
def PtFacts (N0 : Fin 7) (U V a : Fin 8) : Prop :=
  a ≠ 0 ∧ a ≠ U ∧ a ≠ V ∧ U ^^^ V ≠ 0 ∧ U ^^^ V ≠ U ∧ U ^^^ V ≠ V ∧
  a ^^^ U ≠ 0 ∧ a ^^^ U ≠ U ∧ a ^^^ U ≠ V ∧ a ^^^ V ≠ 0 ∧ a ^^^ V ≠ U ∧ a ^^^ V ≠ V ∧
  a ^^^ (U ^^^ V) ≠ 0 ∧ a ^^^ (U ^^^ V) ≠ U ∧ a ^^^ (U ^^^ V) ≠ V ∧
  a ^^^ U ≠ a ^^^ V ∧ U ^^^ V ≠ a ^^^ U ∧ U ^^^ V ≠ a ^^^ V ∧ a ≠ a ^^^ U ∧ a ≠ a ^^^ V ∧
  a ≠ U ^^^ V ∧ ¬OnL N0 (a ^^^ U) ∧ ¬OnL N0 (a ^^^ V) ∧ OnL N0 (a ^^^ (U ^^^ V)) ∧
  a ^^^ (U ^^^ V) ≠ U ^^^ V ∧ U ≠ V ∧ U ≠ 0 ∧ V ≠ 0

instance (N0 : Fin 7) (U V a : Fin 8) : Decidable (PtFacts N0 U V a) := by
  unfold PtFacts; infer_instance

set_option synthInstance.maxSize 4096 in
set_option synthInstance.maxHeartbeats 400000 in
set_option maxRecDepth 100000 in
theorem ptFacts : ∀ (N0 : Fin 7) (U V a : Fin 8), ShapeUV N0 U V → OnL N0 a → a ≠ U ^^^ V →
    PtFacts N0 U V a := by
  decide +kernel

/-- The lines through `U`, through `V` and through `a`. -/
def LineFacts (N0 : Fin 7) (U V a : Fin 8) : Prop :=
  (∀ n, OnL n U → n = lineIdx U V ∨ n = lineIdx a U ∨ n = lineIdx (a ^^^ (U ^^^ V)) U) ∧
  (∀ n, OnL n V → n = lineIdx U V ∨ n = lineIdx a V ∨ n = lineIdx (a ^^^ (U ^^^ V)) V) ∧
  (∀ n, OnL n a → n = N0 ∨ n = lineIdx a U ∨ n = lineIdx a V) ∧
  (∀ n, n = N0 ∨ n = lineIdx (a ^^^ U) (a ^^^ V) ∨ n = lineIdx U V ∨ n = lineIdx a U ∨
    n = lineIdx a V ∨ n = lineIdx (a ^^^ (U ^^^ V)) U ∨ n = lineIdx (a ^^^ (U ^^^ V)) V) ∧
  [N0, lineIdx (a ^^^ U) (a ^^^ V), lineIdx U V, lineIdx a U, lineIdx a V,
    lineIdx (a ^^^ (U ^^^ V)) U, lineIdx (a ^^^ (U ^^^ V)) V].Nodup

instance (N0 : Fin 7) (U V a : Fin 8) : Decidable (LineFacts N0 U V a) := by
  unfold LineFacts; infer_instance

set_option synthInstance.maxSize 4096 in
set_option synthInstance.maxHeartbeats 400000 in
set_option maxRecDepth 100000 in
theorem lineFacts : ∀ (N0 : Fin 7) (U V a : Fin 8), ShapeUV N0 U V → OnL N0 a →
    a ≠ U ^^^ V → LineFacts N0 U V a := by
  decide +kernel

theorem exists_a : ∀ (N0 : Fin 7) (X : Fin 8), ∃ a, OnL N0 a ∧ a ≠ X := by decide +kernel

/-! ## Terms -/

section Ctx

variable {Ω : Type} [DecidableEq Ω] {fr : Ω → Fin 3 → Fin 8} {T : Finset Ω}

/-- The standing data of the proof. -/
structure Ctx (fr : Ω → Fin 3 → Fin 8) (T : Finset Ω) (N0 : Fin 7) (U V : Fin 8) : Prop where
  hv : ∀ t, Valid (fr t)
  hG : GroupCond fr T
  hit : ∀ n, n ≠ N0 → ∃ s ∈ T, lineOf (fr s) = n
  hmono : ∀ X : Fin 8, X ≠ 0 → X ≠ U → X ≠ V → Mono fr T X

variable {N0 : Fin 7} {U V : Fin 8}

theorem Ctx.forced (h : Ctx fr T N0 U V) {X : Fin 8} (hX : Mono fr T X) {s : Ω} (hs : s ∈ T)
    (hl : OnL (lineOf (fr s)) X) : fr s (chi (fr := fr) (T := T) X) = X := by
  obtain ⟨c, hc⟩ := onL_lineOf_iff _ (h.hv s) X hl
  rw [chi_spec hX hs hc, hc]

theorem Ctx.chi_ne (h : Ctx fr T N0 U V) {X Y : Fin 8} (hX0 : X ≠ 0) (hY0 : Y ≠ 0) (hXY : X ≠ Y)
    (hXm : Mono fr T X) (hYm : Mono fr T Y) (hN : ¬(OnL N0 X ∧ OnL N0 Y)) :
    chi (fr := fr) (T := T) X ≠ chi (fr := fr) (T := T) Y := by
  obtain ⟨hXl, hYl, -⟩ := line_through X Y hX0 hY0 hXY
  have hn : lineIdx X Y ≠ N0 := fun e => hN ⟨e ▸ hXl, e ▸ hYl⟩
  obtain ⟨s, hs, hsl⟩ := h.hit _ hn
  obtain ⟨c, hc⟩ := onL_lineOf_iff _ (h.hv s) X (hsl ▸ hXl)
  obtain ⟨c', hc'⟩ := onL_lineOf_iff _ (h.hv s) Y (hsl ▸ hYl)
  rw [chi_spec hXm hs hc, chi_spec hYm hs hc']
  rintro rfl
  exact hXY (hc.symm.trans hc')

theorem Ctx.mem_line (h : Ctx fr T N0 U V) {s : Ω} {c : Fin 3} {X : Fin 8} (hc : fr s c = X) :
    OnL (lineOf (fr s)) X := hc ▸ onL_lineOf _ (h.hv s) c

/-- The line of a term through two given points. -/
theorem Ctx.line_eq (h : Ctx fr T N0 U V) {s : Ω} {n : Fin 7} {X Y : Fin 8} (hXY : X ≠ Y)
    (hsX : OnL (lineOf (fr s)) X) (hsY : OnL (lineOf (fr s)) Y) (hnX : OnL n X)
    (hnY : OnL n Y) : lineOf (fr s) = n :=
  line_unique _ _ X Y hXY hsX hsY hnX hnY

/-- The colour at a point `Y` of a term on a line with two single-coloured points. -/
theorem Ctx.third (h : Ctx fr T N0 U V) {s : Ω} {c1 c2 k c : Fin 3} {X1 X2 Y : Fin 8}
    (h1 : fr s c1 = X1) (h2 : fr s c2 = X2) (hY : fr s c = Y) (hY1 : Y ≠ X1) (hY2 : Y ≠ X2)
    (hk1 : k ≠ c1) (hk2 : k ≠ c2) (h12 : c1 ≠ c2) : c = k := by
  have hc1 : c ≠ c1 := by rintro rfl; exact hY1 (hY.symm.trans h1)
  have hc2 : c ≠ c2 := by rintro rfl; exact hY2 (hY.symm.trans h2)
  exact fin3_eq k c1 c2 c hk1 hk2 h12 hc1 hc2

end Ctx

/-! ## The configuration around a point `a` of `N₀` -/

section Config

variable {Ω : Type} [DecidableEq Ω] {fr : Ω → Fin 3 → Fin 8} {T : Finset Ω}
  {N0 : Fin 7} {U V : Fin 8}

local notation "χ" => chi (fr := fr) (T := T)

/-- The terms on `OUV` with `U` at the colour `χ(a + V)`. -/
noncomputable def tauSet (fr : Ω → Fin 3 → Fin 8) (T : Finset Ω) (U V a : Fin 8) : Finset Ω :=
  (onLine fr T (lineIdx U V)).filter (fun s => fr s (chi (fr := fr) (T := T) (a ^^^ V)) = U)

/-- The facts about colours at one point `a ∈ N₀`, `a ≠ O`. -/
structure Cols (fr : Ω → Fin 3 → Fin 8) (T : Finset Ω) (U V a : Fin 8) : Prop where
  mO : Mono fr T (U ^^^ V)
  ma : Mono fr T a
  mbU : Mono fr T (a ^^^ U)
  mbV : Mono fr T (a ^^^ V)
  ma' : Mono fr T (a ^^^ (U ^^^ V))
  hOU : chi (fr := fr) (T := T) (U ^^^ V) ≠ chi (fr := fr) (T := T) (a ^^^ U)
  hOV : chi (fr := fr) (T := T) (U ^^^ V) ≠ chi (fr := fr) (T := T) (a ^^^ V)
  hUV : chi (fr := fr) (T := T) (a ^^^ U) ≠ chi (fr := fr) (T := T) (a ^^^ V)
  haO : chi (fr := fr) (T := T) a = chi (fr := fr) (T := T) (U ^^^ V)

theorem cols_of (h : Ctx fr T N0 U V) (hS : ShapeUV N0 U V) {a : Fin 8} (ha : OnL N0 a)
    (haO : a ≠ U ^^^ V) : Cols fr T U V a := by
  obtain ⟨a0, aU, aV, O0, OU, OV, bU0, bUU, bUV, bV0, bVU, bVV, a'0, a'U, a'V, bUbV, ObU, ObV,
    abU, abV, -, nbU, nbV, -, -, -, -, -⟩ := ptFacts N0 U V a hS ha haO
  have mO := h.hmono _ O0 OU OV
  have ma := h.hmono _ a0 aU aV
  have mbU := h.hmono _ bU0 bUU bUV
  have mbV := h.hmono _ bV0 bVU bVV
  have ma' := h.hmono _ a'0 a'U a'V
  have hOU := h.chi_ne O0 bU0 ObU mO mbU (fun hh => nbU hh.2)
  have hOV := h.chi_ne O0 bV0 ObV mO mbV (fun hh => nbV hh.2)
  have hUV := h.chi_ne bU0 bV0 bUbV mbU mbV (fun hh => nbU hh.1)
  have h1 := h.chi_ne a0 bU0 abU ma mbU (fun hh => nbU hh.2)
  have h2 := h.chi_ne a0 bV0 abV ma mbV (fun hh => nbV hh.2)
  exact ⟨mO, ma, mbU, mbV, ma', hOU, hOV, hUV, fin3_eq _ _ _ _ hOU hOV hUV h1 h2⟩

/-- `N₀` carries no term. -/
theorem no_term_N0 (h : Ctx fr T N0 U V) (hS : ShapeUV N0 U V) {a : Fin 8} (ha : OnL N0 a)
    (haO : a ≠ U ^^^ V) (hc : Cols fr T U V a) {s : Ω} (hs : s ∈ T) : lineOf (fr s) ≠ N0 := by
  intro hl
  have e1 := h.forced hc.mO hs (hl ▸ hS.2.2.2.1)
  have e2 := h.forced hc.ma hs (hl ▸ ha)
  rw [hc.haO] at e2
  exact haO (e2.symm.trans e1)

/-- On the line `aU` the point `U` has colour `χ(a + V)`. -/
theorem colour_U (h : Ctx fr T N0 U V) (hS : ShapeUV N0 U V) {a : Fin 8} (ha : OnL N0 a)
    (haO : a ≠ U ^^^ V) (hc : Cols fr T U V a) {s : Ω} (hs : s ∈ T)
    (hl : lineOf (fr s) = lineIdx a U) : fr s (χ (a ^^^ V)) = U := by
  obtain ⟨a0, aU, -, -, -, -, -, bUU, -, -, -, -, -, -, -, -, -, -, abU, -⟩ :=
    ptFacts N0 U V a hS ha haO
  obtain ⟨la, lU, lbU⟩ := line_through a U a0 hS.1 aU
  have e1 := h.forced hc.ma hs (hl ▸ la)
  have e2 := h.forced hc.mbU hs (hl ▸ lbU)
  obtain ⟨c, hcU⟩ := onL_lineOf_iff _ (h.hv s) U (hl ▸ lU)
  have := h.third e1 e2 hcU (Ne.symm aU) (Ne.symm bUU) (by rw [hc.haO]; exact Ne.symm hc.hOV)
    (Ne.symm hc.hUV) (by rw [hc.haO]; exact hc.hOU)
  rw [← this]; exact hcU

/-- On the line `aV` the point `V` has colour `χ(a + U)`. -/
theorem colour_V (h : Ctx fr T N0 U V) (hS : ShapeUV N0 U V) {a : Fin 8} (ha : OnL N0 a)
    (haO : a ≠ U ^^^ V) (hc : Cols fr T U V a) {s : Ω} (hs : s ∈ T)
    (hl : lineOf (fr s) = lineIdx a V) : fr s (χ (a ^^^ U)) = V := by
  obtain ⟨a0, -, aV, -, -, -, -, -, -, -, -, bVV, -, -, -, -, -, -, -, abV, -⟩ :=
    ptFacts N0 U V a hS ha haO
  obtain ⟨la, lV, lbV⟩ := line_through a V a0 hS.2.1 aV
  have e1 := h.forced hc.ma hs (hl ▸ la)
  have e2 := h.forced hc.mbV hs (hl ▸ lbV)
  obtain ⟨c, hcV⟩ := onL_lineOf_iff _ (h.hv s) V (hl ▸ lV)
  have := h.third e1 e2 hcV (Ne.symm aV) (Ne.symm bVV) (by rw [hc.haO]; exact Ne.symm hc.hOU)
    hc.hUV (by rw [hc.haO]; exact hc.hOV)
  rw [← this]; exact hcV

/-- On `OUV`: `U` at `χ(a + V)` iff `V` at `χ(a + U)`. -/
theorem colour_OUV (h : Ctx fr T N0 U V) (hS : ShapeUV N0 U V) {a : Fin 8} (ha : OnL N0 a)
    (haO : a ≠ U ^^^ V) (hc : Cols fr T U V a) {s : Ω} (hs : s ∈ T)
    (hl : lineOf (fr s) = lineIdx U V) :
    (fr s (χ (a ^^^ V)) = U ↔ fr s (χ (a ^^^ U)) = V) ∧
      (fr s (χ (a ^^^ V)) = U ∨ fr s (χ (a ^^^ U)) = U) := by
  obtain ⟨-, -, -, O0, OU, OV, -⟩ := ptFacts N0 U V a hS ha haO
  obtain ⟨lU, lV, lO⟩ := line_through U V hS.1 hS.2.1 hS.2.2.1
  have eO := h.forced hc.mO hs (hl ▸ lO)
  obtain ⟨cU, hcU⟩ := onL_lineOf_iff _ (h.hv s) U (hl ▸ lU)
  obtain ⟨cV, hcV⟩ := onL_lineOf_iff _ (h.hv s) V (hl ▸ lV)
  have hUV' : U ≠ V := hS.2.2.1
  have cUO : cU ≠ χ (U ^^^ V) := by rintro rfl; exact OU (eO.symm.trans hcU)
  have cVO : cV ≠ χ (U ^^^ V) := by rintro rfl; exact OV (eO.symm.trans hcV)
  have cUV : cU ≠ cV := by rintro rfl; exact hUV' (hcU.symm.trans hcV)
  refine ⟨⟨fun hU => ?_, fun hV => ?_⟩, ?_⟩
  · have : cU = χ (a ^^^ V) := valid_inj _ (h.hv s) _ _ (hcU.trans hU.symm)
    have hcV' : cV = χ (a ^^^ U) :=
      fin3_eq _ _ _ _ (Ne.symm hc.hOU) hc.hUV hc.hOV cVO (by rw [← this]; exact Ne.symm cUV)
    rw [← hcV']; exact hcV
  · have : cV = χ (a ^^^ U) := valid_inj _ (h.hv s) _ _ (hcV.trans hV.symm)
    have hcU' : cU = χ (a ^^^ V) :=
      fin3_eq _ _ _ _ (Ne.symm hc.hOV) (Ne.symm hc.hUV) hc.hOU cUO (by rw [← this]; exact cUV)
    rw [← hcU']; exact hcU
  · by_cases hk : cU = χ (a ^^^ V)
    · left; rw [← hk]; exact hcU
    · right
      have : cU = χ (a ^^^ U) := fin3_eq _ _ _ _ (Ne.symm hc.hOU) hc.hUV hc.hOV cUO hk
      rw [← this]; exact hcU

end Config


/-! ## Pair groups and the conditions (G) around `a` -/

section Pairs

variable {Ω : Type} [DecidableEq Ω] {fr : Ω → Fin 3 → Fin 8} {T : Finset Ω}
  {N0 : Fin 7} {U V : Fin 8}

local notation "χ" => chi (fr := fr) (T := T)

theorem mem_onLine {n : Fin 7} {s : Ω} : s ∈ onLine fr T n ↔ s ∈ T ∧ lineOf (fr s) = n := by
  simp [onLine]

/-- The data at `a` and at `a' = a + O`. -/
structure AData (fr : Ω → Fin 3 → Fin 8) (T : Finset Ω) (N0 : Fin 7) (U V a : Fin 8) :
    Prop where
  h : Ctx fr T N0 U V
  hS : ShapeUV N0 U V
  ha : OnL N0 a
  haO : a ≠ U ^^^ V
  hc : Cols fr T U V a
  ha' : OnL N0 (a ^^^ (U ^^^ V))
  ha'O : a ^^^ (U ^^^ V) ≠ U ^^^ V
  hc' : Cols fr T U V (a ^^^ (U ^^^ V))
  pf : PtFacts N0 U V a
  lf : LineFacts N0 U V a

theorem aData_of (h : Ctx fr T N0 U V) (hS : ShapeUV N0 U V) {a : Fin 8} (ha : OnL N0 a)
    (haO : a ≠ U ^^^ V) : AData fr T N0 U V a := by
  have pf := ptFacts N0 U V a hS ha haO
  have ha' : OnL N0 (a ^^^ (U ^^^ V)) := pf.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.1
  have ha'O : a ^^^ (U ^^^ V) ≠ U ^^^ V := pf.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.1
  exact ⟨h, hS, ha, haO, cols_of h hS ha haO, ha', ha'O, cols_of h hS ha' ha'O, pf,
    lineFacts N0 U V a hS ha haO⟩

variable {a : Fin 8}

/-- A term with `U` at `χ(a + V)` lies on `OUV` (in `τ(a)`) or on `aU`. -/
theorem AData.at_U (d : AData fr T N0 U V a) {s : Ω} (hs : s ∈ T)
    (hU : fr s (χ (a ^^^ V)) = U) :
    s ∈ tauSet fr T U V a ∨ lineOf (fr s) = lineIdx a U := by
  rcases d.lf.1 _ (d.h.mem_line hU) with hl | hl | hl
  · left; exact mem_filter.mpr ⟨mem_onLine.mpr ⟨hs, hl⟩, hU⟩
  · right; exact hl
  · exfalso
    have e := colour_U d.h d.hS d.ha' d.ha'O d.hc' hs hl
    rw [(xor_facts a U V).2.1] at e
    exact d.hc.hUV (valid_inj _ (d.h.hv s) _ _ (e.trans hU.symm))

/-- A term with `V` at `χ(a + U)` lies on `OUV` (in `τ(a)`) or on `aV`. -/
theorem AData.at_V (d : AData fr T N0 U V a) {s : Ω} (hs : s ∈ T)
    (hV : fr s (χ (a ^^^ U)) = V) :
    s ∈ tauSet fr T U V a ∨ lineOf (fr s) = lineIdx a V := by
  rcases d.lf.2.1 _ (d.h.mem_line hV) with hl | hl | hl
  · left
    exact mem_filter.mpr ⟨mem_onLine.mpr ⟨hs, hl⟩,
      (colour_OUV d.h d.hS d.ha d.haO d.hc hs hl).1.mpr hV⟩
  · right; exact hl
  · exfalso
    have e := colour_V d.h d.hS d.ha' d.ha'O d.hc' hs hl
    rw [(xor_facts a U V).1] at e
    exact d.hc.hUV (valid_inj _ (d.h.hv s) _ _ (hV.trans e.symm))

/-- A term with `a` at `χ(a)` lies on `aU` or on `aV`. -/
theorem AData.at_a (d : AData fr T N0 U V a) {s : Ω} (hs : s ∈ T) (ha : fr s (χ a) = a) :
    lineOf (fr s) = lineIdx a U ∨ lineOf (fr s) = lineIdx a V := by
  rcases d.lf.2.2.1 _ (d.h.mem_line ha) with hl | hl | hl
  · exact (no_term_N0 d.h d.hS d.ha d.haO d.hc hs hl).elim
  · left; exact hl
  · right; exact hl

theorem AData.lines_ne (d : AData fr T N0 U V a) :
    lineIdx a U ≠ lineIdx a V ∧ lineIdx a U ≠ lineIdx U V ∧ lineIdx a V ≠ lineIdx U V := by
  have hnd := d.lf.2.2.2.2
  simp only [List.nodup_cons, List.mem_cons, List.not_mem_nil, or_false, not_or] at hnd
  exact ⟨hnd.2.2.2.1.1, Ne.symm hnd.2.2.1.1, Ne.symm hnd.2.2.1.2.1⟩

theorem AData.pair_a (d : AData fr T N0 U V a) {tU tV : Ω}
    (hU : onLine fr T (lineIdx a U) = {tU}) (hV : onLine fr T (lineIdx a V) = {tV}) :
    PairGroup fr T tU tV := by
  have mU := mem_onLine.mp (hU ▸ mem_singleton_self tU)
  have mV := mem_onLine.mp (hV ▸ mem_singleton_self tV)
  obtain ⟨a0, aU, aV, -⟩ := d.pf
  have eU := d.h.forced d.hc.ma mU.1 (mU.2 ▸ (line_through a U a0 d.hS.1 aU).1)
  have eV := d.h.forced d.hc.ma mV.1 (mV.2 ▸ (line_through a V a0 d.hS.2.1 aV).1)
  refine ⟨fun e => d.lines_ne.1 (mU.2.symm.trans (e ▸ mV.2)), χ a, eU.trans eV.symm, ?_⟩
  intro s hs hsa
  rw [eU] at hsa
  rcases d.at_a hs hsa with hl | hl
  · left; exact mem_singleton.mp (hU ▸ mem_onLine.mpr ⟨hs, hl⟩)
  · right; exact mem_singleton.mp (hV ▸ mem_onLine.mpr ⟨hs, hl⟩)

theorem AData.pair_U (d : AData fr T N0 U V a) {tU τ : Ω}
    (hU : onLine fr T (lineIdx a U) = {tU}) (hτ : tauSet fr T U V a = {τ}) :
    PairGroup fr T tU τ := by
  have mU := mem_onLine.mp (hU ▸ mem_singleton_self tU)
  have mτ := mem_filter.mp (hτ ▸ mem_singleton_self τ)
  have mτ' := mem_onLine.mp mτ.1
  have eU := colour_U d.h d.hS d.ha d.haO d.hc mU.1 mU.2
  refine ⟨fun e => d.lines_ne.2.1 (mU.2.symm.trans (e ▸ mτ'.2)), χ (a ^^^ V),
    eU.trans mτ.2.symm, ?_⟩
  intro s hs hsU
  rw [eU] at hsU
  rcases d.at_U hs hsU with h1 | hl
  · right; exact mem_singleton.mp (hτ ▸ h1)
  · left; exact mem_singleton.mp (hU ▸ mem_onLine.mpr ⟨hs, hl⟩)

theorem AData.pair_V (d : AData fr T N0 U V a) {tV τ : Ω}
    (hV : onLine fr T (lineIdx a V) = {tV}) (hτ : tauSet fr T U V a = {τ}) :
    PairGroup fr T tV τ := by
  have mV := mem_onLine.mp (hV ▸ mem_singleton_self tV)
  have mτ := mem_filter.mp (hτ ▸ mem_singleton_self τ)
  have mτ' := mem_onLine.mp mτ.1
  have eV := colour_V d.h d.hS d.ha d.haO d.hc mV.1 mV.2
  have eτ := (colour_OUV d.h d.hS d.ha d.haO d.hc mτ'.1 mτ'.2).1.mp mτ.2
  refine ⟨fun e => d.lines_ne.2.2 (mV.2.symm.trans (e ▸ mτ'.2)), χ (a ^^^ U),
    eV.trans eτ.symm, ?_⟩
  intro s hs hsV
  rw [eV] at hsV
  rcases d.at_V hs hsV with h1 | hl
  · right; exact mem_singleton.mp (hτ ▸ h1)
  · left; exact mem_singleton.mp (hV ▸ mem_onLine.mpr ⟨hs, hl⟩)

theorem AData.triangle (d : AData fr T N0 U V a) {tU tV τ : Ω}
    (hU : onLine fr T (lineIdx a U) = {tU}) (hV : onLine fr T (lineIdx a V) = {tV})
    (hτ : tauSet fr T U V a = {τ}) : HasTriangle fr T :=
  ⟨tU, (mem_onLine.mp (hU ▸ mem_singleton_self tU)).1,
    tV, (mem_onLine.mp (hV ▸ mem_singleton_self tV)).1,
    τ, (mem_onLine.mp (mem_filter.mp (hτ ▸ mem_singleton_self τ)).1).1,
    d.pair_a hU hV, d.pair_U hU hτ, d.pair_V hV hτ⟩

theorem two_le_card_of {S : Finset Ω} {t t' : Ω} (ht : t ∈ S) (ht' : t' ∈ S) (hne : t' ≠ t) :
    2 ≤ S.card := by
  have : ({t, t'} : Finset Ω) ⊆ S := by
    intro x hx; simp only [mem_insert, mem_singleton] at hx
    rcases hx with rfl | rfl <;> assumption
  have h2 : ({t, t'} : Finset Ω).card = 2 := card_pair (Ne.symm hne)
  have := card_le_card this
  omega

/-- (G) at the point `U` of a term on `aU`. -/
theorem AData.G_U (d : AData fr T N0 U V a) (hne : (onLine fr T (lineIdx a U)).Nonempty) :
    2 ≤ (onLine fr T (lineIdx a U)).card ∨ 1 ≤ (tauSet fr T U V a).card := by
  obtain ⟨t, ht⟩ := hne
  have mt := mem_onLine.mp ht
  have eU := colour_U d.h d.hS d.ha d.haO d.hc mt.1 mt.2
  obtain ⟨t', ht', hne', he⟩ := d.h.hG t mt.1 (χ (a ^^^ V))
  rw [eU] at he
  rcases d.at_U ht' he with h1 | hl
  · right; exact card_pos.mpr ⟨t', h1⟩
  · left; exact two_le_card_of ht (mem_onLine.mpr ⟨ht', hl⟩) hne'

/-- (G) at the point `V` of a term on `aV`. -/
theorem AData.G_V (d : AData fr T N0 U V a) (hne : (onLine fr T (lineIdx a V)).Nonempty) :
    2 ≤ (onLine fr T (lineIdx a V)).card ∨ 1 ≤ (tauSet fr T U V a).card := by
  obtain ⟨t, ht⟩ := hne
  have mt := mem_onLine.mp ht
  have eV := colour_V d.h d.hS d.ha d.haO d.hc mt.1 mt.2
  obtain ⟨t', ht', hne', he⟩ := d.h.hG t mt.1 (χ (a ^^^ U))
  rw [eV] at he
  rcases d.at_V ht' he with h1 | hl
  · right; exact card_pos.mpr ⟨t', h1⟩
  · left; exact two_le_card_of ht (mem_onLine.mpr ⟨ht', hl⟩) hne'

/-- The terms on `OUV` split into `τ(a)` and `τ(a')`. -/
theorem AData.card_OUV (d : AData fr T N0 U V a) :
    (onLine fr T (lineIdx U V)).card =
      (tauSet fr T U V a).card + (tauSet fr T U V (a ^^^ (U ^^^ V))).card := by
  classical
  rw [← card_filter_add_card_filter_not (s := onLine fr T (lineIdx U V))
    (fun s => fr s (χ (a ^^^ V)) = U)]
  congr 1
  congr 1
  ext s
  simp only [tauSet, mem_filter, (xor_facts a U V).2.1]
  constructor
  · rintro ⟨hs, hn⟩
    refine ⟨hs, ?_⟩
    have ms := mem_onLine.mp hs
    rcases (colour_OUV d.h d.hS d.ha d.haO d.hc ms.1 ms.2).2 with h1 | h1
    · exact (hn h1).elim
    · exact h1
  · rintro ⟨hs, h1⟩
    refine ⟨hs, fun h2 => d.hc.hUV ?_⟩
    have ms := mem_onLine.mp hs
    exact valid_inj _ (d.h.hv s) _ _ (h1.trans h2.symm)

end Pairs

/-! ## The main theorem -/

section Main

variable {Ω : Type} [DecidableEq Ω] {fr : Ω → Fin 3 → Fin 8} {T : Finset Ω}

omit [DecidableEq Ω] in
theorem mem_lines' {n : Fin 7} : n ∈ lines fr T ↔ ∃ s ∈ T, lineOf (fr s) = n := by
  simp [lines]

theorem exists_N0 (hL : 6 ≤ (lines fr T).card) :
    ∃ N0 : Fin 7, ∀ n, n ≠ N0 → ∃ s ∈ T, lineOf (fr s) = n := by
  classical
  by_cases hall : ∀ n, n ∈ lines fr T
  · exact ⟨0, fun n _ => mem_lines'.mp (hall n)⟩
  push Not at hall
  obtain ⟨N0, hN0⟩ := hall
  refine ⟨N0, fun n hn => ?_⟩
  by_contra hno
  have hno' : n ∉ lines fr T := fun h => hno (mem_lines'.mp h)
  have hsub : lines fr T ⊆ (univ.erase N0).erase n := by
    intro x hx
    simp only [mem_erase, mem_univ, and_true]
    exact ⟨fun e => hno' (e ▸ hx), fun e => hN0 (e ▸ hx)⟩
  have h1 := card_le_card hsub
  rw [card_erase_of_mem (by simp [hn]), card_erase_of_mem (mem_univ _), card_univ,
    Fintype.card_fin] at h1
  omega

theorem exists_UV (hv : ∀ t, Valid (fr t)) {N0 : Fin 7}
    (hit : ∀ n, n ≠ N0 → ∃ s ∈ T, lineOf (fr s) = n) (h9 : (groups fr T).card ≤ 9) :
    ∃ U V : Fin 8, ∀ X : Fin 8, X ≠ 0 → X ≠ U → X ≠ V → Mono fr T X := by
  classical
  let NM := univ.filter (fun X : Fin 8 => X ≠ 0 ∧ ¬Mono fr T X)
  have hgc : (groups fr T).card =
      ∑ X, ((groups fr T).filter (fun g => g.1 = X)).card :=
    card_eq_sum_card_fiberwise (fun _ _ => mem_univ _)
  have hlb : ∀ X ∈ (univ : Finset (Fin 8)),
      ((if X = 0 then 0 else 1) + if X ∈ NM then 1 else 0) ≤
        ((groups fr T).filter (fun g => g.1 = X)).card := by
    intro X _
    by_cases hX : X = 0
    · simp [hX, NM]
    · have hcov : ∃ t ∈ T, ∃ c, fr t c = X := by
        obtain ⟨n, hn0, hn⟩ := cover N0 X hX
        obtain ⟨s, hs, hsl⟩ := hit n hn0
        obtain ⟨c, hc⟩ := onL_lineOf_iff _ (hv s) X (hsl ▸ hn)
        exact ⟨s, hs, c, hc⟩
      obtain ⟨t, ht, c, hc⟩ := hcov
      by_cases hm : Mono fr T X
      · have : X ∉ NM := by simp [NM, hm]
        simp only [hX, this, ite_false]
        exact one_le_fiber ht hc
      · have : X ∈ NM := by simp [NM, hX, hm]
        simp only [hX, this, ite_false, ite_true]
        exact two_le_fiber_of_not_mono hm
  have hs := sum_le_sum hlb
  rw [sum_add_distrib, ← hgc] at hs
  have h7 : ∑ X : Fin 8, (if X = 0 then 0 else 1) = 7 := by decide
  have hNM : ∑ X : Fin 8, (if X ∈ NM then 1 else 0) = NM.card := by
    rw [sum_boole]; simp
  rw [h7, hNM] at hs
  have hc2 : NM.card ≤ 2 := by omega
  have key : ∃ U V : Fin 8, NM ⊆ {U, V} := by
    interval_cases hk : NM.card
    · exact ⟨0, 0, by rw [card_eq_zero.mp hk]; exact empty_subset _⟩
    · obtain ⟨x, hx⟩ := card_eq_one.mp hk
      exact ⟨x, x, by rw [hx]; intro y hy; simp_all⟩
    · obtain ⟨x, y, -, hxy⟩ := card_eq_two.mp hk
      exact ⟨x, y, by rw [hxy]⟩
  obtain ⟨U, V, hUV⟩ := key
  refine ⟨U, V, fun X hX0 hXU hXV => ?_⟩
  by_contra hm
  have : X ∈ NM := by simp [NM, hX0, hm]
  have := hUV this
  simp only [mem_insert, mem_singleton] at this
  rcases this with h | h
  · exact hXU h
  · exact hXV h

theorem pt_ne_of_avoid {n : Fin 7} {X : Fin 8} (h : ¬OnL n X) (i : Fin 3) : pt n i ≠ X := by
  rintro rfl; exact h (pt_onL n i)

/-- **Fable's table, rows with eight terms.** -/
theorem eightCore : EightCore := by
  intro Ω _ fr T hv hG h8 hL h9
  classical
  obtain ⟨N0, hit⟩ := exists_N0 hL
  obtain ⟨U, V, hmono⟩ := exists_UV hv hit h9
  have h : Ctx fr T N0 U V := ⟨hv, hG, hit, hmono⟩
  rcases twoAvoid N0 U V with ⟨n1, n2, h12, h1, h2, a1, a2⟩ | hS
  · exfalso
    have mono1 : ∀ i, Mono fr T (pt n1 i) := fun i =>
      hmono _ (onL_ne_zero _ _ (pt_onL n1 i)) (pt_ne_of_avoid a1.1 i) (pt_ne_of_avoid a1.2 i)
    have mono2 : ∀ i, Mono fr T (pt n2 i) := fun i =>
      hmono _ (onL_ne_zero _ _ (pt_onL n2 i)) (pt_ne_of_avoid a2.1 i) (pt_ne_of_avoid a2.2 i)
    refine twoLines N0 n1 n2 h12 h1 h2 (fun i => chi (fr := fr) (T := T) (pt n1 i)) ?_
      (fun j => chi (fr := fr) (T := T) (pt n2 j)) ?_ ?_ ?_
    · intro i j hij
      exact h.chi_ne (onL_ne_zero _ _ (pt_onL n1 i)) (onL_ne_zero _ _ (pt_onL n1 j))
        (fun e => hij (pt_inj _ _ _ e)) (mono1 i) (mono1 j) (not_both_of_line N0 n1 i j h1 hij)
    · intro i j hij
      exact h.chi_ne (onL_ne_zero _ _ (pt_onL n2 i)) (onL_ne_zero _ _ (pt_onL n2 j))
        (fun e => hij (pt_inj _ _ _ e)) (mono2 i) (mono2 j) (not_both_of_line N0 n2 i j h2 hij)
    · intro i j e
      simp only [e]
    · intro i j hne hN
      exact h.chi_ne (onL_ne_zero _ _ (pt_onL n1 i)) (onL_ne_zero _ _ (pt_onL n2 j)) hne
        (mono1 i) (mono2 j) hN
  · obtain ⟨a, ha, haO⟩ := exists_a N0 (U ^^^ V)
    have d := aData_of h hS ha haO
    have d' := aData_of h hS d.ha' d.ha'O
    -- the multiplicities
    have hsum := card_eq_sum_onLine (fr := fr) (T := T)
    have hnd := d.lf.2.2.2.2
    have hall := d.lf.2.2.2.1
    have huniv : (univ : Finset (Fin 7)) = [N0, lineIdx (a ^^^ U) (a ^^^ V), lineIdx U V,
        lineIdx a U, lineIdx a V, lineIdx (a ^^^ (U ^^^ V)) U,
        lineIdx (a ^^^ (U ^^^ V)) V].toFinset := by
      ext n
      simp only [mem_univ, List.mem_toFinset, List.mem_cons, List.not_mem_nil, or_false,
        true_iff]
      exact hall n
    rw [huniv, List.sum_toFinset _ hnd] at hsum
    simp only [List.map_cons, List.map_nil, List.sum_cons, List.sum_nil] at hsum
    have h0 : (onLine fr T N0).card = 0 := by
      rw [card_eq_zero, eq_empty_iff_forall_notMem]
      intro s hs
      have ms := mem_onLine.mp hs
      exact no_term_N0 h hS ha haO d.hc ms.1 ms.2
    have hpos : ∀ n, n ≠ N0 → 1 ≤ (onLine fr T n).card := by
      intro n hn
      obtain ⟨s, hs, hsl⟩ := hit n hn
      exact card_pos.mpr ⟨s, mem_onLine.mpr ⟨hs, hsl⟩⟩
    have hne : ∀ n, n ≠ N0 → (onLine fr T n).Nonempty := fun n hn =>
      card_pos.mp (hpos n hn)
    simp only [List.nodup_cons, List.mem_cons, List.not_mem_nil, or_false, not_or] at hnd
    obtain ⟨⟨n1, n2, n3, n4, n5, n6⟩, -⟩ := hnd
    have p1 := hpos _ (Ne.symm n1)
    have p2 := hpos _ (Ne.symm n2)
    have p3 := hpos _ (Ne.symm n3)
    have p4 := hpos _ (Ne.symm n4)
    have p5 := hpos _ (Ne.symm n5)
    have p6 := hpos _ (Ne.symm n6)
    have gU := d.G_U (hne _ (Ne.symm n3))
    have gV := d.G_V (hne _ (Ne.symm n4))
    have gU' := d'.G_U (hne _ (Ne.symm n5))
    have gV' := d'.G_V (hne _ (Ne.symm n6))
    have hO := d.card_OUV
    have hcase : ((onLine fr T (lineIdx a U)).card = 1 ∧ (onLine fr T (lineIdx a V)).card = 1 ∧
        (tauSet fr T U V a).card = 1) ∨
        ((onLine fr T (lineIdx (a ^^^ (U ^^^ V)) U)).card = 1 ∧
          (onLine fr T (lineIdx (a ^^^ (U ^^^ V)) V)).card = 1 ∧
          (tauSet fr T U V (a ^^^ (U ^^^ V))).card = 1) := by
      omega
    rcases hcase with ⟨c1, c2, c3⟩ | ⟨c1, c2, c3⟩
    · obtain ⟨tU, htU⟩ := card_eq_one.mp c1
      obtain ⟨tV, htV⟩ := card_eq_one.mp c2
      obtain ⟨τ, hτ⟩ := card_eq_one.mp c3
      exact d.triangle htU htV hτ
    · obtain ⟨tU, htU⟩ := card_eq_one.mp c1
      obtain ⟨tV, htV⟩ := card_eq_one.mp c2
      obtain ⟨τ, hτ⟩ := card_eq_one.mp c3
      exact d'.triangle htU htV hτ

end Main

end YangBounds.A10
