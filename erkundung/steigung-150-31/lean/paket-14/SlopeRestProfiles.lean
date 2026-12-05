module

public import YangBounds.SlopeOmega
public import YangBounds.SlopeFiberK52

@[expose] public section

/-! # The slope 150/31 and one step above Yang for `m ≥ 17`, `m ≡ 0, 1 (mod 5)`, `m ≠ 21`

Notation as in packages 3 and 13: `H = f₀(N)`, `ψ(h) = (π(h) + b₀h)|_Ω` (`psi`),
`E = ker ψ` (`HE`, a subspace of `H`), `b_E = rk ψ` (`bE`), `u_λ` on `H` (`uOnH`),
`r_E(λ) = rk(u_λ|_E)` (`rE`), `EE = u₁(E) + u₂(E)`, `ν(λ) = rk(u_λ|_Y)` (`nu`).

Step (13): in the moving frame every `u_λ(E)` lies in `S ∩ L₀`, so `dim EE ≤ d`.
Step (14), (15): for `h ∈ T = V₀ ∩ E` we have `c_λ h = u_λ(h)|_Ω - ψ(a_λ h)`. The pair map
`T × T → V`, `(h₁, h₂) ↦ c₁h₁ + c₂h₂` is injective, also modulo `U`. Hence
`2 dim T ≤ b_E + dim EE`, and for a good direction `2 dim T ≤ b_E + 2ν(λ)`.
Step (16): `s ≤ dim T + b_E` and `b_E + r_E(λ) ≤ ε + σ ≤ 2g + 4d` give `s ≤ 3g + 6d`,
hence `150 m ≤ 31 r` over every field.
Step (goal 2): with `s ≤ 3g + 6d`, DIM1, DIM2, K39b and `d = 0 → s = 0`, the length
`5r ≤ 24m + 6` is impossible for `m ≥ 17`, `m ≡ 0, 1 (mod 5)`, `m ≠ 21`. No assumption on `2`. -/

noncomputable section

namespace YangBounds.Slope.Brent

open S4BedingterAusschluss K327 Fam Fam3 Module
open R328 (Dsp Gmap cLam lVec Usp)
open scoped BigOperators

universe u

section Fixed

variable {K : Type u} [Field K] {m r : ℕ}
variable (M : BilinearAlgorithm K 3 2 m r)

local notation "V" => (Fin r → K)
local notation "H" => S8.f0N

/-! ### The subspace `T = V₀ ∩ E` -/

/-- `V₀` as a subspace of `H`. -/
def V0H : Submodule K (H M) := (V0 M).comap (H M).subtype

/-- `T = V₀ ∩ E`, as a subspace of `H`. -/
def Tsp : Submodule K (H M) := HE M ⊓ V0H M

theorem finrank_V0H : finrank K (V0H M) = finrank K (V0 M) :=
  (Submodule.comapSubtypeEquivOfLe (famV0_V0_le_f0N M)).finrank_eq

/-- `s ≤ t + b_E`: the kernel of `ψ` on `V₀` is `T`. -/
theorem finrank_V0_le_T_add_bE : finrank K (V0 M) ≤ finrank K (Tsp M) + bE M := by
  have h := YangN3Teil3.finrank_map_add_finrank_inf_ker (psi M) (V0H M)
  have hle := Submodule.finrank_mono (LinearMap.map_le_range (f := psi M) (p := V0H M))
  have he : V0H M ⊓ LinearMap.ker (psi M) = Tsp M := inf_comm _ _
  rw [he, finrank_V0H] at h
  unfold bE
  omega

/-! ### The identity (14) -/

/-- The first directional error on `H` (copy of the private `uOnH_formula`). -/
theorem uOnH_formula' (l : Fin 2 → K) (h : H M) :
    uOnH M l h = R328.piNl M l h - lVec M l * R328.piN M h + cLam M l * (h : V) := by
  have he := congrArg (fun f : H M →ₗ[K] V × V => (f h).1) (directionalF_restrict M l)
  change uOnH M l h = (R328.Fl M l h).1 at he
  rw [he, R328.Fl_fst]

/-- Outside `Ω` every minor vector vanishes. -/
theorem cVec_zero_off_Om (hs : Scaled M) {t : Fin r} (ht : t ∉ Om M) (i : Fin 3) :
    cVec M i t = 0 := by
  have hy : t ∈ Yset M := ((scaled_basics_gen M hs).2.2.2.1 t).elim satzG_mem_Yset.mpr
    (fun h => (ht (satzG_mem_Om.mpr h)).elim)
  obtain ⟨h₁, h₂⟩ := ((scaled_basics_gen M hs).2.2.2.2 t).mp (satzG_mem_Yset.mp hy)
  fin_cases i
  · simp [cVec, decomp_aVec_zero M hs]
  · exact h₁
  · exact h₂

