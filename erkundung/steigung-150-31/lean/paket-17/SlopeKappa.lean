module

public import YangBounds.SlopeTwentyOne

@[expose] public section

/-! # The slope 402/83 over every field

Prose sources: `erkundung/steigung-150-31/quadratisch/claudecode-606-char2.md`, §2.3 (Lemma R43),
and `erkundung/steigung-150-31/quadratisch/chatgpt-gegenlesung-r43.md`, §1, §4, §5.2, §6.

* `C_T = c₁T + c₂T` is the image of the pair map `tPair` on `T × T`; it has dimension `2t`.
* `κ = dim((ψ(H) + C_T)/C_T)` (`kappa`), with `κ ≤ B` and `κ + 2t ≤ B + dim EE`.
* R43: `s ≤ t + 3κ + 4ν` for a good direction (`s_le_R43`).
* Q19 without halving: `B + R ≤ ε + σ ≤ 2g + 4d - ν` (`bE_add_rE_le_nu`).
* (C8) `3s ≤ 8g + 16d - 2ν - R`, (C1) `18m + 35v + 15g + 160e + 65h* + 20ν + 10R ≤ 83x`,
  hence `402 m ≤ 83 r`.

No statement uses an assumption on the characteristic. -/

noncomputable section

namespace YangBounds.Slope.Brent

open S4BedingterAusschluss K327 Fam Fam3 Module
open R328 (cLam lVec Usp)
open scoped BigOperators

universe u

/-- Rank-nullity on a subspace: `dim S ≤ dim (S ∩ ker f) + rk f`. -/
theorem finrank_le_inf_ker_add {K : Type*} [Field K] {A P : Type*} [AddCommGroup A] [Module K A]
    [FiniteDimensional K A] [AddCommGroup P] [Module K P] [FiniteDimensional K P]
    (S : Submodule K A) (f : A →ₗ[K] P) :
    finrank K S ≤ finrank K ↥(S ⊓ LinearMap.ker f) + finrank K (LinearMap.range f) := by
  have h := YangN3Teil3.finrank_map_add_finrank_inf_ker f S
  have h2 := Submodule.finrank_mono (LinearMap.map_le_range (f := f) (p := S))
  omega

section Fixed

variable {K : Type u} [Field K] {m r : ℕ}
variable (M : BilinearAlgorithm K 3 2 m r)

local notation "V" => (Fin r → K)
local notation "H" => S8.f0N

/-! ### Step 1: `C_T` and `κ` -/

/-- `C_T = c₁T + c₂T`, the image of the pair map on `T × T`. -/
def CT : Submodule K V := LinearMap.range (tPair M)

/-- `dim C_T = 2t` (injectivity of the pair map, from `c_comb_Kprime`). -/
theorem finrank_CT (hs : Scaled M) : finrank K (CT M) = 2 * finrank K (Tsp M) :=
  finrank_range_tPair M hs

/-- `κ = dim((ψ(H) + C_T)/C_T)`, as the image of `ψ(H)` in `V / C_T`. -/
def kappa : ℕ := finrank K ((LinearMap.range (psi M)).map (CT M).mkQ)

/-- `κ ≤ B`. -/
theorem kappa_le_bE : kappa M ≤ bE M :=
  Submodule.finrank_map_le _ _

/-- `κ + 2t ≤ B + dim EE`, from `C_T ⊆ ψ(H) + EE|_Ω`. -/
theorem kappa_add_two_T_le (hs : Scaled M) :
    kappa M + 2 * finrank K (Tsp M) ≤ bE M + finrank K (EE M) := by
  have h1 : (LinearMap.range (psi M) ⊔ CT M).map (CT M).mkQ =
      (LinearMap.range (psi M)).map (CT M).mkQ := by
    rw [Submodule.map_sup, Submodule.mkQ_map_self, sup_bot_eq]
  have hr := YangN3Teil3.finrank_map_add_finrank_inf_ker (CT M).mkQ
    (LinearMap.range (psi M) ⊔ CT M)
  rw [Submodule.ker_mkQ, h1, inf_eq_right.mpr le_sup_right] at hr
  have hle : LinearMap.range (psi M) ⊔ CT M ≤ LinearMap.range (psi M) ⊔ tErr M :=
    sup_le le_sup_left (tPair_range_le M hs)
  have hd := Submodule.finrank_mono hle
  have hsup := Submodule.finrank_add_le_finrank_add_finrank (LinearMap.range (psi M)) (tErr M)
  have hmap := Submodule.finrank_map_le (onSet (Om M))
    ((Tsp M).map (uOnH M (direction 0)) ⊔ (Tsp M).map (uOnH M (direction 1)))
  have hX : (Tsp M).map (uOnH M (direction 0)) ⊔ (Tsp M).map (uOnH M (direction 1)) ≤ EE M :=
    sup_le_sup (T_map_le_range M _) (T_map_le_range M _)
  have hXd := Submodule.finrank_mono hX
  change finrank K (tErr M) ≤ _ at hmap
  have hCT := finrank_CT M hs
  unfold kappa bE
  omega

