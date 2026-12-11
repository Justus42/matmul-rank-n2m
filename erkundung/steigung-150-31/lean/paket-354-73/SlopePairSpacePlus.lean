module

public import YangBounds.SlopeSixtyThreeFinal
public import YangBounds.SlopeRestProfiles
import Mathlib.Algebra.Field.ZMod

@[expose] public section

/-! # The sharper pair-space row (N0+) and the slope 354/73 over every field

Prose sources: `erkundung/steigung-150-31/quadratisch/chatgpt-paarraumzeile.md` (PZ) §2.2 and
§2.5, the reading `erkundung/steigung-150-31/quadratisch/claude/fable-gegenlesung-n0plus.md`
(points 3 and 5), and `erkundung/steigung-150-31/quadratisch/chatgpt-ecke-deltaA-vier.md` §5.
Frame and notation as in `SlopePairSpace.lean`: the moving frame `Moves alg M` over
`F = k(z)`, `𝒟_S = DS`, `U_S = USp`, `X = Xcal`, a good direction `λ = (1, λ₂)`.

* `N0plus_moving` (N0+): `2s + B + R + 2a″_S ≤ 3D_S + 3ν`. The proof is that of
  `N0_moving` with one extra step. The lifted image `c_λ(c_λW′ + c₂W′)` meets `c_λU_S` only
  in `0`: an element of both is `c_λ z = c_λ f` with `z ∈ c₁H + c₂H ⊆ Z` and `f ∈ U_S ⊆ K′`;
  since `c_λ ≠ 0` on `Ω` and both `z` and `f` vanish off `Ω`, `z = f ∈ Z ∩ K′ = 0` (T7,
  `decomp_gen`). As `c_λU_S ⊆ X`, the space `X + c₂U_S` contains the direct sum of the lifted
  image and `c_λU_S`, and `dim c_λU_S = u_S`. So `u_S` is added to the left-hand side of the
  count of `N0_moving` and cancels.
* `bE_add_rE_le_eps_add_sig`: `B + R ≤ ε + σ` (the first half of `bE_add_rE_le_nu`).
* `eps_le_nu_add_uS`: `ε ≤ ν + u_S`; the kernel of the `Y`-restriction on `im u_λ` lies in
  `S ∩ K′ ∩ F^Ω = U_S`.
* `dS_le_u_add_uS_add_ell`: `D_S ≤ u + u_S + ℓ` with `ℓ = dim M_Y` (`ell`); the map
  `(f, w) ↦ f_Y` sends `𝒟_S` into `M_Y`, and its kernel lies in `U_S × U`.
* `weighted_Z354`: the certificate of PZ §2.5 in the row forms of the Lean tree, with the
  hypotheses LPQ and RET-v of `weighted_Z63`; the conclusion is `354 m ≤ 73 r`.
* `slope_354_73_moving`, `slope_354_73_algorithm_length`, `lower_bound_slope_354_73`: over
  every field, assembled as in `SlopeSixtyThreeFinal.lean`. -/

noncomputable section

namespace YangBounds.Slope.Brent

open S4BedingterAusschluss K327 Fam Fam3 Module
open R328 (Dsp Gmap cLam lVec Usp)
open scoped BigOperators

universe u

section Moving

variable {k : Type u} [Field k] {m r : ℕ}
variable {alg : BilinearAlgorithm k 3 2 m r} {M : BilinearAlgorithm (RatFunc k) 3 2 m r}

local notation "F" => RatFunc k
local notation "V" => (Fin r → F)
local notation "H" => S8.f0N

/-- `dim c_λU_S = u_S` for `c_λ ≠ 0` on `Ω`: multiplication by `c_λ` is injective on
`F^Ω ⊇ U_S`. -/
theorem finrank_map_cLam_USp (l : Fin 2 → F) (hnz : ∀ t ∈ Om M, cLam M l t ≠ 0) :
    finrank F ((USp M).map (LinearMap.mulLeft F (cLam M l))) = uS M := by
  have h := YangN3Teil3.finrank_map_add_finrank_inf_ker (LinearMap.mulLeft F (cLam M l)) (USp M)
  have hbot : USp M ⊓ LinearMap.ker (LinearMap.mulLeft F (cLam M l)) = ⊥ := by
    rw [eq_bot_iff]
    rintro f ⟨hf, hk⟩
    rw [Submodule.mem_bot]
    have hk' : cLam M l * f = 0 := hk
    funext t
    by_cases hO : t ∈ Om M
    · have ht := congrFun hk' t
      simp only [Pi.mul_apply, Pi.zero_apply] at ht
      exact (mul_eq_zero.mp ht).resolve_left (hnz t hO)
    · exact mem_KOn.mp hf.2.2 t hO
  rw [hbot, finrank_bot, add_zero] at h
  unfold uS
  exact h

