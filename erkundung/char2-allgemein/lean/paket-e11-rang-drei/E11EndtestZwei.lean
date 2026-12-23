module

public import YangBounds.E11RangEins

@[expose] public section

/-! # E₁₁, the case `u = 2`, rank one: Dot's short end test for Astra §5.1 (abstract core)

Außerhalb der Stufen, ungeprüft, kein Status.

Prose source: `erkundung/char2-allgemein/chatgpt-e11-endtests-kurz.md` §2 (Dot), replacing the
test of `erkundung/a10-a12/codex-astra-e11-c12-f2.md` §5.1, paragraphs 3–5 (117 pairs, 48 path
planes).

Setting of Dot §2. After Astra's reduction (`C = (0,0,1)`, `P = (1,1,0)`, `T₁ = Pj + fB₁`,
`T₂ = Pj + gB₂`) every place of `Ω` carries five binary linear forms in the two inner variables:
the left forms `x, y` (contractions of the left value with the outer forms `X`, `Y`) and the right
forms `J, B, C'` (values of `j`, `(B₁)_Y`, `(B₂)_X`). Parallelism of `T₁`, `T₂` to the left value
gives at every place
  `x · f · B = (x + y) · J`,  `y · g · C' = (x + y) · J`       (Dot (3))
with two fixed scalars `f, g ≠ 0`. The projection (Dot (1)) sends the product of the place to the
`12`-bit row `((x+y)⊗J, x⊗B, y⊗C')`; the three targets (Dot (2)) are `(d,0,0)`, `(0,d,0)`,
`(0,0,d)` with `d = s⊗t + t⊗s`, codes `0x006`, `0x060`, `0x600`.

Encoding. A binary linear form in the inner variables `s, t` is a `2`-bit code: `0 ↦ 0`, `1 ↦ s`,
`2 ↦ t`, `3 ↦ s + t`; addition of forms is `xor` of codes (`lf_xor`). Over a field `k` the inner
variables are two linearly independent polynomials `s = s₀ + s₁ z`, `t = t₀ + t₁ z` in `k[z]`
(for instance `g₀, g₁` of `E11BinaerPunkt.aT_raw`, or `1, z` after dehomogenisation).

Main results:

* `check_ok` (finite, `decide`): for every seed place `(x₀, y₀, J₀, B₀, C₀)` with nonzero labels and
  `x₀ ≠ y₀` (all `162`, no normalisation `x₀ = s`, `y₀ = t` needed), every place whose labels
  satisfy the two exponent equalities (Dot (4), in cross-multiplied form `msEq`) has its row in
  `{0, v, w, v xor w}`, where `v` is the row of the seed and `w` is the first other admissible row.
* `dot_table_ok` (finite, `decide`): Dot's table of `27` certificates (seeds with `x₀ = s`,
  `y₀ = t`) is correct as stated.
* `counts_of_prod`: the exponent lemma. A product of four of the forms `s, t, s + t` determines
  the multiset of its factors (root multiplicities in `k[z]`; at most one of the three forms is
  constant).
* `row_zero_or_full` (finite): by Dot §2.2 a place contributes a nonzero row only if
  `x, y, x + y, J, B, C'` are all nonzero.
* `sec2_core`: under Dot (3) at every place, the span of the rows (over any field `L` with
  `2 = 0`) does not contain all three targets. This is Dot's contradiction "rank ≤ 2 against three
  independent targets".

Not covered here: the passage from the algorithm to the data of `sec2_core` (Astra §5.1,
paragraphs 1–2, the projection (1) and the claim (2) that the projected products of all places must
span the three targets). In particular the right forms `J, B, C'` are binary only if the right
factors `β` of the algorithm are binary; the frame predicate `BinaryFrame` does not record this.
-/

noncomputable section

namespace YangBounds.E11EndtestZwei

open Module Polynomial

/-! ## Rows, admissibility and the finite test -/

section Finite

/-- Bit `i` of `n`, as `0` or `1`. -/
def bit (n i : ℕ) : ℕ := n / 2 ^ i % 2

/-- The `4`-bit tensor of two `2`-bit codes: bit `2i + j` is bit `i` of `a` times bit `j` of `b`.
For example `tensor 1 2 = 2`, `tensor 2 1 = 4`; the swapped diagonal `s⊗t + t⊗s` has code `6`. -/
def tensor (a b : ℕ) : ℕ :=
  bit a 0 * bit b 0 + 2 * (bit a 0 * bit b 1) + 4 * (bit a 1 * bit b 0) +
    8 * (bit a 1 * bit b 1)

/-- The projected row of a place (Dot (1)): `(x+y)⊗J | (x⊗B) << 4 | (y⊗C') << 8`. -/
def row (x y J B C : ℕ) : ℕ := tensor (x ^^^ y) J + 16 * tensor x B + 256 * tensor y C

/-- Number of entries equal to `l` among `a, b, c, d`. -/
def cnt (l a b c d : ℕ) : ℕ :=
  (if a = l then 1 else 0) + (if b = l then 1 else 0) + (if c = l then 1 else 0) +
    (if d = l then 1 else 0)

