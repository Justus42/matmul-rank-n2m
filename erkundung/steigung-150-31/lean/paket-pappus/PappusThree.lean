module

public import YangBounds.PappusThreeSmall
public import YangBounds.PappusThreeLarge
public import Mathlib.Algebra.Field.ZMod

@[expose] public section

namespace MatMulRank.Pappus

theorem three_sound : Sound gf3Ops (fun n => (n : ZMod 3)) 1 where
  zero := Nat.cast_zero
  add := Nat.cast_add
  mul := Nat.cast_mul
  test x b h := by
    apply ZMod.val_injective 3
    rw [ZMod.val_natCast]
    cases b <;> exact beq_iff_eq.mp h
  nz := one_ne_zero

noncomputable def alg15 : BilinearAlgorithm (ZMod 3) 3 2 15 74 :=
  algorithm gf3_15 three_sound gf3_15_check

noncomputable def alg16 : BilinearAlgorithm (ZMod 3) 3 2 16 79 :=
  algorithm gf3_16 three_sound gf3_16_check

variable (K : Type*) [Field K] [CharP K 3]

/-- Transport the checked coefficients along the prime-field homomorphism. -/
theorem three_cast_sound :
    Sound gf3Ops (fun n => ZMod.castHom (dvd_refl 3) K (n : ZMod 3)) (1 : K) where
  zero := by rw [three_sound.zero, map_zero]
  add x y := by rw [three_sound.add, map_add]
  mul x y := by rw [three_sound.mul, map_mul]
  test x b h := by
    rw [three_sound.test x b h]
    cases b <;> simp
  nz := one_ne_zero

noncomputable def three15 : BilinearAlgorithm K 3 2 15 74 :=
  algorithm gf3_15 (three_cast_sound K) gf3_15_check

noncomputable def three16 : BilinearAlgorithm K 3 2 16 79 :=
  algorithm gf3_16 (three_cast_sound K) gf3_16_check

end MatMulRank.Pappus
