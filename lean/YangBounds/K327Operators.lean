module

public import YangBounds.K327Defs
public import YangBounds.K327Brent
public import YangBounds.K327Fibers
public import YangBounds.K327SatzGM
public import YangBounds.K327SatzG

@[expose] public section

/-!
# G-20: the operators τ and ν on Y (K-36)

Task S6-04 (stage 6, round 2): skeleton, statement G-20 of `lean/prosa/s6_327_bauplan.md`
(Section 3.3), chain link K-36. The space `K″|_Y` is embedded in `K^34` (vectors vanishing
outside `Y`, `onSet`), and `τ`, `ν` are linear maps of `K^34` whose properties are stated on
`K″|_Y` only.

Task S6-08 (stage 6, round 3): proof. This file contains no `sorry`. The proof uses the
statements G-04 (`brent_groups`), G-17 (`satzG_GM`) and G-18 (`satzG_G0_G3`) and nothing else
of the skeleton. It works with `K″|_Y` as a whole instead of fibre by fibre (the prose works
in each `M_ξ`; the Lean statement does not mention fibres): `K″|_Y = K′|_Y` because
`K″ = K′ + K^Ω`, restriction to `Y` is injective on `K′` because `K′ ∩ K^Ω = 0`, so
`dim K″|_Y = dim K′ = 21 − 8 = 13`. Restricting `K^34 = K″ + b_0·K′` to `Y` gives
`K^Y = K″|_Y + b_0·K″|_Y`, and `|Y| = 26 = 2·13` makes the sum direct and `b_0·` injective on
`K″|_Y` (`split_operators`). `τ`, `ν` come from this decomposition; their commutation with
`a_1·`, `a_2·` and (c) (i), (ii) follow from its uniqueness.
-/

namespace YangBounds
namespace K327

open S4BedingterAusschluss MvPolynomial Module

universe u

variable {K : Type u} [Field K]

/-! ## Helper lemmas (vectors supported on a set of indices) -/

section Helpers

variable {r : ℕ}

theorem onSet_mul (X : Finset (Fin r)) (a v : Fin r → K) :
    onSet X (a * v) = a * onSet X v := by
  funext t
  by_cases h : t ∈ X <;> simp [onSet_apply, h]

theorem onSet_mem_KOn (X : Finset (Fin r)) (v : Fin r → K) : onSet X v ∈ KOn X := by
  intro t ht
  simp [onSet_apply, ht]

theorem onSet_of_mem_KOn {X : Finset (Fin r)} {v : Fin r → K} (hv : v ∈ KOn X) :
    onSet X v = v := by
  funext t
  by_cases h : t ∈ X
  · simp [onSet_apply, h]
  · simp [onSet_apply, h, hv t h]

theorem mul_mem_KOn {X : Finset (Fin r)} (a : Fin r → K) {v : Fin r → K} (hv : v ∈ KOn X) :
    a * v ∈ KOn X := by
  intro t ht
  simp [hv t ht]

/-- `K^X ≅ K^X` as functions on the subtype; hence `dim K^X = |X|`. -/
noncomputable def KOnEquiv (X : Finset (Fin r)) : KOn (K := K) X ≃ₗ[K] (X → K) where
  toFun v t := (v : Fin r → K) t
  invFun g := ⟨fun t => if h : t ∈ X then g ⟨t, h⟩ else 0, fun t ht => by simp [ht]⟩
  map_add' v w := rfl
  map_smul' c v := rfl
  left_inv v := by
    ext t
    by_cases h : t ∈ X
    · simp [h]
    · simp [h, v.2 t h]
  right_inv g := by
    funext t
    simp

theorem finrank_KOn (X : Finset (Fin r)) : finrank K (KOn (K := K) X) = X.card := by
  rw [(KOnEquiv X).finrank_eq, Module.finrank_fintype_fun_eq_card, Fintype.card_coe]

