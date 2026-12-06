module

public import YangBounds.SlopeSixteen

@[expose] public section

/-! # `C16` in characteristic 2: the open budget inequalities and the branch list for `B = 3`

Prose sources: `erkundung/char2-allgemein/chatgpt-restprofile-15-16.md`, (4), (21), §3.1 and
§4.1, and `erkundung/char2-allgemein/chatgpt-c16.md`, §4 and §5.

* (4)/(12) `ν + σ ≤ g + 2d` for a direction with `c_λ ≠ 0` on `Ω`, and the sharper
  `ν + σ ≤ g + d + q` for every direction (`nuL_add_sigL_le`, `nuL_add_sigL_le_q`).
* §3.1 `R ≤ a_U + ν` for every direction; in particular `R = 1` and `a_U = 0` force `ν ≥ 1`
  (`rE_le_aU_add_nuL`, `nu_pos_of_rE_aU`).
* (4)/(21) The inequalities with `p = dim P(b₀W_λ)`: `σ ≤ d + p`, `p ≤ q`, `p ≤ σ`,
  `σ + a_U − u ≤ σ − p ≤ a_U` and `p ≤ u − a_U` (`sigL_le_d_add_pL`, `pL_le_qDim`,
  `pL_le_sigL`, `sigL_sub_pL_le_aU`, `sigL_add_aU_le`, `pL_add_aU_le_uDim`).

All statements hold over every field `k`, in the moving frame over `RatFunc k`; none uses an
assumption on the characteristic. -/

noncomputable section

namespace YangBounds.Slope.Brent

open S4BedingterAusschluss K327 Fam Fam3 Module
open R328 (cLam lVec)

universe v

section Budgets

variable {k : Type v} [Field k] {m r : ℕ}
variable {alg : BilinearAlgorithm k 3 2 m r}
variable {M : BilinearAlgorithm (RatFunc k) 3 2 m r}

local notation "F" => RatFunc k
local notation "V" => (Fin r → F)
local notation "H" => S8.f0N

/-- `ν` of Paket 3 and `ν` of Paket 16 agree. -/
theorem nu_eq_nuL (l : Fin 2 → F) : nu M l = nuL M l := by
  unfold nu nuL
  rw [LinearMap.range_comp]

/-- (4)/(12): `ν + σ ≤ g + 2d` for a direction with `c_λ ≠ 0` on `Ω` (from `nu_add_sigma_le`,
Paket 14). -/
theorem nuL_add_sigL_le (hm : Moves alg M) (hs : Scaled M) (l : Fin 2 → F)
    (hnz : ∀ t ∈ Om M, cLam M l t ≠ 0) :
    (nuL M l : ℤ) + sigL M l ≤ g M + 2 * d M := by
  have h := nu_add_sigma_le hm hs l hnz
  rw [nu_eq_nuL] at h
  exact h

/-- The sharper form for every direction: `ν + σ ≤ ℓ + u = g + d + q`. -/
theorem nuL_add_sigL_le_q (hs : Scaled M) (l : Fin 2 → F) :
    (nuL M l : ℤ) + sigL M l ≤ g M + d M + qDim M := by
  have h1 := nu_le_ell M hs l
  have h2 := sig_le_u M hs l
  have h3 := ell_eq M hs
  omega

/-- §3.1: `R ≤ a_U + ν` for every direction. The first errors on `E` lie in `A` (Paket 14);
the part of them that vanishes on `Y` lies in `A ∩ U`, the rest is seen by `ν`. -/
theorem rE_le_aU_add_nuL (hm : Moves alg M) (hs : Scaled M) (l : Fin 2 → F) :
    rE M l ≤ aU M + nuL M l := by
  set X := LinearMap.range (uOnHE M l)
  have hr := YangN3Teil3.finrank_map_add_finrank_inf_ker (onSet (K := F) (Yset M)) X
  rw [inf_ker_onSet_Y M hs] at hr
  have hA := uOnHE_range_le_A hm hs l
  have h1 : X ⊓ KOn (Om M) ≤ Asp M ⊓ R328.Usp M := by
    rintro x ⟨hx, hO⟩
    have hx' := hA hx
    exact ⟨hx', (Submodule.mem_inf.mp (Submodule.mem_inf.mp hx').2).1, hO⟩
  have h2 : X.map (onSet (Yset M)) ≤ (LinearMap.range (directionalU M l)).map (onSet (Yset M)) := by
    rintro _ ⟨_, ⟨h, rfl⟩, rfl⟩
    exact ⟨_, ⟨_, rfl⟩, rfl⟩
  have i1 := Submodule.finrank_mono h1
  have i2 := Submodule.finrank_mono h2
  show finrank F X ≤ aU M + nuL M l
  unfold aU nuL
  omega

