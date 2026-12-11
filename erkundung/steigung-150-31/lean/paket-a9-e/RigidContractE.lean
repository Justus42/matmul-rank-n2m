module

public import YangBounds.RigidBlockD

@[expose] public section

set_option linter.unusedSimpArgs false

/-! # Profile A for ⟨3,2,9⟩: contractions and the defect space (item 10)

Let `V = rowSpace F ⊆ A ⊗ A ⊗ B₀` be the row space of item 8 with the operators `T`, `N`, and
`V = ⊕_P X P` the block decomposition of item 9.

* `contr n` contracts the first factor of `A ⊗ A ⊗ B₀` with a linear form `n`;
  `piRow n` is its restriction to `V`, `pi0 = piRow e₀` is `π₀`.
* `pi0_surjective`, `finrank_Vinf`: `π₀ : V → A ⊗ B₀` is onto (an explicit section, over every
  field), so `V∞ = ker π₀` has dimension `17 − 9 = 8`.
* `Bmap T N = (π₀, π₀T, π₀N) : V → W³`, `Dsp T N = ker B` (the defect space `D ⊆ V∞`).
* `blockScalar`: the endomorphism acting on each summand of an inner direct sum by a scalar.
  `blockOp n = A n` acts on `X P` by `n(P) = n ⬝ᵥ P`; it commutes with `T` and `N`
  (`T`, `N` preserve the blocks), and `π n = π₀ ∘ A n` because `P₀ = 1`.
* `blockOp_normal_mem_Dsp`: `A (n_t) z_t ∈ D` for `n_t = a_t × b_t`, at every site.
* `Bmap_liftVec`: `B ((Aᵢ − aᵢ I) z_s) = (0, cᵢ q_s, cᵢ p_s)` with `cᵢ = bᵢ − aᵢ b₀`, at every
  site. On `Ω` some `cᵢ ≠ 0` (`i ∈ {1, 2}`), which lifts `(0, q_L, p_L)` into `B(V∞)`.
* `finrank_pairSp_add_finrank_Dsp_le`: `u + dim D ≤ 8` for `u = dim span {(q_L, p_L) : L ∈ Ω}`.
-/

noncomputable section

namespace YangBounds.Rigid

open S4BedingterAusschluss K327 Fam Fam3 Module
open Slope Slope.Brent
open Matrix

universe u

local notation "J" => S4BedingterAusschluss.Jspace
local notation "H" => S8.f0N

/-! ## Contractions over an arbitrary field -/

section Contraction

variable {K : Type u} [Field K]

/-- Contraction of the first factor of `A ⊗ A ⊗ B₀` with the linear form `n`. -/
def contr (n : Fin 3 → K) : Ten3 K →ₗ[K] Ten2 K where
  toFun u := fun j l => ∑ i, n i * u i j l
  map_add' u v := by
    funext j l
    simp only [Pi.add_apply, mul_add, Finset.sum_add_distrib]
  map_smul' c u := by
    funext j l
    simp only [Pi.smul_apply, smul_eq_mul, RingHom.id_apply, Finset.mul_sum]
    exact Finset.sum_congr rfl fun i _ => by ring

theorem contr_apply (n : Fin 3 → K) (u : Ten3 K) (j l : Fin 3) :
    contr n u j l = ∑ i, n i * u i j l := rfl

theorem contr_tens (n x : Fin 3 → K) (w : Ten2 K) : contr n (tens x w) = (n ⬝ᵥ x) • w := by
  funext j l
  simp only [contr_apply, tens_apply, Pi.smul_apply, smul_eq_mul, dotProduct, Finset.sum_mul]
  exact Finset.sum_congr rfl fun i _ => by ring

/-- `π_n : V → A ⊗ B₀`, the contraction restricted to the row space. -/
def piRow (n : Fin 3 → K) : rowSpace K →ₗ[K] Ten2 K := (contr n).comp (rowSpace K).subtype

