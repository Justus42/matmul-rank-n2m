module

public import YangBounds.BinarySlopeFortyFour
public import YangBounds.BinaryRestProfiles
public import YangBounds.PappusBinary16

@[expose] public section

/-! # Induction frame for `R_{F₂}(⟨3,2,m⟩) ≥ 5m`

Außerhalb der Stufen, ungeprüft, kein Status.

Task: `erkundung/lean-machbarkeit/auftrag-opus-lean-f2-induktion.md` (L-A, package J1).
Prose source: `erkundung/lean-machbarkeit/opus-f2-lean-plan-zwei.md`, §3.1 and §3.2.

Write `R(m) := YangBounds.tensorRank (ZMod 2) 3 2 m`. This file fixes the frame in which the
values 60 and 65 (`m = 12, 13`) later only have to supply `Step 12` and `Step 13`.

* `S16 m`: `5m ≤ R(m) + ⌊m/16⌋` (at most `⌊m/16⌋` products saved at width `m`).
* `NoSaving m`: `5m ≤ R(m)` (the same as `S16 m` for `m < 16`, `s16_iff_noSaving`).
* `IH m`: `NoSaving j` for `3 ≤ j < m`, together with `6 ≤ R(1)` and `11 ≤ R(2)`.
* `Step m`: under `IH m` there is no algorithm of length `5m − 1` for `⟨3,2,m⟩` over `F₂`.
* `saving_le_one`: `5m ≤ R(m) + 1` for `m ≤ 17`, from the slope `44/9`
  (`lower_bound_slope_44_9_zmod_two`, `paket-kopplungspreis`).
* `noSaving_of_le_nine`: `NoSaving m` for `m ≤ 9` (`binary_length_ge_five_mul`, `paket-f2-rest`).
* `no_saving_upto`: strong induction; the steps for `10 ≤ m ≤ M` give `NoSaving m` for
  `3 ≤ m ≤ M`, for every `M ≤ 17`.
* Guard `not_noSaving_sixteen`: `¬ NoSaving 16`, from `R(16) = 79` over every field
  (`MatMulRank.Pappus.rank16`, main tree, with the bridge `tensorRank_eq_yangBounds`).
  Consequences: `not_step_sixteen` (`Step 16` fails under `IH 16`) and
  `not_all_steps_upto_sixteen` (the steps cannot all hold up to `M = 16`). So no variant of
  the frame without the bound on `M` and no proof of `Step 16` from `IH 16` can exist.
* Register entry `s16_sixteen`: `S16 16` (`79 = 5·16 − 1`, one product saved, `⌊16/16⌋ = 1`).

The leaves `step_ten`, `step_eleven` and the register entries for 50, 55, 84, 89 and 94 are in
`F2InductionLeaves.lean` of this folder, because they import large packages. -/

namespace YangBounds.F2Induction

open YangBounds.Slope.Binary

/-! ## Definitions -/

/-- Sixteen-bound predicate: at most `m / 16` products saved at width `m`. -/
def S16 (m : ℕ) : Prop := 5 * m ≤ YangBounds.tensorRank (ZMod 2) 3 2 m + m / 16

/-- No saving at width `m` (equals `S16 m` for `m ≤ 15`). -/
def NoSaving (m : ℕ) : Prop := 5 * m ≤ YangBounds.tensorRank (ZMod 2) 3 2 m

/-- Induction hypothesis at width `m`, as in the reports: widths `3 ≤ j < m`, plus 6 and 11. -/
structure IH (m : ℕ) : Prop where
  low : ∀ j, 3 ≤ j → j < m → NoSaving j
  one : 6 ≤ YangBounds.tensorRank (ZMod 2) 3 2 1
  two : 11 ≤ YangBounds.tensorRank (ZMod 2) 3 2 2

/-- The step at width `m`: no algorithm of length `5m - 1` under `IH m`. -/
def Step (m : ℕ) : Prop :=
  IH m → BilinearAlgorithm (ZMod 2) 3 2 m (5 * m - 1) → False

/-! ## Elementary facts -/

/-- `S16` and `NoSaving` agree below 16. -/
theorem s16_iff_noSaving {m : ℕ} (hm : m < 16) : S16 m ↔ NoSaving m := by
  have h : m / 16 = 0 := Nat.div_eq_of_lt hm
  simp only [S16, NoSaving, h, Nat.add_zero]

/-- An algorithm of length `r` bounds the rank: `R(m) ≤ r`. -/
theorem rank_le_of_alg {m r : ℕ} (alg : BilinearAlgorithm (ZMod 2) 3 2 m r) :
    YangBounds.tensorRank (ZMod 2) 3 2 m ≤ r :=
  YangBounds.tensorRank_le alg

/-- A step follows from the plain lower bound `5m ≤ R(m)`. -/
theorem step_of_noSaving {m : ℕ} (hm : 1 ≤ m) (h : NoSaving m) : Step m := by
  intro _ alg
  have := rank_le_of_alg alg
  unfold NoSaving at h
  omega

/-- **`k ≤ 1` for `m ≤ 17`.** From `44 m ≤ 9 R(m)`: `9 R(m) ≥ 44 m > 9 (5m − 2)` for `m ≤ 17`. -/
theorem saving_le_one {m : ℕ} (hm : m ≤ 17) :
    5 * m ≤ YangBounds.tensorRank (ZMod 2) 3 2 m + 1 := by
  have h := lower_bound_slope_44_9_zmod_two m
  omega

