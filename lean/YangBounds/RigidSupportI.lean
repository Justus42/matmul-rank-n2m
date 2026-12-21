module

public import YangBounds.RigidSingularI

@[expose] public section

set_option linter.unusedSimpArgs false

/-! # Profile A for ⟨3,2,9⟩: singular blocks lie in the support (G4, item 20)

Notation as in packages A–H. `k₀` is a vector with `G0` (package H), `K = blkSupp k₀` its block
support.

* `exists_left_null`: a singular block `X P` (`dim 2`, `rk T_P = 1`, item 19) carries a
  functional `d ≠ 0` on `V` with `d ∘ T = 0` that factors through the block projection `pr_P`:
  a functional on `V` killing `T (X P)` but not all of `X P`, composed with `pr_P`.
* `exists_diag_coeffs`: `d ∘ T = 0` kills `𝒜 = range lSum` (G1), so `d` depends only on the
  diagonal entries: `d u = ∑ c_{il} u_{iil}` for a matrix `c`.
* For a line `L ∈ Ω` off `P`, `G0` gives `pr_P z_L = pr_P N z_L = 0` when `P ∉ K`, so
  `d z_L = λ_L (c ν_L) ⬝ a_L^[2] = 0` and `d N z_L = λ_L (c ν_L) ⬝ b_L^[2] = 0`; in
  characteristic two this makes `ν_L = n_L^[2]` an eigenvector of `c`.
* At most four lines of `Ω` pass through `P`, so at least six pairwise non-proportional `ν_L`
  are eigenvectors. A plane `ℓ ⬝ ν = 0` contains at most four of them (square roots of `ℓ` in
  the algebraic closure and `AtMostFourThrough`). `scalar_of_many_eigvecs`: then `c` is scalar,
  because the eigenspaces of a nonscalar `3 × 3` matrix are independent of dimension one or
  two, a line carries one and a plane at most four of the vectors, and
  `∑ (#S_μ + 2) ≤ 3 ∑ dim E_μ ≤ 9`, `#S_μ ≤ 4`.
* A scalar `c` makes `d` a multiple of the trace, which vanishes on `V`: `d = 0`. -/

noncomputable section

namespace YangBounds.Rigid

open S4BedingterAusschluss K327 Fam Fam3 Module
open Slope Slope.Brent
open Matrix

universe u

local notation "J" => S4BedingterAusschluss.Jspace
local notation "H" => S8.f0N

/-! ## Eigenvectors of a `3 × 3` matrix -/

section EigenCount

variable {K : Type u} [Field K]

/-- A functional on `K³` is a dot product. -/
theorem dual_eq_dot (φ : Module.Dual K (Fin 3 → K)) (x : Fin 3 → K) :
    φ x = (fun j => φ (Pi.single j 1)) ⬝ᵥ x := by
  rw [LinearMap.pi_apply_eq_sum_univ φ x, dotProduct]
  refine Finset.sum_congr rfl fun i _ => ?_
  have e : (fun j : Fin 3 => if i = j then (1 : K) else 0) = Pi.single i 1 := by
    funext j
    simp [Pi.single_apply, eq_comm]
  rw [e, smul_eq_mul, mul_comm]

