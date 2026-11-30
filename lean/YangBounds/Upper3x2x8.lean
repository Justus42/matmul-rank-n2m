module

public import YangBounds.Basic
public import Mathlib.Data.Fin.VecNotation
public import Mathlib.Algebra.BigOperators.Fin
public import Mathlib.Algebra.BigOperators.Ring.Finset
public import Mathlib.Data.Int.Cast.Lemmas
public import Mathlib.Tactic.Ring

@[expose] public section

/-!
# L-32: upper bound `R(⟨3, 2, 8⟩) ≤ 40` over every field

Task S12-10 (stage 12, round 3): skeleton, statement L-32 of `lean/prosa/s12_328_bauplan.md`
(Section 7.2 (7b); Section 11.2). Task S12-16 (stage 12, round 4): proof, following
`YangBounds/Upper3x2x7.lean`.

The algorithm is the integer algorithm `verfahren/3x2x8-r40-hk71.json` (40 products,
coefficients `-1, 0, 1` in `u`, `v` and `w`, coefficient ring `Z`, report
`lean/prosa/s12_03_verfahren.md`). The coefficient tables `u`, `v`, `w` below were generated
mechanically from that file by `lean/prosa/s12_16_erzeuger.py tables` (SHA-256 of the JSON file
`ec9d78c303279d7e92496731f901c6c82985147d8c81ebe77c51d77572d35770`), one entry per product in
the order of the file; `lean/prosa/s12_16_erzeuger.py check` parses the tables back from this
file and compares them entry by entry with the JSON file. The meaning is that of
`verfahren/README.md`, Section 2: `a_r = ∑ u r i j * A i j`, `b_r = ∑ v r j l * B j l`,
`C i l += w r i l * a_r * b_r`. All coefficients are integers, so the algorithm is valid over
every field; nothing depends on the characteristic.

The proof:

1. `tensor_identity`: over `ℤ`, `∑ r, u r i j * v r p q * w r s t` is `1` if `i = s`, `j = p`,
   `q = t` and `0` otherwise, for all `3·2·2·8·3·8 = 2304` index tuples. This is a finite
   computation with integers, checked by the Lean kernel (`decide +kernel`; this is not
   `native_decide`, it adds no axiom and does not use the compiler).
2. `algorithm`: the coefficients are mapped into an arbitrary field `K` with the cast
   `ℤ → K`. Correctness follows from the tensor identity by expanding both sides into sums
   over all `(i, j, p, q)`.
3. `rank_three_two_eight_le_40`: `tensorRank_le` applied to `algorithm`.
-/

namespace YangBounds

namespace Upper3x2x8

universe u

