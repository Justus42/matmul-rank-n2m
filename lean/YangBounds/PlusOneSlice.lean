module
-- Außerhalb der Stufen, ungeprüft, kein Status.

public import YangBounds.PlusOneDual
public import YangBounds.PlusOneBarrier
public import YangBounds.PlusOneBasis

@[expose] public section

/-!
# Stapleton plus one: (7w), `dim P = b + l` and the equality case of (10)

Package `paket-plus-eins` (`erkundung/stufe17-vorbereitung/lean/paket-plus-eins/`), outside the
project stages, not checked, no status.

Role in this package: (7w), `dim P = b + l` and the equality case of (10), used by
`PlusOneExclusion.lean` and `ThreeThreeBalance.lean`. Needed for the end theorems
`stapleton_plus_one_all`, `plus_one_bundle`, `three_three_plus_one_ge_five`
(`PlusOneFamilySolution.lean`).

Origin: `erkundung/format-npm/lean/paket-stapleton/PlusOneSlice.lean`. Declarations that no end
theorem needs were removed in the clean-up round; sources, plans, tasks and stage names below refer
to that origin.

Prose source: `erkundung/format-npm/chatgpt-stapleton-plus-eins.md` (S1), §4.4 and §5.2. Plan:
`erkundung/format-npm/opus-buendelung-stapleton-yang.md` §3.3 (the weak form (7w) of (7), via Lemma
8 and the first slice `ι₁`).

## Results

* `finrank_P`: `dim P = b + l`, i.e. `dim (Asp * J) = a·m + rk L` (S1 §3, `l = dim P/B`).
* `slice_bound`, `weak_seven` (Plan §3.3, (7w)): `m + d + (a − 1)·j ≤ dim P`. In the notation
  of S1 this is `j + B_* ≥ m + d` with `B_* = b + l − a·j`. The proof follows the plan:
  `ι₁*(row M)` is `row (M ∘ ι₁)`, whose dimension is that of `range (M ∘ ι₁) = ∑_k f_k(S₁)`
  with `S₁ = {(y, 0, …, 0)}`, `dim S₁ = m`; Lemma 8 (`PlusOneFrame.lemma8`) bounds it below by
  `m + d`. The decomposition `row M = R^{⊕a} ⊕ C` of the plan is replaced by a count: the
  functionals `Z ↦ ∑_{i ≥ 1} ⟨Φ_i, Z_i⟩` with `Φ_i ∈ R` (slots `2, …, a` of S1) vanish on
  `ker M` by (5) (`dual_inclusion`) and on the first slice; they are `(a − 1)·j` independent
  functionals, so `dim range M ≥ dim range (M ∘ ι₁) + (a − 1)·j`.
* (8) `eight`: `(a − 1)·(m + h) ≤ (a − 1)·(j + d·e)`, i.e. `j + B_* ≤ m + l + (a−1)(de − h)`
  (S1 (8)); with (7w) it gives `d + (a − 1)·h ≤ l + (a − 1)·d·e` (`seven_eight`).
* Equality case of (10) (S1 §5.2, end): `kernel_equality`: if `s = dim D_R ≥ 2` and
  `k = a·m − s = 2d − 1`, then `𝒜B(D_R) = B` (`prodSpan alg (commonKer alg) = range (bmap alg)`);
  `returns_span`: then the vectors `G_i(η) = E_η e_i` (`i = 1, …, d`, `η ∈ D_R`, `E_η` any
  return map of `η`) together with `D_R` span `U`. That is S1's "die `G_i` spannen `U'`".
* `family_comm_star` (S1 (11) for arbitrary directions): `F_x(E_η x') = F_{x'}(E_η x)` for all
  `x, x' ∈ X` (star maps `starMap` of `PlusOneBasis`). With it (11) holds for every basis of
  `X`, in particular for the completion of `x₀` by a vector of maximal rank.

No `sorry`, no own axiom, no `native_decide`.
-/

namespace YangBounds
namespace PlusOne

open Module YangN4Haupt

universe u

/-! ## `dim P = b + l` -/

