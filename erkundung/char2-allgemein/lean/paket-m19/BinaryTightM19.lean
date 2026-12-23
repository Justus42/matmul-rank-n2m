module

public import YangBounds.BinaryProfileM19

@[expose] public section

/-! # The tight profile at `m = 19`: the dimension connection

Prose sources: `erkundung/char2-allgemein/chatgpt-m19-f2-kopplungspreis-abschluss.md`, §2.1;
`erkundung/char2-allgemein/opus-gegenlesung-m19-abschluss.md`, 1.2, steps 1 and 4.

In the binary moving frame with `g = d = 0` and `dim S = 6n` (the tight case):

* `six_n_le_HP2`: the budget inside `six_n_le_S`, `6n ≤ dim HP₂` at `d = 0`.
* `tight_quadratic`: `HP₂ = S`, and the quadratic evaluation `H ⊗ P₂ → S` is injective.
* `tight_linear`: the linear evaluation `H ⊗ P₁ → HP₁` is injective, `dim HP₁ = 3n`,
  `HP₁ ⊆ J`; so `dim J − dim HP₁ = m − 3n`.
* `tight_omega`: `|Ω| = dim J³₀ = 3m − dim S`, `Θ(J³₀) = F^Ω` and `K″ = S ⊕ F^Ω`.
* `tight_m19`: at `m = 19`, `r = 93` with the profile of `profile_m19`: `dim HP₁ = 18`,
  `dim J = 19`, `|Ω| = 21`, `|Y| = 72`. -/

noncomputable section

namespace YangBounds.Slope.Binary

open S4BedingterAusschluss K327 Fam Module
open Brent

universe u

section Tight

variable {k : Type u} [Field k] {m r : ℕ}
variable {alg : BilinearAlgorithm k 3 2 m r}
variable {M : BilinearAlgorithm (RatFunc k) 3 2 m r}

local notation "F" => RatFunc k
local notation "V" => (Fin r → RatFunc k)
local notation "S" => subP1 M (Jspace M)
local notation "H" => S8.f0N M

/-- `6n ≤ dim HP₂` at zero defect: the budget of `six_n_le_S` before `HP₂ ⊆ S`. -/
theorem six_n_le_HP2 (hm : Moves alg M) (hs : Scaled M) (hf : FiberProp M) (hd : d M = 0)
    (hTwo : (2 : F) = 0) (hw : FrobWitness M) :
    6 * n M ≤ (finrank F (HP2 M) : ℤ) := by
  have hu := zero_d_brentU hm hs hf hd
  have hq := zero_d_brentQ hm hs hf hd
  let : Infinite F := infinite_ratFunc k
  obtain ⟨t, hgood⟩ := exists_good_direction M (k := F) hs
  obtain ⟨hb, hE, hY⟩ := zero_brent_quadratic_budgets M hs hu hq _ hgood.1
  have hQ := quadratic_budget_two hm hs hTwo
  have hD : DEprime M = ⊥ := by
    rw [eq_bot_iff]
    intro f hf'
    have hDE : f ∈ DE M := hf'.1
    have hDH : f ∈ DH M := DE_le_DH hDE
    rwa [DH_eq_bot hs hw] at hDH
  rw [hb, hE, hY, hD, finrank_bot, finrank_bot] at hQ
  push_cast at hQ
  linarith

/-- The evaluation formula of `quadraticEval`. -/
theorem quadraticEval_apply' {A : Type u} [AddCommMonoid A] [Module F A]
    (incl : A →ₗ[F] V) (x : Fin 6 → A) :
    quadraticEval M incl x = ∑ i, quadWeight M i * incl (x i) := by
  simp [quadraticEval, LinearMap.sum_apply]

theorem finrank_six_H : finrank F (Fin 6 → H) = 6 * finrank F H := by
  rw [Module.finrank_pi_fintype]
  simp

