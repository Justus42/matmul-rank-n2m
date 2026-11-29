module

public import YangBounds.FamSatzG
public import YangBounds.FamGM
public import YangBounds.FamBrent
public import YangBounds.FamRestfall
public import YangBounds.K327Operators

@[expose] public section

/-!
# F-18: the operators `τ`, `ν` for the family

Task S8-07 (stage 8, round 3): skeleton, statement F-18 of `lean/prosa/s8_familie_bauplan.md`
(Section 3.3, Glied 9). The proof is `sorry` in the skeleton; a later task proves it in this
file (model: `K327.operators` in `K327Operators.lean`, there for `m = 7`, `r = 34` and with
the hypothesis `IsW`, which is dropped here).

Task S8-11 (stage 8, round 4): proof. The proof is the one of `K327.operators` with the numbers
of the family: it uses F-05 (`brent_groups_gen`), F-15 (`satzG_GM_fam`) and F-16
(`satzG_G0_G3_fam`) and the general helpers `split_operators`, `finrank_KOn`, `onSet_mul`,
`onSet_mem_KOn`, `onSet_of_mem_KOn` of `K327Operators.lean`. `dim K″|_Y = dim K′ =
(15k + 6) − (6k + 2) = 9k + 4` and `|Y| = 18k + 8 = 2·(9k + 4)`.
-/

namespace YangBounds
namespace Fam

open S4BedingterAusschluss K327 Module
open S8 (f0N)

universe u

variable {K : Type u} [Field K]

/-- **F-18** (Glied 9). With `K_Y = K″|_Y`: `dim K_Y = 9k + 4`; `K_Y` is an `𝒜`-module; there
are linear `τ`, `ν` on `K^r` that map `K_Y` into itself, commute with `a_1·`, `a_2·` on `K_Y`,
satisfy `b_0²·m = b_0·τ(m) − ν(m)` on `K_Y`, and `κ(j)|_Y = −τ(j|_Y)`,
`(b_0·π(j))|_Y = −ν(j|_Y)` for `j = Σ y_k q_k`. -/
theorem operators_fam (k : ℕ) (hk : 1 ≤ k)
    (alg : BilinearAlgorithm K 3 2 (5 * k + 2) (24 * k + 10)) (hs : Scaled alg)
    (h2 : YangN3Teil3.SN2 alg) (hf : FiberProp alg) :
    finrank K ((Kpp alg).map (onSet (Yset alg))) = 9 * k + 4 ∧
      IsAModule alg ((Kpp alg).map (onSet (Yset alg))) ∧
      ∃ τ ν : (Fin (24 * k + 10) → K) →ₗ[K] (Fin (24 * k + 10) → K),
        (∀ m ∈ (Kpp alg).map (onSet (Yset alg)),
          τ m ∈ (Kpp alg).map (onSet (Yset alg)) ∧ ν m ∈ (Kpp alg).map (onSet (Yset alg))) ∧
        (∀ m ∈ (Kpp alg).map (onSet (Yset alg)), ∀ i : Fin 3, i ≠ 0 →
          τ (aVec alg i * m) = aVec alg i * τ m ∧ ν (aVec alg i * m) = aVec alg i * ν m) ∧
        (∀ m ∈ (Kpp alg).map (onSet (Yset alg)),
          bVec alg 0 * bVec alg 0 * m = bVec alg 0 * τ m - ν m) ∧
        ∀ y : Fin (5 * k + 2) → K,
          onSet (Yset alg) (kappa alg y) = -τ (onSet (Yset alg) (jv alg y)) ∧
          onSet (Yset alg) (bVec alg 0 * piv alg y) = -ν (onSet (Yset alg) (jv alg y)) := by
  -- the statements used: F-05 (Glied 0-c), F-15 (Glied 6), F-16 (Glied 7)
  obtain ⟨-, -, -, -, -, hJK, hkappa, hbpi, -, -⟩ := brent_groups_gen alg hs
  obtain ⟨hdimKpp, hmod, -, -, hsum⟩ := satzG_GM_fam k hk alg hs h2
  obtain ⟨-, -, -, -, hcardY, hcardO, -, hdisj, hKpp, -⟩ := satzG_G0_G3_fam k hk alg hs h2 hf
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
      rw [Finset.card_union_of_disjoint hdisjYO, hcardY, hcardO, Fintype.card_fin]; ring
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
    have hvO : (v : Fin (24 * k + 10) → K) ∈ KOn (Om alg) := by
      intro t ht
      have := congrFun hv t
      simpa [onSet_apply, hYO' t ht] using this
    have := hdisj.le_bot ⟨v.2, hvO⟩
    rw [Submodule.mem_bot] at this
    exact Subtype.ext this
  -- dimensions: `dim K^Ω = 6k + 2`, `dim K′ = 9k + 4`, `dim K″|_Y = 9k + 4`
  have hdimO : finrank K (KOn (K := K) (Om alg)) = 6 * k + 2 := by rw [finrank_KOn, hcardO]
  have hdimKp : finrank K (Kprime alg) = 9 * k + 4 := by
    have h := Submodule.finrank_sup_add_finrank_inf_eq (Kprime alg) (KOn (Om alg))
    rw [← hKpp, hdimKpp, hdisj.eq_bot, finrank_bot, hdimO] at h
    omega
  have hdimKY : finrank K KY = 9 * k + 4 := by
    rw [hKYeq, ← LinearMap.range_domRestrict, LinearMap.finrank_range_of_inj hres_inj, hdimKp]
  -- `K″|_Y` is an `𝒜`-module and lies in `K^Y`
  have hmodY : IsAModule alg KY := by
    rintro _ ⟨x, hx, rfl⟩
    refine ⟨⟨_, (hmod x hx).1, ?_⟩, ⟨_, (hmod x hx).2, ?_⟩⟩ <;> simp [onSet_mul]
  have hKYY : KY ≤ KOn Y := by
    rintro _ ⟨x, -, rfl⟩
    exact onSet_mem_KOn Y x
  have hres : ∀ x ∈ Kpp alg, onSet Y x ∈ KY := fun x hx => ⟨x, hx, rfl⟩
  -- `K^Y ⊆ K″|_Y + b_0·K″|_Y`, from `K^r = K″ + b_0·K′` ((GM))
  have hspan : KOn Y ≤ KY ⊔ KY.map (LinearMap.mulLeft K (bVec alg 0)) := by
    intro v hv
    have hvt : v ∈ Kpp alg ⊔ (Kprime alg).map (LinearMap.mulLeft K (bVec alg 0)) :=
      hsum ▸ Submodule.mem_top
    obtain ⟨x, hx, z, ⟨x', hx', rfl⟩, hxz⟩ := Submodule.mem_sup.mp hvt
    rw [← onSet_of_mem_KOn hv, ← hxz, map_add]
    simp only [LinearMap.mulLeft_apply, onSet_mul]
    exact Submodule.add_mem_sup (hres x hx) ⟨_, hres x' (hKpK hx'), rfl⟩
  obtain ⟨τ, ν, hτν, hrel, huniq⟩ :=
    split_operators Y KY (bVec alg 0) hKYY hspan (by omega)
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
      Submodule.sum_mem _ fun l _ =>
        Submodule.smul_mem _ _ (Submodule.subset_span ⟨l, rfl⟩)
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

end Fam
end YangBounds
