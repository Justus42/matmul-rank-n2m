module

public import YangBounds.BinaryTightRank

@[expose] public section

/-! # The extended binary form `BinTightY` for the data of an algorithm

Prose sources: `erkundung/char2-allgemein/opus-lean-m19-bintight.md`, §§2, 3 and 5.

`BinaryTightRank` proves `not_binTightY`: no binary data satisfy `BinTightY`. Here we show that
the binary data of the tight frame of every binary algorithm for `⟨3,2,19⟩` of length `≤ 93`
do satisfy `BinTightY`. With `rank_m19_of_tightY` this gives `94 ≤ R_{F₂}(⟨3,2,19⟩)`.

The four new fields of `BinTightY`, all from the side of the field `F`:
* (a) rank two of `c_t` on `Ω` (`om_cross`): if the columns of `c_t` are dependent, then
  `ℓᵇ(t) ∥ ℓ(t)`, so `b(t) ∥ a(t)` and `t` is a point of `Y`;
* (b) `KQ` (`kq_of`): for `Y = Σ_ν A_ν B_ν` the syzygy reads `Σ_ν A_ν(ℓ,ℓ) h_ν = 0`, and the
  `ℓ`-quadratic evaluation is injective;
* (c) local generation (`locGen_of`): at a point `t` of `Y` with Fano point `P`, the vectors
  `ν ↦ (P × Q_ν(P))_k` give elements of the point kernel `H_P⁰`; the point kernels are direct,
  and dualising gives the decomposition;
* (d) the mixed rank (`hmix_of`): if `w · Σ_U U × Q_ν(U) = 0` for all `ν`, Lemma F (diagonal
  form) twice forces `y` into the span of the rows of the `B_ν`.

The basic identity (`crd_mem_iff`): `crd B y A s` lies in the binary kernel iff
`Σ_ν A_ν(ℓ,ℓ) h_ν + (s·ℓ) q(y) = 0` on all indices. -/

noncomputable section

namespace YangBounds.Slope.Binary

open S4BedingterAusschluss K327 Fam Module Brent

universe u

/-! ## Finite facts -/

set_option synthInstance.maxSize 2048 in
set_option synthInstance.maxHeartbeats 400000 in
theorem cross_minor : ∀ a b : Fano.V3, Fano.cross a b = 0 →
    ∀ i i' : Fin 3, a i * b i' = a i' * b i := by
  simp only [Fano.forall_V3]; decide

section FieldSide

variable {F : Type u} [Field F] [Algebra (ZMod 2) F] {m r : ℕ}
variable {M : BilinearAlgorithm F 3 2 m r} {C : Matrix (Fin 3) (Fin 3) F}

local notation "β" => algebraMap (ZMod 2) F

/-! ## (a) Rank two on `Ω` -/

