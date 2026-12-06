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

section GradTwo

variable {K : Type*} [Field K]

theorem quadDir_add_smul_left (q : Fin 6 → K) (p x v : Fin 3 → K) (s : K) :
    quadDir q (p + s • x) v = quadDir q p v + s * quadDir q x v := by
  simp only [quadDir, Pi.add_apply, Pi.smul_apply, smul_eq_mul]
  ring

theorem quadDir_add_smul_right (q : Fin 6 → K) (p v w : Fin 3 → K) (s : K) :
    quadDir q p (v + s • w) = quadDir q p v + s * quadDir q p w := by
  simp only [quadDir, Pi.add_apply, Pi.smul_apply, smul_eq_mul]
  ring

/-- Over an infinite field a quadratic polynomial with nonzero constant term and a linear
polynomial with nonzero slope have a common non-root. -/
theorem exists_quad_lin_ne [Infinite K] (a b c d e : K) (ha : a ≠ 0) (he : e ≠ 0) :
    ∃ s : K, a + s * b + s ^ 2 * c ≠ 0 ∧ d + s * e ≠ 0 := by
  classical
  let f : Polynomial K := Polynomial.C a + Polynomial.C b * Polynomial.X +
    Polynomial.C c * Polynomial.X ^ 2
  have hf : f ≠ 0 := by
    intro h
    have := congrArg (Polynomial.eval 0) h
    simp [f] at this
    exact ha this
  obtain ⟨s, hs⟩ := Infinite.exists_notMem_finset (f.roots.toFinset ∪ {-d / e})
  refine ⟨s, fun h => hs ?_, fun h => hs ?_⟩
  · apply Finset.mem_union_left
    rw [Multiset.mem_toFinset, Polynomial.mem_roots hf]
    simp only [Polynomial.IsRoot, f, Polynomial.eval_add, Polynomial.eval_mul,
      Polynomial.eval_C, Polynomial.eval_X, Polynomial.eval_pow]
    linear_combination h
  · apply Finset.mem_union_right
    rw [Finset.mem_singleton]
    field_simp
    linear_combination h