/-! ### Step 2: R43 -/

/-- `h ↦ a_i h` on `V₀`, as a map `V₀ → H`. -/
def liftW (i : Fin 2) : V0H M →ₗ[K] H M :=
  ((LinearMap.mulLeft K (lVec M (direction i))).comp ((H M).subtype.comp (V0H M).subtype)).codRestrict
    (H M) (fun w => lVec_mul_mem_f0N M _ w.2)

theorem liftW_eq (i : Fin 2) (w : V0H M) : liftW M i w = liftH M (direction i) w w.2 := rfl

/-- For `y ∈ T`: if `a_i y ∈ E` and `u_i(y)` vanishes on `Y`, then `y = 0`. -/
theorem T_zero_of_lift (hs : Scaled M) (i : Fin 2) (y : Tsp M)
    (hE : psi M (liftH M (direction i) y y.2.2) = 0)
    (hY : onSet (Yset M) (uOnH M (direction i) y) = 0) : (y : V) = 0 := by
  have hc := c_succ_mem M hs i y
  rw [hE, sub_zero, (onSet_Om_of_Y_zero M hs hY).2] at hc
  have hK : cVec M i.succ * ((y : H M) : V) ∈ Kprime M := by
    rw [hc]; exact uOnH_mem_Kprime M hs _ _
  fin_cases i
  · have hK' : cVec M 1 * ((y : H M) : V) + cVec M 2 * 0 ∈ Kprime M := by
      rw [mul_zero, add_zero]; exact hK
    exact (c_comb_Kprime M hs (y : H M).2 (S8.f0N M).zero_mem hK').1
  · have hK' : cVec M 1 * 0 + cVec M 2 * ((y : H M) : V) ∈ Kprime M := by
      rw [mul_zero, zero_add]; exact hK
    exact (c_comb_Kprime M hs (S8.f0N M).zero_mem (y : H M).2 hK').2

/-- R43 (§2.3 of `claudecode-606-char2.md`, §1 of the Gegenlesung): for a good direction `λ`,
`s ≤ t + 3κ + 4ν`. The seven conditions C1–C7 are kernels of linear maps on `V₀`: three
quotient maps to `V / C_T`, two `Y`-errors, and two `Y`-errors after the linear inverse of the
pair map on `C_T`. On their common kernel `ψ` vanishes. -/
theorem s_le_R43 (hs : Scaled M) (l : Fin 2 → K) (hgood : GoodDirection M l) :
    finrank K (V0 M) ≤ finrank K (Tsp M) + 3 * kappa M + 4 * nu M l := by
  classical
  -- a linear left inverse of the pair map
  obtain ⟨C, hC⟩ := (CT M).exists_isCompl
  let π : V →ₗ[K] CT M := Submodule.projectionOnto (CT M) C hC
  let e := LinearEquiv.ofInjective (tPair M) (tPair_injective M hs)
  let ρ : V →ₗ[K] Tsp M × Tsp M := e.symm.toLinearMap.comp π
  have hρ' : ∀ p, ρ (tPair M p) = p := by
    intro p
    have h1 : π (tPair M p) = e p := by
      have := Submodule.projectionOnto_apply_left hC ⟨tPair M p, ⟨p, rfl⟩⟩
      exact this.trans (Subtype.ext rfl)
    change e.symm (π (tPair M p)) = p
    rw [h1, LinearEquiv.symm_apply_apply]
  let ι : V0H M →ₗ[K] H M := (V0H M).subtype
  let q : V →ₗ[K] V ⧸ CT M := (CT M).mkQ
  let φ0 := q.comp ((psi M).comp ι)
  let φ1 := q.comp ((psi M).comp (liftW M 0))
  let φ2 := q.comp ((psi M).comp (liftW M 1))
  let φ3 := (onSet (Yset M)).comp ((uOnH M (direction 0)).comp ι)
  let φ4 := (onSet (Yset M)).comp ((uOnH M (direction 1)).comp ι)
  let φ5 := (tErrY M 0).comp ((LinearMap.snd K (Tsp M) (Tsp M)).comp (ρ.comp ((psi M).comp ι)))
  let φ6 := (tErrY M 1).comp ((LinearMap.fst K (Tsp M) (Tsp M)).comp (ρ.comp ((psi M).comp ι)))
  -- ranks
  have hq (f : V0H M →ₗ[K] H M) :
      finrank K (LinearMap.range (q.comp ((psi M).comp f))) ≤ kappa M := by
    refine Submodule.finrank_mono ?_
    rintro _ ⟨w, rfl⟩
    exact ⟨psi M (f w), LinearMap.mem_range_self _ _, rfl⟩
  have hY (i : Fin 2) :
      finrank K (LinearMap.range ((onSet (Yset M)).comp ((uOnH M (direction i)).comp ι))) ≤
        nu M l := by
    have h1 : LinearMap.range ((onSet (Yset M)).comp ((uOnH M (direction i)).comp ι)) ≤
        LinearMap.range ((onSet (Yset M)).comp (uOnH M (direction i))) := by
      rintro _ ⟨y, rfl⟩
      exact ⟨_, rfl⟩
    have h2 : LinearMap.range ((onSet (Yset M)).comp (uOnH M l)) ≤
        LinearMap.range ((onSet (Yset M)).comp (directionalU M l)) := by
      rintro _ ⟨y, rfl⟩
      exact ⟨_, rfl⟩
    have h3 := hgood.2.2 i
    have h1' := Submodule.finrank_mono h1
    have h2' := Submodule.finrank_mono h2
    unfold nu
    omega
  have hT (i : Fin 2) (f : V0H M →ₗ[K] Tsp M) :
      finrank K (LinearMap.range ((tErrY M i).comp f)) ≤ nu M l :=
    (Submodule.finrank_mono (LinearMap.range_comp_le_range _ _)).trans
      (tErrY_rank_le_nu M l hgood i)
  -- the common kernel
  let S0 : Submodule K (V0H M) := ⊤
  let S1 := S0 ⊓ LinearMap.ker φ0
  let S2 := S1 ⊓ LinearMap.ker φ1
  let S3 := S2 ⊓ LinearMap.ker φ2
  let S4 := S3 ⊓ LinearMap.ker φ3
  let S5 := S4 ⊓ LinearMap.ker φ4
  let S6 := S5 ⊓ LinearMap.ker φ5
  let S7 := S6 ⊓ LinearMap.ker φ6
  have e1 := finrank_le_inf_ker_add (A := V0H M) (P := V ⧸ CT M) S0 φ0
  have e2 := finrank_le_inf_ker_add (A := V0H M) (P := V ⧸ CT M) S1 φ1
  have e3 := finrank_le_inf_ker_add (A := V0H M) (P := V ⧸ CT M) S2 φ2
  have e4 := finrank_le_inf_ker_add (A := V0H M) (P := V) S3 φ3
  have e5 := finrank_le_inf_ker_add (A := V0H M) (P := V) S4 φ4
  have e6 := finrank_le_inf_ker_add (A := V0H M) (P := V) S5 φ5
  have e7 := finrank_le_inf_ker_add (A := V0H M) (P := V) S6 φ6
  have r0 : finrank K (LinearMap.range φ0) ≤ kappa M := hq ι
  have r1 : finrank K (LinearMap.range φ1) ≤ kappa M := hq (liftW M 0)
  have r2 : finrank K (LinearMap.range φ2) ≤ kappa M := hq (liftW M 1)
  have r3 : finrank K (LinearMap.range φ3) ≤ nu M l := hY 0
  have r4 : finrank K (LinearMap.range φ4) ≤ nu M l := hY 1
  have r5 : finrank K (LinearMap.range φ5) ≤ nu M l :=
    hT 0 ((LinearMap.snd K (Tsp M) (Tsp M)).comp (ρ.comp ((psi M).comp ι)))
  have r6 : finrank K (LinearMap.range φ6) ≤ nu M l :=
    hT 1 ((LinearMap.fst K (Tsp M) (Tsp M)).comp (ρ.comp ((psi M).comp ι)))
  have hS0 : finrank K S0 = finrank K (V0 M) := by
    rw [finrank_top, finrank_V0H]
  -- on `S7`, `ψ` vanishes
  have key : ∀ w ∈ S7, psi M (ι w) = 0 := by
    intro w hw
    simp only [S7, S6, S5, S4, S3, S2, S1, S0, Submodule.mem_inf, LinearMap.mem_ker,
      Submodule.mem_top, true_and] at hw
    obtain ⟨⟨⟨⟨⟨⟨h0, h1⟩, h2⟩, h3⟩, h4⟩, h5⟩, h6⟩ := hw
    set h : H M := ι w with hh
    have hv : (h : V) ∈ V0 M := w.2
    have mem (z : V) (hz : q z = 0) : ∃ p, tPair M p = z :=
      (Submodule.Quotient.mk_eq_zero (CT M)).1 hz
    obtain ⟨p, hp⟩ := mem _ h0
    obtain ⟨p1, hp1⟩ := mem _ h1
    obtain ⟨p2, hp2⟩ := mem _ h2
    replace hp : tPair M p = psi M h := hp
    replace hp1 : tPair M p1 = psi M (liftW M 0 w) := hp1
    replace hp2 : tPair M p2 = psi M (liftW M 1 w) := hp2
    have hρp : ρ (psi M h) = p := by rw [← hp, hρ']
    have hY0 : onSet (Yset M) (uOnH M (direction 0) h) = 0 := h3
    have hY1 : onSet (Yset M) (uOnH M (direction 1) h) = 0 := h4
    have hy5 : onSet (Yset M) (uOnH M (direction 0) (p.2 : H M)) = 0 := by
      have := h5; change tErrY M 0 (ρ (psi M h)).2 = 0 at this; rw [hρp] at this; exact this
    have hx6 : onSet (Yset M) (uOnH M (direction 1) (p.1 : H M)) = 0 := by
      have := h6; change tErrY M 1 (ρ (psi M h)).1 = 0 at this; rw [hρp] at this; exact this
    -- the lift formula in both directions
    have lift0 := psi_liftH_eq M hs (direction 0) h hv
    have lift1 := psi_liftH_eq M hs (direction 1) h hv
    rw [lVec_direction, cLam_direction, (onSet_Om_of_Y_zero M hs hY0).2] at lift0
    rw [lVec_direction, cLam_direction, (onSet_Om_of_Y_zero M hs hY1).2] at lift1
    have hl0 : psi M (liftW M 0 w) = psi M (liftH M (direction 0) h hv) := rfl
    have hl1 : psi M (liftW M 1 w) = psi M (liftH M (direction 1) h hv) := rfl
    rw [← hl0, ← hp1, ← hp, tPair_apply, tPair_apply] at lift0
    rw [← hl1, ← hp2, ← hp, tPair_apply, tPair_apply] at lift1
    -- membership of the brackets in `H`
    have aH (i : Fin 2) (z : Tsp M) : aVec M i.succ * ((z : H M) : V) ∈ H M := by
      have := (liftH M (direction i) z z.2.2).2
      rwa [show ((liftH M (direction i) z z.2.2 : H M) : V) =
        lVec M (direction i) * ((z : H M) : V) from rfl, lVec_direction] at this
    -- direction 1: `y = 0`
    have hy : ((p.2 : H M) : V) = 0 := by
      have hK : cVec M 1 * (((p1.1 : H M) : V) - aVec M 1 * ((p.1 : H M) : V) + (h : V)) +
          cVec M 2 * (((p1.2 : H M) : V) - aVec M 1 * ((p.2 : H M) : V)) ∈ Kprime M := by
        convert uOnH_mem_Kprime M hs (direction 0) h using 1
        funext t
        have := congrFun lift0 t
        simp only [Pi.add_apply, Pi.sub_apply, Pi.mul_apply, Fin.succ_zero_eq_one] at this ⊢
        linear_combination this
      have hm1 : ((p1.1 : H M) : V) - aVec M 1 * ((p.1 : H M) : V) + (h : V) ∈ H M :=
        add_mem (sub_mem (p1.1 : H M).2 (aH 0 p.1)) h.2
      have hm2 : ((p1.2 : H M) : V) - aVec M 1 * ((p.2 : H M) : V) ∈ H M :=
        sub_mem (p1.2 : H M).2 (aH 0 p.2)
      have hb := (c_comb_Kprime M hs hm1 hm2 hK).2
      have heq : liftH M (direction 0) (p.2 : H M) p.2.2.2 = (p1.2 : H M) := by
        apply Subtype.ext
        change lVec M (direction 0) * _ = _
        rw [lVec_direction]
        exact (sub_eq_zero.mp hb).symm
      have hE : psi M (liftH M (direction 0) (p.2 : H M) p.2.2.2) = 0 := by
        rw [heq]; exact p1.2.2.1
      exact T_zero_of_lift M hs 0 p.2 hE hy5
    -- direction 2: `x = 0`
    have hx : ((p.1 : H M) : V) = 0 := by
      have hK : cVec M 1 * (((p2.1 : H M) : V) - aVec M 2 * ((p.1 : H M) : V)) +
          cVec M 2 * (((p2.2 : H M) : V) - aVec M 2 * ((p.2 : H M) : V) + (h : V)) ∈
            Kprime M := by
        convert uOnH_mem_Kprime M hs (direction 1) h using 1
        funext t
        have := congrFun lift1 t
        simp only [Pi.add_apply, Pi.sub_apply, Pi.mul_apply, Fin.succ_one_eq_two] at this ⊢
        linear_combination this
      have hm1 : ((p2.1 : H M) : V) - aVec M 2 * ((p.1 : H M) : V) ∈ H M :=
        sub_mem (p2.1 : H M).2 (aH 1 p.1)
      have hm2 : ((p2.2 : H M) : V) - aVec M 2 * ((p.2 : H M) : V) + (h : V) ∈ H M :=
        add_mem (sub_mem (p2.2 : H M).2 (aH 1 p.2)) h.2
      have hb := (c_comb_Kprime M hs hm1 hm2 hK).1
      have heq : liftH M (direction 1) (p.1 : H M) p.1.2.2 = (p2.1 : H M) := by
        apply Subtype.ext
        change lVec M (direction 1) * _ = _
        rw [lVec_direction]
        exact (sub_eq_zero.mp hb).symm
      have hE : psi M (liftH M (direction 1) (p.1 : H M) p.1.2.2) = 0 := by
        rw [heq]; exact p2.1.2.1
      exact T_zero_of_lift M hs 1 p.1 hE hx6
    rw [← hp, tPair_apply, hx, hy, mul_zero, mul_zero, add_zero]
  -- `S7` embeds in `T`
  have hT7 : (S7.map (V0H M).subtype) ≤ Tsp M := by
    rintro _ ⟨w, hw, rfl⟩
    exact ⟨key w hw, w.2⟩
  have h7 := Submodule.finrank_mono hT7
  rw [Submodule.finrank_map_subtype_eq] at h7
  simp only [S7, S6, S5, S4, S3, S2, S1] at e1 e2 e3 e4 e5 e6 e7 h7
  omega

end Fixed

/-! ### The moving frame -/

section Moving

variable {k : Type u} [Field k] {m r : ℕ}
variable {alg : BilinearAlgorithm k 3 2 m r} {M : BilinearAlgorithm (RatFunc k) 3 2 m r}

local notation "F" => RatFunc k
local notation "V" => (Fin r → F)
local notation "H" => S8.f0N

/-- Step 3, Q19 without halving: `B + R ≤ ε + σ ≤ 2g + 4d - ν` for a direction with `c_λ ≠ 0`
on `Ω`, from the pair rank (`rank_directional_H_eq`, `finrank_pair_eq'`), `ε ≤ g + 2d`
(`moving_direction_bound`) and `ν + σ ≤ g + 2d` (`nu_add_sigma_le`). -/
theorem bE_add_rE_le_nu (hm : Moves alg M) (hs : Scaled M) (l : Fin 2 → F)
    (hnz : ∀ t ∈ Om M, cLam M l t ≠ 0) :
    (bE M : ℤ) + rE M l ≤ 2 * g M + 4 * d M - nu M l := by
  have he := rank_directional_H_eq M hs l hnz
  have hle := Submodule.finrank_mono
    (LinearMap.range_comp_le_range (Submodule.inclusion (f0N_le_HLambda M l)) (directionalF M l))
  change finrank F (LinearMap.range (directionalOnH M l)) ≤ _ at hle
  have hp := finrank_pair_eq' (directionalU M l) (directionalW M l)
  change finrank F (LinearMap.range (directionalF M l)) = _ at hp
  have hε := moving_direction_bound hm hs l
  unfold epsilon at hε
  have hνσ := nu_add_sigma_le hm hs l hnz
  omega

/-- Step 4, (C8): `3s ≤ 8g + 16d - 2ν - R` for a good direction. -/
theorem three_s_le (hm : Moves alg M) (hs : Scaled M) (l : Fin 2 → F)
    (hgood : GoodDirection M l) :
    3 * s M ≤ 8 * g M + 16 * d M - 2 * nu M l - rE M l := by
  have h43 := s_le_R43 M hs l hgood
  have hκ := kappa_add_two_T_le M hs
  have hsB := finrank_V0_le_T_add_bE M
  have hEE := rank_EE_le M l hgood
  have hQ := bE_add_rE_le_nu hm hs l hgood.1
  unfold s
  omega

/-- Step 4, (C1): `18m + 35v + 15g + 160e + 65h* + 20ν + 10R ≤ 83x` for a good direction. -/
theorem weighted_C1 (hm : Moves alg M) (hs : Scaled M) (l : Fin 2 → F)
    (hgood : GoodDirection M l) :
    18 * (m : ℤ) + 35 * v M + 15 * g M + 160 * e M + 65 * hStar M + 20 * nu M l +
      10 * rE M l ≤ 83 * x M := by
  have hC8 := three_s_le hm hs l hgood
  obtain ⟨hDIM1, hDIM2⟩ := slope_dimension_identities M hs
  omega

/-- The slope 402/83 in the moving frame, without an assumption on the characteristic. -/
theorem slope_402_83_moving (hm : Moves alg M) (hs : Scaled M) :
    402 * (m : ℤ) ≤ 83 * (r : ℤ) := by
  let : Infinite F := infinite_ratFunc k
  obtain ⟨t, hgood⟩ := exists_good_direction M (k := F) hs
  have hC1 := weighted_C1 hm hs _ hgood
  obtain ⟨hv, hg, hd, he, hh⟩ := koszul_defects_nonneg M hs
  have hx : x M = 5 * (r : ℤ) - 24 * (m : ℤ) := rfl
  omega

end Moving

end YangBounds.Slope.Brent

namespace YangBounds

open Slope Slope.Brent K327 Module

universe u

/-- Step 5: every algorithm for `⟨3,2,m⟩` over any field has length `r` with `402 m ≤ 83 r`. -/
theorem slope_402_83_algorithm_length (K : Type u) [Field K] {m r : ℕ}
    (alg : BilinearAlgorithm K 3 2 m r) : 402 * m ≤ 83 * r := by
  classical
  let : Infinite (RatFunc K) := infinite_ratFunc K
  let base := alg.baseChange (RatFunc K)
  let r' := (Finset.univ.filter fun i => base.alpha i ≠ 0).card
  let trimmed : BilinearAlgorithm (RatFunc K) 3 2 m r' := YangN3Teil2.removeZeroAlpha base
  have htrimmed : ∀ i, trimmed.alpha i ≠ 0 := YangN3Teil2.removeZeroAlpha_alpha_ne_zero base
  have hUpper : r' ≤ r := YangN3Teil2.removeZeroAlpha_length_le base
  obtain ⟨scaled, hs, -, -⟩ := Fam.frame_gen trimmed htrimmed
  obtain ⟨M, hsM, hMoves⟩ := exists_moving_frame scaled hs
  have h := slope_402_83_moving hMoves hsM
  omega

/-- Main theorem: `402 m ≤ 83 R_K(⟨3,2,m⟩)` over every field. -/
theorem lower_bound_slope_402_83 (K : Type u) [Field K] (m : ℕ) :
    402 * m ≤ 83 * YangBounds.tensorRank K 3 2 m := by
  obtain ⟨alg⟩ := tensorRank_attained (K := K) (n := 3) (l := 2) (m := m)
  exact slope_402_83_algorithm_length K alg

end YangBounds

open YangBounds.Slope.Brent in
#print axioms finrank_CT
open YangBounds.Slope.Brent in
#print axioms kappa_le_bE
open YangBounds.Slope.Brent in
#print axioms kappa_add_two_T_le
open YangBounds.Slope.Brent in
#print axioms s_le_R43
open YangBounds.Slope.Brent in
#print axioms bE_add_rE_le_nu
open YangBounds.Slope.Brent in
#print axioms three_s_le
open YangBounds.Slope.Brent in
#print axioms weighted_C1
open YangBounds.Slope.Brent in
#print axioms slope_402_83_moving
#print axioms YangBounds.slope_402_83_algorithm_length
#print axioms YangBounds.lower_bound_slope_402_83
