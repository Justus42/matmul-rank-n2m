module

public import YangBounds.K327Defs
public import YangBounds.K327Basics

@[expose] public section

/-!
# G-04: the Brent groups (A) to (D) and (C′) (K-22)

Task S6-04 (stage 6, round 2): skeleton, statement G-04 of `lean/prosa/s6_327_bauplan.md`
(Section 3.3), chain link K-22. Proof: task S6-14 (stage 6, round 4, role: formaliser), after
`lean/prosa/s5_327_kette.md` (link K-22) with the corrections of the plan, Section 1.2.

The proof follows the prose: every group comes from the Brent equations read through `W`
(`W_aq`, `W_ap`, `W_bq` and `brent_W_bp` for `W(b_i·p_k) = 0`), extended linearly to
`j = Σ y_k q_k`, `π(j) = Σ y_k p_k`, with `a_0 = 1` from (SC). For (D) the prose argues with
`dim K′ = 34 − 21`; here the spanning part is shown directly instead: for any `v`, the vector
`s = Σ_{ik} W(v)_{ik}·b_i·q_k` has `W(s) = W(v)`, so `v − s ∈ K′`. Hence `G3_finrank_ker_W`
is not needed.
-/

namespace YangBounds
namespace K327

open S4BedingterAusschluss MvPolynomial Module

universe u

variable {K : Type u} [Field K]

/-- Membership in `K′ = ker W`. -/
theorem brent_mem_Kprime {m r : ℕ} (alg : BilinearAlgorithm K 3 2 m r) {x : Fin r → K} :
    x ∈ Kprime alg ↔ Wmap alg x = 0 :=
  LinearMap.mem_ker

/-- Brent equation (B): `W(b_i·p_k) = 0`, from `e_{i1}·e_{0k} = 0`. -/
theorem brent_W_bp {m r : ℕ} (alg : BilinearAlgorithm K 3 2 m r) (i : Fin 3) (k : Fin m) :
    Wmap alg (bVec alg i * pVec alg k) = 0 := by
  show Wmap alg ((fun t => alg.alpha t (unitMatrix i 1)) *
    (fun t => alg.beta t (unitMatrix 0 k))) = 0
  rw [brent, unitMatrix_mul_unitMatrix]; simp

/-- The entry `(a, b)` of `Σ_{ik} g_{ik}·e_{ik}` is `g_{ab}`. -/
theorem brent_sum_unit_apply (g : Fin 3 × Fin 7 → K) (a : Fin 3) (b : Fin 7) :
    (∑ ik : Fin 3 × Fin 7, g ik • (unitMatrix ik.1 ik.2 : Matrix (Fin 3) (Fin 7) K)) a b =
      g (a, b) := by
  rw [Matrix.sum_apply, Finset.sum_eq_single (a, b)]
  · simp only [Matrix.smul_apply, unitMatrix, Matrix.of_apply, and_self, if_true,
      smul_eq_mul, mul_one]
  · rintro ⟨i, k⟩ _ hne
    have h : ¬ (a = i ∧ b = k) := fun h => hne (by rw [h.1, h.2])
    simp only [Matrix.smul_apply, unitMatrix, Matrix.of_apply, if_neg h, smul_zero]
  · intro h
    exact absurd (Finset.mem_univ _) h

/-- `W(Σ_{ik} M_{ik}·b_i·q_k) = M`. -/
theorem brent_W_sum_bq (alg : BilinearAlgorithm K 3 2 7 34) (M : Matrix (Fin 3) (Fin 7) K) :
    Wmap alg (∑ ik : Fin 3 × Fin 7, M ik.1 ik.2 • (bVec alg ik.1 * qVec alg ik.2)) = M := by
  rw [map_sum]
  simp_rw [map_smul, W_bq]
  ext a b
  exact brent_sum_unit_apply (fun ik => M ik.1 ik.2) a b