theorem piRow_apply (n : Fin 3 → K) (u : rowSpace K) : piRow n u = contr n (u : Ten3 K) := rfl

/-- `π₀ = π_{e₀}`. -/
def pi0 : rowSpace K →ₗ[K] Ten2 K := piRow (Pi.single 0 1)

theorem pi0_apply (u : rowSpace K) : pi0 u = fun j l => (u : Ten3 K) 0 j l := by
  funext j l
  simp [pi0, piRow_apply, contr_apply, Pi.single_apply]

theorem pi0_eq_contr (u : rowSpace K) : pi0 u = contr (Pi.single 0 1) (u : Ten3 K) := rfl

theorem contr_single (i : Fin 3) (x : Fin 3 → K) (w : Ten2 K) :
    contr (Pi.single i 1) (tens x w) = x i • w := by
  rw [contr_tens]
  congr 1
  simp [dotProduct, Pi.single_apply]

/-- A section of `π₀`. -/
def pi0Sec (w : Ten2 K) : Ten3 K := fun i j l =>
  if i = 0 then w j l else if j = 0 then w i l else
    if i = 1 ∧ j = 1 ∧ l = 1 then -w 0 0 else 0

theorem pi0Sec_mem (w : Ten2 K) : pi0Sec w ∈ rowSpace K := by
  rw [mem_rowSpace]
  refine ⟨fun i j l => ?_, ?_⟩
  · fin_cases i <;> fin_cases j <;> fin_cases l <;> simp [pi0Sec]
  · simp [pi0Sec]

/-- **`π₀` is onto**, over every field. -/
theorem pi0_surjective : Function.Surjective (pi0 (K := K)) := by
  intro w
  refine ⟨⟨pi0Sec w, pi0Sec_mem w⟩, ?_⟩
  rw [pi0_apply]
  funext j l
  simp [pi0Sec]

/-- `V∞ = ker π₀`. -/
def Vinf (K : Type u) [Field K] : Submodule K (rowSpace K) := LinearMap.ker (pi0 (K := K))

theorem mem_Vinf {u : rowSpace K} : u ∈ Vinf K ↔ pi0 u = 0 := LinearMap.mem_ker

/-- **`dim V∞ = 8`.** -/
theorem finrank_Vinf : finrank K (Vinf K) = 8 := by
  have h := LinearMap.finrank_range_add_finrank_ker (pi0 (K := K))
  rw [LinearMap.range_eq_top.mpr pi0_surjective, finrank_top, finrank_rowSpace] at h
  have h9 : finrank K (Ten2 K) = 9 := by
    change finrank K (Fin 3 → Fin 3 → K) = 9
    rw [Module.finrank_pi_fintype]
    simp
  rw [h9] at h
  change 9 + finrank K (Vinf K) = 17 at h
  omega

/-- `B = (π₀, π₀T, π₀N) : V → W³`. -/
def Bmap (T N : Module.End K (rowSpace K)) : rowSpace K →ₗ[K] Ten2 K × Ten2 K × Ten2 K :=
  pi0.prod ((pi0.comp T).prod (pi0.comp N))

@[simp] theorem Bmap_apply (T N : Module.End K (rowSpace K)) (x : rowSpace K) :
    Bmap T N x = (pi0 x, pi0 (T x), pi0 (N x)) := rfl

/-- The defect space `D = ker B`. -/
def Dsp (T N : Module.End K (rowSpace K)) : Submodule K (rowSpace K) := LinearMap.ker (Bmap T N)

theorem mem_Dsp {T N : Module.End K (rowSpace K)} {x : rowSpace K} :
    x ∈ Dsp T N ↔ pi0 x = 0 ∧ pi0 (T x) = 0 ∧ pi0 (N x) = 0 := by
  simp [Dsp, Prod.ext_iff]