/-- Coefficients `u` of the 40 products: `a_r = ∑ u r i j * A i j`. -/
def u : Fin 40 → Fin 3 → Fin 2 → ℤ :=
  ![
    ![![0, 1], ![0, 0], ![0, 0]],  -- product 1
    ![![1, -1], ![0, 0], ![0, 0]],  -- product 2
    ![![0, 0], ![1, 0], ![0, 0]],  -- product 3
    ![![0, 0], ![1, -1], ![0, 0]],  -- product 4
    ![![0, 0], ![0, 0], ![0, 1]],  -- product 5
    ![![0, 0], ![0, 0], ![1, -1]],  -- product 6
    ![![1, 0], ![0, 0], ![0, 0]],  -- product 7
    ![![1, -1], ![0, 0], ![0, 0]],  -- product 8
    ![![0, 0], ![0, 1], ![0, 0]],  -- product 9
    ![![0, 0], ![1, -1], ![0, 0]],  -- product 10
    ![![0, 0], ![0, 0], ![1, 0]],  -- product 11
    ![![0, 0], ![0, 0], ![1, -1]],  -- product 12
    ![![0, 1], ![0, 1], ![0, 0]],  -- product 13
    ![![1, -1], ![1, -1], ![0, 0]],  -- product 14
    ![![1, 0], ![0, 0], ![1, 0]],  -- product 15
    ![![1, -1], ![0, 0], ![1, -1]],  -- product 16
    ![![0, 1], ![-1, 0], ![0, 0]],  -- product 17
    ![![0, 1], ![0, -1], ![0, 0]],  -- product 18
    ![![1, 0], ![-1, 0], ![0, 0]],  -- product 19
    ![![0, 0], ![0, 1], ![0, -1]],  -- product 20
    ![![0, 0], ![1, 0], ![-1, 0]],  -- product 21
    ![![0, 0], ![1, 0], ![0, -1]],  -- product 22
    ![![-1, 0], ![0, 0], ![0, 1]],  -- product 23
    ![![0, -1], ![0, 0], ![0, 1]],  -- product 24
    ![![-1, 0], ![0, 0], ![1, 0]],  -- product 25
    ![![0, 1], ![0, -1], ![0, 0]],  -- product 26
    ![![1, 0], ![-1, 0], ![0, 0]],  -- product 27
    ![![1, 0], ![0, -1], ![0, 0]],  -- product 28
    ![![0, 0], ![0, 1], ![-1, 0]],  -- product 29
    ![![0, 0], ![0, 1], ![0, -1]],  -- product 30
    ![![0, 0], ![1, 0], ![-1, 0]],  -- product 31
    ![![0, -1], ![0, -1], ![0, 1]],  -- product 32
    ![![-1, 0], ![-1, 0], ![1, 0]],  -- product 33
    ![![0, -1], ![0, -1], ![1, 0]],  -- product 34
    ![![-1, 1], ![0, 1], ![-1, 0]],  -- product 35
    ![![0, 0], ![0, 1], ![0, -1]],  -- product 36
    ![![0, 0], ![1, 0], ![-1, 0]],  -- product 37
    ![![0, 0], ![0, 0], ![0, 1]],  -- product 38
    ![![0, 0], ![0, 0], ![1, 0]],  -- product 39
    ![![1, -1], ![0, 0], ![1, 0]]]  -- product 40

