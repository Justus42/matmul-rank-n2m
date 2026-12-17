module
-- Außerhalb der Stufen, ungeprüft, kein Status.

public import YangBounds.ThreeThreeSmall
public import Mathlib.LinearAlgebra.Matrix.Charpoly.Coeff
public import Mathlib.LinearAlgebra.Dual.Lemmas

@[expose] public section

/-!
# ⟨3,3,m⟩ ≥ 6m + 2: Astra §3, the case of constant factors (§3.3)

Package `paket-plus-eins` (`erkundung/stufe17-vorbereitung/lean/paket-plus-eins/`), outside the
project stages, not checked, no status.

Role in this package: Astra §3, the case of constant factors, used by `ThreeThreeDichotomy.lean`.
Needed for the end theorem `three_three_plus_one_ge_five` (`PlusOneFamilySolution.lean`).

Origin: `erkundung/format-npm/lean/paket-stapleton/ThreeThreeRowsOne.lean`. Declarations that no end
theorem needs were removed in the clean-up round; sources, plans, tasks and stage names below refer
to that origin.

Prose source: `erkundung/codex-astra-333-m5-m6.md` (Astra), §3. Task:
`erkundung/format-npm/auftrag-opus-lean-333-etappe4.md`, goal 3.

Conventions of `ThreeThreeLemmaB`: `D_t = π ∘ Φ_t` on `V* ⊗ V = K^{3×3}`, `Q` the target of `π`.

## Main results

* `finrank_range_le_of_factor` (Astra §3.2, last paragraph; Lemma B, steps 3–4): if every
  `π ∘ Φ_t` factors through the trace modulo `Q₀`, then `dim im π ≤ dim Q₀ + ⌊m/3⌋`.
* `exists_normal_form` (Astra §3.3, first part): from `D_t = c_t D_{r'} + tr(·) z_t` the `z_t`
  (after a normalisation) span `im π`, by the projected Brent equation (1).
* `finrank_range_le_of_const` (Astra §3.3): under `D_t = c_t D_{r'} + tr(·) z_t` for all `t`,
  `dim im π ≤ m + 2`. The generic `H` is the point `Σ_j X_j h_j` of `E ⊗ K(X)` for a basis
  `h_j` of `E = {H ∈ Q* : H(π(e₀ ⊗ e_y)) = 0 ∀ y}`; `M_t(H)` factors through a `3 × 2` matrix,
  so `det M_t(H) = 0`; the values `−z_t(H)/c_t` are roots of the characteristic polynomial of
  `M_{r'}(H)`, which also has the root `0`.
* `finrank_range_le_of_dichotomy` and `rowBoundOne_of_dichotomy`: Astra §3 follows from the
  dichotomy `RowsDichotomy` (constant factors, or `dim Q₀ ≤ 3`), which is Astra §3.1–3.2
  (common polynomial vector, `gcd`, degree `δ ∈ {1, 2}`). **`RowsDichotomy` is not proved
  here.**

No `sorry`, no own axiom, no `native_decide`.
-/

namespace YangBounds
namespace ThreeThree

open Module Matrix ThreeThreeLemmaB

universe u

section RowsOne

variable {K : Type u} [Field K] {m r : ℕ} (alg : BilinearAlgorithm K 3 3 m r)
variable {Q : Type*} [AddCommGroup Q] [Module K Q] [FiniteDimensional K Q]

