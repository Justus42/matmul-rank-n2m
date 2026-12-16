module
-- Außerhalb der Stufen, ungeprüft, kein Status.

public import YangBounds.ThreeThreeLinkC
public import YangBounds.PlusOneEnd

@[expose] public section

/-!
# ⟨3,3,m⟩ ≥ 6m + 2, stage 3: the bound for every decomposition and for the tensor rank

Exploration package `erkundung/format-npm/lean/paket-stapleton/`, outside the project stages,
not checked, no status. Task: `erkundung/format-npm/auftrag-opus-lean-333-etappe3.md`, goal 4.

## Route (pattern of `PlusOneEnd`)

`gen_no_short_decomp` (`ThreeThreeLinkC`) excludes, for `m ≥ 7` and over every field, every
decomposition of `⟨3, 3, m⟩` with nonzero left forms and length `6m + e`, `e ≤ 1`. For an
arbitrary decomposition of length `r ≤ 6m + 1`:

1. `YangN3Teil2.removeZeroAlpha` drops the summands with `α_t = 0`; the length does not grow.
2. `PlusOne.pad` pads with summands `(entryForm 0 0, 0, 0)` up to `6m`; their left forms are
   nonzero (`PlusOne.pad_alpha_ne_zero`).

No further normal form is used: `gen_no_short_decomp` passes to the generic normal form
`genAlg` itself, and `genSN1` needs only `α_t ≠ 0`. In particular nothing needs `3 ≤ d`.

## Main results

* `bound_algorithm_33`: every decomposition of `⟨3, 3, m⟩`, `m ≥ 7`, has length `≥ 6m + 2`.
* `three_three_rank_ge`: `6m + 2 ≤ YangBounds.tensorRank K 3 3 m` for `m ≥ 7`.
-/

namespace YangBounds
namespace ThreeThree

open YangN3Teil2 PlusOne

universe v

section End

variable {K : Type v} [Field K]

/-- **The bound for every decomposition**: for `m ≥ 7`, every decomposition of `⟨3, 3, m⟩`
over every field has length at least `6m + 2`. -/
theorem bound_algorithm_33 {m r : ℕ} (alg : BilinearAlgorithm K (2 + 1) (2 + 1) m r)
    (hm : 7 ≤ m) : (2 + 1 + (2 + 1)) * m + 2 ≤ r := by
  by_contra hlt
  have key : ∀ {r' : ℕ} (b : BilinearAlgorithm K (2 + 1) (2 + 1) m r'),
      (∀ t, b.alpha t ≠ 0) → r' ≤ r → False := by
    intro r' b hb hr'
    exact gen_no_short_decomp (pad b ((2 + 1 + (2 + 1)) * m - r')) (pad_alpha_ne_zero b hb _)
      (r' + ((2 + 1 + (2 + 1)) * m - r') - (2 + 1 + (2 + 1)) * m) (by omega) (by omega) hm
  exact key (removeZeroAlpha alg) (removeZeroAlpha_alpha_ne_zero alg)
    (removeZeroAlpha_length_le alg)

/-- **The bound for the tensor rank** (`YangBounds.tensorRank`): `6m + 2 ≤ R_K(⟨3, 3, m⟩)` for
`m ≥ 7`. -/
theorem three_three_rank_ge (K : Type v) [Field K] (m : ℕ) (hm : 7 ≤ m) :
    6 * m + 2 ≤ tensorRank K 3 3 m := by
  have h : (2 + 1 + (2 + 1)) * m + 2 ≤ tensorRank K (2 + 1) (2 + 1) m :=
    le_tensorRank_iff.mpr fun _ alg => bound_algorithm_33 alg hm
  have e : (2 + 1 + (2 + 1)) * m + 2 = 6 * m + 2 := by ring
  rw [e] at h
  exact h

end End

end ThreeThree
end YangBounds
