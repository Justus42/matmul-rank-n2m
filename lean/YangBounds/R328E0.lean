module

public import YangBounds.Fam3K1
public import YangBounds.Fam3K2
public import YangBounds.Fam3K3
public import YangBounds.Fam3Kpp
public import YangBounds.Fam3Spaces

@[expose] public section

/-!
# L-05 (E0) and L-06 (the side case `dim V_0 = 0` for `⟨3,2,8⟩`, length 39)

Task S12-06 (stage 12, round 2, gate item 3, task B of Section 15.2 of the plan
`lean/prosa/s12_328_bauplan.md`). Wording: Section 9.3 of the plan.

* `e0` (L-05, (E0)): for a scaled algorithm of length `r` for `⟨3,2,m⟩` with
  `|Y| = 2·dim K′`, `3·dim f_0(N) ≤ m`.
* `nebenfall_V0` (L-06): no scaled algorithm of length 39 for `⟨3,2,8⟩` with (SN2), (FE)
  and `dim V_0 = 0`.

Proof of (E0), steps (E0.1) to (E0.4) of the plan (Section 5.1). The space `D` and the maps
`F_λ` (plan, Section 1.3) are built here only inside the proof, for `λ = e_1, e_2`, after the
pattern of `Fam3.k3`; the statements use no new definition, and this file does not import
`R328Defs.lean` or `R328D.lean`. All helper lemmas are `private`.

* (E0.1) `dim D + |Y| = 2·dim K′` (the steps `hrange` to `hD` of `Fam3.k3`), so `D = 0`.
* For `x ∈ J` with `a_i·x ∈ J` (`i = 1, 2`): `u = π(a_i x) − a_i π(x) + c_i x ∈ K′`,
  `s = b_0 π(a_i x) − b_i π(x) ∈ K′`, `b_0 u − s = c_i (π(x) + b_0 x)` vanishes on `Y`; so
  `(u, s) ∈ D`, hence `u = s = 0`.
* (E0.2) For `h ∈ f_0(N)` and `t ∉ Y`: `π(h)(t) = −b_0(t)·h(t)`.
* (E0.3) If `h_0 + a_1 h_1 + a_2 h_2 = 0` with `h_i ∈ f_0(N)`, then `c_1 h_1 + c_2 h_2 = 0`,
  which is `Θ(h_0, h_1, h_2)`; `K327.decomp_W_Theta_eq_zero` gives `h_i = 0`.
* (E0.4) `(h_0, h_1, h_2) ↦ h_0 + a_1 h_1 + a_2 h_2` is injective from `f_0(N)³` into `J`,
  and `dim J = m`.

No `sorry`, no new axioms, no `native_decide`.
-/

namespace YangBounds
namespace R328

open S4BedingterAusschluss K327 Fam Fam3 Module
open S8 (f0N)

universe u

variable {K : Type u} [Field K]

section E0

variable {m r : ℕ} (alg : BilinearAlgorithm K 3 2 m r)

/-- `G(u, s) = b_0·u − s`, restricted to `Y`. -/
private noncomputable def psiY : ((Fin r → K) × (Fin r → K)) →ₗ[K] (Fin r → K) :=
  (onSet (Yset alg)).comp
    ((LinearMap.mulLeft K (bVec alg 0)).comp (LinearMap.fst K _ _) - LinearMap.snd K _ _)

private theorem psiY_apply (p : (Fin r → K) × (Fin r → K)) :
    psiY alg p = onSet (Yset alg) (bVec alg 0 * p.1 - p.2) := rfl

/-- The space `D = (K′ × K′) ∩ ker Ψ`. -/
private noncomputable def dspE0 : Submodule K ((Fin r → K) × (Fin r → K)) :=
  (Kprime alg).prod (Kprime alg) ⊓ LinearMap.ker (psiY alg)