/-- (N0+), PZ §2.2: for a good direction `λ = (1, λ₂)` and the second coordinate direction,
`2s + B + R + 2a″_S ≤ 3D_S + 3ν`. The proof of `N0_moving`, with the lifted image and
`c_λU_S` counted as a direct sum in `X + c₂U_S` (T7). -/
theorem N0plus_moving (hm : Moves alg M) (hs : Scaled M) (l : Fin 2 → F) (hl : l 0 = 1)
    (hgood : GoodDirection M l) :
    2 * finrank F (V0 M) + bE M + rE M l + 2 * aS M ≤ 3 * dS M + 3 * nu M l := by
  classical
  -- `Y`-ranks on `H`
  have hYl : finrank F (LinearMap.range ((onSet (Yset M)).comp (uOnH M l))) ≤ nu M l := by
    refine Submodule.finrank_mono ?_
    rintro _ ⟨y, rfl⟩
    exact ⟨_, rfl⟩
  have hY2 : finrank F (LinearMap.range ((onSet (Yset M)).comp (uOnH M (direction 1)))) ≤
      nu M l := (hgood.2.2 1).trans hYl
  -- (13): the pair map on `H` meets `U_S × 0`
  have hBR : bE M + rE M l = finrank F (LinearMap.range (directionalOnH M l)) :=
    rank_directional_H_eq M hs l hgood.1
  have hFD : LinearMap.range (directionalOnH M l) ≤ DS M := by
    rintro _ ⟨h, rfl⟩
    exact pair_mem_DS M hs l h (uOnH_mem_S hm hs l h)
  have hU0 : finrank F ((USp M).map (LinearMap.inl F V V)) = uS M :=
    (Submodule.equivMapOfInjective _ LinearMap.inl_injective _).finrank_eq.symm
  have hU0D : (USp M).map (LinearMap.inl F V V) ≤ DS M := by
    rintro _ ⟨f, hf, rfl⟩
    refine (mem_DS M).2 ⟨⟨⟨hf.2.1, (Kprime M).zero_mem⟩, ?_⟩, hf.1⟩
    change onSet (Yset M) (bVec M 0 * f - 0) = 0
    rw [sub_zero]
    exact onSet_Y_eq_zero_of_KOn M (mul_mem_KOn M _ hf.2.2)
  have eG := Submodule.finrank_sup_add_finrank_inf_eq (LinearMap.range (directionalOnH M l))
    ((USp M).map (LinearMap.inl F V V))
  have kG := Submodule.finrank_mono (sup_le hFD hU0D)
  have hInt : LinearMap.range (directionalOnH M l) ⊓ (USp M).map (LinearMap.inl F V V) ≤
      ((LinearMap.ker (wOnH M l) ⊓ LinearMap.ker ((onSet (Yset M)).comp (uOnH M l))).map
        (uOnH M l)).map (LinearMap.inl F V V) := by
    rintro _ ⟨⟨h, rfl⟩, ⟨f, hf, hfe⟩⟩
    have hfe' : (f, (0 : V)) = (uOnH M l h, wOnH M l h) := hfe
    have hu : uOnH M l h = f := (congrArg Prod.fst hfe').symm
    have hw : wOnH M l h = 0 := (congrArg Prod.snd hfe').symm
    refine ⟨uOnH M l h, ⟨h, ⟨hw, ?_⟩, rfl⟩, ?_⟩
    · change onSet (Yset M) (uOnH M l h) = 0
      rw [hu]
      exact onSet_Y_eq_zero_of_KOn M hf.2.2
    · change (uOnH M l h, (0 : V)) = (uOnH M l h, wOnH M l h)
      rw [hw]
  have kInt := Submodule.finrank_mono hInt
  have kInl := Submodule.finrank_map_le (LinearMap.inl F V V)
    ((LinearMap.ker (wOnH M l) ⊓ LinearMap.ker ((onSet (Yset M)).comp (uOnH M l))).map
      (uOnH M l))
  -- (13): removing the second `Y`-error costs at most `ν`
  have c1 := YangN3Teil3.finrank_map_add_finrank_inf_ker (uOnH M l)
    (LinearMap.ker (wOnH M l) ⊓ LinearMap.ker ((onSet (Yset M)).comp (uOnH M l)))
  have c2 := YangN3Teil3.finrank_map_add_finrank_inf_ker (uOnH M l)
    (LinearMap.ker (wOnH M l) ⊓ LinearMap.ker ((onSet (Yset M)).comp (uOnH M l)) ⊓
      LinearMap.ker ((onSet (Yset M)).comp (uOnH M (direction 1))))
  have c3 := finrank_le_inf_ker_add
    (LinearMap.ker (wOnH M l) ⊓ LinearMap.ker ((onSet (Yset M)).comp (uOnH M l)))
    ((onSet (Yset M)).comp (uOnH M (direction 1)))
  have c4 := Submodule.finrank_mono (inf_le_inf_right (LinearMap.ker (uOnH M l))
    (inf_le_left : LinearMap.ker (wOnH M l) ⊓ LinearMap.ker ((onSet (Yset M)).comp (uOnH M l)) ⊓
      LinearMap.ker ((onSet (Yset M)).comp (uOnH M (direction 1))) ≤
      LinearMap.ker (wOnH M l) ⊓ LinearMap.ker ((onSet (Yset M)).comp (uOnH M l))))
  -- (15), (16): `c₂ V₂ ⊆ X`
  have hV2 : (LinearMap.ker (wOnH M l) ⊓ LinearMap.ker ((onSet (Yset M)).comp (uOnH M l)) ⊓
      LinearMap.ker ((onSet (Yset M)).comp (uOnH M (direction 1)))).map (uOnH M l) ≤
      USp M ⊓ LinearMap.ker ((Xcal M l).mkQ.comp (LinearMap.mulLeft F (cVec M 2))) := by
    rintro _ ⟨h, ⟨⟨hw, hYl0⟩, hY20⟩, rfl⟩
    have hYl' : onSet (Yset M) (uOnH M l h) = 0 := hYl0
    refine ⟨uOnH_mem_USp hm hs l h hYl', ?_⟩
    change (Xcal M l).mkQ (cVec M 2 * uOnH M l h) = 0
    rw [Submodule.mkQ_apply, Submodule.Quotient.mk_eq_zero]
    exact c2_mem_Xcal hm hs l hl h hw hYl' hY20
  have kV2 := Submodule.finrank_mono hV2
  have d1 := YangN3Teil3.finrank_map_add_finrank_inf_ker
    ((Xcal M l).mkQ.comp (LinearMap.mulLeft F (cVec M 2))) (USp M)
  have d3 : finrank F ↥(Xcal M l ⊔ (USp M).map (LinearMap.mulLeft F (cVec M 2))) ≤
      finrank F (Xcal M l) +
        finrank F ((USp M).map ((Xcal M l).mkQ.comp (LinearMap.mulLeft F (cVec M 2)))) := by
    have hr := YangN3Teil3.finrank_map_add_finrank_inf_ker (Xcal M l).mkQ
      (Xcal M l ⊔ (USp M).map (LinearMap.mulLeft F (cVec M 2)))
    rw [Submodule.ker_mkQ, inf_eq_right.mpr le_sup_left, Submodule.map_sup,
      Submodule.mkQ_map_self, bot_sup_eq, ← Submodule.map_comp] at hr
    omega
  have dX : finrank F (Xcal M l) ≤ 2 * finrank F (Mcal M) + uS M := by
    have a1 := Submodule.finrank_add_le_finrank_add_finrank
      (Mcal M ⊔ (Mcal M).map (LinearMap.mulLeft F (lVec M l)))
      ((USp M).map (LinearMap.mulLeft F (cLam M l)))
    have a2 := Submodule.finrank_add_le_finrank_add_finrank (Mcal M)
      ((Mcal M).map (LinearMap.mulLeft F (lVec M l)))
    have a3 := Submodule.finrank_map_le (LinearMap.mulLeft F (lVec M l)) (Mcal M)
    have a4 := Submodule.finrank_map_le (LinearMap.mulLeft F (cLam M l)) (USp M)
    show finrank F ↥(Mcal M ⊔ (Mcal M).map (LinearMap.mulLeft F (lVec M l)) ⊔
      (USp M).map (LinearMap.mulLeft F (cLam M l))) ≤ _
    unfold uS
    omega
  -- (17), (18): the lift on `W' = {h ∈ W : u_λ(h)|_Y = 0}`
  have w1 := finrank_le_inf_ker_add (V0H M) ((onSet (Yset M)).comp (uOnH M l))
  have w2 := finrank_V0H M
  let W' : Submodule F (H M) := V0H M ⊓ LinearMap.ker ((onSet (Yset M)).comp (uOnH M l))
  let T : (W' × W') →ₗ[F] V := (LinearMap.mulLeft F (cLam M l)).comp
    ((LinearMap.mulLeft F (cLam M l)).comp
        ((H M).subtype.comp (W'.subtype.comp (LinearMap.fst F W' W'))) +
      (LinearMap.mulLeft F (cVec M 2)).comp
        ((H M).subtype.comp (W'.subtype.comp (LinearMap.snd F W' W'))))
  have hTapply (p : W' × W') : T p =
      cLam M l * (cLam M l * ((p.1 : H M) : V) + cVec M 2 * ((p.2 : H M) : V)) := rfl
  have hTinj : Function.Injective T := by
    refine (injective_iff_map_eq_zero _).mpr fun p hp => ?_
    rw [hTapply] at hp
    have hz : cLam M l * ((p.1 : H M) : V) + cVec M 2 * ((p.2 : H M) : V) = 0 := by
      funext t
      have ht := congrFun hp t
      simp only [Pi.mul_apply, Pi.add_apply, Pi.zero_apply] at ht ⊢
      by_cases hO : t ∈ Om M
      · exact (mul_eq_zero.mp ht).resolve_left (hgood.1 t hO)
      · have h1 : cLam M l t = 0 := by
          simp [cLam, cVec_zero_off_Om M hs hO]
        rw [h1, cVec_zero_off_Om M hs hO 2]
        ring
    have hz' : cVec M 1 * ((p.1 : H M) : V) +
        cVec M 2 * (l 1 • ((p.1 : H M) : V) + ((p.2 : H M) : V)) = 0 := by
      rw [← hz]
      funext t
      simp only [cLam, hl, Pi.add_apply, Pi.mul_apply, Pi.smul_apply, smul_eq_mul, one_mul]
      ring
    obtain ⟨h1, h2⟩ := c_comb_injective M hs (p.1 : H M).2
      ((S8.f0N M).add_mem ((S8.f0N M).smul_mem _ (p.1 : H M).2) (p.2 : H M).2) hz'
    rw [h1, smul_zero, zero_add] at h2
    exact Prod.ext (Subtype.ext (Subtype.ext h1)) (Subtype.ext (Subtype.ext h2))
  have hTrange : LinearMap.range T ≤
      Xcal M l ⊔ (USp M).map (LinearMap.mulLeft F (cVec M 2)) := by
    rintro _ ⟨p, rfl⟩
    have m1 := lift_mem hm hs l l (p.1 : H M) p.1.2.1 p.1.2.2
    have m2 := lift_mem hm hs l (direction 1) (p.2 : H M) p.2.2.1 p.2.2.2
    rw [cLam_direction M 1] at m2
    have u1 := uOnH_mem_USp hm hs l (p.1 : H M) p.1.2.2
    have u2 := uOnH_mem_USp hm hs l (p.2 : H M) p.2.2.2
    have e : T p =
        (cLam M l * (cLam M l * ((p.1 : H M) : V)) - cLam M l * uOnH M l (p.1 : H M)) +
          cLam M l * uOnH M l (p.1 : H M) +
        ((cVec M (Fin.succ 1) * (cLam M l * ((p.2 : H M) : V)) -
            cVec M (Fin.succ 1) * uOnH M l (p.2 : H M)) +
          cVec M 2 * uOnH M l (p.2 : H M)) := by
      rw [hTapply]
      have h2 : (Fin.succ 1 : Fin 3) = 2 := rfl
      rw [h2]
      ring
    rw [e]
    refine Submodule.add_mem _ (Submodule.add_mem _ ?_ ?_) (Submodule.add_mem _ ?_ ?_)
    · exact Submodule.mem_sup_left (Submodule.mem_sup_left m1)
    · exact Submodule.mem_sup_left (Submodule.mem_sup_right ⟨_, u1, rfl⟩)
    · exact Submodule.mem_sup_left (Submodule.mem_sup_left m2)
    · exact Submodule.mem_sup_right ⟨_, u2, rfl⟩
  have : Module.Free F W' := @Module.Free.of_divisionRing F W' _ (Submodule.addCommGroup _) _
  have hTdim : finrank F (LinearMap.range T) =
      2 * finrank F ↥(V0H M ⊓ LinearMap.ker ((onSet (Yset M)).comp (uOnH M l))) := by
    rw [LinearMap.finrank_range_of_inj hTinj, Module.finrank_prod]
    ring
  -- (N0+): the lifted image and `c_λU_S` are independent inside `X + c₂U_S`
  have hcU : (USp M).map (LinearMap.mulLeft F (cLam M l)) ≤
      Xcal M l ⊔ (USp M).map (LinearMap.mulLeft F (cVec M 2)) :=
    (le_sup_right : (USp M).map (LinearMap.mulLeft F (cLam M l)) ≤ Xcal M l).trans le_sup_left
  have hdisj : LinearMap.range T ⊓ (USp M).map (LinearMap.mulLeft F (cLam M l)) = ⊥ := by
    rw [eq_bot_iff]
    rintro y ⟨⟨p, rfl⟩, ⟨f, hf, hfe⟩⟩
    rw [Submodule.mem_bot]
    set z : V := cLam M l * ((p.1 : H M) : V) + cVec M 2 * ((p.2 : H M) : V) with hzdef
    have hTz : T p = cLam M l * z := hTapply p
    have hfe' : cLam M l * f = cLam M l * z := hfe.trans hTz
    have hzf : z = f := by
      funext t
      by_cases hO : t ∈ Om M
      · have ht := congrFun hfe' t
        simp only [Pi.mul_apply] at ht
        exact (mul_left_cancel₀ (hgood.1 t hO) ht).symm
      · have hf0 : f t = 0 := mem_KOn.mp hf.2.2 t hO
        have h1 : cLam M l t = 0 := by
          simp [cLam, cVec_zero_off_Om M hs hO]
        rw [hf0, hzdef]
        simp only [Pi.add_apply, Pi.mul_apply, h1, cVec_zero_off_Om M hs hO 2, zero_mul,
          add_zero]
    have hzK : z ∈ Kprime M := hzf ▸ hf.2.1
    have hzZ : z ∈ Z M := by
      have e : z = cVec M 1 * ((p.1 : H M) : V) +
          cVec M 2 * (l 1 • ((p.1 : H M) : V) + ((p.2 : H M) : V)) := by
        rw [hzdef]
        funext t
        simp only [cLam, hl, Pi.add_apply, Pi.mul_apply, Pi.smul_apply, smul_eq_mul, one_mul]
        ring
      rw [e]
      exact c_comb_mem_Z M hs (p.1 : H M).2
        ((S8.f0N M).add_mem ((S8.f0N M).smul_mem _ (p.1 : H M).2) (p.2 : H M).2)
    have hz0 : z = 0 :=
      Submodule.disjoint_def.mp (decomp_gen M hs).2.2.2.2.1 z hzZ hzK
    rw [hTz, hz0, mul_zero]
  have eTU := Submodule.finrank_sup_add_finrank_inf_eq (LinearMap.range T)
    ((USp M).map (LinearMap.mulLeft F (cLam M l)))
  rw [hdisj, finrank_bot, add_zero, finrank_map_cLam_USp l hgood.1] at eTU
  have kTU := Submodule.finrank_mono (sup_le hTrange hcU)
  have hMa := finrank_Mcal_add_aS M hs
  unfold dS uS at *
  omega

/-- `B + R ≤ ε + σ` for a direction with `c_λ ≠ 0` on `Ω` (the first half of
`bE_add_rE_le_nu`). -/
theorem bE_add_rE_le_eps_add_sig (hs : Scaled M) (l : Fin 2 → F)
    (hnz : ∀ t ∈ Om M, cLam M l t ≠ 0) :
    (bE M : ℤ) + rE M l ≤
      (epsilon M l : ℤ) + finrank F ((LinearMap.ker (directionalU M l)).map (directionalW M l)) := by
  have he := rank_directional_H_eq M hs l hnz
  have hle := Submodule.finrank_mono
    (LinearMap.range_comp_le_range (Submodule.inclusion (f0N_le_HLambda M l)) (directionalF M l))
  change finrank F (LinearMap.range (directionalOnH M l)) ≤ _ at hle
  have hp := finrank_pair_eq' (directionalU M l) (directionalW M l)
  change finrank F (LinearMap.range (directionalF M l)) = _ at hp
  unfold epsilon
  omega

/-- `ε ≤ ν + u_S`, the sharper form of `eps_le_nu_add_u`: in the moving frame the image of
`u_λ` lies in `S` (L2), so the kernel of its `Y`-restriction lies in `S ∩ K′ ∩ F^Ω = U_S`. -/
theorem eps_le_nu_add_uS (hm : Moves alg M) (hs : Scaled M) (l : Fin 2 → F) :
    (epsilon M l : ℤ) ≤ nu M l + uS M := by
  have hr := YangN3Teil3.finrank_map_add_finrank_inf_ker (onSet (K := F) (Yset M))
    (LinearMap.range (directionalU M l))
  rw [inf_ker_onSet_Y M hs] at hr
  have hle : LinearMap.range (directionalU M l) ⊓ KOn (Om M) ≤ USp M := by
    rintro _ ⟨⟨h, rfl⟩, hO⟩
    refine ⟨directionalU_mem_S hm hs l h, ?_, hO⟩
    rw [(dirU_eq M hs l h).1]
    exact (Kprime M).neg_mem (brent_pair_facts M hs _).1
  have h1 := Submodule.finrank_mono hle
  have hnu : nu M l = finrank F ((LinearMap.range (directionalU M l)).map (onSet (Yset M))) := by
    unfold nu
    rw [LinearMap.range_comp]
  unfold epsilon uS
  omega

/-- `D_S ≤ u + u_S + ℓ` with `ℓ = dim M_Y`: the map `(f, w) ↦ f_Y` sends `𝒟_S` into `M_Y`, its
kernel has first components in `U_S` and, for first component `0`, second components in `U`. -/
theorem dS_le_u_add_uS_add_ell (hs : Scaled M) :
    (dS M : ℤ) ≤ uU M + uS M + ell M := by
  let φ : V × V →ₗ[F] V := (onSet (Yset M)).comp (LinearMap.fst F V V)
  have e1 := YangN3Teil3.finrank_map_add_finrank_inf_ker φ (DS M)
  have e2 := YangN3Teil3.finrank_map_add_finrank_inf_ker (LinearMap.fst F V V)
    (DS M ⊓ LinearMap.ker φ)
  have h1 : (DS M).map φ ≤ MY M := by
    rintro _ ⟨p, hp, rfl⟩
    obtain ⟨⟨⟨hf, hw⟩, hY⟩, -⟩ := (mem_DS M).1 hp
    refine Submodule.mem_inf.mpr ⟨⟨p.1, hf, rfl⟩, ⟨p.2, decomp_Kprime_le_Kpp M hw, ?_⟩⟩
    have hY' : onSet (Yset M) (bVec M 0 * p.1 - p.2) = 0 := hY
    rw [map_sub, onSet_mul, sub_eq_zero] at hY'
    exact hY'.symm
  have h2 : (DS M ⊓ LinearMap.ker φ).map (LinearMap.fst F V V) ≤ USp M := by
    rintro _ ⟨p, ⟨hp, hφ⟩, rfl⟩
    obtain ⟨⟨⟨hf, -⟩, -⟩, hfS⟩ := (mem_DS M).1 hp
    have hY : onSet (Yset M) p.1 = 0 := hφ
    exact ⟨hfS, hf, (onSet_Om_of_Y_zero M hs hY).1⟩
  have h3 : DS M ⊓ LinearMap.ker φ ⊓ LinearMap.ker (LinearMap.fst F V V) ≤
      (Usp M).map (LinearMap.inr F V V) := by
    rintro ⟨f, w⟩ ⟨⟨hp, -⟩, hf0⟩
    have hf0' : f = 0 := hf0
    subst hf0'
    obtain ⟨⟨⟨-, hw⟩, hY⟩, -⟩ := (mem_DS M).1 hp
    have hY' : onSet (Yset M) w = 0 := by
      have h4 : onSet (Yset M) (bVec M 0 * 0 - w) = 0 := hY
      rwa [mul_zero, zero_sub, map_neg, neg_eq_zero] at h4
    exact ⟨w, ⟨hw, (onSet_Om_of_Y_zero M hs hY').1⟩, rfl⟩
  have k1 := Submodule.finrank_mono h1
  have k2 := Submodule.finrank_mono h2
  have k3 := Submodule.finrank_mono h3
  have k4 := Submodule.finrank_map_le (LinearMap.inr F V V) (Usp M)
  unfold dS uU uS ell
  omega

/-- The certificate of PZ §2.5 in the row forms of the Lean tree, with a natural number `δ` in
place of `δ_T` and the hypotheses LPQ and RET-v of `weighted_Z63`. Rows and weights (in the
form `lhs − rhs`, the target `5·354 m ≤ 5·73 r`): `DIM1` −25, `DIM2` −6, `v = n − s` 20,
`ell_eq` 15, `rank_EE_le` 5, `bE_add_rE_le_eps_add_sig` 20, `nu_add_sigma_le` 20, `qOm_le` 50,
`uS_add_nu_le` 25, `dS_le` 10, `rE_le_aS` 5, `qY_le_ell` 10, `quadratic_target_bound` 5,
LPQ 5, RET-v 5, `N0plus_moving` 5, `eps_le_nu_add_uS` 20, `dS_le_u_add_uS_add_ell` 5, and the
nonnegativity of `e` 140, `h*` 55, `a″_S` 5. -/
theorem weighted_Z354 (hm : Moves alg M) (hs : Scaled M) (l : Fin 2 → F) (hl : l 0 = 1)
    (hgood : GoodDirection M l) (δ : ℕ)
    (hLPQ : 6 * (n M - (bE M : ℤ)) ≤
      (finrank F (HP2 M) : ℤ) + (qY M : ℤ) + 3 * (finrank F (EE M) : ℤ) + (δ : ℤ))
    (hRET : (δ : ℤ) ≤ (n M - (bE M : ℤ)) + 4 * v M + (qY M : ℤ) + 4 * (rE M l : ℤ) -
      2 * (finrank F (EE M) : ℤ) + 2 * (nu M l : ℤ)) :
    354 * (m : ℤ) ≤ 73 * (r : ℤ) := by
  have hN0 := N0plus_moving hm hs l hl hgood
  have hN0' : 2 * s M + (bE M : ℤ) + (rE M l : ℤ) + 2 * (aS M : ℤ) ≤
      3 * (dS M : ℤ) + 3 * (nu M l : ℤ) := by
    unfold s
    exact_mod_cast hN0
  have hEE : (finrank F (EE M) : ℤ) ≤ 2 * (rE M l : ℤ) := by
    exact_mod_cast rank_EE_le M l hgood
  have hBR := bE_add_rE_le_eps_add_sig hs l hgood.1
  have hνσ := nu_add_sigma_le hm hs l hgood.1
  have hε := eps_le_nu_add_uS hm hs l
  have hq := qOm_le (M := M) hs
  have huS := uS_add_nu_le hm hs l
  have hdS := dS_le (M := M) hs
  have hdS' := dS_le_u_add_uS_add_ell (M := M) hs
  have hRa : (rE M l : ℤ) ≤ (aS M : ℤ) := by exact_mod_cast rE_le_aS hm hs l
  have hQ12 := quadratic_target_bound (M := M)
  have hqY : (qY M : ℤ) ≤ (ell M : ℤ) := by exact_mod_cast qY_le_ell (M := M) hs
  have hell := ell_eq (M := M) hs
  have hqq : (qDim M : ℤ) = (qOm M : ℤ) := rfl
  have huu : (uDim M : ℤ) = (uU M : ℤ) := rfl
  obtain ⟨hDIM1, hDIM2⟩ := slope_dimension_identities (M := M) hs
  obtain ⟨-, -, -, he, hh⟩ := koszul_defects_nonneg (M := M) hs
  have hx : x M = 5 * (r : ℤ) - 24 * (m : ℤ) := rfl
  have hvn : v M = n M - s M := rfl
  have h0aS : (0 : ℤ) ≤ aS M := Int.natCast_nonneg _
  rw [hqq, huu] at hell
  rw [hx] at hDIM1 hDIM2
  have key : 5 * (354 * (m : ℤ)) ≤ 5 * (73 * (r : ℤ)) := by
    linear_combination -25 * hDIM1 - 6 * hDIM2 + 20 * hvn + 15 * hell + 5 * hEE + 20 * hBR +
      20 * hνσ + 50 * hq + 25 * huS + 10 * hdS + 5 * hRa + 10 * hqY + 5 * hQ12 + 5 * hLPQ +
      5 * hRET + 5 * hN0' + 20 * hε + 5 * hdS' + 140 * he + 55 * hh + 5 * h0aS
  omega

/-- The slope 354/73 in the moving frame for `2 ≠ 0`: `δ = 0` as in
`slope_63_13_moving_ne_two`. -/
theorem slope_354_73_moving_ne_two (hm : Moves alg M) (hs : Scaled M) (hTwo : (2 : k) ≠ 0) :
    354 * (m : ℤ) ≤ 73 * (r : ℤ) := by
  let : Infinite F := infinite_ratFunc k
  have hTwo' : (2 : F) ≠ 0 := two_ne_zero_ratFunc hTwo
  obtain ⟨t, hgood⟩ := exists_good_direction M (k := F) hs
  set l : Fin 2 → F := ![1, algebraMap F F t] with hldef
  have hLPQ := quadratic_dimension_budget M hs hTwo'
  have hB := bE_le_n (M := M)
  have hEE : (finrank F (EE M) : ℤ) ≤ 2 * (rE M l : ℤ) := by
    exact_mod_cast rank_EE_le M l hgood
  obtain ⟨hv, -, -, -, -⟩ := koszul_defects_nonneg (M := M) hs
  have h1 : (0 : ℤ) ≤ qY M := Int.natCast_nonneg _
  have h2 : (0 : ℤ) ≤ nu M l := Int.natCast_nonneg _
  refine weighted_Z354 hm hs l (by simp [l]) hgood 0 (by push_cast; linarith) ?_
  push_cast
  linarith

/-- The slope 354/73 in the moving frame for `2 = 0`: `δ = dim 𝒟′`, LPQ is
`quadratic_budget_two` and RET-v is `ret_v`, as in `slope_63_13_moving_two`. -/
theorem slope_354_73_moving_two (hm : Moves alg M) (hs : Scaled M) (hTwo : (2 : k) = 0) :
    354 * (m : ℤ) ≤ 73 * (r : ℤ) := by
  let : Infinite F := infinite_ratFunc k
  have hTwo' : (2 : F) = 0 := by
    rw [← map_ofNat (algebraMap k F) 2, hTwo, map_zero]
  obtain ⟨t, ht, hgood⟩ := exists_good_direction' M (k := F) hs
  have ht' : algebraMap F F t ≠ 0 := by
    rwa [Algebra.algebraMap_self, RingHom.id_apply]
  exact weighted_Z354 hm hs ![1, algebraMap F F t] (by simp) hgood _
    (quadratic_budget_two hm hs hTwo') (ret_v hm hTwo' _ ht' hgood)

/-- The slope 354/73 in the moving frame, over every field. -/
theorem slope_354_73_moving (hm : Moves alg M) (hs : Scaled M) :
    354 * (m : ℤ) ≤ 73 * (r : ℤ) := by
  by_cases hTwo : (2 : k) = 0
  · exact slope_354_73_moving_two hm hs hTwo
  · exact slope_354_73_moving_ne_two hm hs hTwo

end Moving

end YangBounds.Slope.Brent

namespace YangBounds

open Slope Slope.Brent K327 Module

universe u

/-- Every algorithm for `⟨3,2,m⟩` over a field has length `r` with `354 m ≤ 73 r`. -/
theorem slope_354_73_algorithm_length (K : Type u) [Field K] {m r : ℕ}
    (alg : BilinearAlgorithm K 3 2 m r) : 354 * m ≤ 73 * r := by
  classical
  let : Infinite (RatFunc K) := infinite_ratFunc K
  let base := alg.baseChange (RatFunc K)
  let r' := (Finset.univ.filter fun i => base.alpha i ≠ 0).card
  let trimmed : BilinearAlgorithm (RatFunc K) 3 2 m r' := YangN3Teil2.removeZeroAlpha base
  have htrimmed : ∀ i, trimmed.alpha i ≠ 0 := YangN3Teil2.removeZeroAlpha_alpha_ne_zero base
  have hUpper : r' ≤ r := YangN3Teil2.removeZeroAlpha_length_le base
  obtain ⟨scaled, hs, -, -⟩ := Fam.frame_gen trimmed htrimmed
  obtain ⟨M, hsM, hMoves⟩ := exists_moving_frame scaled hs
  have h := slope_354_73_moving hMoves hsM
  omega

/-- `354 m ≤ 73 R_K(⟨3,2,m⟩)` over every field. -/
theorem lower_bound_slope_354_73 (K : Type u) [Field K] (m : ℕ) :
    354 * m ≤ 73 * YangBounds.tensorRank K 3 2 m := by
  obtain ⟨alg⟩ := tensorRank_attained (K := K) (n := 3) (l := 2) (m := m)
  exact slope_354_73_algorithm_length K alg

/-- Instance over `ZMod 2`. -/
example (m : ℕ) : 354 * m ≤ 73 * YangBounds.tensorRank (ZMod 2) 3 2 m :=
  lower_bound_slope_354_73 (ZMod 2) m

/-- Instance over `ZMod 3`. -/
example (m : ℕ) : 354 * m ≤ 73 * YangBounds.tensorRank (ZMod 3) 3 2 m :=
  lower_bound_slope_354_73 (ZMod 3) m

end YangBounds

open YangBounds.Slope.Brent in
#print axioms finrank_map_cLam_USp
open YangBounds.Slope.Brent in
#print axioms N0plus_moving
open YangBounds.Slope.Brent in
#print axioms bE_add_rE_le_eps_add_sig
open YangBounds.Slope.Brent in
#print axioms eps_le_nu_add_uS
open YangBounds.Slope.Brent in
#print axioms dS_le_u_add_uS_add_ell
open YangBounds.Slope.Brent in
#print axioms weighted_Z354
open YangBounds.Slope.Brent in
#print axioms slope_354_73_moving_ne_two
open YangBounds.Slope.Brent in
#print axioms slope_354_73_moving_two
open YangBounds.Slope.Brent in
#print axioms slope_354_73_moving
#print axioms YangBounds.slope_354_73_algorithm_length
#print axioms YangBounds.lower_bound_slope_354_73
