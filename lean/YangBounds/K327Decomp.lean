module

public import YangBounds.K327Defs
public import YangBounds.K327Basics
public import YangBounds.K327Spaces
public import YangBounds.K327Brent

@[expose] public section

/-!
# G-06, G-07, G-08: decomposition, condition (D′), ω·J ⊆ K″ (K-24, K-25, K-26)

Task S6-04 (stage 6, round 2): skeleton, statement G-06, G-07 and G-08 of `lean/prosa/s6_327_bauplan.md`
(Section 3.3), chain link K-24, K-25 and K-26. Proofs: task S6-16 (stage 6, round 4, role:
formaliser), after `lean/prosa/s5_327_kette.md` (links K-24 to K-26) with the corrections of the
plan, Section 1.2.

The proofs of G-06 and G-08 use only the Brent equations (through `S4BedingterAusschluss`) and
(SC); in particular `dim K′ = 13` and the spanning part of (D) are proved here directly from the
surjectivity of `W` (`decomp_W_surjective`). G-07 uses G-03 (`spaces`) for the linear
independence of the `q_k` and for `K′ = J + a_1·J + a_2·J`.
-/

namespace YangBounds
namespace K327

open S4BedingterAusschluss MvPolynomial Module

universe u

variable {K : Type u} [Field K]

/-! ## Helper lemmas (prefix `decomp_`) -/

section Helpers

variable {m r : ℕ} (alg : BilinearAlgorithm K 3 2 m r)

/-- (SC) gives `a_0 = 1`. -/
theorem decomp_aVec_zero (hs : Scaled alg) : aVec alg 0 = 1 := by
  funext t
  exact hs t

/-- `J ⊆ K′`, from (A) with `a_0 = 1`. -/
theorem decomp_J_le_Kprime (hs : Scaled alg) : Jspace alg ≤ Kprime alg := by
  intro j hj
  have h := aVec_mul_mem_Kprime alg 0 hj
  rwa [decomp_aVec_zero alg hs, one_mul] at h

theorem decomp_Kprime_le_Kpp : Kprime alg ≤ Kpp alg :=
  le_sup_left.trans le_sup_left

/-- `a_i·K′ ⊆ K″` for `i = 0, 1, 2` (with `a_0 = 1`). -/
theorem decomp_mul_mem_Kpp (hs : Scaled alg) (i : Fin 3) {x : Fin r → K}
    (hx : x ∈ Kprime alg) : aVec alg i * x ∈ Kpp alg := by
  fin_cases i
  · show aVec alg 0 * x ∈ Kpp alg
    rw [decomp_aVec_zero alg hs, one_mul]
    exact decomp_Kprime_le_Kpp alg hx
  · show aVec alg 1 * x ∈ Kpp alg
    exact Submodule.mem_sup_left (Submodule.mem_sup_right ⟨x, hx, rfl⟩)
  · show aVec alg 2 * x ∈ Kpp alg
    exact Submodule.mem_sup_right ⟨x, hx, rfl⟩

/-- Brent group (C) for single indices: `a_i·p_k − b_i·q_k ∈ K′`. -/
theorem decomp_C (i : Fin 3) (k : Fin m) :
    aVec alg i * pVec alg k - bVec alg i * qVec alg k ∈ Kprime alg := by
  show Wmap alg _ = 0
  rw [map_sub, W_ap, W_bq, sub_self]

/-- `W(Σ_{i,k} M_{ik}·b_i·q_k) = M`. -/
theorem decomp_W_bq_sum (M : Matrix (Fin 3) (Fin m) K) :
    Wmap alg (∑ ik : Fin 3 × Fin m, M ik.1 ik.2 • (bVec alg ik.1 * qVec alg ik.2)) = M := by
  rw [map_sum]
  simp only [map_smul, W_bq]
  ext a b
  rw [Matrix.sum_apply]
  simp only [Matrix.smul_apply, unitMatrix, Matrix.of_apply, smul_eq_mul, mul_ite, mul_one,
    mul_zero]
  rw [Finset.sum_eq_single (a, b)]
  · simp
  · rintro ⟨i, k⟩ _ hne
    have : ¬ (a = i ∧ b = k) := by
      rintro ⟨rfl, rfl⟩
      exact hne rfl
    simp [this]
  · simp

/-- `W` is surjective. -/
theorem decomp_W_surjective : Function.Surjective (Wmap alg) :=
  fun M => ⟨_, decomp_W_bq_sum alg M⟩

