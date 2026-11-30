module

public import YangBounds.R328Defs

@[expose] public section

/-!
# L-01 to L-04: the building blocks (D1) to (D4) for arbitrary `m`, `r`

Task S12-05 (stage 12, round 2, gate item 3, task A). Plan: `lean/prosa/s12_328_bauplan.md`,
Section 4 (Glied 2, proofs (D1.1) to (D4.2)) and Section 9.3 (wording). For an algorithm of
length `r` for `⟨3,2,m⟩`, `λ ∈ K²`, `ℓ = ℓ_λ`, `c = c_λ`:

* (D1) under (SC): `dim D + |Y| = 2·dim K′`;
* (D2) under (SC): for `h ∈ D_N`, `F_λ(h) ∈ D` and `G(F_λ(h)) = c·(π(h) + b_0·h)`;
* (D3) for `h, w ∈ D_N` with `w = ℓ·h`: `c²·h = c·u + ℓ·G(F_λ(h)) − G(F_λ(w))`,
  `u = F_λ(h).1`;
* (D4) for `λ ≠ 0`: multiplication by `c` and by `c²` is injective on `D_N`.

The proofs follow `Fam3.k3` (`Fam3K3.lean`) with `ℓ_λ`, `c_λ` in place of `a_1`, `c_1`.
(D3) and (D4) do not use (SC). No `sorry`, no new axioms, no `native_decide`.
-/

namespace YangBounds
namespace R328

open S4BedingterAusschluss K327 Fam Fam3 Module
open S8 (f0N)

universe u

variable {K : Type u} [Field K]

section Helpers

variable {m r : ℕ} (alg : BilinearAlgorithm K 3 2 m r)

theorem piN_apply (h : ↥(f0N alg)) :
    piN alg h = piJ alg ⟨(h : Fin r → K), famV0_f0N_le_J alg h.2⟩ := rfl

theorem piNl_apply (l : Fin 2 → K) (h : ↥(f0N alg)) :
    piNl alg l h = piJ alg ⟨lVec alg l * (h : Fin r → K), lVec_mul_mem_J alg l h.2⟩ := rfl

theorem Fl_fst (l : Fin 2 → K) (h : ↥(f0N alg)) :
    (Fl alg l h).1 =
      piNl alg l h - lVec alg l * piN alg h + cLam alg l * (h : Fin r → K) := rfl

theorem Fl_snd (l : Fin 2 → K) (h : ↥(f0N alg)) :
    (Fl alg l h).2 =
      bVec alg 0 * piNl alg l h - (lVec alg l * bVec alg 0 + cLam alg l) * piN alg h := rfl

theorem Gmap_apply (p : (Fin r → K) × (Fin r → K)) :
    Gmap alg p = bVec alg 0 * p.1 - p.2 := rfl

/-- `ℓ_λ·b_0 + c_λ = λ_1·b_1 + λ_2·b_2`. -/
theorem lVec_mul_b0_add_cLam (l : Fin 2 → K) :
    lVec alg l * bVec alg 0 + cLam alg l = l 0 • bVec alg 1 + l 1 • bVec alg 2 := by
  funext t
  simp only [lVec, cLam, cVec, Pi.mul_apply, Pi.add_apply, Pi.smul_apply, Pi.sub_apply,
    smul_eq_mul]
  ring

/-- The pure algebra behind (D2): `G(F_λ(h)) = c·(π(h) + b_0·h)`, without (SC). -/
theorem Gmap_Fl (l : Fin 2 → K) (h : ↥(f0N alg)) :
    Gmap alg (Fl alg l h) = cLam alg l * (piN alg h + bVec alg 0 * (h : Fin r → K)) := by
  rw [Gmap_apply, Fl_fst, Fl_snd]
  ring

/-- For `h ∈ D_N`: `a_1·h ∈ J` and `a_2·h ∈ J`. -/
theorem f0N_mul_mem_J {h : Fin r → K} (hh : h ∈ f0N alg) :
    h ∈ Jspace alg ∧ aVec alg 1 * h ∈ Jspace alg ∧ aVec alg 2 * h ∈ Jspace alg := by
  simp only [f0N, Submodule.mem_inf, Submodule.mem_comap, LinearMap.mulLeft_apply] at hh
  obtain ⟨⟨h0, h1⟩, h2⟩ := hh
  exact ⟨h0, h1, h2⟩

end Helpers

