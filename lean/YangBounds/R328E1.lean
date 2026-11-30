module

public import YangBounds.Fam3K1
public import YangBounds.Fam3K2
public import YangBounds.Fam3K3
public import YangBounds.Fam3Spaces
public import YangBounds.Fam3Kpp

@[expose] public section

/-!
# L-07 (E1) and L-08 (side case `|Y| = 29`) for `⟨3,2,8⟩`

Task S12-07 (stage 12, round 2, gate item 3, task C of Section 15.2 of
`lean/prosa/s12_328_bauplan.md`). Wording: Section 9.3 of the plan.

* `e1` (L-07, (E1)): for a scaled algorithm of length `r` for `⟨3,2,m⟩` with
  `|Y| + 1 = 2·dim K′`, `dim V_0 ≤ 1`.
* `nebenfall_Y29` (L-08): no algorithm of length 39 for `⟨3,2,8⟩` with (SC), (SN2), (FE) has
  `|Y| = 29`.

The statements use only definitions that already exist. The objects `D`, `G`, `F_λ` of the plan
(Section 1.3) and the parts of (D1) to (D4) that the proof needs are built inside this file, as
`private` auxiliary statements, after the pattern of `Fam3.k3` (Section 15.2 of the plan).

Proof of (E1) (plan, Section 5.2): by (D1), `dim D = 1`.
* Case A, `G` vanishes on `D`: with `λ = (1, 0)`, `v ↦ F_λ(v)` maps `V_0` injectively into `D`
  ((D2), (D3), (D4)), so `dim V_0 ≤ 1`.
* Case B, `G(d)(z) ≠ 0` for some `d ∈ D`: then `z ∉ Y`, and with `λ = (c_2(z), −c_1(z)) ≠ 0`,
  `c_λ(z) = 0`; every `F_λ(h)` is a multiple `μ·d` of `d`, and evaluating (D2) at `z` gives
  `μ = 0`. So `F_λ` vanishes, and again `v ↦ F_λ(v)` is injective on `V_0` by (D3), (D4).

`π` is used through a linear extension `P : K^r → K^r` of `Fam3.piJ` (any left inverse of the
inclusion `J → K^r`, composed with `piJ`); only its values on `J` matter.

No `sorry`, no new axioms, no `native_decide`.
-/

namespace YangBounds
namespace R328

open S4BedingterAusschluss K327 Fam Fam3 Module
open S8 (f0N)

universe u

variable {K : Type u} [Field K]

section Aux

variable {m r : ℕ} (alg : BilinearAlgorithm K 3 2 m r)

/-- `ℓ_λ = λ_1·a_1 + λ_2·a_2` (local to this file). -/
private def lv (l : Fin 2 → K) : Fin r → K := l 0 • aVec alg 1 + l 1 • aVec alg 2

/-- `c_λ = λ_1·c_1 + λ_2·c_2` (local to this file). -/
private def cl (l : Fin 2 → K) : Fin r → K := l 0 • cVec alg 1 + l 1 • cVec alg 2

private theorem lv_apply (l : Fin 2 → K) (t : Fin r) :
    lv alg l t = l 0 * aVec alg 1 t + l 1 * aVec alg 2 t := rfl

private theorem cl_apply (l : Fin 2 → K) (t : Fin r) :
    cl alg l t = l 0 * cVec alg 1 t + l 1 * cVec alg 2 t := rfl

private theorem f0N_le_J : f0N alg ≤ Jspace alg := fun _ hx => hx.1.1