theorem Dsp_le_Vinf (T N : Module.End K (rowSpace K)) : Dsp T N ≤ Vinf K :=
  fun _ hx => (mem_Dsp.mp hx).1

/-- `(0, x) ∈ W × (W × W)` for `x ∈ U`. -/
def zeroPair (U : Submodule K (Ten2 K × Ten2 K)) : Submodule K (Ten2 K × Ten2 K × Ten2 K) :=
  U.map (LinearMap.inr K (Ten2 K) (Ten2 K × Ten2 K))

theorem finrank_zeroPair (U : Submodule K (Ten2 K × Ten2 K)) :
    finrank K (zeroPair U) = finrank K U :=
  (LinearEquiv.finrank_eq (Submodule.equivMapOfInjective _ LinearMap.inr_injective U)).symm

/-- `dim B(V∞) + dim D = 8`. -/
theorem finrank_map_Vinf_add_finrank_Dsp (T N : Module.End K (rowSpace K)) :
    finrank K ((Vinf K).map (Bmap T N)) + finrank K (Dsp T N) = 8 := by
  have h := LinearMap.finrank_range_add_finrank_ker (V := ↥(Vinf K))
    ((Bmap T N).domRestrict (Vinf K))
  rw [LinearMap.range_domRestrict, LinearMap.ker_domRestrict, finrank_Vinf] at h
  rw [← h]
  congr 1
  exact (LinearEquiv.finrank_eq (Submodule.comapSubtypeEquivOfLe (Dsp_le_Vinf T N))).symm

end Contraction

/-! ## Block-scalar operators on an inner direct sum -/

section BlockScalar

variable {K : Type u} [Field K] {E : Type*} [AddCommGroup E] [Module K E]
variable {ι : Type*} [DecidableEq ι] {X : ι → Submodule K E}

/-- The endomorphism acting on `X i` by the scalar `c i`. -/
def blockScalar (h : DirectSum.IsInternal X) (c : ι → K) : Module.End K E :=
  (DirectSum.toModule K ι E fun i => c i • (X i).subtype) ∘ₗ
    (LinearEquiv.ofBijective (DirectSum.coeLinearMap X) h).symm.toLinearMap

theorem blockScalar_of_mem (h : DirectSum.IsInternal X) (c : ι → K) {i : ι} {x : E}
    (hx : x ∈ X i) : blockScalar h c x = c i • x := by
  have e : (LinearEquiv.ofBijective (DirectSum.coeLinearMap X) h).symm x =
      DirectSum.lof K ι (fun i => X i) i ⟨x, hx⟩ := by
    rw [LinearEquiv.symm_apply_eq]
    exact (DirectSum.coeLinearMap_lof X i ⟨x, hx⟩).symm
  simp only [blockScalar, LinearMap.comp_apply, LinearEquiv.coe_coe, e, DirectSum.toModule_lof,
    LinearMap.smul_apply, Submodule.subtype_apply]

variable {W : Type*} [AddCommGroup W] [Module K W]

omit [DecidableEq ι] in
/-- Two linear maps agreeing on every summand of a spanning family agree. -/
theorem linearMap_ext_of_iSup (hsup : ⨆ i, X i = ⊤) {A B : E →ₗ[K] W}
    (h : ∀ i, ∀ x ∈ X i, A x = B x) : A = B := by
  ext x
  have hx : x ∈ ⨆ i, X i := hsup ▸ Submodule.mem_top
  exact Submodule.iSup_induction X (motive := fun x => A x = B x) hx (fun i x hx => h i x hx)
    (by simp) (fun x y hx hy => by simp [hx, hy])

end BlockScalar

/-! ## Item 10 for ⟨3,2,9⟩ -/

section Nine

variable {k : Type u} [Field k]
variable {alg : BilinearAlgorithm k 3 2 9 44} {M : BilinearAlgorithm (RatFunc k) 3 2 9 44}

local notation "F" => RatFunc k
local notation "V" => (Fin 44 → RatFunc k)

