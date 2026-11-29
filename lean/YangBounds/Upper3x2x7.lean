module

public import YangBounds.Basic
public import Mathlib.Data.Fin.VecNotation
public import Mathlib.Algebra.BigOperators.Fin
public import Mathlib.Algebra.BigOperators.Ring.Finset
public import Mathlib.Data.Int.Cast.Lemmas
public import Mathlib.Tactic.Ring

@[expose] public section

/-!
# Upper bound `R(⟨3, 2, 7⟩) ≤ 35` over every field

Task S6-03 (stage 6, round 1, role: formaliser).

The algorithm is the integer algorithm `verfahren/3x2x7-r35-hk71.json` (claim B-020, coefficient
ring `Z`, 35 products, Hopcroft–Kerr 1971 band construction; coefficients in `u` and `w` are
`-2, -1, 0, 1, 2`, in `v` they are `-1, 0, 1`). The coefficient tables `u`, `v`, `w` below were
generated mechanically from that file (state of branch `stufe6` at commit `2ea5e01`, SHA-256 of
the JSON file `8a2445a69882095c4ac794ab3caf4aff59e657dc94919f87086b41c4b47c29ef`), one entry per
product in the order of the file. The meaning is that of `verfahren/README.md`, Section 2:
`a_r = ∑ u r i j * A i j`, `b_r = ∑ v r j l * B j l`, `C i l += w r i l * a_r * b_r`.
All coefficients are integers, so the algorithm is valid over every field; nothing depends on
the characteristic.

The statement uses the same definitions `YangBounds.BilinearAlgorithm` and
`YangBounds.tensorRank` (`YangBounds/Basic.lean`) as the theorems on `⟨4, 2, 4⟩`
(`YangBounds.Upper4x2x4.rank_four_two_four_le_26`,
`YangBounds.Gleich444.rank_four_two_four_eq_26`), so that together with a lower bound
`35 ≤ tensorRank K 3 2 7` it gives `tensorRank K 3 2 7 = 35` by `le_antisymm`.

The proof follows `YangBounds/Upper3x2x6.lean` and `YangBounds/Upper4x2x4.lean`:

1. `tensor_identity`: over `ℤ`, `∑ r, u r i j * v r p q * w r s t` is `1` if `i = s`, `j = p`,
   `q = t` and `0` otherwise, for all 1764 index tuples. This is a finite computation with
   integers, checked by the Lean kernel (`decide +kernel`; this is not `native_decide`, it adds
   no axiom and does not use the compiler).
2. `algorithm`: the coefficients are mapped into an arbitrary field `K` with the cast
   `ℤ → K`. Correctness follows from the tensor identity by expanding both sides into sums
   over all `(i, j, p, q)`.
3. `rank_three_two_seven_le_35`: `tensorRank_le` applied to `algorithm`.
-/

namespace YangBounds

namespace Upper3x2x7

universe u

