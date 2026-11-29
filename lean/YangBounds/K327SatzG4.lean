module

public import YangBounds.K327Defs
public import YangBounds.K327Decomp
public import YangBounds.K327Fibers
public import YangBounds.K327SatzGM
public import YangBounds.K327SatzG

@[expose] public section

/-!
# G-19: Satz G, part (G4) (K-35)

Task S6-04 (stage 6, round 2): skeleton, statement G-19 of `lean/prosa/s6_327_bauplan.md`
(Section 3.3), chain link K-35 (G4).

Task S6-07 (stage 6, round 3): proof, following step 5 of the proof of K-35 in
`lean/prosa/s5_327_kette.md`. It uses the statements G-07 (`condition_D'`), G-15
(`interpolation`), G-16 (`fiber_decomposition`, part (iv)), G-17 (`satzG_GM`) and G-18
(`satzG_G0_G3`); this file itself has no `sorry`.

Outline:
1. `c_1`, `c_2` are constant on every fibre (`g4_cVec_fiber`), from (G0), (G1) and (FE).
2. By interpolation there are polynomials `C_1`, `C_2` with `ev C_i = c_i`.
3. For `j ∈ J³_0`, `j_i = w·φ_i` with `φ_i ∈ P_2`, so `Θ(j) = (C_1φ_1 + C_2φ_2)·w ∈ 𝒜·w`;
   with (G3), `K^Ω = Θ(J³_0) ⊆ 𝒜·w` (`g4_KOn_le`).
4. For `t ∈ Ω` in the fibre `T_ξ`, the unit vector `e_t = χ_ξ·e_t` lies in
   `χ_ξ·(𝒜·w) = K·(χ_ξ·w)` (K-6 (iv)). Evaluating at `t` and at the other indices of the
   fibre gives `w(z) ≠ 0` and `T_{ξ(z)} = {z}`.
-/

namespace YangBounds
namespace K327

open S4BedingterAusschluss MvPolynomial Module

universe u

variable {K : Type u} [Field K]

/-- Evaluation of `ev a₁ a₂ P` at an index: the value of `P` at the point `(a₁ t, a₂ t)`. -/
theorem g4_ev_apply {r : ℕ} (a₁ a₂ : Fin r → K) (P : MvPolynomial (Fin 2) K) (t : Fin r) :
    ev a₁ a₂ P t = eval (pointOf a₁ a₂ t) P := by
  induction P using MvPolynomial.induction_on with
  | C a => simp [ev]
  | add p q hp hq => simp [hp, hq]
  | mul_X p n hp =>
    rw [map_mul, Pi.mul_apply, hp, eval_mul, eval_X]
    congr 1
    fin_cases n <;> simp [ev, pointOf]