variable {f : Fin 3 → H M}

/-- `span {(q_L, p_L) : L ∈ Ω} ⊆ W × W`; its dimension is `u`. -/
def pairSp (M : BilinearAlgorithm (RatFunc k) 3 2 9 44) (f : Fin 3 → H M) :
    Submodule F (Ten2 F × Ten2 F) :=
  Submodule.span F ((fun t => (rowQ M f t, rowP M f t)) '' (Om M : Set (Fin 44)))

/-- On a block `X P` with `P₀ = 1`: `π_n x = n(P) · π₀ x`. -/
theorem piRow_of_mem_Xblk {P : Fin 3 → F} (hP : P 0 = 1) (n : Fin 3 → F) {x : rowSpace F}
    (hx : x ∈ Xblk M f P) : piRow n x = (n ⬝ᵥ P) • pi0 x := by
  obtain ⟨g, -, hg⟩ := Submodule.mem_map.mp (show (x : Ten3 F) ∈ Xsp M f P from hx)
  rw [piRow_apply, pi0_eq_contr, ← hg, sqTens_apply, pureSq, contr_tens, contr_tens]
  have h0 : (Pi.single 0 1 : Fin 3 → F) ⬝ᵥ P = 1 := by
    simp [dotProduct, Pi.single_apply, hP]
  rw [h0, one_smul]

section CharTwo

variable [CharP k 2]

open Classical in
/-- `A n`: the block operator acting on `X P` by `n(P) = n ⬝ᵥ P`. -/
def blockOp (hA : CaseA alg M) (hf : DiagWitness M f) (n : Fin 3 → F) :
    Module.End F (rowSpace F) :=
  blockScalar (isInternal_Xblk hA hf) fun P : Ypts M => n ⬝ᵥ P.1

theorem blockOp_of_mem (hA : CaseA alg M) (hf : DiagWitness M f) (n : Fin 3 → F)
    {P : Fin 3 → F} (hP : P ∈ Ypts M) {x : rowSpace F} (hx : x ∈ Xblk M f P) :
    blockOp hA hf n x = (n ⬝ᵥ P) • x := by
  classical
  exact blockScalar_of_mem (X := fun P : Ypts M => Xblk M f P.1) (isInternal_Xblk hA hf) _
    (i := ⟨P, hP⟩) hx

/-- On a `Y`-row: `A n z_s = n(a_s) · z_s`. -/
theorem blockOp_rowZ_Y (hA : CaseA alg M) (hf : DiagWitness M f) (n : Fin 3 → F) {s : Fin 44}
    (hs : s ∈ Yset M) :
    blockOp hA hf n ⟨rowZ M f s, rowZ_mem hf s⟩ =
      (n ⬝ᵥ aPt M s) • (⟨rowZ M f s, rowZ_mem hf s⟩ : rowSpace F) :=
  blockOp_of_mem hA hf n ((mem_Ypts M).mpr ⟨s, hs, rfl⟩)
    (rowZ_mem_Xblk hf ((mem_fiberY M).mpr ⟨hs, rfl⟩))

/-- Linear maps out of `V` agreeing on every block agree. -/
theorem rowSpace_ext {W : Type*} [AddCommGroup W] [Module F W] (hA : CaseA alg M)
    (hf : DiagWitness M f) {A B : rowSpace F →ₗ[F] W}
    (h : ∀ P ∈ Ypts M, ∀ x ∈ Xblk M f P, A x = B x) : A = B := by
  classical
  exact linearMap_ext_of_iSup (X := fun P : Ypts M => Xblk M f P.1) (iSup_Xblk hA hf)
    fun P x hx => h P.1 P.2 x hx