/-- **Lemma B, steps 3–4, for an arbitrary `Q₀`** (Astra §3.2, last paragraph): if every
`π ∘ Φ_t` factors through the trace modulo `Q₀`, then `dim im π ≤ dim Q₀ + ⌊m/3⌋`. -/
theorem finrank_range_le_of_factor (π : Matrix (Fin 3) (Fin m) K →ₗ[K] Q) (Q₀ : Submodule K Q)
    (htr : ∀ t ω, Q₀.mkQ (π (phi alg t ω)) = trace ω • Q₀.mkQ (π (phi alg t ω₀))) :
    finrank K (LinearMap.range π) ≤ finrank K Q₀ + m / 3 := by
  classical
  -- a basis of `span {z_t}` among the `z_t`
  set w : Fin r → Q := fun t => π (phi alg t ω₀) with hw
  set z : Fin r → Q ⧸ Q₀ := fun t => Q₀.mkQ (w t) with hz
  obtain ⟨κ', a, ha, hsp, hli⟩ := exists_linearIndependent' K z
  have : Finite κ' := Finite.of_injective a ha
  have := Fintype.ofFinite κ'
  have hcard : 3 * Fintype.card κ' ≤ m :=
    three_mul_card_le alg π Q₀ htr a hli
  -- every `w_t` lies in `Q₀ ⊔ span {w_{a s}}`
  set M := Q₀ ⊔ Submodule.span K (Set.range (w ∘ a)) with hM
  have hwM : ∀ t, w t ∈ M := by
    intro t
    have hzt : z t ∈ Submodule.span K (Set.range (z ∘ a)) := by
      rw [hsp]; exact Submodule.subset_span ⟨t, rfl⟩
    have hmap : Submodule.span K (Set.range (z ∘ a)) =
        (Submodule.span K (Set.range (w ∘ a))).map Q₀.mkQ := by
      rw [Submodule.map_span, ← Set.range_comp]
      rfl
    rw [hmap] at hzt
    obtain ⟨x, hx, hxz⟩ := hzt
    have hdiff : w t - x ∈ Q₀ := by
      rw [← Submodule.Quotient.mk_eq_zero, Submodule.Quotient.mk_sub]
      have : (Submodule.Quotient.mk x : Q ⧸ Q₀) = Submodule.Quotient.mk (w t) := hxz
      rw [this, sub_self]
    have : w t = (w t - x) + x := by abel
    rw [this]
    exact Submodule.add_mem_sup hdiff hx
  -- `im π ⊆ M`, by the Brent equations
  have hrange : LinearMap.range π ≤ M := by
    rintro q ⟨E, rfl⟩
    rw [matrix_eq_sum_single E, map_sum]
    refine Submodule.sum_mem _ fun i _ => ?_
    rw [map_sum]
    refine Submodule.sum_mem _ fun y _ => ?_
    have hb := brent alg ω₀ i y
    rw [trace_ω₀, one_smul] at hb
    have hsingle : single i y (E i y) = E i y • single i y (1 : K) := by
      rw [smul_single, smul_eq_mul, mul_one]
    rw [hsingle, ← hb, Finset.smul_sum, map_sum]
    refine Submodule.sum_mem _ fun t _ => ?_
    rw [smul_smul, map_smul]
    exact Submodule.smul_mem _ _ (hwM t)
  have hMle : finrank K M ≤ finrank K Q₀ + Fintype.card κ' := by
    refine (Submodule.finrank_add_le_finrank_add_finrank _ _).trans ?_
    have := finrank_range_le_card (R := K) (w ∘ a)
    rw [Set.finrank] at this
    omega
  have hdiv : Fintype.card κ' ≤ m / 3 := by
    rw [Nat.le_div_iff_mul_le (by norm_num)]; omega
  have := Submodule.finrank_mono hrange
  omega