/-- The multisets `{a, b, c, d}` and `{a', b', c', d'}` agree on the labels `1, 2, 3`. -/
def msEq (a b c d a' b' c' d' : ℕ) : Bool :=
  [1, 2, 3].all fun l => cnt l a b c d == cnt l a' b' c' d'

/-- Dot (4) in cross-multiplied form: the place `(x, y, J, B, C)` is admissible for the seed
`(x₀, y₀, J₀, B₀, C₀)` iff `x·B·r₀·J₀ = x₀·B₀·r·J` and `y·C·r₀·J₀ = y₀·C₀·r·J` as products of
forms, `r = x + y`, `r₀ = x₀ + y₀`. -/
def adm (x₀ y₀ J₀ B₀ C₀ x y J B C : ℕ) : Bool :=
  msEq x B (x₀ ^^^ y₀) J₀ x₀ B₀ (x ^^^ y) J && msEq y C (x₀ ^^^ y₀) J₀ y₀ C₀ (x ^^^ y) J

/-- The three nonzero labels. -/
def labs : List ℕ := [1, 2, 3]

/-- All labels, zero included. -/
def labs0 : List ℕ := [0, 1, 2, 3]

/-- All label tuples with nonzero labels and `x ≠ y` (`162` of them). -/
def places : List (ℕ × ℕ × ℕ × ℕ × ℕ) :=
  labs.flatMap fun x => labs.flatMap fun y => if x = y then [] else
    labs.flatMap fun J => labs.flatMap fun B => labs.map fun C => (x, y, J, B, C)

/-- The row of a label tuple. -/
def rowT (p : ℕ × ℕ × ℕ × ℕ × ℕ) : ℕ := row p.1 p.2.1 p.2.2.1 p.2.2.2.1 p.2.2.2.2

/-- Admissibility of a label tuple for a seed tuple. -/
def admT (s p : ℕ × ℕ × ℕ × ℕ × ℕ) : Bool :=
  adm s.1 s.2.1 s.2.2.1 s.2.2.2.1 s.2.2.2.2 p.1 p.2.1 p.2.2.1 p.2.2.2.1 p.2.2.2.2

/-- The rows of all admissible places for a seed. -/
def admRows (s : ℕ × ℕ × ℕ × ℕ × ℕ) : List ℕ :=
  (places.filter fun p => admT s p).map rowT

/-- The second certificate vector: the first admissible row different from `0` and from the row
of the seed (or `0`). -/
def certW (s : ℕ × ℕ × ℕ × ℕ × ℕ) : ℕ :=
  ((admRows s).find? fun r => r != 0 && r != rowT s).getD 0

/-- The finite test: for every seed, every admissible row lies in `{0, v, w, v xor w}`. -/
def check : Bool :=
  places.all fun s => (admRows s).all fun r =>
    r == 0 || r == rowT s || r == certW s || r == (rowT s ^^^ certW s)

set_option maxRecDepth 100000 in
/-- **The finite test holds** (Dot §2.3, for all `162` seeds). -/
theorem check_ok : check = true := by decide

/-- Dot's table (`chatgpt-e11-endtests-kurz.md` §2.3): certificates `(v, w)` for the seeds
`x₀ = s`, `y₀ = t`, indexed by `(J₀, B₀, C₀)`. -/
def dotTable : List ((ℕ × ℕ × ℕ) × ℕ × ℕ) :=
  [((1,1,1), 0x415, 0x82a), ((1,1,2), 0x815, 0), ((1,1,3), 0xc15, 0),
   ((1,2,1), 0x245, 0x425), ((1,2,2), 0x825, 0), ((1,2,3), 0xa43, 0xc25),
   ((1,3,1), 0x435, 0x453), ((1,3,2), 0x835, 0x853), ((1,3,3), 0xc35, 0xc53),
   ((2,1,1), 0x41a, 0), ((2,1,2), 0x81a, 0), ((2,1,3), 0xa1c, 0xc1a),
   ((2,2,1), 0x24a, 0x42a), ((2,2,2), 0x415, 0x82a), ((2,2,3), 0xa2c, 0xc2a),
   ((2,3,1), 0x25c, 0x43a), ((2,3,2), 0x83a, 0), ((2,3,3), 0xa3c, 0xc3a),
   ((3,1,1), 0x41f, 0), ((3,1,2), 0x81f, 0), ((3,1,3), 0xc1f, 0),
   ((3,2,1), 0x24f, 0x42f), ((3,2,2), 0x82f, 0), ((3,2,3), 0xc2f, 0),
   ((3,3,1), 0x43f, 0), ((3,3,2), 0x83f, 0), ((3,3,3), 0x415, 0x82a)]

/-- Check of Dot's table: `27` entries, and for each seed every admissible row lies in
`{0, v, w, v xor w}`. -/
def checkDot : Bool :=
  dotTable.length == 27 &&
  dotTable.all fun e =>
    let s : ℕ × ℕ × ℕ × ℕ × ℕ := (1, 2, e.1.1, e.1.2.1, e.1.2.2)
    (admRows s).all fun r => r == 0 || r == e.2.1 || r == e.2.2 || r == (e.2.1 ^^^ e.2.2)

