module

public import YangBounds.SlopeBrentImage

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
def lossA (l : Fin 2 → F) : Submodule F V :=
  USp M ⊓ (USp M).comap (LinearMap.mulLeft F (lVec M l))

variable (M) in
def lossC (l : Fin 2 → F) : Submodule F V :=
  USp M ⊓ ((USp M).map (LinearMap.mulLeft F (cLam M l))).comap
    (LinearMap.mulLeft F (cVec M 2))

/-- Row (9). The second rank is taken on the kernel of the first map. -/
theorem loss_lower (hm : Moves alg M) (hs : Scaled M) (l : Fin 2 → F)
    (hl : l 0 = 1) (hgood : GoodDirection M l) :
    bE M + aStar M ≤ finrank F (lossA M l) + finrank F (lossC M l) +
      firstRank M + qY M := by
  let u := uOnH M (direction 1)
  let Y := (onSet (Yset M)).comp u
  let R := LinearMap.ker (uOnH M l) ⊓ LinearMap.ker Y
  let R₀ := R ⊓ LinearMap.ker u
  let C := (LinearMap.mulLeft F (cLam M l)).comp (psi M)
  have ha : R.map u ≤ lossA M l := by
    rintro _ ⟨h, ⟨hl0, hy⟩, rfl⟩
    have hu := uOnH_mem_USp hm hs (direction 1) h hy
    refine ⟨hu, ?_⟩
    have he := brentU_mix_eq M hs l hl h
    rw [LinearMap.mem_ker.mp hl0, mul_zero, sub_zero] at he
    change lVec M l * uOnH M (direction 1) h ∈ USp M
    refine ⟨moving_brent_range hm ⟨_, he⟩, ?_, mul_mem_KOn M _ hu.2.2⟩
    rw [← he]
    exact (brent_pair_facts M hs _).1
  have hc : R₀.map C ≤ lossC M l := by
    rintro _ ⟨h, ⟨⟨hl0, -⟩, hu⟩, rfl⟩
    have hw := discrepancy_zero hm hs (direction 1) h hu
    rw [cLam_direction M 1] at hw
    refine ⟨discrepancy_zero hm hs l h hl0, cVec M 2 * psi M h, hw, ?_⟩
    change cLam M l * (cVec M 2 * psi M h) = cVec M 2 * (cLam M l * psi M h)
    ring
  have hk : R₀ ⊓ LinearMap.ker C ≤ E0 M := by
    rintro h ⟨⟨⟨hl0, -⟩, hu⟩, hz⟩
    refine ⟨⟨cancel_psi l hgood h hz, ?_⟩, hu⟩
    have he : uOnH M l h = 0 := hl0
    rw [uOnH_lin, hl, one_smul, show uOnH M (direction 1) h = 0 from hu,
      smul_zero, add_zero] at he
    exact he
  have r1 := LinearMap.finrank_range_add_finrank_ker (uOnH M l)
  have r2 := finrank_le_inf_ker_add (LinearMap.ker (uOnH M l)) Y
  have r3 := YangN3Teil3.finrank_map_add_finrank_inf_ker u R
  have r4 := YangN3Teil3.finrank_map_add_finrank_inf_ker C R₀
  have r5 := (direction_ranks hs l).1
  have r6 : finrank F (LinearMap.range Y) ≤ qY M := (direction_ranks hs (direction 1)).2
  have ra := Submodule.finrank_mono ha
  have rc := Submodule.finrank_mono hc
  have rk := Submodule.finrank_mono hk
  have he := finrank_E0V_add_aStar (M := M)
  rw [E0V, Submodule.finrank_map_subtype_eq] at he
  have hb : bE M + finrank F (HE M) = finrank F (H M) :=
    LinearMap.finrank_range_add_finrank_ker (psi M)
  change finrank F (R.map u) + finrank F R₀ = finrank F R at r3
  change _ ≤ finrank F R + finrank F (LinearMap.range Y) at r2
  omega

variable (M) in
/-- The unprojected target, including the space to be quotiented out. -/
def liftTarget (l : Fin 2 → F) : Submodule F V :=
  actualSpace M ⊔ (actualSpace M).map (LinearMap.mulLeft F (lVec M l)) ⊔
    (USp M).map (LinearMap.mulLeft F (cLam M l)) ⊔
    (USp M).map (LinearMap.mulLeft F (cVec M 2))