/-- §3.1: `R = 1` and `a_U = 0` force `ν ≥ 1`. -/
theorem nu_pos_of_rE_aU (hm : Moves alg M) (hs : Scaled M) (l : Fin 2 → F)
    (hR : rE M l = 1) (haU : aU M = 0) : 1 ≤ nuL M l := by
  have := rE_le_aU_add_nuL hm hs l
  omega

/-- `p = dim P(b₀W_λ)`. -/
def pL (M : BilinearAlgorithm F 3 2 m r) (l : Fin 2 → F) : ℕ :=
  finrank F (image M (bVec M 0) (WLam M l))

theorem WLam_le (hm : Moves alg M) (hs : Scaled M) (l : Fin 2 → F) :
    WLam M l ≤ subP1 M (S4BedingterAusschluss.Jspace M) ⊓ R328.Usp M :=
  directional_second_mem hm hs l

/-- (4): `σ ≤ d + p`. -/
theorem sigL_le_d_add_pL (hm : Moves alg M) (hs : Scaled M) (l : Fin 2 → F) :
    (sigL M l : ℤ) ≤ d M + pL M l := by
  have h := projected_error_budget' M hs (WLam M l) ((WLam_le hm hs l).trans inf_le_left)
    (image M (bVec M 0) (WLam M l)) le_rfl
  unfold sigL pL
  omega

/-- (4): `p ≤ q`. -/
theorem pL_le_qDim (hm : Moves alg M) (hs : Scaled M) (l : Fin 2 → F) : pL M l ≤ qDim M :=
  Submodule.finrank_mono (b0_image_Usp_le M _ ((WLam_le hm hs l).trans inf_le_right))

/-- (4): `p ≤ σ`. -/
theorem pL_le_sigL (l : Fin 2 → F) : pL M l ≤ sigL M l :=
  Submodule.finrank_map_le _ _

/-- The kernel of `x ↦ P(b₀x)` on `U` lies in `L₀`. -/
theorem ker_projectedMul_le_L0 {x : V} (hx : x ∈ R328.Usp M)
    (hk : x ∈ LinearMap.ker (projectedMul M (bVec M 0))) : x ∈ L0 M := by
  refine ⟨(Submodule.mem_inf.mp hx).1, ?_⟩
  have h0 : (Kpp M).mkQ (bVec M 0 * x) = 0 := hk
  exact (Submodule.Quotient.mk_eq_zero (Kpp M)).mp h0

/-- `A ∩ U` lies in the kernel of `x ↦ P(b₀x)`. -/
theorem A_inf_U_le_ker : Asp M ⊓ R328.Usp M ≤ LinearMap.ker (projectedMul M (bVec M 0)) := by
  rintro x ⟨⟨-, -, hb⟩, -⟩
  show (Kpp M).mkQ (bVec M 0 * x) = 0
  exact (Submodule.Quotient.mk_eq_zero (Kpp M)).mpr hb

