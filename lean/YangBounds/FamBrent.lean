module

public import YangBounds.FamBasics
public import YangBounds.K327Brent
public import YangBounds.K327Decomp

@[expose] public section

/-!
# F-05, F-06: Brent groups and decomposition, arbitrary `m`, `r`

Task S8-07 (stage 8, round 3): skeleton, statements F-05 and F-06 of
`lean/prosa/s8_familie_bauplan.md` (Section 3.3, Glied 0-c and 0-d). Both proofs are `sorry`
in the skeleton; a later task proves them in this file (model: `K327.brent_groups`,
`K327.decomposition`, `K327.condition_D'`, `K327.omega_mul_J`, there for `m = 7`, `r = 34`).

Proofs: task S8-17 (stage 8, round 5, role: formaliser). They follow the models line by line
with `Fin 7` → `Fin m`, `34` → `r`. The numbers `21` and `8` of the models become
`r ≤ dim K″ + dim K′` and `dim J³_0 + dim K′ = 3m`. The linear independence of the `q_k`, which
`condition_D'` takes from `K327.spaces`, is proved here directly from the Brent equations
(`famBrent_qVec_linearIndependent`), so F-06 does not depend on F-04.
-/

namespace YangBounds
namespace Fam

open S4BedingterAusschluss K327 Module
open S8 (f0N)

universe u

variable {K : Type u} [Field K]

/-! ## Helper lemmas (prefix `famBrent_`) -/

/-- The `q_k` are linearly independent: `W(b_0·Σ_k y_k q_k)` has row `0` equal to `y`. Uses only
the Brent equations (`W_bq`), no further hypothesis. -/
theorem famBrent_qVec_linearIndependent {m r : ℕ} (alg : BilinearAlgorithm K 3 2 m r) :
    LinearIndependent K (qVec alg) := by
  rw [Fintype.linearIndependent_iff]
  intro g hg k
  have h : Wmap alg (bVec alg 0 * ∑ l, g l • qVec alg l) = 0 := by
    rw [hg, mul_zero, map_zero]
  rw [W_mul_sum] at h
  simp only [W_bq] at h
  have h1 := congrFun (congrFun h 0) k
  simpa [Matrix.sum_apply, unitMatrix] using h1

/-- **F-05** (Glied 0-c; `K327.brent_groups` for arbitrary `m`, `r`). Brent groups (A) to (D),
`J ⊆ K′`, `κ(j) ∈ K′`, `b_i·π(j) ∈ K′`, `a_i·π(j) − b_i·j ∈ K′` and (C′). -/
theorem brent_groups_gen {m r : ℕ} (alg : BilinearAlgorithm K 3 2 m r) (hs : Scaled alg) :
    (∀ (i : Fin 3) (k : Fin m), aVec alg i * qVec alg k ∈ Kprime alg) ∧
      (∀ (i : Fin 3) (k : Fin m), bVec alg i * pVec alg k ∈ Kprime alg) ∧
      (∀ (i : Fin 3) (k : Fin m),
        aVec alg i * pVec alg k - bVec alg i * qVec alg k ∈ Kprime alg) ∧
      LinearIndependent K
        (fun ik : Fin 3 × Fin m => (Kprime alg).mkQ (bVec alg ik.1 * qVec alg ik.2)) ∧
      Kprime alg ⊔
          Submodule.span K (Set.range fun ik : Fin 3 × Fin m => bVec alg ik.1 * qVec alg ik.2) =
        ⊤ ∧
      Jspace alg ≤ Kprime alg ∧
      (∀ y : Fin m → K, kappa alg y ∈ Kprime alg) ∧
      (∀ (i : Fin 3) (y : Fin m → K), bVec alg i * piv alg y ∈ Kprime alg) ∧
      (∀ (i : Fin 3) (y : Fin m → K),
        aVec alg i * piv alg y - bVec alg i * jv alg y ∈ Kprime alg) ∧
      (∀ i : Fin 3, i ≠ 0 → ∀ y : Fin m → K,
        cVec alg i * jv alg y - aVec alg i * kappa alg y ∈ Kprime alg) := by
  have ha0 : aVec alg 0 = 1 := funext fun t => hs t
  refine ⟨?_, ?_, ?_, ?_, ?_, ?_, ?_, ?_, ?_, ?_⟩
  · -- (A)
    intro i k
    exact (brent_mem_Kprime alg).mpr (W_aq alg i k)
  · -- (B)
    intro i k
    exact (brent_mem_Kprime alg).mpr (brent_W_bp alg i k)
  · -- (C)
    intro i k
    exact decomp_C alg i k
  · -- (D), independence modulo `K′`
    rw [Fintype.linearIndependent_iff]
    intro g hg ik
    have h0 : (∑ ik : Fin 3 × Fin m, g ik • (bVec alg ik.1 * qVec alg ik.2)) ∈
        LinearMap.ker (Kprime alg).mkQ := by
      rw [LinearMap.mem_ker, map_sum]
      simp_rw [map_smul]
      exact hg
    rw [Submodule.ker_mkQ, brent_mem_Kprime] at h0
    have h1 := decomp_W_bq_sum alg (Matrix.of fun i k => g (i, k))
    simp only [Matrix.of_apply] at h1
    rw [h1] at h0
    simpa using congrFun (congrFun h0 ik.1) ik.2
  · -- (D), `K′ + span{b_i·q_k} = K^r`
    exact decomp_Kprime_sup_span alg
  · -- `J ⊆ K′`
    exact decomp_J_le_Kprime alg hs
  · -- `κ(j) ∈ K′`
    intro y
    have h := C_mem_Kprime alg 0 y
    rw [ha0, one_mul] at h
    exact h
  · -- `b_i·π(j) ∈ K′`
    intro i y
    rw [brent_mem_Kprime]
    show Wmap alg (bVec alg i * ∑ k, y k • pVec alg k) = 0
    rw [W_mul_sum]
    simp [brent_W_bp]
  · -- `a_i·π(j) − b_i·j ∈ K′`
    intro i y
    exact C_mem_Kprime alg i y
  · -- (C′)
    intro i _ y
    have h := C_mem_Kprime alg i y
    have heq : cVec alg i * jv alg y - aVec alg i * kappa alg y =
        -(aVec alg i * piv alg y - bVec alg i * jv alg y) := by
      simp only [cVec, kappa]
      ring
    rw [heq]
    exact Submodule.neg_mem _ h