/-- `K′ + span{b_i·q_k} = K^r`, the spanning part of (D). -/
theorem decomp_Kprime_sup_span :
    Kprime alg ⊔
        Submodule.span K (Set.range fun ik : Fin 3 × Fin m => bVec alg ik.1 * qVec alg ik.2) =
      ⊤ := by
  refine eq_top_iff.mpr fun v _ => ?_
  set u := ∑ ik : Fin 3 × Fin m, Wmap alg v ik.1 ik.2 • (bVec alg ik.1 * qVec alg ik.2)
  have hu : u ∈ Submodule.span K
      (Set.range fun ik : Fin 3 × Fin m => bVec alg ik.1 * qVec alg ik.2) :=
    Submodule.sum_mem _ fun ik _ => Submodule.smul_mem _ _ (Submodule.subset_span ⟨ik, rfl⟩)
  have hvu : v - u ∈ Kprime alg := by
    show Wmap alg (v - u) = 0
    rw [map_sub, decomp_W_bq_sum, sub_self]
  have : v = (v - u) + u := by abel
  rw [this]
  exact Submodule.add_mem_sup hvu hu

/-- `dim K′ = r − 3m`, by rank–nullity for the surjective `W`. -/
theorem decomp_finrank_Kprime : finrank K (Kprime alg) + 3 * m = r := by
  have h := LinearMap.finrank_range_add_finrank_ker (Wmap alg)
  rw [LinearMap.range_eq_top.mpr (decomp_W_surjective alg), finrank_top] at h
  simp only [Module.finrank_matrix, Module.finrank_self, Fintype.card_fin, mul_one,
    Module.finrank_fin_fun] at h
  have hk : finrank K (Kprime alg) = finrank K (LinearMap.ker (Wmap alg)) := rfl
  omega

/-- The core of (D): if `W(Σ_i b_i·j_i) = 0` with all `j_i ∈ J`, then all `j_i = 0`. -/
theorem decomp_W_Theta_eq_zero {j : Fin 3 → Fin r → K} (hj : ∀ i, j i ∈ Jspace alg)
    (h : Wmap alg (∑ i, bVec alg i * j i) = 0) : j = 0 := by
  choose y hy using fun i => (mem_Jspace alg).mp (hj i)
  have hW : Wmap alg (∑ i, bVec alg i * j i) = Matrix.of fun i k => y i k := by
    rw [map_sum]
    ext a b
    simp only [← hy, W_mul_sum, W_bq, Matrix.sum_apply, Matrix.smul_apply, unitMatrix,
      Matrix.of_apply, smul_eq_mul, mul_ite, mul_one, mul_zero]
    rw [Finset.sum_eq_single a]
    · simp
    · intro i _ hi
      simp [Ne.symm hi]
    · simp
  rw [hW] at h
  funext i
  rw [← hy i]
  have : ∀ k, y i k = 0 := fun k => by
    have := congrFun (congrFun h i) k
    simpa using this
  simp [this]

end Helpers

/-- **G-06** (K-24, decomposition). `K^34 = K″ + b_0·K′` and `dim K″ ≥ 21`. -/
theorem decomposition (alg : BilinearAlgorithm K 3 2 7 34) (hs : Scaled alg)
    (h2 : YangN3Teil3.SN2 alg) :
    Kpp alg ⊔ (Kprime alg).map (LinearMap.mulLeft K (bVec alg 0)) = ⊤ ∧
      21 ≤ finrank K (Kpp alg) := by
  have htop : Kpp alg ⊔ (Kprime alg).map (LinearMap.mulLeft K (bVec alg 0)) = ⊤ := by
    rw [eq_top_iff, ← decomp_Kprime_sup_span alg]
    refine sup_le (decomp_Kprime_le_Kpp alg |>.trans le_sup_left) ?_
    rw [Submodule.span_le]
    rintro _ ⟨⟨i, k⟩, rfl⟩
    have hq : qVec alg k ∈ Kprime alg :=
      decomp_J_le_Kprime alg hs (Submodule.subset_span ⟨k, rfl⟩)
    have hb : bVec alg 0 * (aVec alg i * qVec alg k) ∈
        (Kprime alg).map (LinearMap.mulLeft K (bVec alg 0)) :=
      ⟨_, aVec_mul_mem_Kprime alg i (Submodule.subset_span ⟨k, rfl⟩), rfl⟩
    have h0 := decomp_mul_mem_Kpp alg hs i (decomp_C alg 0 k)
    have hi := decomp_Kprime_le_Kpp alg (decomp_C alg i k)
    have ha0 := decomp_aVec_zero alg hs
    have heq : bVec alg i * qVec alg k =
        (aVec alg i * (aVec alg 0 * pVec alg k - bVec alg 0 * qVec alg k) -
          (aVec alg i * pVec alg k - bVec alg i * qVec alg k)) +
          bVec alg 0 * (aVec alg i * qVec alg k) := by
      rw [ha0]
      ring
    show bVec alg i * qVec alg k ∈ _
    rw [heq]
    exact Submodule.add_mem_sup (Submodule.sub_mem _ h0 hi) hb
  refine ⟨htop, ?_⟩
  have h1 := Submodule.finrank_add_le_finrank_add_finrank (Kpp alg)
    ((Kprime alg).map (LinearMap.mulLeft K (bVec alg 0)))
  have h2 : finrank K ((Kprime alg).map (LinearMap.mulLeft K (bVec alg 0))) ≤
      finrank K (Kprime alg) := Submodule.finrank_map_le _ _
  have h3 := decomp_finrank_Kprime alg
  rw [htop, finrank_top, Module.finrank_fin_fun] at h1
  omega

