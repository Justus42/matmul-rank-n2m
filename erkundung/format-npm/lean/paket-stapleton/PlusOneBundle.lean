module
-- Außerhalb der Stufen, ungeprüft, kein Status.

public import YangBounds.BundleSolution
public import YangBounds.PlusOneConsequences

@[expose] public section

/-!
# The bundle of Yang plus one and Stapleton plus one

Exploration package `erkundung/format-npm/lean/paket-stapleton/` (outside the project stages,
not checked, no status). Source: `plus_one_bundle` in the draft of §7 of
`erkundung/format-npm/opus-buendelung-stapleton-yang.md`, with the same statement and proof.
It uses `MatMulRank.yang_plus_one_all` (`paket-buendel/BundleSolution.lean`, unchanged by
import) and `MatMulRank.stapleton_plus_one_all` (`PlusOneSolution.lean`).
-/

namespace MatMulRank

universe u

/-- **Bundle**: one statement for inner dimension `p ≥ 2` and `4 ≤ n ≤ m`:
`(n + p) m + n − 2` for `p = 2` (Yang plus one) and one more for `p ≥ 3`
(Stapleton plus one). -/
theorem plus_one_bundle (K : Type u) [Field K] (n p m : ℕ) (hn : 4 ≤ n) (hp : 2 ≤ p)
    (hm : n ≤ m) :
    (n + p) * m + n - 2 + (if 3 ≤ p then 1 else 0) ≤ tensorRank K n p m := by
  split_ifs with h3
  · have := stapleton_plus_one_all K n p m hn h3 hm
    omega
  · obtain rfl : p = 2 := by omega
    simpa using yang_plus_one_all K n m hn hm

end MatMulRank

#print axioms MatMulRank.plus_one_bundle