/-- Coefficients `u` of the 35 products: `a_r = ∑ u r i j * A i j`. -/
def u : Fin 35 → Fin 3 → Fin 2 → ℤ :=
  ![
    ![![0, 1], ![0, 0], ![0, 0]],  -- product 1
    ![![1, -1], ![0, 0], ![0, 0]],  -- product 2
    ![![0, 0], ![1, 0], ![0, 0]],  -- product 3
    ![![0, 0], ![1, -1], ![0, 0]],  -- product 4
    ![![0, 0], ![0, 0], ![0, 1]],  -- product 5
    ![![0, 0], ![0, 0], ![1, -1]],  -- product 6
    ![![1, 0], ![1, 0], ![0, 0]],  -- product 7
    ![![1, -1], ![1, -1], ![0, 0]],  -- product 8
    ![![0, 0], ![0, 1], ![0, 1]],  -- product 9
    ![![0, 0], ![1, -1], ![1, -1]],  -- product 10
    ![![1, 0], ![1, 0], ![1, 0]],  -- product 11
    ![![1, -1], ![1, -1], ![1, -1]],  -- product 12
    ![![0, 0], ![0, 0], ![1, 0]],  -- product 13
    ![![0, 0], ![0, 0], ![0, 1]],  -- product 14
    ![![-1, 0], ![-1, 0], ![0, 0]],  -- product 15
    ![![0, -1], ![-1, 0], ![0, 0]],  -- product 16
    ![![0, -1], ![0, -1], ![0, 0]],  -- product 17
    ![![0, 0], ![-1, 0], ![-1, 0]],  -- product 18
    ![![0, 0], ![-1, 0], ![0, -1]],  -- product 19
    ![![0, 0], ![0, -1], ![0, -1]],  -- product 20
    ![![-1, 0], ![-1, 0], ![-1, 0]],  -- product 21
    ![![-1, 0], ![-1, 0], ![0, -1]],  -- product 22
    ![![0, -1], ![0, -1], ![0, -1]],  -- product 23
    ![![-1, 0], ![-2, 0], ![-1, 0]],  -- product 24
    ![![-1, 0], ![-1, -1], ![0, -1]],  -- product 25
    ![![0, -1], ![0, -2], ![0, -1]],  -- product 26
    ![![-1, 0], ![-2, 0], ![-2, 0]],  -- product 27
    ![![-1, 0], ![-1, -1], ![-1, -1]],  -- product 28
    ![![0, -1], ![0, -2], ![0, -2]],  -- product 29
    ![![-1, 1], ![-1, 1], ![-2, 2]],  -- product 30
    ![![-1, 1], ![-1, 1], ![-1, 2]],  -- product 31
    ![![0, -1], ![0, -1], ![0, -2]],  -- product 32
    ![![-1, 0], ![0, 0], ![-1, 0]],  -- product 33
    ![![-1, 1], ![0, 0], ![-1, 0]],  -- product 34
    ![![-1, 1], ![0, 0], ![-1, 1]]]  -- product 35

