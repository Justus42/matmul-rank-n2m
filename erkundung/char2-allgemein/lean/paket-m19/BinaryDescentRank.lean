module

public import Mathlib

@[expose] public section

/-! # Descent of linear systems along a field extension

Prose source: `erkundung/char2-allgemein/opus-lean-m19-straff.md`, Teil 2, point 2, and the
order `erkundung/char2-allgemein/auftrag-opus-lean-m19-abstieg.md` (the descent as rank
invariance under a field extension).

This file depends only on Mathlib and on no algorithm. Let `k → L` be a field extension and
`A` a matrix over `k`. Write `A_L = A.map (algebraMap k L)`.

* `finrank_ker_map`: `dim_L ker A_L = dim_k ker A` (rank invariance).
* `ker_map_eq_span`: `ker A_L` is the `L`-span of the images of the `k`-solutions.
* `exists_basis_ker_map`: `ker A_L` has a basis of vectors with coefficients in `k`, namely the
  images of a `k`-basis of `ker A`.
* `finrank_span_map`: for any `k`-subspace `W ⊆ k^ι`, `dim_L span_L (W) = dim_k W`.

The key input is Mathlib's `linearIndependent_algebraMap_comp_iff`. -/

noncomputable section

namespace YangBounds.Descent

open Module Submodule

universe u v w

variable {k : Type u} {L : Type v} [Field k] [Field L] [Algebra k L]

/-- Coefficientwise base change of a vector. -/
def bc {ι : Type w} (x : ι → k) : ι → L := fun i => algebraMap k L (x i)

theorem bc_apply {ι : Type w} (x : ι → k) (i : ι) : (bc x : ι → L) i = algebraMap k L (x i) :=
  rfl

theorem bc_add {ι : Type w} (x y : ι → k) : (bc (x + y) : ι → L) = bc x + bc y := by
  funext i; simp [bc]

theorem bc_smul {ι : Type w} (c : k) (x : ι → k) :
    (bc (c • x) : ι → L) = algebraMap k L c • bc x := by
  funext i; simp [bc]

theorem bc_zero {ι : Type w} : (bc (0 : ι → k) : ι → L) = 0 := by
  funext i; simp [bc]

theorem bc_injective {ι : Type w} : Function.Injective (bc : (ι → k) → (ι → L)) := by
  intro x y h
  funext i
  exact (algebraMap k L).injective (congrFun h i)

/-- Linear independence is invariant under base change. -/
theorem linearIndependent_bc {ι : Type w} [Finite ι] {β : Type*} {v : β → ι → k} :
    LinearIndependent L (fun b => (bc (v b) : ι → L)) ↔ LinearIndependent k v :=
  linearIndependent_algebraMap_comp_iff

variable {ι κ : Type w} [Fintype ι] [Fintype κ]

omit [Fintype κ] in
/-- `A_L (x_L) = (A x)_L`. -/
theorem mulVec_bc (A : Matrix κ ι k) (x : ι → k) :
    (A.map (algebraMap k L)).mulVec (bc x) = bc (A.mulVec x) := by
  funext c
  simp [Matrix.mulVec, dotProduct, bc, map_sum]

/-- `dim_L span_L (W_L) = dim_k W` for a `k`-subspace `W` of `k^ι`. -/
theorem finrank_span_map (W : Submodule k (ι → k)) :
    finrank L (span L ((bc : (ι → k) → (ι → L)) '' W)) = finrank k W := by
  classical
  let b := Module.finBasis k W
  have hli : LinearIndependent k (fun j => (b j : ι → k)) :=
    b.linearIndependent.map' W.subtype W.ker_subtype
  have hliL : LinearIndependent L (fun j => (bc (b j : ι → k) : ι → L)) :=
    linearIndependent_bc.mpr hli
  have hspan : span L ((bc : (ι → k) → (ι → L)) '' W) =
      span L (Set.range fun j => (bc (b j : ι → k) : ι → L)) := by
    apply le_antisymm
    · rw [span_le]
      rintro _ ⟨x, hx, rfl⟩
      have hx' : (⟨x, hx⟩ : W) = ∑ j, b.repr ⟨x, hx⟩ j • b j := (b.sum_repr _).symm
      obtain ⟨c, hc⟩ : ∃ c : Fin (finrank k W) → k, x = ∑ j, c j • (b j : ι → k) := by
        refine ⟨b.repr ⟨x, hx⟩, ?_⟩
        have := congrArg Subtype.val hx'
        rw [Submodule.coe_sum] at this
        simpa only [Submodule.coe_smul] using this
      have hbc : (bc x : ι → L) = ∑ j, algebraMap k L (c j) • (bc (b j : ι → k) : ι → L) := by
        rw [hc]
        funext i
        simp [bc, Finset.sum_apply, map_sum, Algebra.smul_def]
      rw [SetLike.mem_coe, hbc]
      exact sum_mem fun j _ => smul_mem _ _ (subset_span ⟨j, rfl⟩)
    · rw [span_le]
      rintro _ ⟨j, rfl⟩
      exact subset_span ⟨b j, (b j).2, rfl⟩
  rw [hspan, finrank_span_eq_card hliL, Fintype.card_fin]

