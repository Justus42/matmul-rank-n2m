module

public import YangBounds.PappusCheck
public import Mathlib.Algebra.CharP.Two
public import Mathlib.Algebra.Field.ZMod
public import Mathlib.Algebra.Polynomial.Coeff
public import Mathlib.Algebra.Polynomial.Eval.Defs

@[expose] public section

namespace MatMulRank.Pappus

/- Coefficient lists in ascending order. Only input polynomials are limited
to eight bits. Products and sums retain every coefficient until the test. -/

def unpack : Nat → Nat → List Nat
  | 0, _ => []
  | n + 1, x => if x = 0 then [] else x % 2 :: unpack n (x / 2)

def plus : List Nat → List Nat → List Nat
  | [], ys => ys
  | x :: xs, [] => x :: xs
  | x :: xs, y :: ys => (x + y) :: plus xs ys

def times : List Nat → List Nat → List Nat
  | [], _ => []
  | _ :: _, [] => []
  | x :: xs, y :: ys =>
    plus ((y :: ys).map (x * ·)) (0 :: times xs (y :: ys))

def denom : List Nat := [0, 0, 0, 1, 0, 1]

def polyOps (d : List Nat) : Arithmetic (List Nat) where
  base := 256
  read := unpack 8
  add := plus
  mul := times
  test xs b := (plus xs (if b then d else [])).all fun n => n % 2 == 0

variable {R : Type*} [CommRing R] (a : R)

def value : List Nat → R
  | [] => 0
  | x :: xs => x + a * value xs

theorem value_plus (xs ys : List Nat) :
    value a (plus xs ys) = value a xs + value a ys := by
  induction xs generalizing ys with
  | nil => simp [plus, value]
  | cons x xs ih =>
    cases ys with
    | nil => simp [plus, value]
    | cons y ys => simp only [plus, value, ih, Nat.cast_add]; ring

theorem value_scale (x : Nat) (ys : List Nat) :
    value a (ys.map (x * ·)) = x * value a ys := by
  induction ys with
  | nil => simp [value]
  | cons y ys ih => simp only [List.map_cons, value, Nat.cast_mul, ih]; ring

theorem value_times (xs ys : List Nat) :
    value a (times xs ys) = value a xs * value a ys := by
  induction xs with
  | nil => simp [times, value]
  | cons x xs ih =>
    cases ys with
    | nil => simp [times, value]
    | cons y ys =>
      simp only [times, value_plus, value_scale, value, ih, Nat.cast_zero]
      ring

variable [CharP R 2]

theorem value_even (xs : List Nat) (h : (xs.all fun n => n % 2 == 0) = true) :
    value a xs = 0 := by
  induction xs with
  | nil => rfl
  | cons x xs ih =>
    simp only [List.all_cons, Bool.and_eq_true, beq_iff_eq] at h
    rw [value, CharP.cast_eq_mod R 2 x, h.1, ih h.2]
    simp

/-- Valid in particular at X in the polynomial ring over the prime field. -/
theorem value_test (d xs : List Nat) (b : Bool) (h : (polyOps d).test xs b = true) :
    value a xs = if b then value a d else 0 := by
  have e := value_even a (plus xs (if b then d else [])) h
  rw [value_plus] at e
  cases b
  · simpa [value] using e
  · exact CharTwo.add_eq_zero.mp e

theorem value_denom : value a denom = a ^ 3 * (a + 1) ^ 2 := by
  simp only [denom, value, Nat.cast_zero, Nat.cast_one]
  rw [show (a + 1) ^ 2 = a ^ 2 + 1 by
    rw [add_sq, (CharTwo.two_eq_zero : (2 : R) = 0)]; ring]
  ring

open Polynomial

noncomputable def specialize {K : Type*} [Field K] [CharP K 2] (t : K) :
    Polynomial (ZMod 2) →+* K :=
  eval₂RingHom (ZMod.castHom (dvd_refl 2) K) t

/-- Apply the evaluation homomorphism to the checked polynomial identity. -/
theorem poly_sound {K : Type*} [Field K] [CharP K 2] (t : K) (d : List Nat)
    (hd : specialize t (value X d) ≠ 0) :
    Sound (polyOps d) (fun xs => specialize t (value X xs)) (specialize t (value X d)) where
  zero := map_zero (specialize t)
  add x y := by rw [show (polyOps d).add = plus from rfl, value_plus, map_add]
  mul x y := by rw [show (polyOps d).mul = times from rfl, value_times, map_mul]
  test x b h := by
    rw [value_test (X : Polynomial (ZMod 2)) d x b h]
    cases b <;> simp
  nz := hd

theorem denom_ne_zero {K : Type*} [Field K] [CharP K 2] (t : K)
    (h0 : t ≠ 0) (h1 : t ≠ 1) : specialize t (value X denom) ≠ 0 := by
  have ht : t + 1 ≠ 0 := mt CharTwo.add_eq_zero.mp h1
  rw [value_denom, map_mul, map_pow, map_pow, map_add, map_one,
    show specialize t X = t from eval₂_X _ _]
  exact mul_ne_zero (pow_ne_zero _ h0) (pow_ne_zero _ ht)

/-- Split the kernel computation by the six entries of the left input. -/
theorem checkInputs {f : Nat → Nat → Bool}
    (h00 : f 0 0 = true) (h01 : f 0 1 = true)
    (h10 : f 1 0 = true) (h11 : f 1 1 = true)
    (h20 : f 2 0 = true) (h21 : f 2 1 = true) :
    ((List.range 3).all fun i => (List.range 2).all (f i)) = true := by
  change ([0, 1, 2].all fun i => [0, 1].all (f i)) = true
  simp [h00, h01, h10, h11, h20, h21]

end MatMulRank.Pappus
