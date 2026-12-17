module
-- Außerhalb der Stufen, ungeprüft, kein Status.

public import YangBounds.PlusOneBudget
public import YangBounds.PlusOneFrame
public import Mathlib.LinearAlgebra.Dual.Lemmas

@[expose] public section

/-!
# Stapleton plus one: multiplication budget (3), dual space (4), multi-slice dual
inclusion (5)

Package `paket-plus-eins` (`erkundung/stufe17-vorbereitung/lean/paket-plus-eins/`), outside the
project stages, not checked, no status.

Role in this package: the multiplication budget (3), the dual space (4) and the multi-slice dual
inclusion (5), used by `PlusOneSlice.lean`. Needed for the end theorems `stapleton_plus_one_all`,
`plus_one_bundle`, `three_three_plus_one_ge_five` (`PlusOneFamilySolution.lean`).

Origin: `erkundung/format-npm/lean/paket-stapleton/PlusOneDual.lean`. Declarations that no end
theorem needs were removed in the clean-up round; sources, plans, tasks and stage names below refer
to that origin.

Prose source: `erkundung/format-npm/chatgpt-stapleton-plus-eins.md` (S1), §4.2 and §4.3. Plan:
`erkundung/format-npm/opus-buendelung-stapleton-yang.md` (stage E2, the gate).

Objects (all for an algorithm `alg` of `⟨d+1, a+1, m⟩` of length `r`, frame of
`PlusOneFrame.lean`; S1 divides by `u = A_{e₀}`, here `J = u·B` and `ker W = u·𝒦`):
* `qv k = A_{e_k} / u` (S1 `q_{e_k}`), `Asp = span (qv)` (S1 `𝒜`); `qv 0 = 1` under SN1.
* `Asp * ker W` is `u·(𝒜𝒦)`; `Dv = (Asp * ker W)^⊥` (S1 `D^∨`, up to the factor `u⁻¹`),
  `Gsp = Asp * Dv` (S1 `G`), `j = dim Gsp`. Orthogonality is for the standard dot product.
* `Mmap : (X ⊗ Y)^a → K^r` (S1 `M`, times `u`), with `X ⊗ Y` written as `(d+1) × m` matrices
  and `x ⊗ (y_1, …, y_a) = (x y_1ᵀ, …, x y_aᵀ)`.
* `Wdual Φ = (⟨Φ, C_t⟩)_t` is `W*` for the Frobenius pairing `frob` on `(d+1) × m` matrices.

Results:
* (3) `mul_budget_alg`: `dim (Asp * ker W) + h + d·a·m ≤ (d+1)·dim ker W`, and in the numbers of
  S1, `mul_budget_num`: `dim 𝒜𝒦 + h ≤ b + n(m+e)` for `r = (n+p)m + e`.
* (4) `Dv_le_Gsp`, `Gsp_le_orth_ker`, `dual_budget`, `dual_budget_num`: `j ≥ m − de + h`.
* (5) `dual_inclusion`: for every relation `Z ∈ ker M`, every `i` and every `Φ` with
  `W* Φ ∈ G`: `⟨Φ, Z_i⟩ = 0`. That is `R^{⊕a} ⊆ row M` with `R = (W*)⁻¹ G`.
* `dual_rest_nonneg`: `a·j ≤ dim P = b + l`, i.e. `B_* ≥ 0` (S1, after (5)); with it
  `master_inequality`, S1 (6): `a d e ≥ a h − l`.

Deviation from S1 in (5): S1 divides by `q_v` and uses only the `v` with fully supported `q_v`
(and then that they span `X`). The proof below shows `q_v · c ∈ 𝒜𝒦` directly for every `v`,
without division; no infinite field and no support argument are needed here.
-/

namespace YangBounds
namespace PlusOne

open Module Matrix

universe u

section Orth

variable {K : Type u} [Field K] {r : ℕ}