/-- **Tight quadratic evaluation.** At `d = 0` with `dim S = 6n`: `HP₂ = S`, and the
quadratic evaluation `H ⊗ P₂ → S` is injective. -/
theorem tight_quadratic (hm : Moves alg M) (hs : Scaled M) (hf : FiberProp M) (hd : d M = 0)
    (hTwo : (2 : F) = 0) (hw : FrobWitness M) (hS : (finrank F S : ℤ) = 6 * n M) :
    HP2 M = S ∧ Function.Injective (quadraticEval M (S8.f0N M).subtype) := by
  have h6 := six_n_le_HP2 hm hs hf hd hTwo hw
  have hle := HP2_le_S M hs
  have hSle := Submodule.finrank_mono hle
  have hrn := LinearMap.finrank_range_add_finrank_ker (quadraticEval M (S8.f0N M).subtype)
  rw [finrank_six_H] at hrn
  change finrank F (HP2 M) + _ = _ at hrn
  have hn : n M = (finrank F H : ℤ) := rfl
  have hker : finrank F (LinearMap.ker (quadraticEval M (S8.f0N M).subtype)) = 0 := by
    omega
  refine ⟨Submodule.eq_of_le_of_finrank_eq hle (by omega), ?_⟩
  rw [← LinearMap.ker_eq_bot]
  exact Submodule.finrank_eq_zero.mp hker

/-- `x ↦ (x₀, x₁, x₂, 0, 0, 0)`: linear forms as quadratic forms times `X₀`. -/
def linLift : (Fin 3 → H) →ₗ[F] (Fin 6 → H) :=
  LinearMap.pi fun i : Fin 6 =>
    if h : i.val < 3 then LinearMap.proj (⟨i.val, h⟩ : Fin 3) else 0

/-- The linear evaluation `H ⊗ P₁ → V`, `x ↦ x₀ + a₁x₁ + a₂x₂`. -/
def linEval : (Fin 3 → H) →ₗ[F] V := (quadraticEval M (S8.f0N M).subtype).comp linLift

theorem linEval_apply (x : Fin 3 → H) :
    linEval x = (x 0 : V) + aVec M 1 * (x 1 : V) + aVec M 2 * (x 2 : V) := by
  simp only [linEval, LinearMap.comp_apply, quadraticEval_apply', Fin.sum_univ_six, linLift,
    LinearMap.pi_apply]
  simp [quadWeight]

theorem linLift_injective : Function.Injective (linLift (M := M)) := by
  intro x y hxy
  funext i
  have := congrFun hxy ⟨i.val, by omega⟩
  simpa [linLift, LinearMap.pi_apply] using this

theorem linEval_mem (x : Fin 3 → H) : linEval x ∈ subP1 M H := by
  rw [linEval_apply]
  refine Submodule.add_mem _ (Submodule.add_mem _ ?_ ?_) ?_
  · exact Submodule.mem_sup_left (Submodule.mem_sup_left (x 0).2)
  · exact Submodule.mem_sup_left (Submodule.mem_sup_right ⟨_, (x 1).2, rfl⟩)
  · exact Submodule.mem_sup_right ⟨_, (x 2).2, rfl⟩

theorem subP1_H_le_J (hs : Scaled M) : subP1 M H ≤ Jspace M := by
  refine sup_le (sup_le ?_ ?_) ?_
  · intro v hv
    simpa [decomp_aVec_zero M hs] using a_mul_H_mem_J M hs 0 ⟨v, hv⟩
  · rintro _ ⟨v, hv, rfl⟩
    exact a_mul_H_mem_J M hs 1 ⟨v, hv⟩
  · rintro _ ⟨v, hv, rfl⟩
    exact a_mul_H_mem_J M hs 2 ⟨v, hv⟩

theorem finrank_subP1_le : finrank F (subP1 M H) ≤ 3 * finrank F H := by
  have h1 := Submodule.finrank_add_le_finrank_add_finrank
    (S8.f0N M ⊔ (S8.f0N M).map (LinearMap.mulLeft F (aVec M 1)))
    ((S8.f0N M).map (LinearMap.mulLeft F (aVec M 2)))
  have h2 := Submodule.finrank_add_le_finrank_add_finrank (S8.f0N M)
    ((S8.f0N M).map (LinearMap.mulLeft F (aVec M 1)))
  have h3 := Submodule.finrank_map_le (LinearMap.mulLeft F (aVec M 1)) (S8.f0N M)
  have h4 := Submodule.finrank_map_le (LinearMap.mulLeft F (aVec M 2)) (S8.f0N M)
  change finrank F ↥(S8.f0N M ⊔ _ ⊔ _) ≤ _
  omega