section FinrankP

variable {K : Type u} [Field K] {d a m r : ℕ} (alg : BilinearAlgorithm K (d + 1) (a + 1) m r)

/-- `J = B ⊆ P = 𝒜B` (S1 §3, since `1 ∈ 𝒜`). -/
theorem J_le_AJ (h1 : SN1 alg) : J alg ≤ Asp alg * J alg :=
  le_mul_of_q0 (qv alg) (φ alg 0) (qv_zero alg h1)

/-- `[P] = im L` in `K^r / J`. -/
theorem map_π_AJ (h1 : SN1 alg) : (Asp alg * J alg).map (π alg) = LinearMap.range (Lq alg) := by
  apply le_antisymm
  · rw [← range_Mmap alg h1]
    rintro _ ⟨_, ⟨Z, rfl⟩, rfl⟩
    refine ⟨fun i => rowMap i.succ Z, ?_⟩
    simp only [Lq, sumMap_apply, Mmap, LinearMap.sum_apply, LinearMap.comp_apply, map_sum]
    rw [Fin.sum_univ_succ, π_φ0, zero_add]
    rfl
  · rintro _ ⟨u, rfl⟩
    refine ⟨∑ i, φ alg i.succ (u i), Submodule.sum_mem _ fun i _ => ?_, ?_⟩
    · rw [← qv_mul_φ0 alg h1]
      exact Submodule.mul_mem_mul (Submodule.subset_span ⟨i.succ, rfl⟩) ⟨u i, rfl⟩
    · simp only [Lq, sumMap_apply, map_sum]
      rfl

/-- **`dim P = b + l`** (S1 §3): `dim (Asp * J) = a·m + rk L`. -/
theorem finrank_P (h1 : SN1 alg) :
    finrank K (Asp alg * J alg) = a * m + finrank K (LinearMap.range (Lq alg)) := by
  have h := YangN3Teil3.finrank_map_add_finrank_inf_ker (π alg) (Asp alg * J alg)
  rw [show LinearMap.ker (π alg) = J alg from Submodule.ker_mkQ _,
    inf_eq_right.2 (J_le_AJ alg h1), finrank_J alg h1, map_π_AJ alg h1] at h
  omega

end FinrankP

/-! ## The first slice and (7w) -/

section Slice

variable {K : Type u} [Field K] {d a m r : ℕ}

/-- The `k`-th rows of `ι₁ Z = (Z, 0, …, 0)`. -/
theorem rowMap_single_zero (k : Fin (d + 1)) (Z : Matrix (Fin (d + 1)) (Fin m) K) :
    rowMap k (Pi.single (0 : Fin (a + 1)) Z) = Pi.single 0 (Z k) := by
  funext j
  rw [rowMap_apply]
  by_cases hj : j = 0
  · subst hj; simp
  · rw [Pi.single_eq_of_ne hj, Pi.single_eq_of_ne hj]
    rfl

variable (alg : BilinearAlgorithm K (d + 1) (a + 1 + 1) m r)