omit [Fintype κ] in
/-- The base change of the kernel lies in the kernel of the base change. -/
theorem span_le_ker_map (A : Matrix κ ι k) :
    span L ((bc : (ι → k) → (ι → L)) '' (LinearMap.ker A.mulVecLin)) ≤
      LinearMap.ker (A.map (algebraMap k L)).mulVecLin := by
  rw [span_le]
  rintro _ ⟨x, hx, rfl⟩
  simp only [SetLike.mem_coe, LinearMap.mem_ker, Matrix.mulVecLin_apply] at hx ⊢
  rw [mulVec_bc, hx, bc_zero]

/-- The rank of `A_L` is at least the rank of `A` (columns stay independent). -/
theorem finrank_range_le_map (A : Matrix κ ι k) :
    finrank k (LinearMap.range A.mulVecLin) ≤
      finrank L (LinearMap.range (A.map (algebraMap k L)).mulVecLin) := by
  classical
  obtain ⟨s, hs, hspan, hli⟩ := exists_linearIndependent k (Set.range A.col)
  have hfin : s.Finite := (Set.finite_range _).subset hs
  let _ : Fintype s := hfin.fintype
  have hrk : finrank k (LinearMap.range A.mulVecLin) = Fintype.card s := by
    rw [Matrix.range_mulVecLin, ← hspan]
    have := finrank_span_eq_card hli
    rwa [Subtype.range_coe] at this
  have hliL : LinearIndependent L (fun x : s => (bc (x : κ → k) : κ → L)) :=
    linearIndependent_bc.mpr hli
  have hle : span L (Set.range fun x : s => (bc (x : κ → k) : κ → L)) ≤
      LinearMap.range (A.map (algebraMap k L)).mulVecLin := by
    rw [Matrix.range_mulVecLin, span_le]
    rintro _ ⟨⟨x, hx⟩, rfl⟩
    obtain ⟨i, rfl⟩ := hs hx
    apply subset_span
    refine ⟨i, ?_⟩
    funext c
    simp [bc, Matrix.col, Matrix.map_apply]
  rw [hrk, ← finrank_span_eq_card hliL]
  exact Submodule.finrank_mono hle

/-- **Rank invariance.** `dim_L ker A_L = dim_k ker A`. -/
theorem finrank_ker_map (A : Matrix κ ι k) :
    finrank L (LinearMap.ker (A.map (algebraMap k L)).mulVecLin) =
      finrank k (LinearMap.ker A.mulVecLin) := by
  apply le_antisymm
  · have h1 := LinearMap.finrank_range_add_finrank_ker (A.map (algebraMap k L)).mulVecLin
    have h2 := LinearMap.finrank_range_add_finrank_ker A.mulVecLin
    have h3 := finrank_range_le_map (L := L) A
    simp only [Module.finrank_fintype_fun_eq_card] at h1 h2
    omega
  · rw [← finrank_span_map (L := L)]
    exact Submodule.finrank_mono (span_le_ker_map A)

/-- **Descent.** The solutions over `L` are spanned by the solutions over `k`. -/
theorem ker_map_eq_span (A : Matrix κ ι k) :
    LinearMap.ker (A.map (algebraMap k L)).mulVecLin =
      span L ((bc : (ι → k) → (ι → L)) '' (LinearMap.ker A.mulVecLin)) := by
  symm
  apply Submodule.eq_of_le_of_finrank_eq (span_le_ker_map A)
  rw [finrank_span_map, finrank_ker_map]

/-- **Binary basis.** The kernel of `A_L` has a basis of base-changed `k`-vectors, indexed by
`Fin (dim_k ker A)`. -/
theorem exists_basis_ker_map (A : Matrix κ ι k) :
    ∃ v : Fin (finrank k (LinearMap.ker A.mulVecLin)) → ι → k,
      (∀ j, A.mulVec (v j) = 0) ∧ LinearIndependent k v ∧
      LinearIndependent L (fun j => (bc (v j) : ι → L)) ∧
      span L (Set.range fun j => (bc (v j) : ι → L)) =
        LinearMap.ker (A.map (algebraMap k L)).mulVecLin := by
  classical
  let W : Submodule k (ι → k) := LinearMap.ker A.mulVecLin
  let b := Module.finBasis k W
  have hli : LinearIndependent k (fun j => (b j : ι → k)) :=
    b.linearIndependent.map' W.subtype W.ker_subtype
  have hliL : LinearIndependent L (fun j => (bc (b j : ι → k) : ι → L)) :=
    linearIndependent_bc.mpr hli
  refine ⟨fun j => (b j : ι → k), fun j => (LinearMap.mem_ker).mp (b j).2, hli, hliL, ?_⟩
  apply Submodule.eq_of_le_of_finrank_eq
  · rw [span_le]
    rintro _ ⟨j, rfl⟩
    have := mulVec_bc (L := L) A (b j : ι → k)
    have hj : A.mulVec (b j : ι → k) = 0 := (LinearMap.mem_ker).mp (b j).2
    simp only [SetLike.mem_coe, LinearMap.mem_ker, Matrix.mulVecLin_apply]
    rw [this, hj, bc_zero]
  · rw [finrank_span_eq_card hliL, Fintype.card_fin, finrank_ker_map]

end YangBounds.Descent