/-- Coefficients `v` of the 35 products: `b_r = ∑ v r j l * B j l`. -/
def v : Fin 35 → Fin 2 → Fin 7 → ℤ :=
  ![
    ![![1, 0, 0, 0, 0, 0, 0], ![1, 0, 0, 0, 0, 0, 0]],  -- product 1
    ![![1, 0, 0, 0, 0, 0, 0], ![0, 0, 0, 0, 0, 0, 0]],  -- product 2
    ![![0, 1, 0, 0, 0, 0, 0], ![0, 1, 0, 0, 0, 0, 0]],  -- product 3
    ![![0, 0, 0, 0, 0, 0, 0], ![0, 1, 0, 0, 0, 0, 0]],  -- product 4
    ![![0, 0, 1, 0, 0, 0, 0], ![0, 0, 1, 0, 0, 0, 0]],  -- product 5
    ![![0, 0, 1, 0, 0, 0, 0], ![0, 0, 0, 0, 0, 0, 0]],  -- product 6
    ![![0, 0, 0, 1, 0, 0, 0], ![0, 0, 0, 1, 0, 0, 0]],  -- product 7
    ![![0, 0, 0, 0, 0, 0, 0], ![0, 0, 0, 1, 0, 0, 0]],  -- product 8
    ![![0, 0, 0, 0, 1, 0, 0], ![0, 0, 0, 0, 1, 0, 0]],  -- product 9
    ![![0, 0, 0, 0, 1, 0, 0], ![0, 0, 0, 0, 0, 0, 0]],  -- product 10
    ![![0, 0, 0, 0, 0, 1, 0], ![0, 0, 0, 0, 0, 1, 0]],  -- product 11
    ![![0, 0, 0, 0, 0, 0, 0], ![0, 0, 0, 0, 0, 1, 0]],  -- product 12
    ![![0, 0, 0, 0, 0, 0, 1], ![0, 0, 0, 0, 0, 0, 0]],  -- product 13
    ![![0, 0, 0, 0, 0, 0, 0], ![0, 0, 0, 0, 0, 0, 1]],  -- product 14
    ![![-1, -1, 0, 0, 0, 0, 0], ![0, 0, 0, 0, 0, 0, 0]],  -- product 15
    ![![-1, 0, 0, 0, 0, 0, 0], ![0, 1, 0, 0, 0, 0, 0]],  -- product 16
    ![![0, 0, 0, 0, 0, 0, 0], ![-1, -1, 0, 0, 0, 0, 0]],  -- product 17
    ![![0, -1, -1, 0, 0, 0, 0], ![0, 0, 0, 0, 0, 0, 0]],  -- product 18
    ![![0, 0, 1, 0, 0, 0, 0], ![0, -1, 0, 0, 0, 0, 0]],  -- product 19
    ![![0, 0, 0, 0, 0, 0, 0], ![0, -1, -1, 0, 0, 0, 0]],  -- product 20
    ![![0, 0, -1, -1, 0, 0, 0], ![0, 0, 0, 0, 0, 0, 0]],  -- product 21
    ![![0, 0, -1, 0, 0, 0, 0], ![0, 0, 0, 1, 0, 0, 0]],  -- product 22
    ![![0, 0, 0, 0, 0, 0, 0], ![0, 0, -1, -1, 0, 0, 0]],  -- product 23
    ![![0, 0, 0, -1, -1, 0, 0], ![0, 0, 0, 0, 0, 0, 0]],  -- product 24
    ![![0, 0, 0, 0, 1, 0, 0], ![0, 0, 0, -1, 0, 0, 0]],  -- product 25
    ![![0, 0, 0, 0, 0, 0, 0], ![0, 0, 0, -1, -1, 0, 0]],  -- product 26
    ![![0, 0, 0, 0, -1, -1, 0], ![0, 0, 0, 0, 0, 0, 0]],  -- product 27
    ![![0, 0, 0, 0, -1, 0, 0], ![0, 0, 0, 0, 0, 1, 0]],  -- product 28
    ![![0, 0, 0, 0, 0, 0, 0], ![0, 0, 0, 0, -1, -1, 0]],  -- product 29
    ![![0, 0, 0, 0, 0, -1, -1], ![0, 0, 0, 0, 0, 0, 0]],  -- product 30
    ![![0, 0, 0, 0, 0, -1, -1], ![0, 0, 0, 0, 0, -1, 0]],  -- product 31
    ![![0, 0, 0, 0, 0, -1, -1], ![0, 0, 0, 0, 0, -1, -1]],  -- product 32
    ![![-1, 0, 0, 0, 0, 0, -1], ![-1, 0, 0, 0, 0, 0, -1]],  -- product 33
    ![![-1, 0, 0, 0, 0, 0, 0], ![-1, 0, 0, 0, 0, 0, -1]],  -- product 34
    ![![0, 0, 0, 0, 0, 0, 0], ![-1, 0, 0, 0, 0, 0, -1]]]  -- product 35