/-- **Tight linear evaluation.** In the tight case the linear evaluation is injective,
`dim HP₁ = 3n` and `HP₁ ⊆ J`. -/
theorem tight_linear (hm : Moves alg M) (hs : Scaled M) (hf : FiberProp M) (hd : d M = 0)
    (hTwo : (2 : F) = 0) (hw : FrobWitness M) (hS : (finrank F S : ℤ) = 6 * n M) :
    Function.Injective (linEval (M := M)) ∧ (finrank F (subP1 M H) : ℤ) = 3 * n M ∧
      subP1 M H ≤ Jspace M ∧ (finrank F (Jspace M) : ℤ) - finrank F (subP1 M H) = m - 3 * n M := by
  have hinj : Function.Injective (linEval (M := M)) :=
    (tight_quadratic hm hs hf hd hTwo hw hS).2.comp linLift_injective
  have hrange : LinearMap.range (linEval (M := M)) ≤ subP1 M H := by
    rintro _ ⟨x, rfl⟩
    exact linEval_mem x
  have hr := LinearMap.finrank_range_of_inj hinj
  have hmono := Submodule.finrank_mono hrange
  have hdom : finrank F (Fin 3 → H) = 3 * finrank F H := by
    rw [Module.finrank_pi_fintype]
    simp
  have hup := finrank_subP1_le (M := M)
  have hJ : finrank F (Jspace M) = m := S8.finrank_Jspace M
  have hn : n M = (finrank F H : ℤ) := rfl
  refine ⟨hinj, by omega, subP1_H_le_J hs, by omega⟩

/-- On `Y` the vectors `c₁, c₂` vanish, and every index outside `Ω` lies in `Y`. -/
theorem c_zero_off_Omega (hs : Scaled M) {t : Fin r} (ht : t ∉ Om M) (i : Fin 2) :
    cVec M i.succ t = 0 := by
  have hY : (coeffMat (M.alpha t)).rank = 1 := by
    rcases (scaled_basics_gen M hs).2.2.2.1 t with h | h
    · exact h
    · exact (ht (Finset.mem_filter.mpr ⟨Finset.mem_univ _, h⟩)).elim
  obtain ⟨h₁, h₂⟩ := ((scaled_basics_gen M hs).2.2.2.2 t).mp hY
  fin_cases i
  · exact h₁
  · exact h₂

/-- `Θ(J³₀) ⊆ F^Ω`. -/
theorem theta_J30_le_KOn (hs : Scaled M) : (J30 M).map (Theta M) ≤ KOn (Om M) := by
  rintro _ ⟨j, hj, rfl⟩ t ht
  rw [(decomp_gen M hs).2.2.1 j hj]
  have h1 : cVec M 1 t = 0 := c_zero_off_Omega hs ht 0
  have h2 : cVec M 2 t = 0 := c_zero_off_Omega hs ht 1
  simp [Pi.add_apply, Pi.mul_apply, h1, h2]

theorem finrank_theta_J30 (hs : Scaled M) :
    finrank F ((J30 M).map (Theta M)) = finrank F (J30 M) := by
  have hinj : Function.Injective ((Theta M).domRestrict (J30 M)) := by
    intro x y hxy
    exact Subtype.ext ((decomp_gen M hs).2.2.2.1 x.2 y.2 hxy)
  rw [← LinearMap.range_domRestrict, LinearMap.finrank_range_of_inj hinj]

