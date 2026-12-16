module
-- Außerhalb der Stufen, ungeprüft, kein Status.

public import YangBounds.ThreeThreeClosure
public import YangBounds.ThreeThreeLemmaA

@[expose] public section

/-!
# ⟨3,3,m⟩ ≥ 6m + 2, stage 3: Lemma A attached to the generic point

Exploration package `erkundung/format-npm/lean/paket-stapleton/`, outside the project stages,
not checked, no status. Prose source: `erkundung/fable-333-plus-eins.md` §5.1 and §6.2. Task:
`erkundung/format-npm/auftrag-opus-lean-333-etappe3.md`, goal 1.

## Setting

`alg` is a decomposition over `K`, `genAlg alg` its generic normal form over
`F = GField K d a` (`PlusOneGeneric`): `genAlg alg = changeBasis (alg ⊗ F) Sg Tg`, so its
coefficient matrices are `Sg⁻¹ C_t`. Hence `W_Fᵀ` of `genAlg alg` is the scalar extension of
`W_Kᵀ` of `alg` along

  `eG Φ = Sgᵀ · Φ_F`   (`WdualL_eG`),

and the `eG Φ` span `F^{(d+1)×m}` (`span_range_eG`).

* `qmap` is `x ↦ ∑_k x_k q_k` with `q_k = qv (genAlg alg) k`; its range is `𝒜 = Asp`
  (`range_qmap`) and `qmap (e₀) = 1` under (SN1) (`qmap_single_zero`).
* `L = Dv (genAlg alg) = (𝒜𝒦)^⊥`, `H = range W_Fᵀ = 𝒦^⊥` (`range_WdualL`).
* The invariance `𝒜L = L` is `Gsp = Dv`; for `d = a = 2`, `r = 6m + 1` and `g ≥ 3` it is
  `balance_rigid`.

## Results

* `lemmaA_gen`: if `Gsp (genAlg alg) = Dv (genAlg alg)` and all `α_t ≠ 0`, there is a
  `K`-subspace `S₀` of `K^{(d+1)×m}` with `W_Fᵀ (S₀ ⊗ F) = L`, `dim_K S₀ = dim_F L`, and
  `S₀ ⊗ F ⊆ S`, i.e. `⟨Ψ, Z_i⟩ = 0` for every `Ψ ∈ span_F (eG S₀)`, every `Z ∈ ker M` and every
  slice `i` (from (N), `dual_inclusion`).
* `lemmaA_33`: the case `d = a = 2`, `r = 6m + 1`, `l + 3 ≤ 2h` at the generic point; in addition
  `dim S₀ + 2 = m + h` and `2m + l + 2h = 2 dim S₀ + l + 4`, i.e. `t₀ = 2m + l − 2 dim S₀ = 4 − g`.
* `lemmaA_33_of_alg`: the same for every decomposition of `⟨3,3,m⟩` of length `6m + e`, `e ≤ 1`,
  `m ≥ 6`, all `α_t ≠ 0`, via `gen_e_one_g_mem` (stage 1).
* `piQ`, `ker_piQ`: coordinates of `K^{3×m}/S₀`, a linear map with kernel `S₀` (the `π` of
  Lemma B, `bericht-333-teil-b.md`, point 1).
* `arith_g34` (Fable §6.2): the inequality (B) with `t₀ = 4 − g`, `dim S₀ = m − 2 + h`,
  `l ≤ m + 1`, `g ∈ {3, 4}` has no solution for `m ≥ 7`.
-/

namespace YangBounds
namespace ThreeThree

open Module Matrix PlusOne
open ThreeThreeA (extL extL_apply lemma_A_orth)

/-! ## `W_Fᵀ` of the generic normal form is the scalar extension of `W_Kᵀ` -/

section Ext

variable {K : Type u} [Field K] {d a m r : ℕ}

theorem frob_eq_trace {R : Type*} [Field R] (Φ Y : Matrix (Fin (d + 1)) (Fin m) R) :
    frob Φ Y = (Φᵀ * Y).trace := by
  simp only [frob, Matrix.trace, Matrix.diag, Matrix.mul_apply, Matrix.transpose_apply]
  exact Finset.sum_comm

/-- `e(Φ) = Sgᵀ Φ_F`: the embedding of `(X_K ⊗ Y_K)*` into `(X ⊗ Y)*` compatible with the
generic change of basis. -/
noncomputable def eG :
    Matrix (Fin (d + 1)) (Fin m) K →ₗ[K] Matrix (Fin (d + 1)) (Fin m) (GField K d a) where
  toFun Φ := (Sg K d a)ᵀ * Φ.map (algebraMap K (GField K d a))
  map_add' Φ Ψ := by rw [Matrix.map_add _ (map_add _), Matrix.mul_add]
  map_smul' c Φ := by
    ext i j
    simp only [Matrix.mul_apply, Matrix.map_apply, Matrix.smul_apply, smul_eq_mul,
      RingHom.id_apply, map_mul, Algebra.smul_def, Finset.mul_sum]
    exact Finset.sum_congr rfl fun k _ => by ring

