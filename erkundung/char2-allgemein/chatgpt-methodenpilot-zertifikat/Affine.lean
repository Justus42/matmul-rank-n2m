import Check
namespace H6Scalar
-- A finite parameter assignment is the set/list of coordinates set to one.
-- Coordinate 0 is the affine constant; all entries in the list are positive.
def evalExtra : List Nat → Nat → Bool
  | [], _ => false
  | i::is, w => w.testBit i ^^ evalExtra is w

def evalAt (is : List Nat) (w : Nat) : Bool := w.testBit 0 ^^ evalExtra is w

theorem evalExtra_xor (is : List Nat) (x y : Nat) :
    evalExtra is (x ^^^ y) = (evalExtra is x ^^ evalExtra is y) := by
  induction is with
  | nil => rfl
  | cons i is ih =>
    simp only [evalExtra, Nat.testBit_xor, ih]
    cases x.testBit i <;> cases y.testBit i <;> cases evalExtra is x <;> cases evalExtra is y <;> rfl

theorem evalExtra_zero (is : List Nat) : evalExtra is 0 = false := by
  induction is with
  | nil => rfl
  | cons i is ih => simp [evalExtra,ih]

theorem evalExtra_one (is : List Nat) (h : ∀ i ∈ is, i ≠ 0) : evalExtra is 1 = false := by
  induction is with
  | nil => rfl
  | cons i is ih =>
    have hi : (1 : Nat).testBit i = false := by
      cases hb : (1 : Nat).testBit i
      · rfl
      · exact False.elim (h i (by simp) (Nat.testBit_one_eq_true_iff_self_eq_zero.mp hb))
    simp [evalExtra,hi,ih (fun j hj => h j (by simp [hj]))]

theorem evalAt_isEvaluation (is : List Nat) (h : ∀ i ∈ is, i ≠ 0) :
    IsEvaluation (evalAt is) := by
  refine ⟨?_,?_,?_⟩
  · simp [evalAt,evalExtra_zero]
  · simp [evalAt,evalExtra_one is h]
  · intro x y
    simp only [evalAt,Nat.testBit_xor,evalExtra_xor]
    cases x.testBit 0 <;> cases y.testBit 0 <;> cases evalExtra is x <;> cases evalExtra is y <;> rfl

theorem sound_affine (c : Card) (hc : check c = true)
    (is : List Nat) (hi : ∀ i ∈ is, i ≠ 0) (e : Nat) (he : e < 512) :
    feasible c (values c (evalAt is)) e = false :=
  sound c hc (evalAt is) (evalAt_isEvaluation is hi) e he

#print axioms sound_affine
end H6Scalar