/-- Coefficients `v` of the 40 products: `b_r = ∑ v r j l * B j l`. -/
def v : Fin 40 → Fin 2 → Fin 8 → ℤ :=
  ![
    ![![1, 0, 0, 0, 0, 0, 0, 0], ![1, 0, 0, 0, 0, 0, 0, 0]],  -- product 1
    ![![1, 0, 0, 0, 0, 0, 0, 0], ![0, 0, 0, 0, 0, 0, 0, 0]],  -- product 2
    ![![0, 1, 0, 0, 0, 0, 0, 0], ![0, 1, 0, 0, 0, 0, 0, 0]],  -- product 3
    ![![0, 0, 0, 0, 0, 0, 0, 0], ![0, 1, 0, 0, 0, 0, 0, 0]],  -- product 4
    ![![0, 0, 1, 0, 0, 0, 0, 0], ![0, 0, 1, 0, 0, 0, 0, 0]],  -- product 5
    ![![0, 0, 1, 0, 0, 0, 0, 0], ![0, 0, 0, 0, 0, 0, 0, 0]],  -- product 6
    ![![0, 0, 0, 1, 0, 0, 0, 0], ![0, 0, 0, 1, 0, 0, 0, 0]],  -- product 7
    ![![0, 0, 0, 0, 0, 0, 0, 0], ![0, 0, 0, 1, 0, 0, 0, 0]],  -- product 8
    ![![0, 0, 0, 0, 1, 0, 0, 0], ![0, 0, 0, 0, 1, 0, 0, 0]],  -- product 9
    ![![0, 0, 0, 0, 1, 0, 0, 0], ![0, 0, 0, 0, 0, 0, 0, 0]],  -- product 10
    ![![0, 0, 0, 0, 0, 1, 0, 0], ![0, 0, 0, 0, 0, 1, 0, 0]],  -- product 11
    ![![0, 0, 0, 0, 0, 0, 0, 0], ![0, 0, 0, 0, 0, 1, 0, 0]],  -- product 12
    ![![0, 0, 0, 0, 0, 0, 1, 0], ![0, 0, 0, 0, 0, 0, 1, 0]],  -- product 13
    ![![0, 0, 0, 0, 0, 0, 1, 0], ![0, 0, 0, 0, 0, 0, 0, 0]],  -- product 14
    ![![0, 0, 0, 0, 0, 0, 0, 1], ![0, 0, 0, 0, 0, 0, 0, 1]],  -- product 15
    ![![0, 0, 0, 0, 0, 0, 0, 0], ![0, 0, 0, 0, 0, 0, 0, 1]],  -- product 16
    ![![1, 0, 0, 0, 0, 0, 0, 0], ![0, -1, 0, 0, 0, 0, 0, 0]],  -- product 17
    ![![0, 0, 0, 0, 0, 0, 0, 0], ![1, 1, 0, 0, 0, 0, 0, 0]],  -- product 18
    ![![1, 1, 0, 0, 0, 0, 0, 0], ![0, 0, 0, 0, 0, 0, 0, 0]],  -- product 19
    ![![0, 0, 0, 0, 0, 0, 0, 0], ![0, 1, -1, 0, 0, 0, 0, 0]],  -- product 20
    ![![0, 1, -1, 0, 0, 0, 0, 0], ![0, 0, 0, 0, 0, 0, 0, 0]],  -- product 21
    ![![0, 0, 1, 0, 0, 0, 0, 0], ![0, 1, 0, 0, 0, 0, 0, 0]],  -- product 22
    ![![0, 0, 1, 0, 0, 0, 0, 0], ![0, 0, 0, -1, 0, 0, 0, 0]],  -- product 23
    ![![0, 0, 0, 0, 0, 0, 0, 0], ![0, 0, 1, 1, 0, 0, 0, 0]],  -- product 24
    ![![0, 0, 1, 1, 0, 0, 0, 0], ![0, 0, 0, 0, 0, 0, 0, 0]],  -- product 25
    ![![0, 0, 0, 0, 0, 0, 0, 0], ![0, 0, 0, 1, -1, 0, 0, 0]],  -- product 26
    ![![0, 0, 0, 1, -1, 0, 0, 0], ![0, 0, 0, 0, 0, 0, 0, 0]],  -- product 27
    ![![0, 0, 0, 0, 1, 0, 0, 0], ![0, 0, 0, 1, 0, 0, 0, 0]],  -- product 28
    ![![0, 0, 0, 0, 1, 0, 0, 0], ![0, 0, 0, 0, 0, -1, 0, 0]],  -- product 29
    ![![0, 0, 0, 0, 0, 0, 0, 0], ![0, 0, 0, 0, 1, 1, 0, 0]],  -- product 30
    ![![0, 0, 0, 0, 1, 1, 0, 0], ![0, 0, 0, 0, 0, 0, 0, 0]],  -- product 31
    ![![0, 0, 0, 0, 0, 0, 0, 0], ![0, 0, 0, 0, 0, 1, -1, 0]],  -- product 32
    ![![0, 0, 0, 0, 0, 1, -1, 0], ![0, 0, 0, 0, 0, 0, 0, 0]],  -- product 33
    ![![0, 0, 0, 0, 0, 0, 1, 0], ![0, 0, 0, 0, 0, 1, 0, 0]],  -- product 34
    ![![0, 0, 0, 0, 0, 0, 1, 0], ![0, 0, 0, 0, 0, 0, 0, -1]],  -- product 35
    ![![0, 0, 0, 0, 0, 0, 0, 0], ![0, 0, 0, 0, 0, 0, 1, 1]],  -- product 36
    ![![0, 0, 0, 0, 0, 0, 1, 1], ![0, 0, 0, 0, 0, 0, 0, 0]],  -- product 37
    ![![0, 0, 0, 0, 0, 0, 0, 0], ![-1, 0, 0, 0, 0, 0, 0, 1]],  -- product 38
    ![![-1, 0, 0, 0, 0, 0, 0, 1], ![0, 0, 0, 0, 0, 0, 0, 0]],  -- product 39
    ![![1, 0, 0, 0, 0, 0, 0, 0], ![0, 0, 0, 0, 0, 0, 0, 1]]]  -- product 40

