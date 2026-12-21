module

public import YangBounds.RigidRowD

@[expose] public section

set_option linter.unusedSimpArgs false

/-! # Profile A for ⟨3,2,9⟩: Y-blocks and the companion eigenbasis (item 9)

Let `Ypts` be the set of `a`-points `P = a_s` of the sites `s ∈ Y` (with `P₀ = 1`), `fiberY P` the
`Y`-sites over `P`, `G P = span {h_s : s ∈ fiberY P}` and `X P = P² ⊗ G P`.

* `G P ⊆ (P^[2])^⊥` and `1 ≤ dim G P ≤ 2`.
* `V = ⊕_P X P` (`DirectSum.IsInternal`). The spanning part uses `S ∩ K^Ω = 0`: a functional
  vanishing on all `Y`-rows has row evaluation in `K′ ∩ K^Ω`. Independence: for each `P` and
  each functional `φ`, the fibre indicator `χ_P` times the row evaluation of `φ` lies in the
  `𝒜`-module `K″ = K′ ⊕ K^Ω`; its `K′`-part is the row evaluation of a functional that agrees
  with `φ` on `X P` and vanishes on the other blocks.
* `T` and `N` preserve every `X P`. On `Y` one has `β² m = β τ − ν` for the row evaluations
  `m, τ, ν` of `φ, φ∘T, φ∘N`; the uniqueness in `K^Y = K″|_Y ⊕ b₀ K″|_Y`
  (`K327.split_operators`) shows that `χ_P τ` and `χ_P ν` vanish when `χ_P m` does.
* The pairs `(z_s, β_s z_s)`, `s ∈ Y`, `β_s = b₀(s)`, form a basis of `V × V` of eigenvectors of
  the companion operator `(u, w) ↦ (w, N u + T w)` with eigenvalues `β_s`; no assumption on
  multiple `β` is needed. Independence again uses `K^Y = K″|_Y ⊕ b₀ K″|_Y`. -/

noncomputable section

namespace YangBounds.Rigid

open S4BedingterAusschluss K327 Fam Fam3 Module
open Slope Slope.Brent
open Matrix

universe u

local notation "J" => S4BedingterAusschluss.Jspace
local notation "H" => S8.f0N

/-! ## Blocks for an arbitrary algorithm -/

section Blocks

variable {K : Type u} [Field K] {m r : ℕ}

variable (M : BilinearAlgorithm K 3 2 m r)

open Classical in
/-- The `a`-points of `Y`. -/
def Ypts : Finset (Fin 3 → K) := (Yset M).image (aPt M)

open Classical in
/-- The `Y`-sites over the point `P`. -/
def fiberY (P : Fin 3 → K) : Finset (Fin r) := (Yset M).filter fun s => aPt M s = P

theorem mem_fiberY {P : Fin 3 → K} {s : Fin r} : s ∈ fiberY M P ↔ s ∈ Yset M ∧ aPt M s = P := by
  classical
  simp [fiberY]

theorem mem_Ypts {P : Fin 3 → K} : P ∈ Ypts M ↔ ∃ s ∈ Yset M, aPt M s = P := by
  classical
  simp [Ypts]

/-- `G P = span {h_s : s ∈ Y, a_s = P}`. -/
def Gsp (f : Fin 3 → H M) (P : Fin 3 → K) : Submodule K (Fin 3 → K) :=
  Submodule.span K (vals M f '' (fiberY M P : Set (Fin r)))

/-- `h ↦ P² ⊗ h`. -/
def sqTens (P : Fin 3 → K) : (Fin 3 → K) →ₗ[K] Ten3 K where
  toFun h := pureSq P h
  map_add' h h' := by
    funext i j l
    simp only [pureSq_apply, Pi.add_apply]
    ring
  map_smul' c h := by
    funext i j l
    simp only [pureSq_apply, Pi.smul_apply, smul_eq_mul, RingHom.id_apply]
    ring

@[simp] theorem sqTens_apply (P h : Fin 3 → K) : sqTens P h = pureSq P h := rfl

/-- The block `X P = P² ⊗ G P`. -/
def Xsp (f : Fin 3 → H M) (P : Fin 3 → K) : Submodule K (Ten3 K) := (Gsp M f P).map (sqTens P)

theorem Xsp_eq_span (f : Fin 3 → H M) (P : Fin 3 → K) :
    Xsp M f P = Submodule.span K (rowZ M f '' (fiberY M P : Set (Fin r))) := by
  rw [Xsp, Gsp, Submodule.map_span, ← Set.image_comp]
  congr 1
  refine Set.image_congr fun s hs => ?_
  have h := ((mem_fiberY M).mp hs).2
  simp only [Function.comp_apply, sqTens_apply, rowZ_eq_pureSq, h]

theorem rowZ_mem_Xsp (f : Fin 3 → H M) {P : Fin 3 → K} {s : Fin r} (hs : s ∈ fiberY M P) :
    rowZ M f s ∈ Xsp M f P := by
  rw [Xsp_eq_span]
  exact Submodule.subset_span ⟨s, hs, rfl⟩