/-- (21): `σ − p ≤ a_U`; the kernel of `P∘b₀` on `W_λ` lies in `A ∩ U`. -/
theorem sigL_sub_pL_le_aU (hm : Moves alg M) (hs : Scaled M) (l : Fin 2 → F) :
    sigL M l ≤ pL M l + aU M := by
  have hr := YangN3Teil3.finrank_map_add_finrank_inf_ker (projectedMul M (bVec M 0)) (WLam M l)
  have hle : WLam M l ⊓ LinearMap.ker (projectedMul M (bVec M 0)) ≤ Asp M ⊓ R328.Usp M := by
    rintro x ⟨hx, hk⟩
    obtain ⟨hS, hU⟩ := Submodule.mem_inf.mp (WLam_le hm hs l hx)
    exact ⟨⟨hS, ker_projectedMul_le_L0 hU hk⟩, hU⟩
  have h1 := Submodule.finrank_mono hle
  change finrank F (image M (bVec M 0) (WLam M l)) + _ = _ at hr
  unfold sigL pL aU
  omega

/-- (21): `σ + a_U − u ≤ σ − p` (Grassmann on `W_λ` and `A ∩ U` inside `U`). -/
theorem sigL_add_aU_le (hm : Moves alg M) (hs : Scaled M) (l : Fin 2 → F) :
    sigL M l + aU M + pL M l ≤ uDim M + sigL M l := by
  have hr := YangN3Teil3.finrank_map_add_finrank_inf_ker (projectedMul M (bVec M 0)) (WLam M l)
  change finrank F (image M (bVec M 0) (WLam M l)) + _ = _ at hr
  have hg := Submodule.finrank_sup_add_finrank_inf_eq (WLam M l) (Asp M ⊓ R328.Usp M)
  have hsup : WLam M l ⊔ (Asp M ⊓ R328.Usp M) ≤ R328.Usp M :=
    sup_le ((WLam_le hm hs l).trans inf_le_right) inf_le_right
  have hinf : WLam M l ⊓ (Asp M ⊓ R328.Usp M) ≤
      WLam M l ⊓ LinearMap.ker (projectedMul M (bVec M 0)) :=
    inf_le_inf_left _ A_inf_U_le_ker
  have h1 := Submodule.finrank_mono hsup
  have h2 := Submodule.finrank_mono hinf
  unfold sigL pL aU uDim
  omega

/-- (21): `p ≤ u − a_U`; `P(b₀W_λ) ⊆ P(b₀U)`, and `A ∩ U` lies in the kernel on `U`. -/
theorem pL_add_aU_le_uDim (hm : Moves alg M) (hs : Scaled M) (l : Fin 2 → F) :
    pL M l + aU M ≤ uDim M := by
  have hr := YangN3Teil3.finrank_map_add_finrank_inf_ker (projectedMul M (bVec M 0))
    (R328.Usp M)
  have h1 : image M (bVec M 0) (WLam M l) ≤ (R328.Usp M).map (projectedMul M (bVec M 0)) :=
    Submodule.map_mono ((WLam_le hm hs l).trans inf_le_right)
  have h2 : Asp M ⊓ R328.Usp M ≤ R328.Usp M ⊓ LinearMap.ker (projectedMul M (bVec M 0)) :=
    le_inf inf_le_right A_inf_U_le_ker
  have i1 := Submodule.finrank_mono h1
  have i2 := Submodule.finrank_mono h2
  unfold pL aU uDim
  omega

