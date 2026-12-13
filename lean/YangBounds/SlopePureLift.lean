module

public import YangBounds.SlopePureReturn

@[expose] public section

noncomputable section

namespace YangBounds.Slope.Brent

open S4BedingterAusschluss K327 Fam Fam3 Module
open R328 (Gmap cLam lVec Usp)

universe u

variable {k : Type u} [Field k] {m r : ℕ}
variable {alg : BilinearAlgorithm k 3 2 m r} {M : BilinearAlgorithm (RatFunc k) 3 2 m r}

local notation "F" => RatFunc k
local notation "V" => (Fin r → F)
local notation "H" => S8.f0N

variable (M) in
/-- Project to Y, then divide out only the pure errors actually realized by brentU. -/
def residualY (l : Fin 2 → F) : H M →ₗ[F] (V ⧸ pureY M) :=
  (pureY M).mkQ.comp ((onSet (Yset M)).comp (uOnH M l))

theorem residualY_rank (hs : Scaled M) (l : Fin 2 → F) :
    finrank F (LinearMap.range (residualY M l)) + pY M ≤ qY M := by
  let R := LinearMap.range ((onSet (Yset M)).comp (brentU M))
  have hp : pureY M ≤ R := by
    rintro z ⟨⟨j, rfl⟩, hz⟩
    exact ⟨j, onSet_of_mem_KOn hz⟩
  have hd : LinearMap.range ((onSet (Yset M)).comp (uOnH M l)) ≤ R := by
    rintro _ ⟨h, rfl⟩
    obtain ⟨j, hj, -⟩ := direction_errors hs l h
    exact ⟨j, congrArg (onSet (Yset M)) hj⟩
  have hr := YangN3Teil3.finrank_map_add_finrank_inf_ker (pureY M).mkQ R
  rw [Submodule.ker_mkQ, inf_eq_right.mpr hp] at hr
  unfold residualY pY
  rw [LinearMap.range_comp]
  have hle := Submodule.finrank_mono (Submodule.map_mono (f := (pureY M).mkQ) hd)
  exact (Nat.add_le_add hle (le_refl _)).trans hr.le

/-- On the enlarged kernel we can subtract the Y projection inside the actual
first image. Its remaining Ω part is in USp, with no splitting assumption. -/
theorem residualY_kernel (hm : Moves alg M) (hs : Scaled M) (l : Fin 2 → F) (h : H M)
    (hy : h ∈ LinearMap.ker (residualY M l)) :
    onSet (Om M) (uOnH M l h) ∈ USp M := by
  let u := uOnH M l h
  have hp : onSet (Yset M) u ∈ pureY M := by
    change (pureY M).mkQ (onSet (Yset M) u) = 0 at hy
    rwa [Submodule.mkQ_apply, Submodule.Quotient.mk_eq_zero] at hy
  have he : onSet (Om M) u = u - onSet (Yset M) u := by
    funext t
    by_cases ht : t ∈ Om M
    · simp [onSet_apply, ht, R328.fas_not_mem_Y_of_Om M ht]
    · simp [onSet_apply, ht, mem_Y_of_not_mem_Om hm ht]
  obtain ⟨j, hj, -⟩ := direction_errors hs l h
  have hu : onSet (Om M) u ∈ LinearMap.range (brentU M) := by
    rw [he]
    exact (LinearMap.range (brentU M)).sub_mem ⟨j, hj⟩ hp.1
  have hk : onSet (Om M) u ∈ Kprime M := by
    obtain ⟨i, hi⟩ := hu
    rw [← hi]
    exact (brent_pair_facts M hs i).1
  refine ⟨moving_brent_range hm hu, hk, mem_KOn.mpr ?_⟩
  intro t ht
  simp [onSet_apply, ht]

/-- Keep the Ω projection in the lift identity on all of W. -/
theorem projected_lift_mem (hs : Scaled M) (l ν : Fin 2 → F) (h : H M)
    (hv : (h : V) ∈ V0 M) :
    cLam M ν * (cLam M l * (h : V)) - cLam M ν * onSet (Om M) (uOnH M l h) ∈
      actualSpace M ⊔ (actualSpace M).map (LinearMap.mulLeft F (lVec M l)) := by
  have hl := psi_liftH_eq M hs l h hv
  have e : cLam M ν * (cLam M l * (h : V)) - cLam M ν * onSet (Om M) (uOnH M l h) =
      lVec M l * (cLam M ν * psi M h) - cLam M ν * psi M (liftH M l h hv) := by
    rw [hl]
    ring
  rw [e]
  exact Submodule.sub_mem _ (Submodule.mem_sup_right ⟨_, actual_mem hs ν h, rfl⟩)
    (Submodule.mem_sup_left (actual_mem hs ν _))

