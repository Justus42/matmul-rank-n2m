module
-- Außerhalb der Stufen, ungeprüft, kein Status.

public import YangBounds.PlusOneSlice
public import YangBounds.Lemma13Prime

@[expose] public section

/-!
# Stapleton plus one: (2), (12), (13) and the exclusion for `(d,a) ≠ (3,2)`

Package `paket-plus-eins` (`erkundung/stufe17-vorbereitung/lean/paket-plus-eins/`), outside the
project stages, not checked, no status.

Role in this package: the exclusion for `(d,a) ≠ (3,2)`, used by `PlusOneLast.lean`. Needed for the
end theorems `stapleton_plus_one_all`, `plus_one_bundle` (`PlusOneFamilySolution.lean`).

Origin: `erkundung/format-npm/lean/paket-stapleton/PlusOneExclusion.lean`. Declarations that no end
theorem needs were removed in the clean-up round; sources, plans, tasks and stage names below refer
to that origin.

Prose source: `erkundung/format-npm/chatgpt-stapleton-plus-eins.md` (S1), §4.1 and §6. Plan:
`erkundung/format-npm/opus-buendelung-stapleton-yang.md` §3.3 ("Allgemeiner Fall, (d,a) ≠ (3,2)").

Numbers (Lean names): `n = d + 1`, `p = a + 1`, `r = (n + p)·m + e`, `b = a·m`;
`h = rk H` (`Hq`), `l = rk L` (`Lq`), `j = dim G` (`Gsp`), `dim P = b + l` (`finrank_P`),
`ρ = max rk F_x` (`IsGreatest (Set.range (rkComb (Fq alg)))`), `G = ∑ γ_i F_i` a combination of
rank `ρ`, `δ = dim ∑_i F_i(ker G)` (`Lemma13Prime.sDim`), `s = dim D_R`, `k = b − s`.

## Results

* `rkComb_le_rkL`: `ρ ≤ l` (S1: `q = l − ρ ≥ 0`).
* `star_budget`, S1 (2) in doubled form: `d·ρ + 2δ + (d − 2)·l ≤ 2h`. This is
  `Lemma13Prime.lemma13Prime` with `e = d − 2` maps, unchanged (it is abstract in `U`, `Q`).
  With `l = ρ + q` it reads `h ≥ (d−1)ρ + δ + (d−2)q/2`.
* `kerG_le_commonKer`: `δ = 0` puts `ker G` into `D_R`, so `s ≥ b − ρ` (S1 (1), case `δ = 0`).
* `arith_general` and `general_exclusion` (Plan §3.3): for `d ≥ 3`, `a ≥ 2`, `(d,a) ≠ (3,2)`,
  `m ≥ d + 1` there is no algorithm with (SN1), (SN2), `QuadPolar` and `e ≤ d − 1`. The chain is
  (7w) + (8) + (2) ⇒ `ρ = d`, `δ = 0` ⇒ `s ≥ a·m − d ≥ 2` ⇒ (10) `k ≥ 2d − 1 > d ≥ k`.
  Neither (7) nor the case distinction on `j` nor the list with `C(a−1) ≤ 1` is used.
* `gen_general_exclusion`: the same for the generic point `genAlg alg` of any algorithm with
  nonzero left forms, over every field `K`: `r = (n + p)·m + e` with `e ≤ d − 1` is impossible.

No `sorry`, no own axiom, no `native_decide`.
-/

namespace YangBounds
namespace PlusOne

open Module YangN4Haupt

universe u

/-! ## Arithmetic -/

section Arith

/-- `(d, a) ≠ (3, 2)` with `d ≥ 3`, `a ≥ 2` means `(a − 1)(d − 2) ≥ 2`. -/
theorem two_le_of_ne {d a : ℕ} (hd : 3 ≤ d) (ha : 2 ≤ a) (hda : (d, a) ≠ (3, 2)) :
    2 ≤ (a - 1) * (d - 2) := by
  rcases Nat.lt_or_ge a 3 with h | h
  · have ha2 : a = 2 := by omega
    subst ha2
    have hd4 : 4 ≤ d := by
      by_contra hc
      exact hda (by rw [show d = 3 by omega])
    simp only [Nat.add_one_sub_one, one_mul]
    omega
  · calc 2 = 2 * 1 := rfl
      _ ≤ (a - 1) * (d - 2) := Nat.mul_le_mul (by omega) (by omega)

