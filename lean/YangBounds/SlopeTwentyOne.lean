module

public import YangBounds.SlopeRestProfiles
public import YangBounds.SlopeQuadraticBound

@[expose] public section

/-! # The two remaining profiles at `m = 21` and one step above Yang for all `m ≥ 17`

Prose source: `chatgpt-restprofile.md`, §2 and §4.

* (12) `ν + σ ≤ g + 2d`: both `im u_λ` and `W_λ` lie in `X_λ = {u ∈ S : P(b₀u) ∈ P(c_λ V)}`,
  `dim X_λ ≤ g + 2d`, and the restriction to `Y` kills `W_λ`.
* Saturation (§4.1): at `m = 21`, `5r ≤ 24m + 6`, the profile forces `R = ν = 0` for a good
  direction, hence `u_i(E) = 0` and `u_i(H)|_Y = 0` for `i = 1, 2`, and either `b_E = 2t`
  or `(b_E, t, s, n) = (6, 2, 8, 11)`.
* `b_E = 2t` (§4.3): `ψ(H) = c₁T + c₂T`, and the two lift equations force `ψ(V₀) = 0`,
  so `s = t`. This step needs no assumption on the characteristic.
* `(b_E, t) = (6, 2)` and `2 = 0` (§4.4): the lift space `Λ` gives `a_i T ⊆ V₀` and
  `ψ(H) ∩ U = 0`, then `a_i²T ⊆ E` and `c_i²T ⊆ S ∩ U` (dimension at most 3), so
  `c₁²h = c₂²h'` for nonzero `h, h' ∈ T`. A Frobenius argument makes the six vectors
  `h, a₁²h, a₂²h, h', a₁²h', a₂²h'` of `E` independent, but `dim E = 5`.
* `(b_E, t) = (6, 2)` and `2 ≠ 0`: the quadratic budget of packages 3 and 4.

The lift computation uses `ψ(a_i h) = a_i ψ(h) + u_i(h)|_Ω - c_i h` directly and never
substitutes `h = a₁x + a₂y + e`; so the diagonal terms `2 a_i c_i x` of the prose only appear
in the step `ψ(a_i² x)`, where `2 = 0` is used. -/

noncomputable section

namespace YangBounds.Slope.Brent

open S4BedingterAusschluss K327 Fam Fam3 Module
open R328 (Dsp Gmap cLam lVec Usp)
open scoped BigOperators

universe u

/-! ### Frobenius in characteristic two -/

/-- Coordinatewise squaring preserves linear independence in characteristic two. -/
theorem frobenius_linearIndependent {F : Type u} [Field F] [CharP F 2] {r n : ℕ}
    (v : Fin n → (Fin r → F)) (hv : LinearIndependent F v) :
    LinearIndependent F (fun j => v j * v j) := by
  classical
  have hinj : LinearMap.ker (Fintype.linearCombination F v) = ⊥ :=
    LinearMap.ker_eq_bot.mpr (linearIndependent_iff_injective_fintypeLinearCombination.mp hv)
  obtain ⟨g, hg⟩ := LinearMap.exists_leftInverse_of_injective _ hinj
  let B : Fin n → Fin r → F := fun i t => g (fun s => if t = s then 1 else 0) i
  have hdual (i j : Fin n) : ∑ t, v j t * B i t = if i = j then 1 else 0 := by
    have h1 : g (v j) = Pi.single j 1 := by
      have := congrArg (fun f => f (Pi.single j (1 : F))) hg
      simpa [Fintype.linearCombination_apply, Pi.single_apply] using this
    have h2 := congrFun h1 i
    rw [LinearMap.pi_apply_eq_sum_univ g (v j)] at h2
    simp only [Finset.sum_apply, Pi.smul_apply, smul_eq_mul] at h2
    rw [Pi.single_apply] at h2
    exact h2
  have hsq (i j : Fin n) :
      ∑ t, (v j t * v j t) * (B i t * B i t) = if i = j then 1 else 0 := by
    have h : (∑ t, v j t * B i t) ^ 2 = (if i = j then (1 : F) else 0) ^ 2 := by rw [hdual]
    rw [sum_pow_char] at h
    convert h using 1
    · refine Finset.sum_congr rfl fun t _ => ?_
      ring
    · split_ifs <;> simp
  rw [Fintype.linearIndependent_iff]
  intro c hc i
  have h : ∑ t, (∑ j, c j • (v j * v j)) t * (B i t * B i t) = 0 := by
    rw [hc]; simp
  simp only [Finset.sum_apply, Pi.smul_apply, smul_eq_mul, Pi.mul_apply] at h
  rw [← h]
  simp_rw [Finset.sum_mul]
  rw [Finset.sum_comm]
  have he : ∀ j, ∑ t, c j * (v j t * v j t) * (B i t * B i t) =
      c j * (if i = j then 1 else 0) := by
    intro j
    rw [← hsq i j, Finset.mul_sum]
    exact Finset.sum_congr rfl fun t _ => by ring
  rw [Finset.sum_congr rfl fun j _ => he j]
  simp

section Fixed

variable {K : Type u} [Field K] {m r : ℕ}
variable (M : BilinearAlgorithm K 3 2 m r)

local notation "V" => (Fin r → K)
local notation "H" => S8.f0N

/-! ### Elementary identities -/

theorem lVec_direction (i : Fin 2) : lVec M (direction i) = aVec M i.succ := by
  fin_cases i <;> simp [direction, lVec]

theorem cLam_direction (i : Fin 2) : cLam M (direction i) = cVec M i.succ := by
  fin_cases i <;> simp [direction, cLam]

theorem onSet_mul_left' (I : Finset (Fin r)) (a w : V) :
    onSet I (a * w) = a * onSet I w := by
  funext t
  by_cases ht : t ∈ I <;> simp [onSet_apply, ht, Pi.mul_apply]

theorem onSet_Om_cLam_mul (hs : Scaled M) (l : Fin 2 → K) (w : V) :
    onSet (Om M) (cLam M l * w) = cLam M l * w := by
  funext t
  rw [onSet_apply]
  split_ifs with ht
  · rfl
  · simp [cLam, cVec_zero_off_Om M hs ht]