/-- `S^⊥` for the standard dot product on `K^r`. -/
def orth (S : Submodule K (Fin r → K)) : Submodule K (Fin r → K) where
  carrier := {v | ∀ s ∈ S, v ⬝ᵥ s = 0}
  zero_mem' := fun s _ => zero_dotProduct s
  add_mem' := fun ha hb s hs => by rw [add_dotProduct, ha s hs, hb s hs, add_zero]
  smul_mem' := fun c v hv s hs => by rw [smul_dotProduct, hv s hs, smul_zero]

/-- `v ↦ (w ↦ v ⬝ w)`. -/
def dotDual : (Fin r → K) →ₗ[K] Module.Dual K (Fin r → K) where
  toFun v :=
    { toFun := fun w => v ⬝ᵥ w
      map_add' := fun w w' => dotProduct_add v w w'
      map_smul' := fun c w => by simp [dotProduct_smul] }
  map_add' v v' := by ext w; simp [add_dotProduct]
  map_smul' c v := by ext w; simp [smul_dotProduct]

theorem dotDual_bijective : Function.Bijective (dotDual (K := K) (r := r)) := by
  have hinj : Function.Injective (dotDual (K := K) (r := r)) := by
    refine (injective_iff_map_eq_zero _).2 fun v hv => ?_
    funext i
    have := LinearMap.congr_fun hv (Pi.single i 1)
    simpa [dotDual, dotProduct_single] using this
  refine ⟨hinj, ?_⟩
  have h := LinearMap.finrank_range_add_finrank_ker (dotDual (K := K) (r := r))
  rw [LinearMap.ker_eq_bot.2 hinj, finrank_bot, add_zero] at h
  rw [← LinearMap.range_eq_top]
  apply Submodule.eq_top_of_finrank_eq
  rw [h, Subspace.dual_finrank_eq]

/-- `dim S^⊥ + dim S = r`. -/
theorem finrank_orth (S : Submodule K (Fin r → K)) :
    finrank K (orth S) + finrank K S = r := by
  let e := LinearEquiv.ofBijective _ (dotDual_bijective (K := K) (r := r))
  have h1 : orth S = S.dualAnnihilator.comap (e : (Fin r → K) →ₗ[K] Module.Dual K (Fin r → K)) := by
    ext v
    simp only [orth, Submodule.mem_mk, AddSubmonoid.mem_mk, AddSubsemigroup.mem_mk,
      Set.mem_ofPred_eq, Submodule.mem_comap, Submodule.mem_dualAnnihilator]
    rfl
  have h2 : finrank K (orth S) = finrank K S.dualAnnihilator := by
    rw [h1, Submodule.comap_equiv_eq_map_symm, LinearEquiv.finrank_map_eq]
  have h3 := Subspace.finrank_add_finrank_dualAnnihilator_eq S
  rw [Module.finrank_fin_fun] at h3
  omega

theorem mul_dotProduct_comm (x δ c : Fin r → K) : (x * δ) ⬝ᵥ c = δ ⬝ᵥ (x * c) := by
  simp only [dotProduct, Pi.mul_apply]
  exact Finset.sum_congr rfl fun t _ => by ring

end Orth

section Objects

variable {K : Type u} [Field K] {d a m r : ℕ} (alg : BilinearAlgorithm K (d + 1) (a + 1) m r)

/-- `q_{e_k} = A_{e_k} / u` (S1 §3). -/
def qv (k : Fin (d + 1)) : Fin r → K := fun t => alg.alpha t (eA k 0) / alg.alpha t (eA 0 0)

/-- `𝒜 = span {q_x}` (S1 §3). -/
def Asp : Submodule K (Fin r → K) := Submodule.span K (Set.range (qv alg))

/-- `D^∨ = (𝒜𝒦)^⊥` (S1 (4); here `(u·𝒜𝒦)^⊥`). -/
def Dv : Submodule K (Fin r → K) := orth (Asp alg * LinearMap.ker (W alg))

/-- `G = 𝒜 D^∨` (S1 (4)). -/
def Gsp : Submodule K (Fin r → K) := Asp alg * Dv alg

/-- Frobenius pairing of `(d+1) × m` matrices (`(X ⊗ Y)* ≅ X ⊗ Y`). -/
def frob (Φ Y : Matrix (Fin (d + 1)) (Fin m) K) : K := ∑ k, ∑ l, Φ k l * Y k l

/-- `W* Φ = (⟨Φ, C_t⟩)_t` (S1: `Ŵ*`, here without the factor `u`). -/
def Wdual (Φ : Matrix (Fin (d + 1)) (Fin m) K) : Fin r → K := fun t => frob Φ (alg.coeff t)

/-- The `k`-th rows `(Z_1 k, …, Z_a k)` of `Z ∈ (X ⊗ Y)^a`. -/
def rowMap (k : Fin (d + 1)) :
    (Fin a → Matrix (Fin (d + 1)) (Fin m) K) →ₗ[K] (Fin a → Fin m → K) where
  toFun Z j := Z j k
  map_add' _ _ := rfl
  map_smul' _ _ := rfl

theorem rowMap_apply (k : Fin (d + 1)) (Z : Fin a → Matrix (Fin (d + 1)) (Fin m) K) (j : Fin a) :
    rowMap k Z j = Z j k := rfl

/-- The product map `M : X ⊗ U → K^r`, `x ⊗ η ↦ A_x B_η` (S1 §4.3, times `u`). -/
def Mmap : (Fin a → Matrix (Fin (d + 1)) (Fin m) K) →ₗ[K] (Fin r → K) :=
  ∑ k, (φ alg k) ∘ₗ rowMap k

/-- The lift `c(Y) = ∑_k A_{e_k} D_{Y_k}` with `D_y = B_{e₀ yᵀ}` (S1 §4.3). -/
def cvec (Y : Matrix (Fin (d + 1)) (Fin m) K) : Fin r → K :=
  ∑ k, avec alg (eA k 0) * bvec alg (top (Y k))

end Objects

section Results

variable {K : Type u} [Field K] {d a m r : ℕ} (alg : BilinearAlgorithm K (d + 1) (a + 1) m r)

theorem qv_zero (h1 : SN1 alg) : qv alg 0 = 1 := funext fun t => div_self (h1 t)

theorem qv_mul_φ0 (h1 : SN1 alg) (k : Fin (d + 1)) (η : Fin a → Fin m → K) :
    qv alg k * φ alg 0 η = φ alg k η := by
  funext t
  simp only [qv, φ_apply, avec, Pi.mul_apply]
  field_simp [h1 t]

theorem Fmap_eq (h1 : SN1 alg) : Fmap (qv alg) (φ alg 0) = Fq alg := by
  funext i
  apply LinearMap.ext
  intro η
  simp only [Fmap, Fq, LinearMap.comp_apply, LinearMap.mulLeft_apply, qv_mul_φ0 alg h1]
  rfl

theorem Hq_eq (h1 : SN1 alg) :
    Hq alg = YangN4Haupt.skewExt (YangN4Haupt.sumMap (Fmap (qv alg) (φ alg 0))) := by
  rw [Fmap_eq alg h1]
  rfl

/-- `𝒜B ⊆ 𝒦` (S1 §3, `P ⊂ 𝒦`). -/
theorem AJ_le_ker (h1 : SN1 alg) : Asp alg * J alg ≤ LinearMap.ker (W alg) := by
  rw [Asp, ← range_lam]
  rintro _ ⟨w, rfl⟩
  rw [lam_apply]
  refine Submodule.sum_mem _ fun k _ => ?_
  obtain ⟨η, hη⟩ := (w k).2
  rw [← hη, qv_mul_φ0 alg h1]
  exact φ_mem_ker alg k η

/-- **(3), multiplication budget** (S1 §4.2):
`dim 𝒜𝒦 + h + d·(a·m) ≤ (d+1)·dim 𝒦`, `h = rk H`. -/
theorem mul_budget_alg (h1 : SN1 alg) :
    finrank K (Asp alg * LinearMap.ker (W alg)) + finrank K (LinearMap.range (Hq alg)) +
      d * (a * m) ≤ (d + 1) * finrank K (LinearMap.ker (W alg)) := by
  have h := mul_budget (qv alg) (φ alg 0) (qv_zero alg h1) (AJ_le_ker alg h1)
  rw [← Hq_eq alg h1] at h
  have hJ : finrank K (LinearMap.range (φ alg 0)) = a * m := finrank_J alg h1
  rw [hJ] at h
  exact h

/-- `dim 𝒦 = p·m + e` for `r = (n + p)·m + e` (S1: `dim 𝒦 = b + m + e`). -/
theorem finrank_ker_W (e : ℕ) (hr : r = (d + 1 + (a + 1)) * m + e) :
    finrank K (LinearMap.ker (W alg)) = (a + 1) * m + e := by
  have h := G3 alg
  have e2 : r = (d + 1) * m + ((a + 1) * m + e) := by rw [hr]; ring
  omega

/-- **(3)** in the numbers of S1: `dim 𝒜𝒦 + h ≤ b + n(m + e)` with `b = a·m`, `n = d + 1`,
`r = (n + p)m + e`. -/
theorem mul_budget_num (h1 : SN1 alg) (e : ℕ) (hr : r = (d + 1 + (a + 1)) * m + e) :
    finrank K (Asp alg * LinearMap.ker (W alg)) + finrank K (LinearMap.range (Hq alg)) ≤
      a * m + (d + 1) * (m + e) := by
  have h := mul_budget_alg alg h1
  rw [finrank_ker_W alg e hr] at h
  have e1 : (d + 1) * ((a + 1) * m + e) = d * (a * m) + (a * m + (d + 1) * (m + e)) := by ring
  omega

/-- `D^∨ ⊆ G` (S1 (4), since `1 ∈ 𝒜`). -/
theorem Dv_le_Gsp (h1 : SN1 alg) : Dv alg ≤ Gsp alg := by
  intro δ hδ
  have := Submodule.mul_mem_mul (Submodule.subset_span ⟨0, rfl⟩ : qv alg 0 ∈ Asp alg) hδ
  rwa [qv_zero alg h1, one_mul] at this

/-- `G ⊆ 𝒦^⊥` (S1 §4.3). -/
theorem Gsp_le_orth_ker : Gsp alg ≤ orth (LinearMap.ker (W alg)) := by
  rw [Gsp, Submodule.mul_le]
  intro x hx δ hδ k hk
  rw [mul_dotProduct_comm]
  exact hδ _ (Submodule.mul_mem_mul hx hk)

/-- **(4), dual space** (S1 §4.3): `j + (d+1)·dim 𝒦 ≥ r + h + d·a·m`. -/
theorem dual_budget (h1 : SN1 alg) :
    r + finrank K (LinearMap.range (Hq alg)) + d * (a * m) ≤
      finrank K (Gsp alg) + (d + 1) * finrank K (LinearMap.ker (W alg)) := by
  have h3 := mul_budget_alg alg h1
  have ho := finrank_orth (Asp alg * LinearMap.ker (W alg))
  have hD := Submodule.finrank_mono (Dv_le_Gsp alg h1)
  rw [Dv] at hD
  omega

/-- **(4)** in the numbers of S1: `j ≥ m − d e + h`, i.e. `m + h ≤ j + d e`, for
`r = (n + p) m + e`. -/
theorem dual_budget_num (h1 : SN1 alg) (e : ℕ) (hr : r = (d + 1 + (a + 1)) * m + e) :
    m + finrank K (LinearMap.range (Hq alg)) ≤ finrank K (Gsp alg) + d * e := by
  have h := dual_budget alg h1
  rw [finrank_ker_W alg e hr] at h
  have e1 : (d + 1) * ((a + 1) * m + e) = d * (a * m) + (a * m + (d + 1) * m + e + d * e) := by
    ring
  have e2 : r = (d + 1) * m + (a * m + m) + e := by rw [hr]; ring
  omega

/-- `W(c(Y)) = Y` (the computation of `YangN4Haupt.G2`). -/
theorem W_cvec (Y : Matrix (Fin (d + 1)) (Fin m) K) : W alg (cvec alg Y) = Y := by
  rw [cvec, map_sum]
  simp only [W_mul]
  ext x l
  simp only [Matrix.sum_apply, YangN4Haupt.unitMatrix_mul_apply, top_apply_zero]
  rw [Finset.sum_ite_eq]
  simp

/-- `⟨Φ, W c⟩ = W*Φ ⬝ c`. -/
theorem frob_W (Φ : Matrix (Fin (d + 1)) (Fin m) K) (c : Fin r → K) :
    frob Φ (W alg c) = Wdual alg Φ ⬝ᵥ c := by
  simp only [frob, Wdual, W, LinearMap.coe_mk, AddHom.coe_mk, dotProduct, Matrix.sum_apply,
    Matrix.smul_apply, smul_eq_mul, Finset.mul_sum, Finset.sum_mul]
  calc ∑ k, ∑ l, ∑ t, Φ k l * (c t * alg.coeff t k l)
      = ∑ k, ∑ t, ∑ l, Φ k l * (c t * alg.coeff t k l) :=
        Finset.sum_congr rfl fun k _ => Finset.sum_comm
    _ = ∑ t, ∑ k, ∑ l, Φ k l * (c t * alg.coeff t k l) := Finset.sum_comm
    _ = _ := Finset.sum_congr rfl fun t _ => Finset.sum_congr rfl fun k _ =>
        Finset.sum_congr rfl fun l _ => by ring

/-- `κ = A_{v e_{i+1}ᵀ} B_η − A_v D_{η_i} ∈ 𝒦` (S1 §4.3, from the mixed Brent identities). -/
theorem kappa_mem_ker (v : Fin (d + 1)) (i : Fin a) (η : Fin a → Fin m → K) :
    avec alg (eA v i.succ) * bvec alg (emb η) - avec alg (eA v 0) * bvec alg (top (η i)) ∈
      LinearMap.ker (W alg) := by
  rw [LinearMap.mem_ker, map_sub, W_mul, W_mul, sub_eq_zero]
  ext x l
  rw [YangN4Haupt.unitMatrix_mul_apply, YangN4Haupt.unitMatrix_mul_apply, emb_apply_succ,
    top_apply_zero]

/-- The key identity of S1 §4.3: `q_v · c(Z_i) ∈ 𝒜𝒦` for every relation `Z ∈ ker M`. -/
theorem qv_mul_cvec_mem (Z : Fin a → Matrix (Fin (d + 1)) (Fin m) K)
    (hZ : Mmap alg Z = 0) (i : Fin a) (v : Fin (d + 1)) :
    qv alg v * cvec alg (Z i) ∈ Asp alg * LinearMap.ker (W alg) := by
  set κ : Fin (d + 1) → Fin r → K := fun k =>
    avec alg (eA v i.succ) * bvec alg (emb (rowMap k Z)) -
      avec alg (eA v 0) * bvec alg (top (rowMap k Z i)) with hκ
  have hmem : ∑ k, qv alg k * κ k ∈ Asp alg * LinearMap.ker (W alg) :=
    Submodule.sum_mem _ fun k _ =>
      Submodule.mul_mem_mul (Submodule.subset_span ⟨k, rfl⟩) (kappa_mem_ker alg v i _)
  have hid : ∑ k, qv alg k * κ k =
      (fun t => alg.alpha t (eA v i.succ) / alg.alpha t (eA 0 0)) * Mmap alg Z -
        qv alg v * cvec alg (Z i) := by
    funext t
    simp only [hκ, qv, Mmap, cvec, LinearMap.sum_apply, LinearMap.comp_apply, φ_apply,
      Finset.sum_apply, Pi.mul_apply, Pi.sub_apply, avec]
    rw [Finset.mul_sum, Finset.mul_sum, ← Finset.sum_sub_distrib]
    refine Finset.sum_congr rfl fun k _ => ?_
    simp only [rowMap_apply]
    ring
  rw [hZ, mul_zero, zero_sub] at hid
  have := Submodule.neg_mem _ hmem
  rwa [hid, neg_neg] at this

/-- **(5), multi-slice dual inclusion** `R^{⊕a} ⊆ row M` (S1 §4.3): for every `Z ∈ ker M`,
every slice `i` and every `Φ ∈ R = (W*)⁻¹ G`: `⟨Φ, Z_i⟩ = 0`. -/
theorem dual_inclusion (Z : Fin a → Matrix (Fin (d + 1)) (Fin m) K)
    (hZ : Mmap alg Z = 0) (i : Fin a) (Φ : Matrix (Fin (d + 1)) (Fin m) K)
    (hΦ : Wdual alg Φ ∈ Gsp alg) : frob Φ (Z i) = 0 := by
  rw [← W_cvec alg (Z i), frob_W]
  set c := cvec alg (Z i)
  -- every `x ∈ 𝒜` satisfies `x · c ∈ 𝒜𝒦`
  have hA : ∀ x ∈ Asp alg, x * c ∈ Asp alg * LinearMap.ker (W alg) := by
    intro x hx
    induction hx using Submodule.span_induction with
    | mem y hy =>
      obtain ⟨v, rfl⟩ := hy
      exact qv_mul_cvec_mem alg Z hZ i v
    | zero => simp
    | add y z _ _ hy hz => rw [add_mul]; exact add_mem hy hz
    | smul s y _ hy => rw [smul_mul_assoc]; exact Submodule.smul_mem _ s hy
  -- the vectors `g` with `g ⬝ c = 0` form a subspace containing `G`
  let S : Submodule K (Fin r → K) :=
    { carrier := {g | g ⬝ᵥ c = 0}
      zero_mem' := zero_dotProduct c
      add_mem' := fun {g g'} hg hg' => by
        simp only [Set.mem_ofPred_eq] at hg hg' ⊢
        rw [add_dotProduct, hg, hg', add_zero]
      smul_mem' := fun s g hg => by
        simp only [Set.mem_ofPred_eq] at hg ⊢
        rw [smul_dotProduct, hg, smul_zero] }
  have hGS : Gsp alg ≤ S := by
    rw [Gsp, Submodule.mul_le]
    intro x hx δ hδ
    show (x * δ) ⬝ᵥ c = 0
    rw [mul_dotProduct_comm]
    exact hδ _ (hA x hx)
  exact hGS hΦ

/-! ### The dual rest `B_* = b + l − a·j ≥ 0` (S1, after (5)) -/

theorem frob_add_left (Φ Φ' Y : Matrix (Fin (d + 1)) (Fin m) K) :
    frob (Φ + Φ') Y = frob Φ Y + frob Φ' Y := by
  simp only [frob, Matrix.add_apply, add_mul, Finset.sum_add_distrib]

theorem frob_smul_left (c : K) (Φ Y : Matrix (Fin (d + 1)) (Fin m) K) :
    frob (c • Φ) Y = c * frob Φ Y := by
  simp only [frob, Matrix.smul_apply, smul_eq_mul, Finset.mul_sum, mul_assoc]

theorem frob_add_right (Φ Y Y' : Matrix (Fin (d + 1)) (Fin m) K) :
    frob Φ (Y + Y') = frob Φ Y + frob Φ Y' := by
  simp only [frob, Matrix.add_apply, mul_add, Finset.sum_add_distrib]

theorem frob_smul_right (c : K) (Φ Y : Matrix (Fin (d + 1)) (Fin m) K) :
    frob Φ (c • Y) = c * frob Φ Y := by
  simp only [frob, Matrix.smul_apply, smul_eq_mul, Finset.mul_sum]
  exact Finset.sum_congr rfl fun _ _ => Finset.sum_congr rfl fun _ _ => by ring

theorem frob_unit (Φ : Matrix (Fin (d + 1)) (Fin m) K) (k : Fin (d + 1)) (l : Fin m) :
    frob Φ (unitMatrix k l) = Φ k l := by
  classical
  simp only [frob, unitMatrix, Matrix.of_apply, mul_ite, mul_one, mul_zero]
  rw [Finset.sum_eq_single k]
  · rw [Finset.sum_eq_single l]
    · simp
    · intro j _ hj; simp [hj]
    · simp
  · intro i _ hi
    exact Finset.sum_eq_zero fun j _ => by simp [hi]
  · simp

theorem frob_eq_zero_of_forall {Φ : Matrix (Fin (d + 1)) (Fin m) K}
    (h : ∀ Y, frob Φ Y = 0) : Φ = 0 := by
  ext k l
  rw [← frob_unit Φ k l, h]
  rfl

/-- `W*` as a linear map. -/
def WdualL : Matrix (Fin (d + 1)) (Fin m) K →ₗ[K] (Fin r → K) where
  toFun := Wdual alg
  map_add' Φ Φ' := funext fun _ => frob_add_left Φ Φ' _
  map_smul' c Φ := funext fun _ => frob_smul_left c Φ _

theorem WdualL_injective : Function.Injective (WdualL alg) := by
  refine (injective_iff_map_eq_zero _).2 fun Φ hΦ => frob_eq_zero_of_forall fun Y => ?_
  obtain ⟨c, rfl⟩ := G2 alg Y
  rw [frob_W]
  have : Wdual alg Φ = 0 := hΦ
  rw [this, zero_dotProduct]

/-- `range W* = 𝒦^⊥`. -/
theorem range_WdualL : LinearMap.range (WdualL alg) = orth (LinearMap.ker (W alg)) := by
  have hle : LinearMap.range (WdualL alg) ≤ orth (LinearMap.ker (W alg)) := by
    rintro _ ⟨Φ, rfl⟩ k hk
    show Wdual alg Φ ⬝ᵥ k = 0
    rw [← frob_W, LinearMap.mem_ker.1 hk]
    simp [frob]
  refine Submodule.eq_of_le_of_finrank_eq hle ?_
  rw [LinearMap.finrank_range_of_inj (WdualL_injective alg), Module.finrank_matrix]
  have h1 := finrank_orth (LinearMap.ker (W alg))
  have h2 := G3 alg
  simp only [Fintype.card_fin, Module.finrank_self, mul_one]
  omega

/-- `R = (W*)⁻¹ G` (S1 (5)). -/
def Rsp : Submodule K (Matrix (Fin (d + 1)) (Fin m) K) := (Gsp alg).comap (WdualL alg)

/-- `dim R = j`. -/
theorem finrank_Rsp : finrank K (Rsp alg) = finrank K (Gsp alg) := by
  have hmap : (Rsp alg).map (WdualL alg) = Gsp alg := by
    rw [Rsp, Submodule.map_comap_eq, range_WdualL]
    exact inf_eq_right.2 (Gsp_le_orth_ker alg)
  rw [← hmap]
  exact ((Submodule.equivMapOfInjective _ (WdualL_injective alg) (Rsp alg)).finrank_eq)

/-- `range M = 𝒜B = P` (S1 §3, `P = 𝒜B`, times `u`). -/
theorem range_Mmap (h1 : SN1 alg) : LinearMap.range (Mmap alg) = Asp alg * J alg := by
  apply le_antisymm
  · rintro _ ⟨Z, rfl⟩
    simp only [Mmap, LinearMap.sum_apply, LinearMap.comp_apply]
    refine Submodule.sum_mem _ fun k _ => ?_
    rw [← qv_mul_φ0 alg h1]
    exact Submodule.mul_mem_mul (Submodule.subset_span ⟨k, rfl⟩) ⟨_, rfl⟩
  · rw [Asp, ← range_lam]
    rintro _ ⟨w, rfl⟩
    choose η hη using fun k => (w k).2
    refine ⟨fun j => Matrix.of fun k => η k j, ?_⟩
    rw [lam_apply]
    simp only [Mmap, LinearMap.sum_apply, LinearMap.comp_apply]
    refine Finset.sum_congr rfl fun k _ => ?_
    rw [← hη k, qv_mul_φ0 alg h1]
    rfl

/-- **`B_* ≥ 0`**: `a·j ≤ dim P = b + l` (S1, definition of the dual rest after (5)). The
functionals `Z ↦ ∑_i ⟨Φ_i, Z_i⟩` with `Φ_i ∈ R` vanish on `ker M` by (5). -/
theorem dual_rest_nonneg (h1 : SN1 alg) :
    a * finrank K (Gsp alg) ≤ finrank K (Asp alg * J alg) := by
  classical
  let Θ : (Fin a → Rsp alg) →ₗ[K] Module.Dual K (Fin a → Matrix (Fin (d + 1)) (Fin m) K) :=
    { toFun := fun w =>
        { toFun := fun Z => ∑ i, frob ((w i : Matrix (Fin (d + 1)) (Fin m) K)) (Z i)
          map_add' := fun Z Z' => by
            simp only [Pi.add_apply, frob_add_right, Finset.sum_add_distrib]
          map_smul' := fun c Z => by
            simp only [Pi.smul_apply, frob_smul_right, Finset.mul_sum, RingHom.id_apply,
              smul_eq_mul] }
      map_add' := fun w w' => by
        refine LinearMap.ext fun Z => ?_
        simp only [LinearMap.coe_mk, AddHom.coe_mk, LinearMap.add_apply, Pi.add_apply,
          Submodule.coe_add, frob_add_left, Finset.sum_add_distrib]
      map_smul' := fun c w => by
        refine LinearMap.ext fun Z => ?_
        simp only [LinearMap.coe_mk, AddHom.coe_mk, LinearMap.smul_apply, Pi.smul_apply,
          Submodule.coe_smul, frob_smul_left, Finset.mul_sum, RingHom.id_apply, smul_eq_mul] }
  have hΘinj : Function.Injective Θ := by
    refine (injective_iff_map_eq_zero _).2 fun w hw => ?_
    funext i
    apply Subtype.ext
    refine frob_eq_zero_of_forall fun Y => ?_
    have := LinearMap.congr_fun hw (Pi.single i Y)
    simp only [Θ, LinearMap.coe_mk, AddHom.coe_mk, LinearMap.zero_apply] at this
    rw [Finset.sum_eq_single i] at this
    · simpa using this
    · intro j _ hj
      rw [Pi.single_eq_of_ne hj]
      simp [frob]
    · simp
  have hΘle : LinearMap.range Θ ≤ (LinearMap.ker (Mmap alg)).dualAnnihilator := by
    rintro _ ⟨w, rfl⟩
    rw [Submodule.mem_dualAnnihilator]
    intro Z hZ
    simp only [Θ, LinearMap.coe_mk, AddHom.coe_mk]
    exact Finset.sum_eq_zero fun i _ => dual_inclusion alg Z (LinearMap.mem_ker.1 hZ) i _ (w i).2
  have h1' := Submodule.finrank_mono hΘle
  rw [LinearMap.finrank_range_of_inj hΘinj, finrank_fun_sub, finrank_Rsp] at h1'
  have h2 := Subspace.finrank_add_finrank_dualAnnihilator_eq (LinearMap.ker (Mmap alg))
  have h3 := LinearMap.finrank_range_add_finrank_ker (Mmap alg)
  rw [range_Mmap alg h1] at h3
  omega

/-- **Master inequality (6)** (S1 §4.3, Stapleton's budget): `a d e ≥ a h − l`, written as
`a·h + a·m ≤ dim P + a·d·e` with `dim P = b + l`, `b = a·m`, for `r = (n + p) m + e`.
It combines (4) (`dual_budget_num`) with `B_* ≥ 0` (`dual_rest_nonneg`). -/
theorem master_inequality (h1 : SN1 alg) (e : ℕ) (hr : r = (d + 1 + (a + 1)) * m + e) :
    a * finrank K (LinearMap.range (Hq alg)) + a * m ≤
      finrank K (Asp alg * J alg) + a * (d * e) := by
  have h4 := Nat.mul_le_mul_left a (dual_budget_num alg h1 e hr)
  have h5 := dual_rest_nonneg alg h1
  rw [Nat.mul_add, Nat.mul_add] at h4
  omega

end Results

end PlusOne
end YangBounds