/-- §3.1/§5.1 of `chatgpt-c16.md`, gradient theorem in characteristic 2: if
`Q·D_vQ′ = Q′·D_vQ` at every point and `Q`, `Q′` are independent, then the polar form
`D_vQ(x)` of `Q` vanishes identically, i.e. `Q` lies in the span of `X₀², X₁², X₂²`. Proof:
choose `p` with `Q(p) ≠ 0 ≠ D(p, ·)`, put `R = Q′ − cQ` with `R(p) = 0`; on the lines
`p + s v` one gets `D_R(p, ·) = 0` and `R(v)·D(p, v) = 0`, hence `R = 0`. -/
theorem quad_gradient_two [Infinite K] (hTwo : (2 : K) = 0) {q q' : Fin 6 → K}
    (h : ∀ x v, quadForm q x * quadDir q' x v = quadForm q' x * quadDir q x v) (hq : q ≠ 0)
    (hind : ∀ c : K, q' ≠ c • q) : ∀ x v, quadDir q x v = 0 := by
  classical
  by_contra hB
  push Not at hB
  obtain ⟨x₀, v₀, hxv⟩ := hB
  obtain ⟨p₁, hp₁⟩ : ∃ p, quadForm q p ≠ 0 := by
    by_contra hc
    push Not at hc
    exact hq (quadForm_eq_zero hc)
  obtain ⟨s, hs1, hs2⟩ := exists_quad_lin_ne (quadForm q p₁) (quadDir q p₁ x₀) (quadForm q x₀)
    (quadDir q p₁ v₀) (quadDir q x₀ v₀) hp₁ hxv
  set p := p₁ + s • x₀ with hpdef
  have hp : quadForm q p ≠ 0 := by rw [hpdef, quadForm_line]; exact hs1
  have hpv : quadDir q p v₀ ≠ 0 := by rw [hpdef, quadDir_add_smul_left]; exact hs2
  set c := quadForm q' p / quadForm q p
  set R := q' - c • q with hRdef
  have hRf (x : Fin 3 → K) : quadForm R x = quadForm q' x - c * quadForm q x := by
    simp only [hRdef, quadForm, Pi.sub_apply, Pi.smul_apply, smul_eq_mul]; ring
  have hRd (x v : Fin 3 → K) : quadDir R x v = quadDir q' x v - c * quadDir q x v := by
    simp only [hRdef, quadDir, Pi.sub_apply, Pi.smul_apply, smul_eq_mul]; ring
  have hR (x v : Fin 3 → K) : quadForm q x * quadDir R x v = quadForm R x * quadDir q x v := by
    rw [hRf, hRd]
    linear_combination h x v
  have hRp : quadForm R p = 0 := by
    rw [hRf, div_mul_cancel₀ _ hp, sub_self]
  have key (v : Fin 3 → K) : quadForm R v * quadDir q p v = 0 := by
    have e (t : K) := hR (p + t • v) v
    simp only [quadForm_line, quadDir_line, hRp] at e
    have e0 := e 0
    have e1 := e 1
    have g1 : quadDir R p v = 0 := by
      have : quadForm q p * quadDir R p v = 0 := by linear_combination e0
      exact (mul_eq_zero.mp this).resolve_left hp
    rw [g1] at e1
    linear_combination (-1 : K) * e1 + (quadForm R v * (quadForm q p + quadDir q p v)) * hTwo
  have hR0 : quadForm R v₀ = 0 := (mul_eq_zero.mp (key v₀)).resolve_right hpv
  have hzero (v : Fin 3 → K) : quadForm R v = 0 := by
    set tb := -(quadDir q p v) / quadDir q p v₀
    have hne (t : K) (ht : t ≠ tb) : quadForm R (v + t • v₀) = 0 := by
      have := key (v + t • v₀)
      rw [quadDir_add_smul_right] at this
      refine (mul_eq_zero.mp this).resolve_right fun h0 => ht ?_
      show t = -(quadDir q p v) / quadDir q p v₀
      rw [eq_div_iff hpv]
      linear_combination h0
    obtain ⟨t₁, ht₁⟩ := Infinite.exists_notMem_finset ({tb} : Finset K)
    obtain ⟨t₂, ht₂⟩ := Infinite.exists_notMem_finset ({tb, t₁} : Finset K)
    simp only [Finset.mem_singleton, Finset.mem_insert, not_or] at ht₁ ht₂
    have e1 := hne t₁ ht₁
    have e2 := hne t₂ ht₂.1
    rw [quadForm_line, hR0] at e1 e2
    have ht12 : t₁ - t₂ ≠ 0 := sub_ne_zero.mpr (Ne.symm ht₂.2)
    have hD : quadDir R v v₀ = 0 := by
      have : (t₁ - t₂) * quadDir R v v₀ = 0 := by linear_combination e1 - e2
      exact (mul_eq_zero.mp this).resolve_left ht12
    linear_combination e1 - t₁ * hD
  apply hind c
  have := quadForm_eq_zero hzero
  rw [hRdef, sub_eq_zero] at this
  exact this

/-- A quadric with vanishing polar form has no mixed monomials. -/
theorem sq_coeff_of_quadDir {q : Fin 6 → K} (h : ∀ x v, quadDir q x v = 0) :
    q 1 = 0 ∧ q 2 = 0 ∧ q 4 = 0 := by
  have e1 := h ![1, 0, 0] ![0, 1, 0]
  have e2 := h ![1, 0, 0] ![0, 0, 1]
  have e4 := h ![0, 1, 0] ![0, 0, 1]
  simp [quadDir] at e1 e2 e4
  exact ⟨e1, e2, e4⟩

/-- Combinations of independent quadrics with independent coefficient vectors are
independent. -/
theorem comb_indep {Q : Fin 3 → Fin 6 → K} (hQ : LinearIndependent K Q) {a b : Fin 3 → K}
    (hb : ∀ c : K, b ≠ c • a) : ∀ c : K, (∑ i, b i • Q i) ≠ c • ∑ i, a i • Q i := by
  intro c hc
  have hlin := Fintype.linearIndependent_iff.mp hQ (b - c • a) (by
    simp only [Pi.sub_apply, Pi.smul_apply, smul_eq_mul, sub_smul, mul_smul,
      Finset.sum_sub_distrib, ← Finset.smul_sum]
    rw [hc, sub_self])
  exact hb c (funext fun i => by
    have := hlin i
    simp only [Pi.sub_apply, Pi.smul_apply, smul_eq_mul] at this
    simpa [sub_eq_zero] using this)

theorem comb_ne_zero {Q : Fin 3 → Fin 6 → K} (hQ : LinearIndependent K Q) {a : Fin 3 → K}
    (ha : a ≠ 0) : (∑ i, a i • Q i) ≠ 0 := by
  intro h0
  exact ha (funext fun i => Fintype.linearIndependent_iff.mp hQ a h0 i)

/-- From a vanishing commutator of two independent combinations, the first combination is a
sum of squares (characteristic 2). -/
theorem sq_of_comm_zero [Infinite K] (hTwo : (2 : K) = 0) {Q : Fin 3 → Fin 6 → K}
    (hQ : LinearIndependent K Q) {a b : Fin 3 → K} (ha : a ≠ 0) (hb : ∀ c : K, b ≠ c • a)
    (h : ∀ x v, quadComm (∑ i, a i • Q i) (∑ i, b i • Q i) x v = 0) :
    ∀ x v, quadDir (∑ i, a i • Q i) x v = 0 := by
  refine quad_gradient_two hTwo (fun x v => ?_) (comb_ne_zero hQ ha) (comb_indep hQ hb)
  have := h x v
  unfold quadComm at this
  linear_combination this

/-- The square plane `span(X₀², X₁², X₂²)` as coefficient vectors. -/
def sqQuad (K : Type*) [Field K] : Submodule K (Fin 6 → K) where
  carrier := {q | q 1 = 0 ∧ q 2 = 0 ∧ q 4 = 0}
  add_mem' := by
    intro a b ha hb
    simp only [Set.mem_ofPred_eq, Pi.add_apply] at ha hb ⊢
    refine ⟨?_, ?_, ?_⟩ <;> simp [ha, hb]
  zero_mem' := by simp
  smul_mem' := by
    intro c q hq
    simp only [Set.mem_ofPred_eq, Pi.smul_apply, smul_eq_mul] at hq ⊢
    simp [hq]

theorem mem_sqQuad {q : Fin 6 → K} : q ∈ sqQuad K ↔ q 1 = 0 ∧ q 2 = 0 ∧ q 4 = 0 := Iff.rfl

theorem finrank_sqQuad_le : finrank K (sqQuad K) ≤ 3 := by
  classical
  let e : Fin 3 → Fin 6 → K := ![Pi.single 0 1, Pi.single 3 1, Pi.single 5 1]
  have hle : sqQuad K ≤ Submodule.span K (Set.range e) := by
    intro q hq
    obtain ⟨h1, h2, h4⟩ := mem_sqQuad.mp hq
    have hq' : q = ∑ j, (![q 0, q 3, q 5] j) • e j := by
      funext i
      fin_cases i <;> simp [e, Fin.sum_univ_three, h1, h2, h4]
    rw [hq']
    exact Submodule.sum_mem _ fun j _ => Submodule.smul_mem _ _ (Submodule.subset_span ⟨j, rfl⟩)
  exact (Submodule.finrank_mono hle).trans (finrank_range_le_card (b := e) |>.trans (by simp))

end GradTwo

section KoszulTwo

variable {k : Type v} [Field k] {m r : ℕ}
variable {alg : BilinearAlgorithm k 3 2 m r}
variable {M : BilinearAlgorithm (RatFunc k) 3 2 m r}

local notation "F" => RatFunc k
local notation "V" => (Fin r → F)
local notation "H" => S8.f0N

/-- (21) for `dim EE ≤ 1`: two gradient tuples of `K₂(E)` are dependent. For `EE = 0` every
gradient tuple vanishes (`Θ(j_∇) ∈ U ⊆ K′` and `Z ∩ K′ = 0`). -/
theorem grad_pair_dependent_le (hs : Scaled M)
    (hY0 : ∀ i : Fin 2, ∀ h : H M, onSet (Yset M) (uOnH M (direction i) h) = 0)
    (hqY : qY M = 0) (hEE : finrank F (EE M) ≤ 1) (x y : Fin 6 → HE M)
    (hx : ∑ b, quadWeight M b * ((x b : H M) : V) = 0)
    (hy : ∑ b, quadWeight M b * ((y b : H M) : V) = 0) :
    ∃ l₁ l₂ : F, (l₁ ≠ 0 ∨ l₂ ≠ 0) ∧
      l₁ • gradV M (fun b => ((x b : H M) : V)) + l₂ • gradV M (fun b => ((y b : H M) : V)) =
        0 := by
  rcases Nat.lt_or_ge (finrank F (EE M)) 1 with h0 | h1
  · have hbot : EE M = ⊥ := Submodule.finrank_eq_zero.mp (by omega)
    obtain ⟨hJ, e, heE, -, hT⟩ := theta_grad hs hY0 hqY x hx
    have he0 : ∀ i, e i = 0 := fun i => by
      have := heE i
      rw [hbot] at this
      exact (Submodule.mem_bot F).mp this
    have hzero : gradV M (fun b => ((x b : H M) : V)) = 0 := by
      apply syzygy_zero_of_Theta_mem hs hJ
      simp only [he0, mul_zero, Finset.sum_const_zero, sub_zero] at hT
      exact (Submodule.mem_inf.mp hT).1
    exact ⟨1, 0, Or.inl one_ne_zero, by rw [hzero]; simp⟩
  · exact grad_pair_dependent hs hY0 hqY (by omega) x y hx hy

/-- §5.1 of `chatgpt-c16.md` in characteristic 2: in the branch `ν = 0` (both coordinate
directions), `q_Y = 0`, `dim EE ≤ 1`, three independent quadrics `Q` with `Q·h₀ ∈ H_e` for
`0 ≠ h₀ ∈ I` are all sums of squares. The three pairs of Koszul tuples give three relations
between the commutators; each is a vanishing commutator `κ(Qᵢ, ·)`, and the gradient theorem
in characteristic 2 applies. -/
theorem koszul_squares (hm : Moves alg M) (hs : Scaled M) (hTwo : (2 : F) = 0)
    (hY0 : ∀ i : Fin 2, ∀ h : H M, onSet (Yset M) (uOnH M (direction i) h) = 0)
    (hqY : qY M = 0) (hEE : finrank F (EE M) ≤ 1) {h₀ : V} (hI : h₀ ∈ Isp M) (h0 : h₀ ≠ 0)
    {Q : Fin 3 → Fin 6 → F} (hQ : LinearIndependent F Q)
    (hE : ∀ i, psi M (quadP hI (Q i)) = 0) : ∀ i x v, quadDir (Q i) x v = 0 := by
  classical
  let : Infinite F := infinite_ratFunc k
  let Pe : Fin 3 → HE M := fun i => ⟨quadP hI (Q i), LinearMap.mem_ker.mpr (hE i)⟩
  let xs : Fin 3 → Fin 3 → Fin 6 → HE M := fun i j b => Q j b • Pe i - Q i b • Pe j
  have hval (i j : Fin 3) (b : Fin 6) (t : Fin r) :
      (((xs i j b : HE M) : H M) : V) t =
        h₀ t * (Q j b * quadForm (Q i) (ptv M t) - Q i b * quadForm (Q j) (ptv M t)) := by
    simp only [xs, Pe, Submodule.coe_sub, Submodule.coe_smul, Pi.sub_apply, Pi.smul_apply,
      smul_eq_mul, quadP_apply]
    ring
  have hx (i j : Fin 3) : ∑ b, quadWeight M b * (((xs i j b : HE M) : H M) : V) = 0 := by
    funext t
    rw [Finset.sum_apply, Fin.sum_univ_six]
    simp only [Pi.mul_apply, hval, quadWeight, quadForm, ptv, Matrix.cons_val_zero,
      Matrix.cons_val_one, Matrix.cons_val_two, Matrix.cons_val, Matrix.head_cons,
      Matrix.tail_cons, Pi.one_apply, Pi.zero_apply]
    ring
  have hgrad (i j : Fin 3) (a : Fin 3) (t : Fin r) :
      gradV M (fun b => (((xs i j b : HE M) : H M) : V)) a t =
        h₀ t * (quadForm (Q i) (ptv M t) * linE (gradLin (Q j) a) (ptv M t) -
          quadForm (Q j) (ptv M t) * linE (gradLin (Q i) a) (ptv M t)) := by
    fin_cases a <;>
    · simp only [gradV, linE, gradLin, ptv, Pi.add_apply, Pi.mul_apply, Pi.smul_apply,
        smul_eq_mul, hval, Matrix.cons_val_zero, Matrix.cons_val_one, Matrix.cons_val_two,
        Matrix.head_cons, Matrix.tail_cons, Fin.zero_eta, Fin.mk_one,
        Fin.reduceFinMk]
      ring
  have rel (i j i' j' : Fin 3) : ∃ l₁ l₂ : F, (l₁ ≠ 0 ∨ l₂ ≠ 0) ∧ ∀ x v,
      l₁ * quadComm (Q i) (Q j) x v + l₂ * quadComm (Q i') (Q j') x v = 0 := by
    obtain ⟨l₁, l₂, hl, hrel⟩ :=
      grad_pair_dependent_le hs hY0 hqY hEE (xs i j) (xs i' j') (hx i j) (hx i' j')
    have hcub (a : Fin 3) (x : Fin 3 → F) :
        l₁ * (quadForm (Q i) x * linE (gradLin (Q j) a) x -
            quadForm (Q j) x * linE (gradLin (Q i) a) x) +
          l₂ * (quadForm (Q i') x * linE (gradLin (Q j') a) x -
            quadForm (Q j') x * linE (gradLin (Q i') a) x) = 0 := by
      have hc0 := cubic_form_zero hm (Isp_le_V0 hI) h0
        (l₁ • commCoeff (Q i) (Q j) a + l₂ • commCoeff (Q i') (Q j') a) (fun t => by
          rw [eval_toP10_comb, eval_commCoeff, eval_commCoeff]
          have := congrFun (congrFun hrel a) t
          simp only [Pi.add_apply, Pi.smul_apply, smul_eq_mul, Pi.zero_apply, hgrad] at this
          linear_combination this)
      have := eval_toP10_comb l₁ l₂ (commCoeff (Q i) (Q j) a) (commCoeff (Q i') (Q j') a) x
      rw [hc0, eval_toP10_zero, eval_commCoeff, eval_commCoeff] at this
      linear_combination -this
    refine ⟨l₁, l₂, hl, fun x v => ?_⟩
    rw [quadComm_eq, quadComm_eq, Fin.sum_univ_three, Fin.sum_univ_three]
    linear_combination v 0 * hcub 0 x + v 1 * hcub 1 x + v 2 * hcub 2 x
  have fin (a b : Fin 3 → F) (ha : a ≠ 0) (hb : ∀ c : F, b ≠ c • a)
      (h : ∀ x v, (a 0 * b 1 - a 1 * b 0) * quadComm (Q 0) (Q 1) x v +
        (a 0 * b 2 - a 2 * b 0) * quadComm (Q 0) (Q 2) x v +
          (a 1 * b 2 - a 2 * b 1) * quadComm (Q 1) (Q 2) x v = 0) :
      ∀ x v, quadDir (∑ i, a i • Q i) x v = 0 :=
    sq_of_comm_zero hTwo hQ ha hb (fun x v => by rw [quadComm_comb]; exact h x v)
  intro i
  fin_cases i
  · obtain ⟨l₁, l₂, hl, h⟩ := rel 0 1 0 2
    have := fin ![1, 0, 0] ![0, l₁, l₂] (fun h => by simpa using congrFun h 0)
      (fun c hc => by
        have e1 := congrFun hc 1
        have e2 := congrFun hc 2
        simp at e1 e2
        rcases hl with h1 | h2 <;> contradiction)
      (fun x v => by simpa using h x v)
    simpa [Fin.sum_univ_three] using this
  · obtain ⟨l₁, l₂, hl, h⟩ := rel 0 1 1 2
    have := fin ![0, 1, 0] ![-l₁, 0, l₂] (fun h => by simpa using congrFun h 1)
      (fun c hc => by
        have e0 := congrFun hc 0
        have e2 := congrFun hc 2
        simp at e0 e2
        rcases hl with h1 | h2 <;> contradiction)
      (fun x v => by simpa using h x v)
    simpa [Fin.sum_univ_three] using this
  · obtain ⟨l₁, l₂, hl, h⟩ := rel 0 2 1 2
    have := fin ![0, 0, 1] ![-l₁, -l₂, 0] (fun h => by simpa using congrFun h 2)
      (fun c hc => by
        have e0 := congrFun hc 0
        have e1 := congrFun hc 1
        simp at e0 e1
        rcases hl with h1 | h2 <;> contradiction)
      (fun x v => by simpa using h x v)
    simpa [Fin.sum_univ_three] using this

/-- (30) of `chatgpt-c16.md` in characteristic 2, as a statement about the quadrics: in the
branch `ν = 0` (both coordinate directions), `q_Y = 0`, `dim EE ≤ 1`, `B ≤ 3`, for `0 ≠ h₀ ∈ I`
the quadrics `Q` with `ψ(Q·h₀) = 0` are exactly the sums of squares
`α X₀² + β X₁² + γ X₂²`; that is `E ∩ h₀P₂ = G₂ = span(h₀, a₁²h₀, a₂²h₀)`. -/
theorem square_plane (hm : Moves alg M) (hs : Scaled M) (hTwo : (2 : F) = 0)
    (hY0 : ∀ i : Fin 2, ∀ h : H M, onSet (Yset M) (uOnH M (direction i) h) = 0)
    (hqY : qY M = 0) (hEE : finrank F (EE M) ≤ 1) (hB : bE M ≤ 3) {h₀ : V} (hI : h₀ ∈ Isp M)
    (h0 : h₀ ≠ 0) : LinearMap.ker ((psi M).comp (quadP hI)) = sqQuad F := by
  classical
  set φ : (Fin 6 → F) →ₗ[F] V := (psi M).comp (quadP hI)
  have hrange : finrank F (LinearMap.range φ) ≤ 3 :=
    (Submodule.finrank_mono (LinearMap.range_comp_le_range _ _)).trans hB
  have hker : 3 ≤ finrank F (LinearMap.ker φ) := by
    have := LinearMap.finrank_range_add_finrank_ker φ
    rw [Module.finrank_fin_fun] at this
    omega
  let b := Module.finBasis F (LinearMap.ker φ)
  have hsq (j : Fin (finrank F (LinearMap.ker φ))) : (b j : Fin 6 → F) ∈ sqQuad F := by
    obtain ⟨f, hf, j', hj'⟩ : ∃ f : Fin 3 → Fin (finrank F (LinearMap.ker φ)),
        Function.Injective f ∧ ∃ i, f i = j := by
      by_cases hj : j.val < 3
      · exact ⟨Fin.castLE hker, Fin.castLE_injective hker, ⟨j.val, hj⟩, Fin.ext rfl⟩
      · refine ⟨![j, ⟨0, by omega⟩, ⟨1, by omega⟩], ?_, 0, rfl⟩
        intro a c hac
        fin_cases a <;> fin_cases c <;> simp [Fin.ext_iff] at hac ⊢ <;> omega
    let Q : Fin 3 → Fin 6 → F := fun i => (b (f i) : Fin 6 → F)
    have hQ : LinearIndependent F Q :=
      (b.linearIndependent.comp f hf).map' (LinearMap.ker φ).subtype (Submodule.ker_subtype _)
    have hE : ∀ i, psi M (quadP hI (Q i)) = 0 := fun i => by
      have h2 := (b (f i)).2
      rw [LinearMap.mem_ker] at h2
      exact h2
    have := sq_coeff_of_quadDir (koszul_squares hm hs hTwo hY0 hqY hEE hI h0 hQ hE j')
    simp only [Q, hj'] at this
    exact this
  have hle : LinearMap.ker φ ≤ sqQuad F := by
    intro x hx
    have hsum := congrArg Subtype.val (b.sum_repr ⟨x, hx⟩)
    simp only [Submodule.coe_sum, Submodule.coe_smul] at hsum
    rw [← hsum]
    exact Submodule.sum_mem _ fun j _ => Submodule.smul_mem _ _ (hsq j)
  exact Submodule.eq_of_le_of_finrank_le hle (finrank_sqQuad_le.trans hker)

/-- (24)/(30) for `C16` in characteristic 2, in both branches with `ν = 0` (`R = 0` and
`R = 1`): for a good direction with `ν = 0`, `u = 2`, `q = 1` (as given by
`c16_B3_branch_any`) and `0 ≠ h₀ ∈ I`, the kernel of `ψ` on `h₀P₂` is exactly the square plane
`G₂ = span(h₀, a₁²h₀, a₂²h₀)`. -/
theorem c16_B3_square_plane (hm : Moves alg M) (hs : Scaled M) (hTwo : (2 : F) = 0)
    (hg : g M = 0) (hd : d M = 1) (hB : bE M = 3) {l : Fin 2 → F} (hgood : GoodDirection M l)
    (hν : nuL M l = 0) (hu : uDim M = 2) (hq : qDim M = 1) {h₀ : V} (hI : h₀ ∈ Isp M)
    (h0 : h₀ ≠ 0) : LinearMap.ker ((psi M).comp (quadP hI)) = sqQuad F := by
  have hYl : ∀ h : H M, onSet (Yset M) (uOnH M l h) = 0 := by
    have hbot := Submodule.finrank_eq_zero.mp hν
    intro h
    have : onSet (Yset M) (uOnH M l h) ∈
        (LinearMap.range (directionalU M l)).map (onSet (Yset M)) :=
      ⟨_, ⟨_, rfl⟩, rfl⟩
    rw [hbot] at this
    exact (Submodule.mem_bot F).mp this
  have hY0 : ∀ i : Fin 2, ∀ h : H M, onSet (Yset M) (uOnH M (direction i) h) = 0 := by
    have hz : finrank F (LinearMap.range ((onSet (Yset M)).comp (uOnH M l))) = 0 := by
      have : LinearMap.range ((onSet (Yset M)).comp (uOnH M l)) = ⊥ := by
        rw [LinearMap.range_eq_bot]
        ext h
        exact congrFun (hYl h) _
      rw [this, finrank_bot]
    intro i h
    have hi := (hgood.2.2 i).trans hz.le
    have hbot := LinearMap.range_eq_bot.mp
      (Submodule.finrank_eq_zero.mp (Nat.le_zero.mp hi))
    exact LinearMap.congr_fun hbot h
  have hqY : qY M = 0 := by
    have h1 := qY_le_ell hs
    have h2 := ell_eq M hs
    omega
  have hEE : finrank F (EE M) ≤ 1 := by
    have := finrank_EE_le_d hm hs
    omega
  exact square_plane hm hs hTwo hY0 hqY hEE hB.le hI h0

end KoszulTwo

section BranchRZero

variable {k : Type v} [Field k] {m r : ℕ}
variable {alg : BilinearAlgorithm k 3 2 m r}
variable {M : BilinearAlgorithm (RatFunc k) 3 2 m r}

local notation "F" => RatFunc k
local notation "V" => (Fin r → F)
local notation "H" => S8.f0N

/-- A good direction with `ν = 0` forces `ν = 0` in both coordinate directions. -/
theorem Y_zero_of_good {l : Fin 2 → F} (hgood : GoodDirection M l) (hν : nuL M l = 0) :
    ∀ i : Fin 2, ∀ h : H M, onSet (Yset M) (uOnH M (direction i) h) = 0 := by
  have hYl : ∀ h : H M, onSet (Yset M) (uOnH M l h) = 0 := by
    have hbot := Submodule.finrank_eq_zero.mp hν
    intro h
    have : onSet (Yset M) (uOnH M l h) ∈
        (LinearMap.range (directionalU M l)).map (onSet (Yset M)) :=
      ⟨_, ⟨_, rfl⟩, rfl⟩
    rw [hbot] at this
    exact (Submodule.mem_bot F).mp this
  have hz : finrank F (LinearMap.range ((onSet (Yset M)).comp (uOnH M l))) = 0 := by
    have : LinearMap.range ((onSet (Yset M)).comp (uOnH M l)) = ⊥ := by
      rw [LinearMap.range_eq_bot]
      ext h
      exact congrFun (hYl h) _
    rw [this, finrank_bot]
  intro i h
  have hi := (hgood.2.2 i).trans hz.le
  have hbot := LinearMap.range_eq_bot.mp
    (Submodule.finrank_eq_zero.mp (Nat.le_zero.mp hi))
  exact LinearMap.congr_fun hbot h

theorem quadP_single {h₀ : V} (hI : h₀ ∈ Isp M) (b : Fin 6) :
    ((quadP hI (Pi.single b 1) : H M) : V) = quadWeight M b * h₀ := by
  rw [quadP, Fintype.linearCombination_apply_single, one_smul]

/-- (25) of `chatgpt-c16.md` for `ν = 0`, `R = 0` in characteristic 2, together with the first
sentence of §4.1: for `0 ≠ h₀ ∈ I` and both coordinate directions `i`,
`ψ(a_i h₀) = -c_i h₀`, `u_i(a_i h₀) = 0` and `w_i(a_i h₀) = c_i² h₀ ∈ U`; hence
`U = span(c₁² h₀, c₂² h₀)`. -/
theorem c16_R0_first_errors (hm : Moves alg M) (hs : Scaled M) (hTwo : (2 : F) = 0)
    (hg : g M = 0) (hd : d M = 1) (hB : bE M = 3) {l : Fin 2 → F} (hgood : GoodDirection M l)
    (hν : nuL M l = 0) (hu : uDim M = 2) (hq : qDim M = 1) (hR : rE M l = 0) {h₀ : V}
    (hI : h₀ ∈ Isp M) (h0 : h₀ ≠ 0) :
    ∃ (hV : h₀ ∈ V0 M), (∀ i : Fin 2,
      psi M (liftH M (direction i) ⟨h₀, (mem_V0_iff.mp hV).1⟩ hV) = -(cVec M i.succ * h₀) ∧
      uOnH M (direction i) (liftH M (direction i) ⟨h₀, (mem_V0_iff.mp hV).1⟩ hV) = 0 ∧
      cVec M i.succ * cVec M i.succ * h₀ ∈ R328.Usp M) ∧
    R328.Usp M = Submodule.span F
      (Set.range ![cVec M 1 * cVec M 1 * h₀, cVec M 2 * cVec M 2 * h₀]) := by
  classical
  obtain ⟨hV, hV1, hV2⟩ := mem_Isp_iff.mp hI
  have hker := c16_B3_square_plane hm hs hTwo hg hd hB hgood hν hu hq hI h0
  have hsq : ∀ b : Fin 6, b = 0 ∨ b = 3 ∨ b = 5 → psi M (quadP hI (Pi.single b 1)) = 0 := by
    intro b hb
    have : Pi.single b (1 : F) ∈ LinearMap.ker ((psi M).comp (quadP hI)) := by
      rw [hker, mem_sqQuad]
      rcases hb with rfl | rfl | rfl <;> simp
    exact this
  have hY0 := Y_zero_of_good hgood hν
  set h : H M := ⟨h₀, (mem_V0_iff.mp hV).1⟩
  have hψh : psi M h = 0 := by
    have e : h = quadP hI (Pi.single 0 1) := Subtype.ext (by
      rw [quadP_single]; simp [h, quadWeight])
    rw [e]; exact hsq 0 (Or.inl rfl)
  have huh : ∀ i : Fin 2, uOnH M (direction i) h = 0 := by
    intro i
    have hr : rE M (direction i) = 0 := Nat.le_zero.mp ((hgood.2.1 i).trans hR.le)
    have hbot := LinearMap.range_eq_bot.mp (Submodule.finrank_eq_zero.mp hr)
    exact LinearMap.congr_fun hbot ⟨h, hψh⟩
  have hTwoV : (2 : V) = 0 := by funext t; simp [hTwo]
  have key : ∀ i : Fin 2,
      psi M (liftH M (direction i) h hV) = -(cVec M i.succ * h₀) ∧
      uOnH M (direction i) (liftH M (direction i) h hV) = 0 ∧
      cVec M i.succ * cVec M i.succ * h₀ ∈ R328.Usp M := by
    intro i
    set x := liftH M (direction i) h hV
    have hx : (x : V) = aVec M i.succ * h₀ := by
      simp only [x, liftH, lVec_direction]; rfl
    have hψx : psi M x = -(cVec M i.succ * h₀) := by
      rw [psi_liftH_eq M hs, hψh, huh i, map_zero, cLam_direction]
      simp [h]
    have hxV : (x : V) ∈ V0 M := by
      rw [hx]; fin_cases i
      · exact hV1
      · exact hV2
    set y := liftH M (direction i) x hxV
    have hψy : psi M y = 0 := by
      have e : y = quadP hI (Pi.single (if i = 0 then 3 else 5) 1) := Subtype.ext (by
        rw [quadP_single]
        simp only [y, liftH, lVec_direction, hx]
        fin_cases i <;> simp [quadWeight, mul_assoc])
      rw [e]
      exact hsq _ (by fin_cases i <;> simp)
    have hy := psi_liftH_eq M hs (direction i) x hxV
    change psi M y = _ at hy
    rw [hψy, hψx, cLam_direction, lVec_direction, hx] at hy
    have hOm : onSet (Om M) (uOnH M (direction i) x) = 0 := by
      linear_combination -hy + (aVec M i.succ * cVec M i.succ * h₀) * hTwoV
    obtain ⟨hU, hW, hrel⟩ := pair_in_U M hs (direction i) (hY0 i) x
    have hu0 : uOnH M (direction i) x = 0 := by
      rw [← onSet_of_mem_KOn (Submodule.mem_inf.mp hU).2, hOm]
    refine ⟨hψx, hu0, ?_⟩
    rw [hu0, mul_zero, zero_sub, hψx, cLam_direction] at hrel
    have : directionalW M (direction i)
        (Submodule.inclusion (f0N_le_HLambda M (direction i)) x) =
        cVec M i.succ * cVec M i.succ * h₀ := by
      linear_combination -hrel
    rw [← this]; exact hW
  refine ⟨hV, key, ?_⟩
  have : CharP F 2 := CharTwo.of_one_ne_zero_of_two_eq_zero one_ne_zero hTwo
  have hind := sq_minors_independent M hs (mem_V0_iff.mp hV).1 h0
  have hle : Submodule.span F
      (Set.range ![cVec M 1 * cVec M 1 * h₀, cVec M 2 * cVec M 2 * h₀]) ≤ R328.Usp M := by
    rw [Submodule.span_le]
    rintro _ ⟨j, rfl⟩
    fin_cases j
    · exact (key 0).2.2
    · exact (key 1).2.2
  refine (Submodule.eq_of_le_of_finrank_le hle ?_).symm
  rw [finrank_span_eq_card hind]
  simp [uDim] at hu
  simp [hu]

/-- (4) of `chatgpt-restprofile-15-16.md` on lifts: for `h ∈ V₀` and two directions,
`u_λ(ℓ_μ h) + ℓ_λ u_μ(h) = u_μ(ℓ_λ h) + ℓ_μ u_λ(h)`. -/
theorem uOnH_liftH_comm (l l' : Fin 2 → F) (h : H M) (hv : (h : V) ∈ V0 M) :
    uOnH M l (liftH M l' h hv) + lVec M l * uOnH M l' h =
      uOnH M l' (liftH M l h hv) + lVec M l' * uOnH M l h := by
  have e1 : R328.piNl M l (liftH M l' h hv) = R328.piNl M l' (liftH M l h hv) := by
    rw [R328.piNl_apply, R328.piNl_apply]
    congr 1
    apply Subtype.ext
    simp only [liftH]
    ring
  have e2 : ∀ l₀ : Fin 2 → F, R328.piN M (liftH M l₀ h hv) = R328.piNl M l₀ h := fun _ => rfl
  rw [uOnH_formula' M l, uOnH_formula' M l', uOnH_formula' M l', uOnH_formula' M l, e1, e2, e2]
  simp only [liftH]
  ring

/-- §4.1 of `chatgpt-c16.md`, last step (L2 with form (9), characteristic 2): if
`U = span(c₁²h, c₂²h)` for `0 ≠ h ∈ V₀` and `f, a₁f, a₂f ∈ U`, then `f = 0`. -/
theorem f_zero_of_sq_span (hm : Moves alg M) (hs : Scaled M) [CharP F 2] {h : V}
    (hW : h ∈ V0 M) (h0 : h ≠ 0) (hu : uDim M = 2)
    (hspan : R328.Usp M = Submodule.span F
      (Set.range ![cVec M 1 * cVec M 1 * h, cVec M 2 * cVec M 2 * h]))
    {f : V} (hf : f ∈ R328.Usp M) (hf1 : aVec M 1 * f ∈ R328.Usp M)
    (hf2 : aVec M 2 * f ∈ R328.Usp M) : f = 0 := by
  classical
  by_contra hne
  -- three vectors in the plane `U` are dependent
  obtain ⟨L, hL, hL0⟩ : ∃ L : Fin 3 → F, (∀ t, affEval M L t * f t = 0) ∧ L ≠ 0 := by
    let v : Fin 3 → R328.Usp M := ![⟨f, hf⟩, ⟨aVec M 1 * f, hf1⟩, ⟨aVec M 2 * f, hf2⟩]
    have hdep : ¬ LinearIndependent F v := by
      intro hli
      have := hli.fintype_card_le_finrank
      simp only [Fintype.card_fin] at this
      have hu' : finrank F (R328.Usp M) = 2 := hu
      omega
    obtain ⟨g, hg, i, hi⟩ := Fintype.not_linearIndependent_iff.mp hdep
    refine ⟨g, fun t => ?_, fun e => hi (by rw [e]; rfl)⟩
    have := congrArg (fun x : R328.Usp M => (x : V) t) hg
    simp only [Fin.sum_univ_three, v, Submodule.coe_add, Submodule.coe_smul, Pi.add_apply,
      Pi.smul_apply, smul_eq_mul, Matrix.cons_val_zero, Matrix.cons_val_one,
      Matrix.cons_val_two, Matrix.head_cons, Matrix.tail_cons, Pi.mul_apply,
      Submodule.coe_zero, Pi.zero_apply] at this
    simp only [affEval]
    linear_combination this
  -- the form (9)
  have hfm : f ∈ Submodule.span F
      (Set.range ![cVec M 1 * cVec M 1 * h, cVec M 2 * cVec M 2 * h]) := hspan ▸ hf
  obtain ⟨cf, hcf⟩ := Submodule.mem_span_range_iff_exists_fun F |>.mp hfm
  set α := cf 0
  set β := cf 1
  have hft : ∀ t, f t = (α * (cVec M 1 t * cVec M 1 t) + β * (cVec M 2 t * cVec M 2 t)) * h t := by
    intro t
    rw [← hcf]
    simp [Fin.sum_univ_two, α, β]
    ring
  have hf9 : f = (α • (cVec M 1 * cVec M 1) + β • (cVec M 2 * cVec M 2)) * h := by
    funext t; rw [hft]; simp
  have hpair : ∀ (a b : Fin 2 → F), a = direction 0 → b = direction 1 →
      LinearIndependent F ![a, b] ∧ LinearIndependent F ![b, a] := by
    rintro _ _ rfl rfl
    constructor <;> refine LinearIndependent.pair_iff.mpr fun s u hsu => ?_ <;>
      have e0 := congrFun hsu 0 <;> have e1 := congrFun hsu 1 <;>
      simp [direction] at e0 e1 <;> exact ⟨by assumption, by assumption⟩
  obtain ⟨hind01, hind10⟩ := hpair _ _ rfl rfl
  have hc1 : ∀ t, cLam M (direction 0) t = cVec M 1 t := fun t => by
    rw [cLam_direction]; rfl
  have hc2 : ∀ t, cLam M (direction 1) t = cVec M 2 t := fun t => by
    rw [cLam_direction]; rfl
  have hAff : ∀ t, f t ≠ 0 → affEval M L t = 0 := fun t ht =>
    (mul_eq_zero.mp (hL t)).resolve_right ht
  have hc2z : ∀ t, h t ≠ 0 → f t = 0 → cVec M 1 t = 0 → β ≠ 0 → cVec M 2 t = 0 := by
    intro t hh hf0 hc hβ
    rw [hft, hc] at hf0
    have : β * (cVec M 2 t * cVec M 2 t) = 0 := by
      have := (mul_eq_zero.mp hf0).resolve_right hh
      linear_combination this
    have := (mul_eq_zero.mp this).resolve_left hβ
    exact mul_self_eq_zero.mp this
  by_cases hβ : β = 0
  · have hα : α ≠ 0 := by
      intro hα
      apply hne
      rw [hf9, hα, hβ]
      simp
    have := support_line_ratio hm hs hW h0 L hind10 0 (fun t ht => by
      by_cases hh : h t = 0
      · left; simp [hh]
      · by_cases hc : cVec M 1 t = 0
        · right; rw [hc1, hc]; simp
        · left
          have hft0 : f t ≠ 0 := by rw [hft, hβ]; simp [hα, hc, hh]
          rw [hAff t hft0, zero_mul])
    exact hL0 this
  · obtain ⟨r₀, hr₀⟩ : ∃ r₀ : F, ∀ t, cVec M 1 t ≠ 0 → h t ≠ 0 → f t = 0 →
        cVec M 2 t = r₀ * cVec M 1 t := by
      by_cases hex : ∃ t₀, cVec M 1 t₀ ≠ 0 ∧ h t₀ ≠ 0 ∧ f t₀ = 0
      · obtain ⟨t₀, hc₀, hh₀, hf₀⟩ := hex
        refine ⟨cVec M 2 t₀ / cVec M 1 t₀, fun t hc hh hf0 => ?_⟩
        have hf0' : (α • (cVec M 1 * cVec M 1) + β • (cVec M 2 * cVec M 2)) * h ≠ 0 :=
          hf9 ▸ hne
        have e := L2_ratio_const hf0' hc hc₀ hh hh₀ (by rw [← hf9]; exact hf0)
          (by rw [← hf9]; exact hf₀)
        rw [← e]
        field_simp
      · push Not at hex
        exact ⟨0, fun t hc hh hf0 => absurd hf0 (hex t hc hh)⟩
    have := support_line_ratio hm hs hW h0 L hind01 r₀ (fun t ht => by
      by_cases hh : h t = 0
      · left; simp [hh]
      · by_cases hf0 : f t = 0
        · right
          rw [hc1, hc2]
          by_cases hc : cVec M 1 t = 0
          · rw [hc2z t hh hf0 hc hβ, hc, mul_zero]
          · exact hr₀ t hc hh hf0
        · left; rw [hAff t hf0, zero_mul])
    exact hL0 this

/-- §4 of `chatgpt-c16.md`, branch `w = 1`, `B = 3`, `R = 0`, `ν = 0`, in characteristic 2:
impossible. After (25) and §4.1 (`f = 0`) all first errors vanish on `h₀P₂`; then for the good
direction `w_λ = -c_λψ` on `h₀P₂`, whose rank is `6 - dim G₂ = 3`, while the second errors lie
in `U` of dimension 2. -/
theorem c16_R0_nu0_false (hm : Moves alg M) (hs : Scaled M) (hTwo : (2 : F) = 0)
    (hg : g M = 0) (hd : d M = 1) (hB : bE M = 3) {l : Fin 2 → F} (hgood : GoodDirection M l)
    (hν : nuL M l = 0) (hu : uDim M = 2) (hq : qDim M = 1) (hR : rE M l = 0) {h₀ : V}
    (hI : h₀ ∈ Isp M) (h0 : h₀ ≠ 0) : False := by
  classical
  have : CharP F 2 := CharTwo.of_one_ne_zero_of_two_eq_zero one_ne_zero hTwo
  obtain ⟨hV, key, hspan⟩ := c16_R0_first_errors hm hs hTwo hg hd hB hgood hν hu hq hR hI h0
  have hker := c16_B3_square_plane hm hs hTwo hg hd hB hgood hν hu hq hI h0
  have hY0 := Y_zero_of_good hgood hν
  obtain ⟨-, hV1, hV2⟩ := mem_Isp_iff.mp hI
  have hsq : ∀ b : Fin 6, b = 0 ∨ b = 3 ∨ b = 5 → psi M (quadP hI (Pi.single b 1)) = 0 := by
    intro b hb
    have : Pi.single b (1 : F) ∈ LinearMap.ker ((psi M).comp (quadP hI)) := by
      rw [hker, mem_sqQuad]
      rcases hb with rfl | rfl | rfl <;> simp
    exact this
  have hEu : ∀ (i : Fin 2) (y : H M), psi M y = 0 → uOnH M (direction i) y = 0 := by
    intro i y hy
    have hr : rE M (direction i) = 0 := Nat.le_zero.mp ((hgood.2.1 i).trans hR.le)
    have hbot := LinearMap.range_eq_bot.mp (Submodule.finrank_eq_zero.mp hr)
    exact LinearMap.congr_fun hbot ⟨y, hy⟩
  have heq : ∀ (b : Fin 6) (y : H M), (y : V) = quadWeight M b * h₀ →
      y = quadP hI (Pi.single b 1) := fun b y hy => Subtype.ext (by rw [quadP_single, hy])
  set h : H M := ⟨h₀, (mem_V0_iff.mp hV).1⟩
  set x0 := liftH M (direction 0) h hV
  set x1 := liftH M (direction 1) h hV
  have hx0 : (x0 : V) = aVec M 1 * h₀ := by simp only [x0, liftH, lVec_direction]; rfl
  have hx1 : (x1 : V) = aVec M 2 * h₀ := by simp only [x1, liftH, lVec_direction]; rfl
  have hx0V : (x0 : V) ∈ V0 M := by rw [hx0]; exact hV1
  have hx1V : (x1 : V) ∈ V0 M := by rw [hx1]; exact hV2
  set y00 := liftH M (direction 0) x0 hx0V
  set y11 := liftH M (direction 1) x1 hx1V
  set y10 := liftH M (direction 1) x0 hx0V
  set y01 := liftH M (direction 0) x1 hx1V
  have hy00 : (y00 : V) = quadWeight M 3 * h₀ := by
    have : (y00 : V) = aVec M 1 * (x0 : V) := by simp only [y00, liftH, lVec_direction]; rfl
    rw [this, hx0]; simp [quadWeight, mul_assoc]
  have hy11 : (y11 : V) = quadWeight M 5 * h₀ := by
    have : (y11 : V) = aVec M 2 * (x1 : V) := by simp only [y11, liftH, lVec_direction]; rfl
    rw [this, hx1]; simp [quadWeight, mul_assoc]
  have hy10 : (y10 : V) = quadWeight M 4 * h₀ := by
    have : (y10 : V) = aVec M 2 * (x0 : V) := by simp only [y10, liftH, lVec_direction]; rfl
    rw [this, hx0]; simp [quadWeight]; ring
  have hy01 : y01 = y10 := Subtype.ext (by
    have : (y01 : V) = aVec M 1 * (x1 : V) := by simp only [y01, liftH, lVec_direction]; rfl
    rw [this, hx1, hy10]; simp [quadWeight]; ring)
  have hψh : psi M h = 0 := by
    rw [heq 0 h (by simp [h, quadWeight])]; exact hsq 0 (by simp)
  have hψ00 : psi M y00 = 0 := by rw [heq 3 y00 hy00]; exact hsq 3 (by simp)
  have hψ11 : psi M y11 = 0 := by rw [heq 5 y11 hy11]; exact hsq 5 (by simp)
  -- the commutation (4) on `h`, `a₁h`, `a₂h`
  have l0 : lVec M (direction 0) = aVec M 1 := by rw [lVec_direction]; rfl
  have l1 : lVec M (direction 1) = aVec M 2 := by rw [lVec_direction]; rfl
  have c1 : uOnH M (direction 0) x1 + lVec M (direction 0) * uOnH M (direction 1) h =
      uOnH M (direction 1) x0 + lVec M (direction 1) * uOnH M (direction 0) h :=
    uOnH_liftH_comm (direction 0) (direction 1) h hV
  have c2 : uOnH M (direction 0) y10 + lVec M (direction 0) * uOnH M (direction 1) x0 =
      uOnH M (direction 1) y00 + lVec M (direction 1) * uOnH M (direction 0) x0 :=
    uOnH_liftH_comm (direction 0) (direction 1) x0 hx0V
  have c3 : uOnH M (direction 1) y01 + lVec M (direction 1) * uOnH M (direction 0) x1 =
      uOnH M (direction 0) y11 + lVec M (direction 0) * uOnH M (direction 1) x1 :=
    uOnH_liftH_comm (direction 1) (direction 0) x1 hx1V
  have k0 : uOnH M (direction 0) x0 = 0 := (key 0).2.1
  have k1 : uOnH M (direction 1) x1 = 0 := (key 1).2.1
  rw [hEu 1 h hψh, hEu 0 h hψh] at c1
  rw [hEu 1 y00 hψ00, k0, l0, l1] at c2
  rw [hEu 0 y11 hψ11, k1, hy01, l0, l1] at c3
  have e1 : uOnH M (direction 0) x1 = uOnH M (direction 1) x0 := by
    linear_combination c1
  set f := uOnH M (direction 1) x0
  have e2 : uOnH M (direction 0) y10 = -(aVec M 1 * f) := by linear_combination c2
  have e3 : uOnH M (direction 1) y10 = -(aVec M 2 * f) := by
    rw [e1] at c3; linear_combination c3
  have hfU : f ∈ R328.Usp M := (pair_in_U M hs (direction 1) (hY0 1) x0).1
  have hf1 : aVec M 1 * f ∈ R328.Usp M := by
    have e : aVec M 1 * f = -uOnH M (direction 0) y10 := by rw [e2, neg_neg]
    rw [e]; exact (R328.Usp M).neg_mem (pair_in_U M hs (direction 0) (hY0 0) y10).1
  have hf2 : aVec M 2 * f ∈ R328.Usp M := by
    have e : aVec M 2 * f = -uOnH M (direction 1) y10 := by rw [e3, neg_neg]
    rw [e]; exact (R328.Usp M).neg_mem (pair_in_U M hs (direction 1) (hY0 1) y10).1
  have hf0 : f = 0 := f_zero_of_sq_span hm hs hV h0 hu hspan hfU hf1 hf2
  -- both first errors vanish on `h₀P₂`
  have u0 : ∀ i : Fin 2, uOnH M (direction i) (quadP hI (Pi.single 0 1)) = 0 := fun i => by
    rw [← heq 0 h (by simp [h, quadWeight])]; exact hEu i h hψh
  have u1 : ∀ i : Fin 2, uOnH M (direction i) (quadP hI (Pi.single 1 1)) = 0 := fun i => by
    rw [← heq 1 x0 (by rw [hx0]; simp [quadWeight])]
    fin_cases i
    · exact k0
    · exact hf0
  have u2 : ∀ i : Fin 2, uOnH M (direction i) (quadP hI (Pi.single 2 1)) = 0 := fun i => by
    rw [← heq 2 x1 (by rw [hx1]; simp [quadWeight])]
    fin_cases i
    · change uOnH M (direction 0) x1 = 0; rw [e1]; exact hf0
    · exact k1
  have u3 : ∀ i : Fin 2, uOnH M (direction i) (quadP hI (Pi.single 3 1)) = 0 := fun i => by
    rw [← heq 3 y00 hy00]; exact hEu i y00 hψ00
  have u4 : ∀ i : Fin 2, uOnH M (direction i) (quadP hI (Pi.single 4 1)) = 0 := fun i => by
    rw [← heq 4 y10 hy10]
    fin_cases i
    · change uOnH M (direction 0) y10 = 0
      rw [e2, hf0, mul_zero, neg_zero]
    · change uOnH M (direction 1) y10 = 0
      rw [e3, hf0, mul_zero, neg_zero]
  have u5 : ∀ i : Fin 2, uOnH M (direction i) (quadP hI (Pi.single 5 1)) = 0 := fun i => by
    rw [← heq 5 y11 hy11]; exact hEu i y11 hψ11
  have hU0 : ∀ i : Fin 2, ∀ b : Fin 6, uOnH M (direction i) (quadP hI (Pi.single b 1)) = 0 := by
    intro i b
    fin_cases b
    exacts [u0 i, u1 i, u2 i, u3 i, u4 i, u5 i]
  have hUl : ∀ q : Fin 6 → F, uOnH M l (quadP hI q) = 0 := by
    have hz : (uOnH M l).comp (quadP hI) = 0 := by
      refine LinearMap.pi_ext' fun b => LinearMap.ext_ring ?_
      simp only [LinearMap.comp_apply, LinearMap.zero_comp, LinearMap.zero_apply]
      rw [show (LinearMap.single F (fun _ : Fin 6 => F) b) 1 = Pi.single b 1 from rfl,
        uOnH_lin, hU0 0 b, hU0 1 b, smul_zero, smul_zero, add_zero]
    exact fun q => LinearMap.congr_fun hz q
  -- the rank count
  have hYl : ∀ y : H M, onSet (Yset M) (uOnH M l y) = 0 := by
    have hbot := Submodule.finrank_eq_zero.mp hν
    intro y
    have : onSet (Yset M) (uOnH M l y) ∈
        (LinearMap.range (directionalU M l)).map (onSet (Yset M)) :=
      ⟨_, ⟨_, rfl⟩, rfl⟩
    rw [hbot] at this
    exact (Submodule.mem_bot F).mp this
  set φ : (Fin 6 → F) →ₗ[F] V := (LinearMap.mulLeft F (cLam M l)).comp ((psi M).comp (quadP hI))
  have hrange : LinearMap.range φ ≤ R328.Usp M := by
    rintro _ ⟨q, rfl⟩
    obtain ⟨-, hW, hrel⟩ := pair_in_U M hs l hYl (quadP hI q)
    rw [hUl q, mul_zero, zero_sub] at hrel
    have e : φ q = -directionalW M l
        (Submodule.inclusion (f0N_le_HLambda M l) (quadP hI q)) := by
      simp only [φ, LinearMap.comp_apply, LinearMap.mulLeft_apply]
      linear_combination -hrel
    rw [e]; exact (R328.Usp M).neg_mem hW
  have hkerle : LinearMap.ker φ ≤ LinearMap.ker ((psi M).comp (quadP hI)) := by
    intro q hq
    rw [LinearMap.mem_ker] at hq ⊢
    funext t
    by_cases ht : t ∈ Om M
    · have := congrFun hq t
      simp only [φ, LinearMap.comp_apply, LinearMap.mulLeft_apply, Pi.mul_apply,
        Pi.zero_apply] at this
      exact (mul_eq_zero.mp this).resolve_left (hgood.1 t ht)
    · simp only [LinearMap.comp_apply, psi, onSet_apply, ht, ↓reduceIte, Pi.zero_apply]
  have h1 := LinearMap.finrank_range_add_finrank_ker φ
  rw [Module.finrank_fin_fun] at h1
  have h2 : finrank F (LinearMap.range φ) ≤ 2 :=
    (Submodule.finrank_mono hrange).trans (le_of_eq hu)
  have h3 : finrank F (LinearMap.ker φ) ≤ 3 := by
    have := Submodule.finrank_mono hkerle
    rw [hker] at this
    exact this.trans finrank_sqQuad_le
  omega

/-- The branch list of `B = 3` in characteristic 2, sharpened by `c16_R0_nu0_false`: if
`w = dim I = 1`, the good direction of `c16_B3_branch_any` is in the `Y`-line branch
(`ν = 1`, `R = 0`) or in the branch `ν = 0`, `R = 1`. -/
theorem c16_B3_branch_two (hm : Moves alg M) (hs : Scaled M) (hTwo : (2 : F) = 0)
    (hg : g M = 0) (hd : d M = 1) (hn : n M = 7) (hsv : s M = 3) (hB : bE M = 3)
    (hw : finrank F (Isp M) = 1) :
    ∃ l : Fin 2 → F, GoodDirection M l ∧ finrank F (Tsp M) ≤ 1 ∧
      finrank F (HP2 M) ≤ 21 ∧
      ((nuL M l = 1 ∧ rE M l = 0 ∧ uDim M = 1 ∧ qDim M = 1 ∧ sigL M l = 1 ∧ epsL M l = 2) ∨
       (nuL M l = 0 ∧ rE M l = 1 ∧ uDim M = 2 ∧ qDim M = 1 ∧ aU M = 1 ∧ aB M = 1 ∧
         epsL M l = 2 ∧ sigL M l = 2 ∧ finrank F (EE M) = 1)) := by
  obtain ⟨l, hgood, -, hT, hR1, hHP, hbr⟩ := c16_B3_branch_any hm hs hg hd hn hsv hB
  refine ⟨l, hgood, hT, by omega, ?_⟩
  rcases hbr with h1 | ⟨hν, hu, hq, haU, hR⟩
  · exact Or.inl h1
  · right
    obtain ⟨h₀, hI, h0⟩ : ∃ h₀ ∈ Isp M, h₀ ≠ 0 :=
      Submodule.exists_mem_ne_zero_of_ne_bot (fun hb => by rw [hb, finrank_bot] at hw; omega)
    rcases Nat.lt_or_ge (rE M l) 1 with h | h
    · exact (c16_R0_nu0_false hm hs hTwo hg hd hB hgood hν hu hq (by omega) hI h0).elim
    · have hr : rE M l = 1 := by omega
      obtain ⟨h1, h2, h3, h4⟩ := hR hr
      exact ⟨hν, hr, hu, hq, haU, h1, h2, h3, h4⟩

/-- (25) and the first sentence of §4.1 with the hypothesis `u_i(h₀) = 0` instead of `R = 0`
(same proof); used in §5.3. -/
theorem first_errors_of_u_zero (hm : Moves alg M) (hs : Scaled M) (hTwo : (2 : F) = 0)
    (hg : g M = 0) (hd : d M = 1) (hB : bE M = 3) {l : Fin 2 → F} (hgood : GoodDirection M l)
    (hν : nuL M l = 0) (hu : uDim M = 2) (hq : qDim M = 1) {h₀ : V}
    (hI : h₀ ∈ Isp M) (h0 : h₀ ≠ 0)
    (hu0 : ∀ (hV : h₀ ∈ V0 M) (i : Fin 2), uOnH M (direction i) ⟨h₀, (mem_V0_iff.mp hV).1⟩ = 0) :
    ∃ (hV : h₀ ∈ V0 M), (∀ i : Fin 2,
      psi M (liftH M (direction i) ⟨h₀, (mem_V0_iff.mp hV).1⟩ hV) = -(cVec M i.succ * h₀) ∧
      uOnH M (direction i) (liftH M (direction i) ⟨h₀, (mem_V0_iff.mp hV).1⟩ hV) = 0 ∧
      cVec M i.succ * cVec M i.succ * h₀ ∈ R328.Usp M) ∧
    R328.Usp M = Submodule.span F
      (Set.range ![cVec M 1 * cVec M 1 * h₀, cVec M 2 * cVec M 2 * h₀]) := by
  classical
  obtain ⟨hV, hV1, hV2⟩ := mem_Isp_iff.mp hI
  have hker := c16_B3_square_plane hm hs hTwo hg hd hB hgood hν hu hq hI h0
  have hsq : ∀ b : Fin 6, b = 0 ∨ b = 3 ∨ b = 5 → psi M (quadP hI (Pi.single b 1)) = 0 := by
    intro b hb
    have : Pi.single b (1 : F) ∈ LinearMap.ker ((psi M).comp (quadP hI)) := by
      rw [hker, mem_sqQuad]
      rcases hb with rfl | rfl | rfl <;> simp
    exact this
  have hY0 := Y_zero_of_good hgood hν
  set h : H M := ⟨h₀, (mem_V0_iff.mp hV).1⟩
  have hψh : psi M h = 0 := by
    have e : h = quadP hI (Pi.single 0 1) := Subtype.ext (by
      rw [quadP_single]; simp [h, quadWeight])
    rw [e]; exact hsq 0 (Or.inl rfl)
  have huh : ∀ i : Fin 2, uOnH M (direction i) h = 0 := hu0 hV
  have hTwoV : (2 : V) = 0 := by funext t; simp [hTwo]
  have key : ∀ i : Fin 2,
      psi M (liftH M (direction i) h hV) = -(cVec M i.succ * h₀) ∧
      uOnH M (direction i) (liftH M (direction i) h hV) = 0 ∧
      cVec M i.succ * cVec M i.succ * h₀ ∈ R328.Usp M := by
    intro i
    set x := liftH M (direction i) h hV
    have hx : (x : V) = aVec M i.succ * h₀ := by
      simp only [x, liftH, lVec_direction]; rfl
    have hψx : psi M x = -(cVec M i.succ * h₀) := by
      rw [psi_liftH_eq M hs, hψh, huh i, map_zero, cLam_direction]
      simp [h]
    have hxV : (x : V) ∈ V0 M := by
      rw [hx]; fin_cases i
      · exact hV1
      · exact hV2
    set y := liftH M (direction i) x hxV
    have hψy : psi M y = 0 := by
      have e : y = quadP hI (Pi.single (if i = 0 then 3 else 5) 1) := Subtype.ext (by
        rw [quadP_single]
        simp only [y, liftH, lVec_direction, hx]
        fin_cases i <;> simp [quadWeight, mul_assoc])
      rw [e]
      exact hsq _ (by fin_cases i <;> simp)
    have hy := psi_liftH_eq M hs (direction i) x hxV
    change psi M y = _ at hy
    rw [hψy, hψx, cLam_direction, lVec_direction, hx] at hy
    have hOm : onSet (Om M) (uOnH M (direction i) x) = 0 := by
      linear_combination -hy + (aVec M i.succ * cVec M i.succ * h₀) * hTwoV
    obtain ⟨hU, hW, hrel⟩ := pair_in_U M hs (direction i) (hY0 i) x
    have hu0 : uOnH M (direction i) x = 0 := by
      rw [← onSet_of_mem_KOn (Submodule.mem_inf.mp hU).2, hOm]
    refine ⟨hψx, hu0, ?_⟩
    rw [hu0, mul_zero, zero_sub, hψx, cLam_direction] at hrel
    have : directionalW M (direction i)
        (Submodule.inclusion (f0N_le_HLambda M (direction i)) x) =
        cVec M i.succ * cVec M i.succ * h₀ := by
      linear_combination -hrel
    rw [← this]; exact hW
  refine ⟨hV, key, ?_⟩
  have : CharP F 2 := CharTwo.of_one_ne_zero_of_two_eq_zero one_ne_zero hTwo
  have hind := sq_minors_independent M hs (mem_V0_iff.mp hV).1 h0
  have hle : Submodule.span F
      (Set.range ![cVec M 1 * cVec M 1 * h₀, cVec M 2 * cVec M 2 * h₀]) ≤ R328.Usp M := by
    rw [Submodule.span_le]
    rintro _ ⟨j, rfl⟩
    fin_cases j
    · exact (key 0).2.2
    · exact (key 1).2.2
  refine (Submodule.eq_of_le_of_finrank_le hle ?_).symm
  rw [finrank_span_eq_card hind]
  simp [uDim] at hu
  simp [hu]

/-- The closing rank count of §4.3 (characteristic 2, `ν = 0`): if the first error of a
direction with `c_λ ≠ 0` on `Ω` vanishes on `h₀P₂` and `E ∩ h₀P₂` is the square plane, then
`w_λ = -c_λψ` has rank `≥ 3` on `h₀P₂` but lies in `U` of dimension 2. -/
theorem rank_contra_of_u_zero (hs : Scaled M) {l : Fin 2 → F}
    (hnz : ∀ p ∈ Om M, cLam M l p ≠ 0) (hYl : ∀ y : H M, onSet (Yset M) (uOnH M l y) = 0)
    (hu : uDim M = 2) {h₀ : V} (hI : h₀ ∈ Isp M)
    (hker : LinearMap.ker ((psi M).comp (quadP hI)) = sqQuad F)
    (hUl : ∀ q : Fin 6 → F, uOnH M l (quadP hI q) = 0) : False := by
  set φ : (Fin 6 → F) →ₗ[F] V := (LinearMap.mulLeft F (cLam M l)).comp ((psi M).comp (quadP hI))
  have hrange : LinearMap.range φ ≤ R328.Usp M := by
    rintro _ ⟨q, rfl⟩
    obtain ⟨-, hW, hrel⟩ := pair_in_U M hs l hYl (quadP hI q)
    rw [hUl q, mul_zero, zero_sub] at hrel
    have e : φ q = -directionalW M l
        (Submodule.inclusion (f0N_le_HLambda M l) (quadP hI q)) := by
      simp only [φ, LinearMap.comp_apply, LinearMap.mulLeft_apply]
      linear_combination -hrel
    rw [e]; exact (R328.Usp M).neg_mem hW
  have hkerle : LinearMap.ker φ ≤ LinearMap.ker ((psi M).comp (quadP hI)) := by
    intro q hq
    rw [LinearMap.mem_ker] at hq ⊢
    funext t
    by_cases ht : t ∈ Om M
    · have := congrFun hq t
      simp only [φ, LinearMap.comp_apply, LinearMap.mulLeft_apply, Pi.mul_apply,
        Pi.zero_apply] at this
      exact (mul_eq_zero.mp this).resolve_left (hnz t ht)
    · simp only [LinearMap.comp_apply, psi, onSet_apply, ht, ↓reduceIte, Pi.zero_apply]
  have h1 := LinearMap.finrank_range_add_finrank_ker φ
  rw [Module.finrank_fin_fun] at h1
  have h2 : finrank F (LinearMap.range φ) ≤ 2 :=
    (Submodule.finrank_mono hrange).trans (le_of_eq hu)
  have h3 : finrank F (LinearMap.ker φ) ≤ 3 := by
    have := Submodule.finrank_mono hkerle
    rw [hker] at this
    exact this.trans finrank_sqQuad_le
  omega


/-- §5.3 of `chatgpt-c16.md` (branch `w = 1`, `B = 3`, `R = 1`, characteristic 2), case
`u₁(h₀) = u₂(h₀) = 0`: impossible. After (33) and `f₁₂ = 0` (34), the first errors map `h₀P₂`
into `EE` (dimension `≤ 1`). For each of two good directions `(1, t)`, `(1, t')` with `ν = 0`
the pair map `(u_λ, w_λ)` on `h₀P₂` has rank `≤ 1 + 2`, and its kernel lies in the square plane
(dimension `≤ 3`); so `u_λ` vanishes on the square plane. Two directions give `u₁ = u₂ = 0` on
`h₀P₂`, and the rank count of §4.3 closes. The ratio groups of §5.4 are not needed. -/
theorem c16_R1_u0_false (hm : Moves alg M) (hs : Scaled M) (hTwo : (2 : F) = 0)
    (hg : g M = 0) (hd : d M = 1) (hB : bE M = 3) {t t' : F} (htt : t ≠ t')
    (hgood : GoodDirection M ![1, t]) (hnz' : ∀ p ∈ Om M, cLam M ![1, t'] p ≠ 0)
    (hν : nuL M ![1, t] = 0) (hY' : ∀ y : H M, onSet (Yset M) (uOnH M ![1, t'] y) = 0)
    (hu : uDim M = 2) (hq : qDim M = 1) {h₀ : V} (hI : h₀ ∈ Isp M) (h0 : h₀ ≠ 0)
    (hu0 : ∀ (hV : h₀ ∈ V0 M) (i : Fin 2), uOnH M (direction i) ⟨h₀, (mem_V0_iff.mp hV).1⟩ = 0) :
    False := by
  classical
  have : CharP F 2 := CharTwo.of_one_ne_zero_of_two_eq_zero one_ne_zero hTwo
  obtain ⟨hV, key, hspan⟩ := first_errors_of_u_zero hm hs hTwo hg hd hB hgood hν hu hq hI h0 hu0
  have hker := c16_B3_square_plane hm hs hTwo hg hd hB hgood hν hu hq hI h0
  have hY0 := Y_zero_of_good hgood hν
  have hYl : ∀ y : H M, onSet (Yset M) (uOnH M ![1, t] y) = 0 := by
    have hbot := Submodule.finrank_eq_zero.mp hν
    intro y
    have : onSet (Yset M) (uOnH M ![1, t] y) ∈
        (LinearMap.range (directionalU M ![1, t])).map (onSet (Yset M)) :=
      ⟨_, ⟨_, rfl⟩, rfl⟩
    rw [hbot] at this
    exact (Submodule.mem_bot F).mp this
  have hEE1 : finrank F (EE M) ≤ 1 := by
    have := finrank_EE_le_d hm hs
    omega
  obtain ⟨-, hV1, hV2⟩ := mem_Isp_iff.mp hI
  have heq : ∀ (b : Fin 6) (y : H M), (y : V) = quadWeight M b * h₀ →
      y = quadP hI (Pi.single b 1) := fun b y hy => Subtype.ext (by rw [quadP_single, hy])
  set h : H M := ⟨h₀, (mem_V0_iff.mp hV).1⟩
  have hh0 : ∀ i : Fin 2, uOnH M (direction i) h = 0 := hu0 hV
  set x0 := liftH M (direction 0) h hV
  set x1 := liftH M (direction 1) h hV
  have hx0 : (x0 : V) = aVec M 1 * h₀ := by simp only [x0, liftH, lVec_direction]; rfl
  have hx1 : (x1 : V) = aVec M 2 * h₀ := by simp only [x1, liftH, lVec_direction]; rfl
  have hx0V : (x0 : V) ∈ V0 M := by rw [hx0]; exact hV1
  have hx1V : (x1 : V) ∈ V0 M := by rw [hx1]; exact hV2
  set y00 := liftH M (direction 0) x0 hx0V
  set y11 := liftH M (direction 1) x1 hx1V
  set y10 := liftH M (direction 1) x0 hx0V
  set y01 := liftH M (direction 0) x1 hx1V
  have hy00 : (y00 : V) = quadWeight M 3 * h₀ := by
    have : (y00 : V) = aVec M 1 * (x0 : V) := by simp only [y00, liftH, lVec_direction]; rfl
    rw [this, hx0]; simp [quadWeight, mul_assoc]
  have hy11 : (y11 : V) = quadWeight M 5 * h₀ := by
    have : (y11 : V) = aVec M 2 * (x1 : V) := by simp only [y11, liftH, lVec_direction]; rfl
    rw [this, hx1]; simp [quadWeight, mul_assoc]
  have hy10 : (y10 : V) = quadWeight M 4 * h₀ := by
    have : (y10 : V) = aVec M 2 * (x0 : V) := by simp only [y10, liftH, lVec_direction]; rfl
    rw [this, hx0]; simp [quadWeight]; ring
  have hy01 : y01 = y10 := Subtype.ext (by
    have : (y01 : V) = aVec M 1 * (x1 : V) := by simp only [y01, liftH, lVec_direction]; rfl
    rw [this, hx1, hy10]; simp [quadWeight]; ring)
  have hψ00 : psi M y00 = 0 := by
    rw [heq 3 y00 hy00]
    have : Pi.single (3 : Fin 6) (1 : F) ∈ LinearMap.ker ((psi M).comp (quadP hI)) := by
      rw [hker, mem_sqQuad]; simp
    exact this
  have hψ11 : psi M y11 = 0 := by
    rw [heq 5 y11 hy11]
    have : Pi.single (5 : Fin 6) (1 : F) ∈ LinearMap.ker ((psi M).comp (quadP hI)) := by
      rw [hker, mem_sqQuad]; simp
    exact this
  have l0 : lVec M (direction 0) = aVec M 1 := by rw [lVec_direction]; rfl
  have l1 : lVec M (direction 1) = aVec M 2 := by rw [lVec_direction]; rfl
  have c1 : uOnH M (direction 0) x1 + lVec M (direction 0) * uOnH M (direction 1) h =
      uOnH M (direction 1) x0 + lVec M (direction 1) * uOnH M (direction 0) h :=
    uOnH_liftH_comm (direction 0) (direction 1) h hV
  have c2 : uOnH M (direction 0) y10 + lVec M (direction 0) * uOnH M (direction 1) x0 =
      uOnH M (direction 1) y00 + lVec M (direction 1) * uOnH M (direction 0) x0 :=
    uOnH_liftH_comm (direction 0) (direction 1) x0 hx0V
  have c3 : uOnH M (direction 1) y01 + lVec M (direction 1) * uOnH M (direction 0) x1 =
      uOnH M (direction 0) y11 + lVec M (direction 0) * uOnH M (direction 1) x1 :=
    uOnH_liftH_comm (direction 1) (direction 0) x1 hx1V
  have k0 : uOnH M (direction 0) x0 = 0 := (key 0).2.1
  have k1 : uOnH M (direction 1) x1 = 0 := (key 1).2.1
  rw [hh0 1, hh0 0] at c1
  rw [k0, l0, l1] at c2
  rw [k1, hy01, l0, l1] at c3
  have e1 : uOnH M (direction 0) x1 = uOnH M (direction 1) x0 := by
    linear_combination c1
  set f := uOnH M (direction 1) x0
  have e2 : uOnH M (direction 0) y10 = uOnH M (direction 1) y00 - aVec M 1 * f := by
    linear_combination c2
  have e3 : uOnH M (direction 1) y10 = uOnH M (direction 0) y11 - aVec M 2 * f := by
    rw [e1] at c3; linear_combination c3
  have hUi : ∀ (i : Fin 2) (y : H M), uOnH M (direction i) y ∈ R328.Usp M :=
    fun i y => (pair_in_U M hs (direction i) (hY0 i) y).1
  have hfU : f ∈ R328.Usp M := hUi 1 x0
  have hf1 : aVec M 1 * f ∈ R328.Usp M := by
    have e : aVec M 1 * f = uOnH M (direction 1) y00 - uOnH M (direction 0) y10 := by
      rw [e2]; ring
    rw [e]; exact (R328.Usp M).sub_mem (hUi 1 y00) (hUi 0 y10)
  have hf2 : aVec M 2 * f ∈ R328.Usp M := by
    have e : aVec M 2 * f = uOnH M (direction 0) y11 - uOnH M (direction 1) y10 := by
      rw [e3]; ring
    rw [e]; exact (R328.Usp M).sub_mem (hUi 0 y11) (hUi 1 y10)
  have hf0 : f = 0 := f_zero_of_sq_span hm hs hV h0 hu hspan hfU hf1 hf2
  -- the first errors map `h₀P₂` into `EE`
  have hEEmem : ∀ (i : Fin 2) (y : H M), psi M y = 0 → uOnH M (direction i) y ∈ EE M := by
    intro i y hy
    fin_cases i
    · exact Submodule.mem_sup_left ⟨⟨y, hy⟩, rfl⟩
    · exact Submodule.mem_sup_right ⟨⟨y, hy⟩, rfl⟩
  have hb0 : ∀ i : Fin 2, uOnH M (direction i) (quadP hI (Pi.single (0 : Fin 6) 1)) ∈ EE M := by
    intro i
    rw [← heq 0 h (by simp [h, quadWeight])]; rw [hh0 i]; exact (EE M).zero_mem
  have hb1 : ∀ i : Fin 2, uOnH M (direction i) (quadP hI (Pi.single (1 : Fin 6) 1)) ∈ EE M := by
    intro i
    rw [← heq 1 x0 (by rw [hx0]; simp [quadWeight])]
    fin_cases i
    · change uOnH M (direction 0) x0 ∈ EE M; rw [k0]; exact (EE M).zero_mem
    · change f ∈ EE M; rw [hf0]; exact (EE M).zero_mem
  have hb2 : ∀ i : Fin 2, uOnH M (direction i) (quadP hI (Pi.single (2 : Fin 6) 1)) ∈ EE M := by
    intro i
    rw [← heq 2 x1 (by rw [hx1]; simp [quadWeight])]
    fin_cases i
    · change uOnH M (direction 0) x1 ∈ EE M; rw [e1, hf0]; exact (EE M).zero_mem
    · change uOnH M (direction 1) x1 ∈ EE M; rw [k1]; exact (EE M).zero_mem
  have hb3 : ∀ i : Fin 2, uOnH M (direction i) (quadP hI (Pi.single (3 : Fin 6) 1)) ∈ EE M := by
    intro i
    rw [← heq 3 y00 hy00]; exact hEEmem i y00 hψ00
  have hb4 : ∀ i : Fin 2, uOnH M (direction i) (quadP hI (Pi.single (4 : Fin 6) 1)) ∈ EE M := by
    intro i
    rw [← heq 4 y10 hy10]
    fin_cases i
    · change uOnH M (direction 0) y10 ∈ EE M
      rw [e2, hf0, mul_zero, sub_zero]; exact hEEmem 1 y00 hψ00
    · change uOnH M (direction 1) y10 ∈ EE M
      rw [e3, hf0, mul_zero, sub_zero]; exact hEEmem 0 y11 hψ11
  have hb5 : ∀ i : Fin 2, uOnH M (direction i) (quadP hI (Pi.single (5 : Fin 6) 1)) ∈ EE M := by
    intro i
    rw [← heq 5 y11 hy11]; exact hEEmem i y11 hψ11
  have hb : ∀ (i : Fin 2) (b : Fin 6), uOnH M (direction i) (quadP hI (Pi.single b 1)) ∈ EE M := by
    intro i b
    fin_cases b
    exacts [hb0 i, hb1 i, hb2 i, hb3 i, hb4 i, hb5 i]
  have hqsum : ∀ q : Fin 6 → F, quadP hI q = ∑ b, q b • quadP hI (Pi.single b 1) := by
    intro q
    conv_lhs => rw [pi_eq_sum_univ q]
    simp only [map_sum, map_smul]
    rfl
  have hall : ∀ (l : Fin 2 → F) (q : Fin 6 → F), uOnH M l (quadP hI q) ∈ EE M := by
    intro l q
    rw [uOnH_lin]
    refine (EE M).add_mem ((EE M).smul_mem _ ?_) ((EE M).smul_mem _ ?_) <;>
    · rw [hqsum, map_sum]
      exact Submodule.sum_mem _ fun b _ => by rw [map_smul]; exact (EE M).smul_mem _ (hb _ b)
  -- the pair map of a good direction kills the square plane
  have step : ∀ l : Fin 2 → F, (∀ p ∈ Om M, cLam M l p ≠ 0) →
      (∀ y : H M, onSet (Yset M) (uOnH M l y) = 0) →
      ∀ q ∈ sqQuad F, uOnH M l (quadP hI q) = 0 := by
    intro l hnz hYl q hq
    let A : (Fin 6 → F) →ₗ[F] V := (uOnH M l).comp (quadP hI)
    let Bm : (Fin 6 → F) →ₗ[F] V := (directionalW M l).comp
      ((Submodule.inclusion (f0N_le_HLambda M l)).comp (quadP hI))
    have hA : finrank F (LinearMap.range A) ≤ 1 := by
      refine (Submodule.finrank_mono ?_).trans hEE1
      rintro _ ⟨q, rfl⟩; exact hall l q
    have hBr : finrank F (LinearMap.range Bm) ≤ 2 := by
      refine (Submodule.finrank_mono ?_).trans (le_of_eq hu)
      rintro _ ⟨q, rfl⟩; exact (pair_in_U M hs l hYl (quadP hI q)).2.1
    have hkA := LinearMap.finrank_range_add_finrank_ker A
    have hkB := LinearMap.finrank_range_add_finrank_ker Bm
    rw [Module.finrank_fin_fun] at hkA hkB
    have hinf : LinearMap.ker A ⊓ LinearMap.ker Bm ≤ sqQuad F := by
      intro q hqq
      obtain ⟨hqa, hqb⟩ := Submodule.mem_inf.mp hqq
      rw [LinearMap.mem_ker] at hqa hqb
      rw [← hker, LinearMap.mem_ker]
      obtain ⟨-, -, hrel⟩ := pair_in_U M hs l hYl (quadP hI q)
      have hqa' : uOnH M l (quadP hI q) = 0 := hqa
      have hqb' : directionalW M l (Submodule.inclusion (f0N_le_HLambda M l) (quadP hI q)) = 0 :=
        hqb
      rw [hqa', hqb', mul_zero, sub_zero] at hrel
      funext p
      by_cases hp : p ∈ Om M
      · have := congrFun hrel p
        simp only [Pi.mul_apply, Pi.zero_apply] at this
        exact (mul_eq_zero.mp this.symm).resolve_left (hnz p hp)
      · simp only [LinearMap.comp_apply, psi, onSet_apply, hp, ↓reduceIte, Pi.zero_apply]
    have hsi := Submodule.finrank_sup_add_finrank_inf_eq (LinearMap.ker A) (LinearMap.ker Bm)
    have hsup : finrank F ↥(LinearMap.ker A ⊔ LinearMap.ker Bm) ≤ 6 :=
      (Submodule.finrank_le _).trans (by rw [Module.finrank_fin_fun])
    have hsq3 := finrank_sqQuad_le (K := F)
    have hEq : LinearMap.ker A ⊓ LinearMap.ker Bm = sqQuad F :=
      Submodule.eq_of_le_of_finrank_le hinf (by omega)
    have : q ∈ LinearMap.ker A ⊓ LinearMap.ker Bm := hEq ▸ hq
    exact (Submodule.mem_inf.mp this).1
  -- two directions: `u₁ = u₂ = 0` on the square plane
  have hsqz : ∀ b : Fin 6, (b = 3 ∨ b = 5) → ∀ i : Fin 2,
      uOnH M (direction i) (quadP hI (Pi.single b 1)) = 0 := by
    intro b hb3
    have hmem : Pi.single b (1 : F) ∈ sqQuad F := by
      rw [mem_sqQuad]; rcases hb3 with rfl | rfl <;> simp
    have z := step _ hgood.1 hYl _ hmem
    have z' := step _ hnz' hY' _ hmem
    rw [uOnH_lin] at z z'
    simp only [Matrix.cons_val_zero, Matrix.cons_val_one, one_smul] at z z'
    have h1 : (t - t') • uOnH M (direction 1) (quadP hI (Pi.single b 1)) = 0 := by
      rw [sub_smul, sub_eq_zero]
      exact (add_left_cancel (z.trans z'.symm))
    have h1' := (smul_eq_zero.mp h1).resolve_left (sub_ne_zero.mpr htt)
    rw [h1', smul_zero, add_zero] at z
    intro i; fin_cases i
    · exact z
    · exact h1'
  have hU00 : ∀ i : Fin 2, uOnH M (direction i) (quadP hI (Pi.single (0 : Fin 6) 1)) = 0 := by
    intro i
    rw [← heq 0 h (by simp [h, quadWeight])]; exact hh0 i
  have hU01 : ∀ i : Fin 2, uOnH M (direction i) (quadP hI (Pi.single (1 : Fin 6) 1)) = 0 := by
    intro i
    rw [← heq 1 x0 (by rw [hx0]; simp [quadWeight])]
    fin_cases i
    · exact k0
    · exact hf0
  have hU02 : ∀ i : Fin 2, uOnH M (direction i) (quadP hI (Pi.single (2 : Fin 6) 1)) = 0 := by
    intro i
    rw [← heq 2 x1 (by rw [hx1]; simp [quadWeight])]
    fin_cases i
    · change uOnH M (direction 0) x1 = 0; rw [e1]; exact hf0
    · exact k1
  have hU03 : ∀ i : Fin 2, uOnH M (direction i) (quadP hI (Pi.single (3 : Fin 6) 1)) = 0 := by
    intro i
    exact hsqz 3 (by simp) i
  have hU04 : ∀ i : Fin 2, uOnH M (direction i) (quadP hI (Pi.single (4 : Fin 6) 1)) = 0 := by
    intro i
    have z3 := hsqz 3 (by simp) 1
    have z5 := hsqz 5 (by simp) 0
    rw [← heq 3 y00 hy00] at z3
    rw [← heq 5 y11 hy11] at z5
    rw [← heq 4 y10 hy10]
    fin_cases i
    · change uOnH M (direction 0) y10 = 0
      rw [e2, hf0, mul_zero, sub_zero, z3]
    · change uOnH M (direction 1) y10 = 0
      rw [e3, hf0, mul_zero, sub_zero, z5]
  have hU05 : ∀ i : Fin 2, uOnH M (direction i) (quadP hI (Pi.single (5 : Fin 6) 1)) = 0 := by
    intro i
    exact hsqz 5 (by simp) i
  have hU0 : ∀ (i : Fin 2) (b : Fin 6), uOnH M (direction i) (quadP hI (Pi.single b 1)) = 0 := by
    intro i b
    fin_cases b
    exacts [hU00 i, hU01 i, hU02 i, hU03 i, hU04 i, hU05 i]
  have hUl : ∀ q : Fin 6 → F, uOnH M ![1, t] (quadP hI q) = 0 := by
    intro q
    rw [hqsum, map_sum]
    refine Finset.sum_eq_zero fun b _ => ?_
    rw [map_smul, uOnH_lin, hU0 0 b, hU0 1 b]
    simp
  exact rank_contra_of_u_zero hs hgood.1 hYl hu hI hker hUl

theorem exists_smul_of_finrank_le_one {S : Submodule F V} (hS : finrank F S ≤ 1) {e x : V}
    (he : e ∈ S) (hx : x ∈ S) (he0 : e ≠ 0) : ∃ α : F, x = α • e := by
  by_contra hc
  push Not at hc
  have hli : LinearIndependent F ![(⟨e, he⟩ : S), ⟨x, hx⟩] := by
    refine LinearIndependent.pair_iff.mpr fun s u hsu => ?_
    have hsu' : s • e + u • x = 0 := by simpa using congrArg Subtype.val hsu
    by_cases hu : u = 0
    · rw [hu, zero_smul, add_zero] at hsu'
      exact ⟨(smul_eq_zero.mp hsu').resolve_right he0, hu⟩
    · exfalso
      apply hc (-(s / u))
      have : x = -(s / u) • e := by
        have h2 : u • x = -(s • e) := eq_neg_of_add_eq_zero_right hsu'
        calc x = u⁻¹ • (u • x) := by rw [smul_smul, inv_mul_cancel₀ hu, one_smul]
          _ = -(s / u) • e := by rw [h2, smul_neg, smul_smul, neg_smul, div_eq_inv_mul]
      exact this
  have := hli.fintype_card_le_finrank
  simp at this
  omega

/-- §5.2 of `chatgpt-c16.md` (branch `w = 1`, `B = 3`, `R = 1`, characteristic 2), case
`u_i(h₀) ≠ 0` for a coordinate direction: impossible. With `e` a nonzero first error on `h₀`
(all of them lie on the line `EE`), (31) and (4) give `eP₁ ⊆ U`. If `U = span(e, a₁e, a₂e)`,
then (11) puts the `Ω`-support of `h₀` on the line `L(a) = 0` and L1 closes. Otherwise `e` lies
on one `a`-fibre, `b_i e ∈ Fe` (L3, `FiberProp`), so (32) gives `c_i²h₀ ∈ U`, `U` is spanned by
the two squares, and L2 (`f_zero_of_sq_span`) gives `e = 0`. -/
theorem c16_R1_u_ne_false (hm : Moves alg M) (hs : Scaled M) (hF : FiberProp M)
    (hTwo : (2 : F) = 0) (hg : g M = 0) (hd : d M = 1) (hB : bE M = 3) {l : Fin 2 → F}
    (hgood : GoodDirection M l) (hν : nuL M l = 0) (hR : rE M l = 1) (hu : uDim M = 2)
    (hq : qDim M = 1) {h₀ : V} (hI : h₀ ∈ Isp M) (h0 : h₀ ≠ 0)
    (hne : ¬ ∀ (hV : h₀ ∈ V0 M) (i : Fin 2),
      uOnH M (direction i) ⟨h₀, (mem_V0_iff.mp hV).1⟩ = 0) : False := by
  classical
  have : CharP F 2 := CharTwo.of_one_ne_zero_of_two_eq_zero one_ne_zero hTwo
  have hker := c16_B3_square_plane hm hs hTwo hg hd hB hgood hν hu hq hI h0
  have hY0 := Y_zero_of_good hgood hν
  have hYl : ∀ y : H M, onSet (Yset M) (uOnH M l y) = 0 := by
    have hbot := Submodule.finrank_eq_zero.mp hν
    intro y
    have : onSet (Yset M) (uOnH M l y) ∈
        (LinearMap.range (directionalU M l)).map (onSet (Yset M)) :=
      ⟨_, ⟨_, rfl⟩, rfl⟩
    rw [hbot] at this
    exact (Submodule.mem_bot F).mp this
  have hEE1 : finrank F (EE M) ≤ 1 := by
    have := finrank_EE_le_d hm hs
    omega
  obtain ⟨hV, hV1, hV2⟩ := mem_Isp_iff.mp hI
  have hne' : ∃ i : Fin 2, uOnH M (direction i) ⟨h₀, (mem_V0_iff.mp hV).1⟩ ≠ 0 := by
    by_contra hc
    push Not at hc
    exact hne fun _ i => hc i
  have heq : ∀ (b : Fin 6) (y : H M), (y : V) = quadWeight M b * h₀ →
      y = quadP hI (Pi.single b 1) := fun b y hy => Subtype.ext (by rw [quadP_single, hy])
  have hsq : ∀ b : Fin 6, b = 0 ∨ b = 3 ∨ b = 5 → psi M (quadP hI (Pi.single b 1)) = 0 := by
    intro b hb
    have : Pi.single b (1 : F) ∈ LinearMap.ker ((psi M).comp (quadP hI)) := by
      rw [hker, mem_sqQuad]
      rcases hb with rfl | rfl | rfl <;> simp
    exact this
  set h : H M := ⟨h₀, (mem_V0_iff.mp hV).1⟩
  have hψh : psi M h = 0 := by
    rw [heq 0 h (by simp [h, quadWeight])]; exact hsq 0 (by simp)
  have hUi : ∀ (i : Fin 2) (y : H M), uOnH M (direction i) y ∈ R328.Usp M :=
    fun i y => (pair_in_U M hs (direction i) (hY0 i) y).1
  have hOm : ∀ x ∈ R328.Usp M, onSet (Om M) x = x :=
    fun x hx => onSet_of_mem_KOn (Submodule.mem_inf.mp hx).2
  have hTwoV : (2 : V) = 0 := by funext t; simp [hTwo]
  -- (31) and (32) in the coordinate directions
  have key : ∀ i : Fin 2, aVec M i.succ * uOnH M (direction i) h ∈ R328.Usp M ∧
      cVec M i.succ * cVec M i.succ * h₀ - bVec M i.succ * uOnH M (direction i) h ∈
        R328.Usp M := by
    intro i
    set x := liftH M (direction i) h hV
    have hx : (x : V) = aVec M i.succ * h₀ := by
      simp only [x, liftH, lVec_direction]; rfl
    have hψx : psi M x = uOnH M (direction i) h - cVec M i.succ * h₀ := by
      rw [psi_liftH_eq M hs, hψh, mul_zero, zero_add, hOm _ (hUi i h), cLam_direction]
    have hxV : (x : V) ∈ V0 M := by
      rw [hx]; fin_cases i
      · exact hV1
      · exact hV2
    set y := liftH M (direction i) x hxV
    have hψy : psi M y = 0 := by
      have e : y = quadP hI (Pi.single (if i = 0 then 3 else 5) 1) := Subtype.ext (by
        rw [quadP_single]
        simp only [y, liftH, lVec_direction, hx]
        fin_cases i <;> simp [quadWeight, mul_assoc])
      rw [e]
      exact hsq _ (by fin_cases i <;> simp)
    have hy := psi_liftH_eq M hs (direction i) x hxV
    change psi M y = _ at hy
    rw [hψy, hψx, cLam_direction, lVec_direction, hx, hOm _ (hUi i x)] at hy
    have hux : uOnH M (direction i) x = -(aVec M i.succ * uOnH M (direction i) h) := by
      linear_combination -hy + (aVec M i.succ * cVec M i.succ * h₀) * hTwoV
    obtain ⟨-, hW, hrel⟩ := pair_in_U M hs (direction i) (hY0 i) x
    rw [hux, hψx, cLam_direction] at hrel
    have hb : cVec M i.succ = bVec M i.succ - aVec M i.succ * bVec M 0 := rfl
    refine ⟨?_, ?_⟩
    · have : aVec M i.succ * uOnH M (direction i) h = -uOnH M (direction i) x := by
        rw [hux, neg_neg]
      rw [this]; exact (R328.Usp M).neg_mem (hUi i x)
    · have : cVec M i.succ * cVec M i.succ * h₀ - bVec M i.succ * uOnH M (direction i) h =
          directionalW M (direction i)
            (Submodule.inclusion (f0N_le_HLambda M (direction i)) x) := by
        linear_combination hrel + uOnH M (direction i) h * hb
      rw [this]; exact hW
  -- the cross term (4)
  have l0 : lVec M (direction 0) = aVec M 1 := by rw [lVec_direction]; rfl
  have l1 : lVec M (direction 1) = aVec M 2 := by rw [lVec_direction]; rfl
  have c1 := uOnH_liftH_comm (direction 0) (direction 1) h hV
  rw [l0, l1] at c1
  have hcross : aVec M 2 * uOnH M (direction 0) h - aVec M 1 * uOnH M (direction 1) h ∈
      R328.Usp M := by
    have : aVec M 2 * uOnH M (direction 0) h - aVec M 1 * uOnH M (direction 1) h =
        uOnH M (direction 0) (liftH M (direction 1) h hV) -
          uOnH M (direction 1) (liftH M (direction 0) h hV) := by
      linear_combination -c1
    rw [this]; exact (R328.Usp M).sub_mem (hUi 0 _) (hUi 1 _)
  have hEEh : ∀ i : Fin 2, uOnH M (direction i) h ∈ EE M := by
    intro i
    fin_cases i
    · exact Submodule.mem_sup_left ⟨⟨h, hψh⟩, rfl⟩
    · exact Submodule.mem_sup_right ⟨⟨h, hψh⟩, rfl⟩
  -- a nonzero first error `e` with `eP₁ ⊆ U`
  obtain ⟨e, he0, heU, he1, he2, hκ⟩ : ∃ e : V, e ≠ 0 ∧ e ∈ R328.Usp M ∧
      aVec M 1 * e ∈ R328.Usp M ∧ aVec M 2 * e ∈ R328.Usp M ∧
      ∀ i : Fin 2, ∃ κ : F, uOnH M (direction i) h = κ • e := by
    by_cases h00 : uOnH M (direction 0) h = 0
    · have h10 : uOnH M (direction 1) h ≠ 0 := by
        obtain ⟨i, hi⟩ := hne'
        fin_cases i
        · exact absurd h00 hi
        · exact hi
      refine ⟨_, h10, hUi 1 h, ?_, (key 1).1, fun i => ?_⟩
      · have := (R328.Usp M).neg_mem hcross
        rw [h00, mul_zero, zero_sub, neg_neg] at this
        exact this
      · fin_cases i
        · exact ⟨0, by rw [zero_smul]; exact h00⟩
        · exact ⟨1, (one_smul _ _).symm⟩
    · obtain ⟨κ, hκ⟩ := exists_smul_of_finrank_le_one hEE1 (hEEh 0) (hEEh 1) h00
      refine ⟨_, h00, hUi 0 h, (key 0).1, ?_, fun i => ?_⟩
      · have : aVec M 2 * uOnH M (direction 0) h =
            (aVec M 2 * uOnH M (direction 0) h - aVec M 1 * uOnH M (direction 1) h) +
              κ • (aVec M 1 * uOnH M (direction 0) h) := by
          rw [hκ, mul_smul_comm]; ring
        rw [this]
        exact (R328.Usp M).add_mem hcross ((R328.Usp M).smul_mem _ (key 0).1)
      · fin_cases i
        · exact ⟨1, (one_smul _ _).symm⟩
        · exact ⟨κ, hκ⟩
  -- three vectors in the plane `U`
  obtain ⟨L, hL, hL0⟩ : ∃ L : Fin 3 → F, (∀ t, affEval M L t * e t = 0) ∧ L ≠ 0 := by
    let v : Fin 3 → R328.Usp M := ![⟨e, heU⟩, ⟨aVec M 1 * e, he1⟩, ⟨aVec M 2 * e, he2⟩]
    have hdep : ¬ LinearIndependent F v := by
      intro hli
      have := hli.fintype_card_le_finrank
      simp only [Fintype.card_fin] at this
      have hu' : finrank F (R328.Usp M) = 2 := hu
      omega
    obtain ⟨gg, hgg, i, hi⟩ := Fintype.not_linearIndependent_iff.mp hdep
    refine ⟨gg, fun t => ?_, fun e' => hi (by rw [e']; rfl)⟩
    have := congrArg (fun x : R328.Usp M => (x : V) t) hgg
    simp only [Fin.sum_univ_three, v, Submodule.coe_add, Submodule.coe_smul, Pi.add_apply,
      Pi.smul_apply, smul_eq_mul, Matrix.cons_val_zero, Matrix.cons_val_one,
      Matrix.cons_val_two, Matrix.head_cons, Matrix.tail_cons, Pi.mul_apply,
      Submodule.coe_zero, Pi.zero_apply] at this
    simp only [affEval]
    linear_combination this
  let S : Submodule F V := Submodule.span F (Set.range ![e, aVec M 1 * e, aVec M 2 * e])
  have hSU : S ≤ R328.Usp M := by
    rw [Submodule.span_le]
    rintro _ ⟨j, rfl⟩
    fin_cases j
    exacts [heU, he1, he2]
  by_cases hS : R328.Usp M ≤ S
  · -- (11) and L1
    have hBR : bE M + rE M l = 4 := by omega
    have hsupp : ∀ t ∈ Om M, affEval M L t * h₀ t = 0 := by
      intro t ht
      by_cases het : e t = 0
      · have hz : ∀ x ∈ R328.Usp M, x t = 0 := by
          intro x hx
          have hxS := hS hx
          induction hxS using Submodule.span_induction with
          | mem y hy =>
            obtain ⟨j, rfl⟩ := hy
            fin_cases j <;> simp [het]
          | zero => rfl
          | add y z _ _ hy hz => simp [hy (hSU ‹_›), hz (hSU ‹_›)]
          | smul c y _ hy => simp [hy (hSU ‹_›)]
        rw [support_W (M := M) hs l hgood.1 hYl hu hBR hV ht hz, mul_zero]
      · rw [(mul_eq_zero.mp (hL t)).resolve_right het, zero_mul]
    have := support_line hm hs hV h0 L (β := ![1, 0]) (by simp)
      (fun t ht => by rw [hsupp t ht, mul_zero])
    exact hL0 this
  · -- `e` lies on one `a`-fibre
    have hS1 : finrank F S ≤ 1 := by
      by_contra hc
      apply hS
      have : S = R328.Usp M :=
        Submodule.eq_of_le_of_finrank_le hSU (by have hu' : finrank F (R328.Usp M) = 2 := hu; omega)
      rw [this]
    have heS : e ∈ S := Submodule.subset_span ⟨0, rfl⟩
    obtain ⟨α₁, hα₁⟩ := exists_smul_of_finrank_le_one hS1 heS
      (Submodule.subset_span ⟨1, rfl⟩) he0
    obtain ⟨α₂, hα₂⟩ := exists_smul_of_finrank_le_one hS1 heS
      (Submodule.subset_span ⟨2, rfl⟩) he0
    obtain ⟨t₀, ht₀⟩ : ∃ t, e t ≠ 0 := by
      by_contra hc
      push Not at hc
      exact he0 (funext hc)
    have heΩ : ∀ t, e t ≠ 0 → t ∈ Om M := fun t ht => by
      by_contra hc
      exact ht ((mem_KOn.mp (Submodule.mem_inf.mp heU).2) t hc)
    have hat : ∀ t, e t ≠ 0 → aVec M 1 t = α₁ ∧ aVec M 2 t = α₂ := by
      intro t ht
      have e1 := congrFun hα₁ t
      have e2 := congrFun hα₂ t
      simp only [Matrix.cons_val_one, Matrix.cons_val_two, Matrix.head_cons, Matrix.tail_cons,
        Pi.mul_apply, Pi.smul_apply, smul_eq_mul] at e1 e2
      exact ⟨mul_right_cancel₀ ht e1, mul_right_cancel₀ ht e2⟩
    have hbe : ∀ i : Fin 3, bVec M i * e = bVec M i t₀ • e := by
      intro i
      funext t
      simp only [Pi.mul_apply, Pi.smul_apply, smul_eq_mul]
      by_cases ht : e t = 0
      · rw [ht, mul_zero, mul_zero]
      · obtain ⟨a1, a2⟩ := hat t ht
        obtain ⟨b1, b2⟩ := hat t₀ ht₀
        rw [fiber_b_const (M := M) hF (heΩ t ht) (a1.trans b1.symm) (a2.trans b2.symm) i]
    have hsqU : ∀ i : Fin 2, cVec M i.succ * cVec M i.succ * h₀ ∈ R328.Usp M := by
      intro i
      obtain ⟨κ, hκi⟩ := hκ i
      have : cVec M i.succ * cVec M i.succ * h₀ =
          (cVec M i.succ * cVec M i.succ * h₀ - bVec M i.succ * uOnH M (direction i) h) +
            (κ * bVec M i.succ t₀) • e := by
        rw [hκi, mul_smul_comm, hbe, smul_smul]; ring
      rw [this]
      exact (R328.Usp M).add_mem (key i).2 ((R328.Usp M).smul_mem _ heU)
    have hind := sq_minors_independent M hs (mem_V0_iff.mp hV).1 h0
    have hle : Submodule.span F
        (Set.range ![cVec M 1 * cVec M 1 * h₀, cVec M 2 * cVec M 2 * h₀]) ≤ R328.Usp M := by
      rw [Submodule.span_le]
      rintro _ ⟨j, rfl⟩
      fin_cases j
      · exact hsqU 0
      · exact hsqU 1
    have hspan : R328.Usp M = Submodule.span F
        (Set.range ![cVec M 1 * cVec M 1 * h₀, cVec M 2 * cVec M 2 * h₀]) := by
      refine (Submodule.eq_of_le_of_finrank_le hle ?_).symm
      rw [finrank_span_eq_card hind]
      simp [uDim] at hu
      simp [hu]
    exact he0 (f_zero_of_sq_span hm hs hV h0 hu hspan heU he1 he2)

end BranchRZero

section Pencil

variable {K : Type*} [Field K] {V W : Type*} [AddCommMonoid V] [Module K V] [AddCommGroup W]
  [Module K W] [FiniteDimensional K W]

/-- Lower semicontinuity of the rank in a pencil: outside finitely many `t`, the rank of
`f + t g` is at least its value at `t₀`. Proof with one nonvanishing `r × r` minor of
`f + t₀ g`, which is a polynomial in `t`. -/
theorem pencil_rank_lsc (f g : V →ₗ[K] W) (t₀ : K) :
    {t : K | finrank K (LinearMap.range (f + t • g)) <
      finrank K (LinearMap.range (f + t₀ • g))}.Finite := by
  classical
  set L₀ := f + t₀ • g
  set r := finrank K (LinearMap.range L₀)
  let b : Module.Basis (Fin r) K (LinearMap.range L₀) := Module.finBasis K _
  have hpre : ∀ j, ∃ y, L₀ y = (b j : W) := fun j => (b j).2
  choose v hv using hpre
  obtain ⟨φ, hφ⟩ := LinearMap.exists_extend (b.equivFun.toLinearMap)
  have hφb : ∀ j, φ (b j : W) = Pi.single j 1 := by
    intro j
    have := LinearMap.congr_fun hφ (b j)
    simp only [LinearMap.comp_apply, Submodule.subtype_apply, LinearEquiv.coe_coe] at this
    rw [this]
    funext i
    simp [Pi.single_apply, eq_comm]
  let Pm : Matrix (Fin r) (Fin r) (Polynomial K) := fun i j =>
    Polynomial.C (φ (f (v j)) i) + Polynomial.X * Polynomial.C (φ (g (v j)) i)
  let A : K → Matrix (Fin r) (Fin r) K := fun t i j => φ ((f + t • g) (v j)) i
  have hev : ∀ t, (Pm.det).eval t = (A t).det := by
    intro t
    have := RingHom.map_det (Polynomial.evalRingHom t) Pm
    rw [Polynomial.coe_evalRingHom] at this
    rw [this]
    congr 1
    ext i j
    change Polynomial.evalRingHom t (Pm i j) = _
    simp only [Pm, A, Polynomial.coe_evalRingHom, Polynomial.eval_mul,
      Polynomial.eval_C, Polynomial.eval_X, LinearMap.add_apply, LinearMap.smul_apply, map_add,
      map_smul, Pi.add_apply, Pi.smul_apply, smul_eq_mul]
  have hA0 : A t₀ = 1 := by
    ext i j
    simp only [A]
    change φ (L₀ (v j)) i = _
    rw [hv, hφb, Pi.single_apply, Matrix.one_apply]
  have hD : Pm.det ≠ 0 := by
    intro h
    have := hev t₀
    rw [h, Polynomial.eval_zero, hA0, Matrix.det_one] at this
    exact zero_ne_one this
  refine (Polynomial.finite_setOfPred_isRoot hD).subset fun t ht => ?_
  simp only [Set.mem_ofPred_eq] at ht ⊢
  by_contra hne
  have hdet : (A t).det ≠ 0 := by rw [← hev]; exact hne
  let w : Fin r → LinearMap.range (f + t • g) := fun j => ⟨(f + t • g) (v j), ⟨v j, rfl⟩⟩
  have hli : LinearIndependent K w := by
    rw [Fintype.linearIndependent_iff]
    intro c hc
    have hc' : ∑ j, c j • (f + t • g) (v j) = 0 := by
      have := congrArg Subtype.val hc
      simpa [w] using this
    have hm : (A t).mulVec c = 0 := by
      funext i
      have := congrFun (congrArg φ hc') i
      simp only [map_sum, map_smul, Finset.sum_apply, Pi.smul_apply, smul_eq_mul,
        map_zero, Pi.zero_apply] at this
      simp only [Matrix.mulVec, dotProduct, A, Pi.zero_apply]
      rw [← this]
      exact Finset.sum_congr rfl fun j _ => mul_comm _ _
    exact congrFun (Matrix.eq_zero_of_mulVec_eq_zero hdet hm)
  have := hli.fintype_card_le_finrank
  simp only [Fintype.card_fin] at this
  omega

/-- The generic rank of a pencil: there is `t₀` with maximal rank, every `t` outside a finite
set has exactly this rank, and over an infinite field the rank of `g` (the direction `(0, 1)`)
is at most the generic rank. -/
theorem pencil_rank_generic [Infinite K] (f g : V →ₗ[K] W) :
    ∃ t₀ : K, (∀ t : K, finrank K (LinearMap.range (f + t • g)) ≤
        finrank K (LinearMap.range (f + t₀ • g))) ∧
      {t : K | finrank K (LinearMap.range (f + t • g)) ≠
        finrank K (LinearMap.range (f + t₀ • g))}.Finite ∧
      finrank K (LinearMap.range g) ≤ finrank K (LinearMap.range (f + t₀ • g)) := by
  classical
  set rk : K → ℕ := fun t => finrank K (LinearMap.range (f + t • g))
  have hbd : ∀ t, rk t ≤ finrank K W := fun t => Submodule.finrank_le _
  let P : ℕ → Prop := fun n => ∃ t, rk t = n
  have hN := Nat.findGreatest_spec (P := P) (hbd 0) ⟨0, rfl⟩
  obtain ⟨t₀, ht₀⟩ := hN
  have hmax : ∀ t, rk t ≤ rk t₀ := fun t => by
    rw [ht₀]; exact Nat.le_findGreatest (hbd t) ⟨t, rfl⟩
  have hfin : {t : K | rk t ≠ rk t₀}.Finite :=
    (pencil_rank_lsc f g t₀).subset fun t ht => lt_of_le_of_ne (hmax t) ht
  refine ⟨t₀, hmax, hfin, ?_⟩
  -- the direction `(0, 1)`
  have hS' := pencil_rank_lsc g f 0
  have hT : (Inv.inv ⁻¹' {t : K | rk t ≠ rk t₀}).Finite :=
    hfin.preimage (inv_injective.injOn)
  have hU := ((hS'.union hT).union (Set.finite_singleton (0 : K)))
  obtain ⟨s, -, hs⟩ := ((Set.infinite_univ (α := K)).sdiff hU).nonempty
  simp only [Set.mem_union, Set.mem_ofPred_eq, Set.mem_preimage, Set.mem_singleton_iff,
    not_or, not_lt, not_not] at hs
  obtain ⟨⟨h1, h2⟩, hs0⟩ := hs
  have e : g + s • f = s • (f + s⁻¹ • g) := by
    rw [smul_add, smul_smul, mul_inv_cancel₀ hs0, one_smul, add_comm]
  rw [zero_smul, add_zero, e, LinearMap.range_smul _ _ hs0] at h1
  calc finrank K (LinearMap.range g) ≤ rk s⁻¹ := h1
    _ = rk t₀ := h2

end Pencil

section Generic

variable {k : Type v} [Field k] {m r : ℕ}
variable {alg : BilinearAlgorithm k 3 2 m r}
variable {M : BilinearAlgorithm (RatFunc k) 3 2 m r}

local notation "F" => RatFunc k
local notation "V" => (Fin r → F)
local notation "H" => S8.f0N

/-- `c16_B3_branch_any` for an arbitrary good direction `λ` (same proof). -/
theorem c16_B3_branch_of_good (hm : Moves alg M) (hs : Scaled M) (hg : g M = 0) (hd : d M = 1)
    (hn : n M = 7) (hsv : s M = 3) (hB : bE M = 3) (l : Fin 2 → F) (hgood : GoodDirection M l) :
    finrank F (Isp M) ≤ 1 ∧ finrank F (Tsp M) ≤ 1 ∧
      rE M l ≤ 1 ∧ finrank F (HP2 M) ≤ 18 + 3 * finrank F (Isp M) ∧
      ((nuL M l = 1 ∧ rE M l = 0 ∧ uDim M = 1 ∧ qDim M = 1 ∧ sigL M l = 1 ∧ epsL M l = 2) ∨
       (nuL M l = 0 ∧ uDim M = 2 ∧ qDim M = 1 ∧ aU M = 1 ∧
         (rE M l = 1 → aB M = 1 ∧ epsL M l = 2 ∧ sigL M l = 2 ∧ finrank F (EE M) = 1))) := by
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
    refine ⟨hw, by omega, hR1, hHP, Or.inr ⟨hν0, by omega, by omega, by omega, ?_⟩⟩
    intro hR
    have hEE1 : 1 ≤ finrank F (EE M) := by
      have : rE M l ≤ finrank F (EE M) := rE_le_EE l
      omega
    refine ⟨by omega, by omega, by omega, by omega⟩
  · refine ⟨hw, by omega, hR1, hHP, Or.inl ⟨by omega, by omega, by omega, by omega,
      by omega, by omega⟩⟩

theorem uOnHE_pencil (t : F) :
    uOnHE M ![1, t] = uOnHE M (direction 0) + t • uOnHE M (direction 1) := by
  ext h
  simp only [uOnHE, LinearMap.domRestrict_apply, LinearMap.add_apply, LinearMap.smul_apply]
  rw [uOnH_lin]
  simp

theorem uY_pencil (t : F) :
    (onSet (Yset M)).comp (uOnH M ![1, t]) =
      (onSet (Yset M)).comp (uOnH M (direction 0)) +
        t • (onSet (Yset M)).comp (uOnH M (direction 1)) := by
  refine LinearMap.ext fun h => ?_
  simp only [LinearMap.comp_apply, LinearMap.add_apply, LinearMap.smul_apply]
  rw [uOnH_lin, map_add, map_smul, map_smul]
  simp

/-- Goal 1 applied to `C16`: outside a finite set of `t`, every direction `(1, t)` is good, and
all of them have the same `R` and the same rank of the `Y`-part of the first error on `H`
(the generic values). -/
theorem generic_good_directions (hs : Scaled M) :
    ∃ S : Finset F, ∀ t t' : F, t ∉ S → t' ∉ S →
      GoodDirection M ![1, t] ∧ rE M ![1, t] = rE M ![1, t'] ∧
      finrank F (LinearMap.range ((onSet (Yset M)).comp (uOnH M ![1, t]))) =
        finrank F (LinearMap.range ((onSet (Yset M)).comp (uOnH M ![1, t']))) := by
  classical
  let : Infinite F := infinite_ratFunc k
  obtain ⟨S₁, hS₁⟩ := exists_bad_c (M := M) hs
  obtain ⟨t₁, hmax₁, hfin₁, hg₁⟩ := pencil_rank_generic (uOnHE M (direction 0))
    (uOnHE M (direction 1))
  obtain ⟨t₂, hmax₂, hfin₂, hg₂⟩ := pencil_rank_generic
    ((onSet (Yset M)).comp (uOnH M (direction 0))) ((onSet (Yset M)).comp (uOnH M (direction 1)))
  refine ⟨S₁ ∪ hfin₁.toFinset ∪ hfin₂.toFinset, fun t t' ht ht' => ?_⟩
  simp only [Finset.mem_union, Set.Finite.mem_toFinset, Set.mem_ofPred_eq, not_or,
    not_not] at ht ht'
  obtain ⟨⟨hc, hR⟩, hY⟩ := ht
  obtain ⟨⟨-, hR'⟩, hY'⟩ := ht'
  have eR : ∀ u : F, rE M ![1, u] =
      finrank F (LinearMap.range (uOnHE M (direction 0) + u • uOnHE M (direction 1))) :=
    fun u => by rw [rE, uOnHE_pencil]
  have eY : ∀ u : F, finrank F (LinearMap.range ((onSet (Yset M)).comp (uOnH M ![1, u]))) =
      finrank F (LinearMap.range ((onSet (Yset M)).comp (uOnH M (direction 0)) +
        u • (onSet (Yset M)).comp (uOnH M (direction 1)))) := fun u => by rw [uY_pencil]
  refine ⟨⟨hS₁ t hc, fun i => ?_, fun i => ?_⟩, by rw [eR, eR, hR, hR'], by rw [eY, eY, hY, hY']⟩
  · rw [eR, hR]
    fin_cases i
    · have := hmax₁ 0
      rw [zero_smul, add_zero] at this
      exact this
    · exact hg₁
  · rw [eY, hY]
    fin_cases i
    · have := hmax₂ 0
      rw [zero_smul, add_zero] at this
      exact this
    · exact hg₂

/-- Branch list of `B = 3` for `w = 1` in characteristic 2, with Goal 4: the branch `ν = 0`,
`R = 1` falls (§5.2 by `c16_R1_u_ne_false`, §5.3/§5.4 by `c16_R1_u0_false`, with two generic
good directions from `generic_good_directions`), as does `ν = 0`, `R = 0`
(`c16_R0_nu0_false`). Only the `Y`-line branch `(ν, R, u, q, σ, ε) = (1, 0, 1, 1, 1, 2)`
remains, for every generic good direction. -/
theorem c16_B3_w1_Yline (hm : Moves alg M) (hs : Scaled M) (hF : FiberProp M)
    (hTwo : (2 : F) = 0) (hg : g M = 0) (hd : d M = 1) (hn : n M = 7) (hsv : s M = 3)
    (hB : bE M = 3) (hw : finrank F (Isp M) = 1) :
    ∃ l : Fin 2 → F, GoodDirection M l ∧ nuL M l = 1 ∧ rE M l = 0 ∧ uDim M = 1 ∧
      qDim M = 1 ∧ sigL M l = 1 ∧ epsL M l = 2 := by
  classical
  let : Infinite F := infinite_ratFunc k
  obtain ⟨S, hS⟩ := generic_good_directions (M := M) hs
  obtain ⟨t, ht⟩ := Infinite.exists_notMem_finset S
  obtain ⟨t', ht'⟩ := Infinite.exists_notMem_finset (insert t S)
  rw [Finset.mem_insert, not_or] at ht'
  obtain ⟨htt, ht'S⟩ := ht'
  obtain ⟨hgood, -, hYeq⟩ := hS t t' ht ht'S
  have hgood' := (hS t' t ht'S ht).1
  obtain ⟨h₀, hI, h0⟩ : ∃ h₀ ∈ Isp M, h₀ ≠ 0 :=
    Submodule.exists_mem_ne_zero_of_ne_bot (fun hb => by rw [hb, finrank_bot] at hw; omega)
  obtain ⟨-, -, hR1, -, hbr⟩ := c16_B3_branch_of_good hm hs hg hd hn hsv hB _ hgood
  rcases hbr with hY | ⟨hν, hu, hq, -, -⟩
  · exact ⟨_, hgood, hY⟩
  exfalso
  rcases Nat.lt_or_ge (rE M ![1, t]) 1 with h | h
  · exact c16_R0_nu0_false hm hs hTwo hg hd hB hgood hν hu hq (by omega) hI h0
  have hR : rE M ![1, t] = 1 := by omega
  have hY' : ∀ y : H M, onSet (Yset M) (uOnH M ![1, t'] y) = 0 := by
    have hz : finrank F (LinearMap.range ((onSet (Yset M)).comp (uOnH M ![1, t]))) = 0 := by
      have : LinearMap.range ((onSet (Yset M)).comp (uOnH M ![1, t])) = ⊥ := by
        rw [LinearMap.range_eq_bot]
        refine LinearMap.ext fun y => ?_
        show onSet (Yset M) (uOnH M ![1, t] y) = 0
        have hbot := Submodule.finrank_eq_zero.mp hν
        have : onSet (Yset M) (uOnH M ![1, t] y) ∈
            (LinearMap.range (directionalU M ![1, t])).map (onSet (Yset M)) :=
          ⟨_, ⟨_, rfl⟩, rfl⟩
        rw [hbot] at this
        exact (Submodule.mem_bot F).mp this
      rw [this, finrank_bot]
    rw [hYeq] at hz
    have hbot := LinearMap.range_eq_bot.mp (Submodule.finrank_eq_zero.mp hz)
    exact fun y => LinearMap.congr_fun hbot y
  by_cases hu0 : ∀ (hV : h₀ ∈ V0 M) (i : Fin 2),
      uOnH M (direction i) ⟨h₀, (mem_V0_iff.mp hV).1⟩ = 0
  · exact c16_R1_u0_false hm hs hTwo hg hd hB (Ne.symm htt) hgood hgood'.1 hν hY' hu hq hI h0 hu0
  · exact c16_R1_u_ne_false hm hs hF hTwo hg hd hB hgood hν hR hu hq hI h0 hu0

/-- `c16_B3_w1_Yline` with the fibre property of the moving frame from that of `alg`
(`moving_fiberProp`), as in `c16_B_ne_four_of_alg`. -/
theorem c16_B3_w1_Yline_of_alg (hsa : Scaled alg) (hfa : FiberProp alg) (hm : Moves alg M)
    (hs : Scaled M) (hTwo : (2 : F) = 0) (hg : g M = 0) (hd : d M = 1) (hn : n M = 7)
    (hsv : s M = 3) (hB : bE M = 3) (hw : finrank F (Isp M) = 1) :
    ∃ l : Fin 2 → F, GoodDirection M l ∧ nuL M l = 1 ∧ rE M l = 0 ∧ uDim M = 1 ∧
      qDim M = 1 ∧ sigL M l = 1 ∧ epsL M l = 2 :=
  c16_B3_w1_Yline hm hs (moving_fiberProp hsa hfa hs hm) hTwo hg hd hn hsv hB hw

end Generic

section GradE

variable {k : Type v} [Field k] {m r : ℕ}
variable {alg : BilinearAlgorithm k 3 2 m r}
variable {M : BilinearAlgorithm (RatFunc k) 3 2 m r}

local notation "F" => RatFunc k
local notation "V" => (Fin r → F)
local notation "H" => S8.f0N

set_option linter.unusedSimpArgs false in
/-- The gradient route for `R = 0` without `ν = 0`: if the first errors of both coordinate
directions vanish on `E` and `q_Y = 0`, every gradient tuple `j_∇(x)`, `x ∈ K₂(E)`, vanishes.
The row errors `eᵢ` of `theta_grad` are then zero, so `Θ(j_∇) = −u(j) ∈ K′`. -/
theorem theta_grad_E0 (hs : Scaled M)
    (hE0 : ∀ i : Fin 2, ∀ y : HE M, uOnHE M (direction i) y = 0)
    (hqY : qY M = 0) (x : Fin 6 → HE M)
    (hx : ∑ b, quadWeight M b * ((x b : H M) : V) = 0) :
    gradV M (fun b => ((x b : H M) : V)) = 0 := by
  classical
  have ha0 : aVec M 0 = 1 := basics_aVec_zero M hs
  set X : Fin 6 → V := fun b => ((x b : H M) : V) with hXdef
  have hXH (b : Fin 6) : X b ∈ H M := (x b : H M).2
  have hxs : X 0 + aVec M 1 * X 1 + aVec M 2 * X 2 + aVec M 1 * aVec M 1 * X 3 +
      aVec M 1 * aVec M 2 * X 4 + aVec M 2 * aVec M 2 * X 5 = 0 := by
    rw [← hx]
    simp only [Fin.sum_univ_succ, Fin.sum_univ_zero, quadWeight, hXdef]
    simp [add_assoc]
  have hJ (h : V) (hh : h ∈ H M) (i : Fin 3) : aVec M i * h ∈ S4BedingterAusschluss.Jspace M :=
    a_mul_H_mem_J M hs i ⟨h, hh⟩
  have hJ0 (h : V) (hh : h ∈ H M) : h ∈ S4BedingterAusschluss.Jspace M := by
    simpa [ha0] using hJ h hh 0
  have hgradJ : gradV M X ∈ J30 M := by
    refine (mem_J30 M).mpr ⟨fun i => ?_, ?_⟩
    · fin_cases i <;> simp only [gradV, Fin.zero_eta, Fin.mk_one, Fin.reduceFinMk,
        Matrix.cons_val_zero, Matrix.cons_val_one, Matrix.cons_val_two, Matrix.vecHead,
        Matrix.vecTail, Function.comp_apply, Fin.succ_zero_eq_one]
      · exact add_mem (add_mem (Submodule.smul_mem _ _ (hJ0 _ (hXH 0))) (hJ _ (hXH 1) 1))
          (hJ _ (hXH 2) 2)
      · exact add_mem (add_mem (hJ0 _ (hXH 1)) (Submodule.smul_mem _ _ (hJ _ (hXH 3) 1)))
          (hJ _ (hXH 4) 2)
      · exact add_mem (add_mem (hJ0 _ (hXH 2)) (hJ _ (hXH 4) 1))
          (Submodule.smul_mem _ _ (hJ _ (hXH 5) 2))
    · funext t
      have := congrFun hxs t
      simp only [gradV, Matrix.cons_val_zero, Matrix.cons_val_one, Matrix.cons_val_two,
        Matrix.vecHead, Matrix.vecTail, Function.comp_apply, Fin.succ_zero_eq_one,
        Pi.add_apply, Pi.mul_apply, Pi.smul_apply, smul_eq_mul, Pi.zero_apply] at this ⊢
      linear_combination 2 * this
  apply syzygy_zero_of_Theta_mem hs hgradJ
  -- the extension `g` of `π`
  obtain ⟨g, hg'⟩ := LinearMap.exists_extend (piJ M)
  have hg : ∀ (v : V) (hv : v ∈ S4BedingterAusschluss.Jspace M), g v = piJ M ⟨v, hv⟩ :=
    fun v hv => by rw [← hg']; rfl
  -- the triangle
  let TE : Fin 3 → Fin 3 → HE M := ![![x 0, x 1, x 2], ![0, x 3, x 4], ![0, 0, x 5]]
  let T : Fin 3 → Fin 3 → H M := fun i k => (TE i k : H M)
  have hT : ∀ i k, psi M (T i k) = 0 := fun i k => (TE i k).2
  let e : Fin 3 → V := fun i => uOnHE M (direction 0) (TE i 1) + uOnHE M (direction 1) (TE i 2)
  have hd0 : (direction 0 : Fin 2 → F) = ![1, 0] := rfl
  have hd1 : (direction 1 : Fin 2 → F) = ![0, 1] := rfl
  have he0 (i : Fin 3) : e i = 0 := by
    simp only [e, hE0, add_zero]
  -- the syzygy `j = T a`
  let j : Fin 3 → V := fun i => ∑ k, aVec M k * (T i k : V)
  have hjJ : j ∈ J30 M := by
    refine (mem_J30 M).mpr ⟨fun i => Submodule.sum_mem _ fun k _ => hJ _ (T i k).2 k, ?_⟩
    funext t
    have := congrFun hxs t
    simp only [j, T, TE, Fin.sum_univ_three, ha0, Matrix.cons_val_zero, Matrix.cons_val_one,
      Matrix.cons_val_two, Matrix.vecHead, Matrix.vecTail, Function.comp_apply,
      Fin.succ_zero_eq_one, Pi.add_apply, Pi.mul_apply, Pi.one_apply, Pi.zero_apply,
      ZeroMemClass.coe_zero, hXdef] at this ⊢
    linear_combination this
  -- `brentU j ∈ U`
  have hbY : onSet (Yset M) (brentU M ⟨j, hjJ⟩) = 0 := by
    have hbot : LinearMap.range ((onSet (Yset M)).comp (brentU M)) = ⊥ :=
      Submodule.finrank_eq_zero.mp hqY
    have : onSet (Yset M) (brentU M ⟨j, hjJ⟩) ∈
        LinearMap.range ((onSet (Yset M)).comp (brentU M)) := ⟨_, rfl⟩
    rw [hbot] at this
    exact (Submodule.mem_bot F).mp this
  have hbU : brentU M ⟨j, hjJ⟩ ∈ R328.Usp M :=
    ⟨(brent_pair_facts M hs _).1, (onSet_Om_of_Y_zero M hs hbY).1⟩
  have hsum : Theta M (gradV M X) = Theta M (gradV M X) - ∑ i, aVec M i * e i := by
    simp [he0]
  rw [hsum]
  convert (Kprime M).neg_mem hbU.1 using 1
  funext t
  by_cases ht : t ∈ Om M
  · have htri := triangle_coupling M hs hg T hT ht
    have hbr : brentU M ⟨j, hjJ⟩ t =
        ∑ i, aVec M i t * g (j i) t - Theta M j t := by
      have hpi (i : Fin 3) : piSyzygy M i ⟨j, hjJ⟩ = g (j i) := by
        rw [hg _ ((mem_J30 M).mp hjJ |>.1 i)]
        rfl
      simp only [brentU, LinearMap.sub_apply, LinearMap.sum_apply,
        LinearMap.comp_apply, LinearMap.mulLeft_apply, hpi, LinearMap.domRestrict_apply,
        Pi.sub_apply, Finset.sum_apply, Pi.mul_apply]
    have hgr : (fun i => ∑ k, aVec M k * ((T i k : V) + (T k i : V))) = gradV M X := by
      funext i
      fin_cases i <;>
      · simp only [T, TE, Fin.sum_univ_three, Matrix.cons_val_zero, Matrix.cons_val_one,
          Matrix.cons_val_two, Matrix.vecHead, Matrix.vecTail, Function.comp_apply,
          Fin.succ_zero_eq_one, Fin.zero_eta, Fin.mk_one, Fin.reduceFinMk, ZeroMemClass.coe_zero,
          ha0, gradV, hXdef, add_zero, mul_zero, one_mul]
        funext t'
        simp only [Pi.add_apply, Pi.mul_apply, Pi.smul_apply, Pi.one_apply, smul_eq_mul,
          Pi.zero_apply, zero_mul, zero_add, add_zero]
        ring
    rw [hgr] at htri
    simp only [Pi.sub_apply, Pi.neg_apply, Finset.sum_apply, Pi.mul_apply, e,
      Pi.add_apply]
    rw [hbr]
    change _ = -(∑ i, aVec M i t * g (j i) t - Theta M j t)
    have e0' : ∀ i, uOnHE M (direction 0) (TE i 1) = uOnH M (direction 0) (T i 1) :=
      fun _ => rfl
    have e1' : ∀ i, uOnHE M (direction 1) (TE i 2) = uOnH M (direction 1) (T i 2) :=
      fun _ => rfl
    simp only [e0', e1']
    linear_combination -htri
  · have hr1 : (coeffMat (M.alpha t)).rank = 1 := by
      have := (scaled_basics_gen M hs).2.2.2.1 t
      have hO : ¬ (coeffMat (M.alpha t)).rank = 2 := fun h => ht (satzG_mem_Om.mpr h)
      omega
    have hc := ((scaled_basics_gen M hs).2.2.2.2 t).mp hr1
    have hbi (i : Fin 3) : bVec M i t = aVec M i t * bVec M 0 t := by
      fin_cases i
      · simp [ha0]
      · have := hc.1; simp [cVec] at this; simpa using (sub_eq_zero.mp this)
      · have := hc.2; simp [cVec] at this; simpa using (sub_eq_zero.mp this)
    have heO (i : Fin 3) : e i t = 0 := by rw [he0 i]; rfl
    have hbO : brentU M ⟨j, hjJ⟩ t = 0 := mem_KOn.mp hbU.2 t ht
    simp only [Pi.sub_apply, Pi.neg_apply, Finset.sum_apply, Pi.mul_apply, heO, mul_zero,
      Finset.sum_const_zero, sub_zero, hbO, neg_zero, Theta_apply, Fin.sum_univ_three]
    simp only [Pi.add_apply, Pi.mul_apply, heO, mul_zero, add_zero, sub_zero]
    rw [hbi 1, hbi 2]
    have := congrFun hxs t
    simp only [gradV, Matrix.cons_val_zero, Matrix.cons_val_one, Matrix.cons_val_two,
      Matrix.vecHead, Matrix.vecTail, Function.comp_apply, Fin.succ_zero_eq_one,
      Pi.add_apply, Pi.mul_apply, Pi.smul_apply, smul_eq_mul, Pi.zero_apply, ha0,
      Pi.one_apply] at this ⊢
    linear_combination 2 * bVec M 0 t * this

end GradE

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
open YangBounds.Slope.Brent in
#print axioms quad_gradient_two
open YangBounds.Slope.Brent in
#print axioms sq_of_comm_zero
open YangBounds.Slope.Brent in
#print axioms grad_pair_dependent_le
open YangBounds.Slope.Brent in
#print axioms koszul_squares
open YangBounds.Slope.Brent in
#print axioms square_plane
open YangBounds.Slope.Brent in
#print axioms c16_B3_square_plane
open YangBounds.Slope.Brent in
#print axioms c16_R0_first_errors
open YangBounds.Slope.Brent in
#print axioms uOnH_liftH_comm
open YangBounds.Slope.Brent in
#print axioms f_zero_of_sq_span
open YangBounds.Slope.Brent in
#print axioms c16_R0_nu0_false
open YangBounds.Slope.Brent in
#print axioms c16_B3_branch_two
open YangBounds.Slope.Brent in
#print axioms pencil_rank_lsc
open YangBounds.Slope.Brent in
#print axioms pencil_rank_generic
open YangBounds.Slope.Brent in
#print axioms c16_B3_branch_of_good
open YangBounds.Slope.Brent in
#print axioms generic_good_directions
open YangBounds.Slope.Brent in
#print axioms first_errors_of_u_zero
open YangBounds.Slope.Brent in
#print axioms rank_contra_of_u_zero
open YangBounds.Slope.Brent in
#print axioms c16_R1_u0_false
open YangBounds.Slope.Brent in
#print axioms c16_R1_u_ne_false
open YangBounds.Slope.Brent in
#print axioms c16_B3_w1_Yline
open YangBounds.Slope.Brent in
#print axioms theta_grad_E0
open YangBounds.Slope.Brent in
#print axioms c16_B3_w1_Yline_of_alg
