module

public import YangBounds.R328D
public import YangBounds.FamV0

@[expose] public section

/-!
# L-19, L-20, L-22, L-23: restrictions to fibres in `Ω`, linearity in `λ`, the key step

Task S12-10 (stage 12, round 3): skeleton, statements L-19, L-20, L-22 and L-23 of
`lean/prosa/s12_328_bauplan.md` (Section 6.3, steps (5.10), (5.11), (5.14), (5.17);
Section 11.2), for arbitrary `m`, `r`. Proofs: task S12-14 (stage 12, round 4), without
`sorry`; helper lemmas `chi_mul_apply`, `chi_eq_zero_of_empty`, `alpha_eq_of_fiber`,
`ab_eq_of_fiber`, `mem_subP1` in the section `Helpers`.

* L-19 (`chi_Z_le`, (5.10)): on a fibre `T ⊆ Ω`, `χ_T·Z ⊆ χ_T·V_0`, given `J³_0 = δ(D_N³)` and
  `D_N = V_0 + a_1·V_0 + a_2·V_0` (L-17, L-18); with `Fam.delta_props`.
* L-20 (`chi_V0_le`, (5.11)): on a fibre `T ⊆ Ω`, `χ_T·V_0 ⊆ χ_T·U`, given `D ⊆ U × U` (L-13);
  with (D2), (D3).
* L-22 (`fl_linear`, (5.14)): `F_λ(h) = λ_1·F_{e_1}(h) + λ_2·F_{e_2}(h)`. Linearity of `F_λ` in
  `h` is part of the definition (`Fl alg l` is a linear map on `D_N`).
* L-23 (`key_zero`, (5.17)): `λ ≠ 0`, `h, ℓ·h ∈ D_N`, `F_λ(h) = F_λ(ℓ·h) = 0` give `h = 0`; with
  (D3), (D4).
-/

namespace YangBounds
namespace R328

open S4BedingterAusschluss K327 Fam Fam3 Module
open S8 (f0N)

universe u

variable {K : Type u} [Field K]

section Helpers

variable {m r : ℕ} (alg : BilinearAlgorithm K 3 2 m r)

open Classical in
/-- `(χ_ξ·v)(t)` is `v(t)` on the fibre `T_ξ` and `0` outside. -/
theorem chi_mul_apply (ξ : Fin 2 → K) (v : Fin r → K) (t : Fin r) :
    (chi alg ξ * v) t = if aPoint alg t = ξ then v t else 0 := by
  rw [Pi.mul_apply]
  split_ifs with ht
  · rw [satzG_chi_of_mem ht, one_mul]
  · rw [satzG_chi_of_not_mem ht, zero_mul]

/-- An empty fibre has indicator `0`. -/
theorem chi_eq_zero_of_empty {ξ : Fin 2 → K} (he : ∀ t, aPoint alg t ≠ ξ) : chi alg ξ = 0 := by
  funext t
  exact satzG_chi_of_not_mem (he t)

/-- (5.1): under (FE), on a fibre in `Ω` the form `α_t` is constant. -/
theorem alpha_eq_of_fiber (hf : FiberProp alg) {ξ : Fin 2 → K} (hT : fiber alg ξ ⊆ Om alg)
    {t t' : Fin r} (ht : aPoint alg t = ξ) (ht' : aPoint alg t' = ξ) :
    alg.alpha t = alg.alpha t' := by
  by_cases e : t = t'
  · rw [e]
  rcases hf t t' e (ht.trans ht'.symm) with h | ⟨h1, -⟩
  · exact h
  · have h2 := satzG_mem_Om.1 (hT (satzG_mem_fiber.2 ht))
    rw [h1] at h2
    exact absurd h2 (by decide)

