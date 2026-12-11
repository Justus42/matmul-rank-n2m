module

public import YangBounds.RigidG0H

@[expose] public section

set_option linter.unusedSimpArgs false

/-! # Profile A for ⟨3,2,9⟩: the global ranks G1 and G2b (item 18)

Notation as in packages A–H: `F = RatFunc k`, `V = rowSpace F ⊆ E = Ten3 F = A ⊗ W`,
`W = A ⊗ B₀ = Ten2 F`, and for `L ∈ Ω` (a site `t ∈ Om M`) the vectors `q_L = rowQ M f t`,
`z_L = zRow hf t`, `l_L = T z_L`. Sums over `Ω` are linear maps on `F^Ω`:
`zSum c = ∑ c_L z_L`, `lSum c = ∑ c_L l_L`, `qSum c = ∑ c_L q_L`.

* `Alt F ⊆ V` is the space `𝒜` of row tensors with vanishing diagonal entries `u_{iil}`.
  `altCoord` reads the nine entries `u_{k+1,k+2,l}`; it is injective on `𝒜`, so `dim 𝒜 ≤ 9`.
* **G1** (`range_lSum`): in characteristic two, `altCoord (l_L)` equals the first nine
  coordinates `λ_L n_k n_l²` of `quotMap (b_L ⊗ q_L)` (package F′). These span `F⁹` by the
  quotient basis (G2a, `span_quotMap_bq`), so the `l_L` span `𝒜` and `dim 𝒜 = 9`.
* **G2b** (`global_ranks`): with `Q = span {q_L}` and `A ⊗ Q = {u | ∀ i, u_i ∈ Q}`,
  `A ⊗ Q → E / V` is onto (it contains the `b_L ⊗ q_L`), so
  `dim ((A ⊗ Q) ∩ V) = 3 dim Q − 10`. It contains the `z_L`, whose span maps onto `𝒜` under `T`.
  Hence `dim Q ≥ 7`, and `dim Q ≤ u = 7` (package H). The first projection `U′ → Q` is then
  injective, a relation `∑ c_L z_L = 0` gives `∑ c_L a_L ⊗ p_L = 0`, and the quotient basis
  of the `[a_L ⊗ p_L]` (G2a) forces `c = 0`. So the ten `z_L` are independent, and `T` has a
  nonzero kernel: `T` maps the ten-dimensional span of the `z_L` onto the nine-dimensional `𝒜`.
  The kernel of `lSum` is a line. -/

noncomputable section

namespace YangBounds.Rigid

open S4BedingterAusschluss K327 Fam Fam3 Module
open Slope Slope.Brent
open Matrix

universe u

local notation "J" => S4BedingterAusschluss.Jspace
local notation "H" => S8.f0N

/-! ## The diagonal-free space `𝒜` -/

section AltSpace

variable {K : Type u} [Field K]

/-- The diagonal entries `u_{iil}` of a row tensor. -/
def diagMap : rowSpace K →ₗ[K] (Fin 3 → Fin 3 → K) where
  toFun u := fun i l => (u : Ten3 K) i i l
  map_add' _ _ := rfl
  map_smul' _ _ := rfl

@[simp] theorem diagMap_apply (u : rowSpace K) (i l : Fin 3) :
    diagMap u i l = (u : Ten3 K) i i l := rfl

/-- `𝒜`: the row tensors without diagonal entries in the first two factors. -/
def Alt (K : Type u) [Field K] : Submodule K (rowSpace K) := LinearMap.ker (diagMap (K := K))

theorem mem_Alt {u : rowSpace K} : u ∈ Alt K ↔ ∀ i l, (u : Ten3 K) i i l = 0 := by
  rw [Alt, LinearMap.mem_ker]
  constructor
  · intro h i l
    exact congrFun (congrFun h i) l
  · intro h
    funext i l
    exact h i l

/-- The nine off-diagonal entries `u_{k+1,k+2,l}`. -/
def altCoord : rowSpace K →ₗ[K] (Fin 3 → Fin 3 → K) where
  toFun u := fun k l => ![(u : Ten3 K) 1 2 l, (u : Ten3 K) 2 0 l, (u : Ten3 K) 0 1 l] k
  map_add' u v := by
    funext k l
    fin_cases k <;> simp
  map_smul' c u := by
    funext k l
    fin_cases k <;> simp

