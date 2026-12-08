import MatMulRank.SolutionYangPlusOneSixteenAny
import Mathlib.Algebra.Field.ZMod

open YangBounds.Slope.Brent

example : (2 : ZMod 2) = 0 := by decide
example : (2 : ZMod 3) ≠ 0 := by decide

example : 24 * 16 + 7 ≤ 5 * MatMulRank.tensorRank (ZMod 2) 3 2 16 :=
  MatMulRank.rank_three_two_yang_plus_one_sixteen_any (ZMod 2)
example : 24 * 16 + 7 ≤ 5 * MatMulRank.tensorRank (ZMod 3) 3 2 16 :=
  MatMulRank.rank_three_two_yang_plus_one_sixteen_any (ZMod 3)
example : 24 * 16 + 7 ≤ 5 * YangBounds.tensorRank (ZMod 2) 3 2 16 :=
  YangBounds.lower_bound_yang_plus_one_sixteen_any (ZMod 2)
example : 24 * 16 + 7 ≤ 5 * YangBounds.tensorRank (ZMod 3) 3 2 16 :=
  YangBounds.lower_bound_yang_plus_one_sixteen_any (ZMod 3)

#check @c16_w0_no_small_DE (ZMod 2)
#check @c16_w0_R1_false (ZMod 2)
#check @c16_B3_char_two_false (ZMod 2)
#check @c16_B3_char_two_false_of_alg (ZMod 2)
#check @c16_B_ne_three_any (ZMod 2)
#check @c16_B_ne_three_any (ZMod 3)
#check @singular_pencil_false (ZMod 2)
#check @good_plane (ZMod 2)
#check @good_plane (ZMod 3)
#check @new_mem_E (ZMod 2)