/-- `A n` commutes with `T`. -/
theorem blockOp_comm_T (hA : CaseA alg M) (hf : DiagWitness M f) (n : Fin 3 → F) :
    blockOp hA hf n ∘ₗ rowT hA hf = rowT hA hf ∘ₗ blockOp hA hf n := by
  refine rowSpace_ext hA hf fun P hP x hx => ?_
  have hT := (rowTN_mem_Xblk hA hf (Ypts_zero hA.scaled hP) hx).1
  simp only [LinearMap.comp_apply, blockOp_of_mem hA hf n hP hT, blockOp_of_mem hA hf n hP hx,
    map_smul]

/-- `A n` commutes with `N`. -/
theorem blockOp_comm_N (hA : CaseA alg M) (hf : DiagWitness M f) (n : Fin 3 → F) :
    blockOp hA hf n ∘ₗ rowN hA hf = rowN hA hf ∘ₗ blockOp hA hf n := by
  refine rowSpace_ext hA hf fun P hP x hx => ?_
  have hN := (rowTN_mem_Xblk hA hf (Ypts_zero hA.scaled hP) hx).2
  simp only [LinearMap.comp_apply, blockOp_of_mem hA hf n hP hN, blockOp_of_mem hA hf n hP hx,
    map_smul]

/-- `π n = π₀ ∘ A n`. -/
theorem piRow_eq_pi0_comp (hA : CaseA alg M) (hf : DiagWitness M f) (n : Fin 3 → F) :
    piRow n = pi0 ∘ₗ blockOp hA hf n := by
  refine rowSpace_ext hA hf fun P hP x hx => ?_
  rw [LinearMap.comp_apply, blockOp_of_mem hA hf n hP hx, map_smul,
    piRow_of_mem_Xblk (Ypts_zero hA.scaled hP) n hx]

/-- `B (A n x) = (π_n x, π_n (T x), π_n (N x))`. -/
theorem Bmap_blockOp (hA : CaseA alg M) (hf : DiagWitness M f) (n : Fin 3 → F)
    (x : rowSpace F) :
    Bmap (rowT hA hf) (rowN hA hf) (blockOp hA hf n x) =
      (piRow n x, piRow n (rowT hA hf x), piRow n (rowN hA hf x)) := by
  rw [Bmap_apply, piRow_eq_pi0_comp hA hf n]
  have hT := LinearMap.congr_fun (blockOp_comm_T hA hf n) x
  have hN := LinearMap.congr_fun (blockOp_comm_N hA hf n) x
  simp only [LinearMap.comp_apply] at hT hN ⊢
  rw [hT, hN]

/-- **`A (n_t) z_t ∈ D`** for the normal `n_t = a_t × b_t`, at every site. -/
theorem blockOp_normal_mem_Dsp (hA : CaseA alg M) (hf : DiagWitness M f) (t : Fin 44) :
    blockOp hA hf (normal M t) ⟨rowZ M f t, rowZ_mem hf t⟩ ∈
      Dsp (rowT hA hf) (rowN hA hf) := by
  have ha : normal M t ⬝ᵥ aPt M t = 0 := by
    rw [dotProduct_comm, normal]
    exact dot_self_cross _ _
  have hb : normal M t ⬝ᵥ bPt M t = 0 := by
    rw [dotProduct_comm, normal]
    exact dot_cross_self _ _
  rw [Dsp, LinearMap.mem_ker, Bmap_blockOp, piRow_apply, piRow_apply, piRow_apply, rowT_rowZ,
    rowN_rowZ]
  simp only [Submodule.coe_mk, rowZ, rowTZ, rowNZ, map_add, contr_tens, ha, hb, zero_smul,
    add_zero, Prod.mk_zero_zero]

/-- `(Aᵢ − aᵢ I) z_s ∈ V`. -/
def liftVec (hA : CaseA alg M) (hf : DiagWitness M f) (i : Fin 3) (s : Fin 44) : rowSpace F :=
  blockOp hA hf (Pi.single i 1) ⟨rowZ M f s, rowZ_mem hf s⟩ -
    aVec M i s • (⟨rowZ M f s, rowZ_mem hf s⟩ : rowSpace F)