set_option maxRecDepth 100000 in
/-- **Dot's `27` certificates are correct** (nachgerechnet). -/
theorem dot_table_ok : checkDot = true := by decide

set_option maxRecDepth 100000 in
/-- Every tuple of nonzero labels with `x ≠ y` is in `places`. -/
theorem mem_places : ∀ x ∈ labs, ∀ y ∈ labs, ∀ J ∈ labs, ∀ B ∈ labs, ∀ C ∈ labs, x ≠ y →
    (x, y, J, B, C) ∈ places := by decide

/-- **Dot §2.2 in label form.** At a place with `(x = 0 ∨ B = 0) ↔ (x + y = 0 ∨ J = 0)` and
`(y = 0 ∨ C = 0) ↔ (x + y = 0 ∨ J = 0)` (the vanishing pattern of Dot (3) with `f, g ≠ 0`), the
row is zero unless all of `x, y, x + y, J, B, C` are nonzero. -/
theorem row_zero_or_full' : ∀ x ∈ labs0, ∀ y ∈ labs0, ∀ J ∈ labs0, ∀ B ∈ labs0, ∀ C ∈ labs0,
    ((x = 0 ∨ B = 0) ↔ (x ^^^ y = 0 ∨ J = 0)) → ((y = 0 ∨ C = 0) ↔ (x ^^^ y = 0 ∨ J = 0)) →
    row x y J B C = 0 ∨ (x ≠ 0 ∧ y ≠ 0 ∧ x ≠ y ∧ J ≠ 0 ∧ B ≠ 0 ∧ C ≠ 0) := by decide

theorem mem_labs0 (x : ℕ) (hx : x < 4) : x ∈ labs0 := by
  interval_cases x <;> decide

theorem row_zero_or_full {x y J B C : ℕ} (hx : x < 4) (hy : y < 4) (hJ : J < 4) (hB : B < 4)
    (hC : C < 4) (h1 : (x = 0 ∨ B = 0) ↔ (x ^^^ y = 0 ∨ J = 0))
    (h2 : (y = 0 ∨ C = 0) ↔ (x ^^^ y = 0 ∨ J = 0)) :
    row x y J B C = 0 ∨ (x ≠ 0 ∧ y ≠ 0 ∧ x ≠ y ∧ J ≠ 0 ∧ B ≠ 0 ∧ C ≠ 0) :=
  row_zero_or_full' x (mem_labs0 x hx) y (mem_labs0 y hy) J (mem_labs0 J hJ) B (mem_labs0 B hB)
    C (mem_labs0 C hC) h1 h2

/-- Labels below `4` that are nonzero lie in `labs`. -/
theorem mem_labs' : ∀ x ∈ labs0, x ≠ 0 → x ∈ labs := by decide

theorem mem_labs (x : ℕ) (hx : x < 4) (h0 : x ≠ 0) : x ∈ labs := mem_labs' x (mem_labs0 x hx) h0

/-- `xor` of labels stays below `4`. -/
theorem xor_lt' : ∀ x ∈ labs0, ∀ y ∈ labs0, x ^^^ y < 4 := by decide

theorem xor_lt (x : ℕ) (hx : x < 4) (y : ℕ) (hy : y < 4) : x ^^^ y < 4 :=
  xor_lt' x (mem_labs0 x hx) y (mem_labs0 y hy)

theorem xor_zero_iff' : ∀ x ∈ labs0, ∀ y ∈ labs0, (x ^^^ y = 0 ↔ x = y) := by decide

theorem xor_zero_iff (x : ℕ) (hx : x < 4) (y : ℕ) (hy : y < 4) : x ^^^ y = 0 ↔ x = y :=
  xor_zero_iff' x (mem_labs0 x hx) y (mem_labs0 y hy)

/-- For nonzero labels the counts of `1, 2, 3` add up to `4`. -/
theorem cnt_sum : ∀ a ∈ labs, ∀ b ∈ labs, ∀ c ∈ labs, ∀ d ∈ labs,
    cnt 1 a b c d + cnt 2 a b c d + cnt 3 a b c d = 4 := by decide

/-- Bit description of the rows: bit `4 m + 2 i + j` of the row is bit `i` of the left factor
times bit `j` of the right factor of block `m` (`m = 0, 1, 2`: `(x+y, J)`, `(x, B)`, `(y, C)`). -/
theorem row_bit : ∀ x ∈ labs0, ∀ y ∈ labs0, ∀ J ∈ labs0, ∀ B ∈ labs0, ∀ C ∈ labs0,
    ∀ i ∈ [0, 1], ∀ j ∈ [0, 1],
    bit (row x y J B C) (2 * i + j) = bit (x ^^^ y) i * bit J j ∧
    bit (row x y J B C) (4 + 2 * i + j) = bit x i * bit B j ∧
    bit (row x y J B C) (8 + 2 * i + j) = bit y i * bit C j := by decide

/-- Rows have twelve bits. -/
theorem row_lt : ∀ x ∈ labs0, ∀ y ∈ labs0, ∀ J ∈ labs0, ∀ B ∈ labs0, ∀ C ∈ labs0,
    row x y J B C < 4096 := by
  decide

end Finite

