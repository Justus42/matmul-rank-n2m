module
-- Außerhalb der Stufen, ungeprüft, kein Status.

public import YangBounds.YangN4Haupt

@[expose] public section

/-!
# Stapleton plus one: the frame with `p = a + 1` inner rows

Package `paket-plus-eins` (`erkundung/stufe17-vorbereitung/lean/paket-plus-eins/`), outside the
project stages, not checked, no status.

Role in this package: the frame with `p = a + 1` inner rows and the common kernel `commonKer`,
shared by the Stapleton files. Needed for the end theorems `stapleton_plus_one_all`,
`plus_one_bundle`, `three_three_plus_one_ge_five` (`PlusOneFamilySolution.lean`).

Origin: `erkundung/format-npm/lean/paket-stapleton/PlusOneFrame.lean`. Declarations that no end
theorem needs were removed in the clean-up round; sources, plans, tasks and stage names below refer
to that origin.

Prose source: `erkundung/format-npm/chatgpt-stapleton-plus-eins.md` (S1), §3. Plan:
`erkundung/format-npm/opus-buendelung-stapleton-yang.md` (stage E1).

This file carries the objects of `lean/YangBounds/YangN4Haupt.lean` (sections `Objects`,
`Basics`, `Lemma8`, `Lemma15`) from `⟨d+1, 2, m⟩` over to `⟨d+1, a+1, m⟩`. Every definition and
proof below is a copy of the one named in its docstring, with `Fin 2` replaced by `Fin (a+1)`,
`Y = K^m` replaced by `U = Y^a` (rows `1, …, a` of the right factor) and `m` replaced by
`a·m` where dimensions of `U` occur. The abstract helpers (`skewSpace`, `skewExt`, `sumMap`,
`rkComb`, `coordZero`, `exists_coords`) and `YangN3Teil3.flag`, `YangN3Teil3.cancel_left`,
`YangN3Teil3.finrank_map_add_finrank_inf_ker` are used unchanged from the main tree.

Translation to S1 §3 (normal form with `P₀ = e₀`, `v_i = e_i`): `A_x = avec (x e₀ᵀ)`,
`B_η = bvec (emb η)`, `u = A_{e₀}`; S1 divides by `u` (`q_x = A_x / u`), here everything is
multiplied by `u` instead, as in Yang's file: `J = u·B = range (φ 0)`, `ker W = u·𝒦`,
`φ i η = A_{e_i} B_η`. All dimensions agree (multiplication by `u` is invertible under SN1).

* `SN1`: `u` has no zero entry; `SN2`: for `v ≠ 0` the vectors `A_{e_0} B_v, …, A_{e_d} B_v`
  are linearly independent (S1 (SN) for the constant points `e_i`, for every right matrix `v`).
* `G1`–`G5`, `finrank_J` (`dim J = a·m`).
* `commonKer`: the common kernel `D_R` of `F_1, …, F_d` on `U` (moved here in the clean-up round
  from `PlusOneBasis.lean` and `PlusOneBarrier.lean` of the origin, where it was defined twice).
* `lemma8`: `dim ∑_i f_i(S) ≥ dim S + d` for every subspace `S ≠ 0` of `K^{(a+1)×m}`.
* `lemma14`: `ρ ≥ d` if `d ≤ a·m` (S1 (1), first half).

Not in this file: the basis invariance of `l, h, D_R, ρ` (`PlusOneBasis.lean`). The package
works at the generic point of `PlusOneGeneric.lean` and does not use a normalisation in the
style of Yang's Lemma 6.
-/

namespace YangBounds
namespace PlusOne

open Module

universe u

section Objects

variable {K : Type u} [Field K] {d a m r : ℕ}

/-- `e_{i,j}` as an `(d+1) × (a+1)` matrix (copy of `YangN4Haupt.eA`). -/
abbrev eA (i : Fin (d + 1)) (j : Fin (a + 1)) : Matrix (Fin (d + 1)) (Fin (a + 1)) K :=
  unitMatrix i j