/-- Coefficients `w` of the 35 products: `C i l += w r i l * a_r * b_r` (not transposed). -/
def w : Fin 35 → Fin 3 → Fin 7 → ℤ :=
  ![
    ![![1, 0, 0, 0, 0, 0, -1], ![-1, 0, 0, 0, 0, 0, 1], ![0, 0, 0, 0, 0, 0, 0]],  -- product 1
    ![![1, -1, 0, 0, 0, 0, 0], ![0, 0, 0, 0, 0, 0, 0], ![-1, 0, 0, 0, 0, 0, 0]],  -- product 2
    ![![0, -1, 0, 0, 0, 0, 0], ![0, 1, 0, 0, 0, 0, 0], ![0, -1, 0, 0, 0, 0, 0]],  -- product 3
    ![![0, 0, -1, 0, 0, 0, 0], ![1, -1, 1, 0, 0, 0, 0], ![0, 0, 0, 0, 0, 0, 0]],  -- product 4
    ![![0, 0, 0, 0, 0, 0, 0], ![0, 0, -1, 0, 0, 0, 0], ![0, 0, 1, 0, 0, 0, 0]],  -- product 5
    ![![0, 0, 0, -1, 0, 0, 0], ![0, 0, 0, 1, 0, 0, 0], ![0, -1, 1, -1, 0, 0, 0]],  -- product 6
    ![![0, 0, 0, 1, 0, 0, 0], ![0, 0, 0, 0, 0, 0, 0], ![0, 0, 0, -1, 0, 0, 0]],  -- product 7
    ![![0, 0, 1, -1, 0, 0, 0], ![0, 0, 0, 0, 1, 0, 0], ![0, 0, 0, 0, -1, 0, 0]],  -- product 8
    ![![0, 0, 0, 0, -2, 0, 0], ![0, 0, 0, 0, 1, 0, 0], ![0, 0, 0, 0, 0, 0, 0]],  -- product 9
    ![![0, 0, 0, 1, -1, 1, 0], ![0, 0, 0, -1, 1, -1, 0], ![0, 0, 0, 0, 0, 0, 0]],  -- product 10
    ![![0, 0, 0, 0, 0, 2, 0], ![0, 0, 0, 0, 0, -1, -1], ![0, 0, 0, 0, 0, 0, 0]],  -- product 11
    ![![0, 0, 0, 0, 1, -1, 0], ![0, 0, 0, 0, -1, -1, 0], ![0, 0, 0, 0, 1, 1, 0]],  -- product 12
    ![![0, 0, 0, 0, 0, 0, -1], ![0, 0, 0, 0, 0, 1, 0], ![0, 0, 0, 0, 0, -1, 1]],  -- product 13
    ![![0, 0, 0, 0, 0, 0, 0], ![0, 0, 0, 0, 0, 0, -2], ![-1, 0, 0, 0, 0, 0, 1]],  -- product 14
    ![![0, 1, 0, 0, 0, 0, 0], ![0, 0, 0, 0, 0, 0, 0], ![0, 0, 0, 0, 0, 0, 0]],  -- product 15
    ![![0, -1, 0, 0, 0, 0, 0], ![1, 0, 0, 0, 0, 0, 0], ![0, 0, 0, 0, 0, 0, 0]],  -- product 16
    ![![0, 0, 0, 0, 0, 0, 0], ![1, 0, 0, 0, 0, 0, 0], ![0, 0, 0, 0, 0, 0, 0]],  -- product 17
    ![![0, 0, 0, 0, 0, 0, 0], ![0, 0, 0, 0, 0, 0, 0], ![0, 1, 0, 0, 0, 0, 0]],  -- product 18
    ![![0, 0, 1, 0, 0, 0, 0], ![0, 0, -1, 0, 0, 0, 0], ![0, 1, 0, 0, 0, 0, 0]],  -- product 19
    ![![0, 0, -1, 0, 0, 0, 0], ![0, 0, 1, 0, 0, 0, 0], ![0, 0, 0, 0, 0, 0, 0]],  -- product 20
    ![![0, 0, 0, 1, 0, 0, 0], ![0, 0, 0, -1, 0, 0, 0], ![0, 0, 0, 1, 0, 0, 0]],  -- product 21
    ![![0, 0, 1, -1, 0, 0, 0], ![0, 0, 0, 1, 0, 0, 0], ![0, 0, 0, -1, 0, 0, 0]],  -- product 22
    ![![0, 0, 1, 0, 0, 0, 0], ![0, 0, 0, 0, 0, 0, 0], ![0, 0, 0, 0, 0, 0, 0]],  -- product 23
    ![![0, 0, 0, -1, 0, 0, 0], ![0, 0, 0, 1, 0, 0, 0], ![0, 0, 0, 0, 0, 0, 0]],  -- product 24
    ![![0, 0, 0, -1, 0, 0, 0], ![0, 0, 0, 1, -1, 0, 0], ![0, 0, 0, 0, 1, 0, 0]],  -- product 25
    ![![0, 0, 0, 0, 0, 0, 0], ![0, 0, 0, 0, 1, 0, 0], ![0, 0, 0, 0, -1, 0, 0]],  -- product 26
    ![![0, 0, 0, 0, 0, -1, 0], ![0, 0, 0, 0, 0, 1, 0], ![0, 0, 0, 0, 0, 0, 0]],  -- product 27
    ![![0, 0, 0, 0, 1, 1, 0], ![0, 0, 0, 0, -1, -1, 0], ![0, 0, 0, 0, 1, 0, 0]],  -- product 28
    ![![0, 0, 0, 0, 1, 0, 0], ![0, 0, 0, 0, -1, 0, 0], ![0, 0, 0, 0, 1, 0, 0]],  -- product 29
    ![![0, 0, 0, 0, 0, 0, 0], ![0, 0, 0, 0, 0, -1, 0], ![0, 0, 0, 0, 0, 1, 0]],  -- product 30
    ![![0, 0, 0, 0, 0, 0, 0], ![0, 0, 0, 0, 0, 1, 1], ![0, 0, 0, 0, 0, -1, 0]],  -- product 31
    ![![0, 0, 0, 0, 0, 0, 0], ![0, 0, 0, 0, 0, 0, 1], ![0, 0, 0, 0, 0, 0, 0]],  -- product 32
    ![![0, 0, 0, 0, 0, 0, 1], ![0, 0, 0, 0, 0, 0, -1], ![0, 0, 0, 0, 0, 0, 0]],  -- product 33
    ![![0, 0, 0, 0, 0, 0, -1], ![0, 0, 0, 0, 0, 0, 1], ![1, 0, 0, 0, 0, 0, 0]],  -- product 34
    ![![0, 0, 0, 0, 0, 0, 0], ![0, 0, 0, 0, 0, 0, 0], ![-1, 0, 0, 0, 0, 0, 0]]]  -- product 35