/-- **L-01, (D1).** For a scaled algorithm of length `r` for `⟨3,2,m⟩`:
`dim D + |Y| = 2·dim K′`. -/
theorem d1 {m r : ℕ} (alg : BilinearAlgorithm K 3 2 m r) (hs : Scaled alg) :
    finrank K (Dsp alg) + (Yset alg).card = 2 * finrank K (Kprime alg) := by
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
  -- step (D1.1): `Ψ(u, s) = G(u, s)|_Y` maps `K′ × K′` onto `K^Y`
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
  -- the same map on `K^r × K^r`
  set Ψg : ((Fin r → K) × (Fin r → K)) →ₗ[K] (Fin r → K) :=
    (onSet (Yset alg)).comp (Gmap alg) with hΨgdef
  have hΨg : ∀ p, Ψg p = onSet (Yset alg) (bVec alg 0 * p.1 - p.2) := fun p => rfl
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
  -- rank–nullity: `dim D = 2·dim K′ − |Y|`
  have hrng := LinearMap.finrank_range_add_finrank_ker Ψg
  rw [hrangeg, satzG_finrank_kOn, Module.finrank_prod, Module.finrank_fin_fun] at hrng
  have hD := Submodule.finrank_sup_add_finrank_inf_eq E (LinearMap.ker Ψg)
  rw [hsup, finrank_top, Module.finrank_prod, Module.finrank_fin_fun, hE] at hD
  have hDsp : Dsp alg = E ⊓ LinearMap.ker Ψg := rfl
  rw [hDsp]
  omega