/-- `(α_0(A), …, α_{r-1}(A))` (copy of `YangN4Haupt.avec`). -/
def avec (alg : BilinearAlgorithm K (d + 1) (a + 1) m r)
    (A : Matrix (Fin (d + 1)) (Fin (a + 1)) K) : Fin r → K :=
  fun k => alg.alpha k A

/-- `ℬ(B) = (β_0(B), …, β_{r-1}(B))` (copy of `YangN4Haupt.bvec`). -/
def bvec (alg : BilinearAlgorithm K (d + 1) (a + 1) m r) :
    Matrix (Fin (a + 1)) (Fin m) K →ₗ[K] (Fin r → K) :=
  LinearMap.pi alg.beta

/-- `x ↦ D(A) ℬ(x)` (copy of `YangN4Haupt.prodMap`). -/
def prodMap (alg : BilinearAlgorithm K (d + 1) (a + 1) m r)
    (A : Matrix (Fin (d + 1)) (Fin (a + 1)) K) :
    Matrix (Fin (a + 1)) (Fin m) K →ₗ[K] (Fin r → K) where
  toFun x k := alg.alpha k A * alg.beta k x
  map_add' x y := by ext k; simp [mul_add]
  map_smul' c x := by
    ext k
    simp only [map_smul, smul_eq_mul, Pi.smul_apply, RingHom.id_apply]
    ring

/-- `f_i(x) = A_{e_i} ℬ(x)` (copy of `YangN4Haupt.fv`). -/
def fv (alg : BilinearAlgorithm K (d + 1) (a + 1) m r) (i : Fin (d + 1)) :
    Matrix (Fin (a + 1)) (Fin m) K →ₗ[K] (Fin r → K) :=
  prodMap alg (eA i 0)

/-- `W(t) = ∑_k t_k C_k` (copy of `YangN4Haupt.W`). -/
def W (alg : BilinearAlgorithm K (d + 1) (a + 1) m r) :
    (Fin r → K) →ₗ[K] Matrix (Fin (d + 1)) (Fin m) K where
  toFun t := ∑ k, t k • alg.coeff k
  map_add' s t := by simp [add_smul, Finset.sum_add_distrib]
  map_smul' c t := by simp [Finset.smul_sum, smul_smul]

/-- (SN1): `u = A_{e_0}` has no zero entry (copy of `YangN4Haupt.SN1`). -/
def SN1 (alg : BilinearAlgorithm K (d + 1) (a + 1) m r) : Prop :=
  ∀ k, alg.alpha k (eA 0 0) ≠ 0

/-- (SN2): for `v ≠ 0` the vectors `f_0(v), …, f_d(v)` are linearly independent (copy of
`YangN4Haupt.SN2`). -/
def SN2 (alg : BilinearAlgorithm K (d + 1) (a + 1) m r) : Prop :=
  ∀ v : Matrix (Fin (a + 1)) (Fin m) K, v ≠ 0 → LinearIndependent K (fun i => fv alg i v)

/-- `y ↦ e₀ yᵀ`: row `0` equal to `y`, the other rows zero (copy of `YangN4Haupt.top`). -/
def top : (Fin m → K) →ₗ[K] Matrix (Fin (a + 1)) (Fin m) K where
  toFun y := Matrix.of (Fin.cons y 0)
  map_add' y z := by ext i j; refine Fin.cases ?_ (fun i => ?_) i <;> simp
  map_smul' c y := by ext i j; refine Fin.cases ?_ (fun i => ?_) i <;> simp

/-- `η = (y_1, …, y_a) ↦ ∑ e_i y_iᵀ`: row `0` zero, row `i+1` equal to `η i`
(replaces `YangN3Teil3.emb`). -/
def emb : (Fin a → Fin m → K) →ₗ[K] Matrix (Fin (a + 1)) (Fin m) K where
  toFun η := Matrix.of (Fin.cons 0 η)
  map_add' y z := by ext i j; refine Fin.cases ?_ (fun i => ?_) i <;> simp
  map_smul' c y := by ext i j; refine Fin.cases ?_ (fun i => ?_) i <;> simp