/-- **The arithmetic of Plan §3.3** (general case): (7w)+(8) in the form
`d + (a − 1)h ≤ l + (a − 1)de`, (2), `ρ ≤ l`, `ρ ≥ d`, `e ≤ d − 1` and `(a−1)(d−2) ≥ 2` give
`ρ = d` and `δ = 0`. -/
theorem arith_general (a d e ρ δ L h : ℕ) (ha : 2 ≤ a) (hd : 3 ≤ d)
    (hda : 2 ≤ (a - 1) * (d - 2)) (he : e + 1 ≤ d)
    (h78 : d + (a - 1) * h ≤ L + (a - 1) * (d * e))
    (h2 : d * ρ + 2 * δ + (d - 2) * L ≤ 2 * h) (hLρ : ρ ≤ L) (h14 : d ≤ ρ) :
    ρ = d ∧ δ = 0 := by
  obtain ⟨a, rfl⟩ : ∃ a', a = a' + 1 := ⟨a - 1, by omega⟩
  obtain ⟨d, rfl⟩ : ∃ d', d = d' + 2 := ⟨d - 2, by omega⟩
  obtain ⟨x, rfl⟩ : ∃ x, ρ = d + 2 + x := ⟨ρ - (d + 2), by omega⟩
  obtain ⟨q, rfl⟩ : ∃ q, L = d + 2 + x + q := ⟨L - (d + 2 + x), by omega⟩
  simp only [Nat.add_sub_cancel] at h78 h2 hda
  have hae : a * ((d + 2) * e) ≤ a * ((d + 2) * (d + 1)) :=
    Nat.mul_le_mul_left _ (Nat.mul_le_mul_left _ (by omega))
  have h2a := Nat.mul_le_mul_left a h2
  -- `x (2a(d+1) − 2) + 2aδ + (ad − 2) q ≤ 0`
  have key : 2 * a * (d + 1) * x + 2 * a * δ + a * d * q ≤ 2 * x + 2 * q := by nlinarith
  have hx : x = 0 := by
    by_contra hx0
    have hx1 : 1 ≤ x := Nat.one_le_iff_ne_zero.mpr hx0
    have : 2 * 2 * x ≤ 2 * a * (d + 1) * x := by
      have : 2 * 2 ≤ 2 * a * (d + 1) := by nlinarith
      exact Nat.mul_le_mul_right _ this
    have : 2 * q ≤ a * d * q := Nat.mul_le_mul_right _ hda
    omega
  subst hx
  refine ⟨rfl, ?_⟩
  have : 2 * q ≤ a * d * q := Nat.mul_le_mul_right _ hda
  have ha1 : 1 ≤ a := by nlinarith
  have : 2 * δ ≤ 2 * a * δ := by nlinarith
  omega

end Arith

/-! ## (2), (12), (13) for an algorithm -/

section Budgets

variable {K : Type u} [Field K] {d a m r : ℕ} (alg : BilinearAlgorithm K (d + 1) (a + 1) m r)

/-- `ρ ≤ l`: every combination `∑ γ_i F_i` has its image in `im L`. -/
theorem rkComb_le_rkL (γ : Fin d → K) :
    rkComb (Fq alg) γ ≤ finrank K (LinearMap.range (Lq alg)) := by
  refine Submodule.finrank_mono ?_
  rintro _ ⟨y, rfl⟩
  refine ⟨fun i => γ i • y, ?_⟩
  simp [Lq, sumMap_apply]

/-- **The star budget (2)** (S1 §4.1), doubled: `d·ρ + 2δ + (d − 2)·l ≤ 2h`, for `d ≥ 2`, a
maximal rank `ρ` and a combination `G = ∑ γ_i F_i` of rank `ρ`
(`Lemma13Prime.lemma13Prime` with `e = d − 2`). -/
theorem star_budget (hd : 2 ≤ d) {ρ : ℕ} (hρ : IsGreatest (Set.range (rkComb (Fq alg))) ρ)
    (γ : Fin d → K) (hγ : rkComb (Fq alg) γ = ρ) :
    d * ρ + 2 * Lemma13Prime.sDim (∑ i, γ i • Fq alg i) (Fq alg) +
        (d - 2) * finrank K (LinearMap.range (Lq alg)) ≤
      2 * finrank K (LinearMap.range (Hq alg)) := by
  obtain ⟨e, rfl⟩ : ∃ e, d = e + 2 := ⟨d - 2, by omega⟩
  rw [show e + 2 - 2 = e by omega]
  exact Lemma13Prime.lemma13Prime (e := e) (Fq alg) ρ hρ γ hγ

end Budgets

/-! ## The exclusion of the general case -/

section Exclusion

variable {K : Type u} [Field K] {d a m r : ℕ} (alg : BilinearAlgorithm K (d + 1) (a + 1) m r)