/-- Equal forms `α_t = α_{t'}` give equal values of `c_i`. -/
theorem g4_cVec_eq_of_alpha_eq {m r : ℕ} (alg : BilinearAlgorithm K 3 2 m r) {t t' : Fin r}
    (h : alg.alpha t = alg.alpha t') (i : Fin 3) : cVec alg i t = cVec alg i t' := by
  simp only [cVec, aVec, bVec, Pi.sub_apply, Pi.mul_apply, h]

/-- Step 1: `c_1` and `c_2` are constant on every fibre. -/
theorem g4_cVec_fiber (alg : BilinearAlgorithm K 3 2 7 34) (hs : Scaled alg)
    (h2 : YangN3Teil3.SN2 alg) (hf : FiberProp alg) {w : Fin 34 → K} (hw : IsW alg w)
    (t t' : Fin 34) (htt : aPoint alg t = aPoint alg t') :
    cVec alg 1 t = cVec alg 1 t' ∧ cVec alg 2 t = cVec alg 2 t' := by
  obtain ⟨hG0Y, -, hG1Y, -⟩ := satzG_G0_G3 alg hs h2 hf hw
  by_cases hY : t ∈ Yset alg
  · have hY' : t' ∈ Yset alg := (hG0Y t t' htt).1 hY
    obtain ⟨h1, h2'⟩ := hG1Y t hY
    obtain ⟨h1', h2''⟩ := hG1Y t' hY'
    exact ⟨h1.trans h1'.symm, h2'.trans h2''.symm⟩
  · by_cases hEq : t = t'
    · subst hEq
      exact ⟨rfl, rfl⟩
    · rcases hf t t' hEq htt with ha | ⟨hr, -⟩
      · exact ⟨g4_cVec_eq_of_alpha_eq alg ha 1, g4_cVec_eq_of_alpha_eq alg ha 2⟩
      · exact absurd (Finset.mem_filter.2 ⟨Finset.mem_univ _, hr⟩) hY

/-- Step 2: a polynomial `C` with `ev C = c_i` for `i = 1, 2`. -/
theorem g4_exists_poly (alg : BilinearAlgorithm K 3 2 7 34) (hs : Scaled alg)
    (h2 : YangN3Teil3.SN2 alg) (hf : FiberProp alg) {w : Fin 34 → K} (hw : IsW alg w) :
    ∃ C₁ C₂ : MvPolynomial (Fin 2) K,
      ev (aVec alg 1) (aVec alg 2) C₁ = cVec alg 1 ∧
        ev (aVec alg 1) (aVec alg 2) C₂ = cVec alg 2 := by
  obtain ⟨C₁, hC₁⟩ := interpolation (aPoint alg) (cVec alg 1)
    (fun t t' h => (g4_cVec_fiber alg hs h2 hf hw t t' h).1)
  obtain ⟨C₂, hC₂⟩ := interpolation (aPoint alg) (cVec alg 2)
    (fun t t' h => (g4_cVec_fiber alg hs h2 hf hw t t' h).2)
  refine ⟨C₁, C₂, ?_, ?_⟩
  · funext t
    rw [g4_ev_apply, ← aPoint_eq_pointOf, hC₁]
  · funext t
    rw [g4_ev_apply, ← aPoint_eq_pointOf, hC₂]

/-- The space `𝒜·v = {f(a_1, a_2)·v}` (as a span). -/
noncomputable def g4_Amul {r : ℕ} (a₁ a₂ v : Fin r → K) : Submodule K (Fin r → K) :=
  Submodule.span K (Set.range fun P : MvPolynomial (Fin 2) K => ev a₁ a₂ P * v)

/-- Step 3: `K^Ω = Θ(J³_0) ⊆ 𝒜·w`. -/
theorem g4_KOn_le (alg : BilinearAlgorithm K 3 2 7 34) (hs : Scaled alg)
    (h2 : YangN3Teil3.SN2 alg) (hf : FiberProp alg) {w : Fin 34 → K} (hw : IsW alg w) :
    KOn (Om alg) ≤ g4_Amul (aVec alg 1) (aVec alg 2) w := by
  obtain ⟨C₁, C₂, hC₁, hC₂⟩ := g4_exists_poly alg hs h2 hf hw
  have hG3 := (satzG_G0_G3 alg hs h2 hf hw).2.2.2.2.2.2.2.2.2
  have hD := (condition_D' alg hs h2).2.1
  have hP := (satzG_GM alg hs h2 hw).2.2.2.2.1
  rw [← hG3]
  rintro _ ⟨j, hj, rfl⟩
  obtain ⟨φ₁, -, hφ₁⟩ := Submodule.mem_map.1 (hP j hj 1)
  obtain ⟨φ₂, -, hφ₂⟩ := Submodule.mem_map.1 (hP j hj 2)
  simp only [LinearMap.coe_comp, Function.comp_apply, AlgHom.toLinearMap_apply,
    LinearMap.mulLeft_apply] at hφ₁ hφ₂
  have hΘ : Theta alg j = ev (aVec alg 1) (aVec alg 2) (C₁ * φ₁ + C₂ * φ₂) * w := by
    rw [hD j hj, ← hφ₁, ← hφ₂, map_add, map_mul, map_mul, hC₁, hC₂]
    ring
  show Theta alg j ∈ g4_Amul (aVec alg 1) (aVec alg 2) w
  rw [hΘ]
  exact Submodule.subset_span ⟨_, rfl⟩

/-- Indices in the fibre of a point of `Ω` lie in `Ω`. -/
theorem g4_mem_Om_of_fiber {m r : ℕ} (alg : BilinearAlgorithm K 3 2 m r) (hf : FiberProp alg)
    {z t : Fin r} (hz : z ∈ Om alg) (ht : aPoint alg t = aPoint alg z) : t ∈ Om alg := by
  by_cases hEq : t = z
  · rw [hEq]; exact hz
  · have hz2 : (coeffMat (alg.alpha z)).rank = 2 := (Finset.mem_filter.1 hz).2
    rcases hf t z hEq ht with ha | ⟨-, hr⟩
    · exact Finset.mem_filter.2 ⟨Finset.mem_univ _, by rw [ha]; exact hz2⟩
    · rw [hz2] at hr
      exact absurd hr (by decide)

/-- Step 4, first half: for `t ∈ Ω`, the unit vector `e_t` is a multiple of `χ_{ξ(t)}·w`. -/
theorem g4_single_mem (alg : BilinearAlgorithm K 3 2 7 34) (hs : Scaled alg)
    (h2 : YangN3Teil3.SN2 alg) (hf : FiberProp alg) {w : Fin 34 → K} (hw : IsW alg w)
    {t : Fin 34} (ht : t ∈ Om alg) :
    ∃ c : K, c • (chi alg (aPoint alg t) * w) = Pi.single t 1 := by
  have hsingle : (Pi.single t (1 : K) : Fin 34 → K) ∈ KOn (Om alg) := by
    intro s hs'
    have hst : s ≠ t := fun h => hs' (h ▸ ht)
    simp [Pi.single_apply, hst]
  have hA := g4_KOn_le alg hs h2 hf hw hsingle
  have hiv := (fiber_decomposition (aVec alg 1) (aVec alg 2) (⊤ : Submodule K (Fin 34 → K))
    (fun _ _ => ⟨Submodule.mem_top, Submodule.mem_top⟩)).2.2.2.2.2.2 (aPoint alg t) w
  have hmem : chi alg (aPoint alg t) * Pi.single t 1 ∈
      K ∙ (fiberInd (aVec alg 1) (aVec alg 2) (aPoint alg t) * w) := by
    rw [← hiv]
    exact Submodule.mem_map_of_mem hA
  have hchi : chi alg (aPoint alg t) * Pi.single t 1 = (Pi.single t 1 : Fin 34 → K) := by
    funext s
    by_cases hst : s = t
    · subst hst
      simp [chi, fiberInd, ← aPoint_eq_pointOf]
    · simp [Pi.single_apply, hst]
  rw [hchi] at hmem
  exact Submodule.mem_span_singleton.1 hmem

/-- Step 4, second half: `w(t) ≠ 0` for `t ∈ Ω`. -/
theorem g4_w_ne_zero (alg : BilinearAlgorithm K 3 2 7 34) (hs : Scaled alg)
    (h2 : YangN3Teil3.SN2 alg) (hf : FiberProp alg) {w : Fin 34 → K} (hw : IsW alg w)
    {t : Fin 34} (ht : t ∈ Om alg) : w t ≠ 0 := by
  obtain ⟨c, hc⟩ := g4_single_mem alg hs h2 hf hw ht
  have h := congrFun hc t
  simp [chi, fiberInd, ← aPoint_eq_pointOf] at h
  intro h0
  rw [h0, mul_zero] at h
  exact zero_ne_one h

/-- **G-19** (K-35 (G4)). For a scaled algorithm with (SN2), (FE) and `w` as in K-23:
every `z ∈ Ω` is alone in its fibre, and `w(z) ≠ 0`. -/
theorem satzG_G4 (alg : BilinearAlgorithm K 3 2 7 34) (hs : Scaled alg)
    (h2 : YangN3Teil3.SN2 alg) (hf : FiberProp alg) {w : Fin 34 → K} (hw : IsW alg w) :
    ∀ z ∈ Om alg, (∀ t, aPoint alg t = aPoint alg z → t = z) ∧ w z ≠ 0 := by
  intro z hz
  have hwz := g4_w_ne_zero alg hs h2 hf hw hz
  refine ⟨fun t ht => ?_, hwz⟩
  by_contra hne
  have htO := g4_mem_Om_of_fiber alg hf hz ht
  have hwt := g4_w_ne_zero alg hs h2 hf hw htO
  -- `e_t = c·(χ_ξ·w)` with `ξ = ξ(t) = ξ(z)`; at `t` this gives `c ≠ 0`, at `z` it gives `0`.
  obtain ⟨c, hc⟩ := g4_single_mem alg hs h2 hf hw htO
  have hct := congrFun hc t
  have hcz := congrFun hc z
  simp [chi, fiberInd, ← aPoint_eq_pointOf] at hct
  have hzt : z ≠ t := fun h => hne h.symm
  simp [chi, fiberInd, ← aPoint_eq_pointOf, ht, Pi.single_apply, hzt] at hcz
  rcases hcz with h0 | h0
  · rw [h0, zero_mul] at hct
    exact zero_ne_one hct
  · exact hwz h0

end K327
end YangBounds