/-- The abstract core of K-36 (b): if `M ⊆ K^X`, `K^X ⊆ M + b·M` and `|X| = 2·dim M`, then
`K^X = M ⊕ b·M`, `m ↦ b·m` is injective on `M`, and there are linear maps `τ`, `ν` that map
`M` into itself with `b²·m = b·τ(m) − ν(m)` on `M`; the pair `(τ(m), ν(m))` is the only pair
in `M × M` with this property. -/
theorem split_operators (X : Finset (Fin r)) (M : Submodule K (Fin r → K)) (b : Fin r → K)
    (hMX : M ≤ KOn X) (hspan : KOn X ≤ M ⊔ M.map (LinearMap.mulLeft K b))
    (hdim : X.card = 2 * finrank K M) :
    ∃ τ ν : (Fin r → K) →ₗ[K] (Fin r → K),
      (∀ m ∈ M, τ m ∈ M ∧ ν m ∈ M) ∧
      (∀ m ∈ M, b * b * m = b * τ m - ν m) ∧
      (∀ m ∈ M, ∀ m' ∈ M, ∀ m'' ∈ M, b * m' - m'' = b * b * m → τ m = m' ∧ ν m = m'') := by
  set bM := M.map (LinearMap.mulLeft K b) with hbM
  have hbMX : bM ≤ KOn X := by
    rintro _ ⟨m, hm, rfl⟩
    exact mul_mem_KOn b (hMX hm)
  have hsup : M ⊔ bM = KOn X := le_antisymm (sup_le hMX hbMX) hspan
  -- dimension count
  have h1 := Submodule.finrank_sup_add_finrank_inf_eq M bM
  have h2 : finrank K bM ≤ finrank K M := Submodule.finrank_map_le _ _
  rw [hsup, finrank_KOn] at h1
  have hinf : M ⊓ bM = ⊥ := by
    rw [← Submodule.finrank_eq_zero]
    omega
  have hbdim : finrank K bM = finrank K M := by omega
  -- injectivity of `m ↦ b·m` on `M`
  set g := (LinearMap.mulLeft K b).domRestrict M with hg
  have hgrange : LinearMap.range g = bM := LinearMap.range_domRestrict _ _
  have hker : LinearMap.ker g = ⊥ := by
    have := LinearMap.finrank_range_add_finrank_ker g
    rw [hgrange, hbdim] at this
    exact Submodule.finrank_eq_zero.mp (by omega)
  have hinj : ∀ m ∈ M, b * m = 0 → m = 0 := by
    intro m hm h0
    have : (⟨m, hm⟩ : M) ∈ LinearMap.ker g := by
      simp [hg, LinearMap.mem_ker, h0]
    rw [hker] at this
    simpa using this
  -- uniqueness of the decomposition
  have huniq : ∀ m₁ ∈ M, ∀ m₂ ∈ M, ∀ n₁ ∈ M, ∀ n₂ ∈ M,
      b * m₁ - n₁ = b * m₂ - n₂ → m₁ = m₂ ∧ n₁ = n₂ := by
    intro m₁ hm₁ m₂ hm₂ n₁ hn₁ n₂ hn₂ h
    have hx : b * (m₁ - m₂) = n₁ - n₂ := by
      rw [mul_sub]; linear_combination h
    have hmem : b * (m₁ - m₂) ∈ M ⊓ bM :=
      ⟨hx ▸ M.sub_mem hn₁ hn₂, ⟨m₁ - m₂, M.sub_mem hm₁ hm₂, rfl⟩⟩
    rw [hinf, Submodule.mem_bot] at hmem
    have hm : m₁ - m₂ = 0 := hinj _ (M.sub_mem hm₁ hm₂) hmem
    refine ⟨sub_eq_zero.mp hm, ?_⟩
    rw [hmem] at hx
    exact (sub_eq_zero.mp hx.symm)
  -- the map `(m', m'') ↦ b·m' − m''` from `M × M` onto `K^X`
  set φ : (M × M) →ₗ[K] (Fin r → K) :=
    ((LinearMap.mulLeft K b).comp M.subtype).coprod (-M.subtype) with hφ
  have hφapp : ∀ x : M × M, φ x = b * (x.1 : Fin r → K) - (x.2 : Fin r → K) := by
    intro x
    simp [hφ, sub_eq_add_neg]
  have hφinj : Function.Injective φ := by
    intro x y hxy
    rw [hφapp, hφapp] at hxy
    obtain ⟨h1, h2⟩ := huniq _ x.1.2 _ y.1.2 _ x.2.2 _ y.2.2 hxy
    exact Prod.ext (Subtype.ext h1) (Subtype.ext h2)
  have hb2 : ∀ m : M, b * b * (m : Fin r → K) ∈ LinearMap.range φ := by
    intro m
    have hmem : b * b * (m : Fin r → K) ∈ KOn X := by
      rw [mul_assoc]
      exact mul_mem_KOn b (mul_mem_KOn b (hMX m.2))
    rw [← hsup] at hmem
    obtain ⟨y, hy, z, ⟨n, hn, rfl⟩, hyz⟩ := Submodule.mem_sup.mp hmem
    refine ⟨(⟨n, hn⟩, ⟨-y, M.neg_mem hy⟩), ?_⟩
    rw [hφapp]
    simp only [LinearMap.mulLeft_apply] at hyz
    rw [← hyz]
    simp only [sub_neg_eq_add]
    ring
  set e := LinearEquiv.ofInjective φ hφinj with he
  set σ : M →ₗ[K] LinearMap.range φ :=
    LinearMap.codRestrict (LinearMap.range φ)
      ((LinearMap.mulLeft K (b * b)).comp M.subtype) hb2 with hσ
  set P : M →ₗ[K] M × M := e.symm.toLinearMap.comp σ with hP
  have hPspec : ∀ m : M, b * ((P m).1 : Fin r → K) - ((P m).2 : Fin r → K) =
      b * b * (m : Fin r → K) := by
    intro m
    have h := LinearEquiv.ofInjective_apply φ (h := hφinj) (e.symm (σ m))
    rw [← he, LinearEquiv.apply_symm_apply] at h
    rw [← hφapp]
    change φ (e.symm (σ m)) = _
    rw [← h]
    simp [hσ, mul_assoc]
  obtain ⟨τ, hτ⟩ := LinearMap.exists_extend (M.subtype.comp ((LinearMap.fst K M M).comp P))
  obtain ⟨ν, hν⟩ := LinearMap.exists_extend (M.subtype.comp ((LinearMap.snd K M M).comp P))
  have hτapp : ∀ m (hm : m ∈ M), τ m = ((P ⟨m, hm⟩).1 : Fin r → K) := by
    intro m hm
    have := congrArg (fun f => f ⟨m, hm⟩) hτ
    simpa using this
  have hνapp : ∀ m (hm : m ∈ M), ν m = ((P ⟨m, hm⟩).2 : Fin r → K) := by
    intro m hm
    have := congrArg (fun f => f ⟨m, hm⟩) hν
    simpa using this
  refine ⟨τ, ν, ?_, ?_, ?_⟩
  · intro m hm
    rw [hτapp m hm, hνapp m hm]
    exact ⟨(P ⟨m, hm⟩).1.2, (P ⟨m, hm⟩).2.2⟩
  · intro m hm
    rw [hτapp m hm, hνapp m hm, hPspec ⟨m, hm⟩]
  · intro m hm m' hm' m'' hm'' h
    rw [hτapp m hm, hνapp m hm]
    exact huniq _ (P ⟨m, hm⟩).1.2 _ hm' _ (P ⟨m, hm⟩).2.2 _ hm''
      ((hPspec ⟨m, hm⟩).trans h.symm)

end Helpers

/-- **G-20** (K-36). For a scaled algorithm with (SN2), (FE) and `w` as in K-23, let
`K″|_Y = onSet Y (K″)`. Then `dim K″|_Y = 13`, `K″|_Y` is an `𝒜`-module, and there are linear
maps `τ`, `ν` that map `K″|_Y` into itself, commute there with `a_1·` and `a_2·`, satisfy
`b_0²·m = b_0·τ(m) − ν(m)` for `m ∈ K″|_Y`, and for every `j = Σ y_k q_k`:
`κ(j)|_Y = −τ(j|_Y)` and `(b_0·π(j))|_Y = −ν(j|_Y)`. -/
theorem operators (alg : BilinearAlgorithm K 3 2 7 34) (hs : Scaled alg)
    (h2 : YangN3Teil3.SN2 alg) (hf : FiberProp alg) {w : Fin 34 → K} (hw : IsW alg w) :
    finrank K ((Kpp alg).map (onSet (Yset alg))) = 13 ∧
      IsAModule alg ((Kpp alg).map (onSet (Yset alg))) ∧
      ∃ τ ν : (Fin 34 → K) →ₗ[K] (Fin 34 → K),
        (∀ m ∈ (Kpp alg).map (onSet (Yset alg)),
          τ m ∈ (Kpp alg).map (onSet (Yset alg)) ∧ ν m ∈ (Kpp alg).map (onSet (Yset alg))) ∧
        (∀ m ∈ (Kpp alg).map (onSet (Yset alg)), ∀ i : Fin 3, i ≠ 0 →
          τ (aVec alg i * m) = aVec alg i * τ m ∧ ν (aVec alg i * m) = aVec alg i * ν m) ∧
        (∀ m ∈ (Kpp alg).map (onSet (Yset alg)),
          bVec alg 0 * bVec alg 0 * m = bVec alg 0 * τ m - ν m) ∧
        ∀ y : Fin 7 → K,
          onSet (Yset alg) (kappa alg y) = -τ (onSet (Yset alg) (jv alg y)) ∧
          onSet (Yset alg) (bVec alg 0 * piv alg y) = -ν (onSet (Yset alg) (jv alg y)) := by
  -- the statements used: G-04 (K-22), G-17 (K-35 (GM)), G-18 (K-35 (G0) to (G3))
  obtain ⟨-, -, -, -, -, hJK, hkappa, hbpi, -, -⟩ := brent_groups alg hs
  obtain ⟨hdimKpp, hmod, -, -, -, hsum⟩ := satzG_GM alg hs h2 hw
  obtain ⟨-, -, -, -, hcardY, hcardO, -, hdisj, hKpp, -⟩ := satzG_G0_G3 alg hs h2 hf hw
  set Y := Yset alg with hY
  set KY := (Kpp alg).map (onSet Y) with hKY
  -- `Y` and `Ω` partition the indices
  have hYO : ∀ t, t ∈ Y → t ∉ Om alg := by
    intro t htY htO
    simp only [hY, Yset, Om, Finset.mem_filter, Finset.mem_univ, true_and] at htY htO
    omega
  have hYO' : ∀ t, t ∉ Om alg → t ∈ Y := by
    have hdisjYO : Disjoint Y (Om alg) := Finset.disjoint_left.mpr hYO
    have huniv : Y ∪ Om alg = Finset.univ := by
      apply Finset.eq_univ_of_card
      rw [Finset.card_union_of_disjoint hdisjYO, hcardY, hcardO, Fintype.card_fin]
    intro t ht
    have : t ∈ Y ∪ Om alg := huniv ▸ Finset.mem_univ t
    rcases Finset.mem_union.mp this with h | h
    · exact h
    · exact absurd h ht
  have hKpK : Kprime alg ≤ Kpp alg := le_sup_left.trans le_sup_left
  -- `K″|_Y = K′|_Y`, and restriction to `Y` is injective on `K′`
  have hKOY : (KOn (K := K) (Om alg)).map (onSet Y) = ⊥ := by
    rw [eq_bot_iff]
    rintro _ ⟨v, hv, rfl⟩
    rw [Submodule.mem_bot]
    funext t
    by_cases ht : t ∈ Y
    · simp [onSet_apply, ht, hv t (hYO t ht)]
    · simp [onSet_apply, ht]
  have hKYeq : KY = (Kprime alg).map (onSet Y) := by
    rw [hKY, hKpp, Submodule.map_sup, hKOY, sup_bot_eq]
  have hres_inj : Function.Injective ((onSet (K := K) Y).domRestrict (Kprime alg)) := by
    rw [← LinearMap.ker_eq_bot, LinearMap.ker_eq_bot']
    intro v hv
    have hvO : (v : Fin 34 → K) ∈ KOn (Om alg) := by
      intro t ht
      have := congrFun hv t
      simpa [onSet_apply, hYO' t ht] using this
    have := hdisj.le_bot ⟨v.2, hvO⟩
    rw [Submodule.mem_bot] at this
    exact Subtype.ext this
  -- dimensions: `dim K^Ω = 8`, `dim K′ = 13`, `dim K″|_Y = 13`
  have hdimO : finrank K (KOn (K := K) (Om alg)) = 8 := by rw [finrank_KOn, hcardO]
  have hdimKp : finrank K (Kprime alg) = 13 := by
    have h := Submodule.finrank_sup_add_finrank_inf_eq (Kprime alg) (KOn (Om alg))
    rw [← hKpp, hdimKpp, hdisj.eq_bot, finrank_bot, hdimO] at h
    omega
  have hdimKY : finrank K KY = 13 := by
    rw [hKYeq, ← LinearMap.range_domRestrict, LinearMap.finrank_range_of_inj hres_inj, hdimKp]
  -- `K″|_Y` is an `𝒜`-module and lies in `K^Y`
  have hmodY : IsAModule alg KY := by
    rintro _ ⟨x, hx, rfl⟩
    refine ⟨⟨_, (hmod x hx).1, ?_⟩, ⟨_, (hmod x hx).2, ?_⟩⟩ <;> simp [onSet_mul]
  have hKYY : KY ≤ KOn Y := by
    rintro _ ⟨x, -, rfl⟩
    exact onSet_mem_KOn Y x
  have hres : ∀ x ∈ Kpp alg, onSet Y x ∈ KY := fun x hx => ⟨x, hx, rfl⟩
  -- `K^Y ⊆ K″|_Y + b_0·K″|_Y`, from `K^34 = K″ + b_0·K′` ((GM))
  have hspan : KOn Y ≤ KY ⊔ KY.map (LinearMap.mulLeft K (bVec alg 0)) := by
    intro v hv
    have hvt : v ∈ Kpp alg ⊔ (Kprime alg).map (LinearMap.mulLeft K (bVec alg 0)) :=
      hsum ▸ Submodule.mem_top
    obtain ⟨x, hx, z, ⟨k, hk, rfl⟩, hxz⟩ := Submodule.mem_sup.mp hvt
    rw [← onSet_of_mem_KOn hv, ← hxz, map_add]
    simp only [LinearMap.mulLeft_apply, onSet_mul]
    exact Submodule.add_mem_sup (hres x hx) ⟨_, hres k (hKpK hk), rfl⟩
  obtain ⟨τ, ν, hτν, hrel, huniq⟩ :=
    split_operators Y KY (bVec alg 0) hKYY hspan (by rw [hcardY, hdimKY])
  refine ⟨hdimKY, hmodY, τ, ν, hτν, ?_, hrel, ?_⟩
  · -- (c), last sentence: `τ`, `ν` commute with `a_1·`, `a_2·`
    intro m hm i hi
    have hai : aVec alg i * m ∈ KY := by
      have := hmodY m hm
      fin_cases i
      · exact absurd rfl hi
      · exact this.1
      · exact this.2
    have hτm := (hτν m hm).1
    have hνm := (hτν m hm).2
    have hτa : aVec alg i * τ m ∈ KY := by
      have := hmodY _ hτm
      fin_cases i
      · exact absurd rfl hi
      · exact this.1
      · exact this.2
    have hνa : aVec alg i * ν m ∈ KY := by
      have := hmodY _ hνm
      fin_cases i
      · exact absurd rfl hi
      · exact this.1
      · exact this.2
    refine huniq _ hai _ hτa _ hνa ?_
    have := hrel m hm
    calc bVec alg 0 * (aVec alg i * τ m) - aVec alg i * ν m
        = aVec alg i * (bVec alg 0 * τ m - ν m) := by ring
      _ = aVec alg i * (bVec alg 0 * bVec alg 0 * m) := by rw [this]
      _ = bVec alg 0 * bVec alg 0 * (aVec alg i * m) := by ring
  · -- (c) (i) and (ii)
    intro y
    have hj : jv alg y ∈ Jspace alg :=
      Submodule.sum_mem _ fun k _ =>
        Submodule.smul_mem _ _ (Submodule.subset_span ⟨k, rfl⟩)
    have hjY : onSet Y (jv alg y) ∈ KY := hres _ (hKpK (hJK hj))
    have hkY : -onSet Y (kappa alg y) ∈ KY := KY.neg_mem (hres _ (hKpK (hkappa y)))
    have hxY : -onSet Y (bVec alg 0 * piv alg y) ∈ KY :=
      KY.neg_mem (hres _ (hKpK (hbpi 0 y)))
    have hpi : piv alg y = kappa alg y + bVec alg 0 * jv alg y := by
      simp [kappa]
    obtain ⟨h1, h2⟩ := huniq _ hjY _ hkY _ hxY (by
      rw [hpi, mul_add, map_add, onSet_mul, onSet_mul, onSet_mul]
      ring)
    exact ⟨by rw [h1, neg_neg], by rw [h2, neg_neg]⟩

end K327
end YangBounds