theorem Yset_of_not_Om (hs : Scaled M) {t : Fin r} (ht : t ∉ Om M) : t ∈ Yset M :=
  ((scaled_basics_gen M hs).2.2.2.1 t).elim satzG_mem_Yset.mpr
    (fun h => (ht (satzG_mem_Om.mpr h)).elim)

/-- The element `a_λ h ∈ H` for `h ∈ V₀`. -/
def liftH (l : Fin 2 → K) (h : H M) (hv : (h : V) ∈ V0 M) : H M :=
  ⟨lVec M l * (h : V), lVec_mul_mem_f0N M l hv⟩

/-- Identity (14): `ψ(a_λ h) = (a_λ (π(h) + b₀h) + u_λ(h) - c_λ h)|_Ω` for `h ∈ V₀`. -/
theorem psi_liftH (l : Fin 2 → K) (h : H M) (hv : (h : V) ∈ V0 M) :
    psi M (liftH M l h hv) = onSet (Om M)
      (lVec M l * (R328.piN M h + bVec M 0 * (h : V)) + uOnH M l h - cLam M l * (h : V)) := by
  rw [uOnH_formula']
  change onSet (Om M) (R328.piN M (liftH M l h hv) + bVec M 0 * (lVec M l * (h : V))) = _
  have hpi : R328.piN M (liftH M l h hv) = R328.piNl M l h := rfl
  rw [hpi]
  congr 1
  ring

/-- On `T`: `c_λ h = u_λ(h)|_Ω - ψ(a_λ h)`. -/
theorem c_mul_T_eq (hs : Scaled M) (l : Fin 2 → K) (h : H M) (hE : psi M h = 0)
    (hv : (h : V) ∈ V0 M) :
    cLam M l * (h : V) = onSet (Om M) (uOnH M l h) - psi M (liftH M l h hv) := by
  rw [psi_liftH]
  funext t
  have hz := congrFun hE t
  change onSet (Om M) (R328.piN M h + bVec M 0 * (h : V)) t = 0 at hz
  simp only [onSet_apply, Pi.sub_apply, Pi.add_apply, Pi.mul_apply] at hz ⊢
  split_ifs at hz ⊢ with ht
  · linear_combination lVec M l t * hz
  · simp [cLam, cVec_zero_off_Om M hs ht]

/-! ### The pair map on `T × T` -/

/-- `(h₁, h₂) ↦ c₁h₁ + c₂h₂` on `T × T`. -/
def tPair : (Tsp M × Tsp M) →ₗ[K] V :=
  (LinearMap.mulLeft K (cVec M 1)).comp
      ((H M).subtype.comp ((Tsp M).subtype.comp (LinearMap.fst K (Tsp M) (Tsp M)))) +
    (LinearMap.mulLeft K (cVec M 2)).comp
      ((H M).subtype.comp ((Tsp M).subtype.comp (LinearMap.snd K (Tsp M) (Tsp M))))

theorem tPair_apply (x : Tsp M × Tsp M) :
    tPair M x = cVec M 1 * ((x.1 : H M) : V) + cVec M 2 * ((x.2 : H M) : V) := rfl

theorem tPair_injective (hs : Scaled M) : Function.Injective (tPair M) := by
  refine (injective_iff_map_eq_zero _).mpr fun x hx => ?_
  have hz : cVec M 1 * ((x.1 : H M) : V) + cVec M 2 * ((x.2 : H M) : V) = 0 := hx
  obtain ⟨h1, h2⟩ := c_comb_injective M hs (x.1 : H M).2 (x.2 : H M).2 hz
  exact Prod.ext (Subtype.ext (Subtype.ext h1)) (Subtype.ext (Subtype.ext h2))

/-- `c₁h₁ + c₂h₂ ∈ Z` for `h₁, h₂ ∈ H`, by the Koszul syzygy `(-(a₁h₁ + a₂h₂), h₁, h₂)`. -/
theorem c_comb_mem_Z (hs : Scaled M) {h₁ h₂ : V} (hh₁ : h₁ ∈ H M) (hh₂ : h₂ ∈ H M) :
    cVec M 1 * h₁ + cVec M 2 * h₂ ∈ Z M := by
  let j : Fin 3 → V := ![-(aVec M 1 * h₁ + aVec M 2 * h₂), h₁, h₂]
  have hj : j ∈ J30 M := by
    apply (mem_J30 M).2
    refine ⟨?_, ?_⟩
    · intro i
      fin_cases i
      · exact (S4BedingterAusschluss.Jspace M).neg_mem ((S4BedingterAusschluss.Jspace M).add_mem (a_mul_H_mem_J M hs 1 ⟨h₁, hh₁⟩)
          (a_mul_H_mem_J M hs 2 ⟨h₂, hh₂⟩))
      · exact famV0_f0N_le_J M hh₁
      · exact famV0_f0N_le_J M hh₂
    · change -(aVec M 1 * h₁ + aVec M 2 * h₂) + aVec M 1 * h₁ + aVec M 2 * h₂ = 0
      abel
  have htheta := (decomp_gen M hs).2.2.1 j hj
  change Theta M j = cVec M 1 * h₁ + cVec M 2 * h₂ at htheta
  exact ⟨j, hj, htheta⟩

/-- The pair map stays injective modulo `U`, because `Z ∩ K′ = 0`. -/
theorem tPair_mod_U_injective (hs : Scaled M) :
    Function.Injective ((Usp M).mkQ.comp (tPair M)) := by
  refine (injective_iff_map_eq_zero _).mpr fun x hx => ?_
  have hU : tPair M x ∈ Usp M := (Submodule.Quotient.mk_eq_zero (Usp M)).1 hx
  have hZ : tPair M x ∈ Z M := c_comb_mem_Z M hs (x.1 : H M).2 (x.2 : H M).2
  have hdisj : Disjoint (Z M) (Kprime M) := (decomp_gen M hs).2.2.2.2.1
  have h0 : tPair M x = 0 := (Submodule.disjoint_def.mp hdisj) _ hZ (Submodule.mem_inf.mp hU).1
  exact tPair_injective M hs (h0.trans (map_zero _).symm)

/-- The errors of `T` along the two coordinate directions, restricted to `Ω`. -/
def tErr : Submodule K V :=
  ((Tsp M).map (uOnH M (direction 0)) ⊔ (Tsp M).map (uOnH M (direction 1))).map (onSet (Om M))

theorem c_succ_mem (hs : Scaled M) (i : Fin 2) (y : Tsp M) :
    cVec M i.succ * ((y : H M) : V) =
      onSet (Om M) (uOnH M (direction i) y) -
        psi M (liftH M (direction i) y (y.2.2 : ((y : H M) : V) ∈ V0 M)) := by
  have hc : cLam M (direction i) = cVec M i.succ := by
    fin_cases i <;> simp [direction, cLam]
  rw [← hc]
  exact c_mul_T_eq M hs _ _ y.2.1 _

theorem uOnH_T_mem (i : Fin 2) (y : Tsp M) :
    uOnH M (direction i) y ∈
      (Tsp M).map (uOnH M (direction 0)) ⊔ (Tsp M).map (uOnH M (direction 1)) := by
  fin_cases i
  · exact Submodule.mem_sup_left ⟨y, y.2, rfl⟩
  · exact Submodule.mem_sup_right ⟨y, y.2, rfl⟩

/-- The image of the pair map lies in `ψ(H) + (u₁(T) + u₂(T))|_Ω`. -/
theorem tPair_range_le (hs : Scaled M) :
    LinearMap.range (tPair M) ≤ LinearMap.range (psi M) ⊔ tErr M := by
  rintro _ ⟨x, rfl⟩
  have key (i : Fin 2) (y : Tsp M) :
      cVec M i.succ * ((y : H M) : V) ∈ LinearMap.range (psi M) ⊔ tErr M := by
    rw [c_succ_mem M hs i y, sub_eq_add_neg]
    refine Submodule.add_mem _ (Submodule.mem_sup_right ⟨_, uOnH_T_mem M i y, rfl⟩)
      (Submodule.mem_sup_left ?_)
    exact (LinearMap.range (psi M)).neg_mem (LinearMap.mem_range_self _ _)
  rw [tPair_apply]
  exact Submodule.add_mem _ (key 0 x.1) (key 1 x.2)

theorem T_map_le_range (l : Fin 2 → K) :
    (Tsp M).map (uOnH M l) ≤ LinearMap.range (uOnHE M l) := by
  rintro _ ⟨y, hy, rfl⟩
  exact ⟨⟨y, hy.1⟩, rfl⟩

/-- Fixed-frame core of (15): `2 dim T ≤ b_E + dim EE`. -/
theorem two_T_le_bE_add_EE (hs : Scaled M) :
    2 * finrank K (Tsp M) ≤ bE M + finrank K (EE M) := by
  have : Module.Free K (Tsp M) :=
    @Module.Free.of_divisionRing K (Tsp M) _ (Submodule.addCommGroup _) _
  have hinj := LinearMap.finrank_range_of_inj (tPair_injective M hs)
  rw [Module.finrank_prod] at hinj
  have hle := Submodule.finrank_mono (tPair_range_le M hs)
  have hsup := Submodule.finrank_add_le_finrank_add_finrank (LinearMap.range (psi M)) (tErr M)
  have hmap := Submodule.finrank_map_le (onSet (Om M))
    ((Tsp M).map (uOnH M (direction 0)) ⊔ (Tsp M).map (uOnH M (direction 1)))
  have hX : (Tsp M).map (uOnH M (direction 0)) ⊔ (Tsp M).map (uOnH M (direction 1)) ≤ EE M :=
    sup_le_sup (T_map_le_range M _) (T_map_le_range M _)
  have hXd := Submodule.finrank_mono hX
  change finrank K (tErr M) ≤ _ at hmap
  unfold bE
  omega

/-! ### The `ν` part of (15) -/

/-- `h ↦ [u_i(h)|_Ω]` on `T`, modulo `U`. -/
def tErrQ (i : Fin 2) : Tsp M →ₗ[K] V ⧸ Usp M :=
  (Usp M).mkQ.comp ((onSet (Om M)).comp ((uOnH M (direction i)).comp (Tsp M).subtype))

/-- `h ↦ u_i(h)|_Y` on `T`. -/
def tErrY (i : Fin 2) : Tsp M →ₗ[K] V :=
  (onSet (Yset M)).comp ((uOnH M (direction i)).comp (Tsp M).subtype)

/-- A first error with vanishing `Y` part lies in `U`, so its `Ω` part is zero modulo `U`. -/
theorem ker_tErrY_le (hs : Scaled M) (i : Fin 2) :
    LinearMap.ker (tErrY M i) ≤ LinearMap.ker (tErrQ M i) := by
  intro y hy
  have hY : onSet (Yset M) (uOnH M (direction i) y) = 0 := hy
  let w := uOnH M (direction i) y
  have hK : w ∈ Kprime M :=
    (Submodule.mem_inf.mp (directional_d2 M hs (direction i)
      (Submodule.inclusion (f0N_le_HLambda M (direction i)) (y : H M))).1).1.1
  have hsupp : w ∈ KOn (Om M) := by
    apply mem_KOn.mpr
    intro t ht
    have h := congrFun hY t
    simpa [onSet_apply, Yset_of_not_Om M hs ht] using h
  have hOm : onSet (Om M) w = w := by
    funext t
    rw [onSet_apply]
    split_ifs with ht
    · rfl
    · exact (mem_KOn.mp hsupp t ht).symm
  change (Usp M).mkQ (onSet (Om M) w) = 0
  rw [hOm]
  exact (Submodule.Quotient.mk_eq_zero (Usp M)).2 (Submodule.mem_inf.mpr ⟨hK, hsupp⟩)

/-- Rank comparison through the kernels: `rk [u_i|_Ω] mod U ≤ rk u_i|_Y` on `T`. -/
theorem tErrQ_rank_le (hs : Scaled M) (i : Fin 2) :
    finrank K (LinearMap.range (tErrQ M i)) ≤ finrank K (LinearMap.range (tErrY M i)) := by
  have hf := LinearMap.finrank_range_add_finrank_ker (K := K) («V» := ↥(Tsp M)) (V₂ := V)
    (tErrY M i)
  have hg := LinearMap.finrank_range_add_finrank_ker (K := K) («V» := ↥(Tsp M))
    (V₂ := V ⧸ Usp M) (tErrQ M i)
  have hk := Submodule.finrank_mono (ker_tErrY_le M hs i)
  omega

/-- The image of the pair map modulo `U` lies in `[ψ(H)] + [u₁(T)|_Ω] + [u₂(T)|_Ω]`. -/
theorem tPair_mod_U_range_le (hs : Scaled M) :
    LinearMap.range ((Usp M).mkQ.comp (tPair M)) ≤
      (LinearMap.range (psi M)).map (Usp M).mkQ ⊔
        (LinearMap.range (tErrQ M 0) ⊔ LinearMap.range (tErrQ M 1)) := by
  rintro _ ⟨x, rfl⟩
  have key (i : Fin 2) (y : Tsp M) :
      (Usp M).mkQ (cVec M i.succ * ((y : H M) : V)) ∈
        (LinearMap.range (psi M)).map (Usp M).mkQ ⊔
          (LinearMap.range (tErrQ M 0) ⊔ LinearMap.range (tErrQ M 1)) := by
    rw [c_succ_mem M hs i y, map_sub, sub_eq_add_neg]
    refine Submodule.add_mem _ (Submodule.mem_sup_right ?_) (Submodule.mem_sup_left ?_)
    · have hq : (Usp M).mkQ (onSet (Om M) (uOnH M (direction i) y)) = tErrQ M i y := rfl
      rw [hq]
      fin_cases i
      · exact Submodule.mem_sup_left (LinearMap.mem_range_self _ _)
      · exact Submodule.mem_sup_right (LinearMap.mem_range_self _ _)
    · exact Submodule.neg_mem _ ⟨_, LinearMap.mem_range_self _ _, rfl⟩
  change (Usp M).mkQ (tPair M x) ∈ _
  rw [tPair_apply, map_add]
  exact Submodule.add_mem _ (key 0 x.1) (key 1 x.2)

/-- `rk(u_i|_Y)` on `T` is at most `ν(λ)` for a good direction `λ`. -/
theorem tErrY_rank_le_nu (l : Fin 2 → K) (hgood : GoodDirection M l) (i : Fin 2) :
    finrank K (LinearMap.range (tErrY M i)) ≤ nu M l := by
  have h1 : LinearMap.range (tErrY M i) ≤
      LinearMap.range ((onSet (Yset M)).comp (uOnH M (direction i))) := by
    rintro _ ⟨y, rfl⟩
    exact ⟨y, rfl⟩
  have h2 : LinearMap.range ((onSet (Yset M)).comp (uOnH M l)) ≤
      LinearMap.range ((onSet (Yset M)).comp (directionalU M l)) := by
    rintro _ ⟨y, rfl⟩
    exact ⟨_, rfl⟩
  have h3 := hgood.2.2 i
  have h1' := Submodule.finrank_mono h1
  have h2' := Submodule.finrank_mono h2
  unfold nu
  omega

/-- The `ν` part of (15): `2 dim T ≤ b_E + 2ν(λ)` for a good direction. -/
theorem two_T_le_bE_add_two_nu (hs : Scaled M) (l : Fin 2 → K) (hgood : GoodDirection M l) :
    2 * finrank K (Tsp M) ≤ bE M + 2 * nu M l := by
  have : Module.Free K (Tsp M) :=
    @Module.Free.of_divisionRing K (Tsp M) _ (Submodule.addCommGroup _) _
  have hinj := LinearMap.finrank_range_of_inj (tPair_mod_U_injective M hs)
  rw [Module.finrank_prod] at hinj
  have hle := Submodule.finrank_mono (tPair_mod_U_range_le M hs)
  have hsup := Submodule.finrank_add_le_finrank_add_finrank
    ((LinearMap.range (psi M)).map (Usp M).mkQ)
    (LinearMap.range (tErrQ M 0) ⊔ LinearMap.range (tErrQ M 1))
  have hsup2 := Submodule.finrank_add_le_finrank_add_finrank
    (LinearMap.range (tErrQ M 0)) (LinearMap.range (tErrQ M 1))
  have hpsi := Submodule.finrank_map_le (Usp M).mkQ (LinearMap.range (psi M))
  have hq0 := tErrQ_rank_le M hs 0
  have hq1 := tErrQ_rank_le M hs 1
  have hn0 := tErrY_rank_le_nu M l hgood 0
  have hn1 := tErrY_rank_le_nu M l hgood 1
  unfold bE
  omega

/-- The `R` part of (15): `2 dim T ≤ b_E + 2 r_E(λ)` for a good direction. -/
theorem two_T_le_bE_add_two_rE (hs : Scaled M) (l : Fin 2 → K) (hgood : GoodDirection M l) :
    2 * finrank K (Tsp M) ≤ bE M + 2 * rE M l := by
  have h := two_T_le_bE_add_EE M hs
  have h' := rank_EE_le M l hgood
  omega

end Fixed

/-! ### The moving frame -/

section Moving

variable {k : Type u} [Field k] {m r : ℕ}
variable {alg : BilinearAlgorithm k 3 2 m r} {M : BilinearAlgorithm (RatFunc k) 3 2 m r}

local notation "F" => RatFunc k
local notation "V" => (Fin r → F)
local notation "H" => S8.f0N

/-- (13): `u_λ(E) ⊆ A = S ∩ L₀` for every direction, in every characteristic. -/
theorem uOnHE_range_le_A (hm : Moves alg M) (hs : Scaled M) (l : Fin 2 → F) :
    LinearMap.range (uOnHE M l) ≤ subP1 M (S4BedingterAusschluss.Jspace M) ⊓ L0 M := by
  rintro _ ⟨h, rfl⟩
  let y := Submodule.inclusion (f0N_le_HLambda M l) (h : H M)
  have hu : uOnHE M l h = directionalU M l y := rfl
  have hS : directionalU M l y ∈ subP1 M (S4BedingterAusschluss.Jspace M) := by
    have hf := congrArg Prod.fst (directional_factor M hs l y)
    change directionalU M l y = -brentU M (directionSyzygy M l y) at hf
    rw [hf]
    exact (subP1 M _).neg_mem (moving_brent_range hm (LinearMap.mem_range_self _ _))
  have hK := (syzygy_dimension M hs).1 hS
  obtain ⟨hD, hG⟩ := directional_d2 M hs l y
  have hw : directionalW M l y ∈ Kprime M := (Submodule.mem_inf.mp hD).1.2
  have hzero : cLam M l * (piBase M l y + bVec M 0 * (y : V)) = 0 := by
    funext t
    by_cases ht : t ∈ Om M
    · have hz := congrFun (show psi M (h : H M) = 0 from h.2) t
      change onSet (Om M) (R328.piN M h + bVec M 0 * ((h : H M) : V)) t = 0 at hz
      simp only [onSet_apply, ht, ↓reduceIte] at hz
      change R328.piN M h t + bVec M 0 t * ((h : H M) : V) t = 0 at hz
      change cLam M l t * (R328.piN M h t + bVec M 0 t * ((h : H M) : V) t) = 0
      rw [hz, mul_zero]
    · change cLam M l t * _ = 0
      simp [cLam, cVec_zero_off_Om M hs ht]
  rw [hzero, R328.Gmap_apply] at hG
  have hb : bVec M 0 * directionalU M l y = directionalW M l y := sub_eq_zero.mp hG
  rw [hu]
  refine ⟨hS, hK, ?_⟩
  change bVec M 0 * directionalU M l y ∈ Kpp M
  rw [hb]
  exact decomp_Kprime_le_Kpp M hw

/-- (13): `EE ⊆ S ∩ L₀`. -/
theorem EE_le_A (hm : Moves alg M) (hs : Scaled M) :
    EE M ≤ subP1 M (S4BedingterAusschluss.Jspace M) ⊓ L0 M :=
  sup_le (uOnHE_range_le_A hm hs _) (uOnHE_range_le_A hm hs _)

/-- (13): `dim EE ≤ d`. -/
theorem finrank_EE_le_d (hm : Moves alg M) (hs : Scaled M) :
    (finrank F (EE M) : ℤ) ≤ d M := by
  have h := Submodule.finrank_mono (EE_le_A hm hs)
  have hd : (finrank F ↥(subP1 M (S4BedingterAusschluss.Jspace M) ⊓ L0 M) : ℤ) = d M :=
    finrank_S_inf_L0 M hs
  omega

/-- (15): `2 dim(V₀ ∩ E) ≤ b_E + min(d, 2R, 2ν)` for a good direction `λ`. -/
theorem rank_filter (hm : Moves alg M) (hs : Scaled M) (l : Fin 2 → F)
    (hgood : GoodDirection M l) :
    2 * (finrank F (Tsp M) : ℤ) ≤
      bE M + min (d M) (min (2 * (rE M l : ℤ)) (2 * (nu M l : ℤ))) := by
  have h1 := two_T_le_bE_add_EE M hs
  have h2 := finrank_EE_le_d hm hs
  have h3 := two_T_le_bE_add_two_rE M hs l hgood
  have h4 := two_T_le_bE_add_two_nu M hs l hgood
  rw [← min_add_add_left, ← min_add_add_left]
  refine le_min (by omega) (le_min (by omega) (by omega))

/-- `b_E + r_E(λ) ≤ ε + σ ≤ 2g + 4d` when `c_λ` does not vanish on `Ω`. -/
theorem bE_add_rE_le (hm : Moves alg M) (hs : Scaled M) (l : Fin 2 → F)
    (hnz : ∀ t ∈ Om M, cLam M l t ≠ 0) :
    (bE M : ℤ) + rE M l ≤ 2 * g M + 4 * d M := by
  have he := rank_directional_H_eq M hs l hnz
  have hle := Submodule.finrank_mono
    (LinearMap.range_comp_le_range (Submodule.inclusion (f0N_le_HLambda M l)) (directionalF M l))
  change finrank F (LinearMap.range (directionalOnH M l)) ≤ _ at hle
  have hp := pair_rank_bound hm hs l
  omega

/-- (16): `2s ≤ 3 b_E + 2R ≤ 3(ε + σ)`, hence `s ≤ 3g + 6d`. -/
theorem two_s_le (hs : Scaled M) (l : Fin 2 → F)
    (hgood : GoodDirection M l) :
    2 * s M ≤ 3 * (bE M : ℤ) + 2 * rE M l := by
  have h1 := finrank_V0_le_T_add_bE M
  have h2 := two_T_le_bE_add_two_rE M hs l hgood
  unfold s
  omega

/-- `s ≤ 3g + 6d` in the moving frame, without an assumption on the characteristic. -/
theorem s_bound_three (hm : Moves alg M) (hs : Scaled M) : s M ≤ 3 * g M + 6 * d M := by
  let : Infinite F := infinite_ratFunc k
  obtain ⟨t, hgood⟩ := exists_good_direction M (k := F) hs
  have h1 := two_s_le hs _ hgood
  have h2 := bE_add_rE_le hm hs _ hgood.1
  omega

/-- The slope 150/31 in the moving frame. -/
theorem slope_150_31_moving (hm : Moves alg M) (hs : Scaled M) :
    150 * (m : ℤ) ≤ 31 * (r : ℤ) := by
  have hsb := s_bound_three hm hs
  obtain ⟨hDIM1, hDIM2⟩ := slope_dimension_identities M hs
  obtain ⟨hv, hg, hd, he, hh⟩ := koszul_defects_nonneg M hs
  have hx : x M = 5 * (r : ℤ) - 24 * (m : ℤ) := rfl
  omega

end Moving

end YangBounds.Slope.Brent

namespace YangBounds

open Slope Slope.Brent K327 Module

universe u

/-- Every algorithm for `⟨3,2,m⟩` over any field has length `r` with `150 m ≤ 31 r`. -/
theorem slope_150_31_algorithm_length (K : Type u) [Field K] {m r : ℕ}
    (alg : BilinearAlgorithm K 3 2 m r) : 150 * m ≤ 31 * r := by
  classical
  let : Infinite (RatFunc K) := infinite_ratFunc K
  let base := alg.baseChange (RatFunc K)
  let r' := (Finset.univ.filter fun i => base.alpha i ≠ 0).card
  let trimmed : BilinearAlgorithm (RatFunc K) 3 2 m r' := YangN3Teil2.removeZeroAlpha base
  have htrimmed : ∀ i, trimmed.alpha i ≠ 0 := YangN3Teil2.removeZeroAlpha_alpha_ne_zero base
  have hUpper : r' ≤ r := YangN3Teil2.removeZeroAlpha_length_le base
  obtain ⟨scaled, hs, -, -⟩ := Fam.frame_gen trimmed htrimmed
  obtain ⟨M, hsM, hMoves⟩ := exists_moving_frame scaled hs
  have h := slope_150_31_moving hMoves hsM
  omega

/-- Goal 1: `150 m ≤ 31 R_K(⟨3,2,m⟩)` over every field. -/
theorem lower_bound_slope_150_31 (K : Type u) [Field K] (m : ℕ) :
    150 * m ≤ 31 * YangBounds.tensorRank K 3 2 m := by
  obtain ⟨alg⟩ := tensorRank_attained (K := K) (n := 3) (l := 2) (m := m)
  exact slope_150_31_algorithm_length K alg

/-- The finite case check of goal 2: no defect profile fits a length `5r ≤ 24m + 6`. -/
theorem no_short_profile_seventeen {m r x v g d e hStar s : ℤ}
    (hm : 17 ≤ m) (h21 : m ≠ 21) (hmod : m % 5 = 0 ∨ m % 5 = 1)
    (hx : x = 5 * r - 24 * m) (hShort : x ≤ 6)
    (hv : 0 ≤ v) (hg : 0 ≤ g) (hd : 0 ≤ d) (he : 0 ≤ e) (hh : 0 ≤ hStar) (hs0 : 0 ≤ s)
    (hDIM1 : x = v + g + 2 * d + 2 * e + hStar)
    (hDIM2 : 5 * s = 3 * m - 8 * x + 10 * g + 15 * d + 15 * e + 5 * hStar)
    (hK39b : 2 ≤ s → 3 ≤ v) (hP11 : d = 0 → s = 0) (hS : s ≤ 3 * g + 6 * d) : False := by
  have hxv : x = 0 ∨ x = 1 ∨ x = 5 ∨ x = 6 := by omega
  have hd3 : d ≤ 3 := by omega
  have hg6 : g ≤ 6 := by omega
  have he3 : e ≤ 3 := by omega
  have hh6 : hStar ≤ 6 := by omega
  rcases hxv with hx' | hx' | hx' | hx' <;> subst hx' <;>
    interval_cases d <;> interval_cases g <;> interval_cases e <;> omega

/-- Apply the case check to a moving frame. -/
theorem exclude_short_scaled_seventeen {k : Type u} [Field k] {m r : ℕ}
    (alg : BilinearAlgorithm k 3 2 m r) (hs : Scaled alg) (hf : FiberProp alg)
    (hm : 17 ≤ m) (h21 : m ≠ 21) (hmod : m % 5 = 0 ∨ m % 5 = 1)
    (hShort : 5 * r ≤ 24 * m + 6) : False := by
  obtain ⟨M, hsM, hMoves⟩ := exists_moving_frame alg hs
  have hfM := moving_fiberProp hs hf hsM hMoves
  have hP11 (hdZero : d M = 0) : s M = 0 := zero_d_s_eq_zero hMoves hsM hfM hdZero
  have hx : x M = 5 * (r : ℤ) - 24 * (m : ℤ) := rfl
  have hs0 : 0 ≤ s M := by unfold s; omega
  have hmodZ : (m : ℤ) % 5 = 0 ∨ (m : ℤ) % 5 = 1 := by omega
  obtain ⟨hDIM1, hDIM2⟩ := slope_dimension_identities M hsM
  obtain ⟨hv, hg, hd, he, hh⟩ := koszul_defects_nonneg M hsM
  exact no_short_profile_seventeen (by exact_mod_cast hm) (by omega) hmodZ hx (by omega)
    hv hg hd he hh hs0 hDIM1 hDIM2 (large_s_defect hMoves) hP11 (s_bound_three hMoves hsM)

/-- One step above Yang for any algorithm, in every characteristic. -/
theorem yang_plus_one_seventeen_algorithm_length (K : Type u) [Field K]
    {m r : ℕ} (hm : 17 ≤ m) (hmod : m % 5 = 0 ∨ m % 5 = 1) (h21 : m ≠ 21)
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
  exact exclude_short_scaled_seventeen scaled hs hf hm h21 hmod (by omega)

/-- Goal 2: `24m + 7 ≤ 5 R_K(⟨3,2,m⟩)` for `m ≥ 17`, `m ≡ 0, 1 (mod 5)`, `m ≠ 21`,
over every field. -/
theorem lower_bound_yang_plus_one_seventeen (K : Type u) [Field K] (m : ℕ)
    (hm : 17 ≤ m) (hmod : m % 5 = 0 ∨ m % 5 = 1) (h21 : m ≠ 21) :
    24 * m + 7 ≤ 5 * YangBounds.tensorRank K 3 2 m := by
  obtain ⟨alg⟩ := tensorRank_attained (K := K) (n := 3) (l := 2) (m := m)
  exact yang_plus_one_seventeen_algorithm_length K hm hmod h21 alg

end YangBounds

open YangBounds.Slope.Brent in
#print axioms finrank_V0_le_T_add_bE
open YangBounds.Slope.Brent in
#print axioms psi_liftH
open YangBounds.Slope.Brent in
#print axioms c_mul_T_eq
open YangBounds.Slope.Brent in
#print axioms tPair_injective
open YangBounds.Slope.Brent in
#print axioms tPair_mod_U_injective
open YangBounds.Slope.Brent in
#print axioms two_T_le_bE_add_EE
open YangBounds.Slope.Brent in
#print axioms two_T_le_bE_add_two_nu
open YangBounds.Slope.Brent in
#print axioms two_T_le_bE_add_two_rE
open YangBounds.Slope.Brent in
#print axioms uOnHE_range_le_A
open YangBounds.Slope.Brent in
#print axioms finrank_EE_le_d
open YangBounds.Slope.Brent in
#print axioms rank_filter
open YangBounds.Slope.Brent in
#print axioms bE_add_rE_le
open YangBounds.Slope.Brent in
#print axioms two_s_le
open YangBounds.Slope.Brent in
#print axioms s_bound_three
open YangBounds.Slope.Brent in
#print axioms slope_150_31_moving
#print axioms YangBounds.slope_150_31_algorithm_length
#print axioms YangBounds.lower_bound_slope_150_31
#print axioms YangBounds.no_short_profile_seventeen
#print axioms YangBounds.exclude_short_scaled_seventeen
#print axioms YangBounds.yang_plus_one_seventeen_algorithm_length
#print axioms YangBounds.lower_bound_yang_plus_one_seventeen