/-- Coefficients `w` of the 40 products: `C i l += w r i l * a_r * b_r` (not transposed). -/
def w : Fin 40 → Fin 3 → Fin 8 → ℤ :=
  ![
    ![![1, 0, 0, 0, 0, 0, 0, 0], ![1, 0, 0, 0, 0, 0, 0, 0], ![0, 0, 0, 0, 0, 0, 0, 0]],  -- product 1
    ![![1, -1, 0, 0, 0, 0, 0, 1], ![0, 0, 0, 0, 0, 0, 0, -1], ![-1, 0, 0, 0, 0, 0, 0, -1]],  -- product 2
    ![![0, 1, 0, 0, 0, 0, 0, 0], ![0, 1, 0, 0, 0, 0, 0, 0], ![0, 1, 0, 0, 0, 0, 0, 0]],  -- product 3
    ![![0, 0, 0, 0, 0, 0, 0, 0], ![1, -1, -1, 0, 0, 0, 0, 0], ![0, 0, 0, 0, 0, 0, 0, 0]],  -- product 4
    ![![0, 0, 1, 0, 0, 0, 0, 0], ![0, 0, 1, 0, 0, 0, 0, 0], ![0, 0, 1, 0, 0, 0, 0, 0]],  -- product 5
    ![![0, 0, 0, 0, 0, 0, 0, 0], ![0, 0, 0, 0, 0, 0, 0, 0], ![0, 1, 1, -1, 0, 0, 0, 0]],  -- product 6
    ![![0, 0, 0, 1, 0, 0, 0, 0], ![0, 0, 0, 1, 0, 0, 0, 0], ![0, 0, 0, 1, 0, 0, 0, 0]],  -- product 7
    ![![0, 0, 1, -1, -1, 0, 0, 0], ![0, 0, 0, 0, 0, 0, 0, 0], ![0, 0, 0, 0, 0, 0, 0, 0]],  -- product 8
    ![![0, 0, 0, 0, 1, 0, 0, 0], ![0, 0, 0, 0, 1, 0, 0, 0], ![0, 0, 0, 0, 1, 0, 0, 0]],  -- product 9
    ![![0, 0, 0, 0, 0, 1, 0, 0], ![0, 0, 0, 1, 1, -1, 0, 0], ![0, 0, 0, 0, 0, 0, 0, 0]],  -- product 10
    ![![0, 0, 0, 0, 0, 0, 0, 0], ![0, 0, 0, 0, 0, 1, 0, 0], ![0, 0, 0, 0, 0, 1, 0, 0]],  -- product 11
    ![![0, 0, 0, 0, 0, 0, 1, 0], ![0, 0, 0, 0, 0, 0, -1, 0], ![0, 0, 0, 0, 1, -1, -1, 0]],  -- product 12
    ![![0, 0, 0, 0, 0, 0, 0, 0], ![0, 0, 0, 0, 0, 0, 1, 0], ![0, 0, 0, 0, 0, 0, 1, 0]],  -- product 13
    ![![0, 0, 0, 0, 0, 1, 0, 0], ![0, 0, 0, 0, 0, 0, 1, -1], ![0, 0, 0, 0, 0, 0, 0, 0]],  -- product 14
    ![![0, 0, 0, 0, 0, 0, 0, 1], ![0, 0, 0, 0, 0, 0, 0, 0], ![0, 0, 0, 0, 0, 0, 0, 0]],  -- product 15
    ![![0, 0, 0, 0, 0, 0, 1, 0], ![0, 0, 0, 0, 0, 0, -1, 0], ![-1, 0, 0, 0, 0, 0, 0, -1]],  -- product 16
    ![![0, -1, 0, 0, 0, 0, 0, 0], ![-1, 0, 0, 0, 0, 0, 0, 0], ![0, 0, 0, 0, 0, 0, 0, 0]],  -- product 17
    ![![0, 0, 0, 0, 0, 0, 0, 0], ![-1, 0, 0, 0, 0, 0, 0, 0], ![0, 0, 0, 0, 0, 0, 0, 0]],  -- product 18
    ![![0, 1, 0, 0, 0, 0, 0, 0], ![0, 0, 0, 0, 0, 0, 0, 0], ![0, 0, 0, 0, 0, 0, 0, 0]],  -- product 19
    ![![0, 0, 0, 0, 0, 0, 0, 0], ![0, 0, -1, 0, 0, 0, 0, 0], ![0, 0, 0, 0, 0, 0, 0, 0]],  -- product 20
    ![![0, 0, 0, 0, 0, 0, 0, 0], ![0, 0, 0, 0, 0, 0, 0, 0], ![0, -1, 0, 0, 0, 0, 0, 0]],  -- product 21
    ![![0, 0, 0, 0, 0, 0, 0, 0], ![0, 0, 1, 0, 0, 0, 0, 0], ![0, -1, 0, 0, 0, 0, 0, 0]],  -- product 22
    ![![0, 0, -1, 0, 0, 0, 0, 0], ![0, 0, 0, 0, 0, 0, 0, 0], ![0, 0, 0, -1, 0, 0, 0, 0]],  -- product 23
    ![![0, 0, -1, 0, 0, 0, 0, 0], ![0, 0, 0, 0, 0, 0, 0, 0], ![0, 0, 0, 0, 0, 0, 0, 0]],  -- product 24
    ![![0, 0, 0, 0, 0, 0, 0, 0], ![0, 0, 0, 0, 0, 0, 0, 0], ![0, 0, 0, 1, 0, 0, 0, 0]],  -- product 25
    ![![0, 0, 0, 0, -1, 0, 0, 0], ![0, 0, 0, 0, 0, 0, 0, 0], ![0, 0, 0, 0, 0, 0, 0, 0]],  -- product 26
    ![![0, 0, 0, 0, 0, 0, 0, 0], ![0, 0, 0, -1, 0, 0, 0, 0], ![0, 0, 0, 0, 0, 0, 0, 0]],  -- product 27
    ![![0, 0, 0, 0, 1, 0, 0, 0], ![0, 0, 0, -1, 0, 0, 0, 0], ![0, 0, 0, 0, 0, 0, 0, 0]],  -- product 28
    ![![0, 0, 0, 0, 0, 1, 0, 0], ![0, 0, 0, 0, 0, -1, 0, 0], ![0, 0, 0, 0, -1, 0, 0, 0]],  -- product 29
    ![![0, 0, 0, 0, 0, 0, 0, 0], ![0, 0, 0, 0, 0, 0, 0, 0], ![0, 0, 0, 0, -1, 0, 0, 0]],  -- product 30
    ![![0, 0, 0, 0, 0, -1, 0, 0], ![0, 0, 0, 0, 0, 1, 0, 0], ![0, 0, 0, 0, 0, 0, 0, 0]],  -- product 31
    ![![0, 0, 0, 0, 0, 0, 1, 0], ![0, 0, 0, 0, 0, 0, -1, 0], ![0, 0, 0, 0, 0, 0, -1, 0]],  -- product 32
    ![![0, 0, 0, 0, 0, -1, 0, 0], ![0, 0, 0, 0, 0, 0, 0, 0], ![0, 0, 0, 0, 0, 0, 0, 0]],  -- product 33
    ![![0, 0, 0, 0, 0, -1, -1, 0], ![0, 0, 0, 0, 0, 0, 1, 0], ![0, 0, 0, 0, 0, 0, 1, 0]],  -- product 34
    ![![0, 0, 0, 0, 0, 0, -1, 0], ![0, 0, 0, 0, 0, 0, 1, -1], ![0, 0, 0, 0, 0, 0, 0, 0]],  -- product 35
    ![![0, 0, 0, 0, 0, 0, -1, 0], ![0, 0, 0, 0, 0, 0, 1, 0], ![0, 0, 0, 0, 0, 0, 0, 0]],  -- product 36
    ![![0, 0, 0, 0, 0, 0, 0, 0], ![0, 0, 0, 0, 0, 0, 0, 1], ![0, 0, 0, 0, 0, 0, 0, 0]],  -- product 37
    ![![0, 0, 0, 0, 0, 0, 0, 0], ![0, 0, 0, 0, 0, 0, 0, 0], ![-1, 0, 0, 0, 0, 0, 0, 0]],  -- product 38
    ![![0, 0, 0, 0, 0, 0, 0, -1], ![0, 0, 0, 0, 0, 0, 0, 1], ![0, 0, 0, 0, 0, 0, 0, 1]],  -- product 39
    ![![0, 0, 0, 0, 0, 0, 0, -1], ![0, 0, 0, 0, 0, 0, 0, 1], ![1, 0, 0, 0, 0, 0, 0, 1]]]  -- product 40

