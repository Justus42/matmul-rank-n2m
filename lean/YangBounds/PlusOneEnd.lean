module
-- Außerhalb der Stufen, ungeprüft, kein Status.

public import YangBounds.PlusOneLast

@[expose] public section

/-!
# Stapleton plus one: the bound for every decomposition and for the tensor rank

Package `paket-plus-eins` (`erkundung/stufe17-vorbereitung/lean/paket-plus-eins/`), outside the
project stages, not checked, no status.

Role in this package: the Stapleton bound for every decomposition and for the tensor rank, used in
`PlusOneFamilySolution.lean` and by `ThreeThreeSmall.lean`. Needed for the end theorems
`stapleton_plus_one_all`, `plus_one_bundle`, `three_three_plus_one_ge_five`
(`PlusOneFamilySolution.lean`).

Origin: `erkundung/format-npm/lean/paket-stapleton/PlusOneEnd.lean`. Declarations that no end
theorem needs were removed in the clean-up round; sources, plans, tasks and stage names below refer
to that origin.

## Route

`gen_exclusion` (stage E5) excludes, for `d ≥ 3`, `a ≥ 2`, `m ≥ d + 1` and over every field,
every decomposition of `⟨d + 1, a + 1, m⟩` with nonzero left forms and length
`(d + 1 + (a + 1))·m + e`, `e ≤ d − 1`. Two gaps remain for an arbitrary decomposition of
length `r < (n + p)·m + n − 1` (report §E5.5, points 1 and 2):

1. **Zero products.** `YangN3Teil2.removeZeroAlpha` drops the summands with `α_t = 0`; the
   length does not grow.
2. **Lengths below `(n + p)·m`.** The decomposition is padded with summands
   `(α, β, C) = (entryForm 0 0, 0, 0)` (`padOne`, `pad`). Such a summand contributes
   `α(A) · 0 · 0 = 0` to the Brent sum, so the padded family is again a decomposition, and its
   left form is nonzero. `genSN1` only needs `α_t ≠ 0` for every `t`, so the padded
   decomposition satisfies all hypotheses of `gen_exclusion`. Padding the shortened
   decomposition up to `(n + p)·m` (or not at all, if it is already that long) gives a length
   `(n + p)·m + e` with `e ≤ d − 1`.

Then `le_tensorRank_iff` (`YangBounds.Basic`) turns the bound for every decomposition into a
bound for `YangBounds.tensorRank`, as in `N4.n4_rank_ge` (`paket-n4/N4Large.lean`).

## Main results

* `pad`, `pad_alpha_ne_zero`: padding with summands with nonzero left form and zero product.
* `bound_algorithm`: every decomposition of `⟨d + 1, a + 1, m⟩` (`d ≥ 3`, `a ≥ 2`,
  `m ≥ d + 1`) has length at least `(d + 1 + (a + 1))·m + d`.
* `plus_one_rank_ge`: the same for `YangBounds.tensorRank`.
* `stapleton_rank_ge`: in the variables of the statement file, `n = d + 1`, `p = a + 1`:
  `(n + p)·m + n − 1 ≤ YangBounds.tensorRank K n p m` for `4 ≤ n ≤ m`, `3 ≤ p`.
-/

namespace YangBounds
namespace PlusOne

open YangN3Teil2

universe u

section End

variable {K : Type u} [Field K]

/-- The linear form `entryForm 0 0` is not the zero form. -/
theorem entryForm_zero_ne_zero (n l : ℕ) :
    (entryForm (0 : Fin (n + 1)) (0 : Fin (l + 1)) : Matrix (Fin (n + 1)) (Fin (l + 1)) K →ₗ[K] K)
      ≠ 0 := by
  intro h
  have h1 := LinearMap.congr_fun h (Matrix.of fun _ _ => (1 : K))
  rw [entryForm_apply, LinearMap.zero_apply] at h1
  exact one_ne_zero h1

/-- One more summand `(entryForm 0 0, 0, 0)`: its product is zero, so this is again a
decomposition, of length `r + 1`. -/
def padOne {n l m r : ℕ} (alg : BilinearAlgorithm K (n + 1) (l + 1) m r) :
    BilinearAlgorithm K (n + 1) (l + 1) m (r + 1) where
  alpha := Fin.cons (entryForm 0 0) alg.alpha
  beta := Fin.cons 0 alg.beta
  coeff := Fin.cons 0 alg.coeff
  correct A B := by
    rw [alg.correct A B, Fin.sum_univ_succ]
    simp

