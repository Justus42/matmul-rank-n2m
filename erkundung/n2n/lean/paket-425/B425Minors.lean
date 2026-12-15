module
-- Außerhalb der Stufen, ungeprüft, kein Status.

public import Mathlib

@[expose] public section

/-!
# `⟨4,2,5⟩`, step B2: minors of matrices over a field and over a commutative ring

Exploration package `erkundung/n2n/lean/paket-425/`, stage 1 (outside the project stages,
not checked, no status).

Source: the reading `erkundung/opus-gegenlesung-425-b2-minoren.md`, §7, items 3 and 5 (minors
and row combinations).

A minor of size `r` of `A : Matrix m n R` is `(A.submatrix f g).det` for arbitrary maps
`f : Fin r → m`, `g : Fin r → n`. Maps that are not injective give the minor `0`, so this family
has the same members up to `0` and sign as the family over subsets, and the same ideal.

## Main results

* `exists_linearIndependent_comp_fin`: `r ≤ dim span v` gives `r` linearly independent members.
* `exists_det_submatrix_ne_zero_of_le_rank`: a matrix over a field of rank `≥ r` has a nonzero
  minor of size `r`.
* `exists_det_submatrix_id_ne_zero`: a matrix with `r` rows and rank `r` has a nonzero maximal
  minor that keeps all rows.
* `det_submatrix_eq_zero_of_two_ker`: a matrix with `n + 2` columns and two linearly independent
  kernel vectors has only vanishing minors of size `n + 1`.
* `pow_mul_det_mem_span_minors`: if `u` times every row of `A` lies in the row span of `B`, then
  `u ^ r` times every minor of size `r` of `A` (all rows) lies in the ideal of minors of size `r`
  of `B` (same columns). This is item 3 of the reading, in the form used for Lemma 2.2(b).
-/

namespace YangBounds
namespace B425

open Module Submodule Matrix

section Field

variable {K : Type*} [Field K]

/-- From a family whose span has dimension at least `r`, pick `r` linearly independent members. -/
theorem exists_linearIndependent_comp_fin {ι V : Type*} [Finite ι] [AddCommGroup V] [Module K V]
    (v : ι → V) {r : ℕ} (hr : r ≤ finrank K (span K (Set.range v))) :
    ∃ f : Fin r → ι, LinearIndependent K (v ∘ f) := by
  obtain ⟨κ, a, ha, hspan, hli⟩ := exists_linearIndependent' K v
  have : Finite κ := Finite.of_injective a ha
  have : Fintype κ := Fintype.ofFinite κ
  have hcard : finrank K (span K (Set.range (v ∘ a))) = Fintype.card κ := finrank_span_eq_card hli
  rw [← hspan, hcard] at hr
  let e : Fin r ↪ κ := (Fin.castLEEmb hr).trans (Fintype.equivFin κ).symm.toEmbedding
  exact ⟨a ∘ e, by simpa [Function.comp_assoc] using hli.comp e e.injective⟩

/-- A matrix with `r` rows and rank at least `r` has a nonzero `r × r` minor with all rows. -/
theorem exists_det_submatrix_id_ne_zero {n : Type*} [Fintype n] {r : ℕ}
    (A : Matrix (Fin r) n K) (hr : r ≤ A.rank) :
    ∃ g : Fin r → n, (A.submatrix id g).det ≠ 0 := by
  rw [rank_eq_finrank_span_cols] at hr
  obtain ⟨g, hg⟩ := exists_linearIndependent_comp_fin A.col hr
  refine ⟨g, ?_⟩
  have hu : IsUnit (A.submatrix id g) := by
    rw [← linearIndependent_col_iff_isUnit]
    convert hg using 1
    funext j i
    rfl
  exact ((isUnit_iff_isUnit_det _).mp hu).ne_zero