theorem cLam_mul_onSet_Om (hs : Scaled M) (l : Fin 2 → K) (w : V) :
    cLam M l * onSet (Om M) w = cLam M l * w := by
  rw [← onSet_mul_left', onSet_Om_cLam_mul M hs]

/-- Identity (14) on `V₀`: `ψ(a_λ h) = a_λ ψ(h) + u_λ(h)|_Ω - c_λ h`. -/
theorem psi_liftH_eq (hs : Scaled M) (l : Fin 2 → K) (h : H M) (hv : (h : V) ∈ V0 M) :
    psi M (liftH M l h hv) =
      lVec M l * psi M h + onSet (Om M) (uOnH M l h) - cLam M l * (h : V) := by
  rw [psi_liftH, map_sub, map_add, onSet_mul_left', onSet_Om_cLam_mul M hs]
  rfl

/-- The first directional error on `H` lies in `K′`. -/
theorem uOnH_mem_Kprime (hs : Scaled M) (l : Fin 2 → K) (h : H M) : uOnH M l h ∈ Kprime M :=
  (Submodule.mem_inf.mp (directional_d2 M hs l
    (Submodule.inclusion (f0N_le_HLambda M l) h)).1).1.1

/-- A vector with vanishing `Y` part is supported on `Ω`. -/
theorem onSet_Om_of_Y_zero (hs : Scaled M) {w : V} (hY : onSet (Yset M) w = 0) :
    w ∈ KOn (Om M) ∧ onSet (Om M) w = w := by
  have hsupp : w ∈ KOn (Om M) := by
    apply mem_KOn.mpr
    intro t ht
    have h := congrFun hY t
    simpa [onSet_apply, Yset_of_not_Om M hs ht] using h
  refine ⟨hsupp, ?_⟩
  funext t
  rw [onSet_apply]
  split_ifs with ht
  · rfl
  · exact (mem_KOn.mp hsupp t ht).symm

theorem uOnH_mem_Usp (hs : Scaled M) (l : Fin 2 → K) (h : H M)
    (hY : onSet (Yset M) (uOnH M l h) = 0) : onSet (Om M) (uOnH M l h) ∈ Usp M := by
  obtain ⟨hsupp, hOm⟩ := onSet_Om_of_Y_zero M hs hY
  rw [hOm]
  exact Submodule.mem_inf.mpr ⟨uOnH_mem_Kprime M hs l h, hsupp⟩

/-- (5) together with `Z ∩ K′ = 0`. -/
theorem c_comb_Kprime (hs : Scaled M) {h₁ h₂ : V} (hh₁ : h₁ ∈ H M) (hh₂ : h₂ ∈ H M)
    (hK : cVec M 1 * h₁ + cVec M 2 * h₂ ∈ Kprime M) : h₁ = 0 ∧ h₂ = 0 := by
  have hZ := c_comb_mem_Z M hs hh₁ hh₂
  have h0 := Submodule.disjoint_def.mp (decomp_gen M hs).2.2.2.2.1 _ hZ hK
  exact c_comb_injective M hs hh₁ hh₂ h0

theorem c_mul_eq_zero (hs : Scaled M) (i : Fin 2) {h : V} (hh : h ∈ H M)
    (hc : cVec M i.succ * h = 0) : h = 0 := by
  fin_cases i
  · exact (c_comb_injective M hs hh (S8.f0N M).zero_mem
      (by rw [mul_zero, add_zero]; exact hc)).1
  · exact (c_comb_injective M hs (S8.f0N M).zero_mem hh
      (by rw [mul_zero, zero_add]; exact hc)).2

/-- `ψ(a_i x) = -c_i x` on `T` when `u_i` vanishes on `E`. -/
theorem psi_lift_T (hs : Scaled M) (i : Fin 2)
    (hu0 : ∀ h : H M, psi M h = 0 → uOnH M (direction i) h = 0) (x : Tsp M) :
    psi M (liftH M (direction i) x x.2.2) = -(cVec M i.succ * ((x : H M) : V)) := by
  have h := c_succ_mem M hs i x
  rw [hu0 _ x.2.1, map_zero, zero_sub] at h
  rw [h, neg_neg]

/-- `a_i·x` as a map `T → H`. -/
def liftT (i : Fin 2) : Tsp M →ₗ[K] H M :=
  ((LinearMap.mulLeft K (lVec M (direction i))).comp ((H M).subtype.comp (Tsp M).subtype)).codRestrict
    (H M) (fun x => lVec_mul_mem_f0N M _ x.2.2)

theorem liftT_eq (i : Fin 2) (x : Tsp M) : liftT M i x = liftH M (direction i) x x.2.2 := rfl

/-! ### `b_E = 2t` (§4.3) -/

theorem tPair_range_le_psi (hs : Scaled M)
    (hu0 : ∀ i : Fin 2, ∀ h : H M, psi M h = 0 → uOnH M (direction i) h = 0) :
    LinearMap.range (tPair M) ≤ LinearMap.range (psi M) := by
  rintro _ ⟨⟨x, y⟩, rfl⟩
  refine ⟨-(liftT M 0 x) - liftT M 1 y, ?_⟩
  rw [map_sub, map_neg, liftT_eq, liftT_eq, psi_lift_T M hs 0 (hu0 0),
    psi_lift_T M hs 1 (hu0 1), tPair_apply]
  simp only [neg_neg, sub_neg_eq_add]
  rfl

theorem finrank_range_tPair (hs : Scaled M) :
    finrank K (LinearMap.range (tPair M)) = 2 * finrank K (Tsp M) := by
  have : Module.Free K (Tsp M) :=
    @Module.Free.of_divisionRing K (Tsp M) _ (Submodule.addCommGroup _) _
  rw [LinearMap.finrank_range_of_inj (tPair_injective M hs), Module.finrank_prod]
  ring

/-- §4.3: with `u_i(E) = 0`, `u_i(H)|_Y = 0` and `ψ(H) ⊆ c₁T + c₂T`, `ψ` vanishes on `V₀`. -/
theorem psi_V0_zero (hs : Scaled M)
    (hu0 : ∀ i : Fin 2, ∀ h : H M, psi M h = 0 → uOnH M (direction i) h = 0)
    (hY : ∀ i : Fin 2, ∀ h : H M, onSet (Yset M) (uOnH M (direction i) h) = 0)
    (hB : LinearMap.range (psi M) ≤ LinearMap.range (tPair M))
    (h : H M) (hv : (h : V) ∈ V0 M) : psi M h = 0 := by
  obtain ⟨⟨x, y⟩, hxy⟩ := hB (LinearMap.mem_range_self (psi M) h)
  rw [tPair_apply] at hxy
  have hxV := (famV0_mem_V0 M).mp x.2.2
  have hyV := (famV0_mem_V0 M).mp y.2.2
  have hhK (i : Fin 2) := uOnH_mem_Usp M hs (direction i) h (hY i h)
  -- the first lift equation gives `a₁y ∈ T`, hence `y = 0`
  obtain ⟨⟨x', y'⟩, h1⟩ := hB (LinearMap.mem_range_self (psi M) (liftH M (direction 0) h hv))
  rw [tPair_apply, psi_liftH_eq M hs, ← hxy, lVec_direction, cLam_direction] at h1
  have hOm0 := (onSet_Om_of_Y_zero M hs (hY 0 h)).2
  rw [hOm0] at h1
  have hrel0 : cVec M 1 * (((x' : H M) : V) - aVec M 1 * ((x : H M) : V) + (h : V)) +
      cVec M 2 * (((y' : H M) : V) - aVec M 1 * ((y : H M) : V)) =
        uOnH M (direction 0) h := by
    simp only [Fin.succ_zero_eq_one] at h1
    linear_combination h1
  have hy0 := (c_comb_Kprime M hs
    ((S8.f0N M).add_mem ((S8.f0N M).sub_mem (x' : H M).2 hxV.2.1) h.2)
    ((S8.f0N M).sub_mem (y' : H M).2 hyV.2.1)
    (hrel0 ▸ uOnH_mem_Kprime M hs _ h)).2
  have hyT : liftH M (direction 0) y y.2.2 = (y' : H M) := by
    apply Subtype.ext
    change lVec M (direction 0) * ((y : H M) : V) = _
    rw [lVec_direction]
    exact (sub_eq_zero.mp hy0).symm
  have hcy : cVec M 1 * ((y : H M) : V) = 0 := by
    have hp := psi_lift_T M hs 0 (hu0 0) y
    rw [hyT, show psi M (y' : H M) = 0 from y'.2.1] at hp
    simpa using hp.symm
  have hyz : ((y : H M) : V) = 0 := c_mul_eq_zero M hs 0 (y : H M).2 hcy
  -- the second lift equation gives `a₂x ∈ T`, hence `x = 0`
  obtain ⟨⟨x'', y''⟩, h2⟩ := hB (LinearMap.mem_range_self (psi M) (liftH M (direction 1) h hv))
  rw [tPair_apply, psi_liftH_eq M hs, ← hxy, lVec_direction, cLam_direction] at h2
  have hOm1 := (onSet_Om_of_Y_zero M hs (hY 1 h)).2
  rw [hOm1] at h2
  have hrel1 : cVec M 1 * (((x'' : H M) : V) - aVec M 2 * ((x : H M) : V)) +
      cVec M 2 * (((y'' : H M) : V) - aVec M 2 * ((y : H M) : V) + (h : V)) =
        uOnH M (direction 1) h := by
    simp only [Fin.succ_one_eq_two] at h2
    linear_combination h2
  have hx0 := (c_comb_Kprime M hs
    ((S8.f0N M).sub_mem (x'' : H M).2 hxV.2.2)
    ((S8.f0N M).add_mem ((S8.f0N M).sub_mem (y'' : H M).2 hyV.2.2) h.2)
    (hrel1 ▸ uOnH_mem_Kprime M hs _ h)).1
  have hxT : liftH M (direction 1) x x.2.2 = (x'' : H M) := by
    apply Subtype.ext
    change lVec M (direction 1) * ((x : H M) : V) = _
    rw [lVec_direction]
    exact (sub_eq_zero.mp hx0).symm
  have hcx : cVec M 2 * ((x : H M) : V) = 0 := by
    have hp := psi_lift_T M hs 1 (hu0 1) x
    rw [hxT, show psi M (x'' : H M) = 0 from x''.2.1] at hp
    simpa using hp.symm
  have hxz : ((x : H M) : V) = 0 := c_mul_eq_zero M hs 1 (x : H M).2 hcx
  rw [← hxy, hxz, hyz, mul_zero, mul_zero, add_zero]

/-- §4.3 in dimensions: `b_E = 2t` forces `s ≤ t`. -/
theorem s_le_t_of_bE_eq (hs : Scaled M)
    (hu0 : ∀ i : Fin 2, ∀ h : H M, psi M h = 0 → uOnH M (direction i) h = 0)
    (hY : ∀ i : Fin 2, ∀ h : H M, onSet (Yset M) (uOnH M (direction i) h) = 0)
    (hb : bE M = 2 * finrank K (Tsp M)) :
    finrank K (V0 M) ≤ finrank K (Tsp M) := by
  have hle := tPair_range_le_psi M hs hu0
  have heq : LinearMap.range (tPair M) = LinearMap.range (psi M) :=
    Submodule.eq_of_le_of_finrank_eq hle (by rw [finrank_range_tPair M hs, ← hb]; rfl)
  have hV : V0H M ≤ Tsp M := fun h hv =>
    ⟨psi_V0_zero M hs hu0 hY heq.ge h hv, hv⟩
  rw [← finrank_V0H]
  exact Submodule.finrank_mono hV

/-! ### The lift space `Λ` (§4.4) -/

/-- `(h₁, h₂) ↦ c₁h₁ + c₂h₂` on `H × H`. -/
def hPair : (H M × H M) →ₗ[K] V :=
  (LinearMap.mulLeft K (cVec M 1)).comp ((H M).subtype.comp (LinearMap.fst K (H M) (H M))) +
    (LinearMap.mulLeft K (cVec M 2)).comp ((H M).subtype.comp (LinearMap.snd K (H M) (H M)))

theorem hPair_apply (p : H M × H M) :
    hPair M p = cVec M 1 * ((p.1 : H M) : V) + cVec M 2 * ((p.2 : H M) : V) := rfl

/-- `Λ = {(h₁, h₂) : c₁h₁ + c₂h₂ ∈ ψ(H) + U}`. -/
def Lam : Submodule K (H M × H M) := (LinearMap.range (psi M) ⊔ Usp M).comap (hPair M)

/-- `dim Λ + dim(ψ(H) ∩ U) ≤ b_E`. -/
theorem finrank_Lam_le (hs : Scaled M) :
    finrank K (Lam M) + finrank K ↥(LinearMap.range (psi M) ⊓ Usp M) ≤ bE M := by
  let φ : Lam M →ₗ[K] V ⧸ Usp M := ((Usp M).mkQ.comp (hPair M)).comp (Lam M).subtype
  have hinj : Function.Injective φ := by
    refine (injective_iff_map_eq_zero _).mpr fun p hp => ?_
    have hU : hPair M p ∈ Usp M := (Submodule.Quotient.mk_eq_zero (Usp M)).1 hp
    have h0 := c_comb_Kprime M hs ((p : H M × H M).1).2 ((p : H M × H M).2).2
      (Submodule.mem_inf.mp hU).1
    exact Subtype.ext (Prod.ext (Subtype.ext h0.1) (Subtype.ext h0.2))
  have hrange : LinearMap.range φ ≤ (LinearMap.range (psi M)).map (Usp M).mkQ := by
    rintro _ ⟨p, rfl⟩
    obtain ⟨b, hb, w, hw, he⟩ := Submodule.mem_sup.mp p.2
    refine ⟨b, hb, ?_⟩
    change (Usp M).mkQ b = (Usp M).mkQ (hPair M p)
    have hw0 : (Usp M).mkQ w = 0 := (Submodule.Quotient.mk_eq_zero (Usp M)).2 hw
    rw [← he, map_add, hw0, add_zero]
  have h1 := LinearMap.finrank_range_of_inj hinj
  have h2 := Submodule.finrank_mono hrange
  have h3 := YangN3Teil3.finrank_map_add_finrank_inf_ker (Usp M).mkQ (LinearMap.range (psi M))
  rw [Submodule.ker_mkQ] at h3
  unfold bE
  omega

theorem T_prod_le_Lam (hs : Scaled M)
    (hu0 : ∀ i : Fin 2, ∀ h : H M, psi M h = 0 → uOnH M (direction i) h = 0)
    {x y : H M} (hx : x ∈ Tsp M) (hy : y ∈ Tsp M) : (x, y) ∈ Lam M := by
  have h := tPair_range_le_psi M hs hu0 (LinearMap.mem_range_self (tPair M) (⟨x, hx⟩, ⟨y, hy⟩))
  exact Submodule.mem_sup_left h

/-- The two lift vectors of `h ∈ V₀` with `ψ(h) = c₁x + c₂y` lie in `Λ`. -/
theorem lift_mem_Lam (hs : Scaled M)
    (hY : ∀ i : Fin 2, ∀ h : H M, onSet (Yset M) (uOnH M (direction i) h) = 0)
    (h : H M) (hv : (h : V) ∈ V0 M) (x y : H M) (hx : (x : V) ∈ V0 M) (hy : (y : V) ∈ V0 M)
    (hxy : psi M h = cVec M 1 * (x : V) + cVec M 2 * (y : V)) :
    (liftH M (direction 0) x hx - h, liftH M (direction 0) y hy) ∈ Lam M ∧
      (liftH M (direction 1) x hx, liftH M (direction 1) y hy - h) ∈ Lam M := by
  constructor
  · change hPair M _ ∈ LinearMap.range (psi M) ⊔ Usp M
    have he : hPair M (liftH M (direction 0) x hx - h, liftH M (direction 0) y hy) =
        psi M (liftH M (direction 0) h hv) + -onSet (Om M) (uOnH M (direction 0) h) := by
      rw [hPair_apply, psi_liftH_eq M hs, hxy, lVec_direction, cLam_direction]
      change cVec M 1 * (lVec M (direction 0) * (x : V) - (h : V)) +
        cVec M 2 * (lVec M (direction 0) * (y : V)) = _
      rw [lVec_direction]
      simp only [Fin.succ_zero_eq_one]
      ring
    rw [he]
    exact Submodule.add_mem_sup (LinearMap.mem_range_self _ _)
      ((Usp M).neg_mem (uOnH_mem_Usp M hs _ h (hY 0 h)))
  · change hPair M _ ∈ LinearMap.range (psi M) ⊔ Usp M
    have he : hPair M (liftH M (direction 1) x hx, liftH M (direction 1) y hy - h) =
        psi M (liftH M (direction 1) h hv) + -onSet (Om M) (uOnH M (direction 1) h) := by
      rw [hPair_apply, psi_liftH_eq M hs, hxy, lVec_direction, cLam_direction]
      change cVec M 1 * (lVec M (direction 1) * (x : V)) +
        cVec M 2 * (lVec M (direction 1) * (y : V) - (h : V)) = _
      rw [lVec_direction]
      simp only [Fin.succ_one_eq_two]
      ring
    rw [he]
    exact Submodule.add_mem_sup (LinearMap.mem_range_self _ _)
      ((Usp M).neg_mem (uOnH_mem_Usp M hs _ h (hY 1 h)))

/-- `T ∩ a_i T = 0` and `a_i` is injective on `T`, so `dim(T + a_i T) = 2t`. -/
theorem finrank_T_sup_liftT (hs : Scaled M) (i : Fin 2)
    (hu0 : ∀ h : H M, psi M h = 0 → uOnH M (direction i) h = 0) :
    finrank K ↥(Tsp M ⊔ LinearMap.range (liftT M i)) = 2 * finrank K (Tsp M) := by
  have hzero (x : Tsp M) (hx : liftT M i x ∈ Tsp M) : x = 0 := by
    have hp := psi_lift_T M hs i hu0 x
    rw [← liftT_eq, show psi M (liftT M i x) = 0 from hx.1] at hp
    have hc : cVec M i.succ * ((x : H M) : V) = 0 := by simpa using hp.symm
    exact Subtype.ext (Subtype.ext (c_mul_eq_zero M hs i (x : H M).2 hc))
  have hinj : Function.Injective (liftT M i) := by
    refine (injective_iff_map_eq_zero _).mpr fun x hx => hzero x ?_
    rw [hx]
    exact (Tsp M).zero_mem
  have hdisj : Tsp M ⊓ LinearMap.range (liftT M i) = ⊥ := by
    rw [eq_bot_iff]
    rintro _ ⟨hT, ⟨x, rfl⟩⟩
    rw [hzero x hT, map_zero]
    exact (Submodule.mem_bot K).mpr rfl
  have h := Submodule.finrank_sup_add_finrank_inf_eq (Tsp M) (LinearMap.range (liftT M i))
  rw [hdisj, finrank_bot, add_zero, LinearMap.finrank_range_of_inj hinj] at h
  omega

/-- §4.4, lift step: with `b_E = 3t` and `s = t + b_E`, the lifts give
`a₁T, a₂T ⊆ V₀` and `ψ(H) ∩ U = 0`. -/
theorem lift_consequences (hs : Scaled M)
    (hu0 : ∀ i : Fin 2, ∀ h : H M, psi M h = 0 → uOnH M (direction i) h = 0)
    (hY : ∀ i : Fin 2, ∀ h : H M, onSet (Yset M) (uOnH M (direction i) h) = 0)
    (hb : bE M = 3 * finrank K (Tsp M))
    (hst : finrank K (V0 M) = finrank K (Tsp M) + bE M) :
    (∀ i : Fin 2, ∀ x : Tsp M, (liftT M i x : V) ∈ V0 M) ∧
      LinearMap.range (psi M) ⊓ Usp M = ⊥ := by
  -- every value of `ψ` has a lift in `V₀`
  have hlift : (V0H M).map (psi M) = LinearMap.range (psi M) := by
    apply Submodule.eq_of_le_of_finrank_eq (LinearMap.map_le_range)
    have h := YangN3Teil3.finrank_map_add_finrank_inf_ker (psi M) (V0H M)
    have he : V0H M ⊓ LinearMap.ker (psi M) = Tsp M := inf_comm _ _
    rw [he, finrank_V0H] at h
    unfold bE at hst
    omega
  have hpre (w : V) (hw : w ∈ LinearMap.range (psi M)) :
      ∃ h : H M, ∃ hv : (h : V) ∈ V0 M, psi M h = w := by
    rw [← hlift] at hw
    obtain ⟨h, hv, rfl⟩ := hw
    exact ⟨h, hv, rfl⟩
  have hcT (i : Fin 2) (x : Tsp M) :
      cVec M i.succ * ((x : H M) : V) ∈ LinearMap.range (psi M) := by
    refine ⟨-(liftT M i x), ?_⟩
    rw [map_neg, liftT_eq, psi_lift_T M hs i (hu0 i), neg_neg]
  have hL := finrank_Lam_le M hs
  have hT0 := finrank_T_sup_liftT M hs 0 (hu0 0)
  have hT1 := finrank_T_sup_liftT M hs 1 (hu0 1)
  -- the second projection of `Λ` contains `T + a₁T`
  have hsnd : Tsp M ⊔ LinearMap.range (liftT M 0) ≤ (Lam M).map (LinearMap.snd K (H M) (H M)) := by
    refine sup_le ?_ ?_
    · intro y hy
      exact ⟨(0, y), T_prod_le_Lam M hs hu0 (Tsp M).zero_mem hy, rfl⟩
    · rintro _ ⟨y, rfl⟩
      obtain ⟨h, hv, hh⟩ := hpre _ (hcT 1 y)
      have hm := (lift_mem_Lam M hs hY h hv 0 (y : H M) (V0 M).zero_mem y.2.2
        (by rw [hh, ZeroMemClass.coe_zero, mul_zero, zero_add]; rfl)).1
      exact ⟨_, hm, rfl⟩
  have hfst : Tsp M ⊔ LinearMap.range (liftT M 1) ≤ (Lam M).map (LinearMap.fst K (H M) (H M)) := by
    refine sup_le ?_ ?_
    · intro x hx
      exact ⟨(x, 0), T_prod_le_Lam M hs hu0 hx (Tsp M).zero_mem, rfl⟩
    · rintro _ ⟨x, rfl⟩
      obtain ⟨h, hv, hh⟩ := hpre _ (hcT 0 x)
      have hm := (lift_mem_Lam M hs hY h hv (x : H M) 0 x.2.2 (V0 M).zero_mem
        (by rw [hh, ZeroMemClass.coe_zero, mul_zero, add_zero]; rfl)).2
      exact ⟨_, hm, rfl⟩
  -- the kernels of the projections on `Λ` are `T × 0` and `0 × T`
  have hinl : (Tsp M).map (LinearMap.inl K (H M) (H M)) ≤
      Lam M ⊓ LinearMap.ker (LinearMap.snd K (H M) (H M)) := by
    rintro _ ⟨x, hx, rfl⟩
    exact ⟨T_prod_le_Lam M hs hu0 hx (Tsp M).zero_mem, rfl⟩
  have hinr : (Tsp M).map (LinearMap.inr K (H M) (H M)) ≤
      Lam M ⊓ LinearMap.ker (LinearMap.fst K (H M) (H M)) := by
    rintro _ ⟨y, hy, rfl⟩
    exact ⟨T_prod_le_Lam M hs hu0 (Tsp M).zero_mem hy, rfl⟩
  have hdinl : finrank K ((Tsp M).map (LinearMap.inl K (H M) (H M))) = finrank K (Tsp M) :=
    (Submodule.equivMapOfInjective _ LinearMap.inl_injective _).finrank_eq.symm
  have hdinr : finrank K ((Tsp M).map (LinearMap.inr K (H M) (H M))) = finrank K (Tsp M) :=
    (Submodule.equivMapOfInjective _ LinearMap.inr_injective _).finrank_eq.symm
  have hrs := YangN3Teil3.finrank_map_add_finrank_inf_ker (LinearMap.snd K (H M) (H M)) (Lam M)
  have hrf := YangN3Teil3.finrank_map_add_finrank_inf_ker (LinearMap.fst K (H M) (H M)) (Lam M)
  have hs1 := Submodule.finrank_mono hsnd
  have hf1 := Submodule.finrank_mono hfst
  have hi1 := Submodule.finrank_mono hinl
  have hi2 := Submodule.finrank_mono hinr
  have hkerS : (Tsp M).map (LinearMap.inl K (H M) (H M)) =
      Lam M ⊓ LinearMap.ker (LinearMap.snd K (H M) (H M)) :=
    Submodule.eq_of_le_of_finrank_le hinl (by omega)
  have hkerF : (Tsp M).map (LinearMap.inr K (H M) (H M)) =
      Lam M ⊓ LinearMap.ker (LinearMap.fst K (H M) (H M)) :=
    Submodule.eq_of_le_of_finrank_le hinr (by omega)
  refine ⟨?_, ?_⟩
  · intro i x
    fin_cases i
    · -- `a₁x ∈ V₀`
      obtain ⟨h, hv, hh⟩ := hpre _ (hcT 0 x)
      have hm := (lift_mem_Lam M hs hY h hv (x : H M) 0 x.2.2 (V0 M).zero_mem
        (by rw [hh, ZeroMemClass.coe_zero, mul_zero, add_zero]; rfl)).1
      have hk : (liftH M (direction 0) (x : H M) x.2.2 - h,
          liftH M (direction 0) (0 : H M) (V0 M).zero_mem) ∈
          Lam M ⊓ LinearMap.ker (LinearMap.snd K (H M) (H M)) := by
        refine ⟨hm, ?_⟩
        change liftH M (direction 0) (0 : H M) (V0 M).zero_mem = 0
        exact Subtype.ext (mul_zero _)
      rw [← hkerS] at hk
      obtain ⟨z, hz, hze⟩ := hk
      have hz1 : z = liftH M (direction 0) (x : H M) x.2.2 - h := congrArg Prod.fst hze
      have hzV : ((z : H M) : V) ∈ V0 M := hz.2
      rw [hz1] at hzV
      have hsum := (V0 M).add_mem hzV hv
      simpa [liftT_eq] using hsum
    · -- `a₂y ∈ V₀`
      obtain ⟨h, hv, hh⟩ := hpre _ (hcT 1 x)
      have hm := (lift_mem_Lam M hs hY h hv 0 (x : H M) (V0 M).zero_mem x.2.2
        (by rw [hh, ZeroMemClass.coe_zero, mul_zero, zero_add]; rfl)).2
      have hk : (liftH M (direction 1) (0 : H M) (V0 M).zero_mem,
          liftH M (direction 1) (x : H M) x.2.2 - h) ∈
          Lam M ⊓ LinearMap.ker (LinearMap.fst K (H M) (H M)) := by
        refine ⟨hm, ?_⟩
        change liftH M (direction 1) (0 : H M) (V0 M).zero_mem = 0
        exact Subtype.ext (mul_zero _)
      rw [← hkerF] at hk
      obtain ⟨z, hz, hze⟩ := hk
      have hz1 : z = liftH M (direction 1) (x : H M) x.2.2 - h := congrArg Prod.snd hze
      have hzV : ((z : H M) : V) ∈ V0 M := hz.2
      rw [hz1] at hzV
      have hsum := (V0 M).add_mem hzV hv
      simpa [liftT_eq] using hsum
  · apply Submodule.finrank_eq_zero.mp
    omega

/-- §4.4, second lift: `ψ(a_i² x) = 0` and `u_i(a_i x) = 0` when `2 = 0`. -/
theorem second_lift (hs : Scaled M) (hTwo : (2 : K) = 0) (i : Fin 2)
    (hu0 : ∀ h : H M, psi M h = 0 → uOnH M (direction i) h = 0)
    (hY : ∀ h : H M, onSet (Yset M) (uOnH M (direction i) h) = 0)
    (hdisj : LinearMap.range (psi M) ⊓ Usp M = ⊥)
    (x : Tsp M) (hx : (liftT M i x : V) ∈ V0 M) :
    uOnH M (direction i) (liftT M i x) = 0 ∧
      psi M (liftH M (direction i) (liftT M i x) hx) = 0 := by
  have hp := psi_liftH_eq M hs (direction i) (liftT M i x) hx
  have hpsi : psi M (liftT M i x) = -(cVec M i.succ * ((x : H M) : V)) := by
    rw [liftT_eq]; exact psi_lift_T M hs i hu0 x
  rw [hpsi] at hp
  have hOm := (onSet_Om_of_Y_zero M hs (hY (liftT M i x))).2
  rw [hOm] at hp
  have hval : ((liftT M i x : H M) : V) = lVec M (direction i) * ((x : H M) : V) := rfl
  have hp' : psi M (liftH M (direction i) (liftT M i x) hx) = uOnH M (direction i) (liftT M i x) := by
    rw [hp, hval, cLam_direction]
    have h2 : (2 : V) = 0 := by
      funext t
      exact hTwo
    linear_combination (-(lVec M (direction i) * cVec M i.succ * ((x : H M) : V))) * h2
  have hU : uOnH M (direction i) (liftT M i x) ∈ Usp M := by
    have := uOnH_mem_Usp M hs (direction i) (liftT M i x) (hY _)
    rwa [hOm] at this
  have hmem : uOnH M (direction i) (liftT M i x) ∈ LinearMap.range (psi M) ⊓ Usp M :=
    ⟨hp' ▸ LinearMap.mem_range_self _ _, hU⟩
  rw [hdisj] at hmem
  have h0 : uOnH M (direction i) (liftT M i x) = 0 := (Submodule.mem_bot K).mp hmem
  exact ⟨h0, hp'.trans h0⟩

/-- §4.4: the second directional error at `a_i x` is `c_i² x`. -/
theorem w_at_lift (hs : Scaled M) (i : Fin 2)
    (hu0 : ∀ h : H M, psi M h = 0 → uOnH M (direction i) h = 0) (x : Tsp M)
    (hzero : uOnH M (direction i) (liftT M i x) = 0) :
    directionalW M (direction i)
        (Submodule.inclusion (f0N_le_HLambda M (direction i)) (liftT M i x)) =
      cVec M i.succ * (cVec M i.succ * ((x : H M) : V)) := by
  let y := Submodule.inclusion (f0N_le_HLambda M (direction i)) (liftT M i x)
  obtain ⟨-, hG⟩ := directional_d2 M hs (direction i) y
  rw [R328.Gmap_apply] at hG
  have hu : (directionalF M (direction i) y).1 = 0 := hzero
  rw [hu, mul_zero, zero_sub] at hG
  have hpsi : psi M (liftT M i x) = -(cVec M i.succ * ((x : H M) : V)) := by
    rw [liftT_eq]; exact psi_lift_T M hs i hu0 x
  have hc : cLam M (direction i) * (piBase M (direction i) y + bVec M 0 * (y : V)) =
      cLam M (direction i) * psi M (liftT M i x) := by
    rw [← cLam_mul_onSet_Om M hs]
    rfl
  rw [hc, hpsi, cLam_direction] at hG
  change -directionalW M (direction i) y = _ at hG
  linear_combination -hG

end Fixed

/-! ### The moving frame -/

section Moving

variable {k : Type u} [Field k] {m r : ℕ}
variable {alg : BilinearAlgorithm k 3 2 m r} {M : BilinearAlgorithm (RatFunc k) 3 2 m r}

local notation "F" => RatFunc k
local notation "V" => (Fin r → F)
local notation "H" => S8.f0N

/-- The space `X_λ = {u ∈ S : P(b₀u) ∈ P(c_λ V)}` of (12). -/
def Xsp (M : BilinearAlgorithm F 3 2 m r) (l : Fin 2 → F) : Submodule F V :=
  subP1 M (S4BedingterAusschluss.Jspace M) ⊓
    (image M (cLam M l) ⊤).comap (projectedMul M (bVec M 0))

/-- (12): `ν + σ ≤ g + 2d` for a direction with `c_λ ≠ 0` on `Ω`. -/
theorem nu_add_sigma_le (hm : Moves alg M) (hs : Scaled M) (l : Fin 2 → F)
    (hnz : ∀ t ∈ Om M, cLam M l t ≠ 0) :
    (nu M l : ℤ) + finrank F ((LinearMap.ker (directionalU M l)).map (directionalW M l)) ≤
      g M + 2 * d M := by
  let X := Xsp M l
  have hXS : X ≤ subP1 M (S4BedingterAusschluss.Jspace M) := inf_le_left
  have hXdim := projected_error_budget' M hs X hXS (image M (cLam M l) ⊤)
    (Submodule.map_le_iff_le_comap.mpr inf_le_right)
  have hc := projected_c_top_bound M hs l
  -- `im u_λ ⊆ X_λ`
  have hU : LinearMap.range (directionalU M l) ≤ X := by
    rintro _ ⟨h, rfl⟩
    refine ⟨?_, ?_⟩
    · have hf := congrArg Prod.fst (directional_factor M hs l h)
      change directionalU M l h = -brentU M (directionSyzygy M l h) at hf
      rw [hf]
      exact (subP1 M _).neg_mem (moving_brent_range hm (LinearMap.mem_range_self _ _))
    · obtain ⟨-, hP⟩ := directional_projected M hs l h
      change P M (bVec M 0 * directionalU M l h) ∈ image M (cLam M l) ⊤
      rw [hP]
      exact (image M (cLam M l) ⊤).neg_mem ⟨_, Submodule.mem_top, rfl⟩
  -- `W_λ ⊆ X_λ` and `W_λ` vanishes on `Y`
  have hW := directional_second_mem hm hs l
  have hWX : (LinearMap.ker (directionalU M l)).map (directionalW M l) ≤
      X ⊓ LinearMap.ker (onSet (Yset M)) := by
    intro w hw
    have hSU := hW hw
    refine ⟨⟨(Submodule.mem_inf.mp hSU).1, ?_⟩, ?_⟩
    · have hb := b0_image_Usp_le M _ (le_of_eq_of_le rfl inf_le_right : _ ≤ Usp M)
        (⟨w, hSU, rfl⟩ : projectedMul M (bVec M 0) w ∈
          image M (bVec M 0) (subP1 M (S4BedingterAusschluss.Jspace M) ⊓ Usp M))
      exact omega_le_c_image M l hnz hb
    · have hsupp := (Submodule.mem_inf.mp (Submodule.mem_inf.mp hSU).2).2
      apply LinearMap.mem_ker.mpr
      funext t
      rw [onSet_apply]
      split_ifs with ht
      · apply mem_KOn.mp hsupp t
        intro hO
        have h1 := satzG_mem_Yset.mp ht
        have h2 := satzG_mem_Om.mp hO
        omega
      · rfl
  have hr := YangN3Teil3.finrank_map_add_finrank_inf_ker (onSet (Yset M)) X
  have hnu : nu M l ≤ finrank F (X.map (onSet (Yset M))) := by
    rw [nu, LinearMap.range_comp]
    exact Submodule.finrank_mono (Submodule.map_mono hU)
  have hw := Submodule.finrank_mono hWX
  omega

/-- `dim(S ∩ U) ≤ g + 2d`. -/
theorem finrank_S_inf_U_le (hs : Scaled M) :
    (finrank F ↥(subP1 M (S4BedingterAusschluss.Jspace M) ⊓ Usp M) : ℤ) ≤ g M + 2 * d M := by
  let : Infinite F := infinite_ratFunc k
  have h := projected_error_budget' M hs (subP1 M (S4BedingterAusschluss.Jspace M) ⊓ Usp M)
    inf_le_left (image M (bVec M 0) (subP1 M (S4BedingterAusschluss.Jspace M) ⊓ Usp M)) le_rfl
  have hle := Submodule.finrank_mono
    (b0_image_Usp_le M (subP1 M (S4BedingterAusschluss.Jspace M) ⊓ Usp M) inf_le_right)
  have hb := omega_projection_bound M hs
  omega

/-- §4.4: `c_i² x ∈ S ∩ U` for `x ∈ T`. -/
theorem c_sq_mem (hm : Moves alg M) (hs : Scaled M) (i : Fin 2)
    (hu0 : ∀ h : H M, psi M h = 0 → uOnH M (direction i) h = 0) (x : Tsp M)
    (hzero : uOnH M (direction i) (liftT M i x) = 0) :
    cVec M i.succ * (cVec M i.succ * ((x : H M) : V)) ∈
      subP1 M (S4BedingterAusschluss.Jspace M) ⊓ Usp M := by
  rw [← w_at_lift M hs i hu0 x hzero]
  exact directional_second_mem hm hs (direction i) ⟨_, hzero, rfl⟩

/-- `c_i²·x` on `T`. -/
def cSqT (i : Fin 2) : Tsp M →ₗ[F] V :=
  (LinearMap.mulLeft F (cVec M i.succ * cVec M i.succ)).comp ((H M).subtype.comp (Tsp M).subtype)

theorem cSqT_injective (hs : Scaled M) (i : Fin 2) : Function.Injective (cSqT (M := M) i) := by
  refine (injective_iff_map_eq_zero _).mpr fun x hx => ?_
  have hx' : cVec M i.succ * cVec M i.succ * ((x : H M) : V) = 0 := hx
  have hc : cVec M i.succ * ((x : H M) : V) = 0 := by
    funext t
    have h := congrFun hx' t
    simp only [Pi.mul_apply, Pi.zero_apply] at h ⊢
    have h2 : (cVec M i.succ t * (x : H M).1 t) * (cVec M i.succ t * (x : H M).1 t) = 0 := by
      linear_combination ((x : H M).1 t) * h
    exact mul_self_eq_zero.mp h2
  exact Subtype.ext (Subtype.ext (c_mul_eq_zero M hs i (x : H M).2 hc))

/-- §4.4, Frobenius step: the six vectors `h, a₁²h, a₂²h, h', a₁²h', a₂²h'` are independent
when `c₁²h = c₂²h'`, `h ∈ V₀ \ 0`, in characteristic two. -/
theorem six_independent [CharP F 2] (hm : Moves alg M) (hs : Scaled M) {h h' : V}
    (hV : h ∈ V0 M) (h0 : h ≠ 0)
    (hrel : cVec M 1 * cVec M 1 * h = cVec M 2 * cVec M 2 * h') :
    LinearIndependent F ![h, aVec M 1 * aVec M 1 * h, aVec M 2 * aVec M 2 * h,
      h', aVec M 1 * aVec M 1 * h', aVec M 2 * aVec M 2 * h'] := by
  obtain ⟨hH, h1H, h2H⟩ := (famV0_mem_V0 M).mp hV
  let a1 := aVec M 1
  let a2 := aVec M 2
  let c1 := cVec M 1
  let c2 := cVec M 2
  -- the six vectors `c₂h, c₂a₁h, c₂a₂h, c₁h, c₁a₁h, c₁a₂h` are independent
  let w : Fin 6 → V := ![c2 * h, c2 * (a1 * h), c2 * (a2 * h), c1 * h, c1 * (a1 * h),
    c1 * (a2 * h)]
  have hw : LinearIndependent F w := by
    rw [Fintype.linearIndependent_iff]
    intro q hq
    have hdeg := degree_one_independent hm (famV0_f0N_le_J M hH) h0
    rw [Fintype.linearIndependent_iff] at hdeg
    have hexp : ∑ i, q i • w i = q 0 • (c2 * h) + q 1 • (c2 * (a1 * h)) + q 2 • (c2 * (a2 * h)) +
        q 3 • (c1 * h) + q 4 • (c1 * (a1 * h)) + q 5 • (c1 * (a2 * h)) := by
      rw [Fin.sum_univ_six]; rfl
    have hsum : c1 * (q 3 • h + q 4 • (a1 * h) + q 5 • (a2 * h)) +
        c2 * (q 0 • h + q 1 • (a1 * h) + q 2 • (a2 * h)) = 0 := by
      rw [← hq, hexp]
      funext t
      simp only [Pi.add_apply, Pi.mul_apply, Pi.smul_apply, smul_eq_mul]
      ring
    have hA : q 3 • h + q 4 • (a1 * h) + q 5 • (a2 * h) ∈ H M :=
      (H M).add_mem ((H M).add_mem ((H M).smul_mem _ hH) ((H M).smul_mem _ h1H))
        ((H M).smul_mem _ h2H)
    have hB : q 0 • h + q 1 • (a1 * h) + q 2 • (a2 * h) ∈ H M :=
      (H M).add_mem ((H M).add_mem ((H M).smul_mem _ hH) ((H M).smul_mem _ h1H))
        ((H M).smul_mem _ h2H)
    obtain ⟨e1, e2⟩ := c_comb_injective M hs hA hB hsum
    have hq1 := hdeg ![q 3, q 4, q 5] (by rw [Fin.sum_univ_three]; exact e1)
    have hq2 := hdeg ![q 0, q 1, q 2] (by rw [Fin.sum_univ_three]; exact e2)
    intro i
    fin_cases i
    · simpa using hq2 0
    · simpa using hq2 1
    · simpa using hq2 2
    · simpa using hq1 0
    · simpa using hq1 1
    · simpa using hq1 2
  have hw2 := frobenius_linearIndependent w hw
  rw [Fintype.linearIndependent_iff] at hw2 ⊢
  intro q hq i
  apply hw2 q _ i
  have hexp : ∑ j, q j • (w j * w j) =
      q 0 • ((c2 * h) * (c2 * h)) + q 1 • ((c2 * (a1 * h)) * (c2 * (a1 * h))) +
        q 2 • ((c2 * (a2 * h)) * (c2 * (a2 * h))) + q 3 • ((c1 * h) * (c1 * h)) +
        q 4 • ((c1 * (a1 * h)) * (c1 * (a1 * h))) + q 5 • ((c1 * (a2 * h)) * (c1 * (a2 * h))) := by
    rw [Fin.sum_univ_six]; rfl
  have hexp' : q 0 • h + q 1 • (a1 * a1 * h) + q 2 • (a2 * a2 * h) + q 3 • h' +
      q 4 • (a1 * a1 * h') + q 5 • (a2 * a2 * h') = 0 := by
    rw [← hq, Fin.sum_univ_six]; rfl
  rw [hexp]
  funext t
  have ht := congrFun hexp' t
  have hr := congrFun hrel t
  simp only [Pi.add_apply, Pi.mul_apply, Pi.smul_apply, smul_eq_mul, Pi.zero_apply] at ht hr ⊢
  linear_combination (c2 t * c2 t * h t) * ht +
    ((q 3 + q 4 * (a1 t * a1 t) + q 5 * (a2 t * a2 t)) * h t) * hr

/-- The integer profiles at `m = 21` with `5r ≤ 24m + 6` (Anhang A with `s ≤ 3g + 6d`). -/
theorem twenty_one_profile (hm : Moves alg M) (hs : Scaled M) (hf : FiberProp M)
    (h21 : m = 21) (hShort : 5 * r ≤ 24 * m + 6) :
    (v M = 3 ∧ g M = 1 ∧ d M = 1 ∧ e M = 0 ∧ hStar M = 0 ∧ s M = 8) ∨
      (v M = 4 ∧ g M = 0 ∧ d M = 1 ∧ e M = 0 ∧ hStar M = 0 ∧ s M = 6) := by
  have hP11 (hdZero : d M = 0) : s M = 0 := zero_d_s_eq_zero hm hs hf hdZero
  have hx : x M = 5 * (r : ℤ) - 24 * (m : ℤ) := rfl
  have hs0 : 0 ≤ s M := by unfold s; omega
  obtain ⟨hDIM1, hDIM2⟩ := slope_dimension_identities M hs
  obtain ⟨hv, hg, hd, he, hh⟩ := koszul_defects_nonneg M hs
  have hK39b := large_s_defect hm (M := M)
  have hS := s_bound_three hm hs
  have hm21 : (m : ℤ) = 21 := by exact_mod_cast h21
  have hShortZ : 5 * (r : ℤ) ≤ 24 * (m : ℤ) + 6 := by exact_mod_cast hShort
  have hd3 : d M ≤ 3 := by omega
  have hg6 : g M ≤ 6 := by omega
  have he3 : e M ≤ 3 := by omega
  interval_cases hdv : d M <;> interval_cases hgv : g M <;> interval_cases hev : e M <;> omega

/-- §4: the two profiles at `m = 21` do not occur, in every characteristic. -/
theorem exclude_twenty_one_moving (hm : Moves alg M) (hs : Scaled M) (hf : FiberProp M)
    (h21 : m = 21) (hShort : 5 * r ≤ 24 * m + 6) : False := by
  have hprof := twenty_one_profile hm hs hf h21 hShort
  let : Infinite F := infinite_ratFunc k
  obtain ⟨t0, hgood⟩ := exists_good_direction M (k := F) hs
  set l : Fin 2 → F := ![1, algebraMap F F t0] with hl
  -- the dimension inequalities of §§2–3
  have hsT := finrank_V0_le_T_add_bE M
  have h2R := two_T_le_bE_add_two_rE M hs l hgood
  have h2ν := two_T_le_bE_add_two_nu M hs l hgood
  have hBR : bE M + rE M l ≤ finrank F (LinearMap.range (directionalF M l)) := by
    rw [rank_directional_H_eq M hs l hgood.1]
    exact Submodule.finrank_mono (LinearMap.range_comp_le_range _ _)
  have hpair := finrank_pair_eq' (directionalU M l) (directionalW M l)
  change finrank F (LinearMap.range (directionalF M l)) = _ at hpair
  have hε := moving_direction_bound hm hs l
  unfold epsilon at hε
  have hσ := sigma_bound hm hs l
  have hνσ := nu_add_sigma_le hm hs l hgood.1
  have hTle : finrank F (Tsp M) ≤ finrank F (V0 M) := by
    rw [← finrank_V0H]
    exact Submodule.finrank_mono inf_le_right
  have hHE := LinearMap.finrank_range_add_finrank_ker (psi M)
  change bE M + finrank F (HE M) = finrank F (H M) at hHE
  have hn : n M = finrank F (H M) := rfl
  have hsv : s M = finrank F (V0 M) := rfl
  have hvdef : v M = n M - s M := rfl
  -- saturation (§4.1)
  have hR0 : rE M l = 0 := by omega
  have hν0 : nu M l = 0 := by omega
  have hu0 (i : Fin 2) (h : H M) (hpsi : psi M h = 0) : uOnH M (direction i) h = 0 := by
    have hri : finrank F (LinearMap.range (uOnHE M (direction i))) = 0 := by
      have := hgood.2.1 i
      unfold rE at this hR0
      omega
    have hbot := Submodule.finrank_eq_zero.mp hri
    have hmem : uOnHE M (direction i) ⟨h, hpsi⟩ ∈ LinearMap.range (uOnHE M (direction i)) :=
      LinearMap.mem_range_self _ _
    rw [hbot] at hmem
    exact (Submodule.mem_bot F).mp hmem
  have hY (i : Fin 2) (h : H M) : onSet (Yset M) (uOnH M (direction i) h) = 0 := by
    have hc : LinearMap.range ((onSet (Yset M)).comp (uOnH M l)) ≤
        LinearMap.range ((onSet (Yset M)).comp (directionalU M l)) := by
      rintro _ ⟨y, rfl⟩
      exact ⟨_, rfl⟩
    have h1 := hgood.2.2 i
    have h2 := Submodule.finrank_mono hc
    have hri : finrank F (LinearMap.range ((onSet (Yset M)).comp (uOnH M (direction i)))) = 0 := by
      unfold nu at hν0
      omega
    have hbot := Submodule.finrank_eq_zero.mp hri
    have hmem : (onSet (Yset M)).comp (uOnH M (direction i)) h ∈
        LinearMap.range ((onSet (Yset M)).comp (uOnH M (direction i))) :=
      LinearMap.mem_range_self _ _
    rw [hbot] at hmem
    exact (Submodule.mem_bot F).mp hmem
  by_cases hb2 : bE M = 2 * finrank F (Tsp M)
  · -- §4.3
    have h := s_le_t_of_bE_eq M hs hu0 hY hb2
    omega
  -- the remaining branch: `b_E = 6`, `t = 2`, `s = 8`, `n = 11`
  have hb6 : bE M = 6 := by omega
  have ht2 : finrank F (Tsp M) = 2 := by omega
  have hs8 : finrank F (V0 M) = 8 := by omega
  have hn11 : finrank F (H M) = 11 := by omega
  have hgd : g M + 2 * d M = 3 := by omega
  by_cases hTwo : (2 : F) = 0
  · -- §4.4 in characteristic two
    have : CharP F 2 := CharTwo.of_one_ne_zero_of_two_eq_zero one_ne_zero hTwo
    obtain ⟨hV0, hdisj⟩ := lift_consequences M hs hu0 hY (by omega) (by omega)
    have hsq (i : Fin 2) (x : Tsp M) :
        cSqT (M := M) i x ∈ subP1 M (S4BedingterAusschluss.Jspace M) ⊓ Usp M := by
      have hz := (second_lift M hs hTwo i (hu0 i) (hY i) hdisj x (hV0 i x)).1
      have hm' := c_sq_mem hm hs i (hu0 i) x hz
      change cVec M i.succ * cVec M i.succ * ((x : H M) : V) ∈ _
      rwa [mul_assoc]
    have hle : LinearMap.range (cSqT (M := M) 0) ⊔ LinearMap.range (cSqT (M := M) 1) ≤
        subP1 M (S4BedingterAusschluss.Jspace M) ⊓ Usp M := by
      refine sup_le ?_ ?_ <;> rintro _ ⟨x, rfl⟩ <;> exact hsq _ x
    have hSU := finrank_S_inf_U_le hs (M := M)
    have hd0 := LinearMap.finrank_range_of_inj (cSqT_injective hs (M := M) 0)
    have hd1 := LinearMap.finrank_range_of_inj (cSqT_injective hs (M := M) 1)
    have hsup := Submodule.finrank_sup_add_finrank_inf_eq
      (LinearMap.range (cSqT (M := M) 0)) (LinearMap.range (cSqT (M := M) 1))
    have hmono := Submodule.finrank_mono hle
    have hne : LinearMap.range (cSqT (M := M) 0) ⊓ LinearMap.range (cSqT (M := M) 1) ≠ ⊥ := by
      intro hbot
      rw [hbot, finrank_bot] at hsup
      omega
    obtain ⟨w, ⟨⟨x, rfl⟩, ⟨y, hy⟩⟩, hw0⟩ := Submodule.exists_mem_ne_zero_of_ne_bot hne
    have hx0 : ((x : H M) : V) ≠ 0 := by
      intro hx
      apply hw0
      change cVec M 1 * cVec M 1 * ((x : H M) : V) = 0
      rw [hx, mul_zero]
    have hrel : cVec M 1 * cVec M 1 * ((x : H M) : V) = cVec M 2 * cVec M 2 * ((y : H M) : V) :=
      hy.symm
    have hind := six_independent hm hs x.2.2 hx0 hrel
    -- all six vectors lie in `E`
    let EV : Submodule F V := (HE M).map (H M).subtype
    have hEV : finrank F EV = finrank F (HE M) := Submodule.finrank_map_subtype_eq _ _
    have hsqE (i : Fin 2) (z : Tsp M) :
        aVec M i.succ * aVec M i.succ * ((z : H M) : V) ∈ EV := by
      have hp := (second_lift M hs hTwo i (hu0 i) (hY i) hdisj z (hV0 i z)).2
      refine ⟨liftH M (direction i) (liftT M i z) (hV0 i z), hp, ?_⟩
      change lVec M (direction i) * (lVec M (direction i) * ((z : H M) : V)) = _
      rw [lVec_direction, mul_assoc]
    have hTE (z : Tsp M) : ((z : H M) : V) ∈ EV := ⟨z, z.2.1, rfl⟩
    have hmem (i : Fin 6) : ![((x : H M) : V),
        aVec M 1 * aVec M 1 * ((x : H M) : V), aVec M 2 * aVec M 2 * ((x : H M) : V),
        ((y : H M) : V), aVec M 1 * aVec M 1 * ((y : H M) : V),
        aVec M 2 * aVec M 2 * ((y : H M) : V)] i ∈ EV := by
      fin_cases i
      · exact hTE x
      · exact hsqE 0 x
      · exact hsqE 1 x
      · exact hTE y
      · exact hsqE 0 y
      · exact hsqE 1 y
    let b' : Fin 6 → EV := fun i => ⟨_, hmem i⟩
    have hb' : LinearIndependent F b' := LinearIndependent.of_comp EV.subtype hind
    have h6 := hb'.fintype_card_le_finrank
    simp only [Fintype.card_fin] at h6
    omega
  · -- characteristic not two: the quadratic budget of packages 3 and 4
    have hq := quadratic_dimension_budget M hs hTwo
    have hHP := quadratic_target_bound M
    have hY' := Y_error_bound M hs l hgood
    have hEE := rank_EE_le M l hgood
    omega

end Moving

end YangBounds.Slope.Brent

namespace YangBounds

open Slope Slope.Brent K327 Module

universe u

/-- §4 applied to an algorithm: `24·21 + 7 ≤ 5r`. -/
theorem exclude_short_scaled_twenty_one {k : Type u} [Field k] {m r : ℕ}
    (alg : BilinearAlgorithm k 3 2 m r) (hs : Scaled alg) (hf : FiberProp alg)
    (h21 : m = 21) (hShort : 5 * r ≤ 24 * m + 6) : False := by
  obtain ⟨M, hsM, hMoves⟩ := exists_moving_frame alg hs
  have hfM := moving_fiberProp hs hf hsM hMoves
  exact exclude_twenty_one_moving hMoves hsM hfM h21 hShort

/-- One step above Yang for every `m ≥ 17` with `m ≡ 0, 1 (mod 5)`, for any algorithm. -/
theorem yang_plus_one_seventeen_all_algorithm_length (K : Type u) [Field K]
    {m r : ℕ} (hm : 17 ≤ m) (hmod : m % 5 = 0 ∨ m % 5 = 1)
    (alg : BilinearAlgorithm K 3 2 m r) :
    24 * m + 7 ≤ 5 * r := by
  classical
  by_contra! hShort
  let : Infinite (RatFunc K) := infinite_ratFunc K
  let base := alg.baseChange (RatFunc K)
  let r' := (Finset.univ.filter fun i => base.alpha i ≠ 0).card
  let trimmed : BilinearAlgorithm (RatFunc K) 3 2 m r' := YangN3Teil2.removeZeroAlpha base
  have htrimmed : ∀ i, trimmed.alpha i ≠ 0 := YangN3Teil2.removeZeroAlpha_alpha_ne_zero base
  have hUpper : r' ≤ r := YangN3Teil2.removeZeroAlpha_length_le base
  obtain ⟨scaled, hs, -, hf⟩ := Fam.frame_gen trimmed htrimmed
  by_cases h21 : m = 21
  · exact exclude_short_scaled_twenty_one scaled hs hf h21 (by omega)
  · exact exclude_short_scaled_seventeen scaled hs hf hm h21 hmod (by omega)

/-- Goal 3: `24·21 + 7 ≤ 5 R_K(⟨3,2,21⟩)` over every field. -/
theorem lower_bound_yang_plus_one_twenty_one (K : Type u) [Field K] :
    24 * 21 + 7 ≤ 5 * YangBounds.tensorRank K 3 2 21 := by
  obtain ⟨alg⟩ := tensorRank_attained (K := K) (n := 3) (l := 2) (m := 21)
  exact yang_plus_one_seventeen_all_algorithm_length K (by norm_num) (by norm_num) alg

/-- Goal 2 extended by goal 3: `24m + 7 ≤ 5 R_K(⟨3,2,m⟩)` for all `m ≥ 17` with
`m ≡ 0, 1 (mod 5)`, over every field. -/
theorem lower_bound_yang_plus_one_seventeen_all (K : Type u) [Field K] (m : ℕ)
    (hm : 17 ≤ m) (hmod : m % 5 = 0 ∨ m % 5 = 1) :
    24 * m + 7 ≤ 5 * YangBounds.tensorRank K 3 2 m := by
  obtain ⟨alg⟩ := tensorRank_attained (K := K) (n := 3) (l := 2) (m := m)
  exact yang_plus_one_seventeen_all_algorithm_length K hm hmod alg

end YangBounds

open YangBounds.Slope.Brent in
#print axioms frobenius_linearIndependent
open YangBounds.Slope.Brent in
#print axioms psi_liftH_eq
open YangBounds.Slope.Brent in
#print axioms c_comb_Kprime
open YangBounds.Slope.Brent in
#print axioms psi_V0_zero
open YangBounds.Slope.Brent in
#print axioms s_le_t_of_bE_eq
open YangBounds.Slope.Brent in
#print axioms finrank_Lam_le
open YangBounds.Slope.Brent in
#print axioms lift_consequences
open YangBounds.Slope.Brent in
#print axioms second_lift
open YangBounds.Slope.Brent in
#print axioms w_at_lift
open YangBounds.Slope.Brent in
#print axioms nu_add_sigma_le
open YangBounds.Slope.Brent in
#print axioms finrank_S_inf_U_le
open YangBounds.Slope.Brent in
#print axioms c_sq_mem
open YangBounds.Slope.Brent in
#print axioms six_independent
open YangBounds.Slope.Brent in
#print axioms twenty_one_profile
open YangBounds.Slope.Brent in
#print axioms exclude_twenty_one_moving
#print axioms YangBounds.exclude_short_scaled_twenty_one
#print axioms YangBounds.yang_plus_one_seventeen_all_algorithm_length
#print axioms YangBounds.lower_bound_yang_plus_one_twenty_one
#print axioms YangBounds.lower_bound_yang_plus_one_seventeen_all