/-- **Tight Ω.** At `g = d = 0` with `u_S = 0` and `q = 0`: `|Ω| = dim J³₀ = 3m − dim S`,
`Θ(J³₀) = F^Ω`, `S ∩ F^Ω = 0` and `K″ = S ⊔ F^Ω`. -/
theorem tight_omega (hm : Moves alg M) (hs : Scaled M) (hg : g M = 0) (hd : d M = 0) :
    (Om M).card = finrank F (J30 M) ∧ (Om M).card + finrank F S = 3 * m ∧
      (J30 M).map (Theta M) = KOn (Om M) ∧ Disjoint S (KOn (Om M)) ∧
      Kpp M = S ⊔ KOn (Om M) := by
  -- `q = 0`: `F^Ω ⊆ K″`
  have hq := qOm_le hs
  have hq0 : qOm M = 0 := by omega
  have hOmKpp : KOn (Om M) ≤ Kpp M := by
    intro v hv
    have hmap : (KOn (Om M)).map (P M) = ⊥ := Submodule.finrank_eq_zero.mp hq0
    have hv' : P M v ∈ (KOn (Om M)).map (P M) := ⟨v, hv, rfl⟩
    rw [hmap, Submodule.mem_bot] at hv'
    exact (Submodule.Quotient.mk_eq_zero _).mp hv'
  -- `u_S = 0`: `S ∩ F^Ω = 0`
  have hu := uS_add_nu_le hm hs (direction 0)
  have hu0 : uS M = 0 := by
    have : (0 : ℤ) ≤ nu M (direction 0) := Nat.cast_nonneg _
    omega
  have hSK := (syzygy_dimension M hs).1
  have hdisj : Disjoint S (KOn (Om M)) := by
    rw [disjoint_iff, eq_bot_iff]
    intro v hv
    have hU : v ∈ USp M := ⟨hv.1, hSK hv.1, hv.2⟩
    have hbot : USp M = ⊥ := Submodule.finrank_eq_zero.mp hu0
    rw [hbot] at hU
    exact hU
  -- dimensions
  have hgS : finrank F (Kprime M) = finrank F S := by
    have h := hg
    unfold g at h
    change (finrank F (Kprime M) : ℤ) - finrank F S = 0 at h
    omega
  have hdK : finrank F (Kpp M) = finrank F (Kprime M) + finrank F (J30 M) := by
    have := hd
    unfold d at this
    omega
  have hKeq : Kprime M = S := (Submodule.eq_of_le_of_finrank_eq hSK hgS.symm).symm
  have h3m := (decomp_gen M hs).2.2.2.2.2.1 hKeq
  have hKppK : Kprime M ≤ Kpp M := le_sup_left.trans le_sup_left
  have hsup : S ⊔ KOn (Om M) ≤ Kpp M := sup_le (hSK.trans hKppK) hOmKpp
  have hsupDim := Submodule.finrank_sup_add_finrank_inf_eq S (KOn (Om M))
  rw [disjoint_iff.mp hdisj, finrank_bot, finrank_KOn] at hsupDim
  have hsupLe := Submodule.finrank_mono hsup
  have hTh := finrank_theta_J30 hs
  have hThLe := Submodule.finrank_mono (theta_J30_le_KOn hs)
  rw [finrank_KOn] at hThLe
  have hcard : (Om M).card = finrank F (J30 M) := by omega
  refine ⟨hcard, by rw [← hKeq]; omega, ?_, hdisj, ?_⟩
  · exact Submodule.eq_of_le_of_finrank_eq (theta_J30_le_KOn hs)
      (by rw [hTh, finrank_KOn]; omega)
  · exact (Submodule.eq_of_le_of_finrank_eq hsup (by omega)).symm

/-- `|Y| + |Ω| = r` in a scaled algorithm. -/
theorem card_Y_add_card_Om (hs : Scaled M) : (Yset M).card + (Om M).card = r := by
  classical
  have hY : Yset M = Finset.univ.filter fun t => ¬ (coeffMat (M.alpha t)).rank = 2 := by
    ext t
    simp only [Yset, Finset.mem_filter, Finset.mem_univ, true_and]
    rcases (scaled_basics_gen M hs).2.2.2.1 t with h | h <;> simp [h]
  rw [hY, Om, add_comm, Finset.card_filter_add_card_filter_not, Finset.card_univ,
    Fintype.card_fin]

