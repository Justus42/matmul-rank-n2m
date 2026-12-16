module

public import YangBounds.SquareGeneric
public import YangBounds.Statements

@[expose] public section

/-!
# Square formats `⟨n,2,n⟩`: the end step

Package `paket-plus-eins` (`erkundung/stufe17-vorbereitung/lean/paket-plus-eins/`), outside the
project stages, not checked, no status.

Role in this package: the square bound `Square.square_bound_algorithm`, which `RectEnd.lean` uses
for `m = n`. Needed for the end theorems `yang_plus_one_all`, `plus_one_bundle`
(`PlusOneFamilySolution.lean`).

Origin: `erkundung/n2n/lean/paket-quadrat/SquareEnd.lean` (stage 4 there). Declarations that no end
theorem needs were removed in the clean-up round; sources, plans, tasks and stage names below refer
to that origin.

Sources: the proof proposal `erkundung/n2n/chatgpt-allgemeiner-gemeinsamer-kern.md` (end of
the proof) and the building plan `erkundung/n2n/claude/lean-bauplan.md`, §3.5.

## The argument

Let `alg` be a decomposition of `⟨n,2,n⟩`, `n = d + 1`, `d ≥ 4`, over a field `K`, of length
`r` with `r + 3 ≤ n² + 3n`.

1. Drop every term with `α_t = 0` (`YangN3Teil2.removeZeroAlpha`); the length does not grow.
2. Pass to the generic point `genAlgSq` over `GField K d` (`SquareGeneric.lean`). It satisfies
   (N1) (`genSN1Sq`, since no `α_t` is zero) and (N2) (`genSN2Sq`).
3. `isSymmSq_of_length` (`SquareSymm.lean`, from the equality argument of
   `SquareEquality.lean` and Lemma V) makes it symmetric.
4. `not_isSymmSq_genAlgSq` (`SquareGeneric.lean`, via `satzC_kern_sq` of `SquareKern.lean`)
   says it is not symmetric, because `2r < n(3n+1)` follows from `r + 3 ≤ n² + 3n`.

Hence every decomposition has length `r ≥ n² + 3n − 2`.

## Main results

* `square_bound_algorithm`: every decomposition of `⟨d+1,2,d+1⟩`, `d ≥ 4`, has length at
  least `(d+1)² + 3(d+1) − 2`.
  `RectEnd.lean` uses it for `m = n`. The rank forms of the origin (`square_rank_ge` and its
  variants) were removed in the clean-up round.

No `sorry`, no own axiom, no `native_decide`.
-/

namespace YangBounds
namespace Square

open YangN3Teil2 (removeZeroAlpha removeZeroAlpha_alpha_ne_zero removeZeroAlpha_length_le)

universe u

/-- A decomposition without zero forms `α_t` has length at least `n² + 3n − 2`
(steps 2 to 4 above). -/
theorem square_bound_of_alpha_ne_zero {K : Type u} [Field K] {d r : ℕ}
    (alg : BilinearAlgorithm K (d + 1) 2 (d + 1) r) (hα : ∀ t, alg.alpha t ≠ 0)
    (hd : 4 ≤ d) : (d + 1) * (d + 1) + 3 * (d + 1) - 2 ≤ r := by
  by_contra hlt
  have hr : r + 3 ≤ (d + 1) * (d + 1) + 3 * (d + 1) := by omega
  have hS := isSymmSq_of_length (genAlgSq alg) (genSN1Sq alg hα) (genSN2Sq alg) hd hr
  refine not_isSymmSq_genAlgSq ?_ alg hS
  nlinarith

/-- **Lower bound for every decomposition.** Every decomposition of `⟨d+1,2,d+1⟩`, `d ≥ 4`,
over a field `K` has length at least `(d+1)² + 3(d+1) − 2`. -/
theorem square_bound_algorithm {K : Type u} [Field K] {d r : ℕ}
    (alg : BilinearAlgorithm K (d + 1) 2 (d + 1) r) (hd : 4 ≤ d) :
    (d + 1) * (d + 1) + 3 * (d + 1) - 2 ≤ r := by
  classical
  exact (square_bound_of_alpha_ne_zero (removeZeroAlpha alg)
    (removeZeroAlpha_alpha_ne_zero alg) hd).trans (removeZeroAlpha_length_le alg)

end Square
end YangBounds

#print axioms YangBounds.Square.square_bound_algorithm
