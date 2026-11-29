module

public import YangBounds.FamOperators
public import YangBounds.FamSatzG
public import YangBounds.FamV0
public import YangBounds.FamBrent
public import YangBounds.K327Local

@[expose] public section

/-!
# F-19: (G21′) for the family

Task S8-07 (stage 8, round 3): skeleton, statement F-19 of `lean/prosa/s8_familie_bauplan.md`
(Section 3.3, Glied 10). The proof is `sorry` in the skeleton; a later task proves it in this
file (model: `K327.local_contradiction` in `K327Local.lean` with `v ∈ V_0` in place of `w`).

Task S8-12 (stage 8, round 4): proof. It is the proof of `K327.local_contradiction` with the
numbers of the family. The vector `w` of that proof is here the given `v ∈ V_0` (named `w` in
the proof below); of it only `v·P_2 ⊆ J` is used, which F-11 (`V0_fam`) gives, and `v ∈ J`
follows from it with the constant polynomial `1`. In place of `brent_groups`, `satzG_G0_G3`,
`operators` stand F-05 (`brent_groups_gen`), F-16 (`satzG_G0_G3_fam`), F-18 (`operators_fam`).
The general helpers `local_exists_eta`, `local_onSet_mul`, `local_onSet_mul_eq_zero`,
`local_ev_C` are imported from `K327Local.lean`.
-/

namespace YangBounds
namespace Fam

open S4BedingterAusschluss K327 Module MvPolynomial
open S8 (f0N)

universe u

variable {K : Type u} [Field K]