/-- `B z_s = (q_s, b₀ q_s + p_s, b₀ p_s)`. -/
theorem Bmap_rowZ (hA : CaseA alg M) (hf : DiagWitness M f) (s : Fin 44) :
    Bmap (rowT hA hf) (rowN hA hf) ⟨rowZ M f s, rowZ_mem hf s⟩ =
      (rowQ M f s, bVec M 0 s • rowQ M f s + rowP M f s, bVec M 0 s • rowP M f s) := by
  have ha0 := aPt_zero hA.scaled s
  rw [Bmap_apply, pi0_eq_contr, pi0_eq_contr, pi0_eq_contr, rowT_rowZ, rowN_rowZ]
  simp only [Submodule.coe_mk, rowZ, rowTZ, rowNZ, map_add, contr_single, ha0, one_smul]
  rfl

/-- **`B ((Aᵢ − aᵢ I) z_s) = (0, cᵢ q_s, cᵢ p_s)`** with `cᵢ = bᵢ − aᵢ b₀`, at every site. -/
theorem Bmap_liftVec (hA : CaseA alg M) (hf : DiagWitness M f) (i : Fin 3) (s : Fin 44) :
    Bmap (rowT hA hf) (rowN hA hf) (liftVec hA hf i s) =
      (0, cVec M i s • rowQ M f s, cVec M i s • rowP M f s) := by
  rw [liftVec, map_sub, map_smul, Bmap_blockOp, Bmap_rowZ, piRow_apply, piRow_apply, piRow_apply,
    rowT_rowZ, rowN_rowZ]
  simp only [Submodule.coe_mk, rowZ, rowTZ, rowNZ, map_add, contr_single]
  simp only [cVec, Pi.sub_apply, Pi.mul_apply, Prod.smul_mk, Prod.mk_sub_mk, aPt, bPt]
  refine Prod.ext ?_ (Prod.ext ?_ ?_)
  · simp
  · simp only [smul_add, smul_smul, sub_smul, mul_comm (aVec M i s) (bVec M 0 s)]
    abel
  · simp only [smul_smul, sub_smul, mul_comm (aVec M i s) (bVec M 0 s)]

theorem liftVec_mem_Vinf (hA : CaseA alg M) (hf : DiagWitness M f) (i : Fin 3) (s : Fin 44) :
    liftVec hA hf i s ∈ Vinf F := by
  rw [mem_Vinf]
  have h := congrArg Prod.fst (Bmap_liftVec hA hf i s)
  simpa using h

omit [CharP k 2] in
/-- On `Ω` one of `c₁, c₂` is nonzero. -/
theorem exists_cVec_ne_zero (hA : CaseA alg M) {t : Fin 44} (ht : t ∈ Om M) :
    ∃ i : Fin 3, cVec M i t ≠ 0 := by
  by_contra h
  simp only [not_exists, not_not] at h
  have hY : t ∈ Yset M :=
    satzG_mem_Yset.mpr (((scaled_basics_gen M hA.scaled).2.2.2.2 t).mpr ⟨h 1, h 2⟩)
  exact not_mem_Om_of_Y hY ht

/-- The lift `v ∈ V∞` with `B v = (0, q_L, p_L)`, for `L ∈ Ω`. -/
theorem exists_Vinf_lift (hA : CaseA alg M) (hf : DiagWitness M f) {t : Fin 44}
    (ht : t ∈ Om M) : ∃ v ∈ Vinf F,
      Bmap (rowT hA hf) (rowN hA hf) v = (0, rowQ M f t, rowP M f t) := by
  obtain ⟨i, hi⟩ := exists_cVec_ne_zero hA ht
  refine ⟨(cVec M i t)⁻¹ • liftVec hA hf i t,
    Submodule.smul_mem _ _ (liftVec_mem_Vinf hA hf i t), ?_⟩
  rw [map_smul, Bmap_liftVec]
  simp [smul_smul, inv_mul_cancel₀ hi]

