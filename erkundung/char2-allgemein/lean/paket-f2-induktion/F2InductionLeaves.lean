module

public import YangBounds.F2Induction
public import YangBounds.K7Rel
public import YangBounds.E11DotSchluss
public import YangBounds.BinarySeventeen
public import YangBounds.BinaryZeroD
public import YangBounds.BinaryTightData

@[expose] public section

/-! # Leaves and register of the induction frame

Außerhalb der Stufen, ungeprüft, kein Status.

Task: `erkundung/lean-machbarkeit/auftrag-opus-lean-f2-induktion.md` (L-A, package J1).
Prose source: `erkundung/lean-machbarkeit/opus-f2-lean-plan-zwei.md`, §3.1.

The frame itself is in `F2Induction.lean`. This file connects the existing end theorems over
`F₂` to it; it is separate because these theorems import large packages (`paket-e11-*`,
`paket-k6-k7`, `paket-m19`).

* Leaves `step_ten`, `step_eleven`: from `ten_rank_ge_50` (`paket-k6-k7`) and
  `E11DotSchluss.eleven_rank` (`paket-e11-rang-drei`).
* Register as instances of `S16`: `s16_ten` (50), `s16_eleven` (55), `s16_seventeen` (84,
  `paket-kubik`), `s16_eighteen` (89, `paket-lemma-f`), `s16_nineteen` (94, `paket-m19`).
  `s16_sixteen` (79) is in `F2Induction.lean`.
* `noSaving_upto_eleven`: `NoSaving m` for `3 ≤ m ≤ 11`, without hypotheses.
* `ih_twelve`: `IH 12` from `6 ≤ R(1)` and `11 ≤ R(2)`.
* `no_saving_upto_from_twelve`: the induction with the leaves inserted; only the steps for
  `12 ≤ m ≤ M` remain as hypotheses. -/

namespace YangBounds.F2Induction

/-! ## Leaves -/

/-- **Leaf 50.** `Step 10`, from `ten_rank_ge_50`. -/
theorem step_ten : Step 10 :=
  step_of_noSaving (by norm_num) YangBounds.A10.ten_rank_ge_50

/-- **Leaf 55.** `Step 11`, from `E11DotSchluss.eleven_rank`. -/
theorem step_eleven : Step 11 :=
  step_of_noSaving (by norm_num) YangBounds.E11DotSchluss.eleven_rank

/-! ## Register -/

/-- **Register, 50.** `S16 10`. -/
theorem s16_ten : S16 10 :=
  (s16_iff_noSaving (by norm_num)).2 YangBounds.A10.ten_rank_ge_50

/-- **Register, 55.** `S16 11`. -/
theorem s16_eleven : S16 11 :=
  (s16_iff_noSaving (by norm_num)).2 YangBounds.E11DotSchluss.eleven_rank

/-- **Register, 84.** `S16 17`: `85 ≤ R(17) + 1`, from `binary_seventeen_rank_zmod_two`. -/
theorem s16_seventeen : S16 17 := by
  have h := YangBounds.Slope.Binary.binary_seventeen_rank_zmod_two
  unfold S16
  omega

/-- **Register, 89.** `S16 18`: `90 ≤ R(18) + 1`, from `binary_eighteen_rank_zmod_two`. -/
theorem s16_eighteen : S16 18 := by
  have h := YangBounds.Slope.Binary.binary_eighteen_rank_zmod_two
  unfold S16
  omega

/-- **Register, 94.** `S16 19`: `95 ≤ R(19) + 1`, from `rank_m19`. -/
theorem s16_nineteen : S16 19 := by
  have h := YangBounds.Slope.Binary.rank_m19
  unfold S16
  omega

/-! ## The frame with the leaves inserted -/

/-- No saving for `3 ≤ m ≤ 11`, without hypotheses. -/
theorem noSaving_upto_eleven : ∀ m, 3 ≤ m → m ≤ 11 → NoSaving m := by
  intro m _ hm
  by_cases h9 : m ≤ 9
  · exact noSaving_of_le_nine h9
  · by_cases h10 : m = 10
    · subst h10; exact YangBounds.A10.ten_rank_ge_50
    · have h11 : m = 11 := by omega
      subst h11; exact YangBounds.E11DotSchluss.eleven_rank

/-- `IH 12` from `6 ≤ R(1)` and `11 ≤ R(2)`. -/
theorem ih_twelve (h1 : 6 ≤ YangBounds.tensorRank (ZMod 2) 3 2 1)
    (h2 : 11 ≤ YangBounds.tensorRank (ZMod 2) 3 2 2) : IH 12 :=
  { low := fun j hj3 hj => noSaving_upto_eleven j hj3 (by omega)
    one := h1
    two := h2 }

/-- **The induction from 12 on.** With the leaves 50 and 55 inserted, the steps for
`12 ≤ m ≤ M` give no saving for `3 ≤ m ≤ M`, for every `M ≤ 17`. -/
theorem no_saving_upto_from_twelve {M : ℕ} (hM : M ≤ 17)
    (h1 : 6 ≤ YangBounds.tensorRank (ZMod 2) 3 2 1)
    (h2 : 11 ≤ YangBounds.tensorRank (ZMod 2) 3 2 2)
    (hstep : ∀ m, 12 ≤ m → m ≤ M → Step m) : ∀ m, 3 ≤ m → m ≤ M → NoSaving m := by
  refine no_saving_upto hM h1 h2 fun m hm10 hmM => ?_
  by_cases h10 : m = 10
  · subst h10; exact step_ten
  · by_cases h11 : m = 11
    · subst h11; exact step_eleven
    · exact hstep m (by omega) hmM

end YangBounds.F2Induction

open YangBounds.F2Induction in
#print axioms step_ten
open YangBounds.F2Induction in
#print axioms step_eleven
open YangBounds.F2Induction in
#print axioms s16_ten
open YangBounds.F2Induction in
#print axioms s16_eleven
open YangBounds.F2Induction in
#print axioms s16_seventeen
open YangBounds.F2Induction in
#print axioms s16_eighteen
open YangBounds.F2Induction in
#print axioms s16_nineteen
open YangBounds.F2Induction in
#print axioms noSaving_upto_eleven
open YangBounds.F2Induction in
#print axioms ih_twelve
open YangBounds.F2Induction in
#print axioms no_saving_upto_from_twelve