variable (alg : BilinearAlgorithm K (d + 1) (a + 1) m r)

/-- `f_i` on `U = Y^a`: `φ i η = A_{e_i} B_η` (copy of `YangN4Haupt.φ`). -/
def φ (i : Fin (d + 1)) : (Fin a → Fin m → K) →ₗ[K] (Fin r → K) := (fv alg i) ∘ₗ emb

/-- `J = f_0(U) = u·B` (copy of `YangN4Haupt.J`). -/
def J : Submodule K (Fin r → K) := LinearMap.range (φ alg 0)

/-- The quotient map onto `(Fin r → K) ⧸ J`. -/
def π : (Fin r → K) →ₗ[K] (Fin r → K) ⧸ J alg := (J alg).mkQ

/-- `F_i : U → (Fin r → K)/J`, `i = 1, …, d` (here `i.succ`); S1's `F_{x_i}` for the basis
`x_i = e_i` (copy of `YangN4Haupt.Fq`). -/
def Fq (i : Fin d) : (Fin a → Fin m → K) →ₗ[K] (Fin r → K) ⧸ J alg := (π alg) ∘ₗ φ alg i.succ

/-- `D_R = ⋂_i ker F_i` (S1 §3), the common kernel of `F_1, …, F_d` on `U`. -/
def commonKer : Submodule K (Fin a → Fin m → K) := ⨅ i, LinearMap.ker (Fq alg i)

/-- `L = ∑ F_i` on `U^d`. -/
def Lq : (Fin d → Fin a → Fin m → K) →ₗ[K] (Fin r → K) ⧸ J alg := YangN4Haupt.sumMap (Fq alg)

/-- `H`, the alternating augmentation of S1 §3 (copy of `YangN4Haupt.Hq`). -/
def Hq : YangN4Haupt.skewSpace K (Fin a → Fin m → K) d →ₗ[K] (Fin d → (Fin r → K) ⧸ J alg) :=
  YangN4Haupt.skewExt (Lq alg)

end Objects

section Basics

variable {K : Type u} [Field K] {d a m r : ℕ} (alg : BilinearAlgorithm K (d + 1) (a + 1) m r)

theorem fv_apply (i : Fin (d + 1)) (x : Matrix (Fin (a + 1)) (Fin m) K) :
    fv alg i x = avec alg (eA i 0) * bvec alg x := rfl

theorem φ_apply (i : Fin (d + 1)) (y : Fin a → Fin m → K) :
    φ alg i y = avec alg (eA i 0) * bvec alg (emb y) := rfl

theorem emb_apply_zero (y : Fin a → Fin m → K) (l : Fin m) :
    (emb y : Matrix (Fin (a + 1)) (Fin m) K) 0 l = 0 := rfl

theorem emb_apply_succ (y : Fin a → Fin m → K) (i : Fin a) (l : Fin m) :
    (emb y : Matrix (Fin (a + 1)) (Fin m) K) i.succ l = y i l := rfl

theorem top_apply_zero (y : Fin m → K) (l : Fin m) :
    (top y : Matrix (Fin (a + 1)) (Fin m) K) 0 l = y l := rfl

theorem emb_injective :
    Function.Injective (emb : (Fin a → Fin m → K) →ₗ[K] Matrix (Fin (a + 1)) (Fin m) K) := by
  intro y z h
  funext i j
  exact congrFun (congrFun h i.succ) j

/-- (Z′): `W(D(A) ℬ(x)) = A x` (copy of `YangN4Haupt.W_mul`). -/
theorem W_mul (A : Matrix (Fin (d + 1)) (Fin (a + 1)) K) (x : Matrix (Fin (a + 1)) (Fin m) K) :
    W alg (avec alg A * bvec alg x) = A * x := by
  rw [alg.correct A x]
  simp [W, avec, bvec]