/-- The first error is linear in the direction: `u_λ = λ₁u₁ + λ₂u₂` on `H`. -/
theorem uOnH_lin (l : Fin 2 → F) (h : H M) :
    uOnH M l h = l 0 • uOnH M (direction 0) h + l 1 • uOnH M (direction 1) h := by
  have hp : R328.piNl M l h =
      l 0 • R328.piNl M (direction 0) h + l 1 • R328.piNl M (direction 1) h := by
    rw [R328.piNl_apply, R328.piNl_apply, R328.piNl_apply, ← map_smul, ← map_smul, ← map_add]
    apply congrArg (piJ M)
    apply Subtype.ext
    change lVec M l * (h : V) =
      l 0 • (lVec M (direction 0) * (h : V)) + l 1 • (lVec M (direction 1) * (h : V))
    funext i
    simp [direction, lVec, Pi.mul_apply, Pi.add_apply, Pi.smul_apply, smul_eq_mul]
    ring
  rw [uOnH_formula', uOnH_formula', uOnH_formula', hp]
  funext i
  simp [direction, lVec, cLam, Pi.mul_apply, Pi.add_apply, Pi.sub_apply, Pi.smul_apply,
    smul_eq_mul]
  ring

/-- `R = r_E(λ) ≤ dim EE` for every direction. -/
theorem rE_le_EE (l : Fin 2 → F) : rE M l ≤ finrank F (EE M) := by
  apply Submodule.finrank_mono
  rintro _ ⟨e, rfl⟩
  change uOnH M l e.1 ∈ EE M
  rw [uOnH_lin]
  exact Submodule.add_mem _ (Submodule.smul_mem _ _ (Submodule.mem_sup_left ⟨e, rfl⟩))
    (Submodule.smul_mem _ _ (Submodule.mem_sup_right ⟨e, rfl⟩))

/-- The branch list of `B = 3` in `C16` (`(v,g,d,e,h*,n,s) = (4,0,1,0,0,7,3)`), in every
characteristic (§4.1 of `chatgpt-restprofile-15-16.md`, derived here and not assumed): there is
a good direction `λ` with `w = dim I ≤ 1`, `t = dim(V₀ ∩ E) ≤ 1`, `R ≤ 1`, `dim HP₂ ≤ 18 + 3w`,
and either the `Y`-line branch `(ν, R, u, q, σ, ε) = (1, 0, 1, 1, 1, 2)` or the branch `ν = 0`
with `(u, q, a_U) = (2, 1, 1)`, where `R = 1` forces `(a_b, ε, σ) = (1, 2, 2)` and
`dim EE = 1`. -/
theorem c16_B3_branch_any (hm : Moves alg M) (hs : Scaled M) (hg : g M = 0) (hd : d M = 1)
    (hn : n M = 7) (hsv : s M = 3) (hB : bE M = 3) :
    ∃ l : Fin 2 → F, GoodDirection M l ∧ finrank F (Isp M) ≤ 1 ∧ finrank F (Tsp M) ≤ 1 ∧
      rE M l ≤ 1 ∧ finrank F (HP2 M) ≤ 18 + 3 * finrank F (Isp M) ∧
      ((nuL M l = 1 ∧ rE M l = 0 ∧ uDim M = 1 ∧ qDim M = 1 ∧ sigL M l = 1 ∧ epsL M l = 2) ∨
       (nuL M l = 0 ∧ uDim M = 2 ∧ qDim M = 1 ∧ aU M = 1 ∧
         (rE M l = 1 → aB M = 1 ∧ epsL M l = 2 ∧ sigL M l = 2 ∧ finrank F (EE M) = 1))) := by
  let : Infinite F := infinite_ratFunc k
  obtain ⟨t, hgood⟩ := exists_good_direction M (k := F) hs
  set l : Fin 2 → F := ![1, algebraMap F F t]
  have hnz := hgood.1
  have hn' : finrank F (H M) = 7 := by
    have : n M = (finrank F (H M) : ℤ) := rfl
    omega
  have hs' : finrank F (V0 M) = 3 := by
    have : s M = (finrank F (V0 M) : ℤ) := rfl
    omega
  obtain ⟨hHP, hw⟩ := c16_HP2_le hm hn' hs'
  have hst := finrank_V0_le_T_add_bE M
  have htt := rank_filter hm hs l hgood
  have hm1 := min_le_left (d M) (min (2 * (rE M l : ℤ)) (2 * (nu M l : ℤ)))
  have hm2 := (min_le_right (d M) (min (2 * (rE M l : ℤ)) (2 * (nu M l : ℤ)))).trans
    (min_le_left _ _)
  have hm3 := (min_le_right (d M) (min (2 * (rE M l : ℤ)) (2 * (nu M l : ℤ)))).trans
    (min_le_right _ _)
  rw [nu_eq_nuL] at hm1 hm2 hm3 htt
  have hEEd := finrank_EE_le_d hm hs
  have hEER := rank_EE_le M l hgood
  have he := rank_directional_H_eq M hs l hnz
  have hle := Submodule.finrank_mono
    (LinearMap.range_comp_le_range (Submodule.inclusion (f0N_le_HLambda M l)) (directionalF M l))
  change finrank F (LinearMap.range (directionalOnH M l)) ≤ _ at hle
  have hpair := finrank_pair_eq' (directionalU M l) (directionalW M l)
  change finrank F (LinearMap.range (directionalF M l)) = _ at hpair
  have hε := moving_direction_bound hm hs l
  have hq := omega_projection_bound_of_dir M hs l hnz
  have hq' : (qDim M : ℤ) = finrank F ((KOn (Om M)).map (P M)) := rfl
  have hud := uDim_le_d_add_q M hs hg
  have hℓ := ell_eq M hs
  have hν := nu_le_ell M hs l
  have hdℓ := d_sub_aU_le_ell M hs
  have haU := aU_le_d M hs
  have hεν := eps_le_nu_add_u M hs l
  have hσu := sig_le_u M hs l
  have hνσ := nuL_add_sigL_le hm hs l hnz
  have hRA := rE_le_aU_add_nuL hm hs l
  have heps : epsilon M l = epsL M l := rfl
  have heps' : finrank F (LinearMap.range (directionalU M l)) = epsL M l := rfl
  have hsig : finrank F ((LinearMap.ker (directionalU M l)).map (directionalW M l)) = sigL M l :=
    rfl
  have hsdef : s M = (finrank F (V0 M) : ℤ) := rfl
  have hR1 : rE M l ≤ 1 := by omega
  by_cases hν0 : nuL M l = 0
  · have hY : ∀ h : H M, onSet (Yset M) (uOnH M l h) = 0 := by
      have hbot := Submodule.finrank_eq_zero.mp hν0
      intro h
      have : onSet (Yset M) (uOnH M l h) ∈
          (LinearMap.range (directionalU M l)).map (onSet (Yset M)) :=
        ⟨_, ⟨_, rfl⟩, rfl⟩
      rw [hbot] at this
      exact (Submodule.mem_bot F).mp this
    have hB2 := bE_le_U_sup_bU M hs l hnz hY
    have hsup := finrank_U_sup_bU M
    have hRa := rE_le_aB M hs l hY
    have hab := aB_le_aU M hs hg
    refine ⟨l, hgood, hw, by omega, hR1, hHP, Or.inr ⟨hν0, by omega, by omega, by omega, ?_⟩⟩
    intro hR
    have hEE1 : 1 ≤ finrank F (EE M) := by
      have : rE M l ≤ finrank F (EE M) := rE_le_EE l
      omega
    refine ⟨by omega, by omega, by omega, by omega⟩
  · refine ⟨l, hgood, hw, by omega, hR1, hHP, Or.inl ⟨by omega, by omega, by omega, by omega,
      by omega, by omega⟩⟩

end Budgets

end YangBounds.Slope.Brent

open YangBounds.Slope.Brent in
#print axioms nuL_add_sigL_le
open YangBounds.Slope.Brent in
#print axioms nuL_add_sigL_le_q
open YangBounds.Slope.Brent in
#print axioms rE_le_aU_add_nuL
open YangBounds.Slope.Brent in
#print axioms nu_pos_of_rE_aU
open YangBounds.Slope.Brent in
#print axioms sigL_le_d_add_pL
open YangBounds.Slope.Brent in
#print axioms pL_le_qDim
open YangBounds.Slope.Brent in
#print axioms pL_le_sigL
open YangBounds.Slope.Brent in
#print axioms sigL_sub_pL_le_aU
open YangBounds.Slope.Brent in
#print axioms sigL_add_aU_le
open YangBounds.Slope.Brent in
#print axioms pL_add_aU_le_uDim
open YangBounds.Slope.Brent in
#print axioms uOnH_lin
open YangBounds.Slope.Brent in
#print axioms rE_le_EE
open YangBounds.Slope.Brent in
#print axioms c16_B3_branch_any
