module

public import MatMulRank.YangPlusOneBundle
public import YangBounds.PappusData25Q
public import YangBounds.PappusData25Poly
public import YangBounds.PappusData25Three
public import YangBounds.PappusDyadic
public import YangBounds.PappusPolynomial
public import YangBounds.PappusThree
import Mathlib.Tactic.NormNum

@[expose] public section

namespace MatMulRank.Pappus

/-- Only the output matrix is scaled by six. -/
def qOps25 : Arithmetic Int :=
  { qOps with test := fun x b => x == (if b then 6 else 0) }

/-- The product of the factors clearing u and w is t²(t+1)² = t⁴ + t². -/
def denom25 : List Nat := [0, 0, 1, 0, 1]

set_option maxHeartbeats 64000000 in
theorem q25_check : check qOps25 25 q25 = true := by
  unfold check
  apply checkInputs <;> decide +kernel

set_option maxHeartbeats 128000000 in
theorem poly25_check : check (polyOps denom25) 25 poly25 = true := by
  unfold check
  apply checkInputs <;> decide +kernel

set_option maxHeartbeats 64000000 in
theorem gf3_25_check : check gf3Ops 25 gf3_25 = true := by
  unfold check
  apply checkInputs <;> decide +kernel

variable {K : Type*} [Field K]

theorem q25_sound (h2 : (2 : K) ≠ 0) (h3 : (3 : K) ≠ 0) :
    Sound qOps25 (Int.castRingHom K) (6 : K) where
  zero := map_zero (Int.castRingHom K)
  add := map_add (Int.castRingHom K)
  mul := map_mul (Int.castRingHom K)
  test x b hx := by
    have e : x = (if b then 6 else 0) := beq_iff_eq.mp hx
    rw [e]
    cases b <;> norm_num
  nz := by
    rw [show (6 : K) = 2 * 3 by norm_num]
    exact mul_ne_zero h2 h3

open Polynomial

theorem denom25_ne_zero [CharP K 2] (a : K) (h0 : a ≠ 0) (h1 : a ≠ 1) :
    specialize a (value X denom25) ≠ 0 := by
  have ht : a + 1 ≠ 0 := mt CharTwo.add_eq_zero.mp h1
  have he : specialize a (value X denom25) = a ^ 2 * (a + 1) ^ 2 := by
    simp only [denom25, value, Nat.cast_zero, Nat.cast_one, map_add, map_mul, map_zero,
      map_one, show specialize a X = a from eval₂_X _ _]
    rw [add_sq, (CharTwo.two_eq_zero : (2 : K) = 0)]
    ring
  rw [he]
  exact mul_ne_zero (pow_ne_zero _ h0) (pow_ne_zero _ ht)

private theorem upper25 (alg : BilinearAlgorithm K 3 2 25 123) :
    tensorRank K 3 2 25 ≤ 123 := by
  rw [tensorRank_eq_yangBounds]
  exact YangBounds.tensorRank_le alg.toYangBounds

theorem rank25_upper_of_third (K : Type*) [Field K] (h : ∃ a : K, a ≠ 0 ∧ a ≠ 1) :
    tensorRank K 3 2 25 ≤ 123 := by
  by_cases h2 : (2 : K) = 0
  · have : CharP K 2 := (CharP.charP_iff_prime_eq_zero Nat.prime_two).2 (by simpa using h2)
    obtain ⟨a, h0, h1⟩ := h
    exact upper25 (algorithm poly25 (poly_sound a denom25 (denom25_ne_zero a h0 h1)) poly25_check)
  by_cases h3 : (3 : K) = 0
  · have : CharP K 3 := (CharP.charP_iff_prime_eq_zero Nat.prime_three).2 (by simpa using h3)
    exact upper25 (algorithm gf3_25 (three_cast_sound K) gf3_25_check)
  exact upper25 (algorithm q25 (q25_sound h2 h3) q25_check)

theorem rank25_bounds_of_third (K : Type*) [Field K] (h : ∃ a : K, a ≠ 0 ∧ a ≠ 1) :
    122 ≤ tensorRank K 3 2 25 ∧ tensorRank K 3 2 25 ≤ 123 := by
  refine ⟨?_, rank25_upper_of_third K h⟩
  have := yang_plus_one_from_twelve K 25 (by decide)
  omega

#print axioms rank25_upper_of_third
#print axioms rank25_bounds_of_third

end MatMulRank.Pappus
