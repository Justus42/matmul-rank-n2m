-- Außerhalb der Stufen, ungeprüft, kein Status.
module

public import YangBounds.RectGeneric
public import YangBounds.SquareEnd

@[expose] public section

/-!
# Rectangular formats `⟨n,2,m⟩`, `m ≥ n ≥ 5`: the end step

Exploration package `erkundung/n2n/lean/paket-rechteck/`, stage 1 (outside the project stages,
not checked, no status).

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
* `rectangle_yang_plus_one`: one more than `yang_theorem_two` for `m ≥ n ≥ 5`.
* `rectangle_square_case`: `m = n` gives back the bound of `Square.square_rank_ge_of_five_le`;
  `rectangle_square_case_eq` checks that the two statements are the same.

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

/-- **Yang plus one.** For `5 ≤ n ≤ m`: `(n + 2) m + (n − 3) + 1 ≤ R_K(⟨n,2,m⟩)`, one more than
the bound of `yang_theorem_two`. -/
theorem rectangle_yang_plus_one (K : Type u) [Field K] (n m : ℕ) (hn : 5 ≤ n) (hm : n ≤ m) :
    (n + 2) * m + (n - 3) + 1 ≤ tensorRank K n 2 m := by
  have h := rectangle_rank_ge K n m hn hm
  omega

/-- **The square case `m = n`** gives back the bound of `Square.square_rank_ge_of_five_le`. -/
theorem rectangle_square_case (K : Type u) [Field K] (n : ℕ) (hn : 5 ≤ n) :
    n * n + 3 * n - 2 ≤ tensorRank K n 2 n := by
  have h := rectangle_rank_ge K n n hn le_rfl
  have e : (n + 2) * n + n = n * n + 3 * n := by ring
  omega

/-- The bound of the main theorem at `m = n` is the bound of the square theorem. -/
theorem rectangle_bound_eq_square (n : ℕ) : (n + 2) * n + n - 2 = n * n + 3 * n - 2 := by
  have e : (n + 2) * n + n = n * n + 3 * n := by ring
  omega

/-- **Comparison with the square package**: the square case of the rectangle theorem has
literally the type of `Square.square_rank_ge_of_five_le` (the two proofs are equal by proof
irrelevance, which `rfl` checks only if the two types agree). -/
theorem rectangle_square_case_eq.{v} :
    @rectangle_square_case.{v} = @Square.square_rank_ge_of_five_le.{v} := rfl

end Rect
end YangBounds

#print axioms YangBounds.Rect.rect_bound_algorithm
#print axioms YangBounds.Rect.rectangle_bound_algorithm
#print axioms YangBounds.Rect.rectangle_rank_ge
#print axioms YangBounds.Rect.rectangle_yang_plus_one
#print axioms YangBounds.Rect.rectangle_square_case
#print axioms YangBounds.Rect.rectangle_square_case_eq
