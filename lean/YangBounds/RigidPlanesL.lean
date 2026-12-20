module

public import YangBounds.RigidOrbitK

@[expose] public section

set_option linter.unusedSimpArgs false

/-! # Profile A for ⟨3,2,9⟩: the geometry of the two exceptions (items 25–27, §4.1)

Notation as in packages A–K: `F = RatFunc k` (characteristic two), `V = rowSpace F`, `X P` the
block over a point `P` (`P₀ = 1`), `X_L` the block sum over the points of the line `L`,
`excSet = {E₁, E₂}` the two nondefective exceptions and `P` the singular point (package J),
`V∞ = ker π₀`, `k₀` a generator of `D` with `ρk = 3` (package K).

* **Item 25** (`exception_planes`, `exception_proj`): `X_{E₁} ⊓ X_{E₂} = X P`,
  `dim (X_{E₁} ⊔ X_{E₂}) = 14`, the blocks off both exceptions (`outerPts`, their sum `outerSp`)
  have total dimension `3` and `X_{E₁} ⊔ X_{E₂}` and `outerSp` are complements. For each
  exception `E`: `ker π_{n_E} = X_E`, and the block projection `V∞ → X_E` (`projFromInfinity`)
  is bijective: `π_{n_E} = π₀ ∘ A_{n_E}` and `A_{n_E}` is invertible on the blocks off `E`.
* **Item 26** (`marks_on_each`, `lead_outside`): the far vector `w_L = δ_L² ⊗ ν_L ∈ U_L ∩ V∞`
  of a regular line (`δ_L = b_L − b_{L,0} a_L`) projects nontrivially to `X_E`, so every regular
  line is marked on each exception, and it has a marked point off both exceptions. For every
  line `L ∉ excSet` of `Ω`: `n_E(a_L) ≠ 0`. For a regular line, `a_L ∈ E` would make `a_L` a
  marked point and put `U_L` into one block; for a defective line, `D⁺ = ⟨k₀, T k₀, N k₀⟩` would
  lie in `X_E ∩ V∞`, which has dimension at most `2` (`finrank_ker_piRow_inf_Vinf_le`).
* **Item 27** (`mixed_projection`): `crossCoeff n₁ n₂ u = (∑ᵢⱼ n₁ᵢ n₂ⱼ u_{ijl})_l`, the
  coefficient of the mixed tensor in the basis adapted to `E₁ ∩ E₂ = P` (it is `q₁ q₂ g` on
  `Q² ⊗ g`). It is onto `B₀ = F³`, its kernel is `X_{E₁} ⊔ X_{E₂}`, it is injective on `outerSp`,
  maps `X Q` onto `G Q` for every outer point, and the outer `G Q` form a direct decomposition
  of `B₀`. -/

noncomputable section

namespace YangBounds.Rigid

open S4BedingterAusschluss K327 Fam Fam3 Module
open Slope Slope.Brent
open Matrix

universe u

local notation "J" => S4BedingterAusschluss.Jspace
local notation "H" => S8.f0N

/-! ## Generic linear algebra -/

section Generic

variable {K : Type u} [Field K]

/-- The meet of two sums over an independent family is the sum over the intersection. -/
theorem biSup_inf_biSup {ι E : Type*} [DecidableEq ι] [AddCommGroup E] [Module K E]
    [FiniteDimensional K E] {X : ι → Submodule K E} (hX : iSupIndep X) (s t : Finset ι) :
    (⨆ i ∈ s, X i) ⊓ (⨆ i ∈ t, X i) = ⨆ i ∈ s ∩ t, X i := by
  symm
  refine Submodule.eq_of_le_of_finrank_eq
    (le_inf (biSup_mono fun i hi => (Finset.mem_inter.mp hi).1)
      (biSup_mono fun i hi => (Finset.mem_inter.mp hi).2)) ?_
  have h1 := Submodule.finrank_sup_add_finrank_inf_eq (⨆ i ∈ s, X i) (⨆ i ∈ t, X i)
  have hu : (⨆ i ∈ s, X i) ⊔ (⨆ i ∈ t, X i) = ⨆ i ∈ s ∪ t, X i := Finset.iSup_union.symm
  rw [hu, finrank_biSup_eq_sum hX, finrank_biSup_eq_sum hX, finrank_biSup_eq_sum hX] at h1
  rw [finrank_biSup_eq_sum hX]
  have h2 := Finset.sum_union_inter (s₁ := s) (s₂ := t) (f := fun i => finrank K (X i))
  omega

/-- For independent `a`, `b` there is `x` with `a ⬝ᵥ x = 1` and `b ⬝ᵥ x = 0`. -/
theorem exists_dot_one_zero {a b : Fin 3 → K} (h : crossProduct a b ≠ 0) :
    ∃ x : Fin 3 → K, a ⬝ᵥ x = 1 ∧ b ⬝ᵥ x = 0 := by
  obtain ⟨i, hi⟩ : ∃ i, crossProduct a b i ≠ 0 := by
    by_contra hno
    push Not at hno
    exact h (funext hno)
  refine ⟨(crossProduct a b i)⁻¹ • crossProduct b (Pi.single i 1), ?_, ?_⟩
  · rw [dotProduct_smul, triple_product_permutation, triple_product_permutation,
      single_dotProduct, one_mul, smul_eq_mul, inv_mul_cancel₀ hi]
  · rw [dotProduct_smul, dot_self_cross, smul_zero]