/-- For `x ∈ D_N`: `ℓ_λ·x ∈ J`. -/
private theorem lv_mul_mem_J (l : Fin 2 → K) {x : Fin r → K} (hx : x ∈ f0N alg) :
    lv alg l * x ∈ Jspace alg := by
  have h1 : aVec alg 1 * x ∈ Jspace alg := hx.1.2
  have h2 : aVec alg 2 * x ∈ Jspace alg := hx.2
  have e : lv alg l * x = l 0 • (aVec alg 1 * x) + l 1 • (aVec alg 2 * x) := by
    funext t
    simp only [lv_apply, Pi.mul_apply, Pi.add_apply, Pi.smul_apply, smul_eq_mul]
    ring
  rw [e]
  exact Submodule.add_mem _ (Submodule.smul_mem _ _ h1) (Submodule.smul_mem _ _ h2)

/-- For `v ∈ V_0`: `v ∈ D_N` and `ℓ_λ·v ∈ D_N`. -/
private theorem V0_mem (l : Fin 2 → K) {v : Fin r → K} (hv : v ∈ V0 alg) :
    v ∈ f0N alg ∧ lv alg l * v ∈ f0N alg := by
  have h0 : v ∈ f0N alg := hv.1.1
  have h1 : aVec alg 1 * v ∈ f0N alg := hv.1.2
  have h2 : aVec alg 2 * v ∈ f0N alg := hv.2
  have e : lv alg l * v = l 0 • (aVec alg 1 * v) + l 1 • (aVec alg 2 * v) := by
    funext t
    simp only [lv_apply, Pi.mul_apply, Pi.add_apply, Pi.smul_apply, smul_eq_mul]
    ring
  refine ⟨h0, ?_⟩
  rw [e]
  exact Submodule.add_mem _ (Submodule.smul_mem _ _ h1) (Submodule.smul_mem _ _ h2)

/-- A linear map `P : K^r → K^r` that agrees with `π = Fam3.piJ` on `J`. -/
private theorem exists_piT : ∃ P : (Fin r → K) →ₗ[K] (Fin r → K),
    ∀ x (hx : x ∈ Jspace alg), P x = piJ alg ⟨x, hx⟩ := by
  obtain ⟨g, hg⟩ := LinearMap.exists_leftInverse_of_injective (Jspace alg).subtype
    (Submodule.ker_subtype _)
  refine ⟨(piJ alg).comp g, fun x hx => ?_⟩
  have e : g x = ⟨x, hx⟩ := by
    have := LinearMap.congr_fun hg ⟨x, hx⟩
    simpa using this
  rw [LinearMap.comp_apply, e]

/-- On `Y`, `c_1 = c_2 = 0`; outside `Y`, not both vanish. -/
private theorem c_on_Y (hs : Scaled alg) (t : Fin r) :
    t ∈ Yset alg ↔ cVec alg 1 t = 0 ∧ cVec alg 2 t = 0 := by
  obtain ⟨-, -, -, -, hrkc⟩ := scaled_basics_gen alg hs
  rw [satzG_mem_Yset]
  exact hrkc t

/-- (D1) in the form used here: the space
`D = {(u, s) ∈ K′ × K′ : b_0·u − s vanishes on Y}` has `dim D + |Y| = 2·dim K′`.
The proof is steps (6.1), (6.2) of `Fam3.k3`. -/
private theorem d1_aux (hs : Scaled alg) :
    ∃ D : Submodule K ((Fin r → K) × (Fin r → K)),
      (∀ p, p ∈ D ↔ p.1 ∈ Kprime alg ∧ p.2 ∈ Kprime alg ∧
        ∀ t ∈ Yset alg, bVec alg 0 t * p.1 t - p.2 t = 0) ∧
      finrank K D + (Yset alg).card = 2 * finrank K (Kprime alg) := by
  classical
  obtain ⟨hA, -, -, -, hT6, -, -, -, -, -⟩ := brent_groups_gen alg hs
  have ha0 : aVec alg 0 = 1 := basics_aVec_zero alg hs
  have hcY : ∀ t ∈ Yset alg, cVec alg 1 t = 0 ∧ cVec alg 2 t = 0 :=
    fun t ht => (c_on_Y alg hs t).1 ht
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
  refine ⟨E ⊓ LinearMap.ker Ψg, fun p => ?_, by omega⟩
  rw [Submodule.mem_inf, LinearMap.mem_ker, hΨg]
  constructor
  · rintro ⟨⟨h1, h2⟩, h3⟩
    refine ⟨h1, h2, fun t ht => ?_⟩
    have := congrFun h3 t
    simpa [onSet_apply, ht] using this
  · rintro ⟨h1, h2, h3⟩
    refine ⟨⟨h1, h2⟩, ?_⟩
    funext t
    rw [onSet_apply]
    split_ifs with ht
    · simpa using h3 t ht
    · rfl

