module

public import YangBounds.BundleSolution
public import YangBounds.Transponiert444

@[expose] public section

namespace MatMulRank

universe u

/-- Transposition preserves the set of attainable lengths for inner dimension two.
The change of basis inside `transp` needs no normal form hypotheses. -/
theorem tensorRank_swap_two (K : Type u) [Field K] (n m : ℕ) :
    tensorRank K n 2 m = tensorRank K m 2 n := by
  rw [tensorRank_eq_yangBounds, tensorRank_eq_yangBounds]
  apply Nat.le_antisymm
  · apply YangBounds.le_tensorRank_iff.mpr
    intro r alg
    exact YangBounds.tensorRank_le (YangBounds.Transponiert444.transp alg)
  · apply YangBounds.le_tensorRank_iff.mpr
    intro r alg
    exact YangBounds.tensorRank_le (YangBounds.Transponiert444.transp alg)

/-- Yang plus one with unordered outer dimensions and no truncated subtraction. -/
theorem yang_plus_one_symmetric (K : Type u) [Field K] (n m : ℕ) (hn : 4 ≤ n) (hm : 4 ≤ m) :
    n * m + n + m + max n m ≤ tensorRank K n 2 m + 2 := by
  rcases Nat.le_total n m with h | h
  · have hb := yang_plus_one_all K n m hn h
    rw [Nat.add_mul] at hb
    omega
  · have hb := yang_plus_one_all K m n hm h
    rw [Nat.add_mul, Nat.mul_comm m n] at hb
    rw [tensorRank_swap_two K n m]
    omega

end MatMulRank

#print axioms MatMulRank.tensorRank_swap_two
#print axioms MatMulRank.yang_plus_one_symmetric