/-- (5.1): on a fibre in `Ω` the vectors `a_i`, `b_i` are constant. -/
theorem ab_eq_of_fiber (hf : FiberProp alg) {ξ : Fin 2 → K} (hT : fiber alg ξ ⊆ Om alg)
    {t t' : Fin r} (ht : aPoint alg t = ξ) (ht' : aPoint alg t' = ξ) (i : Fin 3) :
    aVec alg i t = aVec alg i t' ∧ bVec alg i t = bVec alg i t' := by
  have e := alpha_eq_of_fiber alg hf hT ht ht'
  exact ⟨by simp only [aVec, e], by simp only [bVec, e]⟩

/-- Elements of `X + a_1·X + a_2·X`. -/
theorem mem_subP1 {X : Submodule K (Fin r → K)} {x : Fin r → K} (hx : x ∈ subP1 alg X) :
    ∃ v0 ∈ X, ∃ v1 ∈ X, ∃ v2 ∈ X, x = v0 + aVec alg 1 * v1 + aVec alg 2 * v2 := by
  obtain ⟨y, hy, z2, hz2, rfl⟩ := Submodule.mem_sup.1 hx
  obtain ⟨v0, hv0, z1, hz1, rfl⟩ := Submodule.mem_sup.1 hy
  obtain ⟨v1, hv1, rfl⟩ := Submodule.mem_map.1 hz1
  obtain ⟨v2, hv2, rfl⟩ := Submodule.mem_map.1 hz2
  exact ⟨v0, hv0, v1, hv1, v2, hv2, rfl⟩

end Helpers

/-- **L-19** ((5.10)). Under (SC) and (FE), for every fibre `T_ξ ⊆ Ω`: if `J³_0 = δ(D_N³)` and
`D_N = V_0 + a_1·V_0 + a_2·V_0`, then `χ_ξ·Θ(J³_0) ⊆ χ_ξ·V_0`. -/
theorem chi_Z_le {m r : ℕ} (alg : BilinearAlgorithm K 3 2 m r) (hs : Scaled alg)
    (hf : FiberProp alg) (ξ : Fin 2 → K) (hT : fiber alg ξ ⊆ Om alg)
    (hJ : J30 alg = (cube (f0N alg)).map (delta alg))
    (hN : f0N alg = subP1 alg (V0 alg)) :
    ((J30 alg).map (Theta alg)).map (LinearMap.mulLeft K (chi alg ξ)) ≤
      (V0 alg).map (LinearMap.mulLeft K (chi alg ξ)) := by
  classical
  intro x hx
  obtain ⟨z, hz, rfl⟩ := Submodule.mem_map.1 hx
  obtain ⟨j, hj, rfl⟩ := Submodule.mem_map.1 hz
  rw [hJ] at hj
  obtain ⟨h, hh, rfl⟩ := Submodule.mem_map.1 hj
  rw [mem_cube] at hh
  by_cases hne : ∃ t0, aPoint alg t0 = ξ
  swap
  · push Not at hne
    rw [LinearMap.mulLeft_apply, chi_eq_zero_of_empty alg hne, zero_mul]
    exact Submodule.zero_mem _
  obtain ⟨t0, ht0⟩ := hne
  have hab := fun {t} (ht : aPoint alg t = ξ) i => ab_eq_of_fiber alg hf hT ht ht0 i
  -- first: `χ·D_N ⊆ χ·V_0`
  have hP : ∀ y ∈ f0N alg, ∃ v ∈ V0 alg, ∀ t, aPoint alg t = ξ → y t = v t := by
    intro y hy
    rw [hN] at hy
    obtain ⟨v0, hv0, v1, hv1, v2, hv2, rfl⟩ := mem_subP1 alg hy
    refine ⟨v0 + aVec alg 1 t0 • v1 + aVec alg 2 t0 • v2,
      Submodule.add_mem _ (Submodule.add_mem _ hv0 (Submodule.smul_mem _ _ hv1))
        (Submodule.smul_mem _ _ hv2), fun t ht => ?_⟩
    simp only [Pi.add_apply, Pi.mul_apply, Pi.smul_apply, smul_eq_mul, (hab ht 1).1,
      (hab ht 2).1]
  obtain ⟨v0, hv0, e0⟩ := hP _ (hh 0)
  obtain ⟨v1, hv1, e1⟩ := hP _ (hh 1)
  obtain ⟨v2, hv2, e2⟩ := hP _ (hh 2)
  -- second: `χ·Θ(δ(h)) = −χ·(c_1(T)·v_0 + c_2(T)·v_1 + ω_12(T)·v_2)`
  refine Submodule.mem_map.2 ⟨-(cVec alg 1 t0 • v0 + cVec alg 2 t0 • v1 + omega12 alg t0 • v2),
    Submodule.neg_mem _ (Submodule.add_mem _ (Submodule.add_mem _ (Submodule.smul_mem _ _ hv0)
      (Submodule.smul_mem _ _ hv1)) (Submodule.smul_mem _ _ hv2)), ?_⟩
  rw [LinearMap.mulLeft_apply, LinearMap.mulLeft_apply, (delta_props alg h).2.1]
  funext t
  rw [chi_mul_apply, chi_mul_apply]
  split_ifs with ht
  · simp only [Pi.neg_apply, Pi.add_apply, Pi.mul_apply, Pi.smul_apply, smul_eq_mul, cVec,
      omega12, Pi.sub_apply, (hab ht 0).2, (hab ht 1).1, (hab ht 1).2, (hab ht 2).1,
      (hab ht 2).2, e0 t ht, e1 t ht, e2 t ht]
  · rfl

/-- **L-20** ((5.11)). Under (SC) and (FE), if `D ⊆ U × U`, then for every fibre `T_ξ ⊆ Ω`:
`χ_ξ·V_0 ⊆ χ_ξ·U`. -/
theorem chi_V0_le {m r : ℕ} (alg : BilinearAlgorithm K 3 2 m r) (hs : Scaled alg)
    (hf : FiberProp alg) (hD : Dsp alg ≤ (Usp alg).prod (Usp alg)) (ξ : Fin 2 → K)
    (hT : fiber alg ξ ⊆ Om alg) :
    (V0 alg).map (LinearMap.mulLeft K (chi alg ξ)) ≤
      (Usp alg).map (LinearMap.mulLeft K (chi alg ξ)) := by
  classical
  intro x hx
  obtain ⟨v, hv, rfl⟩ := Submodule.mem_map.1 hx
  by_cases hne : ∃ t0, aPoint alg t0 = ξ
  swap
  · push Not at hne
    rw [LinearMap.mulLeft_apply, chi_eq_zero_of_empty alg hne, zero_mul]
    exact Submodule.zero_mem _
  obtain ⟨t0, ht0⟩ := hne
  have hab := fun {t} (ht : aPoint alg t = ξ) i => ab_eq_of_fiber alg hf hT ht ht0 i
  -- choose `λ ∈ {(1, 0), (0, 1)}` with `c_λ(T) ≠ 0`
  obtain ⟨-, -, -, -, hrkc⟩ := scaled_basics_gen alg hs
  have hc0 : ¬ (cVec alg 1 t0 = 0 ∧ cVec alg 2 t0 = 0) := by
    intro hc
    have h1 := (hrkc t0).2 hc
    have h2 := satzG_mem_Om.1 (hT (satzG_mem_fiber.2 ht0))
    rw [h1] at h2
    exact absurd h2 (by decide)
  obtain ⟨l, hl, hcl⟩ : ∃ l : Fin 2 → K, l ≠ 0 ∧ cLam alg l t0 ≠ 0 := by
    by_cases h1 : cVec alg 1 t0 = 0
    · refine ⟨![0, 1], fun h0 => by simpa using congrFun h0 1, ?_⟩
      simpa [cLam] using fun h2 => hc0 ⟨h1, h2⟩
    · exact ⟨![1, 0], fun h0 => by simpa using congrFun h0 0, by simpa [cLam] using h1⟩
  -- `v` and `ℓ·v` lie in `D_N`
  simp only [V0, Submodule.mem_inf, Submodule.mem_comap, LinearMap.mulLeft_apply] at hv
  obtain ⟨⟨hv0, hv1⟩, hv2⟩ := hv
  have hw : lVec alg l * v ∈ f0N alg := by
    have e : lVec alg l * v = l 0 • (aVec alg 1 * v) + l 1 • (aVec alg 2 * v) := by
      funext t
      simp only [lVec, Pi.mul_apply, Pi.add_apply, Pi.smul_apply, smul_eq_mul]
      ring
    rw [e]
    exact Submodule.add_mem _ (Submodule.smul_mem _ _ hv1) (Submodule.smul_mem _ _ hv2)
  set V : ↥(f0N alg) := ⟨v, hv0⟩
  set W : ↥(f0N alg) := ⟨lVec alg l * v, hw⟩
  have hU : ∀ p : ↥(f0N alg), (Fl alg l p).1 ∈ Usp alg ∧ (Fl alg l p).2 ∈ Usp alg :=
    fun p => Submodule.mem_prod.1 (hD (d2 alg hs l p).1)
  -- (D3): `c²·v = c·u + ℓ·(b_0·u − s) − (b_0·u′ − s′)`
  have e3 := d3 alg l V W rfl
  rw [Gmap_apply, Gmap_apply] at e3
  set u := (Fl alg l V).1
  set s := (Fl alg l V).2
  set u' := (Fl alg l W).1
  set s' := (Fl alg l W).2
  set c0 := cLam alg l t0
  set l0 := lVec alg l t0
  set b0 := bVec alg 0 t0
  refine Submodule.mem_map.2 ⟨(c0 * c0)⁻¹ • (c0 • u + l0 • (b0 • u - s) - (b0 • u' - s')),
    Submodule.smul_mem _ _ (Submodule.sub_mem _ (Submodule.add_mem _
      (Submodule.smul_mem _ _ (hU V).1) (Submodule.smul_mem _ _ (Submodule.sub_mem _
        (Submodule.smul_mem _ _ (hU V).1) (hU V).2)))
      (Submodule.sub_mem _ (Submodule.smul_mem _ _ (hU W).1) (hU W).2)), ?_⟩
  rw [LinearMap.mulLeft_apply, LinearMap.mulLeft_apply]
  funext t
  rw [chi_mul_apply, chi_mul_apply]
  split_ifs with ht
  · have et := congrFun e3 t
    have hct : cLam alg l t = c0 := by
      simp only [c0, cLam, cVec, Pi.add_apply, Pi.smul_apply, Pi.sub_apply, Pi.mul_apply,
        smul_eq_mul, (hab ht 0).2, (hab ht 1).1, (hab ht 1).2, (hab ht 2).1, (hab ht 2).2]
    have hlt : lVec alg l t = l0 := by
      simp only [l0, lVec, Pi.add_apply, Pi.smul_apply, smul_eq_mul, (hab ht 1).1,
        (hab ht 2).1]
    have hbt : bVec alg 0 t = b0 := (hab ht 0).2
    simp only [Pi.mul_apply, Pi.add_apply, Pi.sub_apply, hct, hlt, hbt] at et
    simp only [Pi.smul_apply, Pi.add_apply, Pi.sub_apply, smul_eq_mul]
    have hc2 : c0 * c0 ≠ 0 := mul_ne_zero hcl hcl
    field_simp
    linear_combination -et
  · rfl

/-- **L-22** ((5.14)). `F_λ` is linear in `λ`: `F_λ(h) = λ_1·F_{(1,0)}(h) + λ_2·F_{(0,1)}(h)`. -/
theorem fl_linear {m r : ℕ} (alg : BilinearAlgorithm K 3 2 m r) (l : Fin 2 → K)
    (h : ↥(f0N alg)) :
    Fl alg l h = l 0 • Fl alg (Pi.single 0 1) h + l 1 • Fl alg (Pi.single 1 1) h := by
  have hp : piNl alg l h =
      l 0 • piNl alg (Pi.single 0 1) h + l 1 • piNl alg (Pi.single 1 1) h := by
    rw [piNl_apply, piNl_apply, piNl_apply, ← map_smul, ← map_smul, ← map_add]
    congr 1
    apply Subtype.ext
    funext t
    simp [lVec]
    ring
  apply Prod.ext
  · simp only [Prod.fst_add, Prod.smul_fst, Fl_fst]
    rw [hp]
    funext t
    simp [lVec, cLam]
    ring
  · simp only [Prod.snd_add, Prod.smul_snd, Fl_snd]
    rw [hp]
    funext t
    simp [lVec, cLam]
    ring

/-- **L-23** ((5.17)). For `λ ≠ 0` and `h, w ∈ D_N` with `w = ℓ_λ·h`: if `F_λ(h) = 0` and
`F_λ(w) = 0`, then `h = 0`. -/
theorem key_zero {m r : ℕ} (alg : BilinearAlgorithm K 3 2 m r) (l : Fin 2 → K) (hl : l ≠ 0)
    (h w : ↥(f0N alg)) (hw : (w : Fin r → K) = lVec alg l * h)
    (h1 : Fl alg l h = 0) (h2 : Fl alg l w = 0) : h = 0 := by
  have e := d3 alg l h w hw
  rw [h1, h2, Prod.fst_zero, map_zero, mul_zero, mul_zero, zero_add, sub_zero] at e
  exact (d4 alg l hl h).2 e

end R328
end YangBounds