/-- **(a)** On `Ω` the binary matrix `c_t` has rank two. -/
theorem om_cross (hs : Scaled M) (hC : C.det ≠ 0) (D : FrameData M C) {t : Fin r}
    (ht : t ∈ Om M) : Fano.cross (fun j => D.c t j 0) (fun j => D.c t j 1) ≠ 0 := by
  intro h0
  have hmin := cross_minor _ _ h0
  have key : ∀ j j', ellbV M C j t * ellV M C j' t = ellbV M C j' t * ellV M C j t := by
    intro j j'
    have e := congrArg β (hmin j j')
    simp only [map_mul] at e
    rw [D.hellb, D.hell, D.hellb, D.hell]
    simp only [Fin.sum_univ_two]
    linear_combination (D.lam t) ^ 2 * (D.w 0 * D.u 1 - D.w 1 * D.u 0) * e
  obtain ⟨j0, hj0⟩ := ell_ne_zero hs hC t
  set κ := ellbV M C j0 t / ellV M C j0 t with hκ
  have hb : ∀ j, ellbV M C j t = κ * ellV M C j t := by
    intro j
    rw [hκ, div_mul_eq_mul_div, eq_div_iff hj0]
    linear_combination key j j0
  have hv : C.mulVec (fun i => bVec M i t - κ * aVec M i t) = 0 := by
    funext j
    have := hb j
    simp only [ellbV, ellV, Finset.mul_sum] at this
    simp only [Matrix.mulVec, dotProduct, Pi.zero_apply, mul_sub, Finset.sum_sub_distrib, this]
    rw [sub_eq_zero]
    exact Finset.sum_congr rfl fun i _ => by ring
  have hz := Matrix.eq_zero_of_mulVec_eq_zero hC hv
  have hz' : ∀ i, bVec M i t = κ * aVec M i t := fun i =>
    sub_eq_zero.mp (congrFun hz i)
  have ha0 : aVec M 0 t = 1 := hs t
  have hb0 : bVec M 0 t = κ := by rw [hz' 0, ha0, mul_one]
  have hc : ∀ i, cVec M i t = 0 := by
    intro i
    simp only [cVec, Pi.sub_apply, Pi.mul_apply, hz' i, hb0]
    ring
  have h1 := ((scaled_basics_gen M hs).2.2.2.2 t).mpr ⟨hc 1, hc 2⟩
  have h2 := satzG_mem_Om.mp ht
  omega

/-! ## The basic identity -/

/-- `A(ℓ, ℓ) = Σ_{j,l} β(A_{jl}) ℓ_j ℓ_l` at the index `t`. -/
def quadF (M : BilinearAlgorithm F 3 2 m r) (C : Matrix (Fin 3) (Fin 3) F)
    (A : Fin 3 → Fin 3 → ZMod 2) (t : Fin r) : F :=
  ∑ j, ∑ l, β (A j l) * (ellV M C j t * ellV M C l t)

theorem bc_crd (B : Fin 6 → Fin 3 × Fin m → ZMod 2) (y : Fin m → ZMod 2)
    (A : Fin 6 → Fin 3 → Fin 3 → ZMod 2) (s : Fano.V3) (j : Fin 3) :
    row (Descent.bc (crd B y A s) : Fin 3 × Fin m → F) j =
      ∑ ν, ∑ l, β (A ν j l) • row (Descent.bc (B ν) : Fin 3 × Fin m → F) l +
        β (s j) • (Descent.bc y : Fin m → F) := by
  funext k
  simp [row, Descent.bc, crd, map_sum, Finset.sum_apply, Algebra.smul_def]

/-- **The basic identity.** `crd B y A s` lies in the binary kernel iff
`Σ_ν A_ν(ℓ,ℓ) h_ν + (s·ℓ) q(y) = 0`. -/
theorem crd_mem_iff (hTwo : (2 : F) = 0) (hs : Scaled M) (hC : C.det ≠ 0) (D : FrameData M C)
    (hU : Brent.brentU M = 0) (hQ : Brent.brentQ M = 0) (B : Fin 6 → Fin 3 × Fin m → ZMod 2)
    (hB : ∀ ν, (sysMat D).mulVec (B ν) = 0) (y : Fin m → ZMod 2)
    (A : Fin 6 → Fin 3 → Fin 3 → ZMod 2) (s : Fano.V3) :
    crd B y A s ∈ LinearMap.ker D.bin.syz.mulVecLin ↔
      ∀ t, ∑ ν, quadF M C (A ν) t * hOf M C (Descent.bc (B ν)) t +
        (∑ j, β (s j) * ellV M C j t) * jv M (Descent.bc y) t = 0 := by
  rw [LinearMap.mem_ker, Matrix.mulVecLin_apply, ← syz_bin]
  have e : (syzMat D).mulVec (crd B y A s) = 0 ↔
      (Descent.bc (crd B y A s) : Fin 3 × Fin m → F) ∈ Vsyz D := by
    rw [Vsyz, LinearMap.mem_ker, Matrix.mulVecLin_apply, Descent.mulVec_bc]
    exact ⟨fun h => by rw [h, Descent.bc_zero],
      fun h => Descent.bc_injective (h.trans Descent.bc_zero.symm)⟩
  rw [e, mem_Vsyz hTwo hs D hU hQ]
  have hBF (ν : Fin 6) : ((sysMat D).map β).mulVec (Descent.bc (B ν)) = 0 := by
    rw [Descent.mulVec_bc, hB, Descent.bc_zero]
  have hrow (j : Fin 3) (t : Fin r) : jv M (row (Descent.bc (crd B y A s)) j) t =
      ∑ ν, ∑ l, β (A ν j l) * (ellV M C l t * hOf M C (Descent.bc (B ν)) t) +
        β (s j) * jv M (Descent.bc y) t := by
    rw [bc_crd, ← Fam3.jL_apply, map_add, map_sum]
    simp only [map_sum, map_smul, Fam3.jL_apply, jv_eq_of_sys hTwo hs hC D _ (hBF _)]
    simp [Finset.sum_apply, Algebra.smul_def]
  have hsum (t : Fin r) : ∑ j, ellV M C j t * jv M (row (Descent.bc (crd B y A s)) j) t =
      ∑ ν, quadF M C (A ν) t * hOf M C (Descent.bc (B ν)) t +
        (∑ j, β (s j) * ellV M C j t) * jv M (Descent.bc y) t := by
    simp only [hrow, mul_add, Finset.sum_add_distrib, quadF, Finset.mul_sum, Finset.sum_mul]
    congr 1
    · rw [Finset.sum_comm]
      refine Finset.sum_congr rfl fun ν _ => Finset.sum_congr rfl fun j _ =>
        Finset.sum_congr rfl fun l _ => by ring
    · exact Finset.sum_congr rfl fun j _ => by ring
  constructor
  · intro h t
    rw [← hsum]
    simpa [Finset.sum_apply] using congrFun h t
  · intro h
    funext t
    have := hsum t
    rw [h t] at this
    simpa [Finset.sum_apply] using this

/-! ## (b) `KQ` -/

/-- The six coefficients of the quadratic form of `A` (upper-triangular order `qi, qj`). -/
def qco (A : Fin 3 → Fin 3 → ZMod 2) : Fin 6 → ZMod 2 :=
  ![A 0 0, A 0 1 + A 1 0, A 0 2 + A 2 0, A 1 1, A 1 2 + A 2 1, A 2 2]

theorem quadF_eq (A : Fin 3 → Fin 3 → ZMod 2) (t : Fin r) :
    quadF M C A t = ∑ k, β (qco A k) * (ellV M C (qi k) t * ellV M C (qj k) t) := by
  simp only [quadF, Fin.sum_univ_three, Fin.sum_univ_six, qco, qi, qj]
  simp
  ring

omit [Algebra (ZMod 2) F] in
theorem quad_eq_qco (A : Fin 3 → Fin 3 → ZMod 2) (U : Fano.V3) :
    quad A U = ∑ k, qco A k * (U (qi k) * U (qj k)) := by
  simp only [quad, bil_apply, Fin.sum_univ_three, Fin.sum_univ_six, qco, qi, qj]
  simp
  ring

theorem hOf_mem_H (hTwo : (2 : F) = 0) (hs : Scaled M) (hC : C.det ≠ 0) (D : FrameData M C)
    (B : Fin 3 × Fin m → ZMod 2) (hB : (sysMat D).mulVec B = 0) :
    hOf M C (Descent.bc B) ∈ S8.f0N M := by
  have hBF : ((sysMat D).map β).mulVec (Descent.bc B) = 0 := by
    rw [Descent.mulVec_bc, hB, Descent.bc_zero]
  exact mem_H_of_ell hs hC _ fun i => by
    rw [← jv_eq_of_sys hTwo hs hC D _ hBF i]; exact jv_mem_J _

/-- **(b) `KQ`.** If `Σ_ν A_ν B_ν` lies in the binary kernel, every `A_ν` has the zero
quadratic form. -/
theorem kq_of (hTwo : (2 : F) = 0) (hs : Scaled M) (hC : C.det ≠ 0) (D : FrameData M C)
    (hU : Brent.brentU M = 0) (hQ : Brent.brentQ M = 0)
    (hinj : Function.Injective (quadEvalL M C)) (B : Fin 6 → Fin 3 × Fin m → ZMod 2)
    (hB : ∀ ν, (sysMat D).mulVec (B ν) = 0)
    (hli : LinearIndependent F (fun ν => hOf M C (Descent.bc (B ν))))
    (A : Fin 6 → Fin 3 → Fin 3 → ZMod 2)
    (hA : crd B 0 A 0 ∈ LinearMap.ker D.bin.syz.mulVecLin) : ∀ ν U, quad (A ν) U = 0 := by
  have h0 := (crd_mem_iff hTwo hs hC D hU hQ B hB 0 A 0).mp hA
  have hH := fun ν => hOf_mem_H hTwo hs hC D (B ν) (hB ν)
  let g : Fin 6 → S8.f0N M := fun k => ∑ ν, β (qco (A ν) k) • ⟨_, hH ν⟩
  have hg : quadEvalL M C g = 0 := by
    funext t
    rw [quadEvalL_apply]
    have := h0 t
    simp only [Pi.zero_apply, map_zero, zero_mul, Finset.sum_const_zero, add_zero,
      quadF_eq] at this
    simp only [g, Finset.sum_apply, Pi.mul_apply, Submodule.coe_sum, Submodule.coe_smul,
      Pi.smul_apply, smul_eq_mul, Pi.zero_apply]
    rw [← this]
    simp only [Finset.mul_sum, Finset.sum_mul]
    rw [Finset.sum_comm]
    exact Finset.sum_congr rfl fun ν _ => Finset.sum_congr rfl fun k _ => by ring
  have hg0 := hinj (hg.trans (map_zero _).symm)
  intro ν U
  rw [quad_eq_qco]
  have hk : ∀ k, qco (A ν) k = 0 := by
    intro k
    have e := congrArg (fun f => ((f k : S8.f0N M) : Fin r → F)) hg0
    simp only [g, Submodule.coe_sum, Submodule.coe_smul, Pi.zero_apply,
      ZeroMemClass.coe_zero] at e
    have := Fintype.linearIndependent_iff.mp hli (fun ν => β (qco (A ν) k)) e ν
    exact beta_inj (F := F) (this.trans (map_zero _).symm)
  simp [hk]

/-! ## Local generation from direct point kernels (binary part) -/

/-- If `ker Φ ≤ ker f`, then `f` factors through `Φ`. -/
theorem exists_factor {K V W : Type*} [Field K] [AddCommGroup V] [Module K V] [AddCommGroup W]
    [Module K W] (Φ : V →ₗ[K] W) (f : V →ₗ[K] K) (h : LinearMap.ker Φ ≤ LinearMap.ker f) :
    ∃ g : W →ₗ[K] K, ∀ v, g (Φ v) = f v := by
  obtain ⟨ψ, hψ⟩ := LinearMap.exists_leftInverse_of_injective
    ((LinearMap.ker Φ).liftQ Φ le_rfl) (Submodule.ker_liftQ_eq_bot _ _ _ le_rfl)
  refine ⟨((LinearMap.ker Φ).liftQ f h).comp ψ, fun v => ?_⟩
  have e : ψ (Φ v) = Submodule.Quotient.mk v := by
    have := LinearMap.congr_fun hψ (Submodule.Quotient.mk v)
    simpa using this
  simp [e]

/-- `ω_U(a)_ν = Σ_k a_k (U × Q_ν(U))_k`. -/
def omg (Q : Fin 6 → Fano.V3 → Fano.V3) (U : Fano.V3) :
    (Fin 3 → ZMod 2) →ₗ[ZMod 2] (Fin 6 → ZMod 2) where
  toFun a ν := ∑ k, a k * Fano.cross U (Q ν U) k
  map_add' a b := by
    funext ν
    simp [add_mul, Finset.sum_add_distrib]
  map_smul' c a := by
    funext ν
    simp [Finset.mul_sum, mul_assoc]

theorem omg_apply (Q : Fin 6 → Fano.V3 → Fano.V3) (U : Fano.V3) (a : Fin 3 → ZMod 2)
    (ν : Fin 6) : omg Q U a ν = ∑ k, a k * Fano.cross U (Q ν U) k := rfl

theorem eps_comp (Q : Fin 6 → Fano.V3 → Fano.V3) (U : Fano.V3) (η : Fin 6 → ZMod 2)
    (k : Fin 3) : Fano.eps Q U η k = ∑ ν, η ν * Fano.cross U (Q ν U) k := by
  rw [Fano.eps_apply]
  have : Fano.cross U (∑ i, η i • Q i U) = ∑ i, η i • Fano.cross U (Q i U) := by
    change Fano.crossL U _ = _
    rw [map_sum]
    simp only [map_smul]
    rfl
  rw [this]
  simp [Finset.sum_apply]

theorem dot_omg (Q : Fin 6 → Fano.V3 → Fano.V3) (U : Fano.V3) (η : Fin 6 → ZMod 2)
    (a : Fin 3 → ZMod 2) : η ⬝ᵥ omg Q U a = ∑ k, a k * Fano.eps Q U η k := by
  simp only [dotProduct, omg_apply, eps_comp, Finset.mul_sum]
  rw [Finset.sum_comm]
  exact Finset.sum_congr rfl fun k _ => Finset.sum_congr rfl fun ν _ => by ring

theorem eps_eq_zero_of (Q : Fin 6 → Fano.V3 → Fano.V3) (U : Fano.V3) (η : Fin 6 → ZMod 2)
    (h : ∀ a, η ⬝ᵥ omg Q U a = 0) : Fano.eps Q U η = 0 := by
  funext k
  have := h (Pi.single k 1)
  rw [dot_omg] at this
  simpa [Pi.single_apply] using this

/-- `η ↦ η ⬝ x` as a linear functional. -/
def dotLin (η : Fin 6 → ZMod 2) : (Fin 6 → ZMod 2) →ₗ[ZMod 2] ZMod 2 where
  toFun x := η ⬝ᵥ x
  map_add' := dotProduct_add η
  map_smul' c x := by simp [dotProduct_smul]

/-- **Local generation from direct kernels.** If the spaces `ω_U(F₂³)` are independent, every
`η` decomposes into pieces that are parallel off one point. -/
theorem locGen_of_direct (Q : Fin 6 → Fano.V3 → Fano.V3)
    (hdir : ∀ a : Fano.V3 → Fin 3 → ZMod 2, ∑ U, omg Q U (a U) = 0 → ∀ U, omg Q U (a U) = 0) :
    Fano.LocGen Q := by
  classical
  intro η
  let Φ : (Fano.V3 → Fin 3 → ZMod 2) →ₗ[ZMod 2] (Fin 6 → ZMod 2) :=
    ∑ U, (omg Q U).comp (LinearMap.proj U)
  have hΦ : ∀ a, Φ a = ∑ U, omg Q U (a U) := by
    intro a
    simp [Φ, LinearMap.sum_apply]
  have hfac : ∀ P : Fano.V3, ∃ g : (Fin 6 → ZMod 2) →ₗ[ZMod 2] ZMod 2,
      ∀ a, g (Φ a) = η ⬝ᵥ omg Q P (a P) := by
    intro P
    refine exists_factor Φ ((dotLin η).comp ((omg Q P).comp (LinearMap.proj P))) ?_
    intro a ha
    rw [LinearMap.mem_ker, hΦ] at ha
    rw [LinearMap.mem_ker]
    simp [dotLin, hdir a ha P]
  choose g hg using hfac
  let e : Fano.V3 → Fin 6 → ZMod 2 := fun P ν => g P (Pi.single ν 1)
  have he : ∀ P x, e P ⬝ᵥ x = g P x := by
    intro P x
    conv_rhs => rw [show x = ∑ ν, x ν • Pi.single ν 1 by
      funext i; simp [Finset.sum_apply, Pi.single_apply]]
    simp [map_sum, dotProduct, e, mul_comm]
  have hsingle : ∀ (U : Fano.V3) (a : Fin 3 → ZMod 2), Φ (Pi.single U a) = omg Q U a := by
    intro U a
    rw [hΦ, Finset.sum_eq_single U]
    · simp
    · intro V _ hV
      simp [hV]
    · simp
  have hoff : ∀ P U a, U ≠ P → e P ⬝ᵥ omg Q U a = 0 := by
    intro P U a hU
    have := hg P (Pi.single U a)
    rw [hsingle] at this
    rw [he, this]
    simp [Ne.symm hU]
  have hon : ∀ P a, e P ⬝ᵥ omg Q P a = η ⬝ᵥ omg Q P a := by
    intro P a
    have := hg P (Pi.single P a)
    rw [hsingle] at this
    rw [he, this]
    simp
  let S := (Finset.univ : Finset Fano.V3).erase 0
  refine ⟨fun P => if P = 0 then η - ∑ V ∈ S, e V else e P, ?_, ?_⟩
  · rw [← Finset.add_sum_erase _ _ (Finset.mem_univ (0 : Fano.V3))]
    simp only [ite_true]
    rw [Finset.sum_congr rfl fun P hP => ite_eq_right_iff.mpr (fun h => absurd h (Finset.ne_of_mem_erase hP))]
    abel
  · intro P U hUP
    apply eps_eq_zero_of
    intro a
    by_cases hP : P = 0
    · subst hP
      simp only [ite_true]
      have hU0 : U ≠ 0 := hUP
      rw [sub_dotProduct, sum_dotProduct, Finset.sum_eq_single U]
      · rw [hon, sub_self]
      · intro V _ hV
        exact hoff V U a (Ne.symm hV)
      · intro h
        exact (h (Finset.mem_erase.mpr ⟨hU0, Finset.mem_univ _⟩)).elim
    · simp only [hP, ite_false]
      exact hoff P U a hUP

/-! ## (c) Local generation: the field side -/

set_option synthInstance.maxSize 2048 in
set_option synthInstance.maxHeartbeats 400000 in
theorem row_minor : ∀ a b c d : ZMod 2, a * d = c * b → ¬ (c = 0 ∧ d = 0) →
    (a = 0 ∧ b = 0) ∨ (a = c ∧ b = d) := by decide

/-- `FrobY` for the matrix `C` of the frame data. -/
theorem frobY_of_frame (hTwo : (2 : F) = 0) (hs : Scaled M) (hC : C.det ≠ 0)
    (D : FrameData M C) : FrobY M C := by
  intro t ht
  obtain ⟨j0, hj0⟩ := ell_ne_zero hs hC t
  refine ⟨ellV M C j0 t, fun j => ?_⟩
  have hmin := c_minor_Y hTwo hs D ht j j0
  rw [← map_mul, ← map_mul] at hmin
  have hmin' := beta_inj (F := F) hmin
  have hne : ¬ (D.c t j0 0 = 0 ∧ D.c t j0 1 = 0) := by
    rintro ⟨h0, h1⟩
    apply hj0
    rw [D.hell]
    simp [h0, h1]
  rcases row_minor _ _ _ _ hmin' hne with ⟨h0, h1⟩ | ⟨h0, h1⟩
  · have : ellV M C j t = 0 := by
      rw [D.hell]
      simp [h0, h1]
    rw [this]
    ring
  · have : ellV M C j t = ellV M C j0 t := by
      rw [D.hell, D.hell]
      simp only [Fin.sum_univ_two, h0, h1]
    rw [this]

/-- The Fano point `pts P` as a binary vector. -/
def pv (P : Fin 7) : Fano.V3 := fun j => if pts P j then 1 else 0

theorem pv_surj : ∀ U : Fano.V3, U ≠ 0 → ∃ P, pv P = U := by
  simp only [Fano.forall_V3]; decide

theorem sum_V3_pv {A : Type*} [AddCommMonoid A] (G : Fano.V3 → A) :
    ∑ U, G U = G 0 + ∑ P, G (pv P) := by
  rw [Fano.sum_V3, Fin.sum_univ_eight, Fin.sum_univ_seven]
  have e0 : Fano.pt8 0 = 0 := by decide
  have e1 : Fano.pt8 1 = pv 0 := by decide
  have e2 : Fano.pt8 2 = pv 1 := by decide
  have e3 : Fano.pt8 3 = pv 3 := by decide
  have e4 : Fano.pt8 4 = pv 2 := by decide
  have e5 : Fano.pt8 5 = pv 4 := by decide
  have e6 : Fano.pt8 6 = pv 5 := by decide
  have e7 : Fano.pt8 7 = pv 6 := by decide
  simp only [e0, e1, e2, e3, e4, e5, e6, e7]
  abel

theorem bval_pts (P : Fin 7) (j : Fin 3) : (bval (pts P j) : F) = β (pv P j) := by
  unfold bval pv
  split_ifs <;> simp

theorem omg_zero (Q : Fin 6 → Fano.V3 → Fano.V3) (a : Fin 3 → ZMod 2) : omg Q 0 a = 0 := by
  funext ν
  simp [omg_apply, Fano.cross_zero_left]

/-- `quadF` at an index where `ℓ(t) = μ p`. -/
theorem quadF_off (A : Fin 3 → Fin 3 → ZMod 2) {t : Fin r} {μ : F} {p : Fano.V3}
    (hμ : ∀ j, ellV M C j t = μ * β (p j)) : quadF M C A t = μ ^ 2 * β (quad A p) := by
  simp only [quadF, hμ, quad, bil_apply, map_sum, map_mul, Finset.mul_sum]
  exact Finset.sum_congr rfl fun j _ => Finset.sum_congr rfl fun l _ => by ring

/-- **The point relation.** At an index `t ∉ Ω` with `ℓ(t) = μ p`, `μ ≠ 0`, every component of
`Σ_ν (p × Q_ν(p)) h_ν(t)` vanishes. -/
theorem point_rel (hTwo : (2 : F) = 0) (Mt : Fin 6 → Fin 3 → Fin 3 → Fin 3 → ZMod 2)
    (h : Fin 6 → Fin r → F) (g : Fin r → F) {t : Fin r} {μ : F} {p : Fano.V3} (hμ0 : μ ≠ 0)
    (hμ : ∀ j, ellV M C j t = μ * β (p j))
    (hrel : ∀ i, ∑ ν, quadF M C (Mt ν i) t * h ν t + ellV M C i t * g t = 0) (k : Fin 3) :
    ∑ ν, β (Fano.cross p (fun i => quad (Mt ν i) p) k) * h ν t = 0 := by
  set X : Fin 3 → F := fun i => ∑ ν, β (quad (Mt ν i) p) * h ν t with hX
  have hx : ∀ i, μ * X i = - β (p i) * g t := by
    intro i
    have e := hrel i
    simp only [quadF_off _ hμ, hμ] at e
    apply mul_left_cancel₀ hμ0
    have e2 : μ * (μ * X i) = ∑ ν, μ ^ 2 * β (quad (Mt ν i) p) * h ν t := by
      rw [hX, Finset.mul_sum, Finset.mul_sum]
      exact Finset.sum_congr rfl fun ν _ => by ring
    rw [e2]
    linear_combination e
  have hc : ∀ a b : Fin 3, ∑ ν, β (p a * quad (Mt ν b) p + p b * quad (Mt ν a) p) * h ν t =
      β (p a) * X b + β (p b) * X a := by
    intro a b
    rw [hX, Finset.mul_sum, Finset.mul_sum, ← Finset.sum_add_distrib]
    refine Finset.sum_congr rfl fun ν _ => ?_
    simp only [map_add, map_mul]
    ring
  apply mul_left_cancel₀ hμ0
  rw [mul_zero]
  fin_cases k
  · have := hc 1 2
    simp only [Fano.cross] at this ⊢
    simp only [Fin.zero_eta, Fin.isValue, Matrix.cons_val_zero]
    rw [this]
    linear_combination β (p 1) * hx 2 + β (p 2) * hx 1 - β (p 1) * β (p 2) * g t * hTwo
  · have := hc 2 0
    simp only [Fano.cross] at this ⊢
    simp only [Fin.mk_one, Fin.isValue, Matrix.cons_val_one, Matrix.cons_val_zero]
    rw [this]
    linear_combination β (p 2) * hx 0 + β (p 0) * hx 2 - β (p 2) * β (p 0) * g t * hTwo
  · have := hc 0 1
    simp only [Fano.cross] at this ⊢
    simp only [Fin.reduceFinMk, Fin.isValue, Matrix.cons_val_two, Matrix.tail_cons,
      Matrix.head_cons]
    rw [this]
    linear_combination β (p 0) * hx 1 + β (p 1) * hx 0 - β (p 0) * β (p 1) * g t * hTwo

/-- The relation of the coordinates `τ_i` (with `s(τ_i) = e_i`): `Σ_ν A_ν^i(ℓ,ℓ) h_ν = ℓ_i q(y)`
(characteristic 2). -/
theorem tau_rel (hTwo : (2 : F) = 0) (hs : Scaled M) (hC : C.det ≠ 0) (D : FrameData M C)
    (hU : Brent.brentU M = 0) (hQ : Brent.brentQ M = 0) (B : Fin 6 → Fin 3 × Fin m → ZMod 2)
    (hB : ∀ ν, (sysMat D).mulVec (B ν) = 0) (y : Fin m → ZMod 2) (τ : Fin 3 → Amb)
    (hτ : ∀ i, crd B y (τ i).1 (τ i).2 ∈ LinearMap.ker D.bin.syz.mulVecLin)
    (hτs : ∀ i, (τ i).2 = Pi.single i 1) (t : Fin r) (i : Fin 3) :
    ∑ ν, quadF M C ((τ i).1 ν) t * hOf M C (Descent.bc (B ν)) t +
      ellV M C i t * jv M (Descent.bc y) t = 0 := by
  have := (crd_mem_iff hTwo hs hC D hU hQ B hB y (τ i).1 (τ i).2).mp (hτ i) t
  rw [hτs i] at this
  simpa [Pi.single_apply] using this

/-- **Direct point spaces.** The spaces `ω_U(F₂³)` are independent. -/
theorem omg_direct (hTwo : (2 : F) = 0) (hs : Scaled M) (hC : C.det ≠ 0) (D : FrameData M C)
    (hU : Brent.brentU M = 0) (hQ : Brent.brentQ M = 0)
    (hinj : Function.Injective (quadEvalL M C)) (hdisj : Disjoint (HP2 M) (KOn (Om M)))
    (B : Fin 6 → Fin 3 × Fin m → ZMod 2) (hB : ∀ ν, (sysMat D).mulVec (B ν) = 0)
    (hli : LinearIndependent F (fun ν => hOf M C (Descent.bc (B ν))))
    (y : Fin m → ZMod 2) (τ : Fin 3 → Amb)
    (hτ : ∀ i, crd B y (τ i).1 (τ i).2 ∈ LinearMap.ker D.bin.syz.mulVecLin)
    (hτs : ∀ i, (τ i).2 = Pi.single i 1)
    (Q : Fin 6 → Fano.V3 → Fano.V3) (hQt : ∀ ν U i, Q ν U i = quad ((τ i).1 ν) U)
    (a : Fano.V3 → Fin 3 → ZMod 2) (ha : ∑ U, omg Q U (a U) = 0) :
    ∀ U, omg Q U (a U) = 0 := by
  have hFY := frobY_of_frame hTwo hs hC D
  have hH := fun ν => hOf_mem_H hTwo hs hC D (B ν) (hB ν)
  set h : Fin 6 → Fin r → F := fun ν => hOf M C (Descent.bc (B ν)) with hh
  set g : Fin r → F := jv M (Descent.bc y : Fin m → F) with hg
  have hrel := tau_rel hTwo hs hC D hU hQ B hB y τ hτ hτs
  have hvan : ∀ (P : Fin 7) (b : Fin 3 → ZMod 2) t, t ∈ Ypt M C P →
      ∑ ν, β (omg Q (pv P) b ν) * h ν t = 0 := by
    intro P b t ht
    rw [Ypt, Finset.mem_filter] at ht
    obtain ⟨μ, hμ0, hval, -⟩ := ell_off_Omega M C hs hC hFY ht.2.1
    have hμ : ∀ j, ellV M C j t = μ * β (pv P j) := fun j => by
      rw [hval j, ht.2.2, bval_pts]
    have hk := fun k => point_rel hTwo (fun ν i => (τ i).1 ν) h g hμ0 hμ (hrel t) k
    have hQp : ∀ ν, Q ν (pv P) = fun i => quad ((τ i).1 ν) (pv P) := fun ν =>
      funext fun i => hQt ν _ i
    simp only [omg_apply, map_sum, map_mul, Finset.sum_mul, hQp]
    rw [Finset.sum_comm]
    refine Finset.sum_eq_zero fun k _ => ?_
    simp only [mul_assoc, ← Finset.mul_sum, hk k, mul_zero]
  let hf : Fin 7 → S8.f0N M := fun P => ⟨∑ ν, β (omg Q (pv P) (a (pv P)) ν) • h ν,
    Submodule.sum_mem _ fun ν _ => Submodule.smul_mem _ _ (hH ν)⟩
  have hker : ∀ P, ((hf P : S8.f0N M) : Fin r → F) ∈ HP0 M C P := fun P =>
    ⟨(hf P).2, fun t ht => by
      have := hvan P (a (pv P)) t ht
      simp only [hf, Finset.sum_apply, Pi.smul_apply, smul_eq_mul]
      exact this⟩
  have hsum0 : ∑ P, omg Q (pv P) (a (pv P)) = 0 := by
    have := ha
    rw [sum_V3_pv (fun U => omg Q U (a U)), omg_zero, zero_add] at this
    exact this
  have hsum : ∑ P, ((hf P : S8.f0N M) : Fin r → F) = 0 := by
    simp only [hf]
    rw [Finset.sum_comm]
    refine Finset.sum_eq_zero fun ν _ => ?_
    rw [← Finset.sum_smul, ← map_sum]
    have := congrFun hsum0 ν
    simp only [Finset.sum_apply, Pi.zero_apply] at this
    rw [this, map_zero, zero_smul]
  have h0 := point_kernels_direct M C hs hC hFY hTwo hinj hdisj hf hker hsum
  intro U
  by_cases hU0 : U = 0
  · subst hU0
    exact omg_zero Q _
  obtain ⟨P, rfl⟩ := pv_surj U hU0
  have e := congrArg Subtype.val (congrFun h0 P)
  simp only [hf, Pi.zero_apply, ZeroMemClass.coe_zero] at e
  funext ν
  have := Fintype.linearIndependent_iff.mp hli _ e ν
  exact beta_inj (F := F) (this.trans (map_zero _).symm)

/-- **(c) Local generation** for the quadric tables of the coordinates. -/
theorem locGen_of (hTwo : (2 : F) = 0) (hs : Scaled M) (hC : C.det ≠ 0) (D : FrameData M C)
    (hU : Brent.brentU M = 0) (hQ : Brent.brentQ M = 0)
    (hinj : Function.Injective (quadEvalL M C)) (hdisj : Disjoint (HP2 M) (KOn (Om M)))
    (B : Fin 6 → Fin 3 × Fin m → ZMod 2) (hB : ∀ ν, (sysMat D).mulVec (B ν) = 0)
    (hli : LinearIndependent F (fun ν => hOf M C (Descent.bc (B ν))))
    (y : Fin m → ZMod 2) (τ : Fin 3 → Amb)
    (hτ : ∀ i, crd B y (τ i).1 (τ i).2 ∈ LinearMap.ker D.bin.syz.mulVecLin)
    (hτs : ∀ i, (τ i).2 = Pi.single i 1)
    (Q : Fin 6 → Fano.V3 → Fano.V3) (hQt : ∀ ν U i, Q ν U i = quad ((τ i).1 ν) U) :
    Fano.LocGen Q :=
  locGen_of_direct Q fun a ha =>
    omg_direct hTwo hs hC D hU hQ hinj hdisj B hB hli y τ hτ hτs Q hQt a ha

/-! ## (d) The mixed rank: binary part -/

/-- The cubic `U ↦ Σ_{k,a,b} T_{kab} U_k U_a U_b`. -/
def cub (T : Fin 3 → Fin 3 → Fin 3 → ZMod 2) (U : Fano.V3) : ZMod 2 :=
  ∑ k, ∑ a, ∑ b, T k a b * (U k * U a * U b)

/-- The coefficient of `X_j² X_l` (for `j ≠ l`) and of `X_j³` (for `j = l`). -/
def nco (T : Fin 3 → Fin 3 → Fin 3 → ZMod 2) (j l : Fin 3) : ZMod 2 :=
  if j = l then T j j j else T j j l + T j l j + T l j j

/-- The mixed coefficient (of `X₀X₁X₂`). -/
def mco (T : Fin 3 → Fin 3 → Fin 3 → ZMod 2) : ZMod 2 :=
  T 0 1 2 + T 0 2 1 + T 1 0 2 + T 1 2 0 + T 2 0 1 + T 2 1 0

/-- The tensor of `X ↦ Σ_i (w × X)_i Xᵀ M_i X`. -/
def Tw (w : Fano.V3) (Mt : Fin 3 → Fin 3 → Fin 3 → ZMod 2) (k a b : Fin 3) : ZMod 2 :=
  ∑ i, Fano.cross w (Pi.single k 1) i * Mt i a b

/-- The tensor of `X ↦ (v·X) Σ_i v_i Xᵀ M_i X`. -/
def Tv (v : Fano.V3) (Mt : Fin 3 → Fin 3 → Fin 3 → ZMod 2) (k a b : Fin 3) : ZMod 2 :=
  ∑ i, v i * v k * Mt i a b

/-- **Frobenius form of a cubic.** `c(x) = Σ_j x_j² N_j(x) + m x₀x₁x₂`. -/
theorem cub_decomp {R : Type*} [CommRing R] (f : ZMod 2 →+* R)
    (T : Fin 3 → Fin 3 → Fin 3 → ZMod 2) (x : Fin 3 → R) :
    ∑ k, ∑ a, ∑ b, f (T k a b) * (x k * x a * x b) =
      ∑ j, x j ^ 2 * ∑ l, f (nco T j l) * x l + f (mco T) * (x 0 * x 1 * x 2) := by
  simp only [Fin.sum_univ_three, nco, mco, Fin.isValue, Fin.reduceEq, ↓reduceIte, map_add]
  ring

set_option synthInstance.maxSize 2048 in
set_option synthInstance.maxHeartbeats 400000 in
theorem sum_sq_mul : ∀ j l : Fin 3, ∑ U : Fano.V3, U j ^ 2 * U l = 0 := by decide

set_option synthInstance.maxSize 2048 in
set_option synthInstance.maxHeartbeats 400000 in
theorem sum_mixed : ∑ U : Fano.V3, U 0 * U 1 * U 2 = 1 := by decide

/-- The sum of a binary cubic over `F₂³` is its mixed coefficient. -/
theorem sum_cub (T : Fin 3 → Fin 3 → Fin 3 → ZMod 2) : ∑ U, cub T U = mco T := by
  have e : ∀ U, cub T U = ∑ j, U j ^ 2 * ∑ l, nco T j l * U l + mco T * (U 0 * U 1 * U 2) :=
    fun U => by simpa [cub] using cub_decomp (RingHom.id (ZMod 2)) T U
  simp only [e, Finset.sum_add_distrib]
  rw [← Finset.mul_sum, sum_mixed, mul_one]
  have : ∑ U : Fano.V3, ∑ j, U j ^ 2 * ∑ l, nco T j l * U l = 0 := by
    rw [Finset.sum_comm]
    refine Finset.sum_eq_zero fun j _ => ?_
    simp only [Finset.mul_sum]
    rw [Finset.sum_comm]
    refine Finset.sum_eq_zero fun l _ => ?_
    have := sum_sq_mul j l
    rw [show ∑ U : Fano.V3, U j ^ 2 * (nco T j l * U l) = nco T j l * ∑ U : Fano.V3, U j ^ 2 * U l
      by rw [Finset.mul_sum]; exact Finset.sum_congr rfl fun U _ => by ring, this, mul_zero]
  rw [this, zero_add]

set_option synthInstance.maxSize 2048 in
set_option synthInstance.maxHeartbeats 400000 in
theorem cross_single_sum : ∀ w U : Fano.V3, ∀ i : Fin 3,
    ∑ k, Fano.cross w (Pi.single k 1) i * U k = Fano.cross w U i := by
  simp only [Fano.forall_V3]; decide

set_option synthInstance.maxSize 2048 in
set_option synthInstance.maxHeartbeats 400000 in
theorem triple : ∀ w U q : Fano.V3, Fano.dot (Fano.cross w U) q = Fano.dot w (Fano.cross U q) := by
  simp only [Fano.forall_V3]; decide

/-- The cubic of `Tw` at a binary point is `w · (U × Q(U))`. -/
theorem cub_Tw (w : Fano.V3) (Mt : Fin 3 → Fin 3 → Fin 3 → ZMod 2) (U : Fano.V3) :
    cub (Tw w Mt) U = Fano.dot w (Fano.cross U (fun i => quad (Mt i) U)) := by
  rw [← triple]
  simp only [cub, Tw, Fano.dot, quad, bil_apply]
  rw [← cross_single_sum w U 0, ← cross_single_sum w U 1, ← cross_single_sum w U 2]
  simp only [Fin.sum_univ_three]
  ring

/-- **The case table.** For every `w ≠ 0` there are `v ⊥ w` with `v_{j'} = 1` and an index
`j₀` with `m(Tv v M) = Σ_l w_l N_{j₀ l}(Tw w M)` for all `M`. -/
theorem mco_Tv : ∀ w : Fano.V3, w ≠ 0 → ∃ (v : Fano.V3) (j0 j' : Fin 3), v j' = 1 ∧
    ∀ Mt : Fin 3 → Fin 3 → Fin 3 → ZMod 2,
      mco (Tv v Mt) = ∑ l, w l * nco (Tw w Mt) j0 l := by
  intro w hw
  obtain ⟨i, rfl⟩ := Fano.pt8_bijective.2 w
  fin_cases i
  · exact (hw (by decide)).elim
  · refine ⟨![0, 0, 1], 1, 2, rfl, fun Mt => ?_⟩
    simp [mco, Tv, Tw, nco, Fano.cross, Fin.sum_univ_three, Fano.pt8, Pi.single_apply]
    ring1
  · refine ⟨![0, 0, 1], 0, 2, rfl, fun Mt => ?_⟩
    simp [mco, Tv, Tw, nco, Fano.cross, Fin.sum_univ_three, Fano.pt8, Pi.single_apply]
  · refine ⟨![0, 0, 1], 0, 2, rfl, fun Mt => ?_⟩
    simp [mco, Tv, Tw, nco, Fano.cross, Fin.sum_univ_three, Fano.pt8, Pi.single_apply]
    ring_nf
    reduce_mod_char
  · refine ⟨![0, 1, 0], 0, 1, rfl, fun Mt => ?_⟩
    simp [mco, Tv, Tw, nco, Fano.cross, Fin.sum_univ_three, Fano.pt8, Pi.single_apply]
  · refine ⟨![0, 1, 0], 0, 1, rfl, fun Mt => ?_⟩
    simp [mco, Tv, Tw, nco, Fano.cross, Fin.sum_univ_three, Fano.pt8, Pi.single_apply]
    ring_nf
    reduce_mod_char
  · refine ⟨![0, 1, 1], 0, 1, rfl, fun Mt => ?_⟩
    simp [mco, Tv, Tw, nco, Fano.cross, Fin.sum_univ_three, Fano.pt8, Pi.single_apply]
    ring_nf
    reduce_mod_char
  · refine ⟨![0, 1, 1], 0, 1, rfl, fun Mt => ?_⟩
    simp [mco, Tv, Tw, nco, Fano.cross, Fin.sum_univ_three, Fano.pt8, Pi.single_apply]
    ring_nf
    reduce_mod_char

/-! ## (d) The mixed rank: field side -/

omit [Algebra (ZMod 2) F] in
/-- **Lemma F in `ℓ`-coordinates.** `Σ_j ℓ_j² q(x_j) = 0` forces `x = 0`. -/
theorem diag_ell (hTwo : (2 : F) = 0) (hs : Scaled M) (hw : FrobWitness M) (hC : C.det ≠ 0)
    (x : Fin 3 → Fin m → F) (h : ∀ t, ∑ j, ellV M C j t ^ 2 * jv M (x j) t = 0) : x = 0 := by
  have : CharP F 2 := CharTwo.of_one_ne_zero_of_two_eq_zero one_ne_zero hTwo
  let y : Fin 3 → Fin m → F := fun i => ∑ j, (C j i ^ 2) • x j
  have hdiag : jv M (y 0) + aVec M 1 * aVec M 1 * jv M (y 1) +
      aVec M 2 * aVec M 2 * jv M (y 2) = 0 := by
    funext t
    have hq := h t
    have ha0 : aVec M 0 t = 1 := hs t
    have hsq (j : Fin 3) : ellV M C j t ^ 2 = ∑ i, C j i ^ 2 * aVec M i t ^ 2 := by
      rw [ellV, CharTwo.sum_sq]
      exact Finset.sum_congr rfl fun i _ => by ring
    simp only [hsq] at hq
    simp only [y, jv_sum_smul, Pi.add_apply, Pi.mul_apply, Finset.sum_apply, Pi.smul_apply,
      smul_eq_mul, Pi.zero_apply]
    simp only [Fin.sum_univ_three, ha0] at hq ⊢
    linear_combination hq
  have hy := diag_injective hs hw y hdiag
  funext j k
  let Dm : Matrix (Fin 3) (Fin 3) F := Matrix.of fun i j => C j i ^ 2
  have hD : Dm.det ≠ 0 := by
    have e : Dm = ((frobenius F 2).mapMatrix C).transpose := by
      ext i j
      simp [Dm, frobenius_def]
    rw [e, Matrix.det_transpose, ← RingHom.map_det, frobenius_def]
    exact pow_ne_zero _ hC
  have hv : Dm.mulVec (fun j => x j k) = 0 := by
    funext i
    have := congrFun (congrFun hy i) k
    simp only [y, Finset.sum_apply, Pi.smul_apply, smul_eq_mul, Pi.zero_apply] at this
    simpa [Matrix.mulVec, dotProduct, Dm] using this
  exact congrFun (Matrix.eq_zero_of_mulVec_eq_zero hD hv) j

theorem bc_comb (B : Fin 6 → Fin 3 × Fin m → ZMod 2) (n : Fin 6 × Fin 3 → ZMod 2) :
    (Descent.bc (∑ p, n p • rowB B p) : Fin m → F) =
      ∑ p, β (n p) • row (Descent.bc (B p.1) : Fin 3 × Fin m → F) p.2 := by
  funext k
  simp [Descent.bc, rowB, row, map_sum, Finset.sum_apply, Algebra.smul_def]

/-- **The Frobenius step.** If a family of binary cubics `T_ν` with zero mixed coefficient
satisfies `Σ_ν T_ν(ℓ) h_ν = (Σ_j c_j ℓ_j²) q(y)`, then the rows of the `B_ν` combine with the
Frobenius coefficients `N_{jl}(T_ν)` to `c_j y`. -/
theorem frob_step (hTwo : (2 : F) = 0) (hs : Scaled M) (hw : FrobWitness M) (hC : C.det ≠ 0)
    (D : FrameData M C) (B : Fin 6 → Fin 3 × Fin m → ZMod 2)
    (hB : ∀ ν, (sysMat D).mulVec (B ν) = 0)
    (T : Fin 6 → Fin 3 → Fin 3 → Fin 3 → ZMod 2) (c : Fin 3 → ZMod 2) (y : Fin m → ZMod 2)
    (hmc : ∀ ν, mco (T ν) = 0)
    (h : ∀ t, ∑ ν, (∑ k, ∑ a, ∑ b, β (T ν k a b) *
        (ellV M C k t * ellV M C a t * ellV M C b t)) * hOf M C (Descent.bc (B ν)) t =
      (∑ j, β (c j) * ellV M C j t ^ 2) * jv M (Descent.bc y) t) (j : Fin 3) :
    ∑ p : Fin 6 × Fin 3, nco (T p.1) j p.2 • rowB B p = c j • y := by
  have hBF (ν : Fin 6) : ((sysMat D).map β).mulVec (Descent.bc (B ν)) = 0 := by
    rw [Descent.mulVec_bc, hB, Descent.bc_zero]
  let x : Fin 3 → Fin m → F := fun j =>
    Descent.bc (∑ p : Fin 6 × Fin 3, nco (T p.1) j p.2 • rowB B p) - β (c j) • Descent.bc y
  have hjv : ∀ j t, jv M (x j) t = ∑ ν, ∑ l, β (nco (T ν) j l) *
      (ellV M C l t * hOf M C (Descent.bc (B ν)) t) - β (c j) * jv M (Descent.bc y) t := by
    intro j t
    simp only [x, bc_comb]
    rw [← Fam3.jL_apply, map_sub, map_sum, map_smul]
    simp only [map_smul, Fam3.jL_apply, jv_eq_of_sys hTwo hs hC D _ (hBF _), Pi.sub_apply,
      Finset.sum_apply, Pi.smul_apply, smul_eq_mul, Pi.mul_apply, Fintype.sum_prod_type]
  have hx : x = 0 := by
    apply diag_ell hTwo hs hw hC x
    intro t
    have e := h t
    simp only [cub_decomp (algebraMap (ZMod 2) F), hmc, map_zero, zero_mul, add_zero] at e
    simp only [hjv, mul_sub, Finset.sum_sub_distrib]
    rw [sub_eq_zero]
    have e2 : ∑ j, ellV M C j t ^ 2 * (β (c j) * jv M (Descent.bc y) t) =
        (∑ j, β (c j) * ellV M C j t ^ 2) * jv M (Descent.bc y) t := by
      rw [Finset.sum_mul]
      exact Finset.sum_congr rfl fun j _ => by ring
    rw [e2, ← e]
    simp only [Finset.mul_sum, Finset.sum_mul]
    rw [Finset.sum_comm]
    exact Finset.sum_congr rfl fun ν _ => Finset.sum_congr rfl fun j _ =>
      Finset.sum_congr rfl fun l _ => by ring
  have := congrFun hx j
  simp only [x, Pi.zero_apply, sub_eq_zero] at this
  apply Descent.bc_injective (L := F)
  rw [this]
  funext k
  simp [Descent.bc]

/-- `(w × ℓ)_i = Σ_k (w × e_k)_i ℓ_k`. -/
def crsF (w : Fano.V3) (x : Fin 3 → F) (i : Fin 3) : F :=
  ∑ k, β (Fano.cross w (Pi.single k 1) i) * x k

theorem crsF_dot (hTwo : (2 : F) = 0) (w : Fano.V3) (x : Fin 3 → F) :
    ∑ i, crsF w x i * x i = 0 := by
  simp only [crsF, Fin.sum_univ_three, Fano.cross]
  simp
  linear_combination (β (w 2) * x 0 * x 1 + β (w 1) * x 0 * x 2 + β (w 0) * x 1 * x 2) * hTwo

theorem cubF_Tw (w : Fano.V3) (Mt : Fin 3 → Fin 3 → Fin 3 → ZMod 2) (t : Fin r) :
    ∑ k, ∑ a, ∑ b, β (Tw w Mt k a b) * (ellV M C k t * ellV M C a t * ellV M C b t) =
      ∑ i, crsF w (fun j => ellV M C j t) i * quadF M C (Mt i) t := by
  simp only [Tw, crsF, quadF, Fin.sum_univ_three, map_add, map_mul]
  ring

theorem cubF_Tv (v : Fano.V3) (Mt : Fin 3 → Fin 3 → Fin 3 → ZMod 2) (t : Fin r) :
    ∑ k, ∑ a, ∑ b, β (Tv v Mt k a b) * (ellV M C k t * ellV M C a t * ellV M C b t) =
      (∑ k, β (v k) * ellV M C k t) * ∑ i, β (v i) * quadF M C (Mt i) t := by
  simp only [Tv, quadF, Fin.sum_univ_three, map_add, map_mul]
  ring

theorem beta_sq (x : ZMod 2) : β x * β x = β x := by
  rw [← map_mul]
  congr 1
  revert x
  decide

/-- **(d) The mixed rank** for the quadric tables of the coordinates. -/
theorem hmix_of (hTwo : (2 : F) = 0) (hs : Scaled M) (hw : FrobWitness M) (hC : C.det ≠ 0)
    (D : FrameData M C) (hU : Brent.brentU M = 0) (hQ : Brent.brentQ M = 0)
    (B : Fin 6 → Fin 3 × Fin m → ZMod 2) (hB : ∀ ν, (sysMat D).mulVec (B ν) = 0)
    (hrows : LinearIndependent (ZMod 2) (rowB B)) (y : Fin m → ZMod 2)
    (hy : y ∉ Submodule.span (ZMod 2) (Set.range (rowB B))) (τ : Fin 3 → Amb)
    (hτ : ∀ i, crd B y (τ i).1 (τ i).2 ∈ LinearMap.ker D.bin.syz.mulVecLin)
    (hτs : ∀ i, (τ i).2 = Pi.single i 1)
    (Q : Fin 6 → Fano.V3 → Fano.V3) (hQt : ∀ ν U i, Q ν U i = quad ((τ i).1 ν) U) :
    ∀ w : Fano.V3, w ≠ 0 → ∃ η, Fano.dot w (Fano.mixL Q η) ≠ 0 := by
  intro w hw0
  by_contra hcon
  push Not at hcon
  set Mt : Fin 6 → Fin 3 → Fin 3 → Fin 3 → ZMod 2 := fun ν i => (τ i).1 ν with hMt
  have hrel : ∀ t i, ∑ ν, quadF M C (Mt ν i) t * hOf M C (Descent.bc (B ν)) t =
      - (ellV M C i t * jv M (Descent.bc y : Fin m → F) t) := by
    intro t i
    exact eq_neg_of_add_eq_zero_left (tau_rel hTwo hs hC D hU hQ B hB y τ hτ hτs t i)
  -- (1) the mixed coefficients of the cubics `(w × X)·Q_ν(X)` vanish
  have hm1 : ∀ ν, mco (Tw w (Mt ν)) = 0 := by
    intro ν
    rw [← sum_cub]
    have e := hcon (Pi.single ν 1)
    rw [Fano.mixL_apply] at e
    have hQν : ∀ U, ∑ i, (Pi.single ν (1 : ZMod 2) : Fin 6 → ZMod 2) i • Q i U =
        fun i => quad (Mt ν i) U := by
      intro U
      rw [Finset.sum_eq_single ν]
      · funext i
        simp [hQt, hMt]
      · intro b _ hb
        simp [hb]
      · simp
    simp only [hQν] at e
    simp only [cub_Tw]
    rw [← e]
    change ∑ U, Fano.dotL w _ = Fano.dotL w _
    rw [map_sum]
  -- (2) Lemma F: all Frobenius coefficients of these cubics vanish
  have hn : ∀ ν j l, nco (Tw w (Mt ν)) j l = 0 := by
    intro ν j l
    have e := frob_step hTwo hs hw hC D B hB (fun ν => Tw w (Mt ν)) 0 y hm1 (by
      intro t
      simp only [cubF_Tw, Pi.zero_apply, map_zero, zero_mul, Finset.sum_const_zero]
      simp only [Finset.sum_mul, mul_assoc]
      rw [Finset.sum_comm]
      simp only [← Finset.mul_sum, hrel]
      have := crsF_dot hTwo w (fun j => ellV M C j t)
      calc ∑ i, crsF w (fun j => ellV M C j t) i *
            -(ellV M C i t * jv M (Descent.bc y : Fin m → F) t)
          = -((∑ i, crsF w (fun j => ellV M C j t) i * ellV M C i t) *
              jv M (Descent.bc y : Fin m → F) t) := by
            rw [Finset.sum_mul, ← Finset.sum_neg_distrib]
            exact Finset.sum_congr rfl fun i _ => by ring
        _ = 0 := by rw [this, zero_mul, neg_zero]) j
    simp only [Pi.zero_apply, zero_smul] at e
    exact Fintype.linearIndependent_iff.mp hrows _ e (ν, l)
  -- (3) the case table
  obtain ⟨v, j0, j', hvj, hid⟩ := mco_Tv w hw0
  have hm2 : ∀ ν, mco (Tv v (Mt ν)) = 0 := by
    intro ν
    rw [hid]
    simp [hn ν j0]
  -- (4) Lemma F again: `y` lies in the span of the rows
  have e := frob_step hTwo hs hw hC D B hB (fun ν => Tv v (Mt ν)) v y hm2 (by
    intro t
    simp only [cubF_Tv]
    set L := ∑ k, β (v k) * ellV M C k t with hL
    have e1 : ∑ ν, (L * ∑ i, β (v i) * quadF M C (Mt ν i) t) * hOf M C (Descent.bc (B ν)) t
        = L * ∑ i, β (v i) * ∑ ν, quadF M C (Mt ν i) t * hOf M C (Descent.bc (B ν)) t := by
      simp only [Finset.mul_sum, Finset.sum_mul]
      rw [Finset.sum_comm]
      exact Finset.sum_congr rfl fun i _ => Finset.sum_congr rfl fun ν _ => by ring
    rw [e1]
    simp only [hrel t]
    have e2 : ∑ i, β (v i) * -(ellV M C i t * jv M (Descent.bc y : Fin m → F) t) =
        -(L * jv M (Descent.bc y : Fin m → F) t) := by
      rw [hL, Finset.sum_mul, ← Finset.sum_neg_distrib]
      exact Finset.sum_congr rfl fun i _ => by ring
    rw [e2]
    have e3 : -(L * L) = ∑ j, β (v j) * ellV M C j t ^ 2 := by
      rw [hL]
      simp only [Fin.sum_univ_three]
      have h0 := beta_sq (F := F) (v 0)
      have h1 := beta_sq (F := F) (v 1)
      have h2 := beta_sq (F := F) (v 2)
      linear_combination (-(ellV M C 0 t) ^ 2) * h0 + (-(ellV M C 1 t) ^ 2) * h1 +
        (-(ellV M C 2 t) ^ 2) * h2 -
        (β (v 0) * ellV M C 0 t ^ 2 + β (v 1) * ellV M C 1 t ^ 2 + β (v 2) * ellV M C 2 t ^ 2 +
          β (v 0) * β (v 1) * ellV M C 0 t * ellV M C 1 t +
          β (v 0) * β (v 2) * ellV M C 0 t * ellV M C 2 t +
          β (v 1) * β (v 2) * ellV M C 1 t * ellV M C 2 t) * hTwo
    rw [← e3]
    ring) j'
  rw [hvj, one_smul] at e
  apply hy
  rw [← e]
  exact Submodule.sum_mem _ fun p _ =>
    Submodule.smul_mem _ _ (Submodule.subset_span ⟨p, rfl⟩)

end FieldSide

/-! ## Assembly -/

section Assembly

variable {F : Type u} [Field F] [Algebra (ZMod 2) F] {r : ℕ}
  {M : BilinearAlgorithm F 3 2 19 r} {C : Matrix (Fin 3) (Fin 3) F}

/-- **The extended binary form `BinTightY` of a tight frame.** -/
theorem binTightY_of (hTwo : (2 : F) = 0) (hs : Scaled M) (hC : C.det ≠ 0) (D : FrameData M C)
    (hpO : PiOmega M) (hpY : PiY M) (hU : Brent.brentU M = 0) (hQ : Brent.brentQ M = 0)
    (hlin : LinInj M) (hH : finrank F (S8.f0N M) = 6)
    (hOm : (Om M).card = 21) (hJ30 : finrank F (J30 M) = 21)
    (hΘ : (J30 M).map (Theta M) = KOn (Om M)) (hw : FrobWitness M)
    (hinj : Function.Injective (quadEvalL M C)) (hdisj : Disjoint (HP2 M) (KOn (Om M))) :
    BinTightY D.bin := by
  obtain ⟨d', B, hd6, hB, hli, -⟩ := binary_basis_H hTwo hs hC D hpO hpY
  rw [hH] at hd6
  subst hd6
  have hrows := rowB_indep hTwo hs hC D hlin B hB hli
  have hV : finrank (ZMod 2) (LinearMap.ker D.bin.syz.mulVecLin) = 21 := by
    rw [← syz_bin, finrank_syz hTwo hs hC D hU hQ, hJ30]
  have hKQ := kq_of hTwo hs hC D hU hQ hinj B hB hli
  refine ⟨hOm, hV, ?_, fun t ht => om_cross hs hC D ht, B, ?_, hrows, ?_, ?_, hKQ, ?_⟩
  · intro κ hκ h
    exact ltf_indep hTwo hs hC D hU hQ hΘ κ hκ h
  · intro ν
    rw [← sys_bin]
    exact hB ν
  · intro ν j
    rw [← syz_bin]
    exact kos_mem hTwo hs hC D hU hQ (B ν) (hB ν) j
  · intro t ht ν
    rw [← G_bin]
    exact eta_bin hs hC D (B ν) (hB ν) ht
  · intro y hy Q hrel
    have hsurj := s_surj D.bin B y hKQ (finrank_W D.bin B y hV (crd_surj B y hrows hy))
    obtain ⟨τ, hτW, hτs, -⟩ := exists_tau D.bin B y hKQ hsurj
    have hτ : ∀ i, crd B y (τ i).1 (τ i).2 ∈ LinearMap.ker D.bin.syz.mulVecLin := hτW
    have hQt : ∀ ν U i, Q ν U i = quad ((τ i).1 ν) U := by
      intro ν U i
      rw [hrel _ _ (hτ i) ν U, hτs i, dot_single]
    exact ⟨locGen_of hTwo hs hC D hU hQ hinj hdisj B hB hli y τ hτ hτs Q hQt,
      hmix_of hTwo hs hw hC D hU hQ B hB hrows y hy τ hτ hτs Q hQt⟩

end Assembly

section M19Y

local notation "F2" => RatFunc (RatFunc (ZMod 2))

/-- **`BinTightY` at `m = 19`.** Every binary algorithm for `⟨3,2,19⟩` of length `≤ 93`
gives binary data `X` on 93 points with `BinTightY X`. -/
theorem binTightY_m19 {r : ℕ} (hr : r ≤ 93) (alg0 : BilinearAlgorithm (ZMod 2) 3 2 19 r) :
    ∃ X : BinData 93 19, BinTightY X := by
  obtain ⟨alg, M, hbAB, hm, hs, hf, -, hg, hd, -, -, hn, hS, hHP2, -, hlin, -, -, -, hOm, hJ30,
    -, hΘ, hdisj, -⟩ := tight_m19_AB hr alg0
  have hTwo : (2 : ZMod 2) = 0 := by decide
  have hTwo' : (2 : F2) = 0 := two_eq_zero_ratFunc (two_eq_zero_ratFunc hTwo)
  obtain ⟨C, hC, ⟨D⟩⟩ := frameData_of_moves hTwo' hbAB hm
  have hpO : PiOmega M := fun h t ht =>
    pi_omega_tight hTwo' hbAB.binaryFrame hm hs hg hd h ht
  have hpY : PiY M := fun h t ht i =>
    pi_Y_tight hTwo' hbAB.binaryFrame hm hs hg hd h ht i
  have h6 : finrank F2 (S8.f0N M) = 6 := by
    have := hn
    unfold n at this
    exact_mod_cast this
  have hlin' : LinInj M := fun x hx => hlin (by rw [linEval_apply, hx, map_zero])
  have hHP2dim : finrank F2 (HP2 M) = 6 * finrank F2 (S8.f0N M) := by
    rw [hHP2, hS, h6]
  have hinj := quadEvalL_injective M C hs hC hHP2dim
  have hdisj' : Disjoint (HP2 M) (KOn (Om M)) := by rw [hHP2]; exact hdisj
  exact ⟨D.bin, binTightY_of hTwo' hs hC D hpO hpY (Brent.zero_d_brentU hm hs hf hd)
    (Brent.zero_d_brentQ hm hs hf hd) hlin' h6 hOm hJ30 hΘ
    (frobWitness_of_moves hTwo' hbAB.binaryFrame hm) hinj hdisj'⟩

/-- **End theorem.** The rank of `⟨3,2,19⟩` over `F₂` is at least 94. -/
theorem rank_m19 : 94 ≤ YangBounds.tensorRank (ZMod 2) 3 2 19 :=
  rank_m19_of_tightY fun _ hr alg => binTightY_m19 hr alg

end M19Y

end YangBounds.Slope.Binary

open YangBounds.Slope.Binary in
#print axioms om_cross
open YangBounds.Slope.Binary in
#print axioms kq_of
open YangBounds.Slope.Binary in
#print axioms locGen_of
open YangBounds.Slope.Binary in
#print axioms hmix_of
open YangBounds.Slope.Binary in
#print axioms binTightY_of
open YangBounds.Slope.Binary in
#print axioms binTightY_m19
open YangBounds.Slope.Binary in
#print axioms rank_m19