/-- The linear form `g ↦ v ⬝ᵥ g`. -/
def dotL (v : Fin 3 → K) : (Fin 3 → K) →ₗ[K] K where
  toFun g := v ⬝ᵥ g
  map_add' g g' := dotProduct_add v g g'
  map_smul' c g := by simp [dotProduct_smul]

/-- `G P ⊆ (P^[2])^⊥` once every `h_s` over `P` is orthogonal to `P^[2]`. -/
theorem Gsp_le_ker (f : Fin 3 → H M) (P : Fin 3 → K)
    (h : ∀ s, sqVec (aPt M s) ⬝ᵥ vals M f s = 0) : Gsp M f P ≤ LinearMap.ker (dotL (sqVec P)) := by
  rw [Gsp, Submodule.span_le]
  rintro _ ⟨s, hs, rfl⟩
  have hP := ((mem_fiberY M).mp hs).2
  change sqVec P ⬝ᵥ vals M f s = 0
  rw [← hP]
  exact h s

theorem finrank_ker_dotL (v : Fin 3 → K) (hv : v 0 = 1) :
    finrank K (LinearMap.ker (dotL v)) = 2 := by
  have hsurj : Function.Surjective (dotL v) := by
    intro c
    refine ⟨c • Pi.single 0 1, ?_⟩
    simp [dotL, dotProduct_smul, hv]
  have h := LinearMap.finrank_range_add_finrank_ker (dotL v)
  rw [LinearMap.range_eq_top.mpr hsurj, finrank_top, Module.finrank_self,
    Module.finrank_fin_fun] at h
  omega

/-- The companion operator `(u, w) ↦ (w, N u + T w)` on `V × V`. -/
def companion {V : Type*} [AddCommGroup V] [Module K V] (T N : Module.End K V) :
    Module.End K (V × V) :=
  LinearMap.prod (LinearMap.snd K V V) (N.comp (LinearMap.fst K V V) + T.comp (LinearMap.snd K V V))

@[simp] theorem companion_apply {V : Type*} [AddCommGroup V] [Module K V] (T N : Module.End K V)
    (x : V × V) : companion T N x = (x.2, N x.1 + T x.2) := rfl

end Blocks

/-! ## The block model for ⟨3,2,9⟩ -/

section Nine

variable {k : Type u} [Field k]
variable {alg : BilinearAlgorithm k 3 2 9 44} {M : BilinearAlgorithm (RatFunc k) 3 2 9 44}

local notation "F" => RatFunc k
local notation "V" => (Fin 44 → RatFunc k)

variable {f : Fin 3 → H M}

theorem aPt_zero (hs : Scaled M) (s : Fin 44) : aPt M s 0 = 1 :=
  congrFun (decomp_aVec_zero M hs) s

/-- `P₀ = 1` for every `Y`-point. -/
theorem Ypts_zero (hs : Scaled M) {P : Fin 3 → F} (hP : P ∈ Ypts M) : P 0 = 1 := by
  obtain ⟨s, -, rfl⟩ := (mem_Ypts M).mp hP
  exact aPt_zero hs s

theorem not_mem_Om_of_Y {s : Fin 44} (hs : s ∈ Yset M) : s ∉ Om M :=
  fun hO => R328.fas_not_mem_Y_of_Om M hO hs

theorem mem_Y_of_not_Om (hs : Scaled M) {s : Fin 44} (h : s ∉ Om M) : s ∈ Yset M :=
  (R328.fas_mem_Y_or_Om M hs s).resolve_right h

/-- The point of `s` in the fibre coordinates `(a₁, a₂)`. -/
theorem pointOf_eq_iff (hs : Scaled M) {P : Fin 3 → F} (hP : P 0 = 1) (s : Fin 44) :
    pointOf (aVec M 1) (aVec M 2) s = ![P 1, P 2] ↔ aPt M s = P := by
  constructor
  · intro h
    funext i
    fin_cases i
    · simp only [Fin.zero_eta, Fin.isValue]
      rw [aPt_zero hs, hP]
    · simpa [pointOf, aPt] using congrFun h 0
    · simpa [pointOf, aPt] using congrFun h 1
  · rintro rfl
    funext i
    fin_cases i <;> rfl

/-- The block `X P` as a subspace of `V`. -/
def Xblk (M : BilinearAlgorithm (RatFunc k) 3 2 9 44) (f : Fin 3 → H M) (P : Fin 3 → F) :
    Submodule F (rowSpace F) :=
  (Xsp M f P).comap (rowSpace F).subtype

theorem Xsp_le (hf : DiagWitness M f) (P : Fin 3 → F) : Xsp M f P ≤ rowSpace F := by
  rw [Xsp_eq_span, Submodule.span_le]
  rintro _ ⟨s, -, rfl⟩
  exact rowZ_mem hf s

theorem rowZ_mem_Xblk (hf : DiagWitness M f) {P : Fin 3 → F} {s : Fin 44} (hs : s ∈ fiberY M P) :
    (⟨rowZ M f s, rowZ_mem hf s⟩ : rowSpace F) ∈ Xblk M f P :=
  rowZ_mem_Xsp M f hs