/-- **G1.** `ℬ` is injective (copy of `YangN4Haupt.G1`). -/
theorem G1 : Function.Injective (bvec alg) := by
  refine (injective_iff_map_eq_zero (bvec alg)).2 fun x hx => ?_
  have h : ∀ A : Matrix (Fin (d + 1)) (Fin (a + 1)) K, A * x = 0 := fun A => by
    rw [← W_mul alg A x, hx, mul_zero, map_zero]
  ext i j
  have h0 := congrFun (congrFun (h (eA 0 i)) 0) j
  rw [YangN4Haupt.unitMatrix_mul_apply] at h0
  simpa using h0

/-- **G2.** `W` is surjective (copy of `YangN4Haupt.G2`). -/
theorem G2 : Function.Surjective (W alg) := by
  intro M
  refine ⟨∑ i : Fin (d + 1), avec alg (eA i 0) * bvec alg (top (M i)), ?_⟩
  rw [map_sum]
  simp only [W_mul]
  ext x l
  simp only [Matrix.sum_apply, YangN4Haupt.unitMatrix_mul_apply, top_apply_zero]
  rw [Finset.sum_ite_eq]
  simp

/-- **G3.** `dim ker W + (d+1)·m = r` (copy of `YangN4Haupt.G3`). -/
theorem G3 : finrank K (LinearMap.ker (W alg)) + (d + 1) * m = r := by
  have h := LinearMap.finrank_range_add_finrank_ker (W alg)
  rw [LinearMap.range_eq_top.2 (G2 alg), finrank_top, Module.finrank_matrix,
    Module.finrank_fin_fun] at h
  simp only [Fintype.card_fin, Module.finrank_self, mul_one] at h
  omega

/-- **G5.** Under (SN1), `f_0` is injective (copy of `YangN4Haupt.G5`). -/
theorem G5 (h1 : SN1 alg) : Function.Injective (fv alg 0) := by
  refine (injective_iff_map_eq_zero (fv alg 0)).2 fun x hx => ?_
  rw [fv_apply] at hx
  have : bvec alg x = bvec alg 0 := by
    rw [map_zero]
    exact YangN3Teil3.cancel_left (c := avec alg (eA 0 0)) h1 (by rw [hx, mul_zero])
  exact G1 alg this

theorem φ0_injective (h1 : SN1 alg) : Function.Injective (φ alg 0) :=
  (G5 alg h1).comp emb_injective

/-- `e_{i,0} · emb η = 0`: the inner row `e₀` kills `U` (S1: `P₀ v_i = 0`). -/
theorem eA_mul_emb (i : Fin (d + 1)) (y : Fin a → Fin m → K) :
    (eA i 0 : Matrix (Fin (d + 1)) (Fin (a + 1)) K) * emb y = 0 := by
  ext x l
  rw [YangN4Haupt.unitMatrix_mul_apply]
  split_ifs <;> rfl

/-- **Lemma 4.1(i).** `f_i(U) ⊆ ker W` (copy of `YangN4Haupt.φ_mem_ker`). -/
theorem φ_mem_ker (i : Fin (d + 1)) (y : Fin a → Fin m → K) :
    φ alg i y ∈ LinearMap.ker (W alg) := by
  rw [LinearMap.mem_ker, φ_apply, W_mul, eA_mul_emb]

/-- `dim J = dim B = a·m` (S1: `dim B = b`). -/
theorem finrank_J (h1 : SN1 alg) : finrank K (J alg) = a * m := by
  rw [J, LinearMap.finrank_range_of_inj (φ0_injective alg h1), Module.finrank_pi_fintype]
  simp

theorem π_eq_zero_iff (x : Fin r → K) : π alg x = 0 ↔ x ∈ J alg :=
  Submodule.Quotient.mk_eq_zero _

