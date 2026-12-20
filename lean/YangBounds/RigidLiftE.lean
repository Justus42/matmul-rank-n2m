module

public import YangBounds.RigidContractE
public import YangBounds.RigidCubicE

@[expose] public section

set_option linter.unusedSimpArgs false

/-! # Profile A for ⟨3,2,9⟩: the pair lifts and the exact budget `u + dim D = 8` (item 12)

* `pair_lifts_at`: for `L ∈ Ω` there are `v ∈ V∞` and `w ∈ V` with `B v = (0, q_L, p_L)` and
  `B w = (q_L, p_L, 0)`; `v = cᵢ⁻¹ (Aᵢ − aᵢ I) z_L`, `w = z_L − b₀(L) v`.
* `Zinf = span {(Aᵢ − aᵢ I) z_L : i, L ∈ Ω} ⊆ V∞`. A functional `φ` vanishing on `Zinf` has
  row evaluation `m` with `aᵢ m = rowEval (φ ∘ Aᵢ)` (on `Y` because `Aᵢ` is the scalar `aᵢ` on
  the block of `z_s`, on `Ω` by the vanishing). Hence `m ∈ S⁽¹⁾ = J` (item 11), and the
  annihilator of `Zinf` embeds into `J`: `dim Zinf ≥ 17 − 9 = 8 = dim V∞`, so `Zinf = V∞`.
* `map_Vinf_Bmap`: `B(V∞) = 0 × U′`, since `B ((Aᵢ − aᵢ I) z_L) = (0, cᵢ q_L, cᵢ p_L)`.
* `finrank_pairSp_add_finrank_Dsp`: **`u + dim D = 8`**. -/

noncomputable section

namespace YangBounds.Rigid

open S4BedingterAusschluss K327 Fam Fam3 Module
open Slope Slope.Brent
open Matrix

universe u

local notation "J" => S4BedingterAusschluss.Jspace
local notation "H" => S8.f0N

section Nine

variable {k : Type u} [Field k]
variable {alg : BilinearAlgorithm k 3 2 9 44} {M : BilinearAlgorithm (RatFunc k) 3 2 9 44}

local notation "F" => RatFunc k
local notation "V" => (Fin 44 → RatFunc k)

variable {f : Fin 3 → H M}

variable [CharP k 2]

/-- **The lifts at `L ∈ Ω`**: `v ∈ V∞` with `B v = (0, q_L, p_L)` and `w` with
`B w = (q_L, p_L, 0)`. -/
theorem pair_lifts_at (hA : CaseA alg M) (hf : DiagWitness M f) {t : Fin 44} (ht : t ∈ Om M) :
    ∃ v ∈ Vinf F, ∃ w : rowSpace F,
      Bmap (rowT hA hf) (rowN hA hf) v = (0, rowQ M f t, rowP M f t) ∧
      Bmap (rowT hA hf) (rowN hA hf) w = (rowQ M f t, rowP M f t, 0) := by
  obtain ⟨v, hv, hBv⟩ := exists_Vinf_lift hA hf ht
  refine ⟨v, hv, ⟨rowZ M f t, rowZ_mem hf t⟩ - bVec M 0 t • v, hBv, ?_⟩
  rw [map_sub, map_smul, Bmap_rowZ, hBv]
  simp

/-- `Zinf = span {(Aᵢ − aᵢ I) z_L : i, L ∈ Ω}`. -/
def Zinf (hA : CaseA alg M) (hf : DiagWitness M f) : Submodule F (rowSpace F) :=
  Submodule.span F (Set.range fun p : Fin 3 × (Om M : Set (Fin 44)) => liftVec hA hf p.1 p.2)

theorem Zinf_le_Vinf (hA : CaseA alg M) (hf : DiagWitness M f) : Zinf hA hf ≤ Vinf F := by
  rw [Zinf, Submodule.span_le]
  rintro _ ⟨p, rfl⟩
  exact liftVec_mem_Vinf hA hf p.1 p.2