/-- Row (10′). Use the injective double lift of lift_budget on the larger kernel. -/
theorem lift_budget_pure (hm : Moves alg M) (hs : Scaled M) (l : Fin 2 → F)
    (hl : l 0 = 1) (hgood : GoodDirection M l) :
    2 * finrank F (V0 M) + 2 * pY M + finrank F (lossA M l) + finrank F (lossC M l) ≤
      2 * finrank F (actualSpace M) + uS M + 2 * qY M := by
  classical
  have hY := residualY_rank hs l
  have w1 := finrank_le_inf_ker_add (V0H M) (residualY M l)
  have w2 := finrank_V0H M
  let W' : Submodule F (H M) := V0H M ⊓ LinearMap.ker (residualY M l)
  let T : (W' × W') →ₗ[F] V := (LinearMap.mulLeft F (cLam M l)).comp
    ((LinearMap.mulLeft F (cLam M l)).comp
        ((H M).subtype.comp (W'.subtype.comp (LinearMap.fst F W' W'))) +
      (LinearMap.mulLeft F (cVec M 2)).comp
        ((H M).subtype.comp (W'.subtype.comp (LinearMap.snd F W' W'))))
  have hTapply (p : W' × W') : T p =
      cLam M l * (cLam M l * ((p.1 : H M) : V) + cVec M 2 * ((p.2 : H M) : V)) := rfl
  let D := (USp M).map (LinearMap.mulLeft F (cLam M l))
  have hTinj : Function.Injective (D.mkQ.comp T) := by
    refine (injective_iff_map_eq_zero _).mpr fun p hp => ?_
    rw [LinearMap.comp_apply, Submodule.mkQ_apply, Submodule.Quotient.mk_eq_zero] at hp
    obtain ⟨f, hf, hfe⟩ := hp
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
    have e : z = cVec M 1 * ((p.1 : H M) : V) +
        cVec M 2 * (l 1 • ((p.1 : H M) : V) + ((p.2 : H M) : V)) := by
      rw [hzdef]
      funext t
      simp only [cLam, hl, Pi.add_apply, Pi.mul_apply, Pi.smul_apply, smul_eq_mul, one_mul]
      ring
    rw [e] at hzK
    obtain ⟨h1, h2⟩ := c_comb_Kprime M hs (p.1 : H M).2
      ((S8.f0N M).add_mem ((S8.f0N M).smul_mem _ (p.1 : H M).2) (p.2 : H M).2) hzK
    rw [h1, smul_zero, zero_add] at h2
    exact Prod.ext (Subtype.ext (Subtype.ext h1)) (Subtype.ext (Subtype.ext h2))
  have hTrange : LinearMap.range T ≤ liftTarget M l := by
    rintro _ ⟨p, rfl⟩
    have m1 := projected_lift_mem hs l l (p.1 : H M) p.1.2.1
    have m2 := projected_lift_mem hs l (direction 1) (p.2 : H M) p.2.2.1
    rw [cLam_direction M 1] at m2
    have u1 := residualY_kernel hm hs l (p.1 : H M) p.1.2.2
    have u2 := residualY_kernel hm hs l (p.2 : H M) p.2.2.2
    have e : T p =
        (cLam M l * (cLam M l * ((p.1 : H M) : V)) - cLam M l * onSet (Om M) (uOnH M l (p.1 : H M))) +
          cLam M l * onSet (Om M) (uOnH M l (p.1 : H M)) +
        ((cVec M (Fin.succ 1) * (cLam M l * ((p.2 : H M) : V)) -
            cVec M (Fin.succ 1) * onSet (Om M) (uOnH M l (p.2 : H M))) +
          cVec M 2 * onSet (Om M) (uOnH M l (p.2 : H M))) := by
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
  have hTdim : finrank F (LinearMap.range (D.mkQ.comp T)) =
      2 * finrank F ↥(V0H M ⊓ LinearMap.ker (residualY M l)) := by
    rw [LinearMap.finrank_range_of_inj hTinj, Module.finrank_prod]
    ring
  have hD : D ≤ liftTarget M l := le_sup_right.trans le_sup_left
  have hr := YangN3Teil3.finrank_map_add_finrank_inf_ker D.mkQ (liftTarget M l)
  rw [Submodule.ker_mkQ, inf_eq_right.mpr hD] at hr
  have hd : finrank F D = uS M := finrank_map_cLam_USp l hgood.1
  rw [LinearMap.range_comp] at hTdim
  have ht := Submodule.finrank_mono (Submodule.map_mono (f := D.mkQ) hTrange)
  have hb := target_budget (M := M) l
  omega

/-- Row (11′), retaining both copies of the pure-error saving. -/
theorem brent_row_eleven_pure (hm : Moves alg M) (hs : Scaled M) (l : Fin 2 → F)
    (hl : l 0 = 1) (hgood : GoodDirection M l) :
    2 * s M + 2 * pY M + bE M + aStar M + 2 * (finrank F (EE M) : ℤ) ≤ 6 * (g M + 2 * d M) := by
  have h9 := loss_lower hm hs l hl hgood
  have h10 := lift_budget_pure hm hs l hl hgood
  have h6 := actual_budget hm hs
  obtain ⟨hf, hy⟩ := first_budget hm hs
  unfold s
  omega

end YangBounds.Slope.Brent