/-- `δ = 0` puts `ker G` into `D_R` (S1 (1) for `δ = 0`). -/
theorem kerG_le_commonKer (γ : Fin d → K)
    (hδ : Lemma13Prime.sDim (∑ i, γ i • Fq alg i) (Fq alg) = 0) :
    LinearMap.ker (∑ i, γ i • Fq alg i) ≤ commonKer alg := by
  intro y hy
  rw [mem_commonKer]
  intro i
  have hbot : (⨆ i, (LinearMap.ker (∑ i, γ i • Fq alg i)).map (Fq alg i) :
      Submodule K _) = ⊥ := Submodule.finrank_eq_zero.mp hδ
  have hmem : Fq alg i y ∈ (⨆ i, (LinearMap.ker (∑ i, γ i • Fq alg i)).map (Fq alg i) :
      Submodule K _) := (le_iSup (fun i => (LinearMap.ker (∑ i, γ i • Fq alg i)).map
        (Fq alg i)) i) ⟨y, hy, rfl⟩
  rw [hbot] at hmem
  exact (Submodule.mem_bot K).mp hmem

/-- **S1 (1) for `δ = 0`**: `s ≥ b − ρ`, i.e. `k ≤ ρ`. -/
theorem commonKer_ge_of_sDim_eq_zero (γ : Fin d → K)
    (hδ : Lemma13Prime.sDim (∑ i, γ i • Fq alg i) (Fq alg) = 0) :
    a * m ≤ finrank K (commonKer alg) + rkComb (Fq alg) γ := by
  have h := LinearMap.finrank_range_add_finrank_ker (∑ i, γ i • Fq alg i)
  rw [finrank_U] at h
  have hle := Submodule.finrank_mono (kerG_le_commonKer alg γ hδ)
  have hr : rkComb (Fq alg) γ = finrank K (LinearMap.range (∑ i, γ i • Fq alg i)) := rfl
  omega

/-- **The exclusion of the general case** (S1 §6, along Plan §3.3): for `d ≥ 3`, `a ≥ 2`,
`(d, a) ≠ (3, 2)` and `m ≥ d + 1` (i.e. `4 ≤ n ≤ m`, `p ≥ 3`, `⟨n,p⟩ ≠ ⟨4,3⟩`), no algorithm
with (SN1), (SN2) and `QuadPolar` has length `r = (n + p)·m + e` with `e ≤ d − 1`. -/
theorem general_exclusion (h1 : SN1 alg) (h2 : SN2 alg) (hQ : QuadPolar alg) (ha : 2 ≤ a)
    (hd : 3 ≤ d) (hda : (d, a) ≠ (3, 2)) (hm : d + 1 ≤ m) (e : ℕ)
    (hr : r = (d + 1 + (a + 1)) * m + e) (he : e + 1 ≤ d) : False := by
  have ham : 2 * (d + 1) ≤ a * m := Nat.mul_le_mul ha hm
  obtain ⟨ρ, hρ⟩ := exists_isGreatest_rkComb (Fq alg)
  obtain ⟨γ, hγ⟩ := hρ.1
  have h14 := lemma14 alg h1 h2 (by nlinarith) hρ
  have h78 := seven_eight alg h1 h2 (by omega) (by omega) e hr
  have h2' := star_budget alg (by omega) hρ γ hγ
  have hLρ : ρ ≤ finrank K (LinearMap.range (Lq alg)) := hγ ▸ rkComb_le_rkL alg γ
  obtain ⟨hρd, hδ⟩ := arith_general a d e ρ _ _ _ ha hd (two_le_of_ne hd ha hda) he h78 h2'
    hLρ h14
  have hs := commonKer_ge_of_sDim_eq_zero alg γ hδ
  rw [hγ, hρd] at hs
  have hk := kernel_bound alg h1 h2 hQ (by omega)
  omega

/-- **The exclusion at the generic point** (S1 §6): for every decomposition of `⟨n, p, m⟩`
with nonzero left forms over every field `K`, with `4 ≤ n ≤ m`, `p ≥ 3`,
`(n, p) ≠ (4, 3)`: the length is not `(n + p)·m + e` with `e ≤ n − 2`. -/
theorem gen_general_exclusion (hα : ∀ t, alg.alpha t ≠ 0) (ha : 2 ≤ a) (hd : 3 ≤ d)
    (hda : (d, a) ≠ (3, 2)) (hm : d + 1 ≤ m) (e : ℕ) (hr : r = (d + 1 + (a + 1)) * m + e)
    (he : e + 1 ≤ d) : False :=
  general_exclusion (genAlg alg) (genSN1 alg hα) (genSN2 alg) (quadPolar_genAlg alg) ha hd hda
    hm e hr he

end Exclusion

end PlusOne
end YangBounds

/-! ## Axiom check (output appears in the build log)

Expected for each: `[propext, Classical.choice, Quot.sound]`. -/

#print axioms YangBounds.PlusOne.two_le_of_ne
#print axioms YangBounds.PlusOne.arith_general
#print axioms YangBounds.PlusOne.rkComb_le_rkL
#print axioms YangBounds.PlusOne.star_budget
#print axioms YangBounds.PlusOne.kerG_le_commonKer
#print axioms YangBounds.PlusOne.commonKer_ge_of_sDim_eq_zero
#print axioms YangBounds.PlusOne.general_exclusion
#print axioms YangBounds.PlusOne.gen_general_exclusion