/-- For `φ` vanishing on `Zinf`: `aᵢ · (φ(z_s))_s = (φ(Aᵢ z_s))_s`. -/
theorem aVec_mul_rowEval (hA : CaseA alg M) (hf : DiagWitness M f)
    {φ : Module.Dual F (rowSpace F)} (hφ : φ ∈ (Zinf hA hf).dualAnnihilator) (i : Fin 3) :
    aVec M i * (fun s => φ ⟨rowZ M f s, rowZ_mem hf s⟩) =
      fun s => (φ.comp (blockOp hA hf (Pi.single i 1))) ⟨rowZ M f s, rowZ_mem hf s⟩ := by
  rw [Submodule.mem_dualAnnihilator] at hφ
  funext s
  rw [Pi.mul_apply, LinearMap.comp_apply]
  by_cases hs : s ∈ Om M
  · have h := hφ _ (Submodule.subset_span ⟨(i, ⟨s, hs⟩), rfl⟩)
    simp only [liftVec, map_sub, map_smul, smul_eq_mul, sub_eq_zero] at h
    exact h.symm
  · rw [blockOp_rowZ_Y hA hf _ (mem_Y_of_not_Om hA.scaled hs), map_smul, smul_eq_mul]
    congr 1
    simp [dotProduct, Pi.single_apply, aPt]

/-- The row evaluation of a functional vanishing on `Zinf` lies in `S⁽¹⁾ = J`. -/
theorem rowEval_mem_J (hA : CaseA alg M) (hf : DiagWitness M f)
    {φ : Module.Dual F (rowSpace F)} (hφ : φ ∈ (Zinf hA hf).dualAnnihilator) :
    (fun s => φ ⟨rowZ M f s, rowZ_mem hf s⟩) ∈ J M := by
  rw [← firstProlong_eq hA hf, mem_firstProlong]
  refine ⟨rowEval_mem hA hf φ, ?_, ?_⟩
  · rw [aVec_mul_rowEval hA hf hφ 1]
    exact rowEval_mem hA hf _
  · rw [aVec_mul_rowEval hA hf hφ 2]
    exact rowEval_mem hA hf _

