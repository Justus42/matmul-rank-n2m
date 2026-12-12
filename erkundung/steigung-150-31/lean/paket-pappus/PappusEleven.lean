module

public import MatMulRank.YangPlusOneBundle
public import YangBounds.PappusData25
public import Mathlib.Algebra.Field.ZMod

@[expose] public section

namespace MatMulRank.Pappus

def gf11Ops : Arithmetic Nat where
  base := 11
  read := id
  add := Nat.add
  mul := Nat.mul
  test x b := x % 11 == b.toNat

local instance : Fact (Nat.Prime 11) := ⟨by decide⟩

theorem eleven_sound : Sound gf11Ops (fun n => (n : ZMod 11)) 1 where
  zero := Nat.cast_zero
  add := Nat.cast_add
  mul := Nat.cast_mul
  test x b h := by
    apply ZMod.val_injective 11
    rw [ZMod.val_natCast]
    cases b <;> exact beq_iff_eq.mp h
  nz := one_ne_zero

/-- Transport the checked coefficients along the prime-field homomorphism. -/
theorem eleven_cast_sound (K : Type*) [Field K] [CharP K 11] :
    Sound gf11Ops (fun n => ZMod.castHom (dvd_refl 11) K (n : ZMod 11)) (1 : K) where
  zero := by rw [eleven_sound.zero, map_zero]
  add x y := by rw [eleven_sound.add, map_add]
  mul x y := by rw [eleven_sound.mul, map_mul]
  test x b h := by
    rw [eleven_sound.test x b h]
    cases b <;> simp
  nz := one_ne_zero

set_option maxHeartbeats 64000000 in
theorem check25 : check gf11Ops 25 terms25 = true := by decide +kernel

theorem rank25_upper_char11 (K : Type*) [Field K] [CharP K 11] :
    tensorRank K 3 2 25 ≤ 123 := by
  let alg : BilinearAlgorithm K 3 2 25 123 :=
    algorithm terms25 (eleven_cast_sound K) check25
  rw [tensorRank_eq_yangBounds]
  exact YangBounds.tensorRank_le alg.toYangBounds

theorem rank25_bounds_char11 (K : Type*) [Field K] [CharP K 11] :
    122 ≤ tensorRank K 3 2 25 ∧ tensorRank K 3 2 25 ≤ 123 := by
  refine ⟨?_, rank25_upper_char11 K⟩
  have := yang_plus_one_from_twelve K 25 (by decide)
  omega

#print axioms rank25_upper_char11
#print axioms rank25_bounds_char11

end MatMulRank.Pappus