omit [FiniteDimensional K Q] in
/-- **Astra §3.3, first part.** If `D_t = c_t D_{r'} + tr(·) z_t` for all `t`, then after a
normalisation (if `D_{r'}` vanishes on `sl`, replace `c` by `0`) the `z_t` span `im π`: the
projected Brent equation (1) on a trace-free tensor with `D_{r'}(ω) ≠ 0` gives
`Σ_t C_t c_t = 0`, and (1) on `ω₀` gives `π(φ) = Σ_t φ(C_t) z_t`. -/
theorem exists_normal_form (π : Matrix (Fin 3) (Fin m) K →ₗ[K] Q) (r' : Fin r) (c : Fin r → K)
    (z : Fin r → Q) (hA : ∀ t ω, π (phi alg t ω) = c t • π (phi alg r' ω) + trace ω • z t) :
    ∃ (c' : Fin r → K) (z' : Fin r → Q),
      (∀ t ω, π (phi alg t ω) = c' t • π (phi alg r' ω) + trace ω • z' t) ∧
        LinearMap.range π ≤ Submodule.span K (Set.range z') := by
  classical
  have hrange : ∀ (c' : Fin r → K) (z' : Fin r → Q),
      (∀ t ω, π (phi alg t ω) = c' t • π (phi alg r' ω) + trace ω • z' t) →
      (∀ i y, (∑ t, alg.coeff t i y * c' t) • π (phi alg r' ω₀) = 0) →
      LinearMap.range π ≤ Submodule.span K (Set.range z') := by
    intro c' z' hA' hc'
    rintro q ⟨E, rfl⟩
    rw [matrix_eq_sum_single E, map_sum]
    refine Submodule.sum_mem _ fun i _ => ?_
    rw [map_sum]
    refine Submodule.sum_mem _ fun y _ => ?_
    have hb := congrArg π (brent alg ω₀ i y)
    rw [trace_ω₀, one_smul, map_sum] at hb
    have hsingle : single i y (E i y) = E i y • single i y (1 : K) := by
      rw [smul_single, smul_eq_mul, mul_one]
    rw [hsingle, map_smul, ← hb]
    refine Submodule.smul_mem _ _ ?_
    have hsum : ∑ t, π (alg.coeff t i y • phi alg t ω₀) =
        (∑ t, alg.coeff t i y * c' t) • π (phi alg r' ω₀) + ∑ t, alg.coeff t i y • z' t := by
      rw [Finset.sum_smul, ← Finset.sum_add_distrib]
      refine Finset.sum_congr rfl fun t _ => ?_
      rw [map_smul, hA' t ω₀, trace_ω₀, one_smul, smul_add, smul_smul]
    rw [hsum, hc' i y, zero_add]
    exact Submodule.sum_mem _ fun t _ => Submodule.smul_mem _ _ (Submodule.subset_span ⟨t, rfl⟩)
  by_cases hD : ∃ ω, trace ω = 0 ∧ π (phi alg r' ω) ≠ 0
  · obtain ⟨ω, hω, hne⟩ := hD
    refine ⟨c, z, hA, hrange c z hA fun i y => ?_⟩
    have hb := congrArg π (brent alg ω i y)
    rw [hω, zero_smul, map_zero, map_sum] at hb
    have hsum : ∑ t, π (alg.coeff t i y • phi alg t ω) =
        (∑ t, alg.coeff t i y * c t) • π (phi alg r' ω) := by
      rw [Finset.sum_smul]
      refine Finset.sum_congr rfl fun t _ => ?_
      rw [map_smul, hA t ω, hω, zero_smul, add_zero, smul_smul]
    rw [hsum] at hb
    rw [(smul_eq_zero.1 hb).resolve_right hne, zero_smul]
  · simp only [not_exists, not_and, not_not] at hD
    have hD' : ∀ ω, π (phi alg r' ω) = trace ω • π (phi alg r' ω₀) := by
      intro ω
      have h := hD (ω - trace ω • ω₀) (by
        rw [trace_sub, trace_smul, trace_ω₀, smul_eq_mul, mul_one, sub_self])
      rw [map_sub, map_sub, map_smul, map_smul, sub_eq_zero] at h
      exact h
    let z' : Fin r → Q := fun t => c t • π (phi alg r' ω₀) + z t
    have hA' : ∀ t ω, π (phi alg t ω) = (0 : Fin r → K) t • π (phi alg r' ω) + trace ω • z' t := by
      intro t ω
      rw [hA, hD', Pi.zero_apply, zero_smul, zero_add, smul_add, smul_smul, smul_smul, mul_comm]
    exact ⟨0, z', hA', hrange 0 z' hA' fun i y => by simp⟩

/-- The `3 × 3` matrix `M_t(H)_{ab} = λ(π(Φ_t(e_a ⊗ e_b)))` of a linear map `λ : Q → R`. -/
def Mlam {R : Type*} [CommRing R] [Algebra K R] (lam : Q →ₗ[K] R)
    (π : Matrix (Fin 3) (Fin m) K →ₗ[K] Q) (t : Fin r) : Matrix (Fin 3) (Fin 3) R :=
  Matrix.of fun a b => lam (π (phi alg t (single a b 1)))

theorem phi_single (t : Fin r) (a b : Fin 3) :
    phi alg t (single a b 1) =
      ∑ i, ∑ y, (Lmat alg t i a * Bmat alg t b y) • single i y (1 : K) := by
  conv_lhs => rw [matrix_eq_sum_single (phi alg t (single a b 1))]
  refine Finset.sum_congr rfl fun i _ => Finset.sum_congr rfl fun y _ => ?_
  rw [smul_single, smul_eq_mul, mul_one, phi_apply]
  congr 1
  simp [Matrix.mul_apply, single_apply, ite_and, Finset.sum_ite_eq, ite_mul]

omit [FiniteDimensional K Q] in
/-- **`det M_t(H) = 0`** if `λ` kills `π(e₀ ⊗ e_y)` for every `y`: then `M_t(H)` factors through
a `3 × 2` matrix (Astra §3.3: `M_t(H)` factors over `H`, whose first row is zero). -/
theorem det_Mlam_eq_zero {R : Type*} [Field R] [Algebra K R] (lam : Q →ₗ[K] R)
    (π : Matrix (Fin 3) (Fin m) K →ₗ[K] Q) (hlam : ∀ y, lam (π (single 0 y 1)) = 0) (t : Fin r) :
    (Mlam alg lam π t).det = 0 := by
  classical
  set A : Matrix (Fin 3) (Fin 2) R := Matrix.of fun a j => algebraMap K R (Lmat alg t j.succ a)
  set B : Matrix (Fin 2) (Fin 3) R := Matrix.of fun j b =>
    ∑ y, algebraMap K R (Bmat alg t b y) * lam (π (single j.succ y 1))
  have hAB : Mlam alg lam π t = A * B := by
    ext a b
    have h1 : Mlam alg lam π t a b = lam (π (phi alg t (single a b 1))) := rfl
    rw [h1, phi_single, map_sum, map_sum, Fin.sum_univ_three]
    simp only [map_sum, map_smul, hlam, smul_zero, Finset.sum_const_zero, zero_add]
    rw [Matrix.mul_apply, Fin.sum_univ_two]
    simp only [A, B, Matrix.of_apply, Finset.mul_sum]
    congr 1 <;> refine Finset.sum_congr rfl fun y _ => ?_ <;>
      rw [Algebra.smul_def, map_mul, mul_assoc] <;> rfl
  by_contra hne
  have hunit : IsUnit (Mlam alg lam π t) := (isUnit_iff_isUnit_det _).2 (Ne.isUnit hne)
  have h3 := rank_of_isUnit _ hunit
  rw [hAB, Fintype.card_fin] at h3
  have := (rank_mul_le_left A B).trans (rank_le_width A)
  omega

/-- **Astra §3.3.** If `D_t = c_t D_{r'} + tr(·) z_t` for every `t` (constant factors), then
`dim im π ≤ m + 2`. -/
theorem finrank_range_le_of_const (π : Matrix (Fin 3) (Fin m) K →ₗ[K] Q) (r' : Fin r)
    (c : Fin r → K) (z : Fin r → Q)
    (hA : ∀ t ω, π (phi alg t ω) = c t • π (phi alg r' ω) + trace ω • z t) :
    finrank K (LinearMap.range π) ≤ m + 2 := by
  classical
  obtain ⟨c, z, hA, hrange⟩ := exists_normal_form alg π r' c z hA
  -- `E = {H ∈ Q* : H(π(e₀ ⊗ e_y)) = 0}` and the generic point `Σ_j X_j h_j`
  set W : Submodule K Q := Submodule.span K (Set.range fun y : Fin m => π (single 0 y 1)) with hW
  set E : Submodule K (Module.Dual K Q) := W.dualAnnihilator with hE
  set d := finrank K E
  have : Module.Free K E := Module.Free.of_divisionRing K E
  let bE := Module.finBasis K E
  let Λ : Q →ₗ[K] MvPolynomial (Fin d) K :=
    ∑ j, (bE j : Module.Dual K Q).smulRight (MvPolynomial.X j)
  have hΛ : ∀ q, Λ q =
      ∑ j, (bE j : Module.Dual K Q) q • (MvPolynomial.X j : MvPolynomial (Fin d) K) := by
    intro q
    simp [Λ, LinearMap.sum_apply, LinearMap.smulRight_apply]
  have hΛW : ∀ q ∈ W, Λ q = 0 := by
    intro q hq
    rw [hΛ]
    refine Finset.sum_eq_zero fun j _ => ?_
    have := (Submodule.mem_dualAnnihilator _).1 (bE j).2 q hq
    rw [this, zero_smul]
  have hker : LinearMap.ker Λ ≤ W := by
    intro q hq
    have hj : ∀ j, (bE j : Module.Dual K Q) q = 0 := by
      intro j
      have h := congrArg (fun p : MvPolynomial (Fin d) K => p.coeff (Finsupp.single j 1))
        (LinearMap.mem_ker.1 hq)
      rw [hΛ, MvPolynomial.coeff_sum] at h
      simpa [MvPolynomial.coeff_X, Finsupp.single_eq_single_iff] using h
    have hmem : q ∈ E.dualCoannihilator := by
      rw [Submodule.mem_dualCoannihilator]
      intro H hH
      have hf : (Module.Dual.eval K Q q).comp E.subtype = 0 :=
        bE.ext fun j => by simpa using hj j
      simpa using LinearMap.congr_fun hf ⟨H, hH⟩
    rwa [hE, Subspace.dualAnnihilator_dualCoannihilator_eq] at hmem
  -- the generic point over `F' = K(X_1, …, X_d)`
  let F' := FractionRing (MvPolynomial (Fin d) K)
  have hι : Function.Injective (algebraMap (MvPolynomial (Fin d) K) F') :=
    IsFractionRing.injective _ _
  let lam : Q →ₗ[K] F' := (IsScalarTower.toAlgHom K (MvPolynomial (Fin d) K) F').toLinearMap ∘ₗ Λ
  have hlam : ∀ q, lam q = algebraMap (MvPolynomial (Fin d) K) F' (Λ q) := fun q => rfl
  have hlam0 : ∀ y, lam (π (single 0 y 1)) = 0 := fun y => by
    rw [hlam, hΛW _ (Submodule.subset_span ⟨y, rfl⟩), map_zero]
  have hkerlam : LinearMap.ker lam ≤ W := by
    intro q hq
    apply hker
    rw [LinearMap.mem_ker] at hq ⊢
    rw [hlam] at hq
    exact hι (by rw [hq, map_zero])
  set M := Mlam alg lam π r' with hMdef
  have hM0 : M.det = 0 := det_Mlam_eq_zero alg lam π hlam0 r'
  set μ : Fin r → F' := fun t => lam (z t) with hμ
  have hMt : ∀ t, Mlam alg lam π t = c t • M + μ t • (1 : Matrix (Fin 3) (Fin 3) F') := by
    intro t
    ext a b
    have h1 : Mlam alg lam π t a b = lam (π (phi alg t (single a b 1))) := rfl
    have h2 : M a b = lam (π (phi alg r' (single a b 1))) := rfl
    rw [h1, hA t, map_add, map_smul, map_smul, Matrix.add_apply, Matrix.smul_apply,
      Matrix.smul_apply, h2, Matrix.one_apply]
    by_cases hab : a = b
    · subst hab
      simp [trace_single_eq_same, hμ]
    · simp [trace_single_eq_of_ne _ _ _ hab, hab]
  have hdet : ∀ t, (c t • M + μ t • (1 : Matrix (Fin 3) (Fin 3) F')).det = 0 := fun t => by
    rw [← hMt]
    exact det_Mlam_eq_zero alg lam π hlam0 t
  -- `c_t = 0 ⇒ z_t(H) = 0`
  have hμ0 : ∀ t, c t = 0 → μ t = 0 := by
    intro t ht
    have h := hdet t
    rw [ht, zero_smul, zero_add, det_smul, det_one, mul_one, Fintype.card_fin] at h
    exact pow_eq_zero_iff (by norm_num) |>.1 h
  -- the roots of the characteristic polynomial of `M_{r'}(H)`
  have hroot : ∀ s : F', (Matrix.scalar (Fin 3) s - M).det = 0 →
      s ∈ M.charpoly.roots.toFinset := by
    intro s hs
    rw [Multiset.mem_toFinset, Polynomial.mem_roots M.charpoly_monic.ne_zero,
      Polynomial.IsRoot.def, Matrix.eval_charpoly]
    exact hs
  have hroot0 : (0 : F') ∈ M.charpoly.roots.toFinset := hroot 0 (by
    rw [map_zero, zero_sub, det_neg, hM0, mul_zero])
  have hrootμ : ∀ t, c t ≠ 0 →
      -(μ t / algebraMap K F' (c t)) ∈ M.charpoly.roots.toFinset := by
    intro t ht
    apply hroot
    have hc : algebraMap K F' (c t) ≠ 0 := by
      rwa [ne_eq, map_eq_zero_iff _ (algebraMap K F').injective]
    have h := hdet t
    have hrw : c t • M + μ t • (1 : Matrix (Fin 3) (Fin 3) F') =
        (-(algebraMap K F' (c t))) •
          (Matrix.scalar (Fin 3) (-(μ t / algebraMap K F' (c t))) - M) := by
      ext a b
      simp only [Matrix.add_apply, Matrix.smul_apply, Matrix.one_apply, Matrix.sub_apply,
        Matrix.scalar_apply, Matrix.diagonal_apply, smul_eq_mul]
      simp only [Algebra.smul_def]
      split_ifs
      · field_simp
        ring
      · ring
    rw [hrw, det_smul] at h
    exact (mul_eq_zero.1 h).resolve_left (pow_ne_zero _ (neg_ne_zero.2 hc))
  -- at most two nonzero values `−z_t(H)/c_t`
  set T : Finset F' := (Finset.univ.filter fun t => c t ≠ 0).image
    (fun t => -(μ t / algebraMap K F' (c t))) with hT
  have hTsub : insert 0 (T.erase 0) ⊆ M.charpoly.roots.toFinset := by
    intro s hs
    rcases Finset.mem_insert.1 hs with rfl | hs
    · exact hroot0
    · obtain ⟨t, ht, rfl⟩ := Finset.mem_image.1 (Finset.mem_of_mem_erase hs)
      exact hrootμ t (Finset.mem_filter.1 ht).2
  have hTcard : (T.erase 0).card ≤ 2 := by
    have h1 := Finset.card_le_card hTsub
    rw [Finset.card_insert_of_notMem (Finset.notMem_erase 0 T)] at h1
    have h2 := Multiset.toFinset_card_le M.charpoly.roots
    have h3 := Polynomial.card_roots' M.charpoly
    rw [Matrix.charpoly_natDegree_eq_dim, Fintype.card_fin] at h3
    omega
  -- the values `z_t(H)` span at most two dimensions over `K`
  have hμspan : ∀ t, μ t ∈ Submodule.span K ((T.erase 0 : Finset F') : Set F') := by
    intro t
    by_cases hct : c t = 0
    · rw [hμ0 t hct]; exact Submodule.zero_mem _
    have hc : algebraMap K F' (c t) ≠ 0 := by
      rwa [ne_eq, map_eq_zero_iff _ (algebraMap K F').injective]
    have heq : μ t = (-(c t)) • (-(μ t / algebraMap K F' (c t))) := by
      rw [Algebra.smul_def, map_neg]
      field_simp
    by_cases hs : -(μ t / algebraMap K F' (c t)) = 0
    · rw [heq, hs, smul_zero]; exact Submodule.zero_mem _
    rw [heq]
    refine Submodule.smul_mem _ _ (Submodule.subset_span ?_)
    rw [Finset.coe_erase, Set.mem_sdiff, Set.mem_singleton_iff]
    refine ⟨?_, hs⟩
    rw [Finset.mem_coe, hT]
    exact Finset.mem_image.2 ⟨t, Finset.mem_filter.2 ⟨Finset.mem_univ _, hct⟩, rfl⟩
  set S := Submodule.span K (Set.range z) with hS
  have hmap : S.map lam ≤ Submodule.span K ((T.erase 0 : Finset F') : Set F') := by
    rw [hS, Submodule.map_span, Submodule.span_le]
    rintro _ ⟨_, ⟨t, rfl⟩, rfl⟩
    exact hμspan t
  have hmap2 : finrank K (S.map lam) ≤ 2 := by
    have := Submodule.finrank_mono hmap
    exact this.trans ((finrank_span_finset_le_card (T.erase 0)).trans hTcard)
  -- rank–nullity on `S`
  have hrn := LinearMap.finrank_range_add_finrank_ker (lam.domRestrict S)
  rw [LinearMap.range_domRestrict, LinearMap.ker_domRestrict] at hrn
  have hk1 : finrank K ((LinearMap.ker lam).comap S.subtype) ≤ finrank K W := by
    have hle : ((LinearMap.ker lam).comap S.subtype).map S.subtype ≤ W :=
      (Submodule.map_comap_le _ _).trans hkerlam
    have := Submodule.finrank_mono hle
    rwa [Submodule.finrank_map_subtype_eq] at this
  have hWm : finrank K W ≤ m := by
    have := finrank_range_le_card (R := K) fun y : Fin m => π (single 0 y 1)
    rw [Set.finrank, Fintype.card_fin] at this
    exact this
  have hπS := Submodule.finrank_mono hrange
  omega

/-- `Q₀ = Σ_t D_t(sl)`, the span of the classes `π(Φ_t(ω))` with `tr ω = 0` (Astra §3.1). -/
def Q0sl (π : Matrix (Fin 3) (Fin m) K →ₗ[K] Q) : Submodule K Q :=
  Submodule.span K {q | ∃ (t : Fin r) (ω : Matrix (Fin 3) (Fin 3) K), trace ω = 0 ∧
    q = π (phi alg t ω)}

omit [FiniteDimensional K Q] in
theorem mkQ_phi_Q0sl (π : Matrix (Fin 3) (Fin m) K →ₗ[K] Q) (t : Fin r)
    (ω : Matrix (Fin 3) (Fin 3) K) :
    (Q0sl alg π).mkQ (π (phi alg t ω)) = trace ω • (Q0sl alg π).mkQ (π (phi alg t ω₀)) := by
  have h : π (phi alg t (ω - trace ω • ω₀)) ∈ Q0sl alg π :=
    Submodule.subset_span ⟨t, _, by
      rw [trace_sub, trace_smul, trace_ω₀, smul_eq_mul, mul_one, sub_self], rfl⟩
  rw [← map_smul, ← map_smul, ← map_smul]
  rw [← sub_eq_zero, ← map_sub, ← map_sub, ← map_sub, Submodule.mkQ_apply,
    Submodule.Quotient.mk_eq_zero]
  exact h

/-- **Astra §3 from the dichotomy.** If the factors are constant (`D_t = c_t D_{r'} + tr(·) z_t`,
Astra §3.3) or `dim Q₀ ≤ 3` (Astra §3.2, degree one), then `dim im π ≤ m + 2`. -/
theorem finrank_range_le_of_dichotomy (π : Matrix (Fin 3) (Fin m) K →ₗ[K] Q)
    (h : (∃ (r' : Fin r) (c : Fin r → K) (z : Fin r → Q),
        ∀ t ω, π (phi alg t ω) = c t • π (phi alg r' ω) + trace ω • z t) ∨
      finrank K (Q0sl alg π) ≤ 3) :
    finrank K (LinearMap.range π) ≤ m + 2 := by
  rcases h with ⟨r', c, z, hA⟩ | hQ
  · exact finrank_range_le_of_const alg π r' c z hA
  · have h1 := finrank_range_le_of_factor alg π (Q0sl alg π) (mkQ_phi_Q0sl alg π)
    have h2 := LinearMap.finrank_range_le π
    rw [Module.finrank_matrix, Fintype.card_fin, Fintype.card_fin, Module.finrank_self,
      mul_one] at h2
    omega

end RowsOne

section Dichotomy

open ThreeThreeLemmaB (genMat Pgen)

/-- **Astra §3.1–3.2 as a statement; not proved here.** If the rows at `(1, z₁, z₂)` have rank
`≤ 1` over `K(z₁, z₂)`, then either the factors `f_i` of `G_i = f_i G` are constant
(`D_t = c_t D_{r'} + tr(·) z_t`, Astra §3.3, which includes `G_i = 0` for all `i`) or
`dim Q₀ ≤ 3` (Astra §3.2, `G` of degree one). -/
def RowsDichotomy (K : Type u) [Field K] : Prop :=
  ∀ (m r : ℕ) (alg : BilinearAlgorithm K 3 3 m r) (N : ℕ)
    (π : Matrix (Fin 3) (Fin m) K →ₗ[K] (Fin N → K)),
    ((genMat alg π (Pgen K)).map
      (algebraMap (MvPolynomial (Fin 2) K) (FractionRing (MvPolynomial (Fin 2) K)))).rank ≤ 1 →
    (∃ (r' : Fin r) (c : Fin r → K) (z : Fin r → Fin N → K),
        ∀ t ω, π (phi alg t ω) = c t • π (phi alg r' ω) + trace ω • z t) ∨
      finrank K (Q0sl alg π) ≤ 3

/-- **Astra §3 (`RowBoundOne`) from the dichotomy of §3.1–3.2.** -/
theorem rowBoundOne_of_dichotomy {K : Type u} [Field K] (H : RowsDichotomy K) :
    RowBoundOne K := by
  intro m r alg N π hrk
  have h1 := LinearMap.finrank_range_add_finrank_ker π
  rw [Module.finrank_matrix, Fintype.card_fin, Fintype.card_fin, Module.finrank_self,
    mul_one] at h1
  have h2 := finrank_range_le_of_dichotomy alg π (H m r alg N π hrk)
  omega

/-- **`6m + 2 ≤ R_K(⟨3,3,m⟩)` for `m ≥ 5`, under the dichotomy of Astra §3.1–3.2.** -/
theorem three_three_rank_ge_five_of_dichotomy (K : Type u) [Field K] (H : RowsDichotomy K)
    (m : ℕ) (hm : 5 ≤ m) : 6 * m + 2 ≤ tensorRank K 3 3 m :=
  three_three_rank_ge_five_of K (rowBoundOne_of_dichotomy H) m hm

end Dichotomy

end ThreeThree
end YangBounds