open Classical in
/-- **Eigen-count.** A `3 × 3` matrix with at least six pairwise non-proportional
eigenvectors, at most four of them on any plane, is scalar. -/
theorem scalar_of_many_eigvecs {ι : Type*} [DecidableEq ι] (c : Matrix (Fin 3) (Fin 3) K)
    (S : Finset ι) (v : ι → Fin 3 → K) (ρ : ι → K)
    (hv0 : ∀ i ∈ S, v i ≠ 0) (hρ : ∀ i ∈ S, c *ᵥ v i = ρ i • v i)
    (hprop : ∀ i ∈ S, ∀ j ∈ S, i ≠ j → ∀ e : K, v i ≠ e • v j)
    (hplane : ∀ ℓ : Fin 3 → K, ℓ ≠ 0 → (S.filter fun i => ℓ ⬝ᵥ v i = 0).card ≤ 4)
    (hS : 6 ≤ S.card) : ∃ μ : K, ∀ x, c *ᵥ x = μ • x := by
  classical
  by_contra hns
  push Not at hns
  let f : Module.End K (Fin 3 → K) := Matrix.mulVecLin c
  let E : K → Submodule K (Fin 3 → K) := fun μ => f.eigenspace μ
  have memE : ∀ μ x, x ∈ E μ ↔ c *ᵥ x = μ • x := by
    intro μ x
    simp only [E, Module.End.mem_eigenspace_iff, f, Matrix.mulVecLin_apply]
  have hneTop : ∀ μ, E μ ≠ ⊤ := by
    intro μ h
    obtain ⟨x, hx⟩ := hns μ
    exact hx ((memE μ x).mp (h ▸ Submodule.mem_top))
  have hle2 : ∀ μ, finrank K (E μ) ≤ 2 := by
    intro μ
    have := Submodule.finrank_lt (hneTop μ)
    rw [Module.finrank_fin_fun] at this
    omega
  have hmem : ∀ i ∈ S, v i ∈ E (ρ i) := fun i hi => (memE _ _).mpr (hρ i hi)
  -- a fiber lies in a plane
  have fib4 : ∀ μ, (S.filter fun i => ρ i = μ).card ≤ 4 := by
    intro μ
    obtain ⟨φ, hφ0, hφ⟩ :=
      Submodule.exists_dual_map_eq_bot_of_lt_top (lt_top_iff_ne_top.mpr (hneTop μ)) inferInstance
    have hℓ : (fun j => φ (Pi.single j 1)) ≠ 0 := by
      intro h
      apply hφ0
      refine LinearMap.ext fun x => ?_
      rw [dual_eq_dot, h, zero_dotProduct, LinearMap.zero_apply]
    refine le_trans (Finset.card_le_card ?_) (hplane _ hℓ)
    intro i hi
    rw [Finset.mem_filter] at hi ⊢
    refine ⟨hi.1, ?_⟩
    rw [← dual_eq_dot]
    have h1 : v i ∈ E μ := hi.2 ▸ hmem i hi.1
    have h2 := Submodule.mem_map_of_mem (f := φ) h1
    rw [hφ] at h2
    exact (Submodule.mem_bot K).mp h2
  -- a fiber in a line has at most one element
  have fib1 : ∀ μ, finrank K (E μ) ≤ 1 → (S.filter fun i => ρ i = μ).card ≤ 1 := by
    intro μ hμ
    rw [Finset.card_le_one]
    intro i hi j hj
    rw [Finset.mem_filter] at hi hj
    by_contra hij
    have hvi : v i ∈ E μ := hi.2 ▸ hmem i hi.1
    have hvj : v j ∈ E μ := hj.2 ▸ hmem j hj.1
    have hspan : K ∙ v j = E μ :=
      Submodule.eq_of_le_of_finrank_le ((Submodule.span_singleton_le_iff_mem _ _).mpr hvj)
        (by rw [finrank_span_singleton (hv0 j hj.1)]; exact hμ)
    rw [← hspan, Submodule.mem_span_singleton] at hvi
    obtain ⟨a, ha⟩ := hvi
    exact hprop i hi.1 j hj.1 hij a ha.symm
  set R := S.image ρ with hR
  have hdim1 : ∀ μ ∈ R, 1 ≤ finrank K (E μ) := by
    intro μ hμ
    obtain ⟨i, hi, rfl⟩ := Finset.mem_image.mp hμ
    refine Nat.one_le_iff_ne_zero.mpr fun h => hv0 i hi ?_
    have h0 := Submodule.finrank_eq_zero.mp h
    have := hmem i hi
    rw [h0] at this
    exact (Submodule.mem_bot K).mp this
  have hfib : ∀ μ ∈ R, (S.filter fun i => ρ i = μ).card + 2 ≤ 3 * finrank K (E μ) := by
    intro μ hμ
    have h1 := hdim1 μ hμ
    have h2 := hle2 μ
    by_cases hd : finrank K (E μ) ≤ 1
    · have := fib1 μ hd
      omega
    · have := fib4 μ
      omega
  have hsum : ∑ μ ∈ R, finrank K (E μ) ≤ 3 := by
    rw [← finrank_biSup_eq_sum (Module.End.eigenspaces_iSupIndep f) R]
    have := Submodule.finrank_le (⨆ μ ∈ R, E μ)
    rwa [Module.finrank_fin_fun] at this
  have hcard : S.card = ∑ μ ∈ R, (S.filter fun i => ρ i = μ).card :=
    Finset.card_eq_sum_card_image ρ S
  have hA : S.card + 2 * R.card ≤ 9 := by
    have h := Finset.sum_le_sum hfib
    rw [Finset.sum_add_distrib, Finset.sum_const, smul_eq_mul, ← Finset.mul_sum, ← hcard] at h
    omega
  have hB : S.card ≤ 4 * R.card := by
    rw [hcard]
    have h := Finset.sum_le_sum fun μ (_ : μ ∈ R) => fib4 μ
    rw [Finset.sum_const, smul_eq_mul] at h
    omega
  omega

