module

public import YangBounds.K327Defs
public import YangBounds.K327Spaces
public import YangBounds.K327Brent
public import YangBounds.K327VectorW
public import YangBounds.K327SatzGM
public import YangBounds.K327SatzG
public import YangBounds.K327Operators

@[expose] public section

/-!
# G-21: the local contradiction (K-37)

Task S6-04 (stage 6, round 2): skeleton, statement G-21 of `lean/prosa/s6_327_bauplan.md`
(Section 3.3), chain link K-37. Task S6-09 (stage 6, round 3): proof.

The proof follows K-37 of `lean/prosa/s5_327_kette.md` with the corrections of the plan
(Section 1.2). It uses G-04 (`brent_groups`), G-05 (`vector_w`), G-18 (`satzG_G0_G3`) and
G-20 (`operators`). Two simplifications against the prose, both without new content:

* The prose inverts the bijection `K′ → K″|_Y`. Here only its injectivity is used (from
  `K′ ∩ K^Ω = 0` and `Y ∪ Ω = {1, …, 34}`): the evaluation `x ↦ x(z)` on `K′` factors through
  the restriction to `Y` by a linear form `η` on all of `K^34` (`local_exists_eta`). So
  `dim K′ = 13` and `dim K″|_Y = 13` are not needed.
* The polynomials `G ∈ P_2` enter only through the vectors `G(a_1, a_2)`, namely `1`, `ℓ*` and
  `ℓ*²`; `w·G ∈ J` comes from `w·P_2 ⊆ J`.
-/

namespace YangBounds
namespace K327

open S4BedingterAusschluss MvPolynomial Module

universe u

variable {K : Type u} [Field K]

section Helpers

variable {r : ℕ}

/-- Restriction to `X` commutes with multiplication by a vector. -/
theorem local_onSet_mul (X : Finset (Fin r)) (a v : Fin r → K) :
    onSet X (a * v) = a * onSet X v := by
  funext t
  by_cases h : t ∈ X <;> simp [onSet_apply, h]

/-- If `c` vanishes on `X`, then `(c·v)|_X = 0`. -/
theorem local_onSet_mul_eq_zero (X : Finset (Fin r)) (c v : Fin r → K)
    (hc : ∀ t ∈ X, c t = 0) :
    onSet X (c * v) = 0 := by
  funext t
  by_cases h : t ∈ X
  · simp [onSet_apply, h, hc t h]
  · simp [onSet_apply, h]

/-- The constant polynomial evaluated at the `a`-points. -/
theorem local_ev_C {T : Type*} (a₁ a₂ : T → K) (c : K) : ev a₁ a₂ (C c) = fun _ => c := by
  funext t
  simp [ev]

