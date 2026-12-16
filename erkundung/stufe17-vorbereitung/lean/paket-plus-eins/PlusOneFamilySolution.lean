module
-- Außerhalb der Stufen, ungeprüft, kein Status.

public import MatMulRank.Definitions
public import MatMulRank.Solution
public import YangBounds.Gleich444
public import YangBounds.RectEnd
public import YangBounds.N4Small
public import YangBounds.C425End
public import YangBounds.PlusOneEnd
public import YangBounds.ThreeThreeDichotomy
public import YangBounds.Upper4x2x5

@[expose] public section

/-!
# Solution: proofs of the statements of `PlusOneFamilyStatements.lean`

Package `paket-plus-eins` (`erkundung/stufe17-vorbereitung/lean/paket-plus-eins/`), outside the
project stages, not checked, no status.

Role in this package: the solution file. It proves the five end theorems `yang_plus_one_all`,
`stapleton_plus_one_all`, `plus_one_bundle`, `three_three_plus_one_ge_five` and
`rank_four_two_five_eq_32` from the modules listed below; every other module of the package is
imported for one of them. The statements are those of `PlusOneFamilyStatements.lean`;
`comparatorPlusOneFamily.json` names both modules and the five theorems.

The definitions `MatMulRank.BilinearAlgorithm` and `MatMulRank.tensorRank` come from
`MatMulRank/Definitions.lean`, whose block of shared definitions is character for character
the block of `PlusOneFamilyStatements.lean`. This file does not import
`PlusOneFamilyStatements.lean` (it declares the same theorem names).

Origin (files of earlier packages, not part of this package): this file joins the solution files
`paket-buendel/BundleSolution.lean` (with the step
`MatMulRank.rectangle_rank_ge` of `paket-rechteck/RectSolution.lean`, inlined),
`paket-stapleton/PlusOneSolution.lean`, `paket-stapleton/PlusOneBundle.lean`,
`paket-stapleton/ThreeThreeFiveSolution.lean` and `paket-425-obergrenze/Upper425Solution.lean`
(with the step `MatMulRank.rank_four_two_five_le_32`, inlined). The proofs are the proofs of
these files.

## The theorems used

All are stated over `YangBounds.tensorRank` (the `Nat.find` definition of
`YangBounds/Basic.lean`):

* `YangBounds.Rect.rectangle_rank_ge` (`RectEnd.lean`), `YangBounds.N4.n4_rank_ge_six`
  (`N4Small.lean`), `YangBounds.C425.n425_rank_ge_final` (`C425End.lean`) and
  `YangBounds.Gleich444.rank_four_two_four_eq_26` (`YangBounds/Gleich444.lean`, main tree);
* `YangBounds.PlusOne.stapleton_rank_ge` (`PlusOneEnd.lean`);
* `YangBounds.ThreeThree.three_three_rank_ge_five` (`ThreeThreeDichotomy.lean`);
* `YangBounds.Upper4x2x5.rank_four_two_five_le_32` (`Upper4x2x5.lean`).

The bridge is the existing theorem `MatMulRank.tensorRank_eq_yangBounds`
(`MatMulRank/Solution.lean`). No new bridge is built.

No `sorry`, no own axiom, no `native_decide`.
-/

namespace MatMulRank

universe u

/-- **Yang plus one for all `4 ≤ n ≤ m`**: `(n + 2) m + n − 2 ≤ R_K(⟨n, 2, m⟩)`.
Range: all natural numbers `n, m` with `4 ≤ n ≤ m`. Field: every field `K`. -/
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
  · rw [tensorRank_eq_yangBounds]
    exact YangBounds.Rect.rectangle_rank_ge K n m hn5 hm

/-- **Stapleton plus one**: `(n + p) m + n − 1 ≤ R_K(⟨n, p, m⟩)`.
Range: all natural numbers `n, p, m` with `4 ≤ n ≤ m` and `p ≥ 3`. Field: every field `K`. -/
theorem stapleton_plus_one_all (K : Type u) [Field K] (n p m : ℕ) (hn : 4 ≤ n) (hp : 3 ≤ p)
    (hm : n ≤ m) :
    (n + p) * m + n - 1 ≤ tensorRank K n p m := by
  rw [tensorRank_eq_yangBounds]
  exact YangBounds.PlusOne.stapleton_rank_ge K n p m hn hp hm

/-- **Bundle**: `(n + p) m + n − 2` for `p = 2` (Yang plus one) and one more for `p ≥ 3`
(Stapleton plus one).
Range: all natural numbers `n, p, m` with `4 ≤ n ≤ m` and `p ≥ 2`. Field: every field `K`. -/
theorem plus_one_bundle (K : Type u) [Field K] (n p m : ℕ) (hn : 4 ≤ n) (hp : 2 ≤ p)
    (hm : n ≤ m) :
    (n + p) * m + n - 2 + (if 3 ≤ p then 1 else 0) ≤ tensorRank K n p m := by
  split_ifs with h3
  · have := stapleton_plus_one_all K n p m hn h3 hm
    omega
  · obtain rfl : p = 2 := by omega
    simpa using yang_plus_one_all K n m hn hm

/-- **`⟨3, 3, m⟩` plus one from `m = 5`**: `6m + 2 ≤ R_K(⟨3, 3, m⟩)`.
Range: all natural numbers `m ≥ 5`. Field: every field `K`. -/
theorem three_three_plus_one_ge_five (K : Type u) [Field K] (m : ℕ) (hm : 5 ≤ m) :
    6 * m + 2 ≤ tensorRank K 3 3 m := by
  rw [tensorRank_eq_yangBounds]
  exact YangBounds.ThreeThree.three_three_rank_ge_five K m hm

/-- **`R_K(⟨4, 2, 5⟩) = 32`**.
Range: the single format `⟨4, 2, 5⟩`. Field: every field `K` with `(2 : K) ≠ 0`. -/
theorem rank_four_two_five_eq_32 (K : Type u) [Field K] (h2 : (2 : K) ≠ 0) :
    tensorRank K 4 2 5 = 32 := by
  rw [tensorRank_eq_yangBounds]
  exact le_antisymm (YangBounds.Upper4x2x5.rank_four_two_five_le_32 K h2)
    (YangBounds.C425.n425_rank_ge_final K)

end MatMulRank

/-! ## Axiom check (output appears in the build log) -/

#print axioms MatMulRank.yang_plus_one_all
#print axioms MatMulRank.stapleton_plus_one_all
#print axioms MatMulRank.plus_one_bundle
#print axioms MatMulRank.three_three_plus_one_ge_five
#print axioms MatMulRank.rank_four_two_five_eq_32
