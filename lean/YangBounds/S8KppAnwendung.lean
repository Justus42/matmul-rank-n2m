module

public import YangBounds.S8KppDimBound
public import YangBounds.K327Decomp

@[expose] public section

/-!
# S8-05: the dimension bound (★) applied to a scaled algorithm

Task S8-05 (stage 8, round 2, role: formaliser), gate item 2 of stage 8
(`PROTOKOLL.md`, Section 3, stage 8). Plan: `lean/prosa/s8_familie_bauplan.md`,
Glied 3 (3b) and statement F-02.

(a) For every scaled algorithm `alg : BilinearAlgorithm K 3 2 m r` (arbitrary `m`, `r`) the
hypotheses of `kpp_dim_bound` hold with `J := Jspace alg`, `Kp := Kprime alg`,
`aᵢ := aVec alg i`, and `dim J = m`. Hence

  `dim K″ + 3m ≤ 3 dim K′ + dim (J ∩ a₁⁻¹ J ∩ a₂⁻¹ J)`   (`kpp_dim_bound_alg`).

(b) Check against the existing value for `m = 7`, `r = 34`: from (a), `spaces` (G-03) and
`decomposition` (G-06) one gets `dim K″ = 21` (`kpp_finrank_eq_21`). This route does not use
`shape_e3` or `shape_e2`: this file imports only `S8KppDimBound` and `K327Decomp`, and
neither of them imports `K327CaseE3Shape` or `K327CaseE2Shape` (directly or indirectly).

No `sorry`, no new axioms, no `native_decide`.
-/

namespace YangBounds
namespace S8

open Module S4BedingterAusschluss K327

universe u

variable {K : Type u} [Field K]

section General

variable {m r : ℕ} (alg : BilinearAlgorithm K 3 2 m r)

/-- `f_0(N)` in the `J`-form: `J ∩ a₁⁻¹ J ∩ a₂⁻¹ J` (plan, Section 3.2, `f0N`). -/
def f0N : Submodule K (Fin r → K) :=
  Jspace alg ⊓ (Jspace alg).comap (LinearMap.mulLeft K (aVec alg 1)) ⊓
    (Jspace alg).comap (LinearMap.mulLeft K (aVec alg 2))

/-- The `q_k` are linearly independent, for every algorithm (no scaling needed):
`W(b_0·Σ y_k q_k) = Σ y_k e_{0k}`. -/
theorem qVec_linearIndependent : LinearIndependent K (qVec alg) := by
  rw [Fintype.linearIndependent_iff]
  intro y hy k
  have hW : Wmap alg (bVec alg 0 * ∑ k, y k • qVec alg k) = 0 := by
    rw [hy, mul_zero, map_zero]
  rw [W_mul_sum] at hW
  simp only [W_bq] at hW
  have := congrFun (congrFun hW 0) k
  simpa [Matrix.sum_apply, unitMatrix, Finset.sum_ite_eq'] using this

/-- `dim J = m`, for every algorithm. -/
theorem finrank_Jspace : finrank K (Jspace alg) = m := by
  rw [Jspace, finrank_span_eq_card (qVec_linearIndependent alg), Fintype.card_fin]

/-- Hypothesis `hJ` of `kpp_dim_bound`: `J ⊆ K′` (needs (SC)). -/
theorem hyp_J_le_Kprime (hs : Scaled alg) : Jspace alg ≤ Kprime alg :=
  decomp_J_le_Kprime alg hs

/-- Hypotheses `h₁`, `h₂` of `kpp_dim_bound`: `aᵢ·J ⊆ K′` (Brent group (A), every `i`). -/
theorem hyp_map_mul_le_Kprime (i : Fin 3) :
    (Jspace alg).map (LinearMap.mulLeft K (aVec alg i)) ≤ Kprime alg := by
  rintro _ ⟨j, hj, rfl⟩
  exact aVec_mul_mem_Kprime alg i hj

/-- `kpp_dim_bound` with `J := Jspace alg`, `Kp := Kprime alg`, `aᵢ := aVec alg i`,
as stated there. -/
theorem kpp_dim_bound_alg_raw (hs : Scaled alg) :
    finrank K (Kpp alg) + 3 * finrank K (Jspace alg) ≤
      3 * finrank K (Kprime alg) + finrank K (f0N alg) :=
  kpp_dim_bound (aVec alg 1) (aVec alg 2) (Jspace alg) (Kprime alg) (hyp_J_le_Kprime alg hs)
    (hyp_map_mul_le_Kprime alg 1) (hyp_map_mul_le_Kprime alg 2)

/-- **F-02** (plan, Glied 3 (3b)). For every scaled algorithm of length `r` for `⟨3,2,m⟩`:
`dim K″ + 3m ≤ 3 dim K′ + dim f_0(N)`, with `f_0(N) = J ∩ a₁⁻¹ J ∩ a₂⁻¹ J`. -/
theorem kpp_dim_bound_alg (hs : Scaled alg) :
    finrank K (Kpp alg) + 3 * m ≤ 3 * finrank K (Kprime alg) + finrank K (f0N alg) := by
  have h := kpp_dim_bound_alg_raw alg hs
  rwa [finrank_Jspace] at h

end General

/-- Gate item 2, check: `dim K″ = 21` for `m = 7`, `r = 34`, from `kpp_dim_bound_alg`,
`spaces` and `decomposition`, without `shape_e3` and `shape_e2`. -/
theorem kpp_finrank_eq_21 (alg : BilinearAlgorithm K 3 2 7 34) (hs : Scaled alg)
    (h2 : YangN3Teil3.SN2 alg) : finrank K (Kpp alg) = 21 := by
  obtain ⟨-, -, hKp, -, hN, hN3, -, -⟩ := spaces alg hs h2
  have hf : finrank K (f0N alg) = 3 := by
    rw [f0N, ← hN, hN3]
  have hle := kpp_dim_bound_alg alg hs
  have hge := (decomposition alg hs h2).2
  rw [hKp, hf] at hle
  omega

end S8
end YangBounds