/-- `dim ann(Zinf) ≤ 9`. -/
theorem finrank_dualAnnihilator_Zinf_le (hA : CaseA alg M) (hf : DiagWitness M f) :
    finrank F (Zinf hA hf).dualAnnihilator ≤ 9 := by
  let Ψ : (Zinf hA hf).dualAnnihilator →ₗ[F] J M :=
    { toFun := fun φ => ⟨fun s => (φ : Module.Dual F (rowSpace F)) ⟨rowZ M f s, rowZ_mem hf s⟩,
        rowEval_mem_J hA hf φ.2⟩
      map_add' := fun _ _ => rfl
      map_smul' := fun _ _ => rfl }
  have hinj : Function.Injective Ψ := by
    intro φ ψ h
    apply Subtype.ext
    apply rowEvalL_injective hA hf
    exact congrArg Subtype.val h
  have h := LinearMap.finrank_le_finrank_of_injective hinj
  have hJ : finrank F (J M) = 9 := by
    have h' := (frame_dims hA).2
    simp only [Prod.mk.injEq] at h'
    exact h'.2.1
  omega

/-- **`V∞ = span {(Aᵢ − aᵢ I) z_L}`.** -/
theorem Zinf_eq_Vinf (hA : CaseA alg M) (hf : DiagWitness M f) : Zinf hA hf = Vinf F := by
  have h1 := Subspace.finrank_add_finrank_dualAnnihilator_eq (Zinf hA hf)
  rw [finrank_rowSpace] at h1
  have h2 := finrank_dualAnnihilator_Zinf_le hA hf
  have h3 := Submodule.finrank_mono (Zinf_le_Vinf hA hf)
  rw [finrank_Vinf] at h3
  exact Submodule.eq_of_le_of_finrank_eq (Zinf_le_Vinf hA hf) (by rw [finrank_Vinf]; omega)

/-- **`B(V∞) = 0 × U′`.** -/
theorem map_Vinf_Bmap (hA : CaseA alg M) (hf : DiagWitness M f) :
    (Vinf F).map (Bmap (rowT hA hf) (rowN hA hf)) = zeroPair (pairSp M f) := by
  refine le_antisymm ?_ (zeroPair_le_map_Vinf hA hf)
  rw [← Zinf_eq_Vinf hA hf, Zinf, Submodule.map_span, Submodule.span_le]
  rintro _ ⟨_, ⟨⟨i, t, ht⟩, rfl⟩, rfl⟩
  rw [Bmap_liftVec]
  refine ⟨cVec M i t • (rowQ M f t, rowP M f t),
    Submodule.smul_mem _ _ (Submodule.subset_span ⟨t, ht, rfl⟩), ?_⟩
  simp

/-- **`u + dim D = 8`.** -/
theorem finrank_pairSp_add_finrank_Dsp (hA : CaseA alg M) (hf : DiagWitness M f) :
    finrank F (pairSp M f) + finrank F (Dsp (rowT hA hf) (rowN hA hf)) = 8 := by
  have h := finrank_map_Vinf_add_finrank_Dsp (rowT hA hf) (rowN hA hf)
  rwa [map_Vinf_Bmap, finrank_zeroPair] at h

/-- For F′: `u ≥ 7` forces `dim D ≤ 1`. -/
theorem finrank_Dsp_le_one (hA : CaseA alg M) (hf : DiagWitness M f)
    (hu : 7 ≤ finrank F (pairSp M f)) : finrank F (Dsp (rowT hA hf) (rowN hA hf)) ≤ 1 := by
  have h := finrank_pairSp_add_finrank_Dsp hA hf
  omega

/-- For H: `D ≠ ⊥` and `u ≥ 7` give `dim D = 1` and `u = 7`. -/
theorem finrank_Dsp_eq_one (hA : CaseA alg M) (hf : DiagWitness M f)
    (hu : 7 ≤ finrank F (pairSp M f)) (hD : Dsp (rowT hA hf) (rowN hA hf) ≠ ⊥) :
    finrank F (Dsp (rowT hA hf) (rowN hA hf)) = 1 ∧ finrank F (pairSp M f) = 7 := by
  have h := finrank_pairSp_add_finrank_Dsp hA hf
  have h0 : finrank F (Dsp (rowT hA hf) (rowN hA hf)) ≠ 0 :=
    fun h0 => hD (Submodule.finrank_eq_zero.mp h0)
  omega

/-- **Item 12.** The lifts `(0, q_L, p_L)` and `(q_L, p_L, 0)` under `B`, `B(V∞) = 0 × U′` and
`u + dim D = 8`. -/
theorem pair_lifts (hA : CaseA alg M) (hf : DiagWitness M f) :
    (∀ t ∈ Om M, ∃ v ∈ Vinf F, ∃ w : rowSpace F,
      Bmap (rowT hA hf) (rowN hA hf) v = (0, rowQ M f t, rowP M f t) ∧
      Bmap (rowT hA hf) (rowN hA hf) w = (rowQ M f t, rowP M f t, 0)) ∧
    (Vinf F).map (Bmap (rowT hA hf) (rowN hA hf)) = zeroPair (pairSp M f) ∧
    finrank F (pairSp M f) + finrank F (Dsp (rowT hA hf) (rowN hA hf)) = 8 :=
  ⟨fun _ ht => pair_lifts_at hA hf ht, map_Vinf_Bmap hA hf, finrank_pairSp_add_finrank_Dsp hA hf⟩

end Nine

#print axioms pair_lifts_at
#print axioms Zinf_le_Vinf
#print axioms aVec_mul_rowEval
#print axioms rowEval_mem_J
#print axioms finrank_dualAnnihilator_Zinf_le
#print axioms Zinf_eq_Vinf
#print axioms map_Vinf_Bmap
#print axioms finrank_pairSp_add_finrank_Dsp
#print axioms finrank_Dsp_le_one
#print axioms finrank_Dsp_eq_one
#print axioms pair_lifts

end YangBounds.Rigid