/-- (E0.1), first half, i.e. (D1): `dim D + |Y| = 2·dim K′` (steps `hrange` to `hD` in the
proof of `Fam3.k3`). -/
private theorem dspE0_finrank (hs : Scaled alg) :
    finrank K (dspE0 alg) + (Yset alg).card = 2 * finrank K (Kprime alg) := by
  classical
  obtain ⟨-, -, -, -, hrkc⟩ := scaled_basics_gen alg hs
  obtain ⟨hA, -, -, -, hT6, -, -, -, -, -⟩ := brent_groups_gen alg hs
  have ha0 : aVec alg 0 = 1 := basics_aVec_zero alg hs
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
  have hrangeg : LinearMap.range (psiY alg) = KOn (Yset alg) := by
    apply le_antisymm
    · rintro _ ⟨p, rfl⟩
      rw [psiY_apply, mem_KOn]
      intro t ht
      rw [onSet_apply, ite_eq_right_iff.2 (fun h => absurd h ht)]
    · intro w hw
      rw [← hrange] at hw
      obtain ⟨p, rfl⟩ := hw
      exact ⟨((p.1 : Fin r → K), (p.2 : Fin r → K)), by rw [psiY_apply, hΨ]⟩
  set E : Submodule K ((Fin r → K) × (Fin r → K)) := (Kprime alg).prod (Kprime alg) with hEdef
  have hE : finrank K E = finrank K (Kprime alg) + finrank K (Kprime alg) := by
    have hrE : LinearMap.range ((Kprime alg).subtype.prodMap (Kprime alg).subtype) = E := by
      rw [LinearMap.range_prodMap, Submodule.range_subtype]
    have hinjE : Function.Injective ((Kprime alg).subtype.prodMap (Kprime alg).subtype) :=
      Subtype.val_injective.prodMap Subtype.val_injective
    rw [← hrE, LinearMap.finrank_range_of_inj hinjE, Module.finrank_prod]
  have hsup : E ⊔ LinearMap.ker (psiY alg) = ⊤ := by
    rw [eq_top_iff]
    intro p _
    have hp : psiY alg p ∈ LinearMap.range Ψ := by
      rw [hrange, psiY_apply, mem_KOn]
      intro t ht
      rw [onSet_apply, ite_eq_right_iff.2 (fun h => absurd h ht)]
    obtain ⟨e, he⟩ := hp
    have heE : ((e.1 : Fin r → K), (e.2 : Fin r → K)) ∈ E := ⟨e.1.2, e.2.2⟩
    have hpe : p - ((e.1 : Fin r → K), (e.2 : Fin r → K)) ∈ LinearMap.ker (psiY alg) := by
      rw [LinearMap.mem_ker, map_sub, psiY_apply alg ((e.1 : Fin r → K), (e.2 : Fin r → K)), ← hΨ,
        he, sub_self]
    have := Submodule.add_mem_sup heE hpe
    rwa [add_sub_cancel] at this
  have hrng := LinearMap.finrank_range_add_finrank_ker (psiY alg)
  rw [hrangeg, satzG_finrank_kOn, Module.finrank_prod, Module.finrank_fin_fun] at hrng
  have hD := Submodule.finrank_sup_add_finrank_inf_eq E (LinearMap.ker (psiY alg))
  rw [hsup, finrank_top, Module.finrank_prod, Module.finrank_fin_fun, hE] at hD
  have hdef : dspE0 alg = E ⊓ LinearMap.ker (psiY alg) := rfl
  rw [hdef]
  omega