/-- The tensor identity of the algorithm over `ℤ`: the 35 products together give exactly the
matrix multiplication tensor of `⟨3, 2, 7⟩`. Checked by the kernel. -/
theorem tensor_identity :
    ∀ (i : Fin 3) (j p : Fin 2) (q : Fin 7) (s : Fin 3) (t : Fin 7),
      ∑ r : Fin 35, u r i j * v r p q * w r s t = if i = s ∧ j = p ∧ q = t then 1 else 0 := by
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

/-- The algorithm `verfahren/3x2x7-r35-hk71.json` for `⟨3, 2, 7⟩` with 35 products, valid over
every field. -/
def algorithm (K : Type u) [Field K] : BilinearAlgorithm K 3 2 7 35 where
  alpha r := intForm (u r)
  beta r := intForm (v r)
  coeff r := Matrix.of fun s t => (w r s t : K)
  correct A B := by
    ext s t
    simp only [Matrix.sum_apply, Matrix.smul_apply, smul_eq_mul, intForm_apply,
      Matrix.of_apply]
    -- Right-hand side as a sum over `(i, j, p, q)` with the integer coefficient of the tensor.
    have hR : (∑ r : Fin 35, (∑ i, ∑ j, (u r i j : K) * A i j) *
          (∑ p, ∑ q, (v r p q : K) * B p q) * (w r s t : K)) =
        ∑ p, ∑ q, ∑ i, ∑ j,
          A i j * B p q * ((∑ r : Fin 35, u r i j * v r p q * w r s t : ℤ) : K) := by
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

/-- **Upper bound for `⟨3, 2, 7⟩`.** For every field `K` there is a bilinear algorithm with 35
products for the product of a `3 × 2` and a `2 × 7` matrix: `R_K(⟨3, 2, 7⟩) ≤ 35`. -/
theorem rank_three_two_seven_le_35 (K : Type u) [Field K] :
    tensorRank K 3 2 7 ≤ 35 :=
  tensorRank_le (algorithm K)

end Upper3x2x7

end YangBounds
