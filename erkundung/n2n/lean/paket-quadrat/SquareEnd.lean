module

public import YangBounds.SquareGeneric
public import YangBounds.Statements

@[expose] public section

/-!
# Square formats `⟨n,2,n⟩`: the end step

Exploration package `erkundung/n2n/lean/paket-quadrat/`, stage 4 (outside the project stages,
not checked, no status).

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
* `square_rank_ge`: `(d+1)² + 3(d+1) − 2 ≤ tensorRank K (d+1) 2 (d+1)` for `d ≥ 4`
  (`YangBounds.tensorRank`, as in `yang_theorem_two`).
* `square_rank_ge_of_five_le`: the same with `n ≥ 5`.
* `square_yang_plus_one`: one more than `yang_theorem_two` at `m = n ≥ 5`.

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

/-- **Main theorem.** For every field `K` and `d ≥ 4`:
`(d+1)² + 3(d+1) − 2 ≤ R_K(⟨d+1,2,d+1⟩)`. -/
theorem square_rank_ge (K : Type u) [Field K] (d : ℕ) (hd : 4 ≤ d) :
    (d + 1) * (d + 1) + 3 * (d + 1) - 2 ≤ tensorRank K (d + 1) 2 (d + 1) :=
  le_tensorRank_iff.mpr fun _ alg => square_bound_algorithm alg hd

/-- The main theorem with `n = d + 1 ≥ 5`: `n² + 3n − 2 ≤ R_K(⟨n,2,n⟩)`. -/
theorem square_rank_ge_of_five_le (K : Type u) [Field K] (n : ℕ) (hn : 5 ≤ n) :
    n * n + 3 * n - 2 ≤ tensorRank K n 2 n := by
  obtain ⟨d, rfl⟩ : ∃ d, n = d + 1 := ⟨n - 1, by omega⟩
  exact square_rank_ge K d (by omega)

/-- The bound for every decomposition with `n ≥ 5`. -/
theorem square_bound_algorithm_of_five_le {K : Type u} [Field K] {n r : ℕ}
    (alg : BilinearAlgorithm K n 2 n r) (hn : 5 ≤ n) : n * n + 3 * n - 2 ≤ r :=
  (square_rank_ge_of_five_le K n hn).trans (tensorRank_le alg)

/-- **Yang plus one.** For `n ≥ 5`: `(n + 2) n + (n − 3) + 1 ≤ R_K(⟨n,2,n⟩)`, one more than
the bound of `yang_theorem_two` at `m = n`. -/
theorem square_yang_plus_one (K : Type u) [Field K] (n : ℕ) (hn : 5 ≤ n) :
    (n + 2) * n + (n - 3) + 1 ≤ tensorRank K n 2 n := by
  have h := square_rank_ge_of_five_le K n hn
  have : (n + 2) * n + (n - 3) + 1 = n * n + 3 * n - 2 := by
    obtain ⟨k, rfl⟩ : ∃ k, n = k + 5 := ⟨n - 5, by omega⟩
    ring_nf; omega
  omega

/-- `R_K(⟨5,2,5⟩) ≥ 38` over every field (Yang's Theorem 2 gives `37`). -/
theorem square_rank_five_ge (K : Type u) [Field K] : 38 ≤ tensorRank K 5 2 5 :=
  square_rank_ge_of_five_le K 5 le_rfl

end Square
end YangBounds

#print axioms YangBounds.Square.square_bound_algorithm
#print axioms YangBounds.Square.square_rank_ge
#print axioms YangBounds.Square.square_yang_plus_one
