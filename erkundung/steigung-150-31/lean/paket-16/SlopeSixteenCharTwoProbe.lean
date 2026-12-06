import YangBounds.SlopeSixteenCharTwoWzero
import Mathlib.Algebra.Field.ZMod

open YangBounds.Slope.Brent

example : (2 : ZMod 2) = 0 := by decide
example : (2 : ZMod 3) ≠ 0 := by decide

#check @c16_Yline_false (ZMod 2)
#check @c16_B3_w1_false (ZMod 2)
#check @c16_B3_w1_false_of_alg (ZMod 2)
#check @c16_B3_char_two_w_zero (ZMod 2)
#check @c16_B3_char_two_w_zero_of_alg (ZMod 2)
#check @f_zero_of_sq_mem (ZMod 2)
#check @rank_contra_of_Om_zero (ZMod 2)
#check @Lsp_split (ZMod 2)
#check @pair_rel (ZMod 3)
#check @psi_quad_rank (ZMod 3)
#check @finrank_Lsp_le (ZMod 3)

#check @YangBounds.Slope.Brent.det_cubic (ZMod 2)
#check @YangBounds.Slope.Brent.H_le_WP1_of_w0 (ZMod 2)
#check @YangBounds.Slope.Brent.false_of_syz_of_Isp_zero (ZMod 2)
#check @YangBounds.Slope.Brent.c16_w0_R0_false (ZMod 2)
#check @YangBounds.Slope.Brent.c16_w0_R1_DE_eq_DH' (ZMod 2)
#check @YangBounds.Slope.Brent.c16_B3_char_two_R0_false (ZMod 2)
#check @YangBounds.Slope.Brent.c16_B3_char_two_R0_false_of_alg (ZMod 2)
#check @YangBounds.Slope.Brent.H_le_WP1_of_w0 (ZMod 3)
#check @YangBounds.Slope.Brent.det_cubic (ZMod 3)
#check @YangBounds.Slope.Brent.syz_pair_triple_mem_DH (ZMod 2)
#check @YangBounds.Slope.Brent.syz_pair_triple_mem_DH (ZMod 3)