/-- (E0.1), second half: if `|Y| = 2·dim K′`, every `(u, s) ∈ K′ × K′` with
`(b_0·u − s)|_Y = 0` is zero. -/
private theorem dspE0_eq_zero (hs : Scaled alg)
    (hY : (Yset alg).card = 2 * finrank K (Kprime alg)) {u s : Fin r → K}
    (hu : u ∈ Kprime alg) (hs' : s ∈ Kprime alg)
    (hG : onSet (Yset alg) (bVec alg 0 * u - s) = 0) : u = 0 ∧ s = 0 := by
  have h0 : finrank K (dspE0 alg) = 0 := by
    have := dspE0_finrank alg hs
    omega
  have hbot : dspE0 alg = ⊥ := Submodule.finrank_eq_zero.mp h0
  have hmem : (u, s) ∈ dspE0 alg :=
    Submodule.mem_inf.2 ⟨⟨hu, hs'⟩, by rw [LinearMap.mem_ker, psiY_apply]; exact hG⟩
  rw [hbot, Submodule.mem_bot, Prod.mk_eq_zero] at hmem
  exact hmem

/-- `Fam3.piJ_u_mem` for `i = 1, 2`: for `x, x' ∈ J` with `x' = a_i·x`,
`π(x') − a_i·π(x) + c_i·x ∈ K′`. -/
private theorem piJ_u_mem_i (hs : Scaled alg) (i : Fin 3) (hi : i ≠ 0)
    (x x' : ↥(Jspace alg)) (hx : (x' : Fin r → K) = aVec alg i * x) :
    piJ alg x' - aVec alg i * piJ alg x + cVec alg i * (x : Fin r → K) ∈ Kprime alg := by
  obtain ⟨-, -, -, -, -, -, hkap, -, -, hC'⟩ := brent_groups_gen alg hs
  obtain ⟨y, hy⟩ := (mem_Jspace alg).mp x.2
  obtain ⟨y', hy'⟩ := (mem_Jspace alg).mp x'.2
  have hy0 : jv alg y = x := hy
  have hy0' : jv alg y' = x' := hy'
  rw [piJ_eq alg x y hy0, piJ_eq alg x' y' hy0']
  have hrel : jv alg y' = aVec alg i * jv alg y := by rw [hy0', hy0, hx]
  have e : piv alg y' - aVec alg i * piv alg y + cVec alg i * (x : Fin r → K) =
      kappa alg y' + (cVec alg i * jv alg y - aVec alg i * kappa alg y) := by
    rw [← hy0]
    simp only [kappa]
    rw [hrel]
    ring
  rw [e]
  exact Submodule.add_mem _ (hkap y') (hC' i hi y)