theorem π_φ0 (y : Fin a → Fin m → K) : π alg (φ alg 0 y) = 0 :=
  (π_eq_zero_iff alg _).2 ⟨y, rfl⟩

end Basics

section Lemma8

variable {K : Type u} [Field K] {d a m r : ℕ} (alg : BilinearAlgorithm K (d + 1) (a + 1) m r)

/-- **Lemma 8** with `a + 1` inner rows (copy of `YangN4Haupt.lemma8`; the proof is unchanged
apart from the type of `S`). Under (SN1), (SN2): for every subspace `S ≠ 0` of
`K^{(a+1)×m}`, `dim(f_0(S) + … + f_d(S)) ≥ dim S + d`. -/
theorem lemma8 (h1 : SN1 alg) (h2 : SN2 alg)
    (S : Submodule K (Matrix (Fin (a + 1)) (Fin m) K)) (hS : S ≠ ⊥) :
    finrank K S + d ≤ finrank K (⨆ i, S.map (fv alg i) : Submodule K (Fin r → K)) := by
  classical
  set X := S.map (fv alg 0) with hXdef
  have hinj := G5 alg h1
  obtain ⟨v₀, hv₀S, hv₀⟩ := (Submodule.ne_bot_iff S).1 hS
  have hex : ∃ j, ∃ w ∈ X, w ≠ 0 ∧ w ∈ YangN3Teil3.flag (K := K) (r := r) j :=
    ⟨r, fv alg 0 v₀, Submodule.mem_map_of_mem hv₀S,
      fun h => hv₀ (hinj (by rw [h, map_zero])), fun k hk => absurd k.isLt (by omega)⟩
  set j₀ := Nat.find hex with hj₀
  obtain ⟨w, hwX, hw0, hwE⟩ := Nat.find_spec hex
  replace hwE : w ∈ YangN3Teil3.flag (K := K) (r := r) j₀ := hwE
  have hmin : ∀ j < j₀, ¬ ∃ w ∈ X, w ≠ 0 ∧ w ∈ YangN3Teil3.flag (K := K) (r := r) j :=
    fun j hj => Nat.find_min hex hj
  have hj₀r : j₀ ≤ r := Nat.find_min' hex
    ⟨fv alg 0 v₀, Submodule.mem_map_of_mem hv₀S,
      fun h => hv₀ (hinj (by rw [h, map_zero])), fun k hk => absurd k.isLt (by omega)⟩
  have hj₀pos : 0 < j₀ := by
    rcases Nat.eq_zero_or_pos j₀ with h | h
    · exfalso; apply hw0; funext k; exact hwE k (by rw [h]; exact Nat.zero_le _)
    · exact h
  set k₀ : Fin r := ⟨j₀ - 1, by omega⟩ with hk₀
  have hXE : X ⊓ YangN3Teil3.flag j₀ ≤ K ∙ w := by
    rintro w' ⟨hw'X, hw'E⟩
    rw [Submodule.mem_span_singleton]
    have hwk₀ : w k₀ ≠ 0 := by
      intro hz
      apply hmin (j₀ - 1) (by omega)
      refine ⟨w, hwX, hw0, fun k hk => ?_⟩
      rcases Nat.lt_or_ge k.val j₀ with h | h
      · have : k = k₀ := Fin.ext (by simp [hk₀]; omega)
        rw [this, hz]
      · exact hwE k h
    refine ⟨w' k₀ / w k₀, ?_⟩
    rcases eq_or_ne ((w' k₀ / w k₀) • w) w' with heq | hne
    · exact heq
    exfalso
    apply hmin (j₀ - 1) (by omega)
    refine ⟨w' - (w' k₀ / w k₀) • w, X.sub_mem hw'X (X.smul_mem _ hwX),
      sub_ne_zero.2 (Ne.symm hne), fun k hk => ?_⟩
    rcases Nat.lt_or_ge k.val j₀ with h | h
    · have : k = k₀ := Fin.ext (by simp [hk₀]; omega)
      subst this
      simp only [Pi.sub_apply, Pi.smul_apply, smul_eq_mul]
      field_simp
      simp
    · simp [hw'E k h, hwE k h]
  obtain ⟨v, hvS, rfl⟩ := Submodule.mem_map.1 hwX
  have hv : v ≠ 0 := fun h => hw0 (by rw [h, map_zero])
  set T := Submodule.span K (Set.range fun i => fv alg i v) with hT
  have hTdim : finrank K T = d + 1 := by
    rw [hT, finrank_span_eq_card (h2 v hv)]; simp
  have hTE : T ≤ YangN3Teil3.flag j₀ := by
    rw [hT, Submodule.span_le, Set.range_subset_iff]
    intro i k hk
    have hk0 : fv alg 0 v k = 0 := hwE k hk
    rw [fv_apply] at hk0
    have hb : bvec alg v k = 0 := by
      simp only [Pi.mul_apply] at hk0
      exact (mul_eq_zero.1 hk0).resolve_left (h1 k)
    show fv alg i v k = 0
    simp [fv_apply, hb]
  have hXT : finrank K (X ⊓ T : Submodule K _) ≤ 1 := by
    calc finrank K (X ⊓ T : Submodule K _) ≤ finrank K (K ∙ fv alg 0 v) :=
          Submodule.finrank_mono (le_trans (inf_le_inf_left X hTE) hXE)
      _ = 1 := finrank_span_singleton hw0
  have hXdim : finrank K X = finrank K S :=
    ((Submodule.equivMapOfInjective _ hinj S).finrank_eq).symm
  have hsup := Submodule.finrank_sup_add_finrank_inf_eq X T
  have hle : X ⊔ T ≤ ⨆ i, S.map (fv alg i) := by
    refine sup_le (le_iSup (fun i => S.map (fv alg i)) 0) ?_
    rw [hT, Submodule.span_le, Set.range_subset_iff]
    intro i
    exact (le_iSup (fun i => S.map (fv alg i)) i) (Submodule.mem_map_of_mem hvS)
  have := Submodule.finrank_mono hle
  omega

end Lemma8

section Lemma14

variable {K : Type u} [Field K] {d a m r : ℕ} (alg : BilinearAlgorithm K (d + 1) (a + 1) m r)

open YangN4Haupt (rkComb coordZero exists_coords) in
/-- **Lemma 14** with `a + 1` inner rows (copy of `YangN4Haupt.lemma14`, `m` replaced by
`a·m = dim U`). Under (SN1), (SN2) and `d ≤ a·m`: `ρ ≥ d`, where `ρ` is the largest rank of a
combination `∑ γ_i F_i` (S1 (1): `ρ ≥ d`). -/
theorem lemma14 (h1 : SN1 alg) (h2 : SN2 alg) (hm : d ≤ a * m) {ρ : ℕ}
    (hρ : IsGreatest (Set.range (rkComb (Fq alg))) ρ) : d ≤ ρ := by
  classical
  obtain ⟨I, hIc, hI⟩ := exists_coords (J alg) d (by rw [finrank_J alg h1]; exact hm)
  rw [finrank_J alg h1] at hI
  -- choice of `γ ≠ 0` with `∑ γ_i α_t(e_{i,0}) = 0` for `t ∈ I`
  let Γ : (Fin (d + 1) → K) →ₗ[K] (I → K) :=
    { toFun := fun γ t => ∑ i, γ i * alg.alpha t (eA i 0)
      map_add' := fun γ γ' => by ext t; simp [add_mul, Finset.sum_add_distrib]
      map_smul' := fun c γ => by ext t; simp [Finset.mul_sum, mul_assoc] }
  have hΓ := LinearMap.finrank_range_add_finrank_ker Γ
  have hΓr : finrank K (LinearMap.range Γ) ≤ d := by
    refine (Submodule.finrank_le _).trans ?_
    rw [Module.finrank_fintype_fun_eq_card, Fintype.card_coe, hIc]
  rw [Module.finrank_fin_fun] at hΓ
  have hker : LinearMap.ker Γ ≠ ⊥ := by
    intro h; rw [h, finrank_bot] at hΓ; omega
  obtain ⟨γ, hγ, hγ0⟩ := (Submodule.ne_bot_iff _).1 hker
  have hγI : ∀ t ∈ I, ∑ i, γ i * alg.alpha t (eA i 0) = 0 := fun t ht =>
    congrFun (LinearMap.mem_ker.1 hγ) ⟨t, ht⟩
  -- `f' = ∑ γ_i f_i`
  let f' : Matrix (Fin (a + 1)) (Fin m) K →ₗ[K] (Fin r → K) := ∑ i, γ i • fv alg i
  have hf'apply : ∀ x t, f' x t = (∑ i, γ i * alg.alpha t (eA i 0)) * alg.beta t x := by
    intro x t
    simp only [f', LinearMap.sum_apply, Finset.sum_apply, LinearMap.smul_apply, Pi.smul_apply,
      fv_apply, avec, bvec, Pi.mul_apply, LinearMap.pi_apply, smul_eq_mul, Finset.sum_mul]
    exact Finset.sum_congr rfl fun i _ => by ring
  have hf'inj : Function.Injective (f' ∘ₗ emb) := by
    refine (injective_iff_map_eq_zero _).2 fun y hy => ?_
    rcases eq_or_ne y 0 with hy0 | hy0
    · exact hy0
    exfalso
    have hx0 : emb y ≠ 0 := fun h => hy0 (emb_injective (by rw [h, map_zero]))
    apply hγ0
    have hsum : ∑ i, γ i • fv alg i (emb y) = 0 := by
      simpa [f', FunLike.coe_sum] using hy
    exact funext fun i => Fintype.linearIndependent_iff.1 (h2 _ hx0) γ hsum i
  set X := LinearMap.range (f' ∘ₗ emb)
  have hXdim : finrank K X = a * m := by
    rw [LinearMap.finrank_range_of_inj hf'inj, Module.finrank_pi_fintype]
    simp
  have hXJ : X ⊓ J alg ≤ J alg ⊓ coordZero I := by
    rintro _ ⟨⟨y, rfl⟩, hJ⟩
    refine ⟨hJ, fun t ht => ?_⟩
    simp only [LinearMap.comp_apply]
    rw [hf'apply, hγI t ht, zero_mul]
  have hrn := YangN3Teil3.finrank_map_add_finrank_inf_ker (π alg) X
  rw [show LinearMap.ker (π alg) = J alg from Submodule.ker_mkQ _] at hrn
  have h3 := Submodule.finrank_mono hXJ
  -- `[f'(U)] = range (∑_j γ_{j+1} F_j)`
  have hmap : X.map (π alg) ≤ LinearMap.range (∑ j, γ j.succ • Fq alg j) := by
    rintro _ ⟨_, ⟨y, rfl⟩, rfl⟩
    refine ⟨y, ?_⟩
    simp only [f', LinearMap.comp_apply, LinearMap.sum_apply,
      LinearMap.smul_apply, map_sum, map_smul]
    rw [Fin.sum_univ_succ]
    simp only [show ∀ y, π alg (fv alg 0 (emb y)) = 0 from fun y => π_φ0 alg y, smul_zero,
      zero_add]
    rfl
  have h4 := Submodule.finrank_mono hmap
  have h5 : finrank K (LinearMap.range (∑ j, γ j.succ • Fq alg j)) ≤ ρ :=
    hρ.2 ⟨fun j => γ j.succ, rfl⟩
  omega

end Lemma14

end PlusOne
end YangBounds