end Tight

section M19

variable {K : Type u} [Field K]

/-- **The dimension connection at `m = 19`.** Every binary algorithm for `⟨3,2,19⟩` of length
`≤ 93` gives a moving frame of length `93` with the profile of `profile_m19` in which,
moreover, `HP₂ = S` with injective quadratic evaluation, `dim HP₁ = 18`, `HP₁ ⊆ J`,
`dim J = 19`, `|Ω| = dim J³₀ = 21`, `|Y| = 72`, `Θ(J³₀) = F^Ω` and `K″ = S ⊕ F^Ω`. -/
theorem tight_m19 (hTwo : (2 : K) = 0) {r : ℕ} (hr : r ≤ 93)
    (alg0 : BilinearAlgorithm K 3 2 19 r) (hbin : BinaryCoeffs alg0) :
    ∃ (alg : BilinearAlgorithm (RatFunc K) 3 2 19 93)
      (M : BilinearAlgorithm (RatFunc (RatFunc K)) 3 2 19 93),
      BinaryFrame alg ∧ Moves alg M ∧ Scaled M ∧ FiberProp M ∧ V0 M = ⊥ ∧
      g M = 0 ∧ d M = 0 ∧ e M = 0 ∧ hStar M = 3 ∧ n M = 6 ∧
      finrank (RatFunc (RatFunc K)) (subP1 M (Jspace M)) = 36 ∧
      HP2 M = subP1 M (Jspace M) ∧ Function.Injective (quadraticEval M (S8.f0N M).subtype) ∧
      Function.Injective (linEval (M := M)) ∧
      finrank (RatFunc (RatFunc K)) (subP1 M (S8.f0N M)) = 18 ∧
      subP1 M (S8.f0N M) ≤ Jspace M ∧ finrank (RatFunc (RatFunc K)) (Jspace M) = 19 ∧
      (Om M).card = 21 ∧ finrank (RatFunc (RatFunc K)) (J30 M) = 21 ∧ (Yset M).card = 72 ∧
      (J30 M).map (Theta M) = KOn (Om M) ∧ Disjoint (subP1 M (Jspace M)) (KOn (Om M)) ∧
      Kpp M = subP1 M (Jspace M) ⊔ KOn (Om M) := by
  obtain ⟨alg, M, hb, hm, hs, hf, hV0, hg, hd, he, hh, hn, hS⟩ := profile_m19 hTwo hr alg0 hbin
  have hTwo' : (2 : RatFunc (RatFunc K)) = 0 := two_eq_zero_ratFunc (two_eq_zero_ratFunc hTwo)
  have hw := frobWitness_of_moves hTwo' hb hm
  have hS' : (finrank (RatFunc (RatFunc K)) (subP1 M (Jspace M)) : ℤ) = 6 * n M := by
    rw [hS, hn]; norm_num
  obtain ⟨hHP2, hquad⟩ := tight_quadratic hm hs hf hd hTwo' hw hS'
  obtain ⟨hlin, hHP1, hHP1J, -⟩ := tight_linear hm hs hf hd hTwo' hw hS'
  obtain ⟨hcard, h3m, hTheta, hdisj, hKpp⟩ := tight_omega hm hs hg hd
  have hYO := card_Y_add_card_Om hs
  have hJ : finrank (RatFunc (RatFunc K)) (Jspace M) = 19 := S8.finrank_Jspace M
  refine ⟨alg, M, hb, hm, hs, hf, hV0, hg, hd, he, hh, hn, hS, hHP2, hquad, hlin, ?_, hHP1J, hJ,
    ?_, ?_, ?_, hTheta, hdisj, hKpp⟩
  · rw [hn] at hHP1; omega
  · omega
  · omega
  · omega

end M19

#print axioms six_n_le_HP2
#print axioms tight_quadratic
#print axioms tight_linear
#print axioms tight_omega
#print axioms card_Y_add_card_Om
#print axioms tight_m19

end YangBounds.Slope.Binary