theorem eG_apply (Φ : Matrix (Fin (d + 1)) (Fin m) K) :
    eG (a := a) Φ = (Sg K d a)ᵀ * Φ.map (algebraMap K (GField K d a)) := rfl

variable (alg : BilinearAlgorithm K (d + 1) (a + 1) m r)

/-- **`W_Fᵀ ∘ e = ext ∘ W_Kᵀ`.** -/
theorem WdualL_eG (Φ : Matrix (Fin (d + 1)) (Fin m) K) :
    WdualL (genAlg alg) (eG Φ) = extL K (GField K d a) (WdualL alg Φ) := by
  funext t
  show frob (eG Φ) ((genAlg alg).coeff t) = algebraMap K (GField K d a) (frob Φ (alg.coeff t))
  have hc : (genAlg alg).coeff t =
      (Sg K d a)⁻¹ * (alg.coeff t).map (algebraMap K (GField K d a)) := rfl
  rw [hc, eG_apply, frob_eq_trace, frob_eq_trace, Matrix.transpose_mul,
    Matrix.transpose_transpose, Matrix.mul_assoc, ← Matrix.mul_assoc (Sg K d a),
    Matrix.mul_nonsing_inv _ (isUnit_det_Sg K d a), Matrix.one_mul]
  simp only [Matrix.trace, Matrix.diag, Matrix.mul_apply, Matrix.transpose_apply,
    Matrix.map_apply, map_sum, map_mul]

/-- The `eG Φ` span `F^{(d+1)×m}`. -/
theorem span_range_eG :
    Submodule.span (GField K d a)
      (Set.range (eG (K := K) (d := d) (a := a) (m := m))) = ⊤ := by
  rw [eq_top_iff]
  intro Ψ _
  have hu : IsUnit ((Sg K d a)ᵀ).det := by
    rw [Matrix.det_transpose]; exact isUnit_det_Sg K d a
  have hΨ : Ψ = (Sg K d a)ᵀ * (((Sg K d a)ᵀ)⁻¹ * Ψ) := by
    rw [← Matrix.mul_assoc, Matrix.mul_nonsing_inv _ hu, Matrix.one_mul]
  rw [hΨ, Matrix.matrix_eq_sum_single (((Sg K d a)ᵀ)⁻¹ * Ψ)]
  simp only [Matrix.mul_sum]
  refine Submodule.sum_mem _ fun i _ => Submodule.sum_mem _ fun j _ => ?_
  set c := (((Sg K d a)ᵀ)⁻¹ * Ψ) i j
  have h : (Sg K d a)ᵀ * Matrix.single i j c = c • eG (Matrix.single i j (1 : K)) := by
    rw [eG_apply, Matrix.map_single, map_one, ← Matrix.mul_smul, Matrix.smul_single, smul_eq_mul,
      mul_one]
  rw [h]
  exact Submodule.smul_mem _ c (Submodule.subset_span ⟨_, rfl⟩)

end Ext

/-! ## `q`, `x₀`, `L`, `H` at the generic point -/

section Data

variable {K : Type u} [Field K] {d a m r : ℕ} (alg : BilinearAlgorithm K (d + 1) (a + 1) m r)

/-- `q : x ↦ ∑_k x_k q_k` on `X = F^{d+1}`. -/
noncomputable def qmap : (Fin (d + 1) → GField K d a) →ₗ[GField K d a] (Fin r → GField K d a) :=
  Fintype.linearCombination (GField K d a) (qv (genAlg alg))

theorem range_qmap : LinearMap.range (qmap alg) = Asp (genAlg alg) :=
  Fintype.range_linearCombination _ _

theorem qmap_single_zero (hα : ∀ t, alg.alpha t ≠ 0) : qmap alg (Pi.single 0 1) = 1 := by
  rw [qmap, Fintype.linearCombination_apply_single, one_smul]
  exact qv_zero _ (genSN1 alg hα)

theorem qmap_mem_Asp (x : Fin (d + 1) → GField K d a) : qmap alg x ∈ Asp (genAlg alg) := by
  rw [← range_qmap]; exact LinearMap.mem_range_self _ x

end Data

/-! ## Lemma A at the generic point -/

section LemmaA

variable {K : Type u} [Field K] {d a m r : ℕ} (alg : BilinearAlgorithm K (d + 1) (a + 1) m r)