/-- A functional on `V` vanishing at the `z_s` over `P` vanishes on `X P`. -/
theorem dual_eq_on_Xblk (hf : DiagWitness M f) (P : Fin 3 → F) (φ ψ : Module.Dual F (rowSpace F))
    (h : ∀ s ∈ fiberY M P, φ ⟨rowZ M f s, rowZ_mem hf s⟩ = ψ ⟨rowZ M f s, rowZ_mem hf s⟩)
    (x : rowSpace F) (hx : x ∈ Xblk M f P) : φ x = ψ x := by
  have hx' : (x : Ten3 F) ∈ Submodule.span F (rowZ M f '' (fiberY M P : Set (Fin 44))) := by
    rw [← Xsp_eq_span]
    exact hx
  refine dual_eq_of_span (fun u hu => ?_) φ ψ (fun u hu => ?_) x hx'
  · obtain ⟨s, -, rfl⟩ := hu
    exact rowZ_mem hf s
  · obtain ⟨s, hs, rfl⟩ := hu
    exact h s hs

section CharTwo

variable [CharP k 2]

/-- `h_s ≠ 0` for `s ∈ Y`: otherwise `S` vanishes at `s`, hence so do `K″ = K′ ⊕ K^Ω` and
`b₀K′`, against `K″ + b₀K′ = K^44`. -/
theorem vals_ne_zero_Y (hA : CaseA alg M) (hf : DiagWitness M f) {s : Fin 44}
    (hs : s ∈ Yset M) : vals M f s ≠ 0 := by
  intro h0
  have hz : (⟨rowZ M f s, rowZ_mem hf s⟩ : rowSpace F) = 0 := by
    apply Subtype.ext
    funext i j l
    simp [rowZ_eq_pureSq, pureSq_apply, h0]
  have hK : Kprime M ≤ LinearMap.ker (LinearMap.proj s : V →ₗ[F] F) := by
    intro v hv
    rw [← (frame_dims hA).1] at hv
    obtain ⟨φ, hφ⟩ := exists_rowEval_eq hA hf hv
    rw [LinearMap.mem_ker, LinearMap.proj_apply, ← hφ s, hz, map_zero]
  have hsplit := frame_split hA
  have hKpp : Kpp M ≤ LinearMap.ker (LinearMap.proj s : V →ₗ[F] F) := by
    rw [← hsplit.kpp_eq]
    refine sup_le hK fun v hv => ?_
    exact (mem_KOn.mp hv) s (not_mem_Om_of_Y hs)
  have hb : (Kprime M).map (LinearMap.mulLeft F (bVec M 0)) ≤
      LinearMap.ker (LinearMap.proj s : V →ₗ[F] F) := by
    rintro _ ⟨v, hv, rfl⟩
    have := hK hv
    simp only [LinearMap.mem_ker, LinearMap.proj_apply, LinearMap.mulLeft_apply,
      Pi.mul_apply] at this ⊢
    rw [this, mul_zero]
  have htop := sup_le hKpp hb
  rw [hsplit.kpp_sup_b0] at htop
  have h1 := htop (Submodule.mem_top (x := Pi.single s 1))
  simp at h1

/-- `1 ≤ dim G P ≤ 2` and `G P ⊆ (P^[2])^⊥`. -/
theorem Gsp_props (hA : CaseA alg M) (hf : DiagWitness M f) {P : Fin 3 → F} (hP : P ∈ Ypts M) :
    (∀ g ∈ Gsp M f P, sqVec P ⬝ᵥ g = 0) ∧
      1 ≤ finrank F (Gsp M f P) ∧ finrank F (Gsp M f P) ≤ 2 := by
  have hle := Gsp_le_ker M f P hf.diagZeros.1
  refine ⟨fun g hg => hle hg, ?_, ?_⟩
  · obtain ⟨s, hsY, rfl⟩ := (mem_Ypts M).mp hP
    rw [Nat.one_le_iff_ne_zero]
    intro h0
    rw [Submodule.finrank_eq_zero] at h0
    have hmem : vals M f s ∈ Gsp M f (aPt M s) :=
      Submodule.subset_span ⟨s, (mem_fiberY M).mpr ⟨hsY, rfl⟩, rfl⟩
    rw [h0, Submodule.mem_bot] at hmem
    exact vals_ne_zero_Y hA hf hsY hmem
  · have h2 := Submodule.finrank_mono hle
    have hsq : sqVec P 0 = 1 := by
      simp [sqVec, Ypts_zero hA.scaled hP]
    rwa [finrank_ker_dotL _ hsq] at h2