/-- `f_k(S₁) ⊆ range (M ∘ ι₁)`: `f_k(emb (y, 0, …, 0)) = M(ι₁ (e_k yᵀ))`. -/
theorem iSup_map_le_range_slice :
    (⨆ k, (LinearMap.range (emb ∘ₗ LinearMap.single K (fun _ : Fin (a + 1) => Fin m → K) 0)).map
        (fv alg k) : Submodule K (Fin r → K)) ≤
      LinearMap.range (Mmap alg ∘ₗ LinearMap.single K
        (fun _ : Fin (a + 1) => Matrix (Fin (d + 1)) (Fin m) K) 0) := by
  classical
  refine iSup_le fun k => ?_
  rintro _ ⟨_, ⟨y, rfl⟩, rfl⟩
  set Z : Matrix (Fin (d + 1)) (Fin m) K := Matrix.of (Pi.single k y) with hZdef
  have hZ : ∀ k', Z k' = (Pi.single k y : Fin (d + 1) → Fin m → K) k' := fun _ => by
    rw [hZdef]; rfl
  refine ⟨Z, ?_⟩
  show Mmap alg (Pi.single (0 : Fin (a + 1)) Z) = fv alg k (emb (Pi.single 0 y))
  rw [Mmap, LinearMap.sum_apply, Finset.sum_eq_single k]
  · rw [LinearMap.comp_apply, rowMap_single_zero, hZ, Pi.single_eq_same]
    rfl
  · intro k' _ hk'
    rw [LinearMap.comp_apply, rowMap_single_zero, hZ, Pi.single_eq_of_ne hk']
    simp
  · simp

/-- **The slice count** (Plan §3.3): `dim range (M ∘ ι₁) + (a−1)·j ≤ dim range M`. Here the
algorithm has `a + 2` inner rows, so S1's `a` is `a + 1` and `a − 1` is `a`. -/
theorem slice_count :
    finrank K (LinearMap.range (Mmap alg ∘ₗ LinearMap.single K
        (fun _ : Fin (a + 1) => Matrix (Fin (d + 1)) (Fin m) K) 0)) +
      a * finrank K (Gsp alg) ≤ finrank K (LinearMap.range (Mmap alg)) := by
  classical
  set ι₁ := LinearMap.single K (fun _ : Fin (a + 1) => Matrix (Fin (d + 1)) (Fin m) K) 0
    with hι₁
  set N := LinearMap.ker (Mmap alg) with hN
  set E₁ := LinearMap.range ι₁ with hE₁
  have hι₁inj : Function.Injective ι₁ := fun Z Z' h => by
    simpa [hι₁] using congrFun h 0
  -- rank–nullity for `M` and `M ∘ ι₁`
  have hM : finrank K (LinearMap.range (Mmap alg)) + finrank K N = _ :=
    LinearMap.finrank_range_add_finrank_ker (Mmap alg)
  have hM1 := LinearMap.finrank_range_add_finrank_ker (Mmap alg ∘ₗ ι₁)
  have hE1 : finrank K E₁ = finrank K (Matrix (Fin (d + 1)) (Fin m) K) :=
    LinearMap.finrank_range_of_inj hι₁inj
  have hE : finrank K (Fin (a + 1) → Matrix (Fin (d + 1)) (Fin m) K) =
      (a + 1) * finrank K (Matrix (Fin (d + 1)) (Fin m) K) := by
    rw [Module.finrank_pi_fintype]; simp
  -- `N ∩ E₁` is the image of `ker (M ∘ ι₁)`
  have hinf : N ⊓ E₁ ≤ (LinearMap.ker (Mmap alg ∘ₗ ι₁)).map ι₁ := by
    rintro _ ⟨hz, ⟨Z, rfl⟩⟩
    exact ⟨Z, hz, rfl⟩
  have hinf' := (Submodule.finrank_mono hinf).trans (Submodule.finrank_map_le ι₁ _)
  have hsup := Submodule.finrank_sup_add_finrank_inf_eq N E₁
  -- the functionals `Z ↦ ∑_i ⟨Φ_i, Z_{i+1}⟩`, `Φ_i ∈ R`
  let Θ : (Fin a → Rsp alg) →ₗ[K]
      Module.Dual K (Fin (a + 1) → Matrix (Fin (d + 1)) (Fin m) K) :=
    { toFun := fun w =>
        { toFun := fun Z => ∑ i, frob ((w i : Matrix (Fin (d + 1)) (Fin m) K)) (Z i.succ)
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
    have := LinearMap.congr_fun hw (Pi.single i.succ Y)
    simp only [Θ, LinearMap.coe_mk, AddHom.coe_mk, LinearMap.zero_apply] at this
    rw [Finset.sum_eq_single i] at this
    · simpa using this
    · intro j _ hj
      rw [Pi.single_eq_of_ne (fun h => hj (Fin.succ_injective _ h))]
      simp [frob]
    · simp
  have hΘle : LinearMap.range Θ ≤ (N ⊔ E₁).dualAnnihilator := by
    rintro _ ⟨w, rfl⟩
    rw [Submodule.mem_dualAnnihilator]
    intro Z hZ
    obtain ⟨Z₁, hZ₁, Z₂, ⟨Z', rfl⟩, rfl⟩ := Submodule.mem_sup.1 hZ
    rw [map_add]
    have e1 : Θ w Z₁ = 0 := by
      simp only [Θ, LinearMap.coe_mk, AddHom.coe_mk]
      exact Finset.sum_eq_zero fun i _ =>
        dual_inclusion alg Z₁ (LinearMap.mem_ker.1 hZ₁) i.succ _ (w i).2
    have e2 : Θ w (ι₁ Z') = 0 := by
      simp only [Θ, LinearMap.coe_mk, AddHom.coe_mk, hι₁, LinearMap.coe_single]
      exact Finset.sum_eq_zero fun i _ => by
        rw [Pi.single_eq_of_ne (Fin.succ_ne_zero i)]
        simp [frob]
    rw [e1, e2, add_zero]
  have h1' := Submodule.finrank_mono hΘle
  rw [LinearMap.finrank_range_of_inj hΘinj, finrank_fun_sub, finrank_Rsp] at h1'
  have h2' := Subspace.finrank_add_finrank_dualAnnihilator_eq (N ⊔ E₁)
  omega

/-- **(7w) with `a + 2` inner rows**: `m + d + a·j ≤ dim P` (S1's `a` is `a + 1`). -/
theorem slice_bound (h1 : SN1 alg) (h2 : SN2 alg) (hm : 1 ≤ m) :
    m + d + a * finrank K (Gsp alg) ≤ finrank K (Asp alg * J alg) := by
  classical
  set S₁ := LinearMap.range (emb ∘ₗ LinearMap.single K (fun _ : Fin (a + 1) => Fin m → K) 0)
    with hS₁
  have hinj : Function.Injective
      (emb ∘ₗ LinearMap.single K (fun _ : Fin (a + 1) => Fin m → K) 0) := by
    refine emb_injective.comp fun y y' h => ?_
    simpa using congrFun h 0
  have hS₁dim : finrank K S₁ = m := by
    rw [hS₁, LinearMap.finrank_range_of_inj hinj, Module.finrank_fin_fun]
  have hS₁ne : S₁ ≠ ⊥ := by
    intro h
    rw [h, finrank_bot] at hS₁dim
    omega
  have h8 := lemma8 alg h1 h2 S₁ hS₁ne
  have hle : finrank K (⨆ i, S₁.map (fv alg i) : Submodule K (Fin r → K)) ≤ _ :=
    Submodule.finrank_mono (iSup_map_le_range_slice alg)
  have hc := slice_count alg
  rw [range_Mmap alg h1] at hc
  omega

/-- **(7w)** (Plan §3.3): for `a ≥ 1`, `m + d + (a − 1)·j ≤ dim P`. In the notation of S1,
`j + B_* ≥ m + d` with `B_* = b + l − a·j` and `dim P = b + l`. -/
theorem weak_seven {a : ℕ} (alg : BilinearAlgorithm K (d + 1) (a + 1) m r) (ha : 1 ≤ a)
    (h1 : SN1 alg) (h2 : SN2 alg) (hm : 1 ≤ m) :
    m + d + (a - 1) * finrank K (Gsp alg) ≤ finrank K (Asp alg * J alg) := by
  obtain ⟨a, rfl⟩ : ∃ a', a = a' + 1 := ⟨a - 1, by omega⟩
  simpa using slice_bound alg h1 h2 hm

end Slice

/-! ## (8) and its combination with (7w) -/

section Eight

variable {K : Type u} [Field K] {d a m r : ℕ} (alg : BilinearAlgorithm K (d + 1) (a + 1) m r)

/-- **(8)** (S1 §4.4), from (4): `(a − 1)·(m + h) ≤ (a − 1)·(j + d·e)`. With
`j + B_* = b + l − (a − 1)·j` this is `j + B_* ≤ m + l + (a − 1)(de − h)`. -/
theorem eight (h1 : SN1 alg) (e : ℕ) (hr : r = (d + 1 + (a + 1)) * m + e) :
    (a - 1) * (m + finrank K (LinearMap.range (Hq alg))) ≤
      (a - 1) * (finrank K (Gsp alg) + d * e) :=
  Nat.mul_le_mul_left _ (dual_budget_num alg h1 e hr)

/-- **(7w) and (8) together** (Plan §3.3, "offene Nebenfrage"): `d + (a − 1)·h ≤ l + (a−1)·d·e`
with `l = rk L`. -/
theorem seven_eight (h1 : SN1 alg) (h2 : SN2 alg) (ha : 1 ≤ a) (hm : 1 ≤ m) (e : ℕ)
    (hr : r = (d + 1 + (a + 1)) * m + e) :
    d + (a - 1) * finrank K (LinearMap.range (Hq alg)) ≤
      finrank K (LinearMap.range (Lq alg)) + (a - 1) * (d * e) := by
  have h7 := weak_seven alg ha h1 h2 hm
  have h8 := eight alg h1 e hr
  have hP := finrank_P alg h1
  obtain ⟨a, rfl⟩ : ∃ a', a = a' + 1 := ⟨a - 1, by omega⟩
  simp only [Nat.add_sub_cancel] at h7 h8 ⊢
  rw [Nat.mul_add, Nat.mul_add] at h8
  rw [Nat.add_mul] at hP
  omega

end Eight

/-! ## The equality case of (10) -/

section Equality

variable {K : Type u} [Field K] {d a m r : ℕ} (alg : BilinearAlgorithm K (d + 1) (a + 1) m r)

/-- **Equality case of (10), first half** (S1 §5.2): if `s ≥ 2` and `k = 2d − 1`
(`s + 2d = a·m + 1`), then `𝒜B(D_R) = B`. -/
theorem kernel_equality (h1 : SN1 alg) (h2 : SN2 alg) (hQ : QuadPolar alg)
    (hs : 2 ≤ finrank K (commonKer alg)) (hk : finrank K (commonKer alg) + 2 * d = a * m + 1) :
    prodSpan alg (commonKer alg) = LinearMap.range (bmap alg) := by
  have hle := prodSpan_le_range_bmap alg h1 (le_refl (commonKer alg))
  refine Submodule.eq_of_le_of_finrank_le hle ?_
  have h := multi_kernel_bound alg h1 h2 hQ le_rfl hs
  have hr : finrank K (LinearMap.range (bmap alg)) = a * m := by
    rw [LinearMap.finrank_range_of_inj (bmap_injective alg), finrank_U]
  omega

/-- The values `G_i(η) = E_η e_i` (`i = 1, …, d`) of all return maps of all `η ∈ D_R`. -/
def returnSet : Set (Fin a → Fin m → K) :=
  {v | ∃ y ∈ commonKer alg, ∃ E, IsFamily alg y E ∧ ∃ i : Fin d, E (Pi.single i.succ 1) = v}

/-- `E_η x = x₀ η + ∑_i x_i G_i(η)`. -/
theorem family_mem_span (h1 : SN1 alg) {y : Fin a → Fin m → K} (hy : y ∈ commonKer alg)
    {E : (Fin (d + 1) → K) →ₗ[K] (Fin a → Fin m → K)} (hE : IsFamily alg y E)
    (x : Fin (d + 1) → K) :
    E x ∈ Submodule.span K (returnSet alg) ⊔ commonKer alg := by
  have hx : x = ∑ k, x k • (Pi.single k 1 : Fin (d + 1) → K) := by
    funext j
    simp [Finset.sum_apply, Pi.single_apply]
  rw [hx, map_sum, Fin.sum_univ_succ]
  simp only [map_smul]
  refine add_mem (Submodule.mem_sup_right ?_) (Submodule.mem_sup_left ?_)
  · rw [family_zero alg h1 hE]
    exact Submodule.smul_mem _ _ hy
  · exact Submodule.sum_mem _ fun i _ =>
      Submodule.smul_mem _ _ (Submodule.subset_span ⟨y, hy, E, hE, i, rfl⟩)

/-- **Equality case of (10), second half** (S1 §5.2): if `s ≥ 2` and `k = 2d − 1`, the values
`G_i(η) = E_η e_i` (`i = 1, …, d`, `η ∈ D_R`) span `U` modulo `D_R`, i.e. the `G_i` jointly
span `U' = U / D_R`. -/
theorem returns_span (h1 : SN1 alg) (h2 : SN2 alg) (hQ : QuadPolar alg)
    (hs : 2 ≤ finrank K (commonKer alg)) (hk : finrank K (commonKer alg) + 2 * d = a * m + 1) :
    Submodule.span K (returnSet alg) ⊔ commonKer alg = ⊤ := by
  set T := Submodule.span K (returnSet alg) ⊔ commonKer alg with hT
  have hPT : prodSpan alg (commonKer alg) ≤ T.map (bmap alg) := by
    rw [prodSpan, Submodule.span_le]
    rintro _ ⟨x, y, hy, rfl⟩
    obtain ⟨E, hE⟩ := exists_isFamily alg hy
    exact ⟨E x, family_mem_span alg h1 hy hE x, bmap_family alg h1 hE x⟩
  rw [kernel_equality alg h1 h2 hQ hs hk] at hPT
  rw [eq_top_iff]
  intro η _
  obtain ⟨t, ht, hteq⟩ := hPT ⟨η, rfl⟩
  rwa [bmap_injective alg hteq] at ht

end Equality

/-! ## (11) for arbitrary directions -/

section CommStar

variable {K : Type u} [Field K] {d a m r : ℕ} (alg : BilinearAlgorithm K (d + 1) (a + 1) m r)

/-- **(11) for arbitrary directions** (S1 (11)): `F_x(E_η x') = F_{x'}(E_η x)` for all
`x, x' ∈ X`. With it (11) holds in every basis of `X`. -/
theorem family_comm_star (h1 : SN1 alg) {y : Fin a → Fin m → K}
    {E : (Fin (d + 1) → K) →ₗ[K] (Fin a → Fin m → K)} (hE : IsFamily alg y E)
    (x x' : Fin (d + 1) → K) :
    starMap alg x (E x') = starMap alg x' (E x) := by
  rw [starMap_apply, starMap_apply]
  congr 1
  funext t
  simp only [Finset.sum_apply, Pi.smul_apply, smul_eq_mul, φ_apply_apply,
    isFamily_mu alg h1 hE]
  have hx : ∀ z : Fin (d + 1) → K, ∑ i, z i * avecs alg t i = aform alg t z :=
    fun z => (aform_apply alg t z).symm
  calc ∑ i, x i * (avecs alg t i * (alg.beta t (emb y) / avecs alg t 0 * aform alg t x'))
      = (∑ i, x i * avecs alg t i) * (alg.beta t (emb y) / avecs alg t 0 * aform alg t x') := by
        rw [Finset.sum_mul]; exact Finset.sum_congr rfl fun i _ => by ring
    _ = (∑ i, x' i * avecs alg t i) * (alg.beta t (emb y) / avecs alg t 0 * aform alg t x) := by
        rw [hx, hx]; ring
    _ = _ := by
        rw [Finset.sum_mul]; exact Finset.sum_congr rfl fun i _ => by ring

end CommStar

end PlusOne
end YangBounds

/-! ## Axiom check (output appears in the build log)

Expected for each: `[propext, Classical.choice, Quot.sound]`. -/

#print axioms YangBounds.PlusOne.finrank_P
#print axioms YangBounds.PlusOne.slice_count
#print axioms YangBounds.PlusOne.slice_bound
#print axioms YangBounds.PlusOne.weak_seven
#print axioms YangBounds.PlusOne.eight
#print axioms YangBounds.PlusOne.seven_eight
#print axioms YangBounds.PlusOne.kernel_equality
#print axioms YangBounds.PlusOne.returns_span
#print axioms YangBounds.PlusOne.family_comm_star