/-- **L-02, (D2).** For a scaled algorithm, `h ∈ D_N` and `λ ∈ K²`: `F_λ(h) ∈ D` and
`G(F_λ(h)) = c_λ·(π(h) + b_0·h)`. -/
theorem d2 {m r : ℕ} (alg : BilinearAlgorithm K 3 2 m r) (hs : Scaled alg)
    (l : Fin 2 → K) (h : ↥(f0N alg)) :
    Fl alg l h ∈ Dsp alg ∧
      Gmap alg (Fl alg l h) = cLam alg l * (piN alg h + bVec alg 0 * (h : Fin r → K)) := by
  classical
  obtain ⟨-, -, -, -, hrkc⟩ := scaled_basics_gen alg hs
  obtain ⟨-, -, -, -, -, -, hkap, hbpi, -, hC'⟩ := brent_groups_gen alg hs
  have hcY : ∀ t ∈ Yset alg, cVec alg 1 t = 0 ∧ cVec alg 2 t = 0 :=
    fun t ht => (hrkc t).1 (satzG_mem_Yset.1 ht)
  refine ⟨?_, Gmap_Fl alg l h⟩
  -- coordinates of `h` and of `ℓ·h` in `J`
  obtain ⟨hJ, h1J, h2J⟩ := f0N_mul_mem_J alg h.2
  obtain ⟨y, hy⟩ := (mem_Jspace alg).mp hJ
  obtain ⟨y', hy'⟩ := (mem_Jspace alg).mp (lVec_mul_mem_J alg l h.2)
  have hpi : piN alg h = piv alg y := by
    rw [piN_apply]
    exact piJ_eq alg _ y hy
  have hpil : piNl alg l h = piv alg y' := by
    rw [piNl_apply]
    exact piJ_eq alg _ y' hy'
  refine Submodule.mem_inf.2 ⟨⟨?_, ?_⟩, ?_⟩
  · -- (D2.2): `u = κ(ℓh) + λ_1(c_1h − a_1κ(h)) + λ_2(c_2h − a_2κ(h)) ∈ K′`
    show (Fl alg l h).1 ∈ Kprime alg
    have e : (Fl alg l h).1 = kappa alg y' +
        (l 0 • (cVec alg 1 * jv alg y - aVec alg 1 * kappa alg y) +
          l 1 • (cVec alg 2 * jv alg y - aVec alg 2 * kappa alg y)) := by
      rw [Fl_fst, hpi, hpil]
      simp only [kappa]
      rw [show jv alg y' = lVec alg l * (h : Fin r → K) from hy',
        show jv alg y = (h : Fin r → K) from hy]
      funext t
      simp only [lVec, cLam, Pi.mul_apply, Pi.add_apply, Pi.sub_apply, Pi.smul_apply,
        smul_eq_mul]
      ring
    rw [e]
    exact Submodule.add_mem _ (hkap y')
      (Submodule.add_mem _ (Submodule.smul_mem _ _ (hC' 1 (by decide) y))
        (Submodule.smul_mem _ _ (hC' 2 (by decide) y)))
  · -- (D2.3): `s = b_0·π(ℓh) − λ_1·b_1·π(h) − λ_2·b_2·π(h) ∈ K′`
    show (Fl alg l h).2 ∈ Kprime alg
    have e : (Fl alg l h).2 = bVec alg 0 * piv alg y' -
        (l 0 • (bVec alg 1 * piv alg y) + l 1 • (bVec alg 2 * piv alg y)) := by
      rw [Fl_snd, hpi, hpil, lVec_mul_b0_add_cLam]
      funext t
      simp only [Pi.mul_apply, Pi.add_apply, Pi.sub_apply, Pi.smul_apply, smul_eq_mul]
      ring
    rw [e]
    exact Submodule.sub_mem _ (hbpi 0 y')
      (Submodule.add_mem _ (Submodule.smul_mem _ _ (hbpi 1 y))
        (Submodule.smul_mem _ _ (hbpi 2 y)))
  · -- (D2.4): `G(F_λ(h)) = c·(π(h) + b_0·h)` vanishes on `Y`
    rw [LinearMap.mem_ker, LinearMap.comp_apply, Gmap_Fl]
    funext t
    rw [onSet_apply]
    split_ifs with ht
    · have hc : cLam alg l t = 0 := by
        simp only [cLam, Pi.add_apply, Pi.smul_apply, smul_eq_mul, (hcY t ht).1,
          (hcY t ht).2, mul_zero, add_zero]
      rw [Pi.mul_apply, hc, zero_mul]
      rfl
    · rfl

/-- **L-03, (D3).** For `h, w ∈ D_N` with `w = ℓ_λ·h`:
`c²·h = c·u + ℓ·G(F_λ(h)) − G(F_λ(w))` with `u = F_λ(h).1`. No (SC) needed. -/
theorem d3 {m r : ℕ} (alg : BilinearAlgorithm K 3 2 m r) (l : Fin 2 → K)
    (h w : ↥(f0N alg)) (hw : (w : Fin r → K) = lVec alg l * h) :
    cLam alg l * cLam alg l * (h : Fin r → K) =
      cLam alg l * (Fl alg l h).1 + lVec alg l * Gmap alg (Fl alg l h) -
        Gmap alg (Fl alg l w) := by
  -- `π(ℓh) = π(w)`
  have hpw : piNl alg l h = piN alg w := by
    rw [piNl_apply, piN_apply]
    congr 1
    exact Subtype.ext hw.symm
  rw [Gmap_Fl, Gmap_Fl, Fl_fst, hpw, hw]
  ring

/-- **L-04, (D4).** For `λ ≠ 0`, multiplication by `c_λ` and by `c_λ²` is injective on `D_N`.
No (SC) needed. -/
theorem d4 {m r : ℕ} (alg : BilinearAlgorithm K 3 2 m r) (l : Fin 2 → K) (hl : l ≠ 0)
    (h : ↥(f0N alg)) :
    (cLam alg l * (h : Fin r → K) = 0 → h = 0) ∧
      (cLam alg l * cLam alg l * (h : Fin r → K) = 0 → h = 0) := by
  -- (D4.1)
  have hone : cLam alg l * (h : Fin r → K) = 0 → h = 0 := by
    intro hc
    obtain ⟨hJ, -, -⟩ := f0N_mul_mem_J alg h.2
    have hj : ∀ i, (![lVec alg l * (h : Fin r → K), -(l 0 • (h : Fin r → K)),
        -(l 1 • (h : Fin r → K))] : Fin 3 → Fin r → K) i ∈ Jspace alg := by
      intro i
      fin_cases i
      · exact lVec_mul_mem_J alg l h.2
      · exact Submodule.neg_mem _ (Submodule.smul_mem _ _ hJ)
      · exact Submodule.neg_mem _ (Submodule.smul_mem _ _ hJ)
    have hsum : ∑ i, bVec alg i *
        (![lVec alg l * (h : Fin r → K), -(l 0 • (h : Fin r → K)),
          -(l 1 • (h : Fin r → K))] : Fin 3 → Fin r → K) i =
        -(cLam alg l * (h : Fin r → K)) := by
      rw [Fin.sum_univ_three]
      simp only [Matrix.cons_val_zero, Matrix.cons_val_one, Matrix.cons_val_two,
        Matrix.head_cons, Matrix.tail_cons]
      funext t
      simp only [lVec, cLam, cVec, Pi.mul_apply, Pi.add_apply, Pi.neg_apply, Pi.smul_apply,
        Pi.sub_apply, smul_eq_mul]
      ring
    have h0 := decomp_W_Theta_eq_zero alg hj (by rw [hsum, hc, neg_zero, map_zero])
    have e1 : l 0 • (h : Fin r → K) = 0 := by
      have := congrFun h0 1
      simpa using this
    have e2 : l 1 • (h : Fin r → K) = 0 := by
      have := congrFun h0 2
      simpa using this
    by_contra hne
    have hh : (h : Fin r → K) ≠ 0 := fun h' => hne (Subtype.ext h')
    apply hl
    funext i
    fin_cases i
    · exact (smul_eq_zero.mp e1).resolve_right hh
    · exact (smul_eq_zero.mp e2).resolve_right hh
  refine ⟨hone, fun hc2 => hone ?_⟩
  -- (D4.2): `c²·h = 0` gives `c·h = 0`
  funext t
  have h' := congrFun hc2 t
  simp only [Pi.mul_apply, Pi.zero_apply] at h' ⊢
  have h'' : (cLam alg l t * (h : Fin r → K) t) * (cLam alg l t * (h : Fin r → K) t) = 0 := by
    linear_combination (h : Fin r → K) t * h'
  exact mul_self_eq_zero.mp h''

end R328
end YangBounds