/-! ## Binary vectors in a field with `2 = 0` -/

section Vec

variable {L : Type*} [Field L]

/-- The vector in `L¹²` with entries the bits of `n`. -/
def vecK (n : ℕ) : Fin 12 → L := fun i => if bit n i = 1 then 1 else 0

theorem bit_lt_two (n i : ℕ) : bit n i < 2 := Nat.mod_lt _ (by norm_num)

theorem bit_xor (n m i : ℕ) : bit (n ^^^ m) i = (bit n i + bit m i) % 2 := by
  have key (a : ℕ) : bit a i = if a.testBit i then 1 else 0 := by
    unfold bit
    rw [Nat.testBit, Nat.shiftRight_eq_div_pow]
    rcases Nat.mod_two_eq_zero_or_one (a / 2 ^ i) with h | h <;> simp [h, Nat.one_and_eq_mod_two]
  rw [key, key, key, Nat.testBit_xor]
  cases n.testBit i <;> cases m.testBit i <;> simp

theorem vecK_xor (h2 : (2 : L) = 0) (n m : ℕ) :
    (vecK (n ^^^ m) : Fin 12 → L) = vecK n + vecK m := by
  funext i
  simp only [vecK, Pi.add_apply, bit_xor]
  have hn := bit_lt_two n i
  have hm := bit_lt_two m i
  interval_cases (bit n i) <;> interval_cases (bit m i) <;> simp
  linear_combination -h2

theorem vecK_zero : (vecK 0 : Fin 12 → L) = 0 := by
  funext i
  simp [vecK, bit]

/-- The three targets `(d,0,0)`, `(0,d,0)`, `(0,0,d)` are linearly independent. -/
theorem targets_indep :
    LinearIndependent L ![(vecK 0x006 : Fin 12 → L), vecK 0x060, vecK 0x600] := by
  rw [Fintype.linearIndependent_iff]
  intro c hc
  have e1 := congrFun hc 1
  have e5 := congrFun hc 5
  have e9 := congrFun hc 9
  simp [Fin.sum_univ_three, vecK, bit] at e1 e5 e9
  intro i
  fin_cases i
  · exact e1
  · exact e5
  · exact e9

/-- **Rank two against three targets.** If every vector of a family lies in
`{0, v, w, v + w}` (binary), its span does not contain all three targets. -/
theorem not_targets_of_two (h2 : (2 : L) = 0) {ι : Type*} (r : ι → ℕ) (v w : ℕ)
    (hr : ∀ i, r i = 0 ∨ r i = v ∨ r i = w ∨ r i = v ^^^ w)
    (ht : ∀ d ∈ [0x006, 0x060, 0x600],
      (vecK d : Fin 12 → L) ∈ Submodule.span L (Set.range fun i => (vecK (r i) : Fin 12 → L))) :
    False := by
  set W : Submodule L (Fin 12 → L) :=
    Submodule.span L (Set.range ![(vecK v : Fin 12 → L), vecK w]) with hW
  have hle : Submodule.span L (Set.range fun i => (vecK (r i) : Fin 12 → L)) ≤ W := by
    rw [Submodule.span_le]
    rintro _ ⟨i, rfl⟩
    have hv : (vecK v : Fin 12 → L) ∈ W := Submodule.subset_span ⟨0, rfl⟩
    have hw : (vecK w : Fin 12 → L) ∈ W := Submodule.subset_span ⟨1, rfl⟩
    show vecK (r i) ∈ W
    rcases hr i with h | h | h | h <;> rw [h]
    · rw [vecK_zero]; exact W.zero_mem
    · exact hv
    · exact hw
    · rw [vecK_xor h2]; exact W.add_mem hv hw
  have hT : Submodule.span L (Set.range ![(vecK 0x006 : Fin 12 → L), vecK 0x060, vecK 0x600])
      ≤ W := by
    rw [Submodule.span_le]
    rintro _ ⟨i, rfl⟩
    fin_cases i
    · exact hle (ht 0x006 (by simp))
    · exact hle (ht 0x060 (by simp))
    · exact hle (ht 0x600 (by simp))
  have h3 := finrank_span_eq_card (targets_indep (L := L))
  have h2' : finrank L W ≤ 2 :=
    (finrank_range_le_card (R := L) ![(vecK v : Fin 12 → L), vecK w]).trans (by simp)
  have hm := Submodule.finrank_mono hT
  rw [h3] at hm
  simp only [Fintype.card_fin] at hm
  omega

end Vec

/-! ## The exponent lemma -/

section Exponent

variable {k : Type*} [Field k]

/-- The linear polynomial `a + b z`. -/
def lin (a b : k) : k[X] := C a + C b * X

/-- Constant coefficient of the form with label `l` (`1 ↦ s`, `2 ↦ t`, `3 ↦ s + t`, else `0`). -/
def c0 (s₀ t₀ : k) : ℕ → k
  | 1 => s₀
  | 2 => t₀
  | 3 => s₀ + t₀
  | _ => 0

/-- `z`-coefficient of the form with label `l`. -/
def c1 (s₁ t₁ : k) : ℕ → k
  | 1 => s₁
  | 2 => t₁
  | 3 => s₁ + t₁
  | _ => 0

