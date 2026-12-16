module
-- Außerhalb der Stufen, ungeprüft, kein Status.

public import YangBounds.ThreeThreeLinkB
public import YangBounds.ThreeThreeLemmaB

@[expose] public section

/-!
# ⟨3,3,m⟩ ≥ 6m + 2, stage 3: the chart `P = p / p₀` for Lemma B

Exploration package `erkundung/format-npm/lean/paket-stapleton/`, outside the project stages,
not checked, no status. Task: `erkundung/format-npm/auftrag-opus-lean-333-etappe3.md`, goal 2.

The generic row of the package is `p = prow = (x₀₀, x₀₁, x₀₂)` (row `0` of `Tg`). Lemma B
(`ThreeThreeLemmaB.lemmaB`) wants a point `P` with first coordinate `1` over a `K`-algebra `R`
that maps injectively into a field and specialises to the four points `pts K k`. Here
`R = K[x][x₀₀⁻¹]` (`Localization.Away x₀₀`), `P = (1, x₀₁/x₀₀, x₀₂/x₀₀)` and the field is
`GField K 2 2`.

* `ιL : R →ₐ[K] GField K 2 2`, injective (`ιL_injective`), `ιL (P i) = p i / p 0` (`ιL_Pch`).
* `specL k : R →ₐ[K] K` with `specL k (P i) = pts K k i` (`specL_Pch`).

## The rows of `M` at the chart (`hgen` of Lemma B)

`genMat alg π P` (Lemma B) has row `t` equal to `(π(L_t(P) ⊗ B_t(τ₁)), π(L_t(P) ⊗ B_t(τ₂)))`.
The package's `M = Mmap (genAlg alg)` has rows `λ_t ∈ (X ⊗ U)*`. With the test vectors
`Z^j_{i,y}` (`Zt`, slice `j'` equal to `(Sg⁻¹)_{·,i} ⊗ c_j(j'+1) e_y`, `c_j = Tg τ_j(P)`) one has
`M(Z^j_{i,y})_t = α_t(e_i pᵀ) β_t(τ_j(P) e_yᵀ)` (`Mmap_Zt`: the twist by `Sg` cancels, and
`τ_j(P) ∈ p^⊥` gives `c_j(0) = 0`). The linear map

  `ρ(λ)_{j,k} = p₀⁻¹ ∑_{i,y} π(e_{iy})_k λ(Z^j_{i,y})`   (`rhoL`)

sends `λ_t` to row `t` of `genMat alg π (p/p₀)` (`rhoL_rowForm`). It kills
`W = (S₀ ⊗ F) ⊗ T*` (`rhoL_lamS`, `kfun_span`: `π_F ∘ (Sgᵀ)⁻¹` vanishes on `eG S₀` because
`S₀ ≤ ker π`), and `W` vanishes on `ker M` (`lemmaA_gen`). `finrank_span_rows_le`
(`ThreeThreeLinkB`) gives

  `rk genMat(p/p₀) + 2 dim(S₀ ⊗ F) ≤ rk M = 2m + l`   (`genMat_rank_add_le`).

## Fable §6.2 at the generic point

`gen_no_short_decomp`: no decomposition of `⟨3, 3, m⟩` over `K` with all `α_t ≠ 0` has length
`6m + e`, `e ≤ 1`, when `m ≥ 7`: stage 1 (`gen_e_one_g_mem`), Lemma A (`lemmaA_33_of_alg`),
`π = piQ S₀`, `genMat_rank_add_le`, `ThreeThreeLemmaB.lemmaB` with `R = K[x][x₀₀⁻¹]`,
`P = p/p₀`, and `arith_g34`.
-/

namespace YangBounds
namespace ThreeThree

open Module PlusOne MvPolynomial

section Chart

variable (K : Type u) [Field K]

/-- `x₀₀`, the first coordinate of the generic row. -/
noncomputable abbrev x00 : GPoly K 2 2 := X (Sum.inr (0, 0))

/-- `R = K[x][x₀₀⁻¹]`. -/
abbrev RL := Localization.Away (x00 K)

theorem algebraMap_x00_pow_isUnit (y : Submonoid.powers (x00 K)) :
    IsUnit (algebraMap (GPoly K 2 2) (GField K 2 2) (y : GPoly K 2 2)) := by
  obtain ⟨n, hn⟩ := y.2
  rw [← hn, map_pow]
  exact (isUnit_iff_ne_zero.2 (xg_ne_zero K 2 2 (Sum.inr (0, 0)))).pow n

/-- `R → GField K 2 2`. -/
noncomputable def ιL : RL K →ₐ[K] GField K 2 2 :=
  IsLocalization.liftAlgHom (M := Submonoid.powers (x00 K))
    (f := Algebra.ofId (GPoly K 2 2) (GField K 2 2) |>.restrictScalars K)
    (algebraMap_x00_pow_isUnit K)