/-- Padding with `k` summands `(entryForm 0 0, 0, 0)`. -/
def pad {n l m r : ℕ} (alg : BilinearAlgorithm K (n + 1) (l + 1) m r) :
    (k : ℕ) → BilinearAlgorithm K (n + 1) (l + 1) m (r + k)
  | 0 => alg
  | k + 1 => padOne (pad alg k)

theorem padOne_alpha_ne_zero {n l m r : ℕ} (alg : BilinearAlgorithm K (n + 1) (l + 1) m r)
    (hα : ∀ t, alg.alpha t ≠ 0) (t : Fin (r + 1)) : (padOne alg).alpha t ≠ 0 := by
  refine Fin.cases ?_ (fun t => ?_) t
  · exact entryForm_zero_ne_zero n l
  · exact hα t

/-- The padded decomposition has only nonzero left forms if the original one has. -/
theorem pad_alpha_ne_zero {n l m r : ℕ} (alg : BilinearAlgorithm K (n + 1) (l + 1) m r)
    (hα : ∀ t, alg.alpha t ≠ 0) : ∀ (k : ℕ) (t : Fin (r + k)), (pad alg k).alpha t ≠ 0
  | 0 => hα
  | k + 1 => padOne_alpha_ne_zero (pad alg k) (pad_alpha_ne_zero alg hα k)

/-- **The bound for every decomposition**: for `d ≥ 3`, `a ≥ 2`, `m ≥ d + 1`, every
decomposition of `⟨d + 1, a + 1, m⟩` over every field has length at least
`(d + 1 + (a + 1))·m + d`. Proof: drop the zero products (`removeZeroAlpha`), pad up to
`(d + 1 + (a + 1))·m` (`pad`) and apply `gen_exclusion`. -/
theorem bound_algorithm {d a m r : ℕ} (alg : BilinearAlgorithm K (d + 1) (a + 1) m r)
    (ha : 2 ≤ a) (hd : 3 ≤ d) (hm : d + 1 ≤ m) : (d + 1 + (a + 1)) * m + d ≤ r := by
  by_contra hlt
  have key : ∀ {r' : ℕ} (b : BilinearAlgorithm K (d + 1) (a + 1) m r'),
      (∀ t, b.alpha t ≠ 0) → r' ≤ r → False := by
    intro r' b hb hr'
    exact gen_exclusion (pad b ((d + 1 + (a + 1)) * m - r'))
      (pad_alpha_ne_zero b hb _) ha hd hm (r' + ((d + 1 + (a + 1)) * m - r') -
        (d + 1 + (a + 1)) * m) (by omega) (by omega)
  exact key (removeZeroAlpha alg) (removeZeroAlpha_alpha_ne_zero alg)
    (removeZeroAlpha_length_le alg)

/-- **The bound for the tensor rank** (`YangBounds.tensorRank`): for `d ≥ 3`, `a ≥ 2`,
`m ≥ d + 1`: `(d + 1 + (a + 1))·m + d ≤ R_K(⟨d + 1, a + 1, m⟩)`. -/
theorem plus_one_rank_ge (K : Type u) [Field K] {d a m : ℕ} (ha : 2 ≤ a) (hd : 3 ≤ d)
    (hm : d + 1 ≤ m) : (d + 1 + (a + 1)) * m + d ≤ tensorRank K (d + 1) (a + 1) m :=
  le_tensorRank_iff.mpr fun _ alg => bound_algorithm alg ha hd hm

/-- **Stapleton plus one for `YangBounds.tensorRank`**, in the variables of the statement file:
for `4 ≤ n ≤ m` and `3 ≤ p`: `(n + p)·m + n − 1 ≤ R_K(⟨n, p, m⟩)`. -/
theorem stapleton_rank_ge (K : Type u) [Field K] (n p m : ℕ) (hn : 4 ≤ n) (hp : 3 ≤ p)
    (hm : n ≤ m) : (n + p) * m + n - 1 ≤ tensorRank K n p m := by
  obtain ⟨d, rfl⟩ : ∃ d, n = d + 1 := ⟨n - 1, by omega⟩
  obtain ⟨a, rfl⟩ : ∃ a, p = a + 1 := ⟨p - 1, by omega⟩
  have h := plus_one_rank_ge K (d := d) (a := a) (m := m) (by omega) (by omega) hm
  omega

end End

end PlusOne
end YangBounds

/-! ## Axiom check (output appears in the build log)

Expected for each: `[propext, Classical.choice, Quot.sound]`. -/

#print axioms YangBounds.PlusOne.entryForm_zero_ne_zero
#print axioms YangBounds.PlusOne.pad_alpha_ne_zero
#print axioms YangBounds.PlusOne.bound_algorithm
#print axioms YangBounds.PlusOne.plus_one_rank_ge
#print axioms YangBounds.PlusOne.stapleton_rank_ge