/-- **The far plane of a line.** If `n` is not proportional to `e₀`, then the row tensors whose
first factor is killed by `n` and by `e₀` have the form `δ² ⊗ g` with `δ = n × e₀` and
`δ^[2] ⬝ g = 0`; their dimension is at most `2`. -/
theorem finrank_ker_piRow_inf_Vinf_le {n : Fin 3 → K}
    (hn : crossProduct n (Pi.single 0 1) ≠ 0) :
    finrank K ↥(LinearMap.ker (piRow n) ⊓ Vinf K) ≤ 2 := by
  set δ := crossProduct n (Pi.single 0 1) with hδ
  obtain ⟨i₀, hi₀⟩ : ∃ i, δ i ≠ 0 := by
    by_contra hno
    push Not at hno
    exact hn (funext hno)
  set S := LinearMap.ker (piRow n) ⊓ Vinf K with hS
  -- the columns are multiples of `δ`
  have hcol : ∀ u ∈ S, ∀ i j l, (u : Ten3 K) i j l * δ i₀ = δ i * (u : Ten3 K) i₀ j l := by
    intro u hu i j l
    obtain ⟨h1, h2⟩ := Submodule.mem_inf.mp hu
    have e1 : n ⬝ᵥ (fun i => (u : Ten3 K) i j l) = 0 := by
      have := congrFun (congrFun (LinearMap.mem_ker.mp h1) j) l
      rw [piRow_apply, contr_apply] at this
      simpa [dotProduct] using this
    have e2 : (Pi.single 0 1 : Fin 3 → K) ⬝ᵥ (fun i => (u : Ten3 K) i j l) = 0 := by
      have := congrFun (congrFun (mem_Vinf.mp h2) j) l
      rw [pi0_apply] at this
      rw [single_dotProduct, one_mul]
      exact this
    obtain ⟨c, hc⟩ := eq_smul_cross_of_dot n (Pi.single 0 1) _ hn e1 e2
    have hi := congrFun hc i
    have hi0 := congrFun hc i₀
    simp only [Pi.smul_apply, smul_eq_mul] at hi hi0
    rw [hi, hi0]
    ring
  have hform : ∀ u ∈ S, ∀ i j l,
      (u : Ten3 K) i j l * (δ i₀ * δ i₀) = δ i * δ j * (u : Ten3 K) i₀ i₀ l := by
    intro u hu i j l
    have hsym := (mem_rowSpace.mp u.2).1
    have a1 := hcol u hu i j l
    have a2 := hcol u hu j i₀ l
    rw [hsym j i₀ l] at a2
    calc (u : Ten3 K) i j l * (δ i₀ * δ i₀) = ((u : Ten3 K) i j l * δ i₀) * δ i₀ := by ring
      _ = δ i * ((u : Ten3 K) i₀ j l * δ i₀) := by rw [a1]; ring
      _ = δ i * δ j * (u : Ten3 K) i₀ i₀ l := by rw [a2]; ring
  -- the map `u ↦ (u_{i₀ i₀ l})_l`
  let Φ : rowSpace K →ₗ[K] (Fin 3 → K) :=
    { toFun := fun u l => (u : Ten3 K) i₀ i₀ l
      map_add' := fun u v => rfl
      map_smul' := fun c u => rfl }
  have hΦ : ∀ u, Φ u = fun l => (u : Ten3 K) i₀ i₀ l := fun u => rfl
  have hd0 : δ i₀ * δ i₀ ≠ 0 := mul_ne_zero hi₀ hi₀
  have hker : S ⊓ LinearMap.ker Φ = ⊥ := by
    rw [Submodule.eq_bot_iff]
    intro u hu
    obtain ⟨huS, hu0⟩ := Submodule.mem_inf.mp hu
    rw [LinearMap.mem_ker, hΦ] at hu0
    apply Subtype.ext
    funext i j l
    have h := hform u huS i j l
    rw [show (u : Ten3 K) i₀ i₀ l = 0 from congrFun hu0 l, mul_zero] at h
    simpa [hd0] using h
  have hmap : S.map Φ ≤ LinearMap.ker (dotL (sqVec δ)) := by
    rintro _ ⟨u, huS, rfl⟩
    rw [LinearMap.mem_ker]
    change sqVec δ ⬝ᵥ Φ u = 0
    have ht := (mem_rowSpace.mp u.2).2
    have e0 := hform u huS 0 0 0
    have e1 := hform u huS 1 1 1
    have e2 := hform u huS 2 2 2
    have key : (sqVec δ ⬝ᵥ Φ u) = ((u : Ten3 K) 0 0 0 + (u : Ten3 K) 1 1 1 + (u : Ten3 K) 2 2 2) *
        (δ i₀ * δ i₀) := by
      rw [hΦ]
      simp only [dotProduct, Fin.sum_univ_three, sqVec, Pi.mul_apply]
      linear_combination -e0 - e1 - e2
    rw [key, ht, zero_mul]
  have hrn := finrank_inf_ker_add_map S Φ
  rw [hker, finrank_bot] at hrn
  have hle := Submodule.finrank_mono hmap
  have hsq : sqVec δ ≠ 0 := sqVec_ne_zero hn
  rw [finrank_ker_dotL' hsq] at hle
  omega

/-! ### The mixed coefficient -/

/-- `crossCoeff n₁ n₂ u = (∑ᵢⱼ n₁ᵢ n₂ⱼ u_{ijl})_l`. On `Q² ⊗ g` it is `n₁(Q) n₂(Q) g`. -/
def crossCoeff (n₁ n₂ : Fin 3 → K) : rowSpace K →ₗ[K] (Fin 3 → K) where
  toFun u := fun l => ∑ i, ∑ j, n₁ i * n₂ j * (u : Ten3 K) i j l
  map_add' u v := by
    funext l
    simp only [Submodule.coe_add, Pi.add_apply, mul_add, Finset.sum_add_distrib]
  map_smul' c u := by
    funext l
    simp only [Submodule.coe_smul, Pi.smul_apply, smul_eq_mul, RingHom.id_apply, Finset.mul_sum]
    exact Finset.sum_congr rfl fun i _ => Finset.sum_congr rfl fun j _ => by ring

theorem crossCoeff_apply (n₁ n₂ : Fin 3 → K) (u : rowSpace K) (l : Fin 3) :
    crossCoeff n₁ n₂ u l = ∑ i, ∑ j, n₁ i * n₂ j * (u : Ten3 K) i j l := rfl

/-- `crossCoeff` factors through `π_{n₁}`. -/
theorem crossCoeff_eq_piRow_left (n₁ n₂ : Fin 3 → K) (u : rowSpace K) (l : Fin 3) :
    crossCoeff n₁ n₂ u l = ∑ j, n₂ j * piRow n₁ u j l := by
  rw [crossCoeff_apply, Finset.sum_comm]
  refine Finset.sum_congr rfl fun j _ => ?_
  rw [piRow_apply, contr_apply, Finset.mul_sum]
  exact Finset.sum_congr rfl fun i _ => by ring

/-- `crossCoeff` factors through `π_{n₂}` (symmetry of the row tensors). -/
theorem crossCoeff_eq_piRow_right (n₁ n₂ : Fin 3 → K) (u : rowSpace K) (l : Fin 3) :
    crossCoeff n₁ n₂ u l = ∑ i, n₁ i * piRow n₂ u i l := by
  have hsym := (mem_rowSpace.mp u.2).1
  rw [crossCoeff_apply]
  refine Finset.sum_congr rfl fun i _ => ?_
  rw [piRow_apply, contr_apply, Finset.mul_sum]
  exact Finset.sum_congr rfl fun j _ => by rw [hsym i j l]; ring

theorem ker_piRow_le_ker_crossCoeff_left (n₁ n₂ : Fin 3 → K) :
    LinearMap.ker (piRow n₁) ≤ LinearMap.ker (crossCoeff n₁ n₂) := by
  intro u hu
  rw [LinearMap.mem_ker] at hu ⊢
  funext l
  rw [crossCoeff_eq_piRow_left, hu]
  simp

theorem ker_piRow_le_ker_crossCoeff_right (n₁ n₂ : Fin 3 → K) :
    LinearMap.ker (piRow n₂) ≤ LinearMap.ker (crossCoeff n₁ n₂) := by
  intro u hu
  rw [LinearMap.mem_ker] at hu ⊢
  funext l
  rw [crossCoeff_eq_piRow_right, hu]
  simp

/-- `crossCoeff (Q² ⊗ g) = n₁(Q) n₂(Q) g`. -/
theorem crossCoeff_of_coe (n₁ n₂ : Fin 3 → K) {u : rowSpace K} {Q g : Fin 3 → K}
    (h : (u : Ten3 K) = pureSq Q g) :
    crossCoeff n₁ n₂ u = ((n₁ ⬝ᵥ Q) * (n₂ ⬝ᵥ Q)) • g := by
  funext l
  rw [crossCoeff_apply, h]
  simp only [pureSq_apply, Pi.smul_apply, smul_eq_mul, dotProduct, Fin.sum_univ_three]
  ring

/-- `crossCoeff ((x y + y x) ⊗ g) = (n₁(x) n₂(y) + n₁(y) n₂(x)) g`. -/
theorem crossCoeff_of_symT (n₁ n₂ : Fin 3 → K) {u : rowSpace K} {x y g : Fin 3 → K}
    (h : (u : Ten3 K) = sym3 (symT x y) g) :
    crossCoeff n₁ n₂ u = ((n₁ ⬝ᵥ x) * (n₂ ⬝ᵥ y) + (n₁ ⬝ᵥ y) * (n₂ ⬝ᵥ x)) • g := by
  funext l
  rw [crossCoeff_apply, h]
  simp only [sym3_apply, symT, Pi.add_apply, tens2_apply, Pi.smul_apply, smul_eq_mul, dotProduct,
    Fin.sum_univ_three]
  ring

/-- In characteristic two, `crossCoeff n₁ n₂` is onto for independent `n₁`, `n₂`. -/
theorem crossCoeff_surjective (hTwo : (2 : K) = 0) {n₁ n₂ : Fin 3 → K}
    (h : crossProduct n₁ n₂ ≠ 0) : Function.Surjective (crossCoeff n₁ n₂) := by
  obtain ⟨x, hx1, hx2⟩ := exists_dot_one_zero h
  have h' : crossProduct n₂ n₁ ≠ 0 := by
    rw [← cross_anticomm]
    exact neg_ne_zero.mpr h
  obtain ⟨y, hy2, hy1⟩ := exists_dot_one_zero h'
  intro g
  refine ⟨⟨sym3 (symT x y) g, sym3_symT_mem hTwo x y g⟩, ?_⟩
  rw [crossCoeff_of_symT n₁ n₂ rfl, hx1, hx2, hy1, hy2]
  simp

end Generic

/-! ## The two exceptions -/

section Nine

variable {k : Type u} [Field k]
variable {alg : BilinearAlgorithm k 3 2 9 44} {M : BilinearAlgorithm (RatFunc k) 3 2 9 44}

local notation "F" => RatFunc k

variable {f : Fin 3 → H M}

/-- The far direction `δ_L = b_L − b_{L,0} a_L` of the line of `t` (`δ₀ = 0` for `a₀ = 1`). -/
def farDir (M : BilinearAlgorithm (RatFunc k) 3 2 9 44) (t : Fin 44) : Fin 3 → F :=
  bPt M t - (bPt M t 0) • aPt M t

section CharTwo

variable [CharP k 2]

/-- The sum of all blocks is `V`. -/
theorem biSup_Ypts_eq_top (hA : CaseA alg M) (hf : DiagWitness M f) :
    (⨆ P ∈ Ypts M, Xblk M f P) = ⊤ := by
  rw [eq_top_iff, ← iSup_Xblk hA hf]
  exact iSup_le fun P => le_iSup₂_of_le P.1 P.2 le_rfl

open Classical in
theorem sum_finrank_Xblk (hA : CaseA alg M) (hf : DiagWitness M f) :
    ∑ P ∈ Ypts M, finrank F (Xblk M f P) = 17 := by
  rw [← finrank_biSup_eq_sum (iSupIndep_Xblk' hA hf), biSup_Ypts_eq_top hA hf, finrank_top,
    finrank_rowSpace]

open Classical in
/-- The block points off both exceptions. -/
def outerPts (hA : CaseA alg M) (hf : DiagWitness M f) : Finset (Fin 3 → F) :=
  (Ypts M).filter fun Q => ∀ E ∈ excSet hA hf, ¬ OnL M E Q

/-- The sum of the outer blocks. -/
def outerSp (hA : CaseA alg M) (hf : DiagWitness M f) : Submodule F (rowSpace F) :=
  ⨆ Q ∈ outerPts hA hf, Xblk M f Q

theorem mem_outerPts (hA : CaseA alg M) (hf : DiagWitness M f) {Q : Fin 3 → F} :
    Q ∈ outerPts hA hf ↔ Q ∈ Ypts M ∧ ∀ E ∈ excSet hA hf, ¬ OnL M E Q := by
  classical
  simp [outerPts]

theorem excSet_subset (hA : CaseA alg M) (hf : DiagWitness M f) {E : Fin 44}
    (hE : E ∈ excSet hA hf) : E ∈ Om M :=
  ((mem_excSet hA hf).mp hE).1

theorem mem_outerPts_pair (hA : CaseA alg M) (hf : DiagWitness M f) {E₁ E₂ : Fin 44}
    (h₁ : E₁ ∈ excSet hA hf) (h₂ : E₂ ∈ excSet hA hf) (h12 : E₁ ≠ E₂) {Q : Fin 3 → F} :
    Q ∈ outerPts hA hf ↔ Q ∈ Ypts M ∧ ¬ OnL M E₁ Q ∧ ¬ OnL M E₂ Q := by
  rw [mem_outerPts, excSet_eq_pair hA hf h12 ((mem_excSet hA hf).mp h₁)
    ((mem_excSet hA hf).mp h₂)]
  simp

/-- Regular and exceptional lines are different. -/
theorem regular_ne_exc (hA : CaseA alg M) (hf : DiagWitness M f) {t E : Fin 44}
    (hreg : Regular hA hf t) (hE : E ∈ excSet hA hf) : t ≠ E := by
  rintro rfl
  have h1 := hreg.2.2.2.2
  have h2 := ((mem_excSet hA hf).mp hE).2.2
  omega

open Classical in
/-- `E₁ ∩ E₂ = {P}` among the block points. -/
theorem ptsL_inter_eq (hA : CaseA alg M) (hf : DiagWitness M f) {E₁ E₂ : Fin 44}
    (h₁ : E₁ ∈ excSet hA hf) (h₂ : E₂ ∈ excSet hA hf) (h12 : E₁ ≠ E₂) {P : Fin 3 → F}
    (hP : Singular hA hf P) : ptsL M E₁ ∩ ptsL M E₂ = {P} := by
  have hY := mem_Ypts_of_singular hA hf hP
  have o₁ := (onL_singular_iff hA hf hP (excSet_subset hA hf h₁)).mpr h₁
  have o₂ := (onL_singular_iff hA hf hP (excSet_subset hA hf h₂)).mpr h₂
  refine Finset.eq_singleton_iff_unique_mem.mpr ⟨?_, fun Q hQ => ?_⟩
  · rw [Finset.mem_inter, mem_ptsL, mem_ptsL]
    exact ⟨⟨hY, o₁⟩, ⟨hY, o₂⟩⟩
  · rw [Finset.mem_inter, mem_ptsL, mem_ptsL] at hQ
    by_contra hne
    exact two_lines_two_points hA hf (excSet_subset hA hf h₁) (excSet_subset hA hf h₂) h12
      hQ.1.1 hY hne hQ.1.2 o₁ hQ.2.2 o₂

omit [CharP k 2] in
open Classical in
theorem filter_on_pair (E₁ E₂ : Fin 44) :
    (Ypts M).filter (fun Q => OnL M E₁ Q ∨ OnL M E₂ Q) = ptsL M E₁ ∪ ptsL M E₂ := by
  ext Q
  simp only [Finset.mem_filter, Finset.mem_union, mem_ptsL]
  tauto

open Classical in
theorem filter_off_pair (hA : CaseA alg M) (hf : DiagWitness M f) {E₁ E₂ : Fin 44}
    (h₁ : E₁ ∈ excSet hA hf) (h₂ : E₂ ∈ excSet hA hf) (h12 : E₁ ≠ E₂) :
    (Ypts M).filter (fun Q => ¬ (OnL M E₁ Q ∨ OnL M E₂ Q)) = outerPts hA hf := by
  ext Q
  rw [Finset.mem_filter, mem_outerPts_pair hA hf h₁ h₂ h12]
  tauto

/-! ### Item 25 -/

/-- `X_{E₁} ⊔ X_{E₂}` and the outer blocks are complements. -/
theorem isCompl_outerSp (hA : CaseA alg M) (hf : DiagWitness M f) {E₁ E₂ : Fin 44}
    (h₁ : E₁ ∈ excSet hA hf) (h₂ : E₂ ∈ excSet hA hf) (h12 : E₁ ≠ E₂) :
    IsCompl (XL M f E₁ ⊔ XL M f E₂) (outerSp hA hf) := by
  classical
  have hU : XL M f E₁ ⊔ XL M f E₂ = ⨆ P ∈ ptsL M E₁ ∪ ptsL M E₂, Xblk M f P :=
    Finset.iSup_union.symm
  have hempty : (ptsL M E₁ ∪ ptsL M E₂) ∩ outerPts hA hf = ∅ := by
    rw [Finset.eq_empty_iff_forall_notMem]
    intro Q hQ
    rw [Finset.mem_inter, Finset.mem_union, mem_ptsL, mem_ptsL,
      mem_outerPts_pair hA hf h₁ h₂ h12] at hQ
    tauto
  have hall : (ptsL M E₁ ∪ ptsL M E₂) ∪ outerPts hA hf = Ypts M := by
    rw [← filter_on_pair (M := M), ← filter_off_pair hA hf h₁ h₂ h12,
      Finset.filter_union_filter_not_eq]
  constructor
  · rw [disjoint_iff, hU, outerSp, biSup_inf_biSup (iSupIndep_Xblk' hA hf), hempty]
    simp
  · rw [codisjoint_iff, hU, outerSp, ← Finset.iSup_union, hall, biSup_Ypts_eq_top hA hf]

/-- **Item 25 (`exception_planes`).** `X_{E₁} ⊓ X_{E₂} = X P`, `dim (X_{E₁} ⊔ X_{E₂}) = 14`, and
the outer blocks have total dimension `3`. -/
theorem exception_planes (hA : CaseA alg M) (hf : DiagWitness M f) {E₁ E₂ : Fin 44}
    (h₁ : E₁ ∈ excSet hA hf) (h₂ : E₂ ∈ excSet hA hf) (h12 : E₁ ≠ E₂) {P : Fin 3 → F}
    (hP : Singular hA hf P) :
    XL M f E₁ ⊓ XL M f E₂ = Xblk M f P ∧ finrank F ↥(XL M f E₁ ⊔ XL M f E₂) = 14 ∧
      finrank F (outerSp hA hf) = 3 := by
  classical
  have hinf : XL M f E₁ ⊓ XL M f E₂ = Xblk M f P := by
    rw [XL, XL, biSup_inf_biSup (iSupIndep_Xblk' hA hf), ptsL_inter_eq hA hf h₁ h₂ h12 hP,
      Finset.iSup_singleton]
  have h14 : finrank F ↥(XL M f E₁ ⊔ XL M f E₂) = 14 := by
    have h := Submodule.finrank_sup_add_finrank_inf_eq (XL M f E₁) (XL M f E₂)
    rw [hinf, (singular_dims hA hf hP).1,
      finrank_XL_of_exceptional hA hf ((mem_excSet hA hf).mp h₁),
      finrank_XL_of_exceptional hA hf ((mem_excSet hA hf).mp h₂)] at h
    omega
  refine ⟨hinf, h14, ?_⟩
  have h := Submodule.finrank_add_eq_of_isCompl (isCompl_outerSp hA hf h₁ h₂ h12)
  rw [h14, finrank_rowSpace] at h
  omega

/-! ### The block projection onto `X_E` -/

open Classical in
/-- The projection of `V` onto `X_E` along the other blocks. -/
def xlProj (hA : CaseA alg M) (hf : DiagWitness M f) (E : Fin 44) : Module.End F (rowSpace F) :=
  ∑ P ∈ ptsL M E, blkProj hA hf P

open Classical in
theorem xlProj_of_mem_Xblk (hA : CaseA alg M) (hf : DiagWitness M f) (E : Fin 44)
    {Q : Fin 3 → F} (hQ : Q ∈ Ypts M) {x : rowSpace F} (hx : x ∈ Xblk M f Q) :
    xlProj hA hf E x = if OnL M E Q then x else 0 := by
  rw [xlProj, LinearMap.sum_apply]
  rw [Finset.sum_congr rfl fun P _ => blkProj_of_mem hA hf P hQ hx, Finset.sum_ite_eq]
  simp [mem_ptsL, hQ]

theorem xlProj_mem (hA : CaseA alg M) (hf : DiagWitness M f) (E : Fin 44) (x : rowSpace F) :
    xlProj hA hf E x ∈ XL M f E := by
  rw [xlProj, LinearMap.sum_apply]
  exact Submodule.sum_mem _ fun P hP => Xblk_le_XL hP (blkProj_mem hA hf P x)

theorem xlProj_of_mem_XL (hA : CaseA alg M) (hf : DiagWitness M f) (E : Fin 44)
    {x : rowSpace F} (hx : x ∈ XL M f E) : xlProj hA hf E x = x := by
  have hle : XL M f E ≤ LinearMap.ker (xlProj hA hf E - LinearMap.id) := by
    refine iSup₂_le fun P hP y hy => ?_
    obtain ⟨hPY, hon⟩ := mem_ptsL.mp hP
    rw [LinearMap.mem_ker, LinearMap.sub_apply, xlProj_of_mem_Xblk hA hf E hPY hy,
      LinearMap.id_apply]
    simp [hon]
  have h := hle hx
  rwa [LinearMap.mem_ker, LinearMap.sub_apply, LinearMap.id_apply, sub_eq_zero] at h

/-- The block projection `V∞ → X_E`. -/
def projFromInfinity (hA : CaseA alg M) (hf : DiagWitness M f) (E : Fin 44) :
    Vinf F →ₗ[F] XL M f E :=
  ((xlProj hA hf E).comp (Vinf F).subtype).codRestrict (XL M f E) fun x =>
    xlProj_mem hA hf E x

theorem projFromInfinity_coe (hA : CaseA alg M) (hf : DiagWitness M f) (E : Fin 44)
    (x : Vinf F) : (projFromInfinity hA hf E x : rowSpace F) = xlProj hA hf E x := rfl

open Classical in
/-- `A_{n_E}⁻¹` on the blocks off `E`, `0` on the blocks of `E`. -/
def invOff (hA : CaseA alg M) (hf : DiagWitness M f) (E : Fin 44) : Module.End F (rowSpace F) :=
  blockScalar (isInternal_Xblk hA hf) fun P : Ypts M =>
    if OnL M E P.1 then 0 else (normal M E ⬝ᵥ P.1)⁻¹

open Classical in
theorem invOff_of_mem (hA : CaseA alg M) (hf : DiagWitness M f) (E : Fin 44) {Q : Fin 3 → F}
    (hQ : Q ∈ Ypts M) {x : rowSpace F} (hx : x ∈ Xblk M f Q) :
    invOff hA hf E x = (if OnL M E Q then 0 else (normal M E ⬝ᵥ Q)⁻¹) • x :=
  blockScalar_of_mem (X := fun P : Ypts M => Xblk M f P.1) (isInternal_Xblk hA hf) _
    (i := ⟨Q, hQ⟩) hx

/-- `A_{n_E} ∘ invOff E = 1 − xlProj E`. -/
theorem blockOp_invOff (hA : CaseA alg M) (hf : DiagWitness M f) (E : Fin 44) (x : rowSpace F) :
    blockOp hA hf (normal M E) (invOff hA hf E x) = x - xlProj hA hf E x := by
  have e : blockOp hA hf (normal M E) ∘ₗ invOff hA hf E = LinearMap.id - xlProj hA hf E := by
    refine rowSpace_ext hA hf fun Q hQ y hy => ?_
    rw [LinearMap.comp_apply, invOff_of_mem hA hf E hQ hy, map_smul,
      blockOp_of_mem hA hf _ hQ hy, LinearMap.sub_apply, LinearMap.id_apply,
      xlProj_of_mem_Xblk hA hf E hQ hy]
    by_cases hon : OnL M E Q
    · simp [hon]
    · have hn : normal M E ⬝ᵥ Q ≠ 0 := hon
      simp [hon, smul_smul, inv_mul_cancel₀ hn]
  have h := LinearMap.congr_fun e x
  rwa [LinearMap.comp_apply, LinearMap.sub_apply, LinearMap.id_apply] at h

theorem xlProj_invOff (hA : CaseA alg M) (hf : DiagWitness M f) (E : Fin 44) (x : rowSpace F) :
    xlProj hA hf E (invOff hA hf E x) = 0 := by
  have e : xlProj hA hf E ∘ₗ invOff hA hf E = 0 := by
    refine rowSpace_ext hA hf fun Q hQ y hy => ?_
    rw [LinearMap.comp_apply, invOff_of_mem hA hf E hQ hy, map_smul,
      xlProj_of_mem_Xblk hA hf E hQ hy, LinearMap.zero_apply]
    by_cases hon : OnL M E Q <;> simp [hon]
  exact LinearMap.congr_fun e x

theorem eq_zero_of_xlProj (hA : CaseA alg M) (hf : DiagWitness M f) {E : Fin 44}
    (hE : E ∈ excSet hA hf) {x : rowSpace F} (hx : x ∈ Vinf F) (hx0 : xlProj hA hf E x = 0) :
    x = 0 := by
  have hy : invOff hA hf E x ∈ XL M f E := by
    rw [XL_eq_planeSpace hA hf hE, planeSpace, LinearMap.mem_ker, piRow_eq_pi0_comp hA hf,
      LinearMap.comp_apply, blockOp_invOff, hx0, sub_zero]
    exact mem_Vinf.mp hx
  have hy0 : invOff hA hf E x = 0 := by
    rw [← xlProj_of_mem_XL hA hf E hy]
    exact xlProj_invOff hA hf E x
  have e := blockOp_invOff hA hf E x
  rw [hy0, map_zero, hx0, sub_zero] at e
  exact e.symm

theorem projFromInfinity_injective (hA : CaseA alg M) (hf : DiagWitness M f) {E : Fin 44}
    (hE : E ∈ excSet hA hf) : Function.Injective (projFromInfinity hA hf E) := by
  rintro ⟨a, ha⟩ ⟨b, hb⟩ hab
  have h1 := congrArg Subtype.val hab
  rw [projFromInfinity_coe, projFromInfinity_coe] at h1
  have h2 : a - b = 0 := eq_zero_of_xlProj hA hf hE (Submodule.sub_mem _ ha hb)
    (by rw [map_sub]; exact sub_eq_zero.mpr h1)
  exact Subtype.ext (sub_eq_zero.mp h2)

/-- **Item 25 (`exception_proj`).** `ker π_{n_E} = X_E`, and the block projection `V∞ → X_E` is
bijective. -/
theorem exception_proj (hA : CaseA alg M) (hf : DiagWitness M f) {E : Fin 44}
    (hE : E ∈ excSet hA hf) :
    LinearMap.ker (piRow (normal M E)) = XL M f E ∧
      Function.Bijective (projFromInfinity hA hf E) := by
  refine ⟨(XL_eq_planeSpace hA hf hE).symm, ?_⟩
  have hinj := projFromInfinity_injective hA hf hE
  refine ⟨hinj, ?_⟩
  set g : Vinf F →ₗ[F] rowSpace F := (xlProj hA hf E).comp (Vinf F).subtype with hg
  have ginj : Function.Injective g := fun a b hab =>
    hinj (Subtype.ext (by rw [projFromInfinity_coe, projFromInfinity_coe]; exact hab))
  have h1 : finrank F (LinearMap.range g) = finrank F (Vinf F) :=
    LinearMap.finrank_range_of_inj ginj
  have hle : LinearMap.range g ≤ XL M f E := by
    rintro _ ⟨x, rfl⟩
    exact xlProj_mem hA hf E x
  have heq : LinearMap.range g = XL M f E := Submodule.eq_of_le_of_finrank_eq hle (by
    rw [h1, finrank_Vinf, finrank_XL_of_exceptional hA hf ((mem_excSet hA hf).mp hE)])
  rintro ⟨y, hy⟩
  rw [← heq] at hy
  obtain ⟨x, hx⟩ := hy
  exact ⟨x, Subtype.ext (by rw [projFromInfinity_coe]; exact hx)⟩

/-! ### Item 26 -/

/-- The far vector `w_L = λ⁻¹ (N z − b₀ T z + b₀² z)` of the line of `t`. -/
def farVec (hA : CaseA alg M) (hf : DiagWitness M f) (t : Fin 44) : rowSpace F :=
  (lam hf t)⁻¹ • (rowN hA hf (zRow hf t) - (bPt M t 0) • rowT hA hf (zRow hf t) +
    (bPt M t 0 * bPt M t 0) • zRow hf t)

theorem farVec_coe (hA : CaseA alg M) (hf : DiagWitness M f) {t : Fin 44} (ht : t ∈ Om M) :
    (farVec hA hf t : Ten3 F) = sym3 (tens2 (farDir M t) (farDir M t)) (sqVec (normal M t)) := by
  have hl := lam_ne_zero hA hf ht
  funext i j l
  simp only [farVec, Submodule.coe_smul, Submodule.coe_add, Submodule.coe_sub, zRow_coe hf ht,
    rowT_zRow_coe hA hf ht, rowN_zRow_coe hA hf ht, Pi.smul_apply, Pi.add_apply, Pi.sub_apply,
    sym3_apply, symT, tens2_apply, smul_eq_mul, farDir]
  field_simp
  ring

theorem farVec_mem_UL (hA : CaseA alg M) (hf : DiagWitness M f) (t : Fin 44) :
    farVec hA hf t ∈ UL hA hf t := by
  have hz : zRow hf t ∈ UL hA hf t := Submodule.subset_span (Set.mem_insert _ _)
  have hT : rowT hA hf (zRow hf t) ∈ UL hA hf t :=
    Submodule.subset_span (Set.mem_insert_of_mem _ (Set.mem_insert _ _))
  have hN : rowN hA hf (zRow hf t) ∈ UL hA hf t :=
    Submodule.subset_span (Set.mem_insert_of_mem _ (Set.mem_insert_of_mem _ rfl))
  exact Submodule.smul_mem _ _
    (add_mem (sub_mem hN (Submodule.smul_mem _ _ hT)) (Submodule.smul_mem _ _ hz))

theorem farVec_mem_Vinf (hA : CaseA alg M) (hf : DiagWitness M f) {t : Fin 44} (ht : t ∈ Om M) :
    farVec hA hf t ∈ Vinf F := by
  rw [mem_Vinf]
  funext j l
  rw [pi0_apply, farVec_coe hA hf ht]
  simp [farDir, aPt_zero hA.scaled t]

omit [CharP k 2] in
theorem farDir_ne_zero (hA : CaseA alg M) {t : Fin 44} (ht : t ∈ Om M) : farDir M t ≠ 0 := by
  intro h
  have hb : bPt M t = (bPt M t 0) • aPt M t := sub_eq_zero.mp h
  apply normal_ne_zero M hA.scaled ht
  rw [normal, hb, map_smul, cross_self, smul_zero]

theorem farVec_ne_zero (hA : CaseA alg M) (hf : DiagWitness M f) {t : Fin 44} (ht : t ∈ Om M) :
    farVec hA hf t ≠ 0 := by
  obtain ⟨i, hi⟩ : ∃ i, farDir M t i ≠ 0 := by
    by_contra hno
    push Not at hno
    exact farDir_ne_zero hA ht (funext hno)
  have hν : sqVec (normal M t) ≠ 0 := sqVec_ne_zero (normal_ne_zero M hA.scaled ht)
  obtain ⟨l, hl⟩ : ∃ l, sqVec (normal M t) l ≠ 0 := by
    by_contra hno
    push Not at hno
    exact hν (funext hno)
  intro h0
  have e := congrFun (congrFun (congrFun (congrArg Subtype.val h0) i) i) l
  rw [farVec_coe hA hf ht, sym3_apply, tens2_apply] at e
  exact mul_ne_zero (mul_ne_zero hi hi) hl e

omit [CharP k 2] in
/-- The marked vectors of a line lie in the sum of its marked blocks. -/
theorem markSpan_le (t : Fin 44) : markSpan M f t ≤ ⨆ P ∈ markPts M f t, Xblk M f P := by
  rw [markSpan, Submodule.span_le]
  rintro x ⟨P, hP, hx⟩
  refine Submodule.mem_iSup_of_mem P (Submodule.mem_iSup_of_mem hP ?_)
  show (x : Ten3 F) ∈ Xsp M f P
  rw [hx]
  exact Submodule.mem_map.mpr ⟨_, (mem_markPts.mp hP).2, rfl⟩

/-- A block projection vanishes on a block sum not containing its point. -/
theorem blkProj_eq_zero_of_mem_biSup (hA : CaseA alg M) (hf : DiagWitness M f)
    (S : Finset (Fin 3 → F)) {Q : Fin 3 → F} (hQ : Q ∉ S) {x : rowSpace F}
    (hx : x ∈ ⨆ P ∈ S, Xblk M f P) : blkProj hA hf Q x = 0 := by
  have hle : (⨆ P ∈ S, Xblk M f P) ≤ LinearMap.ker (blkProj hA hf Q) := by
    refine iSup₂_le fun P hP y hy => ?_
    rw [LinearMap.mem_ker]
    by_cases hPY : P ∈ Ypts M
    · exact blkProj_other hA hf (P := Q) hPY (fun e : P = Q => hQ (e ▸ hP)) hy
    · rw [Xblk_eq_bot hPY, Submodule.mem_bot] at hy
      rw [hy, map_zero]
  exact hle hx

/-- **Item 26 (`marks_on_each`).** A regular line is marked on each exception. -/
theorem marks_on_each (hA : CaseA alg M) (hf : DiagWitness M f) {t : Fin 44}
    (hreg : Regular hA hf t) {E : Fin 44} (hE : E ∈ excSet hA hf) :
    ∃ P ∈ markPts M f t, OnL M E P := by
  obtain ⟨ht, -, -, hUL, -⟩ := hreg
  by_contra hno
  push Not at hno
  have hw : farVec hA hf t ∈ ⨆ P ∈ markPts M f t, Xblk M f P :=
    markSpan_le t (hUL ▸ farVec_mem_UL hA hf t)
  apply farVec_ne_zero hA hf ht
  refine eq_zero_of_xlProj hA hf hE (farVec_mem_Vinf hA hf ht) ?_
  rw [xlProj, LinearMap.sum_apply]
  exact Finset.sum_eq_zero fun P hP =>
    blkProj_eq_zero_of_mem_biSup hA hf _ (fun hm => hno P hm (mem_ptsL.mp hP).2) hw

omit [CharP k 2] in
/-- `a_L` lies on the line `L`. -/
theorem onL_aPt (t : Fin 44) : OnL M t (aPt M t) := by
  unfold OnL
  rw [normal, dotProduct_comm]
  exact dot_self_cross _ _

/-- Two points with `P₀ = 1` on two distinct lines of `Ω` coincide. -/
theorem eq_of_on_two (hA : CaseA alg M) (hf : DiagWitness M f) {t t' : Fin 44} (ht : t ∈ Om M)
    (ht' : t' ∈ Om M) (hne : t ≠ t') {P P' : Fin 3 → F} (hP0 : P 0 = 1) (hP0' : P' 0 = 1)
    (h₁ : OnL M t P) (h₂ : OnL M t P') (h₃ : OnL M t' P) (h₄ : OnL M t' P') : P = P' := by
  by_contra hPP
  have hc := cross_ne_zero_of_zero hP0 hP0' hPP
  unfold OnL at h₁ h₂ h₃ h₄
  rw [dotProduct_comm] at h₁ h₂ h₃ h₄
  obtain ⟨c, hc1⟩ := eq_smul_cross_of_dot P P' (normal M t) hc h₁ h₂
  obtain ⟨c', hc2⟩ := eq_smul_cross_of_dot P P' (normal M t') hc h₃ h₄
  exact normal_ne_smul hA hf ht ht' hne _
    (smul_of_two_smul hc1 hc2 (normal_ne_zero M hA.scaled ht'))

/-- **Item 26, regular lines.** `a_Λ` is off every exception: otherwise it is the marked point
of `Λ` on `E`, and `U_Λ` lies in one block of dimension at most `2`. -/
theorem regular_lead_off (hA : CaseA alg M) (hf : DiagWitness M f) {t : Fin 44}
    (hreg : Regular hA hf t) {E : Fin 44} (hE : E ∈ excSet hA hf) : ¬ OnL M E (aPt M t) := by
  intro hon
  have ht := hreg.1
  obtain ⟨P, hP, hPE⟩ := marks_on_each hA hf hreg hE
  have hPt := mem_markPts.mp hP
  have hPY := (mem_ptsL.mp hPt.1).1
  have hP0 := Ypts_zero hA.scaled hPY
  have hPa : P = aPt M t :=
    eq_of_on_two hA hf ht (excSet_subset hA hf hE) (regular_ne_exc hA hf hreg hE) hP0
      (aPt_zero hA.scaled t) (mem_ptsL.mp hPt.1).2 (onL_aPt t) hPE hon
  have hz : zRow hf t ∈ Xblk M f P := by
    show (zRow hf t : Ten3 F) ∈ Xsp M f P
    rw [zRow_coe hf ht, ← pureSq_eq_sym3, ← hPa]
    exact Submodule.smul_mem _ _ (Submodule.mem_map.mpr ⟨_, hPt.2, rfl⟩)
  have hle : UL hA hf t ≤ Xblk M f P := by
    rw [UL, Submodule.span_le]
    rintro x (rfl | rfl | rfl)
    · exact hz
    · exact (rowTN_mem_Xblk hA hf hP0 hz).1
    · exact (rowTN_mem_Xblk hA hf hP0 hz).2
  have h3 := Submodule.finrank_mono hle
  rw [finrank_UL hA hf ht, finrank_Xblk hf hP0] at h3
  have := (Gsp_props hA hf hPY).2.2
  omega

/-- Block operators commute. -/
theorem blockOp_blockOp (hA : CaseA alg M) (hf : DiagWitness M f) (n n' : Fin 3 → F)
    (x : rowSpace F) :
    blockOp hA hf n (blockOp hA hf n' x) = blockOp hA hf n' (blockOp hA hf n x) := by
  have e : blockOp hA hf n ∘ₗ blockOp hA hf n' = blockOp hA hf n' ∘ₗ blockOp hA hf n := by
    refine rowSpace_ext hA hf fun Q hQ y hy => ?_
    simp only [LinearMap.comp_apply, blockOp_of_mem hA hf n' hQ hy, blockOp_of_mem hA hf n hQ hy,
      map_smul, smul_smul, mul_comm]
  exact LinearMap.congr_fun e x

/-- `X_L` is stable under every block operator. -/
theorem blockOp_mem_XL (hA : CaseA alg M) (hf : DiagWitness M f) (n : Fin 3 → F) (E : Fin 44)
    {x : rowSpace F} (hx : x ∈ XL M f E) : blockOp hA hf n x ∈ XL M f E := by
  rw [← ker_blockOp_normal hA hf E] at hx ⊢
  rw [LinearMap.mem_ker] at hx ⊢
  rw [blockOp_blockOp, hx, map_zero]

/-- An exception is not the line at infinity: `n_E × e₀ ≠ 0` (it carries the singular block
point, which has `P₀ = 1`). -/
theorem cross_normal_single_ne_zero (hA : CaseA alg M) (hf : DiagWitness M f) {E : Fin 44}
    (hE : E ∈ excSet hA hf) : crossProduct (normal M E) (Pi.single 0 1) ≠ 0 := by
  obtain ⟨P, hP⟩ := exists_singular hA hf
  have hon := (onL_singular_iff hA hf hP (excSet_subset hA hf hE)).mpr hE
  have hP0 := Ypts_zero hA.scaled (mem_Ypts_of_singular hA hf hP)
  intro h
  have h1 := congrFun h 1
  have h2 := congrFun h 2
  simp [cross_apply] at h1 h2
  apply normal_ne_zero M hA.scaled (excSet_subset hA hf hE)
  unfold OnL at hon
  simp only [dotProduct, Fin.sum_univ_three, hP0, h1, h2] at hon
  funext i
  fin_cases i <;> simp_all

/-- `dim (X_E ∩ V∞) ≤ 2`. -/
theorem finrank_XL_inf_Vinf_le (hA : CaseA alg M) (hf : DiagWitness M f) {E : Fin 44}
    (hE : E ∈ excSet hA hf) : finrank F ↥(XL M f E ⊓ Vinf F) ≤ 2 := by
  rw [XL_eq_planeSpace hA hf hE, planeSpace]
  exact finrank_ker_piRow_inf_Vinf_le (cross_normal_single_ne_zero hA hf hE)

/-- **Item 26, defective lines.** `a_H` is off every exception: otherwise `z_H ∈ X_E`, so
`k₀ ∈ X_E` and `D⁺ ⊆ X_E ∩ V∞`, of dimension at most `2 < 3 = ρk`. -/
theorem defective_lead_off (hA : CaseA alg M) (hf : DiagWitness M f) {k₀ : rowSpace F}
    (hk : k₀ ≠ 0) (hD : Dsp (rowT hA hf) (rowN hA hf) = F ∙ k₀) {t : Fin 44} {s : F}
    (hs : G0At hA hf k₀ t s) (hs0 : s ≠ 0) {E : Fin 44} (hE : E ∈ excSet hA hf) :
    ¬ OnL M E (aPt M t) := by
  intro hon
  have hzE : zRow hf t ∈ XL M f E := by
    rw [XL_eq_planeSpace hA hf hE, planeSpace, LinearMap.mem_ker, piRow_apply]
    change contr (normal M E) (rowZ M f t) = 0
    rw [rowZ, contr_tens, hon, zero_smul]
  have hkE : k₀ ∈ XL M f E := by
    have h := blockOp_mem_XL hA hf (normal M t) E hzE
    rw [hs.1] at h
    exact (Submodule.smul_mem_iff _ hs0).mp h
  have hkD : k₀ ∈ Dsp (rowT hA hf) (rowN hA hf) := hD ▸ Submodule.mem_span_singleton_self k₀
  obtain ⟨d0, d1, d2⟩ := mem_Dsp.mp hkD
  have hle : Dplus hA hf k₀ ≤ XL M f E ⊓ Vinf F := by
    rw [Dplus, Submodule.span_le]
    rintro _ ⟨i, rfl⟩
    fin_cases i
    · exact ⟨hkE, mem_Vinf.mpr d0⟩
    · exact ⟨(rowTN_mem_XL hA hf E hkE).1, mem_Vinf.mpr d1⟩
    · exact ⟨(rowTN_mem_XL hA hf E hkE).2, mem_Vinf.mpr d2⟩
  have h3 := Submodule.finrank_mono hle
  have hrho := (rho_three hA hf hk hD).1
  rw [rhoK] at hrho
  rw [hrho] at h3
  have := finrank_XL_inf_Vinf_le hA hf hE
  omega

/-- **Item 26 (`lead_outside`).** For every line `L ∈ Ω` off the exceptions, `n_E(a_L) ≠ 0`. -/
theorem lead_outside (hA : CaseA alg M) (hf : DiagWitness M f) {t : Fin 44} (ht : t ∈ Om M)
    (hnot : t ∉ excSet hA hf) {E : Fin 44} (hE : E ∈ excSet hA hf) :
    normal M E ⬝ᵥ aPt M t ≠ 0 := by
  obtain ⟨-, -, k₀, hk, hD, hG⟩ := defect_line_G0 hA hf
  obtain ⟨s, hs⟩ := hG t ht
  by_cases hs0 : s = 0
  · subst hs0
    rcases regular_or_exceptional hA hf ht hs with hreg | hexc
    · exact regular_lead_off hA hf hreg hE
    · exact absurd ((mem_excSet hA hf).mpr ⟨ht, (nondefective_line hA hf ht hs).1, hexc.2⟩) hnot
  · exact defective_lead_off hA hf hk hD hs hs0 hE

/-- **Item 26, the third mark.** A regular line has a marked point off both exceptions. -/
theorem regular_outer_mark (hA : CaseA alg M) (hf : DiagWitness M f) {t : Fin 44}
    (hreg : Regular hA hf t) : ∃ Q ∈ markPts M f t, Q ∈ outerPts hA hf := by
  classical
  obtain ⟨P, hP⟩ := exists_singular hA hf
  obtain ⟨E₁, E₂, h12, hS, -, -, -, -, -⟩ := singular_intersection hA hf hP
  have h₁ : E₁ ∈ excSet hA hf := by rw [hS]; simp
  have h₂ : E₂ ∈ excSet hA hf := by rw [hS]; simp
  have ht := hreg.1
  by_contra hno
  push Not at hno
  have hsub : markPts M f t ⊆ (ptsL M t ∩ ptsL M E₁) ∪ (ptsL M t ∩ ptsL M E₂) := by
    intro Q hQ
    have hQt := markPts_subset t hQ
    have hQY := (mem_ptsL.mp hQt).1
    have hout := hno Q hQ
    rw [mem_outerPts_pair hA hf h₁ h₂ h12] at hout
    simp only [Finset.mem_union, Finset.mem_inter, mem_ptsL]
    have := (mem_ptsL.mp hQt).2
    tauto
  have c1 := Finset.card_le_card hsub
  have c2 := Finset.card_union_le (ptsL M t ∩ ptsL M E₁) (ptsL M t ∩ ptsL M E₂)
  have c3 := card_ptsL_inter_le_one hA hf ht (excSet_subset hA hf h₁) (regular_ne_exc hA hf hreg h₁)
  have c4 := card_ptsL_inter_le_one hA hf ht (excSet_subset hA hf h₂) (regular_ne_exc hA hf hreg h₂)
  have hm : (markPts M f t).card = 3 := hreg.2.2.1
  omega

/-! ### Item 27 -/

omit [CharP k 2] in
/-- `crossCoeff` maps a block into its `G`. -/
theorem crossCoeff_mem_Gsp (n₁ n₂ : Fin 3 → F) {Q : Fin 3 → F} {x : rowSpace F}
    (hx : x ∈ Xblk M f Q) : crossCoeff n₁ n₂ x ∈ Gsp M f Q := by
  obtain ⟨g, hg, hgx⟩ := Submodule.mem_map.mp (show (x : Ten3 F) ∈ Xsp M f Q from hx)
  rw [crossCoeff_of_coe n₁ n₂ hgx.symm]
  exact Submodule.smul_mem _ _ hg

omit [CharP k 2] in
/-- `crossCoeff (X Q) = G Q` when `n₁(Q) n₂(Q) ≠ 0`. -/
theorem map_Xblk_crossCoeff (hf : DiagWitness M f) (n₁ n₂ : Fin 3 → F) {Q : Fin 3 → F}
    (hQ : (n₁ ⬝ᵥ Q) * (n₂ ⬝ᵥ Q) ≠ 0) :
    (Xblk M f Q).map (crossCoeff n₁ n₂) = Gsp M f Q := by
  refine le_antisymm ?_ fun g hg => ?_
  · rintro _ ⟨x, hx, rfl⟩
    exact crossCoeff_mem_Gsp n₁ n₂ hx
  · set c := (n₁ ⬝ᵥ Q) * (n₂ ⬝ᵥ Q)
    have hmem : sqTens Q (c⁻¹ • g) ∈ Xsp M f Q :=
      Submodule.mem_map.mpr ⟨_, Submodule.smul_mem _ _ hg, rfl⟩
    refine ⟨⟨sqTens Q (c⁻¹ • g), Xsp_le hf Q hmem⟩, hmem, ?_⟩
    rw [crossCoeff_of_coe n₁ n₂ (Q := Q) (g := c⁻¹ • g) rfl, smul_smul, mul_inv_cancel₀ hQ,
      one_smul]

/-- An outer point has `n₁(Q) n₂(Q) ≠ 0`. -/
theorem outer_dot_ne_zero (hA : CaseA alg M) (hf : DiagWitness M f) {E₁ E₂ : Fin 44}
    (h₁ : E₁ ∈ excSet hA hf) (h₂ : E₂ ∈ excSet hA hf) {Q : Fin 3 → F}
    (hQ : Q ∈ outerPts hA hf) : (normal M E₁ ⬝ᵥ Q) * (normal M E₂ ⬝ᵥ Q) ≠ 0 :=
  mul_ne_zero (((mem_outerPts hA hf).mp hQ).2 E₁ h₁) (((mem_outerPts hA hf).mp hQ).2 E₂ h₂)

/-- **Item 27 (`mixed_projection`).** The mixed coefficient is onto `B₀`, its kernel is
`X_{E₁} ⊔ X_{E₂}`, it maps the outer blocks isomorphically onto `B₀`, and the outer `G Q` form a
direct decomposition of `B₀`. -/
theorem mixed_projection (hA : CaseA alg M) (hf : DiagWitness M f) {E₁ E₂ : Fin 44}
    (h₁ : E₁ ∈ excSet hA hf) (h₂ : E₂ ∈ excSet hA hf) (h12 : E₁ ≠ E₂) :
    Function.Surjective (crossCoeff (normal M E₁) (normal M E₂)) ∧
      LinearMap.ker (crossCoeff (normal M E₁) (normal M E₂)) = XL M f E₁ ⊔ XL M f E₂ ∧
      outerSp hA hf ⊓ LinearMap.ker (crossCoeff (normal M E₁) (normal M E₂)) = ⊥ ∧
      (outerSp hA hf).map (crossCoeff (normal M E₁) (normal M E₂)) = ⊤ ∧
      (∀ Q ∈ outerPts hA hf, (Xblk M f Q).map (crossCoeff (normal M E₁) (normal M E₂)) =
        Gsp M f Q) ∧
      iSupIndep (fun Q : outerPts hA hf => Gsp M f Q.1) ∧
      (⨆ Q ∈ outerPts hA hf, Gsp M f Q) = ⊤ := by
  classical
  set cc := crossCoeff (normal M E₁) (normal M E₂) with hcc
  have hsurj : Function.Surjective cc :=
    crossCoeff_surjective two_eq_zero_ratFunc
      (cross_normal_ne_zero hA hf (excSet_subset hA hf h₁) (excSet_subset hA hf h₂) h12)
  have hle : XL M f E₁ ⊔ XL M f E₂ ≤ LinearMap.ker cc := by
    refine sup_le ?_ ?_
    · rw [XL_eq_planeSpace hA hf h₁, planeSpace]
      exact ker_piRow_le_ker_crossCoeff_left _ _
    · rw [XL_eq_planeSpace hA hf h₂, planeSpace]
      exact ker_piRow_le_ker_crossCoeff_right _ _
  have hker : LinearMap.ker cc = XL M f E₁ ⊔ XL M f E₂ := by
    symm
    refine Submodule.eq_of_le_of_finrank_eq hle ?_
    have h := LinearMap.finrank_range_add_finrank_ker cc
    rw [LinearMap.range_eq_top.mpr hsurj, finrank_top, finrank_rowSpace,
      Module.finrank_fin_fun] at h
    obtain ⟨P, hP⟩ := exists_singular hA hf
    rw [(exception_planes hA hf h₁ h₂ h12 hP).2.1]
    omega
  have hcompl := isCompl_outerSp hA hf h₁ h₂ h12
  have hbot : outerSp hA hf ⊓ LinearMap.ker cc = ⊥ := by
    rw [hker, inf_comm]
    exact hcompl.disjoint.eq_bot
  have htop : (outerSp hA hf).map cc = ⊤ := by
    refine Submodule.eq_top_of_finrank_eq ?_
    have h := finrank_inf_ker_add_map (outerSp hA hf) cc
    obtain ⟨P, hP⟩ := exists_singular hA hf
    rw [hbot, finrank_bot, (exception_planes hA hf h₁ h₂ h12 hP).2.2] at h
    rw [Module.finrank_fin_fun]
    omega
  have hmapQ : ∀ Q ∈ outerPts hA hf, (Xblk M f Q).map cc = Gsp M f Q := fun Q hQ =>
    map_Xblk_crossCoeff hf _ _ (outer_dot_ne_zero hA hf h₁ h₂ hQ)
  have hXo : ∀ Q ∈ outerPts hA hf, Xblk M f Q ≤ outerSp hA hf := fun Q hQ =>
    le_iSup₂_of_le Q hQ le_rfl
  refine ⟨hsurj, hker, hbot, htop, hmapQ, ?_, ?_⟩
  · rw [iSupIndep_def]
    intro Q
    rw [Submodule.disjoint_def]
    intro g hg hg'
    rw [← hmapQ Q.1 Q.2] at hg
    obtain ⟨x, hx, rfl⟩ := Submodule.mem_map.mp hg
    have hmap : (⨆ j : outerPts hA hf, ⨆ (_ : j ≠ Q), Gsp M f j.1) ≤
        (⨆ j : outerPts hA hf, ⨆ (_ : j ≠ Q), Xblk M f j.1).map cc := by
      refine iSup₂_le fun j hj => ?_
      rw [← hmapQ j.1 j.2]
      exact Submodule.map_mono (le_iSup₂_of_le j hj le_rfl)
    obtain ⟨y, hy, hxy⟩ := Submodule.mem_map.mp (hmap hg')
    have hyo : y ∈ outerSp hA hf :=
      (iSup₂_le fun j _ => hXo j.1 j.2 : (⨆ j : outerPts hA hf, ⨆ (_ : j ≠ Q),
        Xblk M f j.1) ≤ outerSp hA hf) hy
    have hd : x - y ∈ outerSp hA hf ⊓ LinearMap.ker cc :=
      Submodule.mem_inf.mpr ⟨sub_mem (hXo Q.1 Q.2 hx) hyo,
        LinearMap.mem_ker.mpr (by rw [map_sub, hxy, sub_self])⟩
    rw [hbot, Submodule.mem_bot, sub_eq_zero] at hd
    have hy' : y ∈ ⨆ P, ⨆ (_ : P ≠ Q.1), Xblk M f P :=
      (iSup₂_le fun j hj => le_iSup₂_of_le j.1 (fun e => hj (Subtype.ext e)) le_rfl :
        (⨆ j : outerPts hA hf, ⨆ (_ : j ≠ Q), Xblk M f j.1) ≤ ⨆ P, ⨆ (_ : P ≠ Q.1),
          Xblk M f P) hy
    have h0 := Submodule.disjoint_def.mp ((iSupIndep_Xblk' hA hf) Q.1) x hx (hd ▸ hy')
    rw [h0, map_zero]
  · rw [eq_top_iff, ← htop, Submodule.map_le_iff_le_comap]
    refine iSup₂_le fun Q hQ x hx => ?_
    rw [Submodule.mem_comap]
    exact Submodule.mem_iSup_of_mem Q (Submodule.mem_iSup_of_mem hQ (crossCoeff_mem_Gsp _ _ hx))

end CharTwo

end Nine

end YangBounds.Rigid

#print axioms YangBounds.Rigid.biSup_inf_biSup
#print axioms YangBounds.Rigid.exists_dot_one_zero
#print axioms YangBounds.Rigid.finrank_ker_piRow_inf_Vinf_le
#print axioms YangBounds.Rigid.crossCoeff_eq_piRow_left
#print axioms YangBounds.Rigid.crossCoeff_eq_piRow_right
#print axioms YangBounds.Rigid.ker_piRow_le_ker_crossCoeff_left
#print axioms YangBounds.Rigid.ker_piRow_le_ker_crossCoeff_right
#print axioms YangBounds.Rigid.crossCoeff_of_coe
#print axioms YangBounds.Rigid.crossCoeff_of_symT
#print axioms YangBounds.Rigid.crossCoeff_surjective
#print axioms YangBounds.Rigid.biSup_Ypts_eq_top
#print axioms YangBounds.Rigid.sum_finrank_Xblk
#print axioms YangBounds.Rigid.mem_outerPts
#print axioms YangBounds.Rigid.mem_outerPts_pair
#print axioms YangBounds.Rigid.regular_ne_exc
#print axioms YangBounds.Rigid.ptsL_inter_eq
#print axioms YangBounds.Rigid.exception_planes
#print axioms YangBounds.Rigid.isCompl_outerSp
#print axioms YangBounds.Rigid.xlProj_of_mem_XL
#print axioms YangBounds.Rigid.blockOp_invOff
#print axioms YangBounds.Rigid.projFromInfinity_injective
#print axioms YangBounds.Rigid.exception_proj
#print axioms YangBounds.Rigid.farVec_coe
#print axioms YangBounds.Rigid.farVec_mem_Vinf
#print axioms YangBounds.Rigid.farVec_ne_zero
#print axioms YangBounds.Rigid.markSpan_le
#print axioms YangBounds.Rigid.marks_on_each
#print axioms YangBounds.Rigid.eq_of_on_two
#print axioms YangBounds.Rigid.regular_lead_off
#print axioms YangBounds.Rigid.blockOp_blockOp
#print axioms YangBounds.Rigid.cross_normal_single_ne_zero
#print axioms YangBounds.Rigid.finrank_XL_inf_Vinf_le
#print axioms YangBounds.Rigid.defective_lead_off
#print axioms YangBounds.Rigid.lead_outside
#print axioms YangBounds.Rigid.regular_outer_mark
#print axioms YangBounds.Rigid.map_Xblk_crossCoeff
#print axioms YangBounds.Rigid.mixed_projection
#print axioms YangBounds.Rigid.blkProj_eq_zero_of_mem_biSup
#print axioms YangBounds.Rigid.blockOp_mem_XL
#print axioms YangBounds.Rigid.crossCoeff_apply
#print axioms YangBounds.Rigid.crossCoeff_mem_Gsp
#print axioms YangBounds.Rigid.eq_zero_of_xlProj
#print axioms YangBounds.Rigid.excSet_subset
#print axioms YangBounds.Rigid.farDir_ne_zero
#print axioms YangBounds.Rigid.farVec_mem_UL
#print axioms YangBounds.Rigid.filter_off_pair
#print axioms YangBounds.Rigid.filter_on_pair
#print axioms YangBounds.Rigid.invOff_of_mem
#print axioms YangBounds.Rigid.onL_aPt
#print axioms YangBounds.Rigid.outer_dot_ne_zero
#print axioms YangBounds.Rigid.projFromInfinity_coe
#print axioms YangBounds.Rigid.xlProj_invOff
#print axioms YangBounds.Rigid.xlProj_mem
#print axioms YangBounds.Rigid.xlProj_of_mem_Xblk