/-- **F-06** (Glied 0-d; `K327.decomposition`, `K327.condition_D'`, `K327.omega_mul_J` for
arbitrary `m`, `r`). `K^r = K″ + b_0·K′` and `r ≤ dim K″ + dim K′`; on `J³_0`,
`Θ(j) = c_1·j_1 + c_2·j_2`; `Θ` is injective on `J³_0`; `Θ(J³_0) ∩ K′ = 0`;
`K′ = J + a_1·J + a_2·J` implies `dim J³_0 + dim K′ = 3m`; `ω_{ik}·j ∈ K″` for `j ∈ J`. -/
theorem decomp_gen {m r : ℕ} (alg : BilinearAlgorithm K 3 2 m r) (hs : Scaled alg) :
    Kpp alg ⊔ (Kprime alg).map (LinearMap.mulLeft K (bVec alg 0)) = ⊤ ∧
      r ≤ finrank K (Kpp alg) + finrank K (Kprime alg) ∧
      (∀ j ∈ J30 alg, Theta alg j = cVec alg 1 * j 1 + cVec alg 2 * j 2) ∧
      Set.InjOn (Theta alg) (J30 alg) ∧
      Disjoint ((J30 alg).map (Theta alg)) (Kprime alg) ∧
      (Kprime alg = subP1 alg (Jspace alg) →
        finrank K (J30 alg) + finrank K (Kprime alg) = 3 * m) ∧
      ∀ (i k : Fin 3), ∀ j ∈ Jspace alg,
        (aVec alg i * bVec alg k - aVec alg k * bVec alg i) * j ∈ Kpp alg := by
  -- (i) `K^r = K″ + b_0·K′`
  have htop : Kpp alg ⊔ (Kprime alg).map (LinearMap.mulLeft K (bVec alg 0)) = ⊤ := by
    rw [eq_top_iff, ← decomp_Kprime_sup_span alg]
    refine sup_le (decomp_Kprime_le_Kpp alg |>.trans le_sup_left) ?_
    rw [Submodule.span_le]
    rintro _ ⟨⟨i, k⟩, rfl⟩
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
  have hr : r ≤ finrank K (Kpp alg) + finrank K (Kprime alg) := by
    have h1 := Submodule.finrank_add_le_finrank_add_finrank (Kpp alg)
      ((Kprime alg).map (LinearMap.mulLeft K (bVec alg 0)))
    have h2 : finrank K ((Kprime alg).map (LinearMap.mulLeft K (bVec alg 0))) ≤
        finrank K (Kprime alg) := Submodule.finrank_map_le _ _
    rw [htop, finrank_top, Module.finrank_fin_fun] at h1
    omega
  -- (ii) `Θ` on `J³_0`
  have hzero : ∀ j : Fin 3 → Fin r → K, (∀ i, j i ∈ Jspace alg) →
      Theta alg j ∈ Kprime alg → j = 0 := fun j hj h =>
    decomp_W_Theta_eq_zero alg hj (by rw [← Theta_apply]; exact h)
  have hinj : Set.InjOn (Theta alg) (J30 alg) := by
    intro j hj j' hj' heq
    have hj1 := ((mem_J30 alg).mp hj).1
    have hj1' := ((mem_J30 alg).mp hj').1
    have := hzero (j - j') (fun i => Submodule.sub_mem _ (hj1 i) (hj1' i))
      (by rw [map_sub, heq, sub_self]; exact Submodule.zero_mem _)
    exact sub_eq_zero.mp this
  have hform : ∀ j ∈ J30 alg, Theta alg j = cVec alg 1 * j 1 + cVec alg 2 * j 2 := by
    intro j hj
    obtain ⟨-, hsyz⟩ := (mem_J30 alg).mp hj
    rw [Theta_apply, Fin.sum_univ_three]
    simp only [cVec]
    linear_combination bVec alg 0 * hsyz
  have hdisj : Disjoint ((J30 alg).map (Theta alg)) (Kprime alg) := by
    rw [Submodule.disjoint_def]
    rintro _ ⟨j, hj, rfl⟩ hK'
    have := hzero j ((mem_J30 alg).mp hj).1 hK'
    rw [this, map_zero]
  -- (iii) dimension count
  have hdimJ : Kprime alg = subP1 alg (Jspace alg) →
      finrank K (J30 alg) + finrank K (Kprime alg) = 3 * m := by
    intro hK
    have hli : LinearIndependent K (qVec alg) := famBrent_qVec_linearIndependent alg
    set Q : (Fin 3 → Fin m → K) →ₗ[K] (Fin 3 → Fin r → K) :=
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
        unfold subP1 at hx
        obtain ⟨x01, hx01, x2, ⟨j2, hj2, rfl⟩, rfl⟩ := Submodule.mem_sup.mp hx
        obtain ⟨j0, hj0, x1, ⟨j1, hj1, rfl⟩, rfl⟩ := Submodule.mem_sup.mp hx01
        have hj : ∀ i, (![j0, j1, j2] : Fin 3 → Fin r → K) i ∈ Jspace alg := by
          intro i; fin_cases i <;> assumption
        choose y hy using fun i => (mem_Jspace alg).mp (hj i)
        refine ⟨y, ?_⟩
        have hQy : Q y = ![j0, j1, j2] := funext fun i => by rw [hQ, hy]
        rw [LinearMap.comp_apply, hQy, syzMap_apply]
        rfl
    have hrn := LinearMap.finrank_range_add_finrank_ker ((syzMap alg).comp Q)
    rw [hrange] at hrn
    have hdim : finrank K (Fin 3 → Fin m → K) = 3 * m := by
      rw [Module.finrank_pi_fintype]
      simp
    have hker : finrank K ((LinearMap.ker ((syzMap alg).comp Q)).map Q) =
        finrank K (LinearMap.ker ((syzMap alg).comp Q)) :=
      LinearEquiv.finrank_eq (Submodule.equivMapOfInjective Q hQinj _).symm
    rw [hJ30, hker]
    omega
  -- (iv) `ω_{ik}·J ⊆ K″`
  have homega : ∀ (i k : Fin 3), ∀ j ∈ Jspace alg,
      (aVec alg i * bVec alg k - aVec alg k * bVec alg i) * j ∈ Kpp alg := by
    intro i k j hj
    obtain ⟨y, rfl⟩ := (mem_Jspace alg).mp hj
    have hi := decomp_mul_mem_Kpp alg hs k (C_mem_Kprime alg i y)
    have hk := decomp_mul_mem_Kpp alg hs i (C_mem_Kprime alg k y)
    have heq : (aVec alg i * bVec alg k - aVec alg k * bVec alg i) * ∑ l, y l • qVec alg l =
        aVec alg k * (aVec alg i * (∑ l, y l • pVec alg l) -
          bVec alg i * ∑ l, y l • qVec alg l) -
          aVec alg i * (aVec alg k * (∑ l, y l • pVec alg l) -
            bVec alg k * ∑ l, y l • qVec alg l) := by
      ring
    rw [heq]
    exact Submodule.sub_mem _ hi hk
  exact ⟨htop, hr, hform, hinj, hdisj, hdimJ, homega⟩

end Fam
end YangBounds
