import All
import Affine
import Shape
open H6Scalar
set_option maxHeartbeats 0
set_option maxRecDepth 100000
theorem cardinal : certificates.length = 362 := by decide
theorem shapes : negativeCards.all validShape = true := by decide
theorem pilot_affine (c : Card) (hc : c ∈ negativeCards) (is : List Nat)
    (hi : ∀ i ∈ is, i ≠ 0) (e : Nat) (he : e < 512) :
    feasible c (values c (evalAt is)) e = false :=
  sound_affine c (allChecked c hc) is hi e he
#print axioms cardinal
#print axioms shapes
#print axioms pilot_affine