/-- For `m ≤ 9` there is no saving (`binary_length_ge_five_mul`). -/
theorem noSaving_of_le_nine {m : ℕ} (hm : m ≤ 9) : NoSaving m := by
  obtain ⟨alg⟩ := YangBounds.tensorRank_attained (K := ZMod 2) (n := 3) (l := 2) (m := m)
  exact binary_length_ge_five_mul (by decide) hm alg (binaryCoeffs_zmod_two alg)

/-- If `R(m) < 5m` for `m ≤ 17`, then there is an algorithm of length exactly `5m − 1`. -/
theorem alg_of_saving {m : ℕ} (hm : m ≤ 17) (h : ¬ NoSaving m) :
    Nonempty (BilinearAlgorithm (ZMod 2) 3 2 m (5 * m - 1)) := by
  have h1 := saving_le_one hm
  unfold NoSaving at h
  have hR : YangBounds.tensorRank (ZMod 2) 3 2 m = 5 * m - 1 := by omega
  rw [← hR]
  exact YangBounds.tensorRank_attained

/-! ## The induction -/

/-- **Strong induction.** Steps for `10 ≤ m ≤ M` give no saving up to `M`, for `M ≤ 17`. -/
theorem no_saving_upto {M : ℕ} (hM : M ≤ 17)
    (h1 : 6 ≤ YangBounds.tensorRank (ZMod 2) 3 2 1)
    (h2 : 11 ≤ YangBounds.tensorRank (ZMod 2) 3 2 2)
    (hstep : ∀ m, 10 ≤ m → m ≤ M → Step m) : ∀ m, 3 ≤ m → m ≤ M → NoSaving m := by
  intro m
  induction m using Nat.strong_induction_on with
  | _ m ih =>
    intro hm3 hmM
    by_cases hm9 : m ≤ 9
    · exact noSaving_of_le_nine hm9
    · by_contra hns
      obtain ⟨alg⟩ := alg_of_saving (hmM.trans hM) hns
      have hIH : IH m :=
        { low := fun j hj3 hjm => ih j hjm hj3 (by omega)
          one := h1
          two := h2 }
      exact hstep m (by omega) hmM hIH alg

/-! ## Guard at `m = 16` and register entry `S16 16` -/

/-- `R_{F₂}(⟨3,2,16⟩) = 79`, from the main tree (`MatMulRank.Pappus.rank16`, every field). -/
theorem rank_sixteen : YangBounds.tensorRank (ZMod 2) 3 2 16 = 79 := by
  rw [← MatMulRank.tensorRank_eq_yangBounds]
  exact MatMulRank.Pappus.rank16 (ZMod 2)

/-- **Guard.** At `m = 16` one product is saved: `¬ NoSaving 16`. -/
theorem not_noSaving_sixteen : ¬ NoSaving 16 := by
  unfold NoSaving
  rw [rank_sixteen]
  omega

/-- **Guard.** `Step 16` fails under `IH 16`: an algorithm of length 79 exists. -/
theorem not_step_sixteen (h : IH 16) : ¬ Step 16 := by
  intro hs
  have hR := rank_sixteen
  have halg : Nonempty (BilinearAlgorithm (ZMod 2) 3 2 16 (5 * 16 - 1)) := by
    rw [show 5 * 16 - 1 = YangBounds.tensorRank (ZMod 2) 3 2 16 by rw [hR]]
    exact YangBounds.tensorRank_attained
  obtain ⟨alg⟩ := halg
  exact hs h alg

/-- **Guard.** Under `6 ≤ R(1)` and `11 ≤ R(2)` the steps for `10 ≤ m ≤ 16` cannot all hold:
`no_saving_upto` at `M = 16` would give `NoSaving 16`. -/
theorem not_all_steps_upto_sixteen
    (h1 : 6 ≤ YangBounds.tensorRank (ZMod 2) 3 2 1)
    (h2 : 11 ≤ YangBounds.tensorRank (ZMod 2) 3 2 2) :
    ¬ ∀ m, 10 ≤ m → m ≤ 16 → Step m := fun hstep =>
  not_noSaving_sixteen (no_saving_upto (by norm_num) h1 h2 hstep 16 (by norm_num) le_rfl)

/-- **Register, 79.** `S16 16`: `80 ≤ R(16) + 1`. -/
theorem s16_sixteen : S16 16 := by
  unfold S16
  rw [rank_sixteen]

end YangBounds.F2Induction

open YangBounds.F2Induction in
#print axioms s16_iff_noSaving
open YangBounds.F2Induction in
#print axioms rank_le_of_alg
open YangBounds.F2Induction in
#print axioms step_of_noSaving
open YangBounds.F2Induction in
#print axioms saving_le_one
open YangBounds.F2Induction in
#print axioms noSaving_of_le_nine
open YangBounds.F2Induction in
#print axioms alg_of_saving
open YangBounds.F2Induction in
#print axioms no_saving_upto
open YangBounds.F2Induction in
#print axioms rank_sixteen
open YangBounds.F2Induction in
#print axioms not_noSaving_sixteen
open YangBounds.F2Induction in
#print axioms not_step_sixteen
open YangBounds.F2Induction in
#print axioms not_all_steps_upto_sixteen
open YangBounds.F2Induction in
#print axioms s16_sixteen