/-- The tensor identity of the algorithm over `ℤ`: the 40 products together give exactly the
matrix multiplication tensor of `⟨3, 2, 8⟩`. Checked by the kernel. -/
theorem tensor_identity :
    ∀ (i : Fin 3) (j p : Fin 2) (q : Fin 8) (s : Fin 3) (t : Fin 8),
      ∑ r : Fin 40, u r i j * v r p q * w r s t = if i = s ∧ j = p ∧ q = t then 1 else 0 := by
  decide +kernel

variable {K : Type u} [Field K]

/-- The linear form `A ↦ ∑ i j, M i j * A i j` with integer coefficients `M`. -/
def intForm {a b : ℕ} (M : Fin a → Fin b → ℤ) : Matrix (Fin a) (Fin b) K →ₗ[K] K where
  toFun A := ∑ i, ∑ j, (M i j : K) * A i j
  map_add' A B := by
    simp only [Matrix.add_apply, mul_add, Finset.sum_add_distrib]
  map_smul' c A := by
    simp only [Matrix.smul_apply, smul_eq_mul, RingHom.id_apply, Finset.mul_sum]
    refine Finset.sum_congr rfl fun i _ => Finset.sum_congr rfl fun j _ => ?_
    ring

theorem intForm_apply {a b : ℕ} (M : Fin a → Fin b → ℤ) (A : Matrix (Fin a) (Fin b) K) :
    intForm M A = ∑ i, ∑ j, (M i j : K) * A i j := rfl