/-- **F-19** (Glied 10, (G21′)). Every `v ∈ V_0` vanishes at every `z ∈ Ω`. -/
theorem local_fam (k : ℕ) (hk : 1 ≤ k)
    (alg : BilinearAlgorithm K 3 2 (5 * k + 2) (24 * k + 10)) (hs : Scaled alg)
    (h2 : YangN3Teil3.SN2 alg) (hf : FiberProp alg) :
    ∀ v ∈ V0 alg, ∀ z ∈ Om alg, v z = 0 := by
  intro w hw
  intro z hz
  /- Inputs from the skeleton. -/
  obtain ⟨-, -, -, -, -, hJK, hκ, hbπ, -, hC⟩ := brent_groups_gen alg hs
  have hw2 : wP alg w 2 ≤ Jspace alg := ((V0_fam k hk alg hs h2).2 w hw)
  have hwJ : w ∈ Jspace alg := hw2 (show w ∈ mulP (aVec alg 1) (aVec alg 2) w 2 from
    mem_mulP.mpr ⟨1, by simp, by simp⟩)
  obtain ⟨-, -, hcY, hcΩ, hYc, hΩc, -, hdisj, -, -⟩ := satzG_G0_G3_fam k hk alg hs h2 hf
  obtain ⟨-, -, τ, ν, -, hcomm, -, hops⟩ := operators_fam k hk alg hs h2 hf
  have hKpp : Kprime alg ≤ Kpp alg := by
    unfold Kpp
    exact le_sup_left.trans le_sup_left
  have hjK : ∀ y : Fin (5 * k + 2) → K, jv alg y ∈ Kprime alg := fun y => hJK ((mem_Jspace alg).mpr ⟨y, rfl⟩)
  /- `Y ∪ Ω` is everything (G2 and disjointness of the two rank conditions). -/
  have hcover : ∀ t, t ∉ Om alg → t ∈ Yset alg := by
    have hd : Disjoint (Yset alg) (Om alg) := by
      rw [Finset.disjoint_left]
      intro t h1 h1'
      simp only [Yset, Om, Finset.mem_filter, Finset.mem_univ, true_and] at h1 h1'
      exact absurd (h1.symm.trans h1') (by norm_num)
    have hu : Yset alg ∪ Om alg = Finset.univ := by
      apply Finset.eq_univ_of_card
      rw [Finset.card_union_of_disjoint hd, hYc, hΩc, Fintype.card_fin]
      omega
    intro t ht
    have h : t ∈ Yset alg ∪ Om alg := hu ▸ Finset.mem_univ t
    rcases Finset.mem_union.mp h with h | h
    · exact h
    · exact absurd h ht
  /- The extension map: `x(z) = η(x|_Y)` for `x ∈ K′` (injectivity from (G3)). -/
  obtain ⟨η, hη⟩ := local_exists_eta (Kprime alg) (Yset alg) (fun x hx h0 => by
    refine (Submodule.disjoint_def.mp hdisj) x hx ?_
    rw [mem_KOn]
    intro t ht
    have h := congr_fun h0 t
    simpa [onSet_apply, hcover t ht] using h) z
  /- A direction: `ε₁·c₁(z) + ε₂·c₂(z) = 1` (G1). -/
  obtain ⟨ε₁, ε₂, hε⟩ : ∃ ε₁ ε₂ : K, ε₁ * cVec alg 1 z + ε₂ * cVec alg 2 z = 1 := by
    rcases hcΩ z hz with h | h
    · exact ⟨(cVec alg 1 z)⁻¹, 0, by rw [inv_mul_cancel₀ h]; ring⟩
    · exact ⟨0, (cVec alg 2 z)⁻¹, by rw [inv_mul_cancel₀ h]; ring⟩
  /- `ℓ* = ε₁·(a₁ − z₁) + ε₂·(a₂ − z₂)`, as a polynomial `L` of degree `≤ 1` and as a vector. -/
  obtain ⟨L, hLdef⟩ : ∃ L : MvPolynomial (Fin 2) K,
      L = C ε₁ * (X 0 - C (aVec alg 1 z)) + C ε₂ * (X 1 - C (aVec alg 2 z)) := ⟨_, rfl⟩
  have hL : L.totalDegree ≤ 1 := by
    rw [hLdef]
    refine (totalDegree_add _ _).trans (max_le ?_ ?_)
    · refine (totalDegree_mul _ _).trans ?_
      rw [totalDegree_C, zero_add]
      exact (totalDegree_sub_C_le _ _).trans (totalDegree_X _).le
    · refine (totalDegree_mul _ _).trans ?_
      rw [totalDegree_C, zero_add]
      exact (totalDegree_sub_C_le _ _).trans (totalDegree_X _).le
  have hLL : (L * L).totalDegree ≤ 2 := by
    have := totalDegree_mul L L
    omega
  obtain ⟨ℓ, hℓdef⟩ : ∃ ℓ : Fin (24 * k + 10) → K, ℓ = ev (aVec alg 1) (aVec alg 2) L := ⟨_, rfl⟩
  have hℓ : ∀ t, ℓ t = ε₁ * (aVec alg 1 t - aVec alg 1 z) + ε₂ * (aVec alg 2 t - aVec alg 2 z) := by
    intro t
    rw [hℓdef, hLdef]
    simp only [map_add, map_mul, map_sub, ev_X0, ev_X1, local_ev_C, Pi.add_apply, Pi.mul_apply,
      Pi.sub_apply]
  have hℓz : ℓ z = 0 := by
    rw [hℓ]
    ring
  have hℓmul : ∀ v : Fin (24 * k + 10) → K, ℓ * v = ε₁ • (aVec alg 1 * v) + ε₂ • (aVec alg 2 * v) -
      (ε₁ * aVec alg 1 z + ε₂ * aVec alg 2 z) • v := by
    intro v
    funext t
    simp only [Pi.mul_apply, Pi.add_apply, Pi.sub_apply, Pi.smul_apply, smul_eq_mul, hℓ]
    ring
  have hηℓ : ∀ v : Fin (24 * k + 10) → K, η (ℓ * v) = ε₁ * η (aVec alg 1 * v) + ε₂ * η (aVec alg 2 * v) -
      (ε₁ * aVec alg 1 z + ε₂ * aVec alg 2 z) * η v := by
    intro v
    rw [hℓmul, map_sub, map_add, map_smul, map_smul, map_smul, smul_eq_mul, smul_eq_mul,
      smul_eq_mul]
  /- `τ` and `ν` commute with `ℓ*` on `K″|_Y` (K-36 (c)). -/
  have hτℓ : ∀ m ∈ (Kpp alg).map (onSet (Yset alg)), τ (ℓ * m) = ℓ * τ m := by
    intro m hm
    rw [hℓmul, hℓmul, map_sub, map_add, map_smul, map_smul, map_smul,
      (hcomm m hm 1 (by decide)).1, (hcomm m hm 2 (by decide)).1]
  have hνℓ : ∀ m ∈ (Kpp alg).map (onSet (Yset alg)), ν (ℓ * m) = ℓ * ν m := by
    intro m hm
    rw [hℓmul, hℓmul, map_sub, map_add, map_smul, map_smul, map_smul,
      (hcomm m hm 1 (by decide)).2, (hcomm m hm 2 (by decide)).2]
  /- The equations (P), (Q) and (Q₀) for every `j = Σ y_k q_k`. -/
  have key : ∀ y : Fin (5 * k + 2) → K,
      η (onSet (Yset alg) (jv alg y)) = η (ℓ * τ (onSet (Yset alg) (jv alg y))) ∧
      bVec alg 0 z * η (onSet (Yset alg) (jv alg y)) - η (τ (onSet (Yset alg) (jv alg y))) +
        η (ℓ * ν (onSet (Yset alg) (jv alg y))) = 0 ∧
      bVec alg 0 z * (bVec alg 0 z * η (onSet (Yset alg) (jv alg y)) -
        η (τ (onSet (Yset alg) (jv alg y)))) + η (ν (onSet (Yset alg) (jv alg y))) = 0 := by
    intro y
    obtain ⟨jY, hjY⟩ : ∃ m, m = onSet (Yset alg) (jv alg y) := ⟨_, rfl⟩
    rw [← hjY]
    have ho1 := (hops y).1
    have ho2 := (hops y).2
    rw [← hjY] at ho1 ho2
    have hj : jv alg y z = η jY := by
      rw [hjY]
      exact hη _ (hjK y)
    have hk : kappa alg y z = -η (τ jY) := by
      rw [hη _ (hκ y), ho1, map_neg]
    have hpi : piv alg y z = bVec alg 0 z * η jY - η (τ jY) := by
      have h : piv alg y = bVec alg 0 * jv alg y + kappa alg y := by
        unfold kappa
        ring
      rw [h, Pi.add_apply, Pi.mul_apply, hj, hk]
      ring
    /- (P_i) -/
    have hP : ∀ i : Fin 3, i ≠ 0 → (∀ t ∈ Yset alg, cVec alg i t = 0) →
        cVec alg i z * η jY + aVec alg i z * η (τ jY) = η (aVec alg i * τ jY) := by
      intro i hi hc
      have hres : onSet (Yset alg) (cVec alg i * jv alg y - aVec alg i * kappa alg y) =
          aVec alg i * τ jY := by
        rw [map_sub, local_onSet_mul_eq_zero _ _ _ hc, local_onSet_mul, ho1]
        ring
      have hx := hη _ (hC i hi y)
      rw [hres] at hx
      simp only [Pi.sub_apply, Pi.mul_apply] at hx
      rw [hj, hk] at hx
      linear_combination hx
    /- (Q_0) -/
    have hQ0 : bVec alg 0 z * (bVec alg 0 z * η jY - η (τ jY)) + η (ν jY) = 0 := by
      have hx := hη _ (hbπ 0 y)
      rw [ho2, map_neg] at hx
      simp only [Pi.mul_apply] at hx
      rw [hpi] at hx
      linear_combination hx
    /- (Q_i) -/
    have hQ : ∀ i : Fin 3, (∀ t ∈ Yset alg, cVec alg i t = 0) →
        (cVec alg i z + aVec alg i z * bVec alg 0 z) * (bVec alg 0 z * η jY - η (τ jY)) +
          η (aVec alg i * ν jY) = 0 := by
      intro i hc
      have hb : bVec alg i = cVec alg i + aVec alg i * bVec alg 0 := by
        unfold cVec
        ring
      have hres : onSet (Yset alg) (bVec alg i * piv alg y) = -(aVec alg i * ν jY) := by
        rw [hb, add_mul, map_add, local_onSet_mul_eq_zero _ _ _ hc, mul_assoc, local_onSet_mul,
          ho2]
        ring
      have hbz : bVec alg i z = cVec alg i z + aVec alg i z * bVec alg 0 z := by
        rw [hb, Pi.add_apply, Pi.mul_apply]
      have hx := hη _ (hbπ i y)
      rw [hres, map_neg] at hx
      simp only [Pi.mul_apply] at hx
      rw [hbz, hpi] at hx
      linear_combination hx
    have hc1 : ∀ t ∈ Yset alg, cVec alg 1 t = 0 := fun t ht => (hcY t ht).1
    have hc2 : ∀ t ∈ Yset alg, cVec alg 2 t = 0 := fun t ht => (hcY t ht).2
    have hP1 := hP 1 (by decide) hc1
    have hP2 := hP 2 (by decide) hc2
    have hQ1 := hQ 1 hc1
    have hQ2 := hQ 2 hc2
    refine ⟨?_, ?_, hQ0⟩
    · rw [hηℓ]
      linear_combination ε₁ * hP1 + ε₂ * hP2 - η jY * hε
    · rw [hηℓ]
      linear_combination ε₁ * hQ1 + ε₂ * hQ2 - (ε₁ * aVec alg 1 z + ε₂ * aVec alg 2 z) * hQ0 -
        (bVec alg 0 z * η jY - η (τ jY)) * hε
  /- Substituting `j = w·g` with `w·g ∈ J`, so that `j|_Y = g·ω`, `ω = w|_Y`. -/
  obtain ⟨ω, hω⟩ : ∃ ω, ω = onSet (Yset alg) w := ⟨_, rfl⟩
  have spec : ∀ g : Fin (24 * k + 10) → K, w * g ∈ Jspace alg →
      w z * g z = η (τ ((ℓ * g) * ω)) ∧
      bVec alg 0 z * (w z * g z) - η (τ (g * ω)) + η (ν ((ℓ * g) * ω)) = 0 ∧
      bVec alg 0 z * (bVec alg 0 z * (w z * g z) - η (τ (g * ω))) + η (ν (g * ω)) = 0 := by
    intro g hg
    obtain ⟨y, hy⟩ := (mem_Jspace alg).mp hg
    have hjy : jv alg y = w * g := hy
    have hY : onSet (Yset alg) (jv alg y) = g * ω := by
      rw [hjy, mul_comm w g, local_onSet_mul, hω]
    have hm : g * ω ∈ (Kpp alg).map (onSet (Yset alg)) := by
      rw [← hY]
      exact Submodule.mem_map_of_mem (hKpp (hjK y))
    have hE : η (g * ω) = w z * g z := by
      have h := hη _ (hjK y)
      rw [hY, hjy] at h
      exact h.symm
    have hassoc : ℓ * (g * ω) = ℓ * g * ω := (mul_assoc _ _ _).symm
    obtain ⟨hP, hQ, hQ0⟩ := key y
    rw [hY] at hP hQ hQ0
    rw [hE, ← hτℓ _ hm, hassoc] at hP
    rw [hE, ← hνℓ _ hm, hassoc] at hQ
    rw [hE] at hQ0
    exact ⟨hP, hQ, hQ0⟩
  /- The four values. -/
  have hw1 : w * 1 ∈ Jspace alg := by
    rw [mul_one]
    exact hwJ
  have hwℓ : w * ℓ ∈ Jspace alg :=
    hw2 (show w * ℓ ∈ mulP (aVec alg 1) (aVec alg 2) w 2 from
      mem_mulP.mpr ⟨L, hL.trans (by norm_num), by rw [hℓdef]⟩)
  have hwℓℓ : w * (ℓ * ℓ) ∈ Jspace alg :=
    hw2 (show w * (ℓ * ℓ) ∈ mulP (aVec alg 1) (aVec alg 2) w 2 from
      mem_mulP.mpr ⟨L * L, hLL, by rw [map_mul, hℓdef]⟩)
  have s1 := (spec ℓ hwℓ).1
  have s2 := (spec (ℓ * ℓ) hwℓℓ).2.2
  have s3 := (spec ℓ hwℓ).2.1
  have s4 := (spec 1 hw1).1
  simp only [Pi.mul_apply, Pi.one_apply, mul_one, hℓz] at s1 s2 s3 s4
  linear_combination s4 - s3 + s2 - bVec alg 0 z * s1

end Fam
end YangBounds
