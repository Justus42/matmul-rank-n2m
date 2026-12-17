module
-- Außerhalb der Stufen, ungeprüft, kein Status.

public import YangBounds.ThreeThreeLinkA

@[expose] public section

/-!
# ⟨3,3,m⟩ ≥ 6m + 2: the row-space bound behind `hgen` of Lemma B

Package `paket-plus-eins` (`erkundung/stufe17-vorbereitung/lean/paket-plus-eins/`), outside the
project stages, not checked, no status.

Role in this package: the row-space bound behind `hgen` of Lemma B, used by `ThreeThreeLinkC.lean`.
Needed for the end theorem `three_three_plus_one_ge_five` (`PlusOneFamilySolution.lean`).

Origin: `erkundung/format-npm/lean/paket-stapleton/ThreeThreeLinkB.lean`. Declarations that no end
theorem needs were removed in the clean-up round; sources, plans, tasks and stage names below refer
to that origin.

Prose source: `erkundung/fable-333-plus-eins.md` §5.2, step 1, first sentence ("R contains S₀ ⊗ T*,
so the image of R in Q ⊗ T* has dimension rk M − 2 dim S₀"). Task:
`erkundung/format-npm/auftrag-opus-lean-333-etappe3.md`, goal 2.

## Result

`finrank_span_rows_le` (abstract, over any field `F`): let `M : D → F^ι` be linear with rows
`λ_t = proj_t ∘ M`, let `W` be a space of linear forms on `D` that vanish on `ker M`, and let
`ρ` be linear on `D*` with `W ≤ ker ρ`. Then

  `dim span {ρ λ_t} + dim W ≤ rk M`.

With `D = (X ⊗ Y)²`, `W = (S₀ ⊗ F) ⊗ T*` (it vanishes on `ker M` by `lemmaA_gen`) and `ρ` the
projection to `Q_F ⊗ T*` this is the rank bound `t₀ = rk M − 2 dim S₀` of `hgen`.
-/

namespace YangBounds
namespace ThreeThree

open Module

section RowSpace

variable {F : Type*} [Field F] {D : Type*} [AddCommGroup D] [Module F D] [FiniteDimensional F D]
  {ι : Type*} [Fintype ι] [DecidableEq ι] {Q : Type*} [AddCommGroup Q] [Module F Q]

/-- The row `λ_t = proj_t ∘ M` of `M`. -/
def rowForm (M : D →ₗ[F] (ι → F)) (t : ι) : Module.Dual F D := (LinearMap.proj t) ∘ₗ M

omit [FiniteDimensional F D] in
/-- The rows span the range of `Mᵀ = M.dualMap`. -/
theorem span_rowForm (M : D →ₗ[F] (ι → F)) :
    Submodule.span F (Set.range (rowForm M)) = LinearMap.range M.dualMap := by
  apply le_antisymm
  · rw [Submodule.span_le]
    rintro _ ⟨t, rfl⟩
    exact ⟨LinearMap.proj t, rfl⟩
  · rintro _ ⟨μ, rfl⟩
    have h : M.dualMap μ = ∑ t, μ (Pi.single t 1) • rowForm M t := by
      apply LinearMap.ext
      intro Z
      rw [LinearMap.dualMap_apply, LinearMap.sum_apply]
      have hZ : M Z = ∑ t, M Z t • (Pi.single t 1 : ι → F) := by
        ext s
        simp [Finset.sum_apply, Pi.single_apply]
      conv_lhs => rw [hZ, map_sum]
      refine Finset.sum_congr rfl fun t _ => ?_
      rw [map_smul, LinearMap.smul_apply, rowForm, LinearMap.comp_apply, LinearMap.proj_apply,
        smul_eq_mul, smul_eq_mul, mul_comm]
    rw [h]
    exact Submodule.sum_mem _ fun t _ =>
      Submodule.smul_mem _ _ (Submodule.subset_span ⟨t, rfl⟩)

/-- Rank–nullity for `ρ` on `R ⊇ W` with `W ≤ ker ρ`. -/
theorem finrank_map_add_le {E : Type*} [AddCommGroup E] [Module F E] [FiniteDimensional F E]
    [FiniteDimensional F Q] (R W : Submodule F E) (ρ : E →ₗ[F] Q) (hWR : W ≤ R)
    (hρ : W ≤ LinearMap.ker ρ) : finrank F (R.map ρ) + finrank F W ≤ finrank F R := by
  have hrn := LinearMap.finrank_range_add_finrank_ker (ρ.domRestrict R)
  rw [LinearMap.range_domRestrict] at hrn
  have hker : finrank F W ≤ finrank F (LinearMap.ker (ρ.domRestrict R)) := by
    rw [LinearMap.ker_domRestrict]
    have hle : W.comap R.subtype ≤ (LinearMap.ker ρ).comap R.subtype := Submodule.comap_mono hρ
    have h1 : finrank F (W.comap R.subtype) = finrank F W :=
      (Submodule.comapSubtypeEquivOfLe hWR).finrank_eq
    rw [← h1]
    exact Submodule.finrank_mono hle
  omega

/-- **Row-space bound.** If every form in `W` vanishes on `ker M` and `ρ` kills `W`, the images
of the rows under `ρ` span a space of dimension at most `rk M − dim W`. -/
theorem finrank_span_rows_le [FiniteDimensional F Q] (M : D →ₗ[F] (ι → F))
    (W : Submodule F (Module.Dual F D))
    (hW : ∀ w ∈ W, ∀ Z ∈ LinearMap.ker M, w Z = 0) (ρ : Module.Dual F D →ₗ[F] Q)
    (hρ : W ≤ LinearMap.ker ρ) :
    finrank F (Submodule.span F (Set.range fun t => ρ (rowForm M t))) + finrank F W ≤
      finrank F (LinearMap.range M) := by
  set R := LinearMap.range M.dualMap
  have hWR : W ≤ R := by
    intro w hw
    show w ∈ LinearMap.range M.dualMap
    rw [LinearMap.range_dualMap_eq_dualAnnihilator_ker]
    rw [Submodule.mem_dualAnnihilator]
    exact fun Z hZ => hW w hw Z hZ
  have hspan : Submodule.span F (Set.range fun t => ρ (rowForm M t)) = R.map ρ := by
    rw [show R = Submodule.span F (Set.range (rowForm M)) from (span_rowForm M).symm,
      Submodule.map_span, ← Set.range_comp]
    simp only [Function.comp_def]
  rw [hspan]
  have hdual : finrank F R = finrank F (LinearMap.range M) :=
    LinearMap.finrank_range_dualMap_eq_finrank_range M
  have hdual' := finrank_map_add_le R W ρ hWR hρ
  omega

end RowSpace

end ThreeThree
end YangBounds