end EigenCount

section Nine

variable {k : Type u} [Field k]
variable {alg : BilinearAlgorithm k 3 2 9 44} {M : BilinearAlgorithm (RatFunc k) 3 2 9 44}

local notation "F" => RatFunc k

variable {f : Fin 3 → H M}

/-- Decomposition of a `3 × 3` array into unit arrays. -/
theorem arr_eq_sum (w : Fin 3 → Fin 3 → F) :
    w = ∑ i, ∑ l, w i l • (Pi.single i (Pi.single l 1) : Fin 3 → Fin 3 → F) := by
  funext a b
  fin_cases a <;> fin_cases b <;> simp [Fin.sum_univ_three, Pi.single_apply]

section CharTwo

variable [CharP k 2]

/-- **Plane bound for the squared normals.** A plane `ℓ ⬝ ν = 0` (`ℓ ≠ 0`) contains the squared
normals `ν_L = n_L^[2]` of at most four lines of `Ω`. -/
theorem plane_sqVec_normal (hA : CaseA alg M) (hf : DiagWitness M f) {ℓ : Fin 3 → F}
    (hℓ : ℓ ≠ 0) (s : Finset (Fin 44)) (hs : s ⊆ Om M)
    (h : ∀ t ∈ s, ℓ ⬝ᵥ sqVec (normal M t) = 0) : s.card ≤ 4 := by
  let E := AlgebraicClosure F
  have hTwoE : (2 : E) = 0 := by
    rw [← map_ofNat (algebraMap F E) 2, two_eq_zero_ratFunc, map_zero]
  choose p hp using fun i => IsAlgClosed.exists_pow_nat_eq (algebraMap F E (ℓ i)) two_pos
  refine atMostFourThrough.{u, u} hA hf E p ?_ s hs fun t ht => ?_
  · intro hp0
    apply hℓ
    funext i
    have e := hp i
    rw [hp0, Pi.zero_apply, zero_pow two_ne_zero] at e
    exact (algebraMap F E).injective (by rw [← e, Pi.zero_apply, map_zero])
  · have key := sqVec_dot_sqVec hTwoE p (fun i => algebraMap F E (normal M t i))
    have e : sqVec p ⬝ᵥ sqVec (fun i => algebraMap F E (normal M t i)) =
        algebraMap F E (ℓ ⬝ᵥ sqVec (normal M t)) := by
      simp only [sqVec, dotProduct, Fin.sum_univ_three, Pi.mul_apply, map_add, map_mul, ← hp]
      ring
    rw [e, h t ht, map_zero] at key
    exact mul_self_eq_zero.mp key.symm

