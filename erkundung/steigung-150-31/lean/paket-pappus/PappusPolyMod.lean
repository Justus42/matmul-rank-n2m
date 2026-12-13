module

public import YangBounds.PappusPolynomial
import Mathlib.Tactic.LinearCombination

@[expose] public section

namespace MatMulRank.Pappus

/-- `n` digits to the base `p`, least significant first. -/
def digitsMod (p : Nat) : Nat → Nat → List Nat
  | 0, _ => []
  | n + 1, x => if x = 0 then [] else x % p :: digitsMod p n (x / p)

/-- Polynomials over the prime field of characteristic `p`, read with `n`
coefficients per matrix entry. A diagonal output entry must cancel against
the coefficient list `e` of the negated scale factor. -/
def polyModOps (p n : Nat) (e : List Nat) : Arithmetic (List Nat) where
  base := p ^ n
  read := digitsMod p n
  add := plus
  mul := times
  test xs b := (plus xs (if b then e else [])).all fun c => c % p == 0

variable {K : Type*} [Field K]

theorem value_mod (p : Nat) [CharP K p] (a : K) (xs : List Nat)
    (h : (xs.all fun c => c % p == 0) = true) : value a xs = 0 := by
  induction xs with
  | nil => rfl
  | cons x xs ih =>
    simp only [List.all_cons, Bool.and_eq_true, beq_iff_eq] at h
    rw [value, CharP.cast_eq_mod K p x, h.1, ih h.2]
    simp

/-- Evaluate the checked polynomial identities at any element `a` of a field of
characteristic `p`. -/
theorem polyMod_sound (p n : Nat) [CharP K p] (a : K) (e : List Nat)
    (he : value a e ≠ 0) :
    Sound (polyModOps p n e) (value a) (-value a e) where
  zero := by
    show value a (digitsMod p n 0) = 0
    cases n <;> simp [digitsMod, value]
  add x y := value_plus a x y
  mul x y := value_times a x y
  test xs b h := by
    have z := value_mod p a _ h
    rw [value_plus] at z
    cases b
    · simpa [value] using z
    · simp only [ite_true] at z ⊢
      linear_combination z
  nz := neg_ne_zero.mpr he

end MatMulRank.Pappus