/-- **Lemma A at the generic point** (Fable §5.1). Under `𝒜L = L` (`Gsp = Dv`) there is a
`K`-subspace `S₀` of `(X_K ⊗ Y_K)*` with `W_Fᵀ (S₀ ⊗ F) = L`, `dim_K S₀ = dim_F L` and
`S₀ ⊗ F ⊆ S` (every `Ψ ∈ S₀ ⊗ F` vanishes on every slice of `ker M`). -/
theorem lemmaA_gen (hα : ∀ t, alg.alpha t ≠ 0) (hG : Gsp (genAlg alg) = Dv (genAlg alg)) :
    ∃ S₀ : Submodule K (Matrix (Fin (d + 1)) (Fin m) K),
      (Submodule.span (GField K d a) (eG '' (S₀ : Set _))).map (WdualL (genAlg alg)) =
          Dv (genAlg alg) ∧
        finrank K S₀ = finrank (GField K d a) (Dv (genAlg alg)) ∧
        ∀ Ψ ∈ Submodule.span (GField K d a) (eG '' (S₀ : Set _)),
          ∀ Z : Fin a → Matrix (Fin (d + 1)) (Fin m) (GField K d a),
            Mmap (genAlg alg) Z = 0 → ∀ i, frob Ψ (Z i) = 0 := by
  have hK : ∀ f, f ∈ LinearMap.range (WdualL (genAlg alg)) ↔
      ∀ κ ∈ LinearMap.ker (W (genAlg alg)), f ⬝ᵥ κ = 0 := fun f => by
    rw [range_WdualL]; exact Iff.rfl
  have hLdef : ∀ f, f ∈ Dv (genAlg alg) ↔
      ∀ c ∈ LinearMap.range (qmap alg) * LinearMap.ker (W (genAlg alg)), f ⬝ᵥ c = 0 :=
    fun f => by rw [range_qmap]; exact Iff.rfl
  have hinv : ∀ x, ∀ f ∈ Dv (genAlg alg), qmap alg x * f ∈ Dv (genAlg alg) := by
    intro x f hf
    rw [← hG]
    exact Submodule.mul_mem_mul (qmap_mem_Asp alg x) hf
  obtain ⟨S₀, hmap, hdim⟩ := lemma_A_orth (qmap alg) (fun Φ => WdualL_eG alg Φ)
    span_range_eG (WdualL_injective alg) (qmap_single_zero alg hα)
    (LinearMap.ker (W (genAlg alg))) hK hLdef hinv
  refine ⟨S₀, hmap, hdim, fun Ψ hΨ Z hZ i => ?_⟩
  apply dual_inclusion (genAlg alg) Z hZ i Ψ
  have : WdualL (genAlg alg) Ψ ∈ Dv (genAlg alg) := by
    rw [← hmap]; exact Submodule.mem_map_of_mem hΨ
  rw [hG]
  exact this

/-- **Lemma A for `⟨3,3,m⟩`, `r = 6m + 1`, `g ≥ 3`** at the generic point (Fable §6.2, first
lines): `S₀` over `K` with `W_Fᵀ (S₀ ⊗ F) = L`, `S₀ ⊗ F ⊆ S`, `dim S₀ + 2 = m + h` and
`2m + l + 2h = 2 dim S₀ + l + 4` (i.e. `t₀ = 2m + l − 2 dim S₀ = 4 − g`). -/
theorem lemmaA_33 {m r : ℕ} (alg : BilinearAlgorithm K (2 + 1) (2 + 1) m r)
    (hα : ∀ t, alg.alpha t ≠ 0) (hr : r = (2 + 1 + (2 + 1)) * m + 1)
    (hg : finrank (GField K 2 2) (LinearMap.range (Lq (genAlg alg))) + 3 ≤
      2 * finrank (GField K 2 2) (LinearMap.range (Hq (genAlg alg)))) :
    ∃ S₀ : Submodule K (Matrix (Fin (2 + 1)) (Fin m) K),
      (Submodule.span (GField K 2 2) (eG '' (S₀ : Set _))).map (WdualL (genAlg alg)) =
          Dv (genAlg alg) ∧
        (∀ Ψ ∈ Submodule.span (GField K 2 2) (eG '' (S₀ : Set _)),
          ∀ Z : Fin 2 → Matrix (Fin (2 + 1)) (Fin m) (GField K 2 2),
            Mmap (genAlg alg) Z = 0 → ∀ i, frob Ψ (Z i) = 0) ∧
        finrank K S₀ + 2 = m + finrank (GField K 2 2) (LinearMap.range (Hq (genAlg alg))) ∧
        2 * m + finrank (GField K 2 2) (LinearMap.range (Lq (genAlg alg))) +
            2 * finrank (GField K 2 2) (LinearMap.range (Hq (genAlg alg))) =
          2 * finrank K S₀ + finrank (GField K 2 2) (LinearMap.range (Lq (genAlg alg))) + 4 := by
  obtain ⟨r1, r2, r3⟩ := balance_rigid (genAlg alg) (genSN1 alg hα) hr hg
  obtain ⟨S₀, hmap, hdim, hS⟩ := lemmaA_gen alg hα r2
  exact ⟨S₀, hmap, hS, by omega, by omega⟩

