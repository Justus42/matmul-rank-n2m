/-
S15-R2-A: probe of the two theorems of the stage-15 solution file over `ZMod 2` and `ZMod 3`
(protocol 0.17, section 3, stage 15, "Charakteristik 2" and "Schlusslauf"). Run from lean/
after `lake build`:

    lake env lean ../.github/scripts/s15_probe.lean

The probe imports the solution file `MatMulRank.SolutionBundle6313` (and not
`MatMulRank.SolutionBundle`, which declares `MatMulRank.rank_three_two_yang_plus_one` too) and
applies both theorems to the field `ZMod 2` (characteristic 2) and to the field `ZMod 3`.
It changes no Lean file and declares nothing (only `example`, `#check`, `#print axioms`).
It sets no status. The workflow step fails if Lean reports an error, a warning or `sorry`.
-/
import MatMulRank.SolutionBundle6313
import Mathlib.Algebra.Field.ZMod

-- `ZMod 2` has characteristic 2 and `ZMod 3` does not.
example : (2 : ZMod 2) = 0 := rfl
example : (2 : ZMod 3) ≠ 0 := by decide

-- Both theorems over `ZMod 2` and `ZMod 3`, general `m`.
example (m : ℕ) (hm : 12 ≤ m) : 24 * m + 7 ≤ 5 * MatMulRank.tensorRank (ZMod 2) 3 2 m :=
  MatMulRank.rank_three_two_yang_plus_one (ZMod 2) m hm
example (m : ℕ) (hm : 12 ≤ m) : 24 * m + 7 ≤ 5 * MatMulRank.tensorRank (ZMod 3) 3 2 m :=
  MatMulRank.rank_three_two_yang_plus_one (ZMod 3) m hm
example (m : ℕ) : 63 * m ≤ 13 * MatMulRank.tensorRank (ZMod 2) 3 2 m :=
  MatMulRank.rank_three_two_slope_63_13 (ZMod 2) m
example (m : ℕ) : 63 * m ≤ 13 * MatMulRank.tensorRank (ZMod 3) 3 2 m :=
  MatMulRank.rank_three_two_slope_63_13 (ZMod 3) m

-- Numerical consequences at m = 16: 391 ≤ 5 R gives R ≥ 79, 1008 ≤ 13 R gives R ≥ 78.
example : 79 ≤ MatMulRank.tensorRank (ZMod 2) 3 2 16 := by
  have h := MatMulRank.rank_three_two_yang_plus_one (ZMod 2) 16 (by norm_num)
  omega
example : 79 ≤ MatMulRank.tensorRank (ZMod 3) 3 2 16 := by
  have h := MatMulRank.rank_three_two_yang_plus_one (ZMod 3) 16 (by norm_num)
  omega
example : 78 ≤ MatMulRank.tensorRank (ZMod 2) 3 2 16 := by
  have h := MatMulRank.rank_three_two_slope_63_13 (ZMod 2) 16
  omega
example : 78 ≤ MatMulRank.tensorRank (ZMod 3) 3 2 16 := by
  have h := MatMulRank.rank_three_two_slope_63_13 (ZMod 3) 16
  omega

-- At m = 13: 819 ≤ 13 R gives R ≥ 63 over both fields.
example : 63 ≤ MatMulRank.tensorRank (ZMod 2) 3 2 13 := by
  have h := MatMulRank.rank_three_two_slope_63_13 (ZMod 2) 13
  omega
example : 63 ≤ MatMulRank.tensorRank (ZMod 3) 3 2 13 := by
  have h := MatMulRank.rank_three_two_slope_63_13 (ZMod 3) 13
  omega

#check MatMulRank.rank_three_two_yang_plus_one (ZMod 2)
#check MatMulRank.rank_three_two_yang_plus_one (ZMod 3)
#check MatMulRank.rank_three_two_slope_63_13 (ZMod 2)
#check MatMulRank.rank_three_two_slope_63_13 (ZMod 3)
#print axioms MatMulRank.rank_three_two_yang_plus_one
#print axioms MatMulRank.rank_three_two_slope_63_13