theorem altCoord_apply (u : rowSpace K) (k l : Fin 3) :
    altCoord u k l = ![(u : Ten3 K) 1 2 l, (u : Ten3 K) 2 0 l, (u : Ten3 K) 0 1 l] k := rfl

/-- `altCoord` is injective on `𝒜`. -/
theorem eq_zero_of_altCoord {u : rowSpace K} (hu : u ∈ Alt K) (h : altCoord u = 0) : u = 0 := by
  have hd := mem_Alt.mp hu
  have hs := (mem_rowSpace.mp u.2).1
  have e : ∀ k l, altCoord u k l = 0 := fun k l => congrFun (congrFun h k) l
  have e0 : ∀ l, (u : Ten3 K) 1 2 l = 0 := fun l => by simpa [altCoord_apply] using e 0 l
  have e1 : ∀ l, (u : Ten3 K) 2 0 l = 0 := fun l => by simpa [altCoord_apply] using e 1 l
  have e2 : ∀ l, (u : Ten3 K) 0 1 l = 0 := fun l => by simpa [altCoord_apply] using e 2 l
  apply Subtype.ext
  funext i j l
  simp only [ZeroMemClass.coe_zero, Pi.zero_apply]
  fin_cases i <;> fin_cases j <;> simp [hd, e0, e1, e2, ← hs 1 2 l, ← hs 2 0 l, ← hs 0 1 l]

/-- `dim 𝒜 ≤ 9`. -/
theorem finrank_Alt_le : finrank K (Alt K) ≤ 9 := by
  have hinj : Function.Injective ((altCoord (K := K)).domRestrict (Alt K)) := by
    intro x y hxy
    simp only [LinearMap.domRestrict_apply] at hxy
    have h := eq_zero_of_altCoord (sub_mem x.2 y.2) (by rw [map_sub, hxy, sub_self])
    exact Subtype.ext (sub_eq_zero.mp h)
  have h := LinearMap.finrank_le_finrank_of_injective hinj
  simpa [Module.finrank_pi_fintype] using h

end AltSpace

/-! ## `A ⊗ Q` for a subspace `Q ⊆ W` -/

section TensorQ

variable {K : Type u} [Field K]

/-- `A ⊗ Q ⊆ A ⊗ W` in coordinates of `A = K³`: the tensors `u` with `u i ∈ Q` for each `i`. -/
def AQ (Q : Submodule K (Ten2 K)) : Submodule K (Ten3 K) where
  carrier := {u | ∀ i, u i ∈ Q}
  add_mem' := by
    intro u v hu hv i
    exact Q.add_mem (hu i) (hv i)
  zero_mem' := by
    intro i
    exact Q.zero_mem
  smul_mem' := by
    intro c u hu i
    exact Q.smul_mem c (hu i)

theorem mem_AQ {Q : Submodule K (Ten2 K)} {u : Ten3 K} : u ∈ AQ Q ↔ ∀ i, u i ∈ Q := Iff.rfl

theorem tens_mem_AQ {Q : Submodule K (Ten2 K)} (x : Fin 3 → K) {w : Ten2 K} (hw : w ∈ Q) :
    tens x w ∈ AQ Q := by
  intro i
  rw [tens_eq_smul]
  exact Q.smul_mem (x i) hw

/-- The coordinate map `Q³ → E` onto `A ⊗ Q`. -/
def AQmap (Q : Submodule K (Ten2 K)) : (Fin 3 → Q) →ₗ[K] Ten3 K where
  toFun w := fun i => (w i : Ten2 K)
  map_add' w w' := by
    funext i
    simp
  map_smul' c w := by
    funext i
    simp

theorem AQmap_injective (Q : Submodule K (Ten2 K)) : Function.Injective (AQmap Q) := by
  intro w w' h
  funext i
  exact Subtype.ext (congrFun h i)

theorem range_AQmap (Q : Submodule K (Ten2 K)) : LinearMap.range (AQmap Q) = AQ Q := by
  ext u
  constructor
  · rintro ⟨w, rfl⟩ i
    exact (w i).2
  · intro hu
    exact ⟨fun i => ⟨u i, hu i⟩, rfl⟩

/-- `dim (A ⊗ Q) = 3 · dim Q`. -/
theorem finrank_AQ (Q : Submodule K (Ten2 K)) : finrank K (AQ Q) = 3 * finrank K Q := by
  rw [← range_AQmap, LinearMap.finrank_range_of_inj (AQmap_injective Q)]
  simp [Module.finrank_pi_fintype]