/-- **Left null functional of a singular block.** A singular block carries `d ≠ 0` on `V` with
`d ∘ T = 0` and `d = d ∘ pr_P`. -/
theorem exists_left_null (hA : CaseA alg M) (hf : DiagWitness M f) {P : Fin 3 → F}
    (hP : Singular hA hf P) :
    ∃ d : Module.Dual F (rowSpace F), d ≠ 0 ∧ d ∘ₗ rowT hA hf = 0 ∧
      ∀ x, d x = d (blkProj hA hf P x) := by
  have hY := mem_Ypts_of_singular hA hf hP
  obtain ⟨h2, h1⟩ := singular_dims hA hf hP
  have hle : (Xblk M f P).map (rowT hA hf) ≤ Xblk M f P := by
    rintro _ ⟨x, hx, rfl⟩
    exact (rowTN_mem_Xblk' hA hf P hx).1
  have hne : (Xblk M f P).map (rowT hA hf) ≠ Xblk M f P := by
    intro h
    rw [h] at h1
    omega
  obtain ⟨x0, hx0, hx0W⟩ := IsConcreteLE.exists_of_lt (lt_of_le_of_ne hle hne)
  obtain ⟨φ, hφx, hφ⟩ := Submodule.exists_dual_map_eq_bot_of_notMem hx0W inferInstance
  have hφW : ∀ w ∈ (Xblk M f P).map (rowT hA hf), φ w = 0 := by
    intro w hw
    have h := Submodule.mem_map_of_mem (f := φ) hw
    rw [hφ] at h
    exact (Submodule.mem_bot F).mp h
  refine ⟨φ ∘ₗ blkProj hA hf P, ?_, ?_, ?_⟩
  · intro h0
    apply hφx
    have e := LinearMap.congr_fun h0 x0
    rwa [LinearMap.comp_apply, blkProj_self hA hf hY hx0, LinearMap.zero_apply] at e
  · refine LinearMap.ext fun x => ?_
    rw [LinearMap.comp_apply, LinearMap.comp_apply, blkProj_rowT, LinearMap.zero_apply]
    exact hφW _ (Submodule.mem_map_of_mem (blkProj_mem hA hf P x))
  · intro x
    rw [LinearMap.comp_apply, LinearMap.comp_apply,
      blkProj_self hA hf hY (blkProj_mem hA hf P x)]

/-- **Diagonal coefficients.** A functional with `d ∘ T = 0` kills `𝒜` (G1) and so depends only
on the diagonal entries: `d u = ∑ c_{il} u_{iil}`. -/
theorem exists_diag_coeffs (hA : CaseA alg M) (hf : DiagWitness M f)
    (d : Module.Dual F (rowSpace F)) (hdT : d ∘ₗ rowT hA hf = 0) :
    ∃ c : Matrix (Fin 3) (Fin 3) F,
      ∀ u : rowSpace F, d u = ∑ i, ∑ l, c i l * (u : Ten3 F) i i l := by
  have hker : LinearMap.ker (diagMap (K := F)) ≤ LinearMap.ker d := by
    intro u hu
    have hu' : u ∈ LinearMap.range (lSum hA hf) := by
      rw [(range_lSum hA hf).1]
      exact hu
    obtain ⟨c, rfl⟩ := hu'
    rw [LinearMap.mem_ker, lSum_eq, LinearMap.comp_apply, ← LinearMap.comp_apply d, hdT,
      LinearMap.zero_apply]
  let d' := (LinearMap.ker (diagMap (K := F))).liftQ d hker
  let g0 : LinearMap.range (diagMap (K := F)) →ₗ[F] F :=
    d' ∘ₗ (diagMap (K := F)).quotKerEquivRange.symm.toLinearMap
  obtain ⟨g, hg⟩ := LinearMap.exists_extend g0
  have hgd : ∀ u : rowSpace F, d u = g (diagMap u) := by
    intro u
    have e := LinearMap.congr_fun hg ⟨diagMap u, LinearMap.mem_range_self _ _⟩
    rw [LinearMap.comp_apply, Submodule.subtype_apply] at e
    rw [e]
    simp only [g0, d', LinearMap.comp_apply, LinearEquiv.coe_coe,
      LinearMap.quotKerEquivRange_symm_apply_image, Submodule.mkQ_apply, Submodule.liftQ_apply]
  refine ⟨fun i l => g (Pi.single i (Pi.single l 1)), fun u => ?_⟩
  rw [hgd, arr_eq_sum (diagMap u), map_sum]
  refine Finset.sum_congr rfl fun i _ => ?_
  rw [map_sum]
  refine Finset.sum_congr rfl fun l _ => ?_
  rw [map_smul, smul_eq_mul, diagMap_apply, mul_comm]

omit [CharP k 2] in
/-- The diagonal coefficients on `z_L`: `∑ c_{il} (λ a a ⊗ ν)_{iil} = λ (c ν) ⬝ a^[2]`. -/
theorem diag_sum_sym3 (c : Matrix (Fin 3) (Fin 3) F) (a ν : Fin 3 → F) (s : F) :
    ∑ i, ∑ l, c i l * (s • sym3 (tens2 a a) ν) i i l = s * ((c *ᵥ ν) ⬝ᵥ sqVec a) := by
  simp only [Pi.smul_apply, sym3_apply, tens2_apply, smul_eq_mul, Matrix.mulVec, dotProduct,
    sqVec, Pi.mul_apply, Fin.sum_univ_three]
  ring

open Classical in
/-- **G4 for a singular block** (ambient form). -/
theorem singular_mem_support' (hA : CaseA alg M) (hf : DiagWitness M f) {k₀ : rowSpace F}
    (hG : G0 hA hf k₀) {P : Fin 3 → F} (hP : Singular hA hf P) : P ∈ blkSupp hA hf k₀ := by
  have hY := mem_Ypts_of_singular hA hf hP
  refine (mem_blkSupp hA hf).mpr ⟨hY, fun hk => ?_⟩
  obtain ⟨d, hd0, hdT, hdP⟩ := exists_left_null hA hf hP
  obtain ⟨c, hc⟩ := exists_diag_coeffs hA hf d hdT
  set S := (Om M).filter fun t => ¬ OnL M t P with hSdef
  have heig : ∀ t ∈ S, ∃ ρ : F, c *ᵥ sqVec (normal M t) = ρ • sqVec (normal M t) := by
    intro t ht
    obtain ⟨htO, hon⟩ := Finset.mem_filter.mp ht
    obtain ⟨s, hs⟩ := hG t htO
    obtain ⟨e1, -, e3⟩ := G0_block_off hA hf hs hon
    have hz : d (zRow hf t) = 0 := by rw [hdP, e1, hk, smul_zero, map_zero]
    have hN : d (rowN hA hf (zRow hf t)) = 0 := by
      rw [hdP, e3, blkProj_rowN, hk, map_zero, smul_zero, map_zero]
    have hl := lam_ne_zero hA hf htO
    have h1 : (c *ᵥ sqVec (normal M t)) ⬝ᵥ sqVec (aPt M t) = 0 := by
      have e := hc (zRow hf t)
      rw [hz, zRow_coe hf htO, diag_sum_sym3] at e
      exact (mul_eq_zero.mp e.symm).resolve_left hl
    have h2 : (c *ᵥ sqVec (normal M t)) ⬝ᵥ sqVec (bPt M t) = 0 := by
      have e := hc (rowN hA hf (zRow hf t))
      rw [hN, rowN_zRow_coe hA hf htO, diag_sum_sym3] at e
      exact (mul_eq_zero.mp e.symm).resolve_left hl
    exact eq_smul_sqVec_cross two_eq_zero_ratFunc (normal_ne_zero' hA htO) h1 h2
  choose! ρ hρ using heig
  have hcard : 6 ≤ S.card := by
    have h10 := (frame_split hA).card_Om
    have h4 := four_through hA hf hY
    have hsplit : ((Om M).filter fun t => OnL M t P).card + S.card = (Om M).card :=
      Finset.card_filter_add_card_filter_not _
    omega
  obtain ⟨μ, hμ⟩ := scalar_of_many_eigvecs c S (fun t => sqVec (normal M t)) ρ
    (fun t ht => sqVec_ne_zero (normal_ne_zero M hA.scaled (Finset.mem_filter.mp ht).1))
    hρ
    (fun i hi j hj hij e he => by
      obtain ⟨e', he'⟩ := exists_smul_of_sqVec two_eq_zero_ratFunc
        (normal_ne_zero M hA.scaled (Finset.mem_filter.mp hj).1) he
      exact normal_ne_smul hA hf (Finset.mem_filter.mp hi).1 (Finset.mem_filter.mp hj).1 hij e'
        he')
    (fun ℓ hℓ => plane_sqVec_normal hA hf hℓ _
      ((Finset.filter_subset _ _).trans (Finset.filter_subset _ _))
      fun t ht => (Finset.mem_filter.mp ht).2)
    hcard
  have hcil : ∀ i l, c i l = if i = l then μ else 0 := by
    intro i l
    have e := congrFun (hμ (Pi.single l 1)) i
    rw [Matrix.mulVec_single_one, Pi.smul_apply, Pi.single_apply, smul_eq_mul,
      Matrix.col_apply] at e
    rw [e]
    by_cases h : i = l <;> simp [h]
  apply hd0
  refine LinearMap.ext fun u => ?_
  have ht := (mem_rowSpace.mp u.2).2
  have hsum : ∀ i, ∑ l, c i l * (u : Ten3 F) i i l = μ * (u : Ten3 F) i i i := by
    intro i
    simp only [hcil, ite_mul, zero_mul, Finset.sum_ite_eq, Finset.mem_univ, ite_true]
  rw [hc u, Finset.sum_congr rfl fun i _ => hsum i, ← Finset.mul_sum, Fin.sum_univ_three, ht,
    mul_zero, LinearMap.zero_apply]

/-- **G4** (`singular_mem_support`, item 20): if `ker T_P ≠ ⊥`, then `P` lies in the support
`K` of any `k₀` with `G0`, in particular of a spanning vector of `D`. -/
theorem singular_mem_support (hA : CaseA alg M) (hf : DiagWitness M f) {k₀ : rowSpace F}
    (hG : G0 hA hf k₀) {P : Fin 3 → F} (hP : LinearMap.ker (TP hA hf P) ≠ ⊥) :
    P ∈ blkSupp hA hf k₀ :=
  singular_mem_support' hA hf hG (singular_of_ker_TP hA hf hP)

/-- G4 for a spanning vector of the defect line `D`. -/
theorem singular_mem_support_of_span (hA : CaseA alg M) (hf : DiagWitness M f)
    {k₀ : rowSpace F} (hD : Dsp (rowT hA hf) (rowN hA hf) = F ∙ k₀) {P : Fin 3 → F}
    (hP : LinearMap.ker (TP hA hf P) ≠ ⊥) : P ∈ blkSupp hA hf k₀ :=
  singular_mem_support hA hf (G0_of_eq_span hA hf hD) hP

end CharTwo

end Nine

#print axioms dual_eq_dot
#print axioms scalar_of_many_eigvecs
#print axioms arr_eq_sum
#print axioms plane_sqVec_normal
#print axioms exists_left_null
#print axioms exists_diag_coeffs
#print axioms diag_sum_sym3
#print axioms singular_mem_support'
#print axioms singular_mem_support
#print axioms singular_mem_support_of_span

end YangBounds.Rigid
