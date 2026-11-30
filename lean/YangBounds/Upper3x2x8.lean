module

public import YangBounds.Basic

@[expose] public section

/-!
# L-32: upper bound `R(⟨3, 2, 8⟩) ≤ 40` over every field

Task S12-10 (stage 12, round 3): skeleton, statement L-32 of `lean/prosa/s12_328_bauplan.md`
(Section 7.2 (7b); Section 11.2). Carries a `sorry`.

The proof is to follow `YangBounds/Upper3x2x7.lean`: the integer algorithm
`verfahren/3x2x8-r40-hk71.json` (40 products, coefficients `-1, 0, 1`, confirmed by both checking
programs under `pruefer/`, report `lean/prosa/s12_03_verfahren.md`), coefficient tables generated
mechanically from that file (SHA-256 of the file in the header), the tensor identity over `ℤ`
by `decide +kernel` (`3·2·2·8·3·8 = 2304` index tuples), then the cast `ℤ → K` into an
arbitrary field. The statement uses `YangBounds.tensorRank` (`YangBounds/Basic.lean`), like
`YangBounds.Upper3x2x7.rank_three_two_seven_le_35`.
-/

namespace YangBounds

namespace Upper3x2x8

universe u

/-- **L-32** ((7b)). For every field `K`, `R_K(⟨3, 2, 8⟩) ≤ 40`. -/
theorem rank_three_two_eight_le_40 (K : Type u) [Field K] : tensorRank K 3 2 8 ≤ 40 := by
  sorry

end Upper3x2x8

end YangBounds
