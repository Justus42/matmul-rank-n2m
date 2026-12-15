module
-- Außerhalb der Stufen, ungeprüft, kein Status.

public import MatMulRank.Definitions
public import MatMulRank.Solution
public import YangBounds.Upper4x2x5
public import YangBounds.C425End

@[expose] public section

/-!
# `R(⟨4, 2, 5⟩) ≤ 32` and `R(⟨4, 2, 5⟩) = 32` over every field with `2 ≠ 0`

Exploration package `erkundung/n2n/lean/paket-425-obergrenze/` (outside the project stages, not
checked, no status). Task: `erkundung/n2n/auftrag-opus-lean-425-obergrenze.md`.

The statements are over `MatMulRank.tensorRank` (the `sInf` definition of
`MatMulRank/Definitions.lean`), the definition that `paket-buendel/BundleStatements.lean` also
uses. The two theorems used are stated over `YangBounds.tensorRank` (the `Nat.find` definition
of `YangBounds/Basic.lean`):

* `YangBounds.Upper4x2x5.rank_four_two_five_le_32` (`Upper4x2x5.lean`, this package): the
  AlphaEvolve algorithm with 32 products, for `(2 : K) ≠ 0`;
* `YangBounds.C425.n425_rank_ge_final` (`paket-425/C425End.lean`): `32 ≤ R_K(⟨4, 2, 5⟩)` over
  every field.

The bridge is the existing theorem `MatMulRank.tensorRank_eq_yangBounds`
(`MatMulRank/Solution.lean`). No new bridge is built.

No `sorry`, no own axiom, no `native_decide`.
-/

namespace MatMulRank

universe u

/-- **Upper bound for `⟨4, 2, 5⟩`**: `R_K(⟨4, 2, 5⟩) ≤ 32` over every field `K` with
`(2 : K) ≠ 0`. -/
theorem rank_four_two_five_le_32 (K : Type u) [Field K] (h2 : (2 : K) ≠ 0) :
    tensorRank K 4 2 5 ≤ 32 := by
  rw [tensorRank_eq_yangBounds]
  exact YangBounds.Upper4x2x5.rank_four_two_five_le_32 K h2

/-- **`R_K(⟨4, 2, 5⟩) = 32`** over every field `K` with `(2 : K) ≠ 0`: the upper bound above
together with the lower bound `YangBounds.C425.n425_rank_ge_final`. -/
theorem rank_four_two_five_eq_32 (K : Type u) [Field K] (h2 : (2 : K) ≠ 0) :
    tensorRank K 4 2 5 = 32 := by
  refine le_antisymm (rank_four_two_five_le_32 K h2) ?_
  rw [tensorRank_eq_yangBounds]
  exact YangBounds.C425.n425_rank_ge_final K

end MatMulRank

#print axioms MatMulRank.rank_four_two_five_le_32
#print axioms MatMulRank.rank_four_two_five_eq_32
