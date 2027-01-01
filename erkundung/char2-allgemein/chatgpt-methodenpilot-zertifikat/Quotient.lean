import Check
namespace H6Scalar
-- In three bits the representative mod <p> is a linear quotient coordinate.
theorem modPoint_equal : ∀ p v w : Fin 8, p.val ≠ 0 →
    (modPoint v.val p.val = modPoint w.val p.val ↔
      v.val = w.val ∨ v.val ^^^ w.val = p.val) := by decide

theorem modPoint_add : ∀ p v w : Fin 8, p.val ≠ 0 →
    modPoint (v.val ^^^ w.val) p.val = modPoint v.val p.val ^^^ modPoint w.val p.val := by decide

theorem masks_decode : ∀ a b c : Fin 8,
    let e := a.val + 8*b.val + 64*c.val
    e < 512 ∧ emask e 0 = a.val ∧ emask e 1 = b.val ∧ emask e 2 = c.val := by decide

#print axioms modPoint_equal
#print axioms modPoint_add
#print axioms masks_decode
end H6Scalar