/-- The binary linear form with label `l` in the inner variables `s = s₀ + s₁ z`,
`t = t₀ + t₁ z`. -/
def lf (s₀ s₁ t₀ t₁ : k) (l : ℕ) : k[X] := lin (c0 s₀ t₀ l) (c1 s₁ t₁ l)

theorem lin_eq_zero {a b : k} : lin a b = 0 ↔ a = 0 ∧ b = 0 := by
  constructor
  · intro h
    have e0 := congrArg (fun p => p.coeff 0) h
    have e1 := congrArg (fun p => p.coeff 1) h
    simp [lin] at e0 e1
    exact ⟨e0, e1⟩
  · rintro ⟨rfl, rfl⟩
    simp [lin]

theorem eval_lin (a b x : k) : (lin a b).eval x = a + b * x := by simp [lin]

/-- Addition of forms is `xor` of labels (characteristic two). -/
theorem lf_xor (h2 : (2 : k) = 0) (s₀ s₁ t₀ t₁ : k) {a b : ℕ} (ha : a < 4) (hb : b < 4) :
    lf s₀ s₁ t₀ t₁ (a ^^^ b) = lf s₀ s₁ t₀ t₁ a + lf s₀ s₁ t₀ t₁ b := by
  have hC : (2 : k[X]) = 0 := by rw [← map_ofNat C 2, h2, map_zero]
  interval_cases a <;> interval_cases b <;>
    simp only [lf, lin, c0, c1, Nat.reduceXor, map_add, map_zero] <;>
    first
    | ring1
    | linear_combination (-(C s₀ + C s₁ * X)) * hC
    | linear_combination (-(C t₀ + C t₁ * X)) * hC
    | linear_combination (-(C s₀ + C s₁ * X + C t₀ + C t₁ * X)) * hC

/-- The pairwise determinants of the three forms equal `± (s₀ t₁ − s₁ t₀)`. -/
theorem det_pair (s₀ s₁ t₀ t₁ : k) (hD : s₀ * t₁ - s₁ * t₀ ≠ 0) :
    ∀ l ∈ ([1, 2, 3] : List ℕ), ∀ l' ∈ ([1, 2, 3] : List ℕ), l ≠ l' →
      c0 s₀ t₀ l * c1 s₁ t₁ l' - c1 s₁ t₁ l * c0 s₀ t₀ l' ≠ 0 := by
  intro l hl l' hl' hne
  simp only [List.mem_cons, List.not_mem_nil, or_false] at hl hl'
  rcases hl with rfl | rfl | rfl <;> rcases hl' with rfl | rfl | rfl <;>
    first
    | exact absurd rfl hne
    | (simp only [c0, c1]; intro h; apply hD; linear_combination h)
    | (simp only [c0, c1]; intro h; apply hD; linear_combination -h)

theorem lf_ne_zero (s₀ s₁ t₀ t₁ : k) (hD : s₀ * t₁ - s₁ * t₀ ≠ 0) {l : ℕ}
    (hl : l ∈ ([1, 2, 3] : List ℕ)) : lf s₀ s₁ t₀ t₁ l ≠ 0 := by
  intro h
  rw [lf, lin_eq_zero] at h
  obtain ⟨l', hl', hne⟩ : ∃ l' ∈ ([1, 2, 3] : List ℕ), l ≠ l' := by
    simp only [List.mem_cons, List.not_mem_nil, or_false] at hl
    rcases hl with rfl | rfl | rfl
    · exact ⟨2, by simp, by decide⟩
    · exact ⟨1, by simp, by decide⟩
    · exact ⟨1, by simp, by decide⟩
  apply det_pair s₀ s₁ t₀ t₁ hD l hl l' hl' hne
  rw [h.1, h.2]; ring