theorem x00_ne_zero : x00 K ≠ 0 := X_ne_zero _

theorem ιL_injective : Function.Injective (ιL K) := by
  show Function.Injective (IsLocalization.lift (M := Submonoid.powers (x00 K))
    (g := algebraMap (GPoly K 2 2) (GField K 2 2)) _)
  rw [IsLocalization.lift_injective_iff]
  intro x y
  have h1 : Function.Injective (algebraMap (GPoly K 2 2) (RL K)) :=
    IsLocalization.injective (RL K) (powers_le_nonZeroDivisors_of_noZeroDivisors (x00_ne_zero K))
  have h2 : Function.Injective (algebraMap (GPoly K 2 2) (GField K 2 2)) :=
    IsFractionRing.injective _ _
  exact ⟨fun h => by rw [h1 h], fun h => by rw [h2 h]⟩

/-- The chart `P = (1, x₀₁/x₀₀, x₀₂/x₀₀)` over `R`. -/
noncomputable def Pch : Fin 3 → RL K := fun i =>
  IsLocalization.mk' (RL K) (X (Sum.inr (0, i)) : GPoly K 2 2)
    (⟨x00 K, Submonoid.mem_powers _⟩ : Submonoid.powers (x00 K))

theorem ιL_Pch (i : Fin 3) :
    ιL K (Pch K i) = prow K 2 2 i / prow K 2 2 0 := by
  show IsLocalization.lift (M := Submonoid.powers (x00 K))
    (g := algebraMap (GPoly K 2 2) (GField K 2 2)) _ (Pch K i) = _
  rw [Pch, IsLocalization.lift_mk'_spec]
  show xg K 2 2 (Sum.inr (0, i)) =
    xg K 2 2 (Sum.inr (0, 0)) * (xg K 2 2 (Sum.inr (0, i)) / xg K 2 2 (Sum.inr (0, 0)))
  rw [mul_div_cancel₀ _ (xg_ne_zero K 2 2 _)]

theorem Pch_zero : Pch K 0 = 1 := by
  rw [Pch, IsLocalization.mk'_self]

/-- The evaluation point for the `k`-th point of `pts`: `x₀ⱼ ↦ pts k j`, everything else `0`. -/
def ptEval (k : Fin 4) : Var 2 2 → K
  | Sum.inr (0, j) => ThreeThreeLemmaB.pts K k j
  | _ => 0

theorem pts_zero (k : Fin 4) : ThreeThreeLemmaB.pts K k 0 = 1 := by
  fin_cases k <;> rfl

theorem eval_x00_pow_isUnit (k : Fin 4) (y : Submonoid.powers (x00 K)) :
    IsUnit ((aeval (ptEval K k)) (y : GPoly K 2 2)) := by
  obtain ⟨n, hn⟩ := y.2
  rw [← hn, map_pow]
  have : aeval (ptEval K k) (x00 K) = 1 := by
    rw [x00, aeval_X]
    exact pts_zero K k
  rw [this, one_pow]
  exact isUnit_one

/-- The specialisation `R → K` at the `k`-th point. -/
noncomputable def specL (k : Fin 4) : RL K →ₐ[K] K :=
  IsLocalization.liftAlgHom (M := Submonoid.powers (x00 K))
    (f := aeval (ptEval K k)) (eval_x00_pow_isUnit K k)

theorem specL_Pch (k : Fin 4) (i : Fin 3) :
    specL K k (Pch K i) = ThreeThreeLemmaB.pts K k i := by
  show IsLocalization.lift (M := Submonoid.powers (x00 K))
    (g := (aeval (ptEval K k)).toRingHom) _ (Pch K i) = _
  rw [Pch, IsLocalization.lift_mk'_spec]
  show aeval (ptEval K k) (X (Sum.inr (0, i))) =
    aeval (ptEval K k) (x00 K) * ThreeThreeLemmaB.pts K k i
  rw [x00, aeval_X, aeval_X]
  show ThreeThreeLemmaB.pts K k i = ThreeThreeLemmaB.pts K k 0 * ThreeThreeLemmaB.pts K k i
  rw [pts_zero, one_mul]

end Chart


/-! ## The rows of `M` at the chart `P = p / p₀` -/

section Rows

open Matrix ThreeThreeLemmaB

variable {K : Type u} [Field K] {m r : ℕ} (alg : BilinearAlgorithm K (2 + 1) (2 + 1) m r)

/-- `P = p / p₀` over `GField K 2 2`. -/
noncomputable def Pf (K : Type u) [Field K] : Fin 3 → GField K 2 2 :=
  fun i => prow K 2 2 i / prow K 2 2 0

theorem prow_zero_ne_zero : prow K 2 2 0 ≠ 0 := xg_ne_zero K 2 2 _

theorem genMat_map_ιL {N : ℕ} (π : Matrix (Fin 3) (Fin m) K →ₗ[K] (Fin N → K)) :
    (genMat alg π (Pch K)).map (ιL K) = genMat alg π (Pf K) := by
  ext t ⟨j, k⟩
  have hP : ∀ i, ιL K (Pch K i) = Pf K i := ιL_Pch K
  have hτ : ∀ b, ιL K (tau (Pch K) j b) = tau (Pf K) j b := by
    intro b
    simp only [tau, map_sub]
    split_ifs <;> simp [hP]
  simp only [genMat, Matrix.map_apply, Matrix.of_apply, map_sum, map_mul, hP, hτ,
    AlgHom.commutes]

/-- `c_j = Tg τ_j(P)`: the coordinates of `τ_j(P) ∈ p^⊥` in the basis `Tg⁻¹ e_{j'}`. -/
noncomputable def cT (j : Fin 2) : Fin 3 → GField K 2 2 := Tg K 2 2 *ᵥ tau (Pf K) j

theorem cT_zero (j : Fin 2) : cT (K := K) j 0 = 0 := by
  have h0 := prow_zero_ne_zero (K := K)
  have hT : ∀ b, (Tg K 2 2) 0 b = prow K 2 2 b := fun b => rfl
  simp only [cT, Matrix.mulVec, dotProduct, tau, Pf, hT, Fin.sum_univ_succ, Fin.sum_univ_zero]
  fin_cases j <;> simp <;> field_simp <;> ring

theorem unitMatrix_eq_single {R : Type*} [Field R] {p q : ℕ} (i : Fin p) (j : Fin q) :
    (unitMatrix i j : Matrix (Fin p) (Fin q) R) = Matrix.single i j 1 := by
  ext x y
  simp only [unitMatrix, Matrix.of_apply, Matrix.single_apply]
  by_cases hx : i = x <;> by_cases hy : j = y <;> simp [hx, hy, eq_comm]

/-- The test vectors `Z^{j}_{i,y}`: slice `j'` is `(Sg⁻¹)_{·,i} ⊗ c_j(j'+1) e_y`. -/
noncomputable def Zt (j : Fin 2) (i : Fin 3) (y : Fin m) :
    Fin 2 → Matrix (Fin (2 + 1)) (Fin m) (GField K 2 2) :=
  fun j' => Matrix.of fun kk y' => (Sg K 2 2)⁻¹ kk i * (cT j j'.succ * if y' = y then 1 else 0)

theorem emb_rowMap_Zt (j : Fin 2) (i : Fin 3) (y : Fin m) (kk : Fin (2 + 1)) :
    emb (rowMap kk (Zt (K := K) j i y)) =
      (Sg K 2 2)⁻¹ kk i • vecMulVec (cT j) (Pi.single y 1) := by
  ext b y'
  refine Fin.cases ?_ (fun b => ?_) b
  · simp [emb_apply_zero, vecMulVec_apply, cT_zero]
  · simp only [emb_apply_succ, rowMap_apply, Zt, Matrix.of_apply, Matrix.smul_apply,
      vecMulVec_apply, smul_eq_mul, Pi.single_apply]

theorem sum_alpha_gen (t : Fin r) (i : Fin 3) :
    ∑ kk, (Sg K 2 2)⁻¹ kk i * (genAlg alg).alpha t (eA kk 0) =
      (alg.baseChange (GField K 2 2)).alpha t (unitMatrix i 0 * Tg K 2 2) := by
  simp only [genAlg, YangN3Teil2.changeBasis_alpha_apply]
  simp_rw [← smul_eq_mul, ← map_smul, ← map_sum]
  congr 1
  have hS : (Sg K 2 2) * (Sg K 2 2)⁻¹ = 1 := Matrix.mul_nonsing_inv _ (isUnit_det_Sg K 2 2)
  have h : ∑ kk, (Sg K 2 2)⁻¹ kk i • (unitMatrix kk 0 : Matrix (Fin (2 + 1)) (Fin (2 + 1)) _) =
      (Sg K 2 2)⁻¹ * unitMatrix i 0 := by
    ext x z
    simp only [Matrix.sum_apply, Matrix.smul_apply, unitMatrix, Matrix.of_apply, smul_eq_mul,
      Matrix.mul_apply]
    by_cases hz : z = 0 <;> simp [hz]
  calc ∑ kk, (Sg K 2 2)⁻¹ kk i • (Sg K 2 2 * eA kk 0 * Tg K 2 2)
      = Sg K 2 2 * (∑ kk, (Sg K 2 2)⁻¹ kk i •
          (unitMatrix kk 0 : Matrix (Fin (2 + 1)) (Fin (2 + 1)) (GField K 2 2))) * Tg K 2 2 := by
        rw [Matrix.mul_sum, Finset.sum_mul]
        refine Finset.sum_congr rfl fun kk _ => ?_
        rw [Matrix.mul_smul, Matrix.smul_mul]
    _ = _ := by rw [h, ← Matrix.mul_assoc, hS, Matrix.one_mul]; rfl

theorem Mmap_Zt (j : Fin 2) (i : Fin 3) (y : Fin m) (t : Fin r) :
    Mmap (genAlg alg) (Zt j i y) t =
      (alg.baseChange (GField K 2 2)).alpha t (unitMatrix i 0 * Tg K 2 2) *
        (alg.baseChange (GField K 2 2)).beta t (vecMulVec (tau (Pf K) j) (Pi.single y 1)) := by
  simp only [Mmap, LinearMap.sum_apply, Finset.sum_apply, LinearMap.comp_apply, φ, fv,
    prodMap]
  show ∑ c, (genAlg alg).alpha t (eA c 0) * (genAlg alg).beta t (emb (rowMap c (Zt j i y))) = _
  simp only [emb_rowMap_Zt, map_smul, smul_eq_mul]
  have hb : (genAlg alg).beta t (vecMulVec (cT j) (Pi.single y 1)) =
      (alg.baseChange (GField K 2 2)).beta t (vecMulVec (tau (Pf K) j) (Pi.single y 1)) := by
    rw [genAlg_beta, Matrix.mul_vecMulVec, cT, Matrix.mulVec_mulVec,
      Matrix.nonsing_inv_mul _ (isUnit_det_Tg K 2 2), Matrix.one_mulVec]
  rw [hb, ← sum_alpha_gen, Finset.sum_mul]
  exact Finset.sum_congr rfl fun c _ => by ring


theorem alpha_unit_mul_Tg (t : Fin r) (i : Fin 3) :
    (alg.baseChange (GField K 2 2)).alpha t (unitMatrix i 0 * Tg K 2 2) =
      ∑ a, prow K 2 2 a * algebraMap K (GField K 2 2) (alg.alpha t (Matrix.single i a 1)) := by
  have h : (unitMatrix i 0 * Tg K 2 2 : Matrix (Fin (2 + 1)) (Fin (2 + 1)) (GField K 2 2)) =
      ∑ a, prow K 2 2 a • unitMatrix i a := by
    ext x z
    simp only [Matrix.mul_apply, unitMatrix, Matrix.of_apply, Matrix.sum_apply,
      Matrix.smul_apply, smul_eq_mul]
    by_cases hx : x = i <;> simp [hx, prow, Tg, matT]
  rw [h, map_sum]
  refine Finset.sum_congr rfl fun a _ => ?_
  rw [map_smul, smul_eq_mul, baseChange_alpha_unit, unitMatrix_eq_single]

theorem beta_vecMulVec (t : Fin r) (v : Fin 3 → GField K 2 2) (y : Fin m) :
    (alg.baseChange (GField K 2 2)).beta t (vecMulVec v (Pi.single y 1)) =
      ∑ b, v b * algebraMap K (GField K 2 2) (alg.beta t (Matrix.single b y 1)) := by
  have h : (vecMulVec v (Pi.single y 1) : Matrix (Fin (2 + 1)) (Fin m) (GField K 2 2)) =
      ∑ b, v b • unitMatrix b y := by
    ext x z
    simp only [vecMulVec_apply, unitMatrix, Matrix.of_apply, Matrix.sum_apply,
      Matrix.smul_apply, smul_eq_mul, Pi.single_apply]
    by_cases hz : z = y <;> simp [hz]
  rw [h, map_sum]
  refine Finset.sum_congr rfl fun b _ => ?_
  rw [map_smul, smul_eq_mul, baseChange_beta_unit, unitMatrix_eq_single]

theorem pi_phi_single {N : ℕ} (π : Matrix (Fin 3) (Fin m) K →ₗ[K] (Fin N → K)) (t : Fin r)
    (a b : Fin 3) (k : Fin N) :
    π (phi alg t (Matrix.single a b 1)) k =
      ∑ i, ∑ y, alg.alpha t (Matrix.single i a 1) * alg.beta t (Matrix.single b y 1) *
        π (Matrix.single i y 1) k := by
  conv_lhs => rw [matrix_eq_sum_single (phi alg t (Matrix.single a b 1))]
  simp only [map_sum, Finset.sum_apply]
  refine Finset.sum_congr rfl fun i _ => Finset.sum_congr rfl fun y _ => ?_
  rw [show Matrix.single i y (phi alg t (Matrix.single a b 1) i y) =
      (phi alg t (Matrix.single a b 1) i y) • Matrix.single i y (1 : K) by
    rw [Matrix.smul_single, smul_eq_mul, mul_one], map_smul, Pi.smul_apply, smul_eq_mul,
    phi_apply]
  congr 1
  simp [Matrix.mul_apply, Matrix.single_apply, Lmat, Bmat, ite_and]

theorem sum4_comm {M : Type*} [AddCommMonoid M] (f : Fin 3 → Fin 3 → Fin 3 → Fin m → M) :
    ∑ a, ∑ b, ∑ i, ∑ y, f a b i y = ∑ i, ∑ y, ∑ a, ∑ b, f a b i y := by
  calc _ = ∑ a, ∑ i, ∑ b, ∑ y, f a b i y := Finset.sum_congr rfl fun a _ => Finset.sum_comm
    _ = ∑ i, ∑ a, ∑ b, ∑ y, f a b i y := Finset.sum_comm
    _ = ∑ i, ∑ a, ∑ y, ∑ b, f a b i y :=
        Finset.sum_congr rfl fun i _ => Finset.sum_congr rfl fun a _ => Finset.sum_comm
    _ = _ := Finset.sum_congr rfl fun i _ => Finset.sum_comm

/-- The projection `ρ : (X ⊗ U)* → (Q_F)²`, `λ ↦ (p₀⁻¹ ∑_{i,y} π(e_{iy}) λ(Z^j_{i,y}))_j`. -/
noncomputable def rhoL {N : ℕ} (π : Matrix (Fin 3) (Fin m) K →ₗ[K] (Fin N → K)) :
    Module.Dual (GField K 2 2) (Fin 2 → Matrix (Fin (2 + 1)) (Fin m) (GField K 2 2)) →ₗ[GField K 2 2]
      (Fin 2 × Fin N → GField K 2 2) where
  toFun l jk := (prow K 2 2 0)⁻¹ *
    ∑ i, ∑ y, algebraMap K (GField K 2 2) (π (Matrix.single i y 1) jk.2) * l (Zt jk.1 i y)
  map_add' l l' := by
    funext jk
    simp only [LinearMap.add_apply, mul_add, Finset.sum_add_distrib, Pi.add_apply]
  map_smul' c l := by
    funext jk
    simp only [LinearMap.smul_apply, smul_eq_mul, RingHom.id_apply, Pi.smul_apply,
      Finset.mul_sum]
    exact Finset.sum_congr rfl fun i _ => Finset.sum_congr rfl fun y _ => by ring

theorem rhoL_rowForm {N : ℕ} (π : Matrix (Fin 3) (Fin m) K →ₗ[K] (Fin N → K)) (t : Fin r) :
    rhoL π (rowForm (Mmap (genAlg alg)) t) = genMat alg π (Pf K) t := by
  funext ⟨j, k⟩
  have h0 := prow_zero_ne_zero (K := K)
  simp only [rhoL, LinearMap.coe_mk, AddHom.coe_mk, rowForm, LinearMap.comp_apply,
    LinearMap.proj_apply, Mmap_Zt, alpha_unit_mul_Tg, beta_vecMulVec, genMat, Matrix.of_apply,
    pi_phi_single, map_sum, map_mul, Finset.mul_sum, Finset.sum_mul]
  rw [sum4_comm]
  refine Finset.sum_congr rfl fun i _ => Finset.sum_congr rfl fun y _ => ?_
  rw [Finset.sum_comm]
  refine Finset.sum_congr rfl fun a _ => Finset.sum_congr rfl fun b _ => ?_
  simp only [Pf]
  field_simp


/-! ### `W = (S₀ ⊗ F) ⊗ T*` and its image under `ρ` -/

/-- `Ψ ↦ (Z ↦ ⟨Ψ, Z_j⟩)`. -/
noncomputable def lamJ (j : Fin 2) :
    Matrix (Fin (2 + 1)) (Fin m) (GField K 2 2) →ₗ[GField K 2 2]
      Module.Dual (GField K 2 2) (Fin 2 → Matrix (Fin (2 + 1)) (Fin m) (GField K 2 2)) :=
  LinearMap.mk₂ (GField K 2 2) (fun Ψ Z => frob Ψ (Z j))
    (fun Ψ Ψ' Z => frob_add_left Ψ Ψ' (Z j)) (fun c Ψ Z => frob_smul_left c Ψ (Z j))
    (fun Ψ Z Z' => frob_add_right Ψ (Z j) (Z' j)) (fun c Ψ Z => frob_smul_right c Ψ (Z j))

theorem lamJ_apply (j : Fin 2) (Ψ : Matrix (Fin (2 + 1)) (Fin m) (GField K 2 2))
    (Z : Fin 2 → Matrix (Fin (2 + 1)) (Fin m) (GField K 2 2)) : lamJ j Ψ Z = frob Ψ (Z j) := rfl

/-- `(Ψ₀, Ψ₁) ↦ (Z ↦ ⟨Ψ₀, Z₀⟩ + ⟨Ψ₁, Z₁⟩)` on `S × S`. -/
noncomputable def lamS (S : Submodule (GField K 2 2) (Matrix (Fin (2 + 1)) (Fin m) (GField K 2 2))) :
    (S × S) →ₗ[GField K 2 2]
      Module.Dual (GField K 2 2) (Fin 2 → Matrix (Fin (2 + 1)) (Fin m) (GField K 2 2)) :=
  ((lamJ 0) ∘ₗ S.subtype).coprod ((lamJ 1) ∘ₗ S.subtype)

theorem lamS_apply (S : Submodule (GField K 2 2) (Matrix (Fin (2 + 1)) (Fin m) (GField K 2 2)))
    (x : S × S) (Z : Fin 2 → Matrix (Fin (2 + 1)) (Fin m) (GField K 2 2)) :
    lamS S x Z = frob (x.1 : Matrix (Fin (2 + 1)) (Fin m) (GField K 2 2)) (Z 0) +
      frob (x.2 : Matrix (Fin (2 + 1)) (Fin m) (GField K 2 2)) (Z 1) := rfl

theorem frob_zero_right {R : Type*} [Field R] (Ψ : Matrix (Fin (2 + 1)) (Fin m) R) :
    frob Ψ 0 = 0 := by
  simp [frob]

theorem lamS_injective (S : Submodule (GField K 2 2) (Matrix (Fin (2 + 1)) (Fin m) (GField K 2 2))) :
    Function.Injective (lamS S) := by
  refine (injective_iff_map_eq_zero _).2 fun x hx => ?_
  have h0 : (x.1 : Matrix (Fin (2 + 1)) (Fin m) (GField K 2 2)) = 0 :=
    frob_eq_zero_of_forall fun Y => by
      have := LinearMap.congr_fun hx (Pi.single 0 Y)
      rw [lamS_apply] at this
      simpa [frob_zero_right] using this
  have h1 : (x.2 : Matrix (Fin (2 + 1)) (Fin m) (GField K 2 2)) = 0 :=
    frob_eq_zero_of_forall fun Y => by
      have := LinearMap.congr_fun hx (Pi.single 1 Y)
      rw [lamS_apply] at this
      simpa [frob_zero_right] using this
  exact Prod.ext (Subtype.ext h0) (Subtype.ext h1)

theorem frob_Zt (Ψ : Matrix (Fin (2 + 1)) (Fin m) (GField K 2 2)) (j : Fin 2) (i : Fin 3)
    (y : Fin m) (j' : Fin 2) :
    frob Ψ (Zt j i y j') = cT j j'.succ * (Ψᵀ * (Sg K 2 2)⁻¹) y i := by
  simp only [frob, Zt, Matrix.of_apply, Matrix.mul_apply, Matrix.transpose_apply,
    Finset.mul_sum]
  refine Finset.sum_congr rfl fun kk _ => ?_
  simp only [mul_ite, mul_one, mul_zero, Finset.sum_ite_eq', Finset.mem_univ, ite_true]
  ring

/-- `Ψ ↦ ∑_{i,y} π(e_{iy})_k (Ψᵀ Sg⁻¹)_{y,i}`. -/
noncomputable def kfun {N : ℕ} (π : Matrix (Fin 3) (Fin m) K →ₗ[K] (Fin N → K)) (k : Fin N) :
    Matrix (Fin (2 + 1)) (Fin m) (GField K 2 2) →ₗ[GField K 2 2] GField K 2 2 where
  toFun Ψ := ∑ i, ∑ y, algebraMap K (GField K 2 2) (π (Matrix.single i y 1) k) *
    (Ψᵀ * (Sg K 2 2)⁻¹) y i
  map_add' Ψ Ψ' := by
    simp only [Matrix.transpose_add, Matrix.add_mul, Matrix.add_apply, mul_add,
      Finset.sum_add_distrib]
  map_smul' c Ψ := by
    simp only [Matrix.transpose_smul, Matrix.smul_mul, Matrix.smul_apply, smul_eq_mul,
      RingHom.id_apply, Finset.mul_sum]
    exact Finset.sum_congr rfl fun i _ => Finset.sum_congr rfl fun y _ => by ring

theorem eG_transpose_mul (Φ : Matrix (Fin (2 + 1)) (Fin m) K) :
    (eG (a := 2) Φ)ᵀ * (Sg K 2 2)⁻¹ = (Φ.map (algebraMap K (GField K 2 2)))ᵀ := by
  rw [eG_apply, Matrix.transpose_mul, Matrix.transpose_transpose, Matrix.mul_assoc,
    Matrix.mul_nonsing_inv _ (isUnit_det_Sg K 2 2), Matrix.mul_one]

theorem kfun_eG {N : ℕ} (π : Matrix (Fin 3) (Fin m) K →ₗ[K] (Fin N → K)) (k : Fin N)
    (Φ : Matrix (Fin (2 + 1)) (Fin m) K) :
    kfun π k (eG Φ) = algebraMap K (GField K 2 2) (π Φ k) := by
  simp only [kfun, LinearMap.coe_mk, AddHom.coe_mk]
  rw [eG_transpose_mul]
  conv_rhs => rw [matrix_eq_sum_single Φ]
  simp only [map_sum, Finset.sum_apply, Matrix.transpose_apply, Matrix.map_apply]
  refine Finset.sum_congr rfl fun i _ => Finset.sum_congr rfl fun y _ => ?_
  rw [show Matrix.single i y (Φ i y) = Φ i y • Matrix.single i y (1 : K) by
    rw [Matrix.smul_single, smul_eq_mul, mul_one], map_smul, Pi.smul_apply, smul_eq_mul,
    map_mul, mul_comm]

theorem kfun_span {N : ℕ} (π : Matrix (Fin 3) (Fin m) K →ₗ[K] (Fin N → K)) (k : Fin N)
    (S₀ : Submodule K (Matrix (Fin (2 + 1)) (Fin m) K)) (hπ : S₀ ≤ LinearMap.ker π)
    {Ψ : Matrix (Fin (2 + 1)) (Fin m) (GField K 2 2)}
    (hΨ : Ψ ∈ Submodule.span (GField K 2 2) (eG '' (S₀ : Set _))) : kfun π k Ψ = 0 := by
  have hle : Submodule.span (GField K 2 2) (eG '' (S₀ : Set _)) ≤ LinearMap.ker (kfun π k) := by
    rw [Submodule.span_le]
    rintro _ ⟨Φ, hΦ, rfl⟩
    show kfun π k (eG Φ) = 0
    rw [kfun_eG, LinearMap.mem_ker.1 (hπ hΦ)]
    simp
  exact hle hΨ

theorem rhoL_lamS {N : ℕ} (π : Matrix (Fin 3) (Fin m) K →ₗ[K] (Fin N → K))
    (S : Submodule (GField K 2 2) (Matrix (Fin (2 + 1)) (Fin m) (GField K 2 2))) (x : S × S)
    (j : Fin 2) (k : Fin N) :
    rhoL π (lamS S x) (j, k) = (prow K 2 2 0)⁻¹ *
      (cT j (0 : Fin 2).succ * kfun π k x.1 + cT j (1 : Fin 2).succ * kfun π k x.2) := by
  simp only [rhoL, LinearMap.coe_mk, AddHom.coe_mk, lamS_apply, frob_Zt, kfun]
  congr 1
  simp only [mul_add, Finset.sum_add_distrib, Finset.mul_sum]
  congr 1 <;> exact Finset.sum_congr rfl fun i _ => Finset.sum_congr rfl fun y _ => by ring

/-! ### The rank bound `rk ≤ t₀` at the chart -/

/-- **`hgen` of Lemma B** (Fable §5.2, step 1, first sentence): the rows of `genMat` at
`P = p/p₀` span at most `2m + l − 2 dim S₀`. -/
theorem genMat_rank_add_le (hα : ∀ t, alg.alpha t ≠ 0)
    (S₀ : Submodule K (Matrix (Fin (2 + 1)) (Fin m) K))
    (hS : ∀ Ψ ∈ Submodule.span (GField K 2 2) (eG '' (S₀ : Set _)),
      ∀ Z : Fin 2 → Matrix (Fin (2 + 1)) (Fin m) (GField K 2 2),
        Mmap (genAlg alg) Z = 0 → ∀ i, frob Ψ (Z i) = 0)
    {N : ℕ} (π : Matrix (Fin 3) (Fin m) K →ₗ[K] (Fin N → K)) (hπ : S₀ ≤ LinearMap.ker π) :
    (genMat alg π (Pf K)).rank +
        2 * finrank (GField K 2 2) (Submodule.span (GField K 2 2)
          (eG (a := 2) '' (S₀ : Set (Matrix (Fin (2 + 1)) (Fin m) K)))) ≤
      2 * m + finrank (GField K 2 2) (LinearMap.range (Lq (genAlg alg))) := by
  set S := Submodule.span (GField K 2 2)
    (eG (a := 2) '' (S₀ : Set (Matrix (Fin (2 + 1)) (Fin m) K)))
  set W := LinearMap.range (lamS S)
  have hW : ∀ w ∈ W, ∀ Z ∈ LinearMap.ker (Mmap (genAlg alg)), w Z = 0 := by
    rintro _ ⟨x, rfl⟩ Z hZ
    rw [lamS_apply, hS _ x.1.2 Z hZ 0, hS _ x.2.2 Z hZ 1, add_zero]
  have hρ : W ≤ LinearMap.ker (rhoL π) := by
    rintro _ ⟨x, rfl⟩
    rw [LinearMap.mem_ker]
    funext ⟨j, k⟩
    rw [rhoL_lamS, kfun_span π k S₀ hπ x.1.2, kfun_span π k S₀ hπ x.2.2]
    simp
  have hb := finrank_span_rows_le (Mmap (genAlg alg)) W hW (rhoL π) hρ
  have hrows : (fun t => rhoL π (rowForm (Mmap (genAlg alg)) t)) = genMat alg π (Pf K) :=
    funext fun t => rhoL_rowForm alg π t
  have hrk : (genMat alg π (Pf K)).rank = finrank (GField K 2 2)
      (Submodule.span (GField K 2 2) (Set.range (genMat alg π (Pf K)))) :=
    Matrix.rank_eq_finrank_span_row _
  rw [hrows, ← hrk] at hb
  have hWd : finrank (GField K 2 2) W = 2 * finrank (GField K 2 2) S := by
    rw [LinearMap.finrank_range_of_inj (lamS_injective S), Module.finrank_prod]
    ring
  rw [hWd, range_Mmap _ (genSN1 alg hα), probe_finrank_P _ (genSN1 alg hα)] at hb
  exact hb

end Rows


/-! ## Fable §6.2: no short decomposition at the generic point -/

section Final

open ThreeThreeLemmaB (genMat)

variable {K : Type u} [Field K]

/-- **Fable §6, generic form.** No decomposition of `⟨3,3,m⟩` over `K` with all `α_t ≠ 0` has
length `6m + e` with `e ≤ 1` when `m ≥ 7`. Stage 1 gives `e = 1`, `g ∈ {3, 4}`; Lemma A gives
`S₀`; the row-space bound gives `hgen` with `t₀ = 2m + l − 2 dim S₀`; Lemma B gives (B); the
arithmetic of §6.2 closes. -/
theorem gen_no_short_decomp {m r : ℕ} (alg : BilinearAlgorithm K (2 + 1) (2 + 1) m r)
    (hα : ∀ t, alg.alpha t ≠ 0) (e : ℕ) (he : e ≤ 1) (hr : r = (2 + 1 + (2 + 1)) * m + e)
    (hm : 7 ≤ m) : False := by
  obtain ⟨he1, hg3, hg4, S₀, hmap, hS, hd, ht⟩ := lemmaA_33_of_alg alg hα e he hr (by omega)
  subst he1
  obtain ⟨r1, -, -⟩ := balance_rigid (genAlg alg) (genSN1 alg hα) hr hg3
  have hSF : finrank (GField K 2 2) (Submodule.span (GField K 2 2)
      (eG (a := 2) '' (S₀ : Set (Matrix (Fin (2 + 1)) (Fin m) K)))) =
        finrank (GField K 2 2) (Dv (genAlg alg)) := by
    rw [← hmap]
    exact (Submodule.equivMapOfInjective _ (WdualL_injective (genAlg alg)) _).finrank_eq
  have hπ : S₀ ≤ LinearMap.ker (piQ S₀) := (ker_piQ S₀).ge
  have hrank := genMat_rank_add_le alg hα S₀ hS (piQ S₀) hπ
  have hl := l_le (genAlg alg) (genSN1 alg hα) 1 hr
  set l := finrank (GField K 2 2) (LinearMap.range (Lq (genAlg alg)))
  set h := finrank (GField K 2 2) (LinearMap.range (Hq (genAlg alg)))
  set t₀ := 2 * m + l - 2 * finrank K S₀
  have hgen : ((genMat alg (piQ S₀) (Pch K)).map (ιL K).toRingHom).rank ≤ t₀ := by
    rw [show (genMat alg (piQ S₀) (Pch K)).map (ιL K).toRingHom =
      genMat alg (piQ S₀) (Pf K) from genMat_map_ιL alg (piQ S₀)]
    omega
  have hB := ThreeThreeLemmaB.lemmaB alg (ιL K).toRingHom (ιL_injective K) (piQ S₀) (Pch K) t₀
    (fun k => ⟨specL K k, specL_Pch K k⟩) hgen
  rw [finrank_ker_piQ] at hB
  exact arith_g34 m h l (finrank K S₀) t₀ hm (by omega) hg3 hg4 hd ht (by omega) hB

end Final

end ThreeThree
end YangBounds