open Classical in
/-- For every functional `φ` and every point `P` with `P₀ = 1` there is a functional that agrees
with `φ` at the `z_s` over `P` and vanishes at the other `Y`-rows. -/
theorem exists_fiber_functional (hA : CaseA alg M) (hf : DiagWitness M f)
    (φ : Module.Dual F (rowSpace F)) {P : Fin 3 → F} (hP : P 0 = 1) :
    ∃ ψ : Module.Dual F (rowSpace F), ∀ s ∈ Yset M,
      ψ ⟨rowZ M f s, rowZ_mem hf s⟩ =
        if aPt M s = P then φ ⟨rowZ M f s, rowZ_mem hf s⟩ else 0 := by
  classical
  have hs := hA.scaled
  set v : V := fun s => φ ⟨rowZ M f s, rowZ_mem hf s⟩ with hv
  have hvK : v ∈ Kprime M := by
    rw [← (frame_dims hA).1]
    exact rowEval_mem hA hf φ
  have hmod : IsAModule M (Kpp M) := zero_d_isAModule M hs hA.d_eq
  have hχ : fiberInd (aVec M 1) (aVec M 2) ![P 1, P 2] * v ∈ Kpp M :=
    fiberInd_mul_mem _ _ (Kpp M) hmod _ (decomp_Kprime_le_Kpp M hvK)
  rw [← (frame_split hA).kpp_eq, Submodule.mem_sup] at hχ
  obtain ⟨w, hw, ω, hω, hwω⟩ := hχ
  rw [← (frame_dims hA).1] at hw
  obtain ⟨ψ, hψ⟩ := exists_rowEval_eq hA hf hw
  refine ⟨ψ, fun s hsY => ?_⟩
  have hωs : ω s = 0 := (mem_KOn.mp hω) s (not_mem_Om_of_Y hsY)
  have hs' := congrFun hwω s
  simp only [Pi.add_apply, Pi.mul_apply, hωs, add_zero, fiberInd] at hs'
  rw [hψ s, hs']
  simp only [pointOf_eq_iff hs hP]
  split_ifs <;> simp [hv]

/-- The blocks span `V`. -/
theorem iSup_Xblk (hA : CaseA alg M) (hf : DiagWitness M f) :
    ⨆ P : Ypts M, Xblk M f P.1 = ⊤ := by
  classical
  by_contra hne
  obtain ⟨φ, hφ0, hle⟩ := Submodule.exists_le_ker_of_lt_top _ (lt_top_iff_ne_top.mpr hne)
  have hY : ∀ s ∈ Yset M, φ ⟨rowZ M f s, rowZ_mem hf s⟩ = 0 := by
    intro s hs
    have hP : aPt M s ∈ Ypts M := (mem_Ypts M).mpr ⟨s, hs, rfl⟩
    have hmem := rowZ_mem_Xblk hf ((mem_fiberY M).mpr ⟨hs, rfl⟩)
    exact hle ((le_iSup (fun P : Ypts M => Xblk M f P.1) ⟨_, hP⟩) hmem)
  have hv := rowEval_mem hA hf φ
  rw [(frame_dims hA).1] at hv
  have hΩ : (fun s => φ ⟨rowZ M f s, rowZ_mem hf s⟩) ∈ KOn (Om M) :=
    mem_KOn.mpr fun s hs => hY s (mem_Y_of_not_Om hA.scaled hs)
  have h0 := Submodule.disjoint_def.mp (frame_split hA).disjoint _ hv hΩ
  apply hφ0
  apply rowEvalL_injective hA hf
  rw [map_zero]
  exact h0

/-- The blocks are independent. -/
theorem iSupIndep_Xblk (hA : CaseA alg M) (hf : DiagWitness M f) :
    iSupIndep fun P : Ypts M => Xblk M f P.1 := by
  classical
  rw [iSupIndep_def]
  intro P
  rw [Submodule.disjoint_def]
  intro x hx hx'
  rw [← Module.forall_dual_apply_eq_zero_iff F x]
  intro φ
  obtain ⟨ψ, hψ⟩ := exists_fiber_functional hA hf φ (Ypts_zero hA.scaled P.2)
  have h1 : φ x = ψ x := by
    refine dual_eq_on_Xblk hf P.1 φ ψ (fun s hs => ?_) x hx
    obtain ⟨hsY, hsP⟩ := (mem_fiberY M).mp hs
    rw [hψ s hsY, ite_eq_left hsP]
  have h2 : (⨆ (j : Ypts M) (_ : j ≠ P), Xblk M f j.1) ≤ LinearMap.ker ψ := by
    refine iSup₂_le fun j hj y hy => ?_
    rw [LinearMap.mem_ker]
    refine (dual_eq_on_Xblk hf j.1 ψ 0 (fun s hs => ?_) y hy).trans rfl
    obtain ⟨hsY, hsj⟩ := (mem_fiberY M).mp hs
    rw [hψ s hsY, ite_eq_right, LinearMap.zero_apply]
    intro hsP
    exact hj (Subtype.ext (hsj.symm.trans hsP))
  rw [h1]
  exact h2 hx'

open Classical in
/-- **`V` is the inner direct sum of the blocks.** -/
theorem isInternal_Xblk (hA : CaseA alg M) (hf : DiagWitness M f) :
    DirectSum.IsInternal fun P : Ypts M => Xblk M f P.1 := by
  classical
  exact (DirectSum.isInternal_submodule_iff_iSupIndep_and_iSup_eq_top _).mpr
    ⟨iSupIndep_Xblk hA hf, iSup_Xblk hA hf⟩

/-! ### `K″|_Y` and the splitting `K^Y = K″|_Y ⊕ b₀ K″|_Y` -/

/-- `K′|_Y`, embedded in `K^44`. -/
def KprY (M : BilinearAlgorithm (RatFunc k) 3 2 9 44) : Submodule F V :=
  (Kprime M).map (onSet (Yset M))

omit [CharP k 2] in
theorem onSet_Y_Kpp (hA : CaseA alg M) {u : V} (hu : u ∈ Kpp M) : onSet (Yset M) u ∈ KprY M := by
  rw [← (frame_split hA).kpp_eq, Submodule.mem_sup] at hu
  obtain ⟨w, hw, ω, hω, rfl⟩ := hu
  have hωY : onSet (Yset M) ω = 0 := by
    funext s
    rw [onSet_apply]
    split_ifs with hs
    · exact (mem_KOn.mp hω) s (not_mem_Om_of_Y hs)
    · rfl
  rw [map_add, hωY, add_zero]
  exact ⟨w, hw, rfl⟩

omit [CharP k 2] in
theorem fiberInd_mul_KprY (hA : CaseA alg M) (ξ : Fin 2 → F) {x : V} (hx : x ∈ KprY M) :
    fiberInd (aVec M 1) (aVec M 2) ξ * x ∈ KprY M := by
  obtain ⟨w, hw, rfl⟩ := hx
  rw [← K327.onSet_mul]
  exact onSet_Y_Kpp hA (fiberInd_mul_mem _ _ (Kpp M) (zero_d_isAModule M hA.scaled hA.d_eq) ξ
    (decomp_Kprime_le_Kpp M hw))

omit [CharP k 2] in
theorem KOn_Y_le (hA : CaseA alg M) :
    KOn (Yset M) ≤ KprY M ⊔ (KprY M).map (LinearMap.mulLeft F (bVec M 0)) := by
  intro v hv
  have htop : v ∈ Kpp M ⊔ (Kprime M).map (LinearMap.mulLeft F (bVec M 0)) := by
    rw [(frame_split hA).kpp_sup_b0]
    exact Submodule.mem_top
  obtain ⟨u, hu, _, ⟨w, hw, rfl⟩, huw⟩ := Submodule.mem_sup.mp htop
  rw [← K327.onSet_of_mem_KOn hv, ← huw, map_add]
  refine Submodule.add_mem_sup (onSet_Y_Kpp hA hu) ⟨onSet (Yset M) w, ⟨w, hw, rfl⟩, ?_⟩
  simp only [LinearMap.mulLeft_apply]
  exact (K327.onSet_mul _ _ _).symm

omit [CharP k 2] in
theorem finrank_KprY (hA : CaseA alg M) : finrank F (KprY M) = 17 := by
  have hinj : Function.Injective ((onSet (Yset M)).domRestrict (Kprime M)) := by
    rw [← LinearMap.ker_eq_bot, LinearMap.ker_eq_bot']
    intro w hw
    have hw' : onSet (Yset M) (w : V) = 0 := hw
    have hΩ : (w : V) ∈ KOn (Om M) := by
      rw [mem_KOn]
      intro s hs
      have := congrFun hw' s
      rwa [onSet_apply, ite_eq_left (mem_Y_of_not_Om hA.scaled hs)] at this
    exact Subtype.ext (Submodule.disjoint_def.mp (frame_split hA).disjoint _ w.2 hΩ)
  rw [KprY, ← LinearMap.range_domRestrict, LinearMap.finrank_range_of_inj hinj, finrank_Kprime hA]

omit [CharP k 2] in
/-- `m', m'' ∈ K″|_Y` with `b₀ m' = m''` vanish. -/
theorem KprY_split_unique (hA : CaseA alg M) {m' m'' : V} (h1 : m' ∈ KprY M) (h2 : m'' ∈ KprY M)
    (h : bVec M 0 * m' - m'' = 0) : m' = 0 ∧ m'' = 0 := by
  obtain ⟨τ, ν, -, -, huniq⟩ := split_operators (Yset M) (KprY M) (bVec M 0)
    (by rintro _ ⟨w, -, rfl⟩; exact onSet_mem_KOn _ _) (KOn_Y_le hA)
    (by rw [finrank_KprY hA, (frame_split hA).card_Y])
  have := huniq 0 (Submodule.zero_mem _) m' h1 m'' h2 (by rw [h, mul_zero])
  rw [map_zero, map_zero] at this
  exact ⟨this.1.symm, this.2.symm⟩

theorem rowEval_onSet_mem (hA : CaseA alg M) (hf : DiagWitness M f)
    (φ : Module.Dual F (rowSpace F)) :
    onSet (Yset M) (fun s => φ ⟨rowZ M f s, rowZ_mem hf s⟩) ∈ KprY M := by
  have hv := rowEval_mem hA hf φ
  rw [(frame_dims hA).1] at hv
  exact ⟨_, hv, rfl⟩

/-- On `Y`, in `V`: `β T z_s − N z_s = β² z_s`. -/
theorem rowY_identity_V (hA : CaseA alg M) (hf : DiagWitness M f) {s : Fin 44}
    (hs : s ∈ Yset M) :
    bVec M 0 s • rowT hA hf ⟨rowZ M f s, rowZ_mem hf s⟩ - rowN hA hf ⟨rowZ M f s, rowZ_mem hf s⟩ =
      (bVec M 0 s) ^ 2 • (⟨rowZ M f s, rowZ_mem hf s⟩ : rowSpace F) := by
  apply Subtype.ext
  simp only [Submodule.coe_sub, Submodule.coe_smul, rowT_rowZ, rowN_rowZ]
  exact rowY_identity hA hs

/-- If `φ` vanishes at the `z_s` over `P`, so do `φ ∘ T` and `φ ∘ N`. -/
theorem fiber_vanish_TN (hA : CaseA alg M) (hf : DiagWitness M f) {P : Fin 3 → F} (hP : P 0 = 1)
    (φ : Module.Dual F (rowSpace F))
    (hφ : ∀ s ∈ fiberY M P, φ ⟨rowZ M f s, rowZ_mem hf s⟩ = 0) :
    ∀ s ∈ fiberY M P, φ (rowT hA hf ⟨rowZ M f s, rowZ_mem hf s⟩) = 0 ∧
      φ (rowN hA hf ⟨rowZ M f s, rowZ_mem hf s⟩) = 0 := by
  classical
  have hs := hA.scaled
  set χ := fiberInd (aVec M 1) (aVec M 2) ![P 1, P 2] with hχdef
  set m := onSet (Yset M) (fun s => φ ⟨rowZ M f s, rowZ_mem hf s⟩)
  set τ' := onSet (Yset M) (fun s => (φ.comp (rowT hA hf)) ⟨rowZ M f s, rowZ_mem hf s⟩)
  set ν' := onSet (Yset M) (fun s => (φ.comp (rowN hA hf)) ⟨rowZ M f s, rowZ_mem hf s⟩)
  have hχ : ∀ s, χ s = if aPt M s = P then 1 else 0 := by
    intro s
    simp only [hχdef, fiberInd, pointOf_eq_iff hs hP]
  have hid : bVec M 0 * τ' - ν' = bVec M 0 * bVec M 0 * m := by
    funext s
    simp only [τ', ν', m, Pi.sub_apply, Pi.mul_apply, onSet_apply, LinearMap.comp_apply]
    split_ifs with hsY
    · have := congrArg φ (rowY_identity_V hA hf hsY)
      simp only [map_sub, map_smul, smul_eq_mul] at this
      linear_combination this
    · ring
  have hχm : χ * m = 0 := by
    funext s
    simp only [m, Pi.mul_apply, onSet_apply, hχ, Pi.zero_apply]
    split_ifs with h1 h2
    · rw [hφ s ((mem_fiberY M).mpr ⟨h2, h1⟩), mul_zero]
    · rw [mul_zero]
    · rw [zero_mul]
    · rw [zero_mul]
  have hsplit : bVec M 0 * (χ * τ') - χ * ν' = 0 := by
    have : bVec M 0 * (χ * τ') - χ * ν' = χ * (bVec M 0 * τ' - ν') := by ring
    rw [this, hid, show χ * (bVec M 0 * bVec M 0 * m) = bVec M 0 * bVec M 0 * (χ * m) by ring,
      hχm, mul_zero]
  obtain ⟨hτ, hν⟩ := KprY_split_unique hA
    (fiberInd_mul_KprY hA _ (rowEval_onSet_mem hA hf _))
    (fiberInd_mul_KprY hA _ (rowEval_onSet_mem hA hf _)) hsplit
  intro s hsP
  obtain ⟨hsY, hsa⟩ := (mem_fiberY M).mp hsP
  have hχs : fiberInd (aVec M 1) (aVec M 2) ![P 1, P 2] s = 1 := by
    simp only [fiberInd, pointOf_eq_iff hs hP, hsa, ↓reduceIte]
  have e1 := congrFun hτ s
  have e2 := congrFun hν s
  simp only [Pi.mul_apply, Pi.zero_apply] at e1 e2
  rw [hχs, one_mul] at e1 e2
  simp only [τ', ν', onSet_apply, hsY, ↓reduceIte, LinearMap.comp_apply] at e1 e2
  exact ⟨e1, e2⟩

/-- `T` and `N` preserve every block. -/
theorem rowTN_mem_Xblk (hA : CaseA alg M) (hf : DiagWitness M f) {P : Fin 3 → F} (hP : P 0 = 1)
    {x : rowSpace F} (hx : x ∈ Xblk M f P) :
    rowT hA hf x ∈ Xblk M f P ∧ rowN hA hf x ∈ Xblk M f P := by
  have key : ∀ (A : Module.End F (rowSpace F)),
      (∀ φ : Module.Dual F (rowSpace F),
        (∀ s ∈ fiberY M P, φ ⟨rowZ M f s, rowZ_mem hf s⟩ = 0) →
          ∀ s ∈ fiberY M P, φ (A ⟨rowZ M f s, rowZ_mem hf s⟩) = 0) → A x ∈ Xblk M f P := by
    intro A hA'
    by_contra hnot
    obtain ⟨φ, hφx, hle⟩ := Submodule.exists_le_ker_of_notMem hnot
    have hφ : ∀ s ∈ fiberY M P, φ ⟨rowZ M f s, rowZ_mem hf s⟩ = 0 :=
      fun s hs => hle (rowZ_mem_Xblk hf hs)
    apply hφx
    exact dual_eq_on_Xblk hf P (φ.comp A) 0 (fun s hs => hA' φ hφ s hs) x hx
  exact ⟨key _ fun φ hφ s hs => (fiber_vanish_TN hA hf hP φ hφ s hs).1,
    key _ fun φ hφ s hs => (fiber_vanish_TN hA hf hP φ hφ s hs).2⟩

/-! ### The companion eigenbasis -/

/-- `(z_s, β_s z_s)` for `s ∈ Y`, `β_s = b₀(s)`. -/
def eigVec (hf : DiagWitness M f) (s : Yset M) : rowSpace F × rowSpace F :=
  (⟨rowZ M f s, rowZ_mem hf s⟩, bVec M 0 s • ⟨rowZ M f s, rowZ_mem hf s⟩)

theorem eigVec_linearIndependent (hA : CaseA alg M) (hf : DiagWitness M f) :
    LinearIndependent F (eigVec hf) := by
  classical
  rw [Fintype.linearIndependent_iff]
  intro g hg s0
  have h1 : ∑ s : Yset M, g s • (⟨rowZ M f s, rowZ_mem hf s⟩ : rowSpace F) = 0 := by
    have := congrArg Prod.fst hg
    simpa [eigVec, Prod.fst_sum] using this
  have h2 : ∑ s : Yset M, (g s * bVec M 0 s) • (⟨rowZ M f s, rowZ_mem hf s⟩ : rowSpace F) = 0 := by
    have := congrArg Prod.snd hg
    simpa [eigVec, Prod.snd_sum, mul_smul] using this
  have hK : ∀ w ∈ Kprime M, (∑ s : Yset M, g s * w s = 0) ∧
      ∑ s : Yset M, g s * bVec M 0 s * w s = 0 := by
    intro w hw
    rw [← (frame_dims hA).1] at hw
    obtain ⟨φ, hφ⟩ := exists_rowEval_eq hA hf hw
    constructor
    · have := congrArg φ h1
      rw [map_sum, map_zero] at this
      simpa only [map_smul, smul_eq_mul, hφ] using this
    · have := congrArg φ h2
      rw [map_sum, map_zero] at this
      simpa only [map_smul, smul_eq_mul, hφ] using this
  have hsingle : (Pi.single (s0 : Fin 44) (1 : F) : V) ∈ KOn (Yset M) := by
    rw [mem_KOn]
    intro t ht
    rw [Pi.single_apply, ite_eq_right]
    rintro rfl
    exact ht s0.2
  obtain ⟨_, ⟨w1, hw1, rfl⟩, _, ⟨_, ⟨w2, hw2, rfl⟩, rfl⟩, hsum⟩ :=
    Submodule.mem_sup.mp (KOn_Y_le hA hsingle)
  have hval : ∀ s : Yset M, (Pi.single (s0 : Fin 44) (1 : F) : V) s =
      w1 s + bVec M 0 s * w2 s := by
    intro s
    rw [← hsum]
    simp [onSet_apply, s.2]
  have hg0 : g s0 = ∑ s : Yset M, g s * (Pi.single (s0 : Fin 44) (1 : F) : V) s := by
    rw [Finset.sum_eq_single s0]
    · simp
    · intro s _ hs
      rw [Pi.single_apply, ite_eq_right (fun h => hs (Subtype.ext h)), mul_zero]
    · intro h
      exact absurd (Finset.mem_univ s0) h
  rw [hg0]
  simp only [hval, mul_add, Finset.sum_add_distrib]
  rw [(hK w1 hw1).1, zero_add]
  have := (hK w2 hw2).2
  rw [← this]
  refine Finset.sum_congr rfl fun s _ => ?_
  ring

theorem companion_eigVec (hA : CaseA alg M) (hf : DiagWitness M f) (s : Yset M) :
    companion (rowT hA hf) (rowN hA hf) (eigVec hf s) = bVec M 0 s • eigVec hf s := by
  have hid := rowY_identity_V hA hf s.2
  have h2 : (2 : F) = 0 := two_eq_zero_ratFunc
  simp only [companion_apply, eigVec, Prod.smul_mk]
  refine Prod.ext rfl ?_
  simp only [map_smul]
  set z : rowSpace F := ⟨rowZ M f s, rowZ_mem hf s⟩
  calc rowN hA hf z + bVec M 0 s • rowT hA hf z
      = (bVec M 0 s • rowT hA hf z - rowN hA hf z) + (2 : F) • rowN hA hf z := by
        rw [two_smul]
        abel
    _ = bVec M 0 s • bVec M 0 s • z := by
        rw [h2, zero_smul, add_zero, hid, pow_two, mul_smul]

omit [CharP k 2] in
theorem Yset_nonempty (hA : CaseA alg M) : Nonempty (Yset M) :=
  Finset.Nonempty.coe_sort (Finset.card_pos.mp (by rw [(frame_split hA).card_Y]; norm_num))

/-- The companion eigenbasis of `V × V`, indexed by `Y`. -/
def eigenBasis (hA : CaseA alg M) (hf : DiagWitness M f) :
    Basis (Yset M) F (rowSpace F × rowSpace F) :=
  haveI := Yset_nonempty hA
  basisOfLinearIndependentOfCardEqFinrank (eigVec_linearIndependent hA hf) (by
    rw [Fintype.card_coe, (frame_split hA).card_Y, Module.finrank_prod, finrank_rowSpace])

@[simp] theorem coe_eigenBasis (hA : CaseA alg M) (hf : DiagWitness M f) :
    ⇑(eigenBasis hA hf) = eigVec hf :=
  haveI := Yset_nonempty hA
  coe_basisOfLinearIndependentOfCardEqFinrank _ _

/-! ### The bundled block model -/

open Classical in
/-- The block model of item 9 for a row model `R`. -/
structure BlockModel {hf : DiagWitness M f} (R : RowModel hf) : Prop where
  point_zero : ∀ P ∈ Ypts M, P 0 = 1
  X_eq : ∀ P, Xsp M f P = (Gsp M f P).map (sqTens P)
  X_le : ∀ P, Xsp M f P ≤ rowSpace F
  G_perp : ∀ P, ∀ g ∈ Gsp M f P, sqVec P ⬝ᵥ g = 0
  finrank_G : ∀ P ∈ Ypts M, 1 ≤ finrank F (Gsp M f P) ∧ finrank F (Gsp M f P) ≤ 2
  isInternal : DirectSum.IsInternal fun P : Ypts M => Xblk M f P.1
  T_mem : ∀ P ∈ Ypts M, ∀ x ∈ Xblk M f P, R.T x ∈ Xblk M f P
  N_mem : ∀ P ∈ Ypts M, ∀ x ∈ Xblk M f P, R.N x ∈ Xblk M f P
  eigenbasis : ∃ B : Basis (Yset M) F (rowSpace F × rowSpace F), ∀ s : Yset M,
    B s = ((⟨rowZ M f s, rowZ_mem hf s⟩ : rowSpace F),
      bVec M 0 s • (⟨rowZ M f s, rowZ_mem hf s⟩ : rowSpace F)) ∧
    companion R.T R.N (B s) = bVec M 0 s • B s

/-- **Item 9.** -/
theorem block_model (hA : CaseA alg M) {hf : DiagWitness M f} (R : RowModel hf) :
    BlockModel R := by
  have hT := RowModel.T_eq hA R
  have hN := RowModel.N_eq hA R
  refine ⟨fun P hP => Ypts_zero hA.scaled hP, fun P => rfl, fun P => Xsp_le hf P,
    fun P g hg => LinearMap.mem_ker.mp (Gsp_le_ker M f P hf.diagZeros.1 hg),
    fun P hP => (Gsp_props hA hf hP).2, isInternal_Xblk hA hf, ?_, ?_, ?_⟩
  · intro P hP x hx
    rw [hT]
    exact (rowTN_mem_Xblk hA hf (Ypts_zero hA.scaled hP) hx).1
  · intro P hP x hx
    rw [hN]
    exact (rowTN_mem_Xblk hA hf (Ypts_zero hA.scaled hP) hx).2
  · refine ⟨eigenBasis hA hf, fun s => ⟨by rw [coe_eigenBasis]; rfl, ?_⟩⟩
    rw [hT, hN, coe_eigenBasis]
    exact companion_eigVec hA hf s

end CharTwo

end Nine

#print axioms mem_fiberY
#print axioms mem_Ypts
#print axioms sqTens_apply
#print axioms Xsp_eq_span
#print axioms rowZ_mem_Xsp
#print axioms Gsp_le_ker
#print axioms finrank_ker_dotL
#print axioms companion_apply
#print axioms aPt_zero
#print axioms Ypts_zero
#print axioms not_mem_Om_of_Y
#print axioms mem_Y_of_not_Om
#print axioms pointOf_eq_iff
#print axioms Xsp_le
#print axioms rowZ_mem_Xblk
#print axioms dual_eq_on_Xblk
#print axioms vals_ne_zero_Y
#print axioms Gsp_props
#print axioms exists_fiber_functional
#print axioms iSup_Xblk
#print axioms iSupIndep_Xblk
#print axioms isInternal_Xblk
#print axioms onSet_Y_Kpp
#print axioms fiberInd_mul_KprY
#print axioms KOn_Y_le
#print axioms finrank_KprY
#print axioms KprY_split_unique
#print axioms rowEval_onSet_mem
#print axioms rowY_identity_V
#print axioms fiber_vanish_TN
#print axioms rowTN_mem_Xblk
#print axioms eigVec_linearIndependent
#print axioms companion_eigVec
#print axioms Yset_nonempty
#print axioms coe_eigenBasis
#print axioms block_model

end YangBounds.Rigid