/-- `zeroPair U′ ≤ B(V∞)`. -/
theorem zeroPair_le_map_Vinf (hA : CaseA alg M) (hf : DiagWitness M f) :
    zeroPair (pairSp M f) ≤ (Vinf F).map (Bmap (rowT hA hf) (rowN hA hf)) := by
  rw [zeroPair, pairSp, Submodule.map_span, Submodule.span_le]
  rintro _ ⟨_, ⟨t, ht, rfl⟩, rfl⟩
  obtain ⟨v, hv, hBv⟩ := exists_Vinf_lift hA hf ht
  exact ⟨v, hv, by rw [hBv]; rfl⟩

/-- **`u + dim D ≤ 8`.** -/
theorem finrank_pairSp_add_finrank_Dsp_le (hA : CaseA alg M) (hf : DiagWitness M f) :
    finrank F (pairSp M f) + finrank F (Dsp (rowT hA hf) (rowN hA hf)) ≤ 8 := by
  have h1 := Submodule.finrank_mono (zeroPair_le_map_Vinf hA hf)
  rw [finrank_zeroPair] at h1
  have h2 := finrank_map_Vinf_add_finrank_Dsp (rowT hA hf) (rowN hA hf)
  omega

/-- **Item 10.** `π₀` is onto, `dim V∞ = 8`, `π n = π₀ ∘ A n`, `A(n_L) z_L ∈ D` on `Ω`, and
`u + dim D ≤ 8`. -/
theorem block_contraction (hA : CaseA alg M) (hf : DiagWitness M f) :
    Function.Surjective (pi0 (K := F)) ∧ finrank F (Vinf F) = 8 ∧
      (∀ n, piRow n = pi0 ∘ₗ blockOp hA hf n) ∧
      (∀ t ∈ Om M, blockOp hA hf (normal M t) ⟨rowZ M f t, rowZ_mem hf t⟩ ∈
        Dsp (rowT hA hf) (rowN hA hf)) ∧
      finrank F (pairSp M f) + finrank F (Dsp (rowT hA hf) (rowN hA hf)) ≤ 8 :=
  ⟨pi0_surjective, finrank_Vinf, piRow_eq_pi0_comp hA hf,
    fun t _ => blockOp_normal_mem_Dsp hA hf t, finrank_pairSp_add_finrank_Dsp_le hA hf⟩

end CharTwo

end Nine

#print axioms contr_apply
#print axioms contr_tens
#print axioms piRow_apply
#print axioms pi0_apply
#print axioms pi0_eq_contr
#print axioms contr_single
#print axioms pi0Sec_mem
#print axioms pi0_surjective
#print axioms mem_Vinf
#print axioms finrank_Vinf
#print axioms Bmap_apply
#print axioms mem_Dsp
#print axioms Dsp_le_Vinf
#print axioms finrank_zeroPair
#print axioms finrank_map_Vinf_add_finrank_Dsp
#print axioms blockScalar_of_mem
#print axioms linearMap_ext_of_iSup
#print axioms piRow_of_mem_Xblk
#print axioms blockOp_of_mem
#print axioms blockOp_rowZ_Y
#print axioms rowSpace_ext
#print axioms blockOp_comm_T
#print axioms blockOp_comm_N
#print axioms piRow_eq_pi0_comp
#print axioms Bmap_blockOp
#print axioms blockOp_normal_mem_Dsp
#print axioms Bmap_rowZ
#print axioms Bmap_liftVec
#print axioms liftVec_mem_Vinf
#print axioms exists_cVec_ne_zero
#print axioms exists_Vinf_lift
#print axioms zeroPair_le_map_Vinf
#print axioms finrank_pairSp_add_finrank_Dsp_le
#print axioms block_contraction

end YangBounds.Rigid