/-- A matrix over a field of rank at least `r` has a nonzero minor of size `r`. -/
theorem exists_det_submatrix_ne_zero_of_le_rank {m n : Type*} [Fintype m] [Fintype n]
    (A : Matrix m n K) {r : ℕ} (hr : r ≤ A.rank) :
    ∃ f : Fin r → m, ∃ g : Fin r → n, (A.submatrix f g).det ≠ 0 := by
  rw [rank_eq_finrank_span_row] at hr
  obtain ⟨f, hf⟩ := exists_linearIndependent_comp_fin A.row hr
  have hrank : r ≤ (A.submatrix f id).rank := by
    have hf' : LinearIndependent K (A.submatrix f id).row := by
      convert hf using 1
      funext i j
      rfl
    rw [rank_eq_finrank_span_row, finrank_span_eq_card hf', Fintype.card_fin]
  obtain ⟨g, hg⟩ := exists_det_submatrix_id_ne_zero (A.submatrix f id) hrank
  exact ⟨f, g, by simpa using hg⟩

/-- Rank–nullity for a matrix: `rank + dim ker = number of columns`. -/
theorem rank_add_finrank_ker {m n : Type*} [Fintype m] [Fintype n] [DecidableEq n]
    (A : Matrix m n K) :
    A.rank + finrank K (LinearMap.ker A.mulVecLin) = Fintype.card n := by
  rw [rank, LinearMap.finrank_range_add_finrank_ker, Module.finrank_fintype_fun_eq_card]

/-- A square matrix whose determinant is nonzero has full rank, hence so does every matrix that
contains it as a submatrix: the minor gives a lower bound for the rank. -/
theorem le_rank_of_det_submatrix_ne_zero {m n : Type*} [Fintype m] [Fintype n]
    (A : Matrix m n K) {r : ℕ} (f : Fin r → m) (g : Fin r → n)
    (h : (A.submatrix f g).det ≠ 0) : r ≤ A.rank := by
  have hu : IsUnit (A.submatrix f g) := (isUnit_iff_isUnit_det _).mpr (Ne.isUnit h)
  have := rank_submatrix_le A f g
  rw [rank_of_isUnit _ hu, Fintype.card_fin] at this
  exact this

/-- If the kernel of `A` (with `n + 2` columns) contains two linearly independent vectors, every
minor of size `n + 1` of `A` vanishes. -/
theorem det_submatrix_eq_zero_of_two_ker {m : Type*} [Fintype m] {n : ℕ}
    (A : Matrix m (Fin (n + 2)) K) {μ μ' : Fin (n + 2) → K}
    (hli : LinearIndependent K ![μ, μ']) (hμ : A *ᵥ μ = 0) (hμ' : A *ᵥ μ' = 0)
    (f : Fin (n + 1) → m) (g : Fin (n + 1) → Fin (n + 2)) :
    (A.submatrix f g).det = 0 := by
  by_contra h
  have h1 := le_rank_of_det_submatrix_ne_zero A f g h
  have h2 := rank_add_finrank_ker A
  have hle : span K (Set.range ![μ, μ']) ≤ LinearMap.ker A.mulVecLin := by
    rw [span_le]
    rintro _ ⟨i, rfl⟩
    fin_cases i <;> simpa [Matrix.mulVecLin_apply] using by assumption
  have h3 := finrank_mono hle
  rw [finrank_span_eq_card hli, Fintype.card_fin] at h3
  rw [Fintype.card_fin] at h2
  omega

end Field

section Ring

variable {R : Type*} [CommRing R]

/-- **Row combinations and minors** (item 3 of the reading, used for Lemma 2.2(b)). If `u` times
every row of `A` is an `R`-combination of rows of `B`, then `u ^ r` times the minor of `A` on the
columns `g` lies in the ideal generated by the minors of `B` on the same columns. -/
theorem pow_mul_det_mem_span_minors {M n : Type*} [Fintype M] {r : ℕ}
    (A : Matrix (Fin r) n R) (B : Matrix M n R) (u : R)
    (hrow : ∀ i, u • A i ∈ span R (Set.range B)) (g : Fin r → n) :
    u ^ r * (A.submatrix id g).det ∈
      Ideal.span (Set.range fun κ : Fin r → M => (B.submatrix κ g).det) := by
  classical
  have hc : ∀ i, ∃ c : M → R, ∑ κ, c κ • B κ = u • A i := fun i =>
    (mem_span_range_iff_exists_fun R).mp (hrow i)
  choose c hc using hc
  have hrows : (u • A.submatrix id g) = Matrix.of fun i j => ∑ κ, c i κ * B κ (g j) := by
    ext i j
    have := congr_fun (hc i) (g j)
    simp only [Finset.sum_apply, Pi.smul_apply, smul_eq_mul] at this
    simp [this]
  have hdet : u ^ r * (A.submatrix id g).det =
      ∑ κ : Fin r → M, (∏ i, c i (κ i)) * (B.submatrix κ g).det := by
    have e1 : u ^ r * (A.submatrix id g).det = (u • A.submatrix id g).det := by
      rw [det_smul, Fintype.card_fin]
    have h1 := (detRowAlternating : (Fin r → R) [⋀^Fin r]→ₗ[R] R).toMultilinearMap.map_sum
      (fun i κ => c i κ • fun j => B κ (g j))
    have h2 : (Matrix.of fun i j => ∑ κ, c i κ * B κ (g j)) =
        fun i => ∑ κ, c i κ • fun j => B κ (g j) := by
      ext i j
      simp [Finset.sum_apply]
    rw [e1, hrows, h2]
    refine h1.trans (Finset.sum_congr rfl fun κ _ => ?_)
    rw [MultilinearMap.map_smul_univ]
    rfl
  rw [hdet]
  refine Ideal.sum_mem _ fun κ _ => Ideal.mul_mem_left _ _ (Ideal.subset_span ⟨κ, rfl⟩)

end Ring

end B425
end YangBounds