/-- **G-04** (K-22). For a scaled algorithm: (A) `a_i·q_k ∈ K′`; (B) `b_i·p_k ∈ K′`;
(C) `a_i·p_k − b_i·q_k ∈ K′`; (D) the classes of the `b_i·q_k` in `K^34/K′` are linearly
independent and together with `K′` span `K^34`; `J ⊆ K′`; for `j = Σ y_k q_k`,
`π(j) = Σ y_k p_k`: `κ(j) ∈ K′`, `b_i·π(j) ∈ K′`, `a_i·π(j) − b_i·j ∈ K′` and
(C′) `c_i·j − a_i·κ(j) ∈ K′` for `i = 1, 2`. -/
theorem brent_groups (alg : BilinearAlgorithm K 3 2 7 34) (hs : Scaled alg) :
    (∀ (i : Fin 3) (k : Fin 7), aVec alg i * qVec alg k ∈ Kprime alg) ∧
      (∀ (i : Fin 3) (k : Fin 7), bVec alg i * pVec alg k ∈ Kprime alg) ∧
      (∀ (i : Fin 3) (k : Fin 7),
        aVec alg i * pVec alg k - bVec alg i * qVec alg k ∈ Kprime alg) ∧
      LinearIndependent K
        (fun ik : Fin 3 × Fin 7 => (Kprime alg).mkQ (bVec alg ik.1 * qVec alg ik.2)) ∧
      Kprime alg ⊔
          Submodule.span K (Set.range fun ik : Fin 3 × Fin 7 => bVec alg ik.1 * qVec alg ik.2) =
        ⊤ ∧
      Jspace alg ≤ Kprime alg ∧
      (∀ y : Fin 7 → K, kappa alg y ∈ Kprime alg) ∧
      (∀ (i : Fin 3) (y : Fin 7 → K), bVec alg i * piv alg y ∈ Kprime alg) ∧
      (∀ (i : Fin 3) (y : Fin 7 → K),
        aVec alg i * piv alg y - bVec alg i * jv alg y ∈ Kprime alg) ∧
      (∀ i : Fin 3, i ≠ 0 → ∀ y : Fin 7 → K,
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
    rw [brent_mem_Kprime, map_sub, W_ap, W_bq, sub_self]
  · -- (D), independence modulo `K′`
    rw [Fintype.linearIndependent_iff]
    intro g hg ik
    have h0 : (∑ ik : Fin 3 × Fin 7, g ik • (bVec alg ik.1 * qVec alg ik.2)) ∈
        LinearMap.ker (Kprime alg).mkQ := by
      rw [LinearMap.mem_ker, map_sum]
      simp_rw [map_smul]
      exact hg
    rw [Submodule.ker_mkQ, brent_mem_Kprime, map_sum] at h0
    simp_rw [map_smul, W_bq] at h0
    have h1 := congrFun (congrFun h0 ik.1) ik.2
    rw [brent_sum_unit_apply] at h1
    simpa using h1
  · -- (D), `K′ + span{b_i·q_k} = K^34`
    rw [eq_top_iff]
    intro v _
    have hs' : (∑ ik : Fin 3 × Fin 7, Wmap alg v ik.1 ik.2 • (bVec alg ik.1 * qVec alg ik.2)) ∈
        Submodule.span K (Set.range fun ik : Fin 3 × Fin 7 => bVec alg ik.1 * qVec alg ik.2) :=
      Submodule.sum_mem _ fun ik _ =>
        Submodule.smul_mem _ _ (Submodule.subset_span ⟨ik, rfl⟩)
    have hk : v - (∑ ik : Fin 3 × Fin 7,
        Wmap alg v ik.1 ik.2 • (bVec alg ik.1 * qVec alg ik.2)) ∈ Kprime alg := by
      rw [brent_mem_Kprime, map_sub, brent_W_sum_bq, sub_self]
    have h := Submodule.add_mem_sup hk hs'
    rwa [sub_add_cancel] at h
  · -- `J ⊆ K′`
    intro j hj
    have h := aVec_mul_mem_Kprime alg 0 hj
    rw [ha0, one_mul] at h
    exact h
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

end K327
end YangBounds
