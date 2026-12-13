module

public import MatMulRank.Definitions
public import Mathlib.Algebra.BigOperators.Fin
public import Mathlib.Data.Matrix.Basic
public import Mathlib.Tactic.Ring

@[expose] public section

namespace MatMulRank.Pappus

/-- Row-major digits, least significant first. -/
abbrev Term := Nat × Nat × Nat

def digit (b x i : Nat) := x / b ^ i % b

structure Arithmetic (R : Type) where
  base : Nat
  read : Nat → R
  add : R → R → R
  mul : R → R → R
  test : R → Bool → Bool

variable {R : Type} (a : Arithmetic R)

/-- Drop summands with a zero input digit before traversing the output matrix. -/
def active (b x y : Nat) (ts : List Term) :=
  ts.filter fun t => !(digit b t.1 x == 0 || digit b t.2.1 y == 0)

def dot (x y z : Nat) (ts : List Term) :=
  ts.foldr (fun t s => a.add (a.mul (a.mul (a.read (digit a.base t.1 x))
    (a.read (digit a.base t.2.1 y))) (a.read (digit a.base t.2.2 z))) s) (a.read 0)

def check (m : Nat) (ts : List Term) : Bool :=
  (List.range 3).all fun i => (List.range 2).all fun j =>
  (List.range 2).all fun k => (List.range m).all fun l =>
  let x := i * 2 + j
  let y := k * m + l
  let us := active a.base x y ts
  (List.range 3).all fun p => (List.range m).all fun q =>
    a.test (dot a x y (p * m + q) us) (i == p && j == k && l == q)

def gf3Ops : Arithmetic Nat where
  base := 3
  read := id
  add := Nat.add
  mul := Nat.mul
  test x b := x % 3 == b.toNat

variable {K : Type*} [Field K]

/-- The arithmetic need only be sound after evaluation in the target field. -/
structure Sound (f : R → K) (d : K) : Prop where
  zero : f (a.read 0) = 0
  add : ∀ x y, f (a.add x y) = f x + f y
  mul : ∀ x y, f (a.mul x y) = f x * f y
  test : ∀ x b, a.test x b = true → f x = if b then d else 0
  nz : d ≠ 0

variable {a} {f : R → K} {d : K}

def entry (a : Arithmetic R) (f : R → K) (x i : Nat) :=
  f (a.read (digit a.base x i))

theorem dot_sum (h : Sound a f d) (x y z : Nat) (ts : List Term) :
    f (dot a x y z (active a.base x y ts)) =
      (ts.map fun t => entry a f t.1 x * entry a f t.2.1 y * entry a f t.2.2 z).sum := by
  induction ts with
  | nil => exact h.zero.trans (by simp)
  | cons t ts ih =>
    simp only [active, dot] at *
    simp only [List.filter_cons, List.map_cons, List.sum_cons]
    split
    · simp only [List.foldr_cons, h.add, h.mul, ih, entry]
    · rename_i he
      simp at he
      by_cases hx : digit a.base t.1 x = 0
      · rw [ih]; simp [entry, hx, h.zero]
      · rw [ih]; simp [entry, he hx, h.zero]

theorem coefficient {m : Nat} {ts : List Term} (h : Sound a f d)
    (hc : check a m ts = true) (i p : Fin 3) (j k : Fin 2) (l q : Fin m) :
    (∑ t : Fin ts.length, entry a f (ts.get t).1 (i.val * 2 + j.val) *
      entry a f (ts.get t).2.1 (k.val * m + l.val) *
      entry a f (ts.get t).2.2 (p.val * m + q.val)) =
    if i = p ∧ j = k ∧ l = q then d else 0 := by
  simp only [check, List.all_eq_true, List.mem_range] at hc
  have e := h.test _ _ (hc _ i.isLt _ j.isLt _ k.isLt _ l.isLt _ p.isLt _ q.isLt)
  rw [dot_sum h, ← List.ofFn_get ts, List.map_ofFn, List.sum_ofFn] at e
  simpa [Function.comp_def, Fin.ext_iff, and_assoc] using e

noncomputable def form {n m : Nat} (a : Arithmetic R) (f : R → K) (x : Nat) :
    Matrix (Fin n) (Fin m) K →ₗ[K] K where
  toFun A := ∑ i, ∑ j, A i j * entry a f x (i.val * m + j.val)
  map_add' A B := by simp [add_mul, Finset.sum_add_distrib]
  map_smul' c A := by simp [Finset.mul_sum, mul_assoc]

/-- Expand both linear forms and use the checked coefficients. The common
scale factor is removed from the output matrices. -/
noncomputable def algorithm {m : Nat} (ts : List Term) (h : Sound a f d)
    (hc : check a m ts = true) : BilinearAlgorithm K 3 2 m ts.length where
  alpha t := form a f (ts.get t).1
  beta t := form a f (ts.get t).2.1
  coeff t := Matrix.of fun p q => entry a f (ts.get t).2.2 (p.val * m + q.val) / d
  correct A B := by
    ext p q
    simp only [Matrix.sum_apply, Matrix.smul_apply, smul_eq_mul, Matrix.of_apply,
      form, LinearMap.coe_mk, AddHom.coe_mk, Finset.sum_mul, Finset.mul_sum]
    rw [Finset.sum_comm]
    conv_rhs =>
      arg 2; ext i
      rw [Finset.sum_comm]
      arg 2; ext j
      rw [Finset.sum_comm]
      arg 2; ext k
      rw [Finset.sum_comm]
    have aux (i : Fin 3) (j k : Fin 2) (l : Fin m) :=
      coefficient h hc i p j k l q
    simp_rw [show ∀ x y u v w : K, x * u * (y * v) * (w / d) =
      x * y / d * (u * v * w) from fun _ _ _ _ _ => by ring,
      ← Finset.mul_sum, aux]
    simp [ite_and, Matrix.mul_apply, h.nz]

end MatMulRank.Pappus
