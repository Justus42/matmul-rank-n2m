module

public import YangBounds.SlopeQuadraticReturn

@[expose] public section

/-! The second error in characteristic two and the cost of its image modulo H. -/

noncomputable section

namespace YangBounds.Slope.Brent

open S4BedingterAusschluss K327 Fam Fam3 Module

universe u

variable {k : Type u} [Field k] {m r : ℕ}
variable {alg : BilinearAlgorithm k 3 2 m r} {M : BilinearAlgorithm (RatFunc k) 3 2 m r}

local notation "F" => RatFunc k
local notation "V" => (Fin r → F)
local notation "H" => S8.f0N

/-- On D₀ the diagonal relation removes the contribution from b₀. -/
theorem wD0_eq_c (hm : Moves alg M) (hTwo : (2 : F) = 0) (f : D0 M) :
    wD0 M f = cVec M 1 * cVec M 1 * (f.1 1 : V) + cVec M 2 * cVec M 2 * (f.1 2 : V) := by
  funext t
  rw [wD0_apply]
  simp only [Pi.add_apply, Pi.mul_apply]
  by_cases ht : t ∈ Om M
  · rw [w_omega hm hTwo f.2 _ ht]
    have hd := (mem_DE.mp (DEprime_le_DE (mem_D0.mp f.2).1)).1
    rw [diagEval_apply] at hd
    have he := congrFun hd t
    simp only [Pi.add_apply, Pi.mul_apply, Pi.zero_apply] at he
    have hc (i : Fin 3) : cVec M i t = bVec M i t - aVec M i t * bVec M 0 t := rfl
    rw [hc 1, hc 2]
    linear_combination (bVec M 0 t)^2 * he +
      (bVec M 0 t * (aVec M 1 t * (bVec M 1 t - aVec M 1 t * bVec M 0 t) * (f.1 1 : V) t +
        aVec M 2 t * (bVec M 2 t - aVec M 2 t * bVec M 0 t) * (f.1 2 : V) t)) * hTwo
  · have hy := mem_Y_of_not_mem_Om hm ht
    rw [w_Y hm hTwo f.2 _ hy, c_eq_zero_of_mem_Y hm hy 1, c_eq_zero_of_mem_Y hm hy 2]
    simp

/-- A second return condition, using the last coordinate. -/
def retW2 (P : Submodule F V) : Submodule F V :=
  P ⊓ (V0 M).comap (LinearMap.mulLeft F (aVec M 2))

theorem cost_v_two (P : Submodule F V) (hP : P ≤ V0 M) :
    (finrank F ↥P : ℤ) ≤ finrank F ↥(retW2 (M := M) P) + v M := by
  let φ := (V0 M).mkQ ∘ₗ LinearMap.mulLeft F (aVec M 2)
  have h := YangN3Teil3.finrank_map_add_finrank_inf_ker φ P
  have hker : P ⊓ LinearMap.ker φ = retW2 (M := M) P := by
    simp only [retW2, φ, LinearMap.ker_comp, Submodule.ker_mkQ]
  have hmap : P.map φ ≤ (H M).map (V0 M).mkQ := by
    rintro _ ⟨x, hx, rfl⟩
    exact ⟨_, (hP hx).2, rfl⟩
  have h2 := Submodule.finrank_mono hmap
  have h3 := YangN3Teil3.finrank_map_mkQ_add (H M) (V0 M) V0_le_H
  rw [hker] at h
  simp only [v, n, s]
  omega

/-- A return subspace in the kernel bounds the dimension of a square image modulo H. -/
private theorem square_cost (i : Fin 3) (P : Submodule F V)
    (hP : P ≤ E0V M) (hret : ∀ x ∈ P, aVec M i * aVec M i * x ∈ H M)
    (hc : (finrank F ↥(E0V M ⊓ V0 M) : ℤ) ≤ finrank F ↥P + v M) :
    (finrank F ↥(((E0V M).map (LinearMap.mulLeft F (aVec M i * aVec M i))).map
      (H M).mkQ) : ℤ) ≤ alphaE M + v M := by
  rw [← Submodule.map_comp]
  set φ := (H M).mkQ ∘ₗ LinearMap.mulLeft F (aVec M i * aVec M i)
  have h := YangN3Teil3.finrank_map_add_finrank_inf_ker φ (E0V M)
  have hle : P ≤ E0V M ⊓ LinearMap.ker φ := by
    refine le_inf hP ?_
    intro x hx
    rw [LinearMap.mem_ker, LinearMap.comp_apply, LinearMap.mulLeft_apply, Submodule.mkQ_apply,
      Submodule.Quotient.mk_eq_zero]
    exact hret x hx
  have hdim := Submodule.finrank_mono hle
  have ha := alphaE_add (M := M)
  change (finrank F ↥((E0V M).map φ) : ℤ) ≤ _
  omega

theorem finrank_Q0V_mod_H :
    (finrank F ↥((Q0V M).map (H M).mkQ) : ℤ) ≤ 2 * alphaE M + 2 * v M := by
  have h0 : (E0V M).map (H M).mkQ = ⊥ := by
    rw [eq_bot_iff, Submodule.map_le_iff_le_comap, Submodule.comap_bot, Submodule.ker_mkQ]
    exact E0V_le_H
  rw [Q0V, Submodule.map_sup, Submodule.map_sup, h0, bot_sup_eq]
  have h1 := square_cost (M := M) 1 (Fret (M := M)) (inf_le_left.trans inf_le_left)
    (fun x hx => by
      rw [mul_assoc]
      exact a_mul_mem_H_of_mem_V0 (show aVec M 1 * x ∈ V0 M from hx.2)) Fret_cost
  have h2 := square_cost (M := M) 2 (retW2 (M := M) (E0V M ⊓ V0 M))
    (inf_le_left.trans inf_le_left) (fun x hx => by
      rw [mul_assoc]
      exact (show aVec M 2 * x ∈ V0 M from hx.2).2) (cost_v_two _ inf_le_right)
  have h3 := Submodule.finrank_add_le_finrank_add_finrank
    (((E0V M).map (LinearMap.mulLeft F (aVec M 1 * aVec M 1))).map (H M).mkQ)
    (((E0V M).map (LinearMap.mulLeft F (aVec M 2 * aVec M 2))).map (H M).mkQ)
  omega

theorem finrank_Mw_le (hm : Moves alg M) (hTwo : (2 : F) = 0) :
    (finrank F ↥(Mw M) : ℤ) ≤ finrank F ↥(Mw M ⊓ H M) + 2 * alphaE M + 2 * v M := by
  have h := YangN3Teil3.finrank_map_add_finrank_inf_ker (H M).mkQ (Mw M)
  rw [Submodule.ker_mkQ] at h
  have hle : (Mw M).map (H M).mkQ ≤ (Q0V M).map (H M).mkQ :=
    Submodule.map_mono (Mw_le_Q0V hm hTwo)
  have hdim := Submodule.finrank_mono hle
  have hcost := finrank_Q0V_mod_H (M := M)
  omega

theorem finrank_Mw_le_six_v (hm : Moves alg M) (hTwo : (2 : F) = 0) :
    (finrank F ↥(Mw M) : ℤ) ≤ 6 * v M := by
  have h := finrank_Mw_le hm hTwo
  have h2 := H2_of_moves hm hTwo
  have ha := alphaE_le_v (M := M)
  omega

end YangBounds.Slope.Brent