/-- If the restriction to `Y` is injective on `M`, then evaluation at `z` on `M` factors through
the restriction: there is a linear form `η` with `x(z) = η(x|_Y)` for all `x ∈ M`. -/
theorem local_exists_eta (M : Submodule K (Fin r → K)) (Y : Finset (Fin r))
    (hinj : ∀ x ∈ M, onSet Y x = 0 → x = 0) (z : Fin r) :
    ∃ η : (Fin r → K) →ₗ[K] K, ∀ x ∈ M, x z = η (onSet Y x) := by
  have hR : LinearMap.ker ((onSet Y).comp M.subtype) = ⊥ := by
    rw [LinearMap.ker_eq_bot']
    intro x hx
    exact Subtype.ext (hinj x x.2 hx)
  obtain ⟨L, hL⟩ := LinearMap.exists_leftInverse_of_injective _ hR
  refine ⟨(LinearMap.proj z : (Fin r → K) →ₗ[K] K).comp (M.subtype.comp L), fun x hx => ?_⟩
  have h : L (onSet Y x) = ⟨x, hx⟩ := LinearMap.congr_fun hL ⟨x, hx⟩
  show x z = (M.subtype (L (onSet Y x))) z
  rw [h]
  rfl

end Helpers

/-- **G-21** (K-37). For a scaled algorithm with (SN2), (FE) and `w` as in K-23:
`w(z) = 0` for every `z ∈ Ω`. -/
theorem local_contradiction (alg : BilinearAlgorithm K 3 2 7 34) (hs : Scaled alg)
    (h2 : YangN3Teil3.SN2 alg) (hf : FiberProp alg) {w : Fin 34 → K} (hw : IsW alg w) :
    ∀ z ∈ Om alg, w z = 0 := by
  intro z hz
  /- Inputs from the skeleton. -/
  obtain ⟨-, -, -, -, -, hJK, hκ, hbπ, -, hC⟩ := brent_groups alg hs
  obtain ⟨-, hwv, -⟩ := vector_w alg hs h2
  obtain ⟨hwJ, -, -, -, hw2, -, -⟩ := hwv w hw
  obtain ⟨-, -, hcY, hcΩ, hYc, hΩc, -, hdisj, -, -⟩ := satzG_G0_G3 alg hs h2 hf hw
  obtain ⟨-, -, τ, ν, -, hcomm, -, hops⟩ := operators alg hs h2 hf hw
  have hKpp : Kprime alg ≤ Kpp alg := by
    unfold Kpp
    exact le_sup_left.trans le_sup_left
  have hjK : ∀ y : Fin 7 → K, jv alg y ∈ Kprime alg := fun y => hJK ((mem_Jspace alg).mpr ⟨y, rfl⟩)
  /- `Y ∪ Ω` is everything (G2 and disjointness of the two rank conditions). -/
  have hcover : ∀ t, t ∉ Om alg → t ∈ Yset alg := by
    have hd : Disjoint (Yset alg) (Om alg) := by
      rw [Finset.disjoint_left]
      intro t h1 h1'
      simp only [Yset, Om, Finset.mem_filter, Finset.mem_univ, true_and] at h1 h1'
      exact absurd (h1.symm.trans h1') (by norm_num)
    have hu : Yset alg ∪ Om alg = Finset.univ := by
      apply Finset.eq_univ_of_card
      rw [Finset.card_union_of_disjoint hd, hYc, hΩc]
      simp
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
  obtain ⟨ℓ, hℓdef⟩ : ∃ ℓ : Fin 34 → K, ℓ = ev (aVec alg 1) (aVec alg 2) L := ⟨_, rfl⟩
  have hℓ : ∀ t, ℓ t = ε₁ * (aVec alg 1 t - aVec alg 1 z) + ε₂ * (aVec alg 2 t - aVec alg 2 z) := by
    intro t
    rw [hℓdef, hLdef]
    simp only [map_add, map_mul, map_sub, ev_X0, ev_X1, local_ev_C, Pi.add_apply, Pi.mul_apply,
      Pi.sub_apply]
  have hℓz : ℓ z = 0 := by
    rw [hℓ]
    ring
  have hℓmul : ∀ v : Fin 34 → K, ℓ * v = ε₁ • (aVec alg 1 * v) + ε₂ • (aVec alg 2 * v) -
      (ε₁ * aVec alg 1 z + ε₂ * aVec alg 2 z) • v := by
    intro v
    funext t
    simp only [Pi.mul_apply, Pi.add_apply, Pi.sub_apply, Pi.smul_apply, smul_eq_mul, hℓ]
    ring
  have hηℓ : ∀ v : Fin 34 → K, η (ℓ * v) = ε₁ * η (aVec alg 1 * v) + ε₂ * η (aVec alg 2 * v) -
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
  have key : ∀ y : Fin 7 → K,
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
  have spec : ∀ g : Fin 34 → K, w * g ∈ Jspace alg →
      w z * g z = η (τ ((ℓ * g) * ω)) ∧
      bVec alg 0 z * (w z * g z) - η (τ (g * ω)) + η (ν ((ℓ * g) * ω)) = 0 ∧
      bVec alg 0 z * (bVec alg 0 z * (w z * g z) - η (τ (g * ω))) + η (ν (g * ω)) = 0 := by
    intro g hg
    obtain ⟨y, hy⟩ := (mem_Jspace alg).mp hg
    have hjy : jv alg y = w * g := hy
    have hY : onSet (Yset alg) (jv alg y) = g * ω := by
      rw [hjy, mul_comm, local_onSet_mul, hω]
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

end K327
end YangBounds
