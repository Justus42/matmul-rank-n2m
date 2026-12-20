module
-- Außerhalb der Stufen, ungeprüft, kein Status.

public import YangBounds.RectGeneric
public import YangBounds.SquareEnd

@[expose] public section

/-!
# Rectangular formats `⟨n,2,m⟩`, `m ≥ n ≥ 5`: the end step

Package `paket-plus-eins` (`erkundung/stufe17-vorbereitung/lean/paket-plus-eins/`), outside the
project stages, not checked, no status.

Role in this package: the rectangular bound `Rect.rectangle_rank_ge` for `5 ≤ n ≤ m`, the case `n ≥
5` of `yang_plus_one_all` in `PlusOneFamilySolution.lean`. Needed for the end theorems
`yang_plus_one_all`, `plus_one_bundle` (`PlusOneFamilySolution.lean`).

Origin: `erkundung/n2n/lean/paket-rechteck/RectEnd.lean` (stage 1 there). Declarations that no end
theorem needs were removed in the clean-up round; sources, plans, tasks and stage names below refer
to that origin.

Sources: the proof proposal `erkundung/n2n/chatgpt-rechteck-dreierkette.md`, §5, and for
`m = n` the square package `paket-quadrat/SquareEnd.lean`.

## The argument for `m ≥ n + 1`

Let `alg` be a decomposition of `⟨n,2,m⟩`, `n = d + 1`, `d ≥ 4`, `m ≥ n + 1`, over a field `K`,
of length `r` with `r ≤ (n+2)m + n − 3`.

1. Drop every term with `α_t = 0` (`YangN3Teil2.removeZeroAlpha`); the length does not grow.
2. Pass to the generic point `genAlgR` over `GField K d` (`RectGeneric.lean`). It satisfies
   (N1) (`genSN1R`) and (N2) (`genSN2R`).
3. `hasChain_of_length` (`RectFamily.lean`: equality step, family `E_y`, truncation, chain lemma)
   gives a chain.
4. `not_hasChain_genAlgR` (`RectGeneric.lean`, via `satzR_kern` of `RectKern.lean`) says there
   is none.

For `m = n` the square theorem `Square.square_bound_algorithm` is used unchanged (prose §5: “Für
`m = n` ist `s = 1` … dort gilt der frühere Quadriken-Dimensionsschluss”).

## Main results

* `rect_bound_algorithm`: every decomposition of `⟨d+1,2,m⟩`, `d ≥ 4`, `m ≥ d + 1`, has length
  at least `(d+3) m + (d+1) − 2`.
* `rectangle_bound_algorithm`, `rectangle_rank_ge`: the same with `5 ≤ n ≤ m`:
  `(n + 2) m + n − 2 ≤ R_K(⟨n,2,m⟩)` (`YangBounds.tensorRank`, as in `yang_theorem_two`).
  This is one more than `yang_theorem_two` for `m ≥ n ≥ 5`; `PlusOneFamilySolution.lean` uses
  `rectangle_rank_ge` for `yang_plus_one_all`.

No `sorry`, no own axiom, no `native_decide`.
-/

namespace YangBounds
namespace Rect

open YangN3Teil2 (removeZeroAlpha removeZeroAlpha_alpha_ne_zero removeZeroAlpha_length_le)

universe u

/-- For `m ≥ n + 1`: a decomposition without zero forms `α_t` has length at least
`(n+2)m + n − 2` (steps 2 to 4 above). -/
theorem rect_bound_of_alpha_ne_zero {K : Type u} [Field K] {d m r : ℕ}
    (alg : BilinearAlgorithm K (d + 1) 2 m r) (hα : ∀ t, alg.alpha t ≠ 0)
    (hd : 4 ≤ d) (hm : d + 2 ≤ m) : (d + 3) * m + (d + 1) - 2 ≤ r := by
  by_contra hlt
  have hr : r + 3 ≤ (d + 3) * m + (d + 1) := by omega
  exact not_hasChain_genAlgR alg
    (hasChain_of_length (genAlgR alg) (genSN1R alg hα) (genSN2R alg) hd hm hr)

/-- **Lower bound for every decomposition, `n = d + 1`.** Every decomposition of `⟨d+1,2,m⟩`,
`d ≥ 4`, `m ≥ d + 1`, over a field `K` has length at least `(d+3) m + (d+1) − 2`. -/
theorem rect_bound_algorithm {K : Type u} [Field K] {d m r : ℕ}
    (alg : BilinearAlgorithm K (d + 1) 2 m r) (hd : 4 ≤ d) (hm : d + 1 ≤ m) :
    (d + 3) * m + (d + 1) - 2 ≤ r := by
  classical
  rcases Nat.lt_or_ge (d + 1) m with hlt | hle
  · exact (rect_bound_of_alpha_ne_zero (removeZeroAlpha alg)
      (removeZeroAlpha_alpha_ne_zero alg) hd hlt).trans (removeZeroAlpha_length_le alg)
  · obtain rfl : m = d + 1 := le_antisymm hle hm
    have h := Square.square_bound_algorithm alg hd
    have e : (d + 3) * (d + 1) + (d + 1) = (d + 1) * (d + 1) + 3 * (d + 1) := by ring
    omega

/-- **Lower bound for every decomposition.** For every field `K` and `5 ≤ n ≤ m`, every
decomposition of `⟨n,2,m⟩` has length at least `(n + 2) m + n − 2`. -/
theorem rectangle_bound_algorithm {K : Type u} [Field K] {n m r : ℕ}
    (alg : BilinearAlgorithm K n 2 m r) (hn : 5 ≤ n) (hm : n ≤ m) :
    (n + 2) * m + n - 2 ≤ r := by
  obtain ⟨d, rfl⟩ : ∃ d, n = d + 1 := ⟨n - 1, by omega⟩
  have h := rect_bound_algorithm alg (by omega) hm
  have e : (d + 1 + 2) * m + (d + 1) = (d + 3) * m + (d + 1) := by ring
  omega

/-- **Main theorem.** For every field `K` and `5 ≤ n ≤ m`:
`(n + 2) m + n − 2 ≤ R_K(⟨n,2,m⟩)`. -/
theorem rectangle_rank_ge (K : Type u) [Field K] (n m : ℕ) (hn : 5 ≤ n) (hm : n ≤ m) :
    (n + 2) * m + n - 2 ≤ tensorRank K n 2 m :=
  le_tensorRank_iff.mpr fun _ alg => rectangle_bound_algorithm alg hn hm

end Rect
end YangBounds

#print axioms YangBounds.Rect.rect_bound_algorithm
#print axioms YangBounds.Rect.rectangle_bound_algorithm
#print axioms YangBounds.Rect.rectangle_rank_ge