variable {alg}

/-- (D2), first part: for `h ∈ J` with `ℓ·h ∈ J`, `u = π(ℓh) − ℓ·π(h) + c·h ∈ K′`. -/
private theorem u_mem (hs : Scaled alg) {P : (Fin r → K) →ₗ[K] (Fin r → K)}
    (hP : ∀ x (hx : x ∈ Jspace alg), P x = piJ alg ⟨x, hx⟩) (l : Fin 2 → K)
    {h : Fin r → K} (hh : h ∈ Jspace alg) (hlh : lv alg l * h ∈ Jspace alg) :
    P (lv alg l * h) - lv alg l * P h + cl alg l * h ∈ Kprime alg := by
  obtain ⟨-, -, -, -, -, -, hkap, -, -, hC'⟩ := brent_groups_gen alg hs
  obtain ⟨y, hy⟩ := (mem_Jspace alg).mp hh
  obtain ⟨y', hy'⟩ := (mem_Jspace alg).mp hlh
  have hy0 : jv alg y = h := hy
  have hy0' : jv alg y' = lv alg l * h := hy'
  rw [hP _ hlh, hP _ hh, piJ_eq alg ⟨_, hlh⟩ y' hy0', piJ_eq alg ⟨_, hh⟩ y hy0]
  have e : piv alg y' - lv alg l * piv alg y + cl alg l * h =
      kappa alg y' + l 0 • (cVec alg 1 * jv alg y - aVec alg 1 * kappa alg y) +
        l 1 • (cVec alg 2 * jv alg y - aVec alg 2 * kappa alg y) := by
    simp only [kappa]
    rw [hy0', hy0]
    funext t
    simp only [lv_apply, cl_apply, Pi.mul_apply, Pi.add_apply, Pi.sub_apply, Pi.smul_apply,
      smul_eq_mul]
    ring
  rw [e]
  exact Submodule.add_mem _ (Submodule.add_mem _ (hkap y')
    (Submodule.smul_mem _ _ (hC' 1 (by decide) y)))
    (Submodule.smul_mem _ _ (hC' 2 (by decide) y))

/-- (D2), second part: for `h ∈ J` with `ℓ·h ∈ J`, `s = b_0·π(ℓh) − (ℓ·b_0 + c)·π(h) ∈ K′`. -/
private theorem s_mem (hs : Scaled alg) {P : (Fin r → K) →ₗ[K] (Fin r → K)}
    (hP : ∀ x (hx : x ∈ Jspace alg), P x = piJ alg ⟨x, hx⟩) (l : Fin 2 → K)
    {h : Fin r → K} (hh : h ∈ Jspace alg) (hlh : lv alg l * h ∈ Jspace alg) :
    bVec alg 0 * P (lv alg l * h) - (lv alg l * bVec alg 0 + cl alg l) * P h ∈ Kprime alg := by
  obtain ⟨-, -, -, -, -, -, -, hbpi, -, -⟩ := brent_groups_gen alg hs
  obtain ⟨y, hy⟩ := (mem_Jspace alg).mp hh
  obtain ⟨y', hy'⟩ := (mem_Jspace alg).mp hlh
  rw [hP _ hlh, hP _ hh, piJ_eq alg ⟨_, hlh⟩ y' hy', piJ_eq alg ⟨_, hh⟩ y hy]
  have e : bVec alg 0 * piv alg y' - (lv alg l * bVec alg 0 + cl alg l) * piv alg y =
      bVec alg 0 * piv alg y' - l 0 • (bVec alg 1 * piv alg y) -
        l 1 • (bVec alg 2 * piv alg y) := by
    funext t
    simp only [lv_apply, cl_apply, cVec, Pi.mul_apply, Pi.add_apply, Pi.sub_apply,
      Pi.smul_apply, smul_eq_mul]
    ring
  rw [e]
  exact Submodule.sub_mem _ (Submodule.sub_mem _ (hbpi 0 y')
    (Submodule.smul_mem _ _ (hbpi 1 y))) (Submodule.smul_mem _ _ (hbpi 2 y))

/-- (D2), the identity `b_0·u − s = c·(π(h) + b_0·h)` (pure algebra). -/
private theorem G_eq (P : (Fin r → K) →ₗ[K] (Fin r → K)) (l : Fin 2 → K) (h : Fin r → K) :
    bVec alg 0 * (P (lv alg l * h) - lv alg l * P h + cl alg l * h) -
        (bVec alg 0 * P (lv alg l * h) - (lv alg l * bVec alg 0 + cl alg l) * P h) =
      cl alg l * (P h + bVec alg 0 * h) := by
  ring

/-- (D3), the identity `c²·h = c·u + ℓ·G(F(h)) − G(F(ℓh))` (pure algebra). -/
private theorem d3_eq (P : (Fin r → K) →ₗ[K] (Fin r → K)) (l : Fin 2 → K) (h : Fin r → K) :
    cl alg l * cl alg l * h =
      cl alg l * (P (lv alg l * h) - lv alg l * P h + cl alg l * h) +
        lv alg l * (bVec alg 0 * (P (lv alg l * h) - lv alg l * P h + cl alg l * h) -
          (bVec alg 0 * P (lv alg l * h) - (lv alg l * bVec alg 0 + cl alg l) * P h)) -
        (bVec alg 0 * (P (lv alg l * (lv alg l * h)) - lv alg l * P (lv alg l * h) +
            cl alg l * (lv alg l * h)) -
          (bVec alg 0 * P (lv alg l * (lv alg l * h)) -
            (lv alg l * bVec alg 0 + cl alg l) * P (lv alg l * h))) := by
  ring

/-- (D4): for `λ ≠ 0`, `h ∈ J` with `ℓ·h ∈ J` and `c²·h = 0`, `h = 0`. -/
private theorem d4_aux (l : Fin 2 → K) (hl : l ≠ 0) {h : Fin r → K} (hh : h ∈ Jspace alg)
    (hlh : lv alg l * h ∈ Jspace alg) (hc : cl alg l * cl alg l * h = 0) : h = 0 := by
  have hch : cl alg l * h = 0 := by
    funext t
    have h' := congrFun hc t
    simp only [Pi.mul_apply, Pi.zero_apply] at h' ⊢
    have h'' : (cl alg l t * h t) * (cl alg l t * h t) = 0 := by
      linear_combination h t * h'
    exact mul_self_eq_zero.mp h''
  have hj : ∀ i, (![lv alg l * h, -(l 0 • h), -(l 1 • h)] : Fin 3 → Fin r → K) i ∈
      Jspace alg := by
    intro i
    fin_cases i
    · exact hlh
    · exact Submodule.neg_mem _ (Submodule.smul_mem _ _ hh)
    · exact Submodule.neg_mem _ (Submodule.smul_mem _ _ hh)
  have hsum : ∑ i, bVec alg i * (![lv alg l * h, -(l 0 • h), -(l 1 • h)] : Fin 3 → Fin r → K) i =
      -(cl alg l * h) := by
    rw [Fin.sum_univ_three]
    funext t
    simp only [Matrix.cons_val_zero, Matrix.cons_val_one, Matrix.cons_val_two,
      Matrix.head_cons, Matrix.tail_cons, lv_apply, cl_apply, cVec, Pi.mul_apply, Pi.add_apply,
      Pi.sub_apply, Pi.neg_apply, Pi.smul_apply, smul_eq_mul]
    ring
  have h0 := decomp_W_Theta_eq_zero alg hj (by rw [hsum, hch, neg_zero, map_zero])
  have e1 : l 0 • h = 0 := by
    have := congrFun h0 1
    simpa using this
  have e2 : l 1 • h = 0 := by
    have := congrFun h0 2
    simpa using this
  by_contra hne
  apply hl
  funext i
  fin_cases i
  · exact (smul_eq_zero.mp e1).resolve_right hne
  · exact (smul_eq_zero.mp e2).resolve_right hne

end Aux

/-- **L-07, (E1)** (Glied 4). For a scaled algorithm of length `r` for `⟨3,2,m⟩` with
`|Y| + 1 = 2·dim K′`: `dim V_0 ≤ 1`. -/
theorem e1 {m r : ℕ} (alg : BilinearAlgorithm K 3 2 m r) (hs : Scaled alg)
    (hY : (Yset alg).card + 1 = 2 * finrank K (Kprime alg)) :
    finrank K (V0 alg) ≤ 1 := by
  classical
  obtain ⟨D, hDmem, hDdim⟩ := d1_aux alg hs
  have hD1 : finrank K D = 1 := by omega
  obtain ⟨P, hP⟩ := exists_piT alg
  -- `F_λ` on `K^r`, as a pair of linear maps
  let Fu : (Fin 2 → K) → (Fin r → K) → (Fin r → K) := fun l h =>
    P (lv alg l * h) - lv alg l * P h + cl alg l * h
  let Fs : (Fin 2 → K) → (Fin r → K) → (Fin r → K) := fun l h =>
    bVec alg 0 * P (lv alg l * h) - (lv alg l * bVec alg 0 + cl alg l) * P h
  -- (D2): `F_λ(h) ∈ D` for `h ∈ D_N`
  have hFD : ∀ l h, h ∈ f0N alg → (Fu l h, Fs l h) ∈ D := by
    intro l h hh
    have hJ := f0N_le_J alg hh
    have hlJ := lv_mul_mem_J alg l hh
    rw [hDmem]
    refine ⟨u_mem hs hP l hJ hlJ, s_mem hs hP l hJ hlJ, fun t ht => ?_⟩
    have e : (bVec alg 0 * Fu l h - Fs l h) t = (cl alg l * (P h + bVec alg 0 * h)) t :=
      congrFun (G_eq (alg := alg) P l h) t
    change (bVec alg 0 * Fu l h - Fs l h) t = 0
    rw [e, Pi.mul_apply, cl_apply, ((c_on_Y alg hs t).1 ht).1, ((c_on_Y alg hs t).1 ht).2]
    ring
  -- the common step: if `F_λ(v) = 0` and `G(F_λ(ℓ v)) = 0`, then `v = 0`
  have hkey : ∀ l : Fin 2 → K, l ≠ 0 → ∀ v ∈ V0 alg, Fu l v = 0 → Fs l v = 0 →
      bVec alg 0 * Fu l (lv alg l * v) - Fs l (lv alg l * v) = 0 → v = 0 := by
    intro l hl v hv hu hs' hg
    obtain ⟨hvN, hlvN⟩ := V0_mem alg l hv
    have e := d3_eq (alg := alg) P l v
    have hc : cl alg l * cl alg l * v = 0 := by
      rw [e]
      change cl alg l * Fu l v + lv alg l * (bVec alg 0 * Fu l v - Fs l v) -
        (bVec alg 0 * Fu l (lv alg l * v) - Fs l (lv alg l * v)) = 0
      rw [hu, hs', hg]
      ring
    exact d4_aux l hl (f0N_le_J alg hvN) (f0N_le_J alg hlvN) hc
  -- from an injectivity statement to the bound
  have hbound : ∀ l : Fin 2 → K, l ≠ 0 →
      (∀ v ∈ V0 alg, Fu l v = 0 → Fs l v = 0 →
        bVec alg 0 * Fu l (lv alg l * v) - Fs l (lv alg l * v) = 0) →
      finrank K (V0 alg) ≤ 1 := by
    intro l hl hG
    obtain ⟨F, hF⟩ : ∃ F : (Fin r → K) →ₗ[K] (Fin r → K) × (Fin r → K),
        ∀ h, F h = (Fu l h, Fs l h) :=
      ⟨(P.comp (LinearMap.mulLeft K (lv alg l)) - (LinearMap.mulLeft K (lv alg l)).comp P +
          LinearMap.mulLeft K (cl alg l)).prod
        ((LinearMap.mulLeft K (bVec alg 0)).comp (P.comp (LinearMap.mulLeft K (lv alg l))) -
          (LinearMap.mulLeft K (lv alg l * bVec alg 0 + cl alg l)).comp P),
        fun h => rfl⟩
    have hmemF : ∀ v : ↥(V0 alg), F (v : Fin r → K) ∈ D := fun v => by
      rw [hF]
      exact hFD l v (V0_mem alg l v.2).1
    let Φ : ↥(V0 alg) →ₗ[K] ↥D := LinearMap.codRestrict D (F.comp (V0 alg).subtype) hmemF
    have hinj : Function.Injective Φ := by
      refine (injective_iff_map_eq_zero Φ).2 ?_
      intro v hv
      have h0 : F (v : Fin r → K) = 0 := congrArg Subtype.val hv
      rw [hF, Prod.mk_eq_zero] at h0
      exact Subtype.ext (hkey l hl v v.2 h0.1 h0.2 (hG v v.2 h0.1 h0.2))
    have hle := LinearMap.finrank_le_finrank_of_injective hinj
    omega
  by_cases hA : ∀ p ∈ D, bVec alg 0 * p.1 - p.2 = 0
  · -- Case A: `G` vanishes on `D`; `λ = (1, 0)`
    refine hbound ![1, 0] (fun h => by simpa using congrFun h 0) ?_
    intro v hv _ _
    exact hA _ (hFD _ _ (V0_mem alg _ hv).2)
  · -- Case B: `G(d)(z) ≠ 0` for some `d ∈ D`
    push Not at hA
    obtain ⟨d, hdD, hdne⟩ := hA
    obtain ⟨z, hz⟩ : ∃ z, (bVec alg 0 * d.1 - d.2) z ≠ 0 := by
      by_contra hcon
      push Not at hcon
      exact hdne (funext hcon)
    have hzY : z ∉ Yset alg := by
      intro hzY
      apply hz
      rw [Pi.sub_apply, Pi.mul_apply]
      exact ((hDmem d).1 hdD).2.2 z hzY
    have hcz : ¬(cVec alg 1 z = 0 ∧ cVec alg 2 z = 0) := fun h => hzY ((c_on_Y alg hs z).2 h)
    set l : Fin 2 → K := ![cVec alg 2 z, -cVec alg 1 z] with hl_def
    have hl : l ≠ 0 := by
      intro h0
      apply hcz
      have h0' := congrFun h0 0
      have h1' := congrFun h0 1
      simp only [hl_def, Matrix.cons_val_zero, Matrix.cons_val_one,
        Pi.zero_apply, neg_eq_zero] at h0' h1'
      exact ⟨h1', h0'⟩
    have hclz : cl alg l z = 0 := by
      rw [cl_apply]
      simp only [hl_def, Matrix.cons_val_zero, Matrix.cons_val_one]
      ring
    have hd0 : (⟨d, hdD⟩ : ↥D) ≠ 0 := by
      intro h0
      apply hdne
      have : d = 0 := congrArg Subtype.val h0
      rw [this]
      simp
    -- every `F_λ(h)`, `h ∈ D_N`, vanishes
    have hF0 : ∀ h ∈ f0N alg, Fu l h = 0 ∧ Fs l h = 0 := by
      intro h hh
      obtain ⟨μ, hμ⟩ := (finrank_eq_one_iff_of_ne_zero' (⟨d, hdD⟩ : ↥D) hd0).1 hD1
        ⟨(Fu l h, Fs l h), hFD l h hh⟩
      have hμ' : μ • d = (Fu l h, Fs l h) := congrArg Subtype.val hμ
      have hGz := congrFun (G_eq (alg := alg) P l h) z
      have hval : (bVec alg 0 * Fu l h - Fs l h) z = μ * (bVec alg 0 * d.1 - d.2) z := by
        have e1 : Fu l h = μ • d.1 := (congrArg Prod.fst hμ').symm
        have e2 : Fs l h = μ • d.2 := (congrArg Prod.snd hμ').symm
        rw [e1, e2]
        simp only [Pi.sub_apply, Pi.mul_apply, Pi.smul_apply,
          smul_eq_mul]
        ring
      have hzero : μ * (bVec alg 0 * d.1 - d.2) z = 0 := by
        rw [← hval]
        change (bVec alg 0 * (P (lv alg l * h) - lv alg l * P h + cl alg l * h) -
          (bVec alg 0 * P (lv alg l * h) - (lv alg l * bVec alg 0 + cl alg l) * P h)) z = 0
        rw [hGz, Pi.mul_apply, hclz, zero_mul]
      have hμ0 : μ = 0 := (mul_eq_zero.mp hzero).resolve_right hz
      rw [hμ0, zero_smul] at hμ'
      exact ⟨(Prod.mk_eq_zero.mp hμ'.symm).1, (Prod.mk_eq_zero.mp hμ'.symm).2⟩
    refine hbound l hl ?_
    intro v hv _ _
    obtain ⟨hu, hs'⟩ := hF0 _ (V0_mem alg l hv).2
    rw [hu, hs', mul_zero, sub_zero]

/-- **L-08, side case `|Y| = 29`** (Glied 4). No algorithm of length 39 for `⟨3,2,8⟩` with
(SC), (SN2), (FE) has `|Y| = 29`. -/
theorem nebenfall_Y29 (alg : BilinearAlgorithm K 3 2 8 39) (hs : Scaled alg)
    (h2 : YangN3Teil3.SN2 alg) (hf : FiberProp alg) (hY : (Yset alg).card = 29) : False := by
  -- (1c): `dim K′ = 15` and the two residual cases (stage 11, `k = 1`)
  obtain ⟨hKp, hcases⟩ := spaces_fam3 1 le_rfl alg hs h2
  -- (1e): `K″` is an `𝒜`-module and `2r ≤ 2·dim K″ + |Y|`
  have hkpp := kpp_fam3 1 le_rfl alg hs h2
  have hmod := (k1 alg hs).2.2.2 hkpp
  have hk2 : 2 * 39 ≤ 2 * finrank K (Kpp alg) + (Yset alg).card := k2 alg hs hf hmod
  have hKp' : finrank K (Kprime alg) = 15 := hKp
  have hkpp' : finrank K (Kpp alg) = finrank K (Kprime alg) + finrank K (J30 alg) := hkpp
  rcases hcases with ⟨-, hV, hJ⟩ | ⟨-, -, hJ⟩
  · -- case 1: `dim V_0 = 2`, but (E1) gives `dim V_0 ≤ 1`
    have hV' : finrank K (V0 alg) + 1 = 3 := hV
    have he1 := e1 alg hs (by omega)
    omega
  · -- case 2: `dim K″ = 24`, and `78 ≤ 48 + 29` is false
    have hJ' : finrank K (J30 alg) = 9 := hJ
    omega

end R328
end YangBounds