/-- The algorithm `verfahren/3x2x8-r40-hk71.json` for `⟨3, 2, 8⟩` with 40 products, valid over
every field. -/
def algorithm (K : Type u) [Field K] : BilinearAlgorithm K 3 2 8 40 where
  alpha r := intForm (u r)
  beta r := intForm (v r)
  coeff r := Matrix.of fun s t => (w r s t : K)
  correct A B := by
    ext s t
    simp only [Matrix.sum_apply, Matrix.smul_apply, smul_eq_mul, intForm_apply,
      Matrix.of_apply]
    -- Right-hand side as a sum over `(i, j, p, q)` with the integer coefficient of the tensor.
    have hR : (∑ r : Fin 40, (∑ i, ∑ j, (u r i j : K) * A i j) *
          (∑ p, ∑ q, (v r p q : K) * B p q) * (w r s t : K)) =
        ∑ p, ∑ q, ∑ i, ∑ j,
          A i j * B p q * ((∑ r : Fin 40, u r i j * v r p q * w r s t : ℤ) : K) := by
      simp only [Finset.sum_mul, Finset.mul_sum, Int.cast_sum, Int.cast_mul]
      -- Move the sum over the products `r` innermost.
      rw [Finset.sum_comm]
      refine Finset.sum_congr rfl fun p _ => ?_
      rw [Finset.sum_comm]
      refine Finset.sum_congr rfl fun q _ => ?_
      rw [Finset.sum_comm]
      refine Finset.sum_congr rfl fun i _ => ?_
      rw [Finset.sum_comm]
      refine Finset.sum_congr rfl fun j _ => Finset.sum_congr rfl fun r _ => ?_
      ring
    rw [hR]
    simp only [tensor_identity]
    simp only [Matrix.mul_apply, apply_ite (Int.cast : ℤ → K), Int.cast_one, Int.cast_zero,
      mul_ite, mul_one, mul_zero, ite_and]
    simp [Finset.sum_ite_eq, Finset.sum_ite_eq']

/-- **L-32** ((7b)). For every field `K`, `R_K(⟨3, 2, 8⟩) ≤ 40`. -/
theorem rank_three_two_eight_le_40 (K : Type u) [Field K] : tensorRank K 3 2 8 ≤ 40 :=
  tensorRank_le (algorithm K)

end Upper3x2x8

end YangBounds