end TensorQ

/-! ## G1 and G2b for the A₉ frame -/

section Nine

variable {k : Type u} [Field k]
variable {alg : BilinearAlgorithm k 3 2 9 44} {M : BilinearAlgorithm (RatFunc k) 3 2 9 44}

local notation "F" => RatFunc k

variable {f : Fin 3 → H M}

/-- `c ↦ ∑_{L ∈ Ω} c_L z_L`. -/
def zSum (hf : DiagWitness M f) : ({t // t ∈ Om M} → F) →ₗ[F] rowSpace F :=
  Fintype.linearCombination F fun t : {t // t ∈ Om M} => zRow hf t.1

/-- `c ↦ ∑_{L ∈ Ω} c_L q_L`. -/
def qSum (M : BilinearAlgorithm (RatFunc k) 3 2 9 44) (f : Fin 3 → H M) :
    ({t // t ∈ Om M} → F) →ₗ[F] Ten2 F :=
  Fintype.linearCombination F fun t : {t // t ∈ Om M} => rowQ M f t.1

theorem zSum_apply (hf : DiagWitness M f) (c : {t // t ∈ Om M} → F) :
    zSum hf c = ∑ t, c t • zRow hf t.1 := by
  rw [zSum, Fintype.linearCombination_apply]

theorem qSum_apply (c : {t // t ∈ Om M} → F) : qSum M f c = ∑ t, c t • rowQ M f t.1 := by
  rw [qSum, Fintype.linearCombination_apply]

theorem range_qSum : LinearMap.range (qSum M f) = (pairSp M f).map (LinearMap.fst F _ _) := by
  rw [qSum, Fintype.range_linearCombination, pairSp, Submodule.map_span, ← Set.image_comp]
  congr 1
  ext w
  simp

/-- The `i`-th slice of `z_L = a_L ⊗ q_L`. -/
theorem zRow_slice (hf : DiagWitness M f) (t : Fin 44) (i : Fin 3) :
    (zRow hf t : Ten3 F) i = aPt M t i • rowQ M f t := by
  rw [zRow, Submodule.coe_mk, rowZ, tens_eq_smul]

theorem ap_slice (t : Fin 44) (i : Fin 3) : ap M f t i = aPt M t i • rowP M f t := by
  rw [ap, tens_eq_smul]

section CharTwo

variable [CharP k 2]

/-- `c ↦ ∑_{L ∈ Ω} c_L l_L` with `l_L = T z_L`. -/
def lSum (hA : CaseA alg M) (hf : DiagWitness M f) : ({t // t ∈ Om M} → F) →ₗ[F] rowSpace F :=
  Fintype.linearCombination F fun t : {t // t ∈ Om M} => rowT hA hf (zRow hf t.1)

theorem lSum_apply (hA : CaseA alg M) (hf : DiagWitness M f) (c : {t // t ∈ Om M} → F) :
    lSum hA hf c = ∑ t, c t • rowT hA hf (zRow hf t.1) := by
  rw [lSum, Fintype.linearCombination_apply]

/-- `lSum = T ∘ zSum`. -/
theorem lSum_eq (hA : CaseA alg M) (hf : DiagWitness M f) :
    lSum hA hf = rowT hA hf ∘ₗ zSum hf := by
  refine LinearMap.ext fun c => ?_
  rw [lSum_apply, LinearMap.comp_apply, zSum_apply, map_sum]
  simp only [map_smul]

/-- `l_L ∈ 𝒜`: the diagonal entries of `λ (a b + b a) ⊗ ν` are `2 λ aᵢ bᵢ νₗ = 0`. -/
theorem rowT_zRow_mem_Alt (hA : CaseA alg M) (hf : DiagWitness M f) {t : Fin 44}
    (ht : t ∈ Om M) : rowT hA hf (zRow hf t) ∈ Alt F := by
  rw [mem_Alt]
  intro i l
  rw [rowT_zRow_coe hA hf ht]
  simp only [Pi.smul_apply, sym3_apply, symT, Pi.add_apply, tens2_apply, smul_eq_mul]
  linear_combination (lam hf t * aPt M t i * bPt M t i * sqVec (normal M t) l) *
    two_eq_zero_ratFunc (k := k)

/-- **G1, coordinates.** `altCoord (l_L)` is the first component of `quotMap (b_L ⊗ q_L)`,
i.e. `(λ_L n_k n_l²)_{k,l}`. -/
theorem altCoord_rowT_zRow (hA : CaseA alg M) (hf : DiagWitness M f) {t : Fin 44}
    (ht : t ∈ Om M) : altCoord (rowT hA hf (zRow hf t)) = (quotMap (bq M f t)).1 := by
  rw [quotMap_bq hf ht]
  have e0 : normal M t 0 = aPt M t 1 * bPt M t 2 - aPt M t 2 * bPt M t 1 := by
    simp [normal, cross_apply]
  have e1 : normal M t 1 = aPt M t 2 * bPt M t 0 - aPt M t 0 * bPt M t 2 := by
    simp [normal, cross_apply]
  have e2 : normal M t 2 = aPt M t 0 * bPt M t 1 - aPt M t 1 * bPt M t 0 := by
    simp [normal, cross_apply]
  funext kk l
  rw [altCoord_apply, rowT_zRow_coe hA hf ht]
  set c := lam hf t * (normal M t l * normal M t l)
  fin_cases kk
  · simp only [Pi.smul_apply, sym3_apply, symT, Pi.add_apply, tens2_apply, smul_eq_mul, sqVec,
      Pi.mul_apply, Fin.zero_eta, Fin.isValue, Matrix.cons_val_zero, Fin.mk_one,
      Matrix.cons_val_one, Fin.reduceFinMk, Matrix.cons_val]
    linear_combination c * e0.symm + (c * aPt M t 2 * bPt M t 1) * two_eq_zero_ratFunc (k := k)
  · simp only [Pi.smul_apply, sym3_apply, symT, Pi.add_apply, tens2_apply, smul_eq_mul, sqVec,
      Pi.mul_apply, Fin.zero_eta, Fin.isValue, Matrix.cons_val_zero, Fin.mk_one,
      Matrix.cons_val_one, Fin.reduceFinMk, Matrix.cons_val]
    linear_combination c * e1.symm + (c * aPt M t 0 * bPt M t 2) * two_eq_zero_ratFunc (k := k)
  · simp only [Pi.smul_apply, sym3_apply, symT, Pi.add_apply, tens2_apply, smul_eq_mul, sqVec,
      Pi.mul_apply, Fin.zero_eta, Fin.isValue, Matrix.cons_val_zero, Fin.mk_one,
      Matrix.cons_val_one, Fin.reduceFinMk, Matrix.cons_val]
    linear_combination c * e2.symm + (c * aPt M t 1 * bPt M t 0) * two_eq_zero_ratFunc (k := k)

/-- `altCoord ∘ lSum` is onto `F⁹`. -/
theorem range_altCoord_lSum (hA : CaseA alg M) (hf : DiagWitness M f) :
    LinearMap.range (altCoord ∘ₗ lSum hA hf) = ⊤ := by
  have hsp := span_quotMap_bq hA hf
  have h1 := congrArg (Submodule.map (LinearMap.fst F (Fin 3 → Fin 3 → F) F)) hsp
  rw [Submodule.map_span, Submodule.map_top,
    LinearMap.range_eq_top.mpr (LinearMap.fst_surjective)] at h1
  rw [LinearMap.range_comp, lSum, Fintype.range_linearCombination, Submodule.map_span, ← h1,
    ← Set.range_comp, ← Set.range_comp]
  congr 1
  refine congrArg Set.range (funext fun t => ?_)
  simp only [Function.comp_apply, LinearMap.fst_apply]
  exact altCoord_rowT_zRow hA hf t.2

/-- **G1.** The `l_L = T z_L` span `𝒜`, and `dim 𝒜 = 9`. -/
theorem range_lSum (hA : CaseA alg M) (hf : DiagWitness M f) :
    LinearMap.range (lSum hA hf) = Alt F ∧ finrank F (Alt F) = 9 := by
  have hle : LinearMap.range (lSum hA hf) ≤ Alt F := by
    rw [lSum, Fintype.range_linearCombination, Submodule.span_le]
    rintro _ ⟨t, rfl⟩
    exact rowT_zRow_mem_Alt hA hf t.2
  have h9 : 9 ≤ finrank F (LinearMap.range (lSum hA hf)) := by
    have h := LinearMap.finrank_range_le (altCoord.domRestrict (LinearMap.range (lSum hA hf)))
    rw [LinearMap.range_domRestrict, ← LinearMap.range_comp, range_altCoord_lSum hA hf,
      finrank_top] at h
    simpa [Module.finrank_pi_fintype] using h
  have hA9 := finrank_Alt_le (K := F)
  have hm := Submodule.finrank_mono hle
  have heq : finrank F (LinearMap.range (lSum hA hf)) = finrank F (Alt F) := by omega
  exact ⟨Submodule.eq_of_le_of_finrank_eq hle heq, by omega⟩

/-- `dim (span {l_L}) = 9`. -/
theorem finrank_range_lSum (hA : CaseA alg M) (hf : DiagWitness M f) :
    finrank F (LinearMap.range (lSum hA hf)) = 9 := by
  rw [(range_lSum hA hf).1, (range_lSum hA hf).2]

/-! ### The span `Q` of the `q_L` -/

/-- `A ⊗ Q → E / V` is onto, in the ten coordinates. -/
theorem map_AQ_quotMap (hA : CaseA alg M) (hf : DiagWitness M f) :
    (AQ (LinearMap.range (qSum M f))).map (quotMap (K := F)) = ⊤ := by
  rw [eq_top_iff, ← span_quotMap_bq hA hf, Submodule.span_le]
  rintro _ ⟨t, rfl⟩
  refine ⟨bq M f t.1, tens_mem_AQ _ ?_, rfl⟩
  rw [qSum, Fintype.range_linearCombination]
  exact Submodule.subset_span ⟨t, rfl⟩

/-- `dim ((A ⊗ Q) ∩ V) + 10 = 3 dim Q`. -/
theorem finrank_AQ_inf (hA : CaseA alg M) (hf : DiagWitness M f) :
    finrank F ↥(AQ (LinearMap.range (qSum M f)) ⊓ rowSpace F) + 10 =
      3 * finrank F (LinearMap.range (qSum M f)) := by
  have h := finrank_inf_ker_add_map (AQ (LinearMap.range (qSum M f))) (quotMap (K := F))
  rw [map_AQ_quotMap hA hf, finrank_top, finrank_QCoord, finrank_AQ] at h
  exact h

omit [CharP k 2] in
/-- The span of the `z_L`, as a subspace of `E`, lies in `(A ⊗ Q) ∩ V`. -/
theorem map_range_zSum_le (hf : DiagWitness M f) :
    (LinearMap.range (zSum hf)).map (rowSpace F).subtype ≤
      AQ (LinearMap.range (qSum M f)) ⊓ rowSpace F := by
  rintro _ ⟨x, ⟨c, rfl⟩, rfl⟩
  refine ⟨?_, (zSum hf c).2⟩
  intro i
  rw [Submodule.subtype_apply, zSum_apply, Submodule.coe_sum, Finset.sum_apply]
  refine Submodule.sum_mem _ fun t _ => ?_
  rw [Submodule.coe_smul, Pi.smul_apply, zRow_slice]
  refine Submodule.smul_mem _ _ (Submodule.smul_mem _ _ ?_)
  rw [qSum, Fintype.range_linearCombination]
  exact Submodule.subset_span ⟨t, rfl⟩

/-- `dim Q = 7`. -/
theorem finrank_range_qSum (hA : CaseA alg M) (hf : DiagWitness M f) :
    finrank F (LinearMap.range (qSum M f)) = 7 := by
  have hz9 : 9 ≤ finrank F (LinearMap.range (zSum hf)) := by
    have h := Submodule.finrank_map_le (rowT hA hf) (LinearMap.range (zSum hf))
    rw [← LinearMap.range_comp, ← lSum_eq, finrank_range_lSum hA hf] at h
    exact h
  have hmap : finrank F ((LinearMap.range (zSum hf)).map (rowSpace F).subtype) =
      finrank F (LinearMap.range (zSum hf)) :=
    (LinearEquiv.finrank_eq
      (Submodule.equivMapOfInjective _ (rowSpace F).injective_subtype _)).symm
  have hle := Submodule.finrank_mono (map_range_zSum_le hf)
  have hdim := finrank_AQ_inf hA hf
  have hu : finrank F (LinearMap.range (qSum M f)) ≤ 7 := by
    rw [range_qSum, ← (defect_line hA hf).2]
    exact Submodule.finrank_map_le _ _
  omega

/-- The first projection `U′ → Q` is injective: `w ∈ U′`, `w.1 = 0` imply `w = 0`. -/
theorem eq_zero_of_mem_pairSp (hA : CaseA alg M) (hf : DiagWitness M f)
    {w : Ten2 F × Ten2 F} (hw : w ∈ pairSp M f) (h1 : w.1 = 0) : w = 0 := by
  set g := (LinearMap.fst F (Ten2 F) (Ten2 F)).domRestrict (pairSp M f)
  have hrn := LinearMap.finrank_range_add_finrank_ker g
  rw [LinearMap.range_domRestrict, ← range_qSum, finrank_range_qSum hA hf,
    (defect_line hA hf).2] at hrn
  have hker : LinearMap.ker g = ⊥ := by
    rw [← Submodule.finrank_eq_zero]
    omega
  have hx : (⟨w, hw⟩ : pairSp M f) ∈ LinearMap.ker g := by
    rw [LinearMap.mem_ker, LinearMap.domRestrict_apply]
    exact h1
  rw [hker, Submodule.mem_bot] at hx
  exact congrArg Subtype.val hx

/-- **G2b, independence.** The ten `z_L` are linearly independent. -/
theorem zSum_injective (hA : CaseA alg M) (hf : DiagWitness M f) :
    Function.Injective (zSum hf) := by
  rw [← LinearMap.ker_eq_bot, Submodule.eq_bot_iff]
  intro c hc
  rw [LinearMap.mem_ker] at hc
  -- for each `i`, the pair `∑ c_L a_{L,i} (q_L, p_L) ∈ U′` has first component zero
  have hslice : ∀ i, ∑ t : {t // t ∈ Om M}, (c t * aPt M t.1 i) • rowP M f t.1 = 0 := by
    intro i
    set w : Ten2 F × Ten2 F :=
      ∑ t : {t // t ∈ Om M}, (c t * aPt M t.1 i) • (rowQ M f t.1, rowP M f t.1) with hwdef
    have hw : w ∈ pairSp M f :=
      Submodule.sum_mem _ fun t _ => Submodule.smul_mem _ _ (pair_mem_pairSp t.2)
    have h1 : w.1 = 0 := by
      have e := congrFun (congrArg Subtype.val hc) i
      rw [zSum_apply, Submodule.coe_sum, Finset.sum_apply] at e
      simp only [Submodule.coe_smul, Pi.smul_apply, zRow_slice, smul_smul] at e
      rw [hwdef, Prod.fst_sum]
      simpa using e
    have h0 := eq_zero_of_mem_pairSp hA hf hw h1
    have := congrArg Prod.snd h0
    rw [hwdef, Prod.snd_sum] at this
    simpa using this
  have hap : ∑ t : {t // t ∈ Om M}, c t • ap M f t.1 = 0 := by
    funext i
    rw [Finset.sum_apply]
    simp only [Pi.smul_apply, ap_slice, smul_smul]
    simpa [mul_comm] using hslice i
  have hli := (quot_basis hA hf).2.1.1
  rw [Fintype.linearIndependent_iff] at hli
  funext t
  refine hli c ?_ t
  have := congrArg (rowSpace F).mkQ hap
  rw [map_sum, map_zero] at this
  simpa only [map_smul] using this

/-- `dim (span {z_L}) = 10`. -/
theorem finrank_range_zSum (hA : CaseA alg M) (hf : DiagWitness M f) :
    finrank F (LinearMap.range (zSum hf)) = 10 := by
  rw [LinearMap.finrank_range_of_inj (zSum_injective hA hf), Module.finrank_fintype_fun_eq_card,
    card_Om_subtype hA]

/-- The kernel of `c ↦ ∑ c_L l_L` is a line. -/
theorem finrank_ker_lSum (hA : CaseA alg M) (hf : DiagWitness M f) :
    finrank F (LinearMap.ker (lSum hA hf)) = 1 := by
  have h := LinearMap.finrank_range_add_finrank_ker (lSum hA hf)
  rw [finrank_range_lSum hA hf, Module.finrank_fintype_fun_eq_card, card_Om_subtype hA] at h
  omega

/-- **G2b, singularity.** For `c ≠ 0` in `ker lSum`, `z(c) = ∑ c_L z_L` is a nonzero vector in
`ker T`. -/
theorem zSum_mem_ker_rowT (hA : CaseA alg M) (hf : DiagWitness M f)
    {c : {t // t ∈ Om M} → F} (hc : c ∈ LinearMap.ker (lSum hA hf)) (hc0 : c ≠ 0) :
    zSum hf c ≠ 0 ∧ zSum hf c ∈ LinearMap.ker (rowT hA hf) := by
  refine ⟨fun h => hc0 (zSum_injective hA hf (h.trans (map_zero _).symm)), ?_⟩
  rw [LinearMap.mem_ker, ← LinearMap.comp_apply, ← lSum_eq]
  exact hc

/-- **G2b.** `T` is singular. -/
theorem ker_rowT_ne_bot (hA : CaseA alg M) (hf : DiagWitness M f) :
    LinearMap.ker (rowT hA hf) ≠ ⊥ := by
  obtain ⟨c, hc, hc0⟩ := Submodule.exists_mem_ne_zero_of_ne_bot (show
    LinearMap.ker (lSum hA hf) ≠ ⊥ by
      intro h
      have := finrank_ker_lSum hA hf
      rw [h, finrank_bot] at this
      exact zero_ne_one this)
  obtain ⟨h0, hk⟩ := zSum_mem_ker_rowT hA hf hc hc0
  intro hT
  rw [hT, Submodule.mem_bot] at hk
  exact h0 hk

/-- **Item 18 (`global_ranks`), G1 and G2.** The `l_L` span `𝒜`, `dim 𝒜 = 9`; the classes
`[b_L ⊗ q_L]` and `[a_L ⊗ p_L]` each form a basis of `E / V` (G2a, package F′); the `q_L` span a
seven-dimensional space; the ten `z_L` are independent; and `T` is singular. -/
theorem global_ranks (hA : CaseA alg M) (hf : DiagWitness M f) :
    LinearMap.range (lSum hA hf) = Alt F ∧ finrank F (Alt F) = 9 ∧
      (LinearIndependent F (fun t : {t // t ∈ Om M} => (rowSpace F).mkQ (bq M f t.1)) ∧
        Submodule.span F
          (Set.range fun t : {t // t ∈ Om M} => (rowSpace F).mkQ (bq M f t.1)) = ⊤) ∧
      (LinearIndependent F (fun t : {t // t ∈ Om M} => (rowSpace F).mkQ (ap M f t.1)) ∧
        Submodule.span F
          (Set.range fun t : {t // t ∈ Om M} => (rowSpace F).mkQ (ap M f t.1)) = ⊤) ∧
      finrank F (LinearMap.range (qSum M f)) = 7 ∧ Function.Injective (zSum hf) ∧
      LinearMap.ker (rowT hA hf) ≠ ⊥ :=
  ⟨(range_lSum hA hf).1, (range_lSum hA hf).2, (quot_basis hA hf).1, (quot_basis hA hf).2.1,
    finrank_range_qSum hA hf, zSum_injective hA hf, ker_rowT_ne_bot hA hf⟩

end CharTwo

end Nine

#print axioms diagMap_apply
#print axioms mem_Alt
#print axioms altCoord_apply
#print axioms eq_zero_of_altCoord
#print axioms finrank_Alt_le
#print axioms mem_AQ
#print axioms tens_mem_AQ
#print axioms AQmap_injective
#print axioms range_AQmap
#print axioms finrank_AQ
#print axioms zSum_apply
#print axioms qSum_apply
#print axioms range_qSum
#print axioms zRow_slice
#print axioms ap_slice
#print axioms lSum_apply
#print axioms lSum_eq
#print axioms rowT_zRow_mem_Alt
#print axioms altCoord_rowT_zRow
#print axioms range_altCoord_lSum
#print axioms range_lSum
#print axioms finrank_range_lSum
#print axioms map_AQ_quotMap
#print axioms finrank_AQ_inf
#print axioms map_range_zSum_le
#print axioms finrank_range_qSum
#print axioms eq_zero_of_mem_pairSp
#print axioms zSum_injective
#print axioms finrank_range_zSum
#print axioms finrank_ker_lSum
#print axioms zSum_mem_ker_rowT
#print axioms ker_rowT_ne_bot
#print axioms global_ranks

end YangBounds.Rigid