/-- The two losses concern separate increments of the target. -/
theorem target_budget (l : Fin 2 → F) :
    finrank F (liftTarget M l) + finrank F (lossA M l) + finrank F (lossC M l) ≤
      2 * finrank F (actualSpace M) + 2 * uS M := by
  let a := LinearMap.mulLeft F (lVec M l)
  let c := LinearMap.mulLeft F (cLam M l)
  let z := LinearMap.mulLeft F (cVec M 2)
  let U := USp M
  let A := actualSpace M
  let X := A ⊔ A.map a
  let Z := X ⊔ U.map c
  have ha : lossA M l ≤ A ⊓ LinearMap.ker (A.mkQ.comp a) := by
    rintro x ⟨hx, hax⟩
    refine ⟨Submodule.mem_sup_left hx, ?_⟩
    change A.mkQ (a x) = 0
    rw [Submodule.mkQ_apply,
      Submodule.Quotient.mk_eq_zero]
    exact Submodule.mem_sup_left hax
  have hc : lossC M l ≤ U ⊓ LinearMap.ker (Z.mkQ.comp z) := by
    rintro x ⟨hx, hcx⟩
    refine ⟨hx, ?_⟩
    change Z.mkQ (z x) = 0
    rw [Submodule.mkQ_apply,
      Submodule.Quotient.mk_eq_zero]
    exact Submodule.mem_sup_right hcx
  have h1 := image_growth A A a
  have h2 := Submodule.finrank_add_le_finrank_add_finrank X (U.map c)
  have h3 := Submodule.finrank_map_le c U
  have h4 := image_growth Z U z
  have ka := Submodule.finrank_mono ha
  have kc := Submodule.finrank_mono hc
  change finrank F X + _ = _ at h1
  change finrank F Z ≤ _ at h2
  change finrank F ↥(Z ⊔ U.map z) + _ + _ ≤ 2 * finrank F A + 2 * finrank F U
  omega

theorem actual_lift_mem (hs : Scaled M) (l ν : Fin 2 → F) (h : H M)
    (hv : (h : V) ∈ V0 M) (hY : onSet (Yset M) (uOnH M l h) = 0) :
    cLam M ν * (cLam M l * (h : V)) - cLam M ν * uOnH M l h ∈
      actualSpace M ⊔ (actualSpace M).map (LinearMap.mulLeft F (lVec M l)) := by
  have hl := psi_liftH_eq M hs l h hv
  rw [(onSet_Om_of_Y_zero M hs hY).2] at hl
  have e : cLam M ν * (cLam M l * (h : V)) - cLam M ν * uOnH M l h =
      lVec M l * (cLam M ν * psi M h) - cLam M ν * psi M (liftH M l h hv) := by
    rw [hl]
    ring
  rw [e]
  exact Submodule.sub_mem _ (Submodule.mem_sup_right ⟨_, actual_mem hs ν h, rfl⟩)
    (Submodule.mem_sup_left (actual_mem hs ν _))


/-- Row (10). As in N0plus_moving, lift two copies of W' together.
Here the target uses actual discrepancies and the quotient map is explicit. -/
theorem lift_budget (hm : Moves alg M) (hs : Scaled M) (l : Fin 2 → F)
    (hl : l 0 = 1) (hgood : GoodDirection M l) :
    2 * finrank F (V0 M) + finrank F (lossA M l) + finrank F (lossC M l) ≤
      2 * finrank F (actualSpace M) + uS M + 2 * qY M := by
  classical
  have hY := (direction_ranks hs l).2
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
    have m1 := actual_lift_mem hs l l (p.1 : H M) p.1.2.1 p.1.2.2
    have m2 := actual_lift_mem hs l (direction 1) (p.2 : H M) p.2.2.1 p.2.2.2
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
  have hTdim : finrank F (LinearMap.range (D.mkQ.comp T)) =
      2 * finrank F ↥(V0H M ⊓ LinearMap.ker ((onSet (Yset M)).comp (uOnH M l))) := by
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

/-- Row (11), with the ordered pair rank and both component images. -/
theorem brent_row_eleven (hm : Moves alg M) (hs : Scaled M) (l : Fin 2 → F)
    (hl : l 0 = 1) (hgood : GoodDirection M l) :
    2 * s M + bE M + aStar M + 2 * (finrank F (EE M) : ℤ) ≤ 6 * (g M + 2 * d M) := by
  have h9 := loss_lower hm hs l hl hgood
  have h10 := lift_budget hm hs l hl hgood
  have h6 := actual_budget hm hs
  obtain ⟨hf, hy⟩ := first_budget hm hs
  unfold s
  omega

end YangBounds.Slope.Brent
