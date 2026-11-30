module

public import YangBounds.FamBasics
public import YangBounds.FamBrent
public import YangBounds.FamDefs
public import YangBounds.K327SatzG

@[expose] public section

/-!
# D-03: statement (K3) for arbitrary `m`, `r`

Task S11-04 (stage 11, round 2, gate item 3). Plan: `lean/prosa/s11_familie3_bauplan.md`,
Section 4.4 (Glied 6) and Section 6.2 (wording): for a scaled algorithm of length `r` for
`⟨3,2,m⟩`, `dim V_0 + 2·|Y| ≤ 4·dim K′`.

Proof, steps (6.1) to (6.8) of the plan, with `a := a_1`, `b := b_0`, `c := c_1`:

* `π` on `J` as a linear map `piJ` (plan, Section 7, note 1), from the coordinates of `J` in
  the basis `q_k` (`S8.qVec_linearIndependent`).
* (6.1), (6.2): `Ψ(u, s) = (b·u − s)|_Y` maps `K′ × K′` onto `K^Y`; with
  `D := (K′ × K′) ∩ ker Ψ` (inside `K^r × K^r`) this gives `dim D = 2·dim K′ − |Y|`.
* (6.3), (6.4): for `h ∈ J` with `a·h ∈ J`, `u(h) = π(a·h) − a·π(h) + c·h` and
  `s(h) = b·π(a·h) − b_1·π(h)` lie in `K′`, and `b·u(h) − s(h) = c·(π(h) + b·h)`, which
  vanishes on `Y`.
* (6.5) to (6.7): `Φ : V_0 → D × D`, `v ↦ (F(v), F(a·v))` is injective, through
  `c²·v = c·u(v) + a·(b·u(v) − s(v)) − (b·u(a·v) − s(a·v))` and `K327.decomp_W_Theta_eq_zero`.
* (6.8): `dim V_0 ≤ 2·dim D`.

Only (SC) is used. No `sorry`, no new axioms, no `native_decide`.
-/

namespace YangBounds
namespace Fam3

open S4BedingterAusschluss K327 Fam Module
open S8 (f0N)

universe u

variable {K : Type u} [Field K]

section PiJ

variable {m r : ℕ} (alg : BilinearAlgorithm K 3 2 m r)

/-- `y ↦ j_y = Σ_k y_k q_k` as a linear map `K^m → K^r`. -/
noncomputable def jL : (Fin m → K) →ₗ[K] (Fin r → K) := Fintype.linearCombination K (qVec alg)

theorem jL_apply (y : Fin m → K) : jL alg y = jv alg y := by
  rw [jL, Fintype.linearCombination_apply]
  rfl