/-- At least one of two different forms is not constant. -/
theorem nonconst_pair (s₀ s₁ t₀ t₁ : k) (hD : s₀ * t₁ - s₁ * t₀ ≠ 0) {l l' : ℕ}
    (hl : l ∈ ([1, 2, 3] : List ℕ)) (hl' : l' ∈ ([1, 2, 3] : List ℕ)) (hne : l ≠ l') :
    c1 s₁ t₁ l ≠ 0 ∨ c1 s₁ t₁ l' ≠ 0 := by
  by_contra h
  push Not at h
  apply det_pair s₀ s₁ t₀ t₁ hD l hl l' hl' hne
  rw [h.1, h.2]; ring

/-- Root multiplicities of the forms at the root of a nonconstant form `l`. -/
theorem rootMult_lf (s₀ s₁ t₀ t₁ : k) (hD : s₀ * t₁ - s₁ * t₀ ≠ 0) {l : ℕ}
    (hl : l ∈ ([1, 2, 3] : List ℕ)) (hc : c1 s₁ t₁ l ≠ 0) {a : ℕ}
    (ha : a ∈ ([1, 2, 3] : List ℕ)) :
    rootMultiplicity (-(c0 s₀ t₀ l / c1 s₁ t₁ l)) (lf s₀ s₁ t₀ t₁ a) =
      if a = l then 1 else 0 := by
  set ρ := -(c0 s₀ t₀ l / c1 s₁ t₁ l) with hρ
  split_ifs with hal
  · subst hal
    have e : lf s₀ s₁ t₀ t₁ a = C (c1 s₁ t₁ a) * (X - C ρ) := by
      simp only [lf, lin, hρ, map_neg, sub_neg_eq_add, mul_add]
      rw [← map_mul, mul_div_cancel₀ _ hc]
      ring
    rw [e, rootMultiplicity_mul (mul_ne_zero (C_ne_zero.2 hc) (X_sub_C_ne_zero ρ)),
      rootMultiplicity_C, rootMultiplicity_X_sub_C_self, zero_add]
  · apply rootMultiplicity_eq_zero
    rw [IsRoot, lf, eval_lin, hρ]
    intro h
    apply det_pair s₀ s₁ t₀ t₁ hD l hl a ha (Ne.symm hal)
    field_simp at h
    linear_combination -h

/-- **The exponent lemma** (Dot §2.2, "eindeutige Faktorisierung der drei nichtassoziierten
linearen Polynome"): equal products of four forms have the same factors. -/
theorem counts_of_prod (s₀ s₁ t₀ t₁ : k) (hD : s₀ * t₁ - s₁ * t₀ ≠ 0) {a b c d a' b' c' d' : ℕ}
    (ha : a ∈ labs) (hb : b ∈ labs) (hc : c ∈ labs) (hd : d ∈ labs) (ha' : a' ∈ labs)
    (hb' : b' ∈ labs) (hc' : c' ∈ labs) (hd' : d' ∈ labs)
    (h : lf s₀ s₁ t₀ t₁ a * lf s₀ s₁ t₀ t₁ b * lf s₀ s₁ t₀ t₁ c * lf s₀ s₁ t₀ t₁ d =
      lf s₀ s₁ t₀ t₁ a' * lf s₀ s₁ t₀ t₁ b' * lf s₀ s₁ t₀ t₁ c' * lf s₀ s₁ t₀ t₁ d') :
    msEq a b c d a' b' c' d' = true := by
  have nz (x : ℕ) (hx : x ∈ labs) := lf_ne_zero s₀ s₁ t₀ t₁ hD hx
  -- counts at a nonconstant label
  have key (l : ℕ) (hl : l ∈ labs) (hcl : c1 s₁ t₁ l ≠ 0) :
      cnt l a b c d = cnt l a' b' c' d' := by
    have m := congrArg (rootMultiplicity (-(c0 s₀ t₀ l / c1 s₁ t₁ l))) h
    have p1 := mul_ne_zero (mul_ne_zero (nz a ha) (nz b hb)) (nz c hc)
    have p2 := mul_ne_zero (mul_ne_zero (nz a' ha') (nz b' hb')) (nz c' hc')
    rw [rootMultiplicity_mul (mul_ne_zero p1 (nz d hd)),
      rootMultiplicity_mul p1, rootMultiplicity_mul (mul_ne_zero (nz a ha) (nz b hb)),
      rootMultiplicity_mul (mul_ne_zero p2 (nz d' hd')),
      rootMultiplicity_mul p2, rootMultiplicity_mul (mul_ne_zero (nz a' ha') (nz b' hb'))] at m
    simp only [rootMult_lf s₀ s₁ t₀ t₁ hD hl hcl ha, rootMult_lf s₀ s₁ t₀ t₁ hD hl hcl hb,
      rootMult_lf s₀ s₁ t₀ t₁ hD hl hcl hc, rootMult_lf s₀ s₁ t₀ t₁ hD hl hcl hd,
      rootMult_lf s₀ s₁ t₀ t₁ hD hl hcl ha', rootMult_lf s₀ s₁ t₀ t₁ hD hl hcl hb',
      rootMult_lf s₀ s₁ t₀ t₁ hD hl hcl hc', rootMult_lf s₀ s₁ t₀ t₁ hD hl hcl hd'] at m
    simpa only [cnt] using m
  have s1 := cnt_sum a ha b hb c hc d hd
  have s2 := cnt_sum a' ha' b' hb' c' hc' d' hd'
  have l1 : (1 : ℕ) ∈ labs := by decide
  have l2 : (2 : ℕ) ∈ labs := by decide
  have l3 : (3 : ℕ) ∈ labs := by decide
  have e1 : cnt 1 a b c d = cnt 1 a' b' c' d' ∧ cnt 2 a b c d = cnt 2 a' b' c' d' ∧
      cnt 3 a b c d = cnt 3 a' b' c' d' := by
    by_cases h1 : c1 s₁ t₁ 1 = 0
    · have h2 := (nonconst_pair s₀ s₁ t₀ t₁ hD l1 l2 (by decide)).resolve_left (not_not.2 h1)
      have h3 := (nonconst_pair s₀ s₁ t₀ t₁ hD l1 l3 (by decide)).resolve_left (not_not.2 h1)
      have k2 := key 2 l2 h2
      have k3 := key 3 l3 h3
      exact ⟨by omega, k2, k3⟩
    · have k1 := key 1 l1 h1
      by_cases h2 : c1 s₁ t₁ 2 = 0
      · have h3 := (nonconst_pair s₀ s₁ t₀ t₁ hD l2 l3 (by decide)).resolve_left (not_not.2 h2)
        have k3 := key 3 l3 h3
        exact ⟨k1, by omega, k3⟩
      · have k2 := key 2 l2 h2
        exact ⟨k1, k2, by omega⟩
  simp only [msEq, List.all_cons, List.all_nil, Bool.and_true, Bool.and_eq_true, beq_iff_eq]
  exact ⟨e1.1, e1.2.1, e1.2.2⟩

end Exponent

/-! ## Dot's contradiction -/

section Core

variable {k : Type*} [Field k] {L : Type*} [Field L]

/-- The form with label `l` in `k(z)`. -/
def lfK (s₀ s₁ t₀ t₁ : k) (l : ℕ) : RatFunc k := algebraMap k[X] (RatFunc k) (lf s₀ s₁ t₀ t₁ l)

theorem lfK_eq_zero (s₀ s₁ t₀ t₁ : k) (hD : s₀ * t₁ - s₁ * t₀ ≠ 0) {l : ℕ} (hl : l < 4) :
    algebraMap k[X] (RatFunc k) (lf s₀ s₁ t₀ t₁ l) = 0 ↔ l = 0 := by
  rw [map_eq_zero_iff _ (RatFunc.algebraMap_injective k)]
  constructor
  · intro h
    by_contra h0
    exact lf_ne_zero s₀ s₁ t₀ t₁ hD (mem_labs l hl h0) h
  · rintro rfl
    simp [lf, lin, c0, c1]

/-- The vanishing pattern of `a·f·b = c·d` with `f ≠ 0`. -/
theorem zero_pattern {R : Type*} [CommRing R] [NoZeroDivisors R] {a f b c d : R} (hf : f ≠ 0)
    (e : a * f * b = c * d) : (a = 0 ∨ b = 0) ↔ (c = 0 ∨ d = 0) := by
  rw [← mul_eq_zero (a := c), ← e]
  simp [mul_eq_zero, hf]

/-- **Dot §2, abstract core.** Places `i` carry labels `x, y, J, B, C < 4` (binary linear forms in
the inner variables `s, t`) with Dot (3): `x·f·B = (x+y)·J` and `y·g·C = (x+y)·J` in `k(z)`, for
fixed `f, g ≠ 0`. Then the span of the projected rows over any field `L` with `2 = 0` does not
contain all three targets `(d,0,0)`, `(0,d,0)`, `(0,0,d)`. -/
theorem sec2_core (h2L : (2 : L) = 0) (s₀ s₁ t₀ t₁ : k) (hD : s₀ * t₁ - s₁ * t₀ ≠ 0)
    {ι : Type*} (x y J B C : ι → ℕ) (hx : ∀ i, x i < 4) (hy : ∀ i, y i < 4) (hJ : ∀ i, J i < 4)
    (hB : ∀ i, B i < 4) (hC : ∀ i, C i < 4) {f g : RatFunc k} (hf : f ≠ 0) (hg : g ≠ 0)
    (h1 : ∀ i, lfK s₀ s₁ t₀ t₁ (x i) * f * lfK s₀ s₁ t₀ t₁ (B i) =
      lfK s₀ s₁ t₀ t₁ (x i ^^^ y i) * lfK s₀ s₁ t₀ t₁ (J i))
    (h2 : ∀ i, lfK s₀ s₁ t₀ t₁ (y i) * g * lfK s₀ s₁ t₀ t₁ (C i) =
      lfK s₀ s₁ t₀ t₁ (x i ^^^ y i) * lfK s₀ s₁ t₀ t₁ (J i))
    (ht : ∀ d ∈ [0x006, 0x060, 0x600], (vecK d : Fin 12 → L) ∈
      Submodule.span L (Set.range fun i => (vecK (row (x i) (y i) (J i) (B i) (C i)) :
        Fin 12 → L))) :
    False := by
  simp only [lfK] at h1 h2
  set φ := algebraMap k[X] (RatFunc k)
  have z (l : ℕ) (hl : l < 4) := lfK_eq_zero s₀ s₁ t₀ t₁ hD hl
  -- every place has a zero row or full labels
  have zf (i : ι) : row (x i) (y i) (J i) (B i) (C i) = 0 ∨
      (x i ≠ 0 ∧ y i ≠ 0 ∧ x i ≠ y i ∧ J i ≠ 0 ∧ B i ≠ 0 ∧ C i ≠ 0) := by
    have hr := xor_lt _ (hx i) _ (hy i)
    have p1 := zero_pattern hf (h1 i)
    have p2 := zero_pattern hg (h2 i)
    rw [z _ (hx i), z _ (hB i), z _ hr, z _ (hJ i)] at p1
    rw [z _ (hy i), z _ (hC i), z _ hr, z _ (hJ i)] at p2
    exact row_zero_or_full (hx i) (hy i) (hJ i) (hB i) (hC i) p1 p2
  by_cases hfull : ∃ i₀, x i₀ ≠ 0 ∧ y i₀ ≠ 0 ∧ x i₀ ≠ y i₀ ∧ J i₀ ≠ 0 ∧ B i₀ ≠ 0 ∧ C i₀ ≠ 0
  · obtain ⟨i₀, a1, a2, a3, a4, a5, a6⟩ := hfull
    set s : ℕ × ℕ × ℕ × ℕ × ℕ := (x i₀, y i₀, J i₀, B i₀, C i₀)
    have hs : s ∈ places := mem_places _ (mem_labs _ (hx i₀) a1) _ (mem_labs _ (hy i₀) a2) _
      (mem_labs _ (hJ i₀) a4) _ (mem_labs _ (hB i₀) a5) _ (mem_labs _ (hC i₀) a6) a3
    have hck := check_ok
    simp only [check, List.all_eq_true] at hck
    have hck' := hck s hs
    refine not_targets_of_two h2L (fun i => row (x i) (y i) (J i) (B i) (C i)) (rowT s) (certW s)
      (fun i => ?_) ht
    rcases zf i with h0 | ⟨b1, b2, b3, b4, b5, b6⟩
    · exact Or.inl h0
    -- the place `i` is admissible for the seed `i₀`
    have hr0 : x i₀ ^^^ y i₀ ≠ 0 := by
      intro h; exact a3 ((xor_zero_iff _ (hx i₀) _ (hy i₀)).1 h)
    have hr : x i ^^^ y i ≠ 0 := by
      intro h; exact b3 ((xor_zero_iff _ (hx i) _ (hy i)).1 h)
    have lx := mem_labs _ (hx i) b1
    have ly := mem_labs _ (hy i) b2
    have lJ := mem_labs _ (hJ i) b4
    have lB := mem_labs _ (hB i) b5
    have lC := mem_labs _ (hC i) b6
    have lr := mem_labs _ (xor_lt _ (hx i) _ (hy i)) hr
    have lx0 := mem_labs _ (hx i₀) a1
    have ly0 := mem_labs _ (hy i₀) a2
    have lJ0 := mem_labs _ (hJ i₀) a4
    have lB0 := mem_labs _ (hB i₀) a5
    have lC0 := mem_labs _ (hC i₀) a6
    have lr0 := mem_labs _ (xor_lt _ (hx i₀) _ (hy i₀)) hr0
    have pull {p q : k[X]} (h : φ p = φ q) : p = q := RatFunc.algebraMap_injective k h
    have adm1 : msEq (x i) (B i) (x i₀ ^^^ y i₀) (J i₀) (x i₀) (B i₀) (x i ^^^ y i) (J i) =
        true := by
      apply counts_of_prod s₀ s₁ t₀ t₁ hD lx lB lr0 lJ0 lx0 lB0 lr lJ
      apply pull
      simp only [map_mul]
      have e := h1 i
      have e0 := h1 i₀
      apply mul_left_cancel₀ hf
      linear_combination (φ (lf s₀ s₁ t₀ t₁ (x i₀ ^^^ y i₀)) * φ (lf s₀ s₁ t₀ t₁ (J i₀))) * e -
        (φ (lf s₀ s₁ t₀ t₁ (x i ^^^ y i)) * φ (lf s₀ s₁ t₀ t₁ (J i))) * e0
    have adm2 : msEq (y i) (C i) (x i₀ ^^^ y i₀) (J i₀) (y i₀) (C i₀) (x i ^^^ y i) (J i) =
        true := by
      apply counts_of_prod s₀ s₁ t₀ t₁ hD ly lC lr0 lJ0 ly0 lC0 lr lJ
      apply pull
      simp only [map_mul]
      have e := h2 i
      have e0 := h2 i₀
      apply mul_left_cancel₀ hg
      linear_combination (φ (lf s₀ s₁ t₀ t₁ (x i₀ ^^^ y i₀)) * φ (lf s₀ s₁ t₀ t₁ (J i₀))) * e -
        (φ (lf s₀ s₁ t₀ t₁ (x i ^^^ y i)) * φ (lf s₀ s₁ t₀ t₁ (J i))) * e0
    have hp : (x i, y i, J i, B i, C i) ∈ places := mem_places _ lx _ ly _ lJ _ lB _ lC b3
    have hmem : row (x i) (y i) (J i) (B i) (C i) ∈ admRows s := by
      simp only [admRows, List.mem_map, List.mem_filter]
      exact ⟨(x i, y i, J i, B i, C i), ⟨hp, by simp [admT, adm, s, adm1, adm2]⟩, rfl⟩
    have := hck' _ hmem
    simp only [Bool.or_eq_true, beq_iff_eq] at this
    rcases this with ((h | h) | h) | h
    · exact Or.inl h
    · exact Or.inr (Or.inl h)
    · exact Or.inr (Or.inr (Or.inl h))
    · exact Or.inr (Or.inr (Or.inr h))
  · push Not at hfull
    refine not_targets_of_two h2L (fun i => row (x i) (y i) (J i) (B i) (C i)) 0 0
      (fun i => ?_) ht
    rcases zf i with h0 | ⟨b1, b2, b3, b4, b5, b6⟩
    · exact Or.inl h0
    · exact absurd (hfull i b1 b2 b3 b4 b5) b6

end Core

end YangBounds.E11EndtestZwei
