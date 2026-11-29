module

public import YangBounds.K327Defs

@[expose] public section

/-!
# G-01: the residual case (K-19)

Task S6-04 (stage 6, round 2): skeleton, statement G-01 of `lean/prosa/s6_327_bauplan.md`
(Section 3.3), chain link K-19.

Task S6-12 (stage 6, round 4): proof of G-01, following the proof of K-19 in
`lean/prosa/s5_327_kette.md`. It uses only `finrank_Kbar`, `rank_L_le_q`, `ineq_G`, `lemma_H`,
`lemma_I`, `lemma_B` and `φ0_injective` from `YangN3Teil3.lean`.
-/

namespace YangBounds
namespace K327

open S4BedingterAusschluss MvPolynomial Module

universe u

variable {K : Type u} [Field K]

/-- Helper for G-01 (the step "K-13 for `X = Ŝ`" in the proof of K-17 and K-19): if `Ŝ ≠ 0`,
then `dim Ŝ + 2 ≤ dim N`. Same argument as in the second case of `YangN3Teil3.lemma_I`. -/
theorem restfall_Ssub_add_two_le {m r : ℕ} (alg : BilinearAlgorithm K 3 2 m r)
    (h1 : YangN3Teil3.SN1 alg) (h2 : YangN3Teil3.SN2 alg) (hS : YangN3Teil3.Ssub alg ≠ ⊥) :
    finrank K (YangN3Teil3.Ssub alg) + 2 ≤ finrank K (YangN3Teil3.N alg) := by
  have hS' : (YangN3Teil3.Ssub alg).map YangN3Teil3.emb ≠ ⊥ := by
    intro h
    apply hS
    rw [eq_bot_iff]
    intro x hx
    have : YangN3Teil3.emb x ∈ (YangN3Teil3.Ssub alg).map YangN3Teil3.emb :=
      Submodule.mem_map_of_mem hx
    rw [h, Submodule.mem_bot] at this
    rw [Submodule.mem_bot]
    exact YangN3Teil3.emb_injective (by rw [this, map_zero])
  have hB := YangN3Teil3.lemma_B alg h1 h2 _ hS'
  have hdimS : finrank K ((YangN3Teil3.Ssub alg).map YangN3Teil3.emb) =
      finrank K (YangN3Teil3.Ssub alg) :=
    ((Submodule.equivMapOfInjective _ YangN3Teil3.emb_injective _).finrank_eq).symm
  have hle : ((YangN3Teil3.Ssub alg).map YangN3Teil3.emb).map (YangN3Teil3.f alg 0) ⊔
      ((YangN3Teil3.Ssub alg).map YangN3Teil3.emb).map (YangN3Teil3.f alg 1) ⊔
      ((YangN3Teil3.Ssub alg).map YangN3Teil3.emb).map (YangN3Teil3.f alg 2) ≤
        (YangN3Teil3.N alg).map (YangN3Teil3.φ alg 0) := by
    simp only [← Submodule.map_comp]
    refine sup_le (sup_le ?_ ?_) ?_
    · exact Submodule.map_mono (fun x hx => hx.1.1)
    · rintro _ ⟨x, hx, rfl⟩; exact hx.1.2
    · rintro _ ⟨x, hx, rfl⟩; exact hx.2
  have hN : finrank K ((YangN3Teil3.N alg).map (YangN3Teil3.φ alg 0)) =
      finrank K (YangN3Teil3.N alg) :=
    ((Submodule.equivMapOfInjective _ (YangN3Teil3.φ0_injective alg h1) _).finrank_eq).symm
  have := Submodule.finrank_mono hle
  omega

/-- **G-01** (K-19). For an algorithm of length 34 for `⟨3,2,7⟩` over any field with (SN1) and
(SN2): `dim Q = 6`, `rk L = 6`, `rk H = 4`, `dim N = 3`, `dim Ŝ = 1` (so `Δ = 2`). -/
theorem restfall (alg : BilinearAlgorithm K 3 2 7 34) (h1 : YangN3Teil3.SN1 alg)
    (h2 : YangN3Teil3.SN2 alg) :
    finrank K (YangN3Teil3.Kbar alg) = 6 ∧
      finrank K (LinearMap.range (YangN3Teil3.L alg)) = 6 ∧
      finrank K (LinearMap.range (YangN3Teil3.H alg)) = 4 ∧
      finrank K (YangN3Teil3.N alg) = 3 ∧
      finrank K (YangN3Teil3.Ssub alg) = 1 := by
  have hq := YangN3Teil3.finrank_Kbar alg h1
  have hLq := YangN3Teil3.rank_L_le_q alg
  have hG := YangN3Teil3.ineq_G alg h1
  have hI := YangN3Teil3.lemma_I alg h1 h2
  have hH := YangN3Teil3.lemma_H alg h1
  have hNH := LinearMap.finrank_range_add_finrank_ker (YangN3Teil3.H alg)
  rw [Module.finrank_fin_fun] at hNH
  have hNk : finrank K (YangN3Teil3.N alg) =
      finrank K (LinearMap.ker (YangN3Teil3.H alg)) := rfl
  have hSN : finrank K (YangN3Teil3.Ssub alg) = 0 ∨
      finrank K (YangN3Teil3.Ssub alg) + 2 ≤ finrank K (YangN3Teil3.N alg) := by
    by_cases hS : YangN3Teil3.Ssub alg = ⊥
    · left; rw [hS, finrank_bot]
    · right; exact restfall_Ssub_add_two_le alg h1 h2 hS
  -- dim Q = 6, rk L ≤ 6, hence rk H ≤ 4 by (G) and dim N ≥ 3; so `min 2 (dim N) = 2`
  have hN3 : 2 ≤ finrank K (YangN3Teil3.N alg) := by omega
  rw [min_eq_left hN3] at hI
  refine ⟨by omega, by omega, by omega, by omega, by omega⟩

end K327
end YangBounds