/-- `Fam3.piJ_s_mem` for every `i`: `b_0·π(x') − b_i·π(x) ∈ K′`. -/
private theorem piJ_s_mem_i (hs : Scaled alg) (i : Fin 3) (x x' : ↥(Jspace alg)) :
    bVec alg 0 * piJ alg x' - bVec alg i * piJ alg x ∈ Kprime alg := by
  obtain ⟨-, -, -, -, -, -, -, hbpi, -, -⟩ := brent_groups_gen alg hs
  obtain ⟨y, hy⟩ := (mem_Jspace alg).mp x.2
  obtain ⟨y', hy'⟩ := (mem_Jspace alg).mp x'.2
  rw [piJ_eq alg x y hy, piJ_eq alg x' y' hy']
  exact Submodule.sub_mem _ (hbpi 0 y') (hbpi i y)

/-- Under `|Y| = 2·dim K′`, for `i = 1, 2` and `x, x' ∈ J` with `x' = a_i·x`: the first
component of `F_{e_i}(x)` vanishes, `π(x') − a_i·π(x) + c_i·x = 0`, and
`c_i·(π(x) + b_0·x) = 0` (from (D2) and `D = 0`). -/
private theorem e0_F_zero (hs : Scaled alg)
    (hY : (Yset alg).card = 2 * finrank K (Kprime alg)) (i : Fin 3) (hi : i = 1 ∨ i = 2)
    (x x' : ↥(Jspace alg)) (hx : (x' : Fin r → K) = aVec alg i * x) :
    piJ alg x' - aVec alg i * piJ alg x + cVec alg i * (x : Fin r → K) = 0 ∧
      cVec alg i * (piJ alg x + bVec alg 0 * (x : Fin r → K)) = 0 := by
  obtain ⟨-, -, -, -, hrkc⟩ := scaled_basics_gen alg hs
  have hi0 : i ≠ 0 := by rcases hi with rfl | rfl <;> decide
  have hcY : ∀ t ∈ Yset alg, cVec alg i t = 0 := by
    intro t ht
    have h := (hrkc t).1 (satzG_mem_Yset.1 ht)
    rcases hi with rfl | rfl
    · exact h.1
    · exact h.2
  have hGu : bVec alg 0 * (piJ alg x' - aVec alg i * piJ alg x + cVec alg i * (x : Fin r → K)) -
      (bVec alg 0 * piJ alg x' - bVec alg i * piJ alg x) =
        cVec alg i * (piJ alg x + bVec alg 0 * (x : Fin r → K)) := by
    simp only [cVec]
    ring
  have hG : onSet (Yset alg) (bVec alg 0 * (piJ alg x' - aVec alg i * piJ alg x +
      cVec alg i * (x : Fin r → K)) - (bVec alg 0 * piJ alg x' - bVec alg i * piJ alg x)) = 0 := by
    rw [hGu]
    funext t
    rw [onSet_apply]
    split_ifs with ht
    · rw [Pi.mul_apply, hcY t ht, zero_mul]
      rfl
    · rfl
  obtain ⟨hu0, hs0⟩ := dspE0_eq_zero alg hs hY (piJ_u_mem_i alg hs i hi0 x x' hx)
    (piJ_s_mem_i alg hs i x x') hG
  refine ⟨hu0, ?_⟩
  rw [← hGu, hu0, hs0, mul_zero, sub_zero]

/-- Membership in `f_0(N)`: `h ∈ J`, `a_1·h ∈ J`, `a_2·h ∈ J`. -/
private theorem mem_f0N_iff {h : Fin r → K} :
    h ∈ f0N alg ↔ h ∈ Jspace alg ∧ aVec alg 1 * h ∈ Jspace alg ∧ aVec alg 2 * h ∈ Jspace alg := by
  simp only [f0N, Submodule.mem_inf, Submodule.mem_comap, LinearMap.mulLeft_apply, and_assoc]

/-- (E0.3): under `|Y| = 2·dim K′`, if `h_0 + a_1·h_1 + a_2·h_2 = 0` with all `h_i ∈ f_0(N)`,
then all `h_i = 0`. -/
private theorem e0_triple (hs : Scaled alg)
    (hY : (Yset alg).card = 2 * finrank K (Kprime alg)) {h0 h1 h2 : Fin r → K}
    (hh0 : h0 ∈ f0N alg) (hh1 : h1 ∈ f0N alg) (hh2 : h2 ∈ f0N alg)
    (hsum : h0 + aVec alg 1 * h1 + aVec alg 2 * h2 = 0) : h0 = 0 ∧ h1 = 0 ∧ h2 = 0 := by
  obtain ⟨-, -, -, -, hrkc⟩ := scaled_basics_gen alg hs
  obtain ⟨j0, j0a1, j0a2⟩ := (mem_f0N_iff alg).1 hh0
  obtain ⟨j1, j1a1, j1a2⟩ := (mem_f0N_iff alg).1 hh1
  obtain ⟨j2, j2a1, j2a2⟩ := (mem_f0N_iff alg).1 hh2
  -- (E0.2): for `h ∈ f_0(N)` and `t ∉ Y`, `π(h)(t) + b_0(t)·h(t) = 0`
  have hpi : ∀ (h : Fin r → K) (hJ : h ∈ Jspace alg) (h1J : aVec alg 1 * h ∈ Jspace alg)
      (h2J : aVec alg 2 * h ∈ Jspace alg), ∀ t, t ∉ Yset alg →
        piJ alg ⟨h, hJ⟩ t + bVec alg 0 t * h t = 0 := by
    intro h hJ h1J h2J t ht
    have e1 := congrFun (e0_F_zero alg hs hY 1 (Or.inl rfl) ⟨h, hJ⟩ ⟨_, h1J⟩ rfl).2 t
    have e2 := congrFun (e0_F_zero alg hs hY 2 (Or.inr rfl) ⟨h, hJ⟩ ⟨_, h2J⟩ rfl).2 t
    simp only [Pi.mul_apply, Pi.add_apply, Pi.zero_apply] at e1 e2
    have hc : ¬ (cVec alg 1 t = 0 ∧ cVec alg 2 t = 0) := fun hc =>
      ht (satzG_mem_Yset.2 ((hrkc t).2 hc))
    by_cases hc1 : cVec alg 1 t = 0
    · have hc2 : cVec alg 2 t ≠ 0 := fun hc2 => hc ⟨hc1, hc2⟩
      exact (mul_eq_zero.1 e2).resolve_left hc2
    · exact (mul_eq_zero.1 e1).resolve_left hc1
  -- first components of `F_{e_1}(h_1)` and `F_{e_2}(h_2)` vanish
  have hu1 := (e0_F_zero alg hs hY 1 (Or.inl rfl) ⟨h1, j1⟩ ⟨_, j1a1⟩ rfl).1
  have hu2 := (e0_F_zero alg hs hY 2 (Or.inr rfl) ⟨h2, j2⟩ ⟨_, j2a2⟩ rfl).1
  -- `π(a_1 h_1) + π(a_2 h_2) = −π(h_0)`
  have hlin : piJ alg ⟨_, j1a1⟩ + piJ alg ⟨_, j2a2⟩ = -piJ alg ⟨h0, j0⟩ := by
    rw [← map_add, ← map_neg]
    congr 1
    apply Subtype.ext
    simp only [Submodule.coe_add, Submodule.coe_neg]
    linear_combination hsum
  -- (E0.3): `c_1·h_1 + c_2·h_2 = 0`
  have hc : cVec alg 1 * h1 + cVec alg 2 * h2 = 0 := by
    funext t
    have eu1 := congrFun hu1 t
    have eu2 := congrFun hu2 t
    have el := congrFun hlin t
    have es := congrFun hsum t
    simp only [Pi.mul_apply, Pi.add_apply, Pi.sub_apply, Pi.neg_apply, Pi.zero_apply]
      at eu1 eu2 el es ⊢
    by_cases ht : t ∈ Yset alg
    · obtain ⟨hc1, hc2⟩ := (hrkc t).1 (satzG_mem_Yset.1 ht)
      rw [hc1, hc2]
      ring
    · have p0 := hpi h0 j0 j0a1 j0a2 t ht
      have p1 := hpi h1 j1 j1a1 j1a2 t ht
      have p2 := hpi h2 j2 j2a1 j2a2 t ht
      linear_combination eu1 + eu2 - el + p0 + aVec alg 1 t * p1 + aVec alg 2 t * p2 -
        bVec alg 0 t * es
  -- `Θ(h_0, h_1, h_2) = c_1·h_1 + c_2·h_2 = 0`, and (T7)
  have hj : ∀ i, (![h0, h1, h2] : Fin 3 → Fin r → K) i ∈ Jspace alg := by
    intro i
    fin_cases i
    · exact j0
    · exact j1
    · exact j2
  have hΘ : ∑ i, bVec alg i * (![h0, h1, h2] : Fin 3 → Fin r → K) i = 0 := by
    rw [Fin.sum_univ_three]
    simp only [Matrix.cons_val_zero, Matrix.cons_val_one, Matrix.cons_val_two,
      Matrix.head_cons, Matrix.tail_cons]
    have e : h0 = -(aVec alg 1 * h1) - aVec alg 2 * h2 := by linear_combination hsum
    rw [e]
    simp only [cVec] at hc
    linear_combination hc
  have hz := decomp_W_Theta_eq_zero alg hj (by rw [hΘ, map_zero])
  exact ⟨by simpa using congrFun hz 0, by simpa using congrFun hz 1,
    by simpa using congrFun hz 2⟩

end E0

/-- **L-05, (E0)** (Glied 3). For a scaled algorithm of length `r` for `⟨3,2,m⟩` with
`|Y| = 2·dim K′`: `3·dim f_0(N) ≤ m`. -/
theorem e0 {m r : ℕ} (alg : BilinearAlgorithm K 3 2 m r) (hs : Scaled alg)
    (hY : (Yset alg).card = 2 * finrank K (Kprime alg)) :
    3 * finrank K (f0N alg) ≤ m := by
  -- (E0.4): `σ(h_0, h_1, h_2) = h_0 + a_1·h_1 + a_2·h_2`, from `f_0(N)³` into `J`
  obtain ⟨σ, hσ⟩ : ∃ σ : (↥(f0N alg) × ↥(f0N alg) × ↥(f0N alg)) →ₗ[K] (Fin r → K),
      ∀ p, σ p = (p.1 : Fin r → K) + aVec alg 1 * (p.2.1 : Fin r → K) +
        aVec alg 2 * (p.2.2 : Fin r → K) :=
    ⟨(f0N alg).subtype.comp (LinearMap.fst K _ _) +
      (LinearMap.mulLeft K (aVec alg 1)).comp
        ((f0N alg).subtype.comp ((LinearMap.fst K _ _).comp (LinearMap.snd K _ _))) +
      (LinearMap.mulLeft K (aVec alg 2)).comp
        ((f0N alg).subtype.comp ((LinearMap.snd K _ _).comp (LinearMap.snd K _ _))),
      fun _ => rfl⟩
  have hσJ : ∀ p, σ p ∈ Jspace alg := by
    intro p
    rw [hσ]
    obtain ⟨a0, -, -⟩ := (mem_f0N_iff alg).1 p.1.2
    obtain ⟨-, a1, -⟩ := (mem_f0N_iff alg).1 p.2.1.2
    obtain ⟨-, -, a2⟩ := (mem_f0N_iff alg).1 p.2.2.2
    exact Submodule.add_mem _ (Submodule.add_mem _ a0 a1) a2
  have hinj : Function.Injective (LinearMap.codRestrict (Jspace alg) σ hσJ) := by
    refine (injective_iff_map_eq_zero _).2 ?_
    intro p hp
    have hp' : σ p = 0 := by
      have := congrArg Subtype.val hp
      simpa using this
    rw [hσ] at hp'
    obtain ⟨e0', e1', e2'⟩ := e0_triple alg hs hY p.1.2 p.2.1.2 p.2.2.2 hp'
    ext <;> simp [e0', e1', e2']
  have hle := LinearMap.finrank_le_finrank_of_injective hinj
  rw [Module.finrank_prod, Module.finrank_prod, S8.finrank_Jspace] at hle
  omega

/-- **L-06**, the side case `dim V_0 = 0` (Glied 3). No scaled algorithm of length 39 for
`⟨3,2,8⟩` with (SN2), (FE) and `dim V_0 = 0`. -/
theorem nebenfall_V0 (alg : BilinearAlgorithm K 3 2 8 39) (hs : Scaled alg)
    (h2 : YangN3Teil3.SN2 alg) (hf : FiberProp alg) (hV : finrank K (V0 alg) = 0) : False := by
  -- (1c): `dim K′ = 15`, case 1 or case 2 (`Fam3.spaces_fam3`, `Fam3.kpp_fam3` with `k = 1`)
  obtain ⟨hKp, hcases⟩ := spaces_fam3 1 le_rfl alg hs h2
  have hKp' : finrank K (Kprime alg) = 15 := hKp
  have hkpp : finrank K (Kpp alg) = finrank K (Kprime alg) + finrank K (J30 alg) :=
    kpp_fam3 1 le_rfl alg hs h2
  -- (1e): `K″` is an `𝒜`-module, (K2) and (K3)
  have hmod := (k1 alg hs).2.2.2 hkpp
  have hk2 : 2 * 39 ≤ 2 * finrank K (Kpp alg) + (Yset alg).card := k2 alg hs hf hmod
  have hk3 : finrank K (V0 alg) + 2 * (Yset alg).card ≤ 4 * finrank K (Kprime alg) := k3 alg hs
  rcases hcases with ⟨-, hV1, -⟩ | ⟨hN, -, hJ⟩
  · -- case 1: `dim V_0 = 2`
    have hV1' : finrank K (V0 alg) + 1 = 3 := hV1
    omega
  · -- case 2: `dim f_0(N) = 3`, `|Y| = 30 = 2·dim K′`, and (E0) gives `9 ≤ 8`
    have hN' : finrank K (f0N alg) = 3 := hN
    have hJ' : finrank K (J30 alg) = 9 := hJ
    have hY : (Yset alg).card = 2 * finrank K (Kprime alg) := by omega
    have := e0 alg hs hY
    omega

end R328
end YangBounds