/-- **Lemma A for every decomposition of `⟨3,3,m⟩` of length `6m + e`, `e ≤ 1`, `m ≥ 6`**:
the generic point has `e = 1`, `g ∈ {3, 4}` (stage 1) and the `S₀` of `lemmaA_33`. -/
theorem lemmaA_33_of_alg {m r : ℕ} (alg : BilinearAlgorithm K (2 + 1) (2 + 1) m r)
    (hα : ∀ t, alg.alpha t ≠ 0) (e : ℕ) (he : e ≤ 1) (hr : r = (2 + 1 + (2 + 1)) * m + e)
    (hm : 6 ≤ m) :
    e = 1 ∧ finrank (GField K 2 2) (LinearMap.range (Lq (genAlg alg))) + 3 ≤
        2 * finrank (GField K 2 2) (LinearMap.range (Hq (genAlg alg))) ∧
      2 * finrank (GField K 2 2) (LinearMap.range (Hq (genAlg alg))) ≤
        finrank (GField K 2 2) (LinearMap.range (Lq (genAlg alg))) + 4 ∧
    ∃ S₀ : Submodule K (Matrix (Fin (2 + 1)) (Fin m) K),
      (Submodule.span (GField K 2 2) (eG '' (S₀ : Set _))).map (WdualL (genAlg alg)) =
          Dv (genAlg alg) ∧
        (∀ Ψ ∈ Submodule.span (GField K 2 2) (eG '' (S₀ : Set _)),
          ∀ Z : Fin 2 → Matrix (Fin (2 + 1)) (Fin m) (GField K 2 2),
            Mmap (genAlg alg) Z = 0 → ∀ i, frob Ψ (Z i) = 0) ∧
        finrank K S₀ + 2 = m + finrank (GField K 2 2) (LinearMap.range (Hq (genAlg alg))) ∧
        2 * m + finrank (GField K 2 2) (LinearMap.range (Lq (genAlg alg))) +
            2 * finrank (GField K 2 2) (LinearMap.range (Hq (genAlg alg))) =
          2 * finrank K S₀ + finrank (GField K 2 2) (LinearMap.range (Lq (genAlg alg))) + 4 := by
  obtain ⟨he1, hg3, hg4⟩ := gen_e_one_g_mem alg hα e he hr hm
  subst he1
  exact ⟨rfl, hg3, hg4, lemmaA_33 alg hα hr hg3⟩

end LemmaA

/-! ## `π` with kernel `S₀` (for Lemma B) -/

section Quot

variable {K : Type u} [Field K] {V : Type*} [AddCommGroup V] [Module K V] [FiniteDimensional K V]

/-- Coordinates of `V ⧸ S₀` in a basis: a linear map `V → K^N` with kernel `S₀`. -/
noncomputable def piQ (S₀ : Submodule K V) : V →ₗ[K] (Fin (finrank K (V ⧸ S₀)) → K) :=
  (Module.finBasis K (V ⧸ S₀)).equivFun.toLinearMap ∘ₗ S₀.mkQ

theorem ker_piQ (S₀ : Submodule K V) : LinearMap.ker (piQ S₀) = S₀ := by
  rw [piQ, LinearMap.ker_comp, LinearEquiv.ker, Submodule.comap_bot, Submodule.ker_mkQ]

theorem finrank_ker_piQ (S₀ : Submodule K V) :
    finrank K (LinearMap.ker (piQ S₀)) = finrank K S₀ := by
  rw [ker_piQ]

end Quot

/-! ## The arithmetic of Fable §6.2 -/

/-- **Fable §6.2, arithmetic.** With `h, l` the ranks at the generic point, `s₀ = dim S₀`,
`t₀ = 2m + l − 2 s₀`: the relations `l ≤ m + 1`, `l + 3 ≤ 2h ≤ l + 4`, `s₀ + 2 = m + h`,
`2m + l + 2h = 2 s₀ + l + 4` and Lemma B's (B) `3m ≤ s₀ + 8 t₀ + ⌊m/3⌋` have no solution for
`m ≥ 7`. -/
theorem arith_g34 (m h l s₀ t₀ : ℕ) (hm : 7 ≤ m) (hl : l ≤ m + 1) (hg3 : l + 3 ≤ 2 * h)
    (hg4 : 2 * h ≤ l + 4) (hd : s₀ + 2 = m + h) (_ht : 2 * m + l + 2 * h = 2 * s₀ + l + 4)
    (ht₀ : t₀ + 2 * s₀ = 2 * m + l) (hB : 3 * m ≤ s₀ + 8 * t₀ + m / 3) : False := by
  omega

end ThreeThree
end YangBounds
