module

public import YangBounds.PappusCheck
import Mathlib.Tactic.NormNum

@[expose] public section

namespace MatMulRank.Pappus

/-- Integers as differences `x.1 - x.2` of natural numbers, so that the kernel
computes only with natural numbers. Digits use the encoding of `qOps`: `2n`
stands for `n` and `2n + 1` for `-n - 1`. A diagonal output entry must equal 6. -/
def pairOps : Arithmetic (Nat × Nat) where
  base := 256
  read x := if x % 2 == 0 then (x / 2, 0) else (0, x / 2 + 1)
  add x y := (x.1 + y.1, x.2 + y.2)
  mul x y := (x.1 * y.1 + x.2 * y.2, x.1 * y.2 + x.2 * y.1)
  test x b := x.1 == x.2 + (if b then 6 else 0)

variable {K : Type*} [Field K]

theorem pair_sound (h2 : (2 : K) ≠ 0) (h3 : (3 : K) ≠ 0) :
    Sound pairOps (fun x => (x.1 : K) - x.2) (6 : K) where
  zero := by simp [pairOps]
  add x y := by simp only [pairOps, Nat.cast_add]; ring
  mul x y := by simp only [pairOps, Nat.cast_add, Nat.cast_mul]; ring
  test x b h := by
    have e : x.1 = x.2 + (if b then 6 else 0) := beq_iff_eq.mp h
    rw [e]
    cases b <;> simp
  nz := by
    rw [show (6 : K) = 2 * 3 by norm_num]
    exact mul_ne_zero h2 h3

end MatMulRank.Pappus
