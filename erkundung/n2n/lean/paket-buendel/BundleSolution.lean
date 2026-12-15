module
-- Außerhalb der Stufen, ungeprüft, kein Status.

public import MatMulRank.Definitions
public import MatMulRank.Solution
public import YangBounds.RectSolution
public import YangBounds.N4Small
public import YangBounds.C425End

@[expose] public section

/-!
# Solution: proof of the statement of `BundleStatements.lean`

Exploration package `erkundung/n2n/lean/paket-buendel/` (outside the project stages, not
checked, no status).

The definitions `MatMulRank.BilinearAlgorithm` and `MatMulRank.tensorRank` come from
`MatMulRank/Definitions.lean`, whose block of shared definitions is character for character
the block of `BundleStatements.lean`. This file does not import `BundleStatements.lean` (it
declares the same theorem name).

## Definitions of the four theorems used

* `MatMulRank.rectangle_rank_ge` (`paket-rechteck/RectSolution.lean`) is stated over
  `MatMulRank.tensorRank` (the `sInf` definition of `MatMulRank/Definitions.lean`).
* `YangBounds.N4.n4_rank_ge_six` (`paket-n4/N4Small.lean`),
  `YangBounds.C425.n425_rank_ge_final` (`paket-425/C425End.lean`) and
  `YangBounds.Gleich444.rank_four_two_four_eq_26` (`YangBounds/Gleich444.lean`) are stated over
  `YangBounds.tensorRank` (the `Nat.find` definition of `YangBounds/Basic.lean`).

The bridge is the existing theorem `MatMulRank.tensorRank_eq_yangBounds`
(`MatMulRank/Solution.lean`), the same bridge that `RectSolution.lean` uses. No new bridge is
built.

## The proof

Case split on `n` and `m`:

* `n ≥ 5`: `MatMulRank.rectangle_rank_ge`.
* `n = 4`, after rewriting along the bridge:
  * `m ≥ 6`: `YangBounds.N4.n4_rank_ge_six` gives `6m + 2`, and `(4 + 2) m + 4 − 2 = 6m + 2`;
  * `m = 5`: `YangBounds.C425.n425_rank_ge_final` gives `32 = (4 + 2) · 5 + 4 − 2`;
  * `m = 4`: `YangBounds.Gleich444.rank_four_two_four_eq_26` gives `26 = (4 + 2) · 4 + 4 − 2`.

No `sorry`.
-/

namespace MatMulRank

universe u

/-- **Yang plus one for all `4 ≤ n ≤ m`**: `(n + 2) m + n − 2 ≤ R_K(⟨n, 2, m⟩)` over every field
`K`, for all natural numbers `n, m` with `4 ≤ n ≤ m` (statement of `BundleStatements.lean`). -/
theorem yang_plus_one_all (K : Type u) [Field K] (n m : ℕ) (hn : 4 ≤ n) (hm : n ≤ m) :
    (n + 2) * m + n - 2 ≤ tensorRank K n 2 m := by
  rcases Nat.lt_or_ge n 5 with hn5 | hn5
  · obtain rfl : n = 4 := by omega
    rw [tensorRank_eq_yangBounds]
    rcases Nat.lt_or_ge m 6 with hm6 | hm6
    · rcases Nat.lt_or_ge m 5 with hm5 | hm5
      · obtain rfl : m = 4 := by omega
        have h := (YangBounds.Gleich444.rank_four_two_four_eq_26 K).ge
        omega
      · obtain rfl : m = 5 := by omega
        have h := YangBounds.C425.n425_rank_ge_final K
        omega
    · have h := YangBounds.N4.n4_rank_ge_six K m hm6
      omega
  · exact rectangle_rank_ge K n m hn5 hm

end MatMulRank

#print axioms MatMulRank.yang_plus_one_all