/-- **G-07** (K-25, condition (D′)). `dim J³_0 = 8`; on `J³_0`,
`Θ(j) = c_1·j_1 + c_2·j_2`; `Θ` is injective on `J³_0`; `Θ(J³_0) ∩ K′ = 0`;
`dim Θ(J³_0) = 8`. -/
theorem condition_D' (alg : BilinearAlgorithm K 3 2 7 34) (hs : Scaled alg)
    (h2 : YangN3Teil3.SN2 alg) :
    finrank K (J30 alg) = 8 ∧
      (∀ j ∈ J30 alg, Theta alg j = cVec alg 1 * j 1 + cVec alg 2 * j 2) ∧
      Set.InjOn (Theta alg) (J30 alg) ∧
      Disjoint ((J30 alg).map (Theta alg)) (Kprime alg) ∧
      finrank K ((J30 alg).map (Theta alg)) = 8 := by
  obtain ⟨-, hli, -, hK, -⟩ := spaces alg hs h2
  -- `Θ` vanishes on `J³ ∩ ker W∘Θ` only at `0`
  have hzero : ∀ j : Fin 3 → Fin 34 → K, (∀ i, j i ∈ Jspace alg) →
      Theta alg j ∈ Kprime alg → j = 0 := fun j hj h =>
    decomp_W_Theta_eq_zero alg hj (by rw [← Theta_apply]; exact h)
  have hinj : Set.InjOn (Theta alg) (J30 alg) := by
    intro j hj j' hj' heq
    have hj1 := ((mem_J30 alg).mp hj).1
    have hj1' := ((mem_J30 alg).mp hj').1
    have := hzero (j - j') (fun i => Submodule.sub_mem _ (hj1 i) (hj1' i))
      (by rw [map_sub, heq, sub_self]; exact Submodule.zero_mem _)
    exact sub_eq_zero.mp this
  have hinj' : Function.Injective ((Theta alg).comp (J30 alg).subtype) := by
    intro x y hxy
    exact Subtype.ext (hinj x.2 y.2 hxy)
  have hmap : finrank K ((J30 alg).map (Theta alg)) = finrank K (J30 alg) := by
    rw [← LinearMap.finrank_range_of_inj hinj', LinearMap.range_comp, Submodule.range_subtype]
  -- `dim J³_0 = 8` by rank–nullity for `y ↦ Σ_i a_i·(Σ_k y_{ik} q_k)` on `K^{3×7}`
  set Q : (Fin 3 → Fin 7 → K) →ₗ[K] (Fin 3 → Fin 34 → K) :=
    LinearMap.pi fun i => (Fintype.linearCombination K (qVec alg)).comp (LinearMap.proj i)
    with hQdef
  have hQ : ∀ y i, Q y i = ∑ k, y i k • qVec alg k := fun y i => by
    simp [hQdef, Fintype.linearCombination_apply]
  have hQinj : Function.Injective Q := by
    rw [← LinearMap.ker_eq_bot, LinearMap.ker_eq_bot']
    intro y hy
    funext i k
    have h := congrFun hy i
    rw [hQ] at h
    exact Fintype.linearIndependent_iff.mp hli (y i) h k
  have hQJ : ∀ y i, Q y i ∈ Jspace alg := fun y i => by
    rw [hQ]; exact (mem_Jspace alg).mpr ⟨_, rfl⟩
  have hJ30 : J30 alg = (LinearMap.ker ((syzMap alg).comp Q)).map Q := by
    ext j
    constructor
    · intro hj
      obtain ⟨hjJ, hsyz⟩ := (mem_J30 alg).mp hj
      choose y hy using fun i => (mem_Jspace alg).mp (hjJ i)
      have hQy : Q y = j := funext fun i => by rw [hQ, hy]
      refine ⟨y, ?_, hQy⟩
      show (syzMap alg).comp Q y = 0
      rw [LinearMap.comp_apply, hQy, syzMap_apply]
      exact hsyz
    · rintro ⟨y, hy, rfl⟩
      rw [mem_J30]
      exact ⟨hQJ y, by rw [← syzMap_apply]; exact hy⟩
  have hrange : LinearMap.range ((syzMap alg).comp Q) = Kprime alg := by
    apply le_antisymm
    · rintro _ ⟨y, rfl⟩
      rw [LinearMap.comp_apply, syzMap_apply]
      have h0 := decomp_J_le_Kprime alg hs (hQJ y 0)
      have h1 := aVec_mul_mem_Kprime alg 1 (hQJ y 1)
      have h2 := aVec_mul_mem_Kprime alg 2 (hQJ y 2)
      exact Submodule.add_mem _ (Submodule.add_mem _ h0 h1) h2
    · rw [hK]
      intro x hx
      obtain ⟨x01, hx01, x2, ⟨j2, hj2, rfl⟩, rfl⟩ := Submodule.mem_sup.mp hx
      obtain ⟨j0, hj0, x1, ⟨j1, hj1, rfl⟩, rfl⟩ := Submodule.mem_sup.mp hx01
      have hj : ∀ i, (![j0, j1, j2] : Fin 3 → Fin 34 → K) i ∈ Jspace alg := by
        intro i; fin_cases i <;> assumption
      choose y hy using fun i => (mem_Jspace alg).mp (hj i)
      refine ⟨y, ?_⟩
      have hQy : Q y = ![j0, j1, j2] := funext fun i => by rw [hQ, hy]
      rw [LinearMap.comp_apply, hQy, syzMap_apply]
      rfl
  have hrn := LinearMap.finrank_range_add_finrank_ker ((syzMap alg).comp Q)
  rw [hrange] at hrn
  have h13 := decomp_finrank_Kprime alg
  have hdim : finrank K (Fin 3 → Fin 7 → K) = 21 := by
    rw [Module.finrank_pi_fintype]
    simp
  have hker : finrank K ((LinearMap.ker ((syzMap alg).comp Q)).map Q) =
      finrank K (LinearMap.ker ((syzMap alg).comp Q)) :=
    LinearEquiv.finrank_eq (Submodule.equivMapOfInjective Q hQinj _).symm
  have h8 : finrank K (J30 alg) = 8 := by
    rw [hJ30, hker]
    omega
  refine ⟨h8, ?_, hinj, ?_, by rw [hmap, h8]⟩
  · intro j hj
    obtain ⟨-, hsyz⟩ := (mem_J30 alg).mp hj
    rw [Theta_apply, Fin.sum_univ_three]
    simp only [cVec]
    linear_combination bVec alg 0 * hsyz
  · rw [Submodule.disjoint_def]
    rintro _ ⟨j, hj, rfl⟩ hK'
    have := hzero j ((mem_J30 alg).mp hj).1 hK'
    rw [this, map_zero]

/-- **G-08** (K-26). `ω_{ik}·j ∈ K″` for `j ∈ J`, with `ω_{ik} = a_i·b_k − a_k·b_i`
(and `a_0 = 1` by (SC)). -/
theorem omega_mul_J (alg : BilinearAlgorithm K 3 2 7 34) (hs : Scaled alg) :
    ∀ (i k : Fin 3), ∀ j ∈ Jspace alg,
      (aVec alg i * bVec alg k - aVec alg k * bVec alg i) * j ∈ Kpp alg := by
  intro i k j hj
  obtain ⟨y, rfl⟩ := (mem_Jspace alg).mp hj
  have hi := decomp_mul_mem_Kpp alg hs k (C_mem_Kprime alg i y)
  have hk := decomp_mul_mem_Kpp alg hs i (C_mem_Kprime alg k y)
  have heq : (aVec alg i * bVec alg k - aVec alg k * bVec alg i) * ∑ l, y l • qVec alg l =
      aVec alg k * (aVec alg i * (∑ l, y l • pVec alg l) - bVec alg i * ∑ l, y l • qVec alg l) -
        aVec alg i * (aVec alg k * (∑ l, y l • pVec alg l) -
          bVec alg k * ∑ l, y l • qVec alg l) := by
    ring
  rw [heq]
  exact Submodule.sub_mem _ hi hk

end K327
end YangBounds
