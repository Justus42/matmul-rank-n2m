/-
S14-R3-A: probe of the two final theorems of stage 14 over `ZMod 2` and `ZMod 3`
(protocol 0.16, section 3, stage 14, "Charakteristik 2" and "Schlusslauf"). Run from lean/
after `lake build`:

    lake env lean ../.github/scripts/s14_probe.lean

The probe imports the solution file `MatMulRank.SolutionBundle` and applies both theorems
to the field `ZMod 2` (characteristic 2) and to the field `ZMod 3`. It changes no Lean file
and declares nothing (only `example`, `#check`, `#print axioms`). It sets no status.
The workflow step fails if Lean reports an error, a warning or `sorry`.
-/
import MatMulRank.SolutionBundle
import Mathlib.Algebra.Field.ZMod

-- `ZMod 2` has characteristic 2 and `ZMod 3` does not.
example : (2 : ZMod 2) = 0 := rfl
example : (2 : ZMod 3) ≠ 0 := by decide

-- Both theorems over `ZMod 2` and `ZMod 3`, general `m`.
example (m : ℕ) (hm : 12 ≤ m) : 24 * m + 7 ≤ 5 * MatMulRank.tensorRank (ZMod 2) 3 2 m :=
  MatMulRank.rank_three_two_yang_plus_one (ZMod 2) m hm
example (m : ℕ) (hm : 12 ≤ m) : 24 * m + 7 ≤ 5 * MatMulRank.tensorRank (ZMod 3) 3 2 m :=
  MatMulRank.rank_three_two_yang_plus_one (ZMod 3) m hm
example (m : ℕ) : 1647 * m ≤ 340 * MatMulRank.tensorRank (ZMod 2) 3 2 m :=
  MatMulRank.rank_three_two_slope_1647_340 (ZMod 2) m
example (m : ℕ) : 1647 * m ≤ 340 * MatMulRank.tensorRank (ZMod 3) 3 2 m :=
  MatMulRank.rank_three_two_slope_1647_340 (ZMod 3) m

-- Yang + 1 over `ZMod 2` for one value of each residue class mod 5 (m = 12, ..., 16).
example : 24 * 12 + 7 ≤ 5 * MatMulRank.tensorRank (ZMod 2) 3 2 12 :=
  MatMulRank.rank_three_two_yang_plus_one (ZMod 2) 12 (by norm_num)
example : 24 * 13 + 7 ≤ 5 * MatMulRank.tensorRank (ZMod 2) 3 2 13 :=
  MatMulRank.rank_three_two_yang_plus_one (ZMod 2) 13 (by norm_num)
example : 24 * 14 + 7 ≤ 5 * MatMulRank.tensorRank (ZMod 2) 3 2 14 :=
  MatMulRank.rank_three_two_yang_plus_one (ZMod 2) 14 (by norm_num)
example : 24 * 15 + 7 ≤ 5 * MatMulRank.tensorRank (ZMod 2) 3 2 15 :=
  MatMulRank.rank_three_two_yang_plus_one (ZMod 2) 15 (by norm_num)
example : 24 * 16 + 7 ≤ 5 * MatMulRank.tensorRank (ZMod 2) 3 2 16 :=
  MatMulRank.rank_three_two_yang_plus_one (ZMod 2) 16 (by norm_num)

-- Numerical consequences at m = 16: 391 ≤ 5 R gives R ≥ 79, 26352 ≤ 340 R gives R ≥ 78.
example : 79 ≤ MatMulRank.tensorRank (ZMod 2) 3 2 16 := by
  have h := MatMulRank.rank_three_two_yang_plus_one (ZMod 2) 16 (by norm_num)
  omega
example : 79 ≤ MatMulRank.tensorRank (ZMod 3) 3 2 16 := by
  have h := MatMulRank.rank_three_two_yang_plus_one (ZMod 3) 16 (by norm_num)
  omega
example : 78 ≤ MatMulRank.tensorRank (ZMod 2) 3 2 16 := by
  have h := MatMulRank.rank_three_two_slope_1647_340 (ZMod 2) 16
  omega

#check MatMulRank.rank_three_two_yang_plus_one (ZMod 2)
#check MatMulRank.rank_three_two_yang_plus_one (ZMod 3)
#check MatMulRank.rank_three_two_slope_1647_340 (ZMod 2)
#check MatMulRank.rank_three_two_slope_1647_340 (ZMod 3)
#print axioms MatMulRank.rank_three_two_yang_plus_one
#print axioms MatMulRank.rank_three_two_slope_1647_340