theorem jL_injective : Function.Injective (jL alg) := by
  rw [← LinearMap.ker_eq_bot, LinearMap.ker_eq_bot']
  intro y hy
  rw [jL, Fintype.linearCombination_apply] at hy
  funext k
  exact Fintype.linearIndependent_iff.mp (S8.qVec_linearIndependent alg) y hy k

theorem range_jL : LinearMap.range (jL alg) = Jspace alg :=
  Fintype.range_linearCombination K (qVec alg)

/-- `π : J → K^r`, `π(j_y) = Σ_k y_k p_k`, as a linear map on `J`. -/
noncomputable def piJ : ↥(Jspace alg) →ₗ[K] (Fin r → K) :=
  (Fintype.linearCombination K (pVec alg)).comp
    ((LinearEquiv.ofInjective (jL alg) (jL_injective alg)).symm.toLinearMap.comp
      (LinearEquiv.ofEq _ _ (range_jL alg).symm).toLinearMap)

theorem piJ_eq (x : ↥(Jspace alg)) (y : Fin m → K) (hy : jv alg y = x) :
    piJ alg x = piv alg y := by
  have e : (LinearEquiv.ofInjective (jL alg) (jL_injective alg)).symm
      (LinearEquiv.ofEq _ _ (range_jL alg).symm x) = y := by
    rw [LinearEquiv.symm_apply_eq]
    apply Subtype.ext
    rw [LinearEquiv.coe_ofEq_apply, LinearEquiv.ofInjective_apply, jL_apply, hy]
  simp only [piJ, LinearMap.comp_apply, LinearEquiv.coe_coe, e,
    Fintype.linearCombination_apply]
  rfl

/-- Step (6.3), first half: for `x, x' ∈ J` with `x' = a_1·x`,
`u = π(x') − a_1·π(x) + c_1·x ∈ K′`. -/
theorem piJ_u_mem (hs : Scaled alg) (x x' : ↥(Jspace alg))
    (hx : (x' : Fin r → K) = aVec alg 1 * x) :
    piJ alg x' - aVec alg 1 * piJ alg x + cVec alg 1 * (x : Fin r → K) ∈ Kprime alg := by
  obtain ⟨-, -, -, -, -, -, hkap, -, -, hC'⟩ := brent_groups_gen alg hs
  obtain ⟨y, hy⟩ := (mem_Jspace alg).mp x.2
  obtain ⟨y', hy'⟩ := (mem_Jspace alg).mp x'.2
  have hy0 : jv alg y = x := hy
  have hy0' : jv alg y' = x' := hy'
  rw [piJ_eq alg x y hy0, piJ_eq alg x' y' hy0']
  have hrel : jv alg y' = aVec alg 1 * jv alg y := by rw [hy0', hy0, hx]
  have e : piv alg y' - aVec alg 1 * piv alg y + cVec alg 1 * (x : Fin r → K) =
      kappa alg y' + (cVec alg 1 * jv alg y - aVec alg 1 * kappa alg y) := by
    rw [← hy0]
    simp only [kappa]
    rw [hrel]
    ring
  rw [e]
  exact Submodule.add_mem _ (hkap y') (hC' 1 (by decide) y)

/-- Step (6.3), second half: for `x, x' ∈ J`, `s = b_0·π(x') − b_1·π(x) ∈ K′`. -/
theorem piJ_s_mem (hs : Scaled alg) (x x' : ↥(Jspace alg)) :
    bVec alg 0 * piJ alg x' - bVec alg 1 * piJ alg x ∈ Kprime alg := by
  obtain ⟨-, -, -, -, -, -, -, hbpi, -, -⟩ := brent_groups_gen alg hs
  obtain ⟨y, hy⟩ := (mem_Jspace alg).mp x.2
  obtain ⟨y', hy'⟩ := (mem_Jspace alg).mp x'.2
  rw [piJ_eq alg x y hy, piJ_eq alg x' y' hy']
  exact Submodule.sub_mem _ (hbpi 0 y') (hbpi 1 y)

/-- For `v ∈ V_0`: `v ∈ J`, `a_1·v ∈ J` and `a_1·(a_1·v) ∈ J`. -/
theorem mem_V0_J {v : Fin r → K} (hv : v ∈ V0 alg) :
    v ∈ Jspace alg ∧ aVec alg 1 * v ∈ Jspace alg ∧
      aVec alg 1 * (aVec alg 1 * v) ∈ Jspace alg := by
  simp only [V0, f0N, Submodule.mem_inf, Submodule.mem_comap, LinearMap.mulLeft_apply] at hv
  obtain ⟨⟨⟨⟨h0, h1⟩, -⟩, ⟨⟨-, h2⟩, -⟩⟩, -⟩ := hv
  exact ⟨h0, h1, h2⟩

end PiJ

/-- **D-03, (K3)** (Glied 6). For a scaled algorithm of length `r` for `⟨3,2,m⟩`:
`dim V_0 + 2·|Y| ≤ 4·dim K′`. -/
theorem k3 {m r : ℕ} (alg : BilinearAlgorithm K 3 2 m r) (hs : Scaled alg) :
    finrank K (V0 alg) + 2 * (Yset alg).card ≤ 4 * finrank K (Kprime alg) := by
  classical
  obtain ⟨-, -, -, -, hrkc⟩ := scaled_basics_gen alg hs
  obtain ⟨hA, -, -, -, hT6, -, -, -, -, -⟩ := brent_groups_gen alg hs
  have ha0 : aVec alg 0 = 1 := basics_aVec_zero alg hs
  -- on `Y`: `c_1 = c_2 = 0`, hence `b_i = a_i·b_0` for `i = 0, 1, 2`
  have hcY : ∀ t ∈ Yset alg, cVec alg 1 t = 0 ∧ cVec alg 2 t = 0 :=
    fun t ht => (hrkc t).1 (satzG_mem_Yset.1 ht)
  have hbY : ∀ (i : Fin 3), ∀ t ∈ Yset alg, bVec alg i t = aVec alg i t * bVec alg 0 t := by
    intro i t ht
    fin_cases i
    · show bVec alg 0 t = aVec alg 0 t * bVec alg 0 t
      rw [ha0, Pi.one_apply, one_mul]
    · have h := (hcY t ht).1
      simp only [cVec, Pi.sub_apply, Pi.mul_apply, sub_eq_zero] at h
      exact h
    · have h := (hcY t ht).2
      simp only [cVec, Pi.sub_apply, Pi.mul_apply, sub_eq_zero] at h
      exact h
  -- step (6.1): `Ψ(u, s) = (b_0·u − s)|_Y`
  obtain ⟨Ψ, hΨ⟩ : ∃ Ψ : (↥(Kprime alg) × ↥(Kprime alg)) →ₗ[K] (Fin r → K),
      ∀ p, Ψ p = onSet (Yset alg) (bVec alg 0 * (p.1 : Fin r → K) - (p.2 : Fin r → K)) :=
    ⟨(onSet (Yset alg)).comp
      ((LinearMap.mulLeft K (bVec alg 0)).comp ((Kprime alg).subtype.comp (LinearMap.fst K _ _)) -
        (Kprime alg).subtype.comp (LinearMap.snd K _ _)), fun p => rfl⟩
  have hrange : LinearMap.range Ψ = KOn (Yset alg) := by
    apply le_antisymm
    · rintro _ ⟨p, rfl⟩
      rw [hΨ, mem_KOn]
      intro t ht
      rw [onSet_apply, ite_eq_right_iff.2 (fun h => absurd h ht)]
    · intro w hw
      have hsub : (⊤ : Submodule K (Fin r → K)) ≤
          (LinearMap.range Ψ).comap (onSet (Yset alg)) := by
        rw [← hT6]
        refine sup_le ?_ ?_
        · intro s hs'
          rw [Submodule.mem_comap, LinearMap.mem_range]
          refine ⟨(0, ⟨-s, Submodule.neg_mem _ hs'⟩), ?_⟩
          rw [hΨ]
          simp
        · rw [Submodule.span_le]
          rintro _ ⟨⟨i, k⟩, rfl⟩
          rw [SetLike.mem_coe, Submodule.mem_comap, LinearMap.mem_range]
          refine ⟨(⟨aVec alg i * qVec alg k, hA i k⟩, 0), ?_⟩
          rw [hΨ]
          funext t
          simp only [onSet_apply, ZeroMemClass.coe_zero, sub_zero, Pi.mul_apply]
          split_ifs with ht
          · rw [hbY i t ht]
            ring
          · rfl
      have h := hsub (Submodule.mem_top (x := w))
      rw [Submodule.mem_comap] at h
      have hw' : onSet (Yset alg) w = w := by
        funext t
        rw [onSet_apply]
        split_ifs with ht
        · rfl
        · exact (mem_KOn.1 hw t ht).symm
      rwa [hw'] at h
  -- step (6.2): the same map on `P = K^r × K^r`, `D = (K′ × K′) ∩ ker Ψ`,
  -- `dim D + |Y| = 2·dim K′`
  obtain ⟨Ψg, hΨg⟩ : ∃ Ψ : ((Fin r → K) × (Fin r → K)) →ₗ[K] (Fin r → K),
      ∀ p, Ψ p = onSet (Yset alg) (bVec alg 0 * p.1 - p.2) :=
    ⟨(onSet (Yset alg)).comp
      ((LinearMap.mulLeft K (bVec alg 0)).comp (LinearMap.fst K _ _) - LinearMap.snd K _ _),
      fun p => rfl⟩
  have hrangeg : LinearMap.range Ψg = KOn (Yset alg) := by
    apply le_antisymm
    · rintro _ ⟨p, rfl⟩
      rw [hΨg, mem_KOn]
      intro t ht
      rw [onSet_apply, ite_eq_right_iff.2 (fun h => absurd h ht)]
    · intro w hw
      rw [← hrange] at hw
      obtain ⟨p, rfl⟩ := hw
      exact ⟨((p.1 : Fin r → K), (p.2 : Fin r → K)), by rw [hΨg, hΨ]⟩
  set E : Submodule K ((Fin r → K) × (Fin r → K)) := (Kprime alg).prod (Kprime alg) with hEdef
  have hE : finrank K E = finrank K (Kprime alg) + finrank K (Kprime alg) := by
    have hrE : LinearMap.range ((Kprime alg).subtype.prodMap (Kprime alg).subtype) = E := by
      rw [LinearMap.range_prodMap, Submodule.range_subtype]
    have hinjE : Function.Injective ((Kprime alg).subtype.prodMap (Kprime alg).subtype) :=
      Subtype.val_injective.prodMap Subtype.val_injective
    rw [← hrE, LinearMap.finrank_range_of_inj hinjE, Module.finrank_prod]
  have hsup : E ⊔ LinearMap.ker Ψg = ⊤ := by
    rw [eq_top_iff]
    intro p _
    have hp : Ψg p ∈ LinearMap.range Ψ := by
      rw [hrange, hΨg, mem_KOn]
      intro t ht
      rw [onSet_apply, ite_eq_right_iff.2 (fun h => absurd h ht)]
    obtain ⟨e, he⟩ := hp
    have heE : ((e.1 : Fin r → K), (e.2 : Fin r → K)) ∈ E := ⟨e.1.2, e.2.2⟩
    have hpe : p - ((e.1 : Fin r → K), (e.2 : Fin r → K)) ∈ LinearMap.ker Ψg := by
      rw [LinearMap.mem_ker, map_sub, hΨg ((e.1 : Fin r → K), (e.2 : Fin r → K)), ← hΨ, he,
        sub_self]
    have := Submodule.add_mem_sup heE hpe
    rwa [add_sub_cancel] at this
  have hrng := LinearMap.finrank_range_add_finrank_ker Ψg
  rw [hrangeg, satzG_finrank_kOn, Module.finrank_prod, Module.finrank_fin_fun] at hrng
  have hD := Submodule.finrank_sup_add_finrank_inf_eq E (LinearMap.ker Ψg)
  rw [hsup, finrank_top, Module.finrank_prod, Module.finrank_fin_fun, hE] at hD
  -- the maps on `V_0`: `v`, `a·v`, `a·(a·v)` as elements of `J`
  obtain ⟨g0, hg0⟩ : ∃ g : ↥(V0 alg) →ₗ[K] ↥(Jspace alg), ∀ v, (g v : Fin r → K) = v :=
    ⟨LinearMap.codRestrict _ (V0 alg).subtype (fun v => (mem_V0_J alg v.2).1), fun _ => rfl⟩
  obtain ⟨g1, hg1⟩ : ∃ g : ↥(V0 alg) →ₗ[K] ↥(Jspace alg),
      ∀ v, (g v : Fin r → K) = aVec alg 1 * v :=
    ⟨LinearMap.codRestrict _ ((LinearMap.mulLeft K (aVec alg 1)).comp (V0 alg).subtype)
      (fun v => (mem_V0_J alg v.2).2.1), fun _ => rfl⟩
  obtain ⟨g2, hg2⟩ : ∃ g : ↥(V0 alg) →ₗ[K] ↥(Jspace alg),
      ∀ v, (g v : Fin r → K) = aVec alg 1 * (aVec alg 1 * v) :=
    ⟨LinearMap.codRestrict _ ((LinearMap.mulLeft K (aVec alg 1)).comp
      ((LinearMap.mulLeft K (aVec alg 1)).comp (V0 alg).subtype))
      (fun v => (mem_V0_J alg v.2).2.2), fun _ => rfl⟩
  -- step (6.3): `u(v), s(v), u(a·v), s(a·v)`
  obtain ⟨U1, hU1⟩ : ∃ U : ↥(V0 alg) →ₗ[K] (Fin r → K), ∀ v, U v =
      piJ alg (g1 v) - aVec alg 1 * piJ alg (g0 v) + cVec alg 1 * (v : Fin r → K) :=
    ⟨(piJ alg).comp g1 - (LinearMap.mulLeft K (aVec alg 1)).comp ((piJ alg).comp g0) +
      (LinearMap.mulLeft K (cVec alg 1)).comp (V0 alg).subtype, fun _ => rfl⟩
  obtain ⟨S1, hS1⟩ : ∃ S : ↥(V0 alg) →ₗ[K] (Fin r → K), ∀ v, S v =
      bVec alg 0 * piJ alg (g1 v) - bVec alg 1 * piJ alg (g0 v) :=
    ⟨(LinearMap.mulLeft K (bVec alg 0)).comp ((piJ alg).comp g1) -
      (LinearMap.mulLeft K (bVec alg 1)).comp ((piJ alg).comp g0), fun _ => rfl⟩
  obtain ⟨U2, hU2⟩ : ∃ U : ↥(V0 alg) →ₗ[K] (Fin r → K), ∀ v, U v =
      piJ alg (g2 v) - aVec alg 1 * piJ alg (g1 v) +
        cVec alg 1 * (aVec alg 1 * (v : Fin r → K)) :=
    ⟨(piJ alg).comp g2 - (LinearMap.mulLeft K (aVec alg 1)).comp ((piJ alg).comp g1) +
      (LinearMap.mulLeft K (cVec alg 1)).comp
        ((LinearMap.mulLeft K (aVec alg 1)).comp (V0 alg).subtype), fun _ => rfl⟩
  obtain ⟨S2, hS2⟩ : ∃ S : ↥(V0 alg) →ₗ[K] (Fin r → K), ∀ v, S v =
      bVec alg 0 * piJ alg (g2 v) - bVec alg 1 * piJ alg (g1 v) :=
    ⟨(LinearMap.mulLeft K (bVec alg 0)).comp ((piJ alg).comp g2) -
      (LinearMap.mulLeft K (bVec alg 1)).comp ((piJ alg).comp g1), fun _ => rfl⟩
  have hU1K : ∀ v, U1 v ∈ Kprime alg := fun v => by
    rw [hU1, ← hg0 v]
    exact piJ_u_mem alg hs (g0 v) (g1 v) (by rw [hg1, hg0])
  have hS1K : ∀ v, S1 v ∈ Kprime alg := fun v => by
    rw [hS1]
    exact piJ_s_mem alg hs (g0 v) (g1 v)
  have hU2K : ∀ v, U2 v ∈ Kprime alg := fun v => by
    rw [hU2, ← hg1 v]
    exact piJ_u_mem alg hs (g1 v) (g2 v) (by rw [hg2, hg1])
  have hS2K : ∀ v, S2 v ∈ Kprime alg := fun v => by
    rw [hS2]
    exact piJ_s_mem alg hs (g1 v) (g2 v)
  -- step (6.4): `F(v), F(a·v) ∈ D`
  obtain ⟨F1, hF1⟩ : ∃ F : ↥(V0 alg) →ₗ[K] ((Fin r → K) × (Fin r → K)),
      ∀ v, F v = (U1 v, S1 v) := ⟨U1.prod S1, fun _ => rfl⟩
  obtain ⟨F2, hF2⟩ : ∃ F : ↥(V0 alg) →ₗ[K] ((Fin r → K) × (Fin r → K)),
      ∀ v, F v = (U2 v, S2 v) := ⟨U2.prod S2, fun _ => rfl⟩
  have honY : ∀ x : Fin r → K, onSet (Yset alg) (cVec alg 1 * x) = 0 := by
    intro x
    funext t
    rw [onSet_apply]
    split_ifs with ht
    · rw [Pi.mul_apply, (hcY t ht).1, zero_mul]
      rfl
    · rfl
  have hF1Ψ : ∀ v, F1 v ∈ E ⊓ LinearMap.ker Ψg := by
    intro v
    refine Submodule.mem_inf.2 ⟨?_, ?_⟩
    · rw [hF1]
      exact ⟨hU1K v, hS1K v⟩
    rw [LinearMap.mem_ker, hΨg, hF1]
    have e : bVec alg 0 * U1 v - S1 v =
        cVec alg 1 * (piJ alg (g0 v) + bVec alg 0 * (v : Fin r → K)) := by
      rw [hU1, hS1]
      simp only [cVec]
      ring
    rw [e, honY]
  have hF2Ψ : ∀ v, F2 v ∈ E ⊓ LinearMap.ker Ψg := by
    intro v
    refine Submodule.mem_inf.2 ⟨?_, ?_⟩
    · rw [hF2]
      exact ⟨hU2K v, hS2K v⟩
    rw [LinearMap.mem_ker, hΨg, hF2]
    have e : bVec alg 0 * U2 v - S2 v =
        cVec alg 1 * (piJ alg (g1 v) + bVec alg 0 * (aVec alg 1 * (v : Fin r → K))) := by
      rw [hU2, hS2]
      simp only [cVec]
      ring
    rw [e, honY]
  -- steps (6.5) to (6.7): `F(v) = 0` and `F(a·v) = 0` imply `v = 0`
  have hzero : ∀ v : ↥(V0 alg), F1 v = 0 → F2 v = 0 → v = 0 := by
    intro v h1 h2
    rw [hF1, Prod.mk_eq_zero] at h1
    rw [hF2, Prod.mk_eq_zero] at h2
    obtain ⟨hu1, hs1⟩ := h1
    obtain ⟨hu2, hs2⟩ := h2
    -- (6.5)
    have hc2 : cVec alg 1 * cVec alg 1 * (v : Fin r → K) = 0 := by
      have e : cVec alg 1 * cVec alg 1 * (v : Fin r → K) =
          cVec alg 1 * U1 v + aVec alg 1 * (bVec alg 0 * U1 v - S1 v) -
            (bVec alg 0 * U2 v - S2 v) := by
        rw [hU1, hS1, hU2, hS2]
        simp only [cVec]
        ring
      rw [e, hu1, hs1, hu2, hs2]
      ring
    have hcv : cVec alg 1 * (v : Fin r → K) = 0 := by
      funext t
      have h := congrFun hc2 t
      simp only [Pi.mul_apply, Pi.zero_apply] at h ⊢
      have h' : (cVec alg 1 t * (v : Fin r → K) t) * (cVec alg 1 t * (v : Fin r → K) t) = 0 := by
        linear_combination (v : Fin r → K) t * h
      exact mul_self_eq_zero.mp h'
    -- (6.6)
    have hvJ := mem_V0_J alg v.2
    have hj : ∀ i, (![aVec alg 1 * (v : Fin r → K), -(v : Fin r → K), 0] : Fin 3 → Fin r → K) i ∈
        Jspace alg := by
      intro i
      fin_cases i
      · exact hvJ.2.1
      · exact Submodule.neg_mem _ hvJ.1
      · exact Submodule.zero_mem _
    have hsum : ∑ i, bVec alg i *
        (![aVec alg 1 * (v : Fin r → K), -(v : Fin r → K), 0] : Fin 3 → Fin r → K) i =
        -(cVec alg 1 * (v : Fin r → K)) := by
      rw [Fin.sum_univ_three]
      simp only [Matrix.cons_val_zero, Matrix.cons_val_one, Matrix.cons_val_two,
        Matrix.head_cons, Matrix.tail_cons, cVec]
      ring
    have h0 := decomp_W_Theta_eq_zero alg hj (by rw [hsum, hcv, neg_zero, map_zero])
    have hv0 : -(v : Fin r → K) = 0 := by
      have := congrFun h0 1
      simpa using this
    exact Subtype.ext (neg_eq_zero.mp hv0)
  -- step (6.8): `Φ = (F, F∘a) : V_0 → D × D` is injective, so `dim V_0 ≤ 2·dim D`
  obtain ⟨Φ, hΦ⟩ : ∃ Φ : ↥(V0 alg) →ₗ[K] (↥(E ⊓ LinearMap.ker Ψg) × ↥(E ⊓ LinearMap.ker Ψg)),
      ∀ v, ((Φ v).1 : (Fin r → K) × (Fin r → K)) = F1 v ∧
        ((Φ v).2 : (Fin r → K) × (Fin r → K)) = F2 v :=
    ⟨(LinearMap.codRestrict _ F1 hF1Ψ).prod (LinearMap.codRestrict _ F2 hF2Ψ),
      fun _ => ⟨rfl, rfl⟩⟩
  have hinj : Function.Injective Φ := by
    refine (injective_iff_map_eq_zero Φ).2 ?_
    intro v hv
    have h1 : F1 v = 0 := by rw [← (hΦ v).1, hv]; rfl
    have h2 : F2 v = 0 := by rw [← (hΦ v).2, hv]; rfl
    exact hzero v h1 h2
  have hle := LinearMap.finrank_le_finrank_of_injective hinj
  rw [Module.finrank_prod] at hle
  omega

end Fam3
end YangBounds
