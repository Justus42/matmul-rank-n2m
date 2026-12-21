module

public import YangBounds.RBBridge

@[expose] public section

/-! # (L): a relation among the rank-two terms of a tight algorithm meets six lines

Außerhalb der Stufen, ungeprüft, kein Status.

Prose source: `erkundung/a10-a12/fable-beweisarchitektur.md`, §5, Lemma R2 (L) (there taken over
from Astra §4 with the quadric argument on the four-line figure), §2 (Satz 1′ (T2)).

**Abstract part (`six_le_lines`).** Terms `t : Ω` with frames `fr t` and right values
`R t c ∈ X` (`X` a vector space over `ZMod 2`). A *test form* is a map
`b : Fin 8 → X →+ ZMod 2`, additive in the point (`b (P ^^^ Q) = b P + b Q`). Assume a family
`𝓑` of test forms with

* (diag) `b (fr t c) (R t c) = 0` for all `t, c` (the path values `ℓ_c ρ_cᵀ` lie in `V₀`);
* (indep) for every finite set `S` of terms: if `Σ_{t ∈ S} b (fr t 0) (R t 1) = 0` for every
  `b ∈ 𝓑`, then `S = ∅` (the classes `[t] ∈ E/V₀` are linearly independent, (T2)).

Then every nonempty relation `T` meets at least six lines.

The proof replaces the quadric argument by two *test maps* `ψ : Fin 8 → Fin 8`. For a relation
`T`, `Σ_{t ∈ T} Σ_c b (ψ (fr t c)) (R t c) = 0`, because the terms with `fr t c = P` sum to zero
(`sum_test_eq_zero`). For a single term the inner sum is `e · b (fr t 0) (R t 1)` with `e ∈ F₂`
as soon as a finite condition on the frame holds (`Good`, `term_test`). If two lines `n₁, n₂` are
missed, the test map `P₀ ↦ U` (`P₀` the meet, `U` another point of the third line `M` through
`P₀`) shows that `T` misses `M` as well; then the test map `psiB P₀` (a table, found by solving
the linear conditions with a short program) shows `T = ∅`. All facts about the Fano plane are
checked by `decide +kernel`.

**Concrete part (`six_le_lines_of_tight`).** For an algorithm over `ZMod 2` with independent
products and `|Ω| + r ≤ 6m` (tight), the forms `(P, w) ↦ Qf N (P, w)` with `N ⊥ V₀` satisfy
(diag) and (indep): `ν` maps `V₀^⊥` injectively into `F₂^{Ω′}`, tightness gives equal dimension,
so `ν` is onto. Consequences: (L) at `m = 10` for every algorithm of length 49 (`ten_lines`), and
at `m = 11` for every algorithm of length 54 with twelve rank-two terms (`eleven_lines`). -/

namespace YangBounds.A10

open Finset Module

/-! ## Test forms and test maps -/

section Abstract

/-- A test form: biadditive, the point argument additive for `^^^`. -/
structure TestForm (X : Type*) [AddCommGroup X] where
  /-- The form. -/
  f : Fin 8 → X →+ ZMod 2
  /-- Additivity in the point. -/
  xor : ∀ P Q w, f (P ^^^ Q) w = f P w + f Q w

/-- `y` lies on the line of the frame `f`, or `y = 0`. -/
def InLine (f : Fin 3 → Fin 8) (y : Fin 8) : Prop := y = 0 ∨ y = f 0 ∨ y = f 1 ∨ y = f 2

instance (f : Fin 3 → Fin 8) : DecidablePred (InLine f) := fun y => by
  unfold InLine; infer_instance

/-- The value of `b (y, ρ₀) / κ` for `y` on the line. -/
def v0 (f : Fin 3 → Fin 8) (y : Fin 8) : ZMod 2 := if y = f 1 ∨ y = f 2 then 1 else 0

/-- The value of `b (z, ρ₁) / κ` for `z` on the line. -/
def v1 (f : Fin 3 → Fin 8) (z : Fin 8) : ZMod 2 := if z = f 0 ∨ z = f 2 then 1 else 0

/-- The finite condition on a frame under which the test map `ψ` sees `e` times the class. -/
def Good (ψ : Fin 8 → Fin 8) (e : ZMod 2) (f : Fin 3 → Fin 8) : Prop :=
  InLine f (ψ (f 0) ^^^ ψ (f 2)) ∧ InLine f (ψ (f 1) ^^^ ψ (f 2)) ∧
    v0 f (ψ (f 0) ^^^ ψ (f 2)) + v1 f (ψ (f 1) ^^^ ψ (f 2)) = e

instance (ψ : Fin 8 → Fin 8) (e : ZMod 2) (f : Fin 3 → Fin 8) : Decidable (Good ψ e f) := by
  unfold Good; infer_instance

/-- First test map: `P₀ ↦ U`, everything else `↦ 0`. -/
def psiA (P0 U : Fin 8) (P : Fin 8) : Fin 8 := if P = P0 then U else 0

/-- Second test map, one row per point `P₀` (the lines of `T` avoid `P₀`). -/
def psiB : Fin 8 → Fin 8 → Fin 8 :=
  ![![0, 0, 0, 0, 0, 0, 0, 0], ![0, 0, 0, 4, 0, 2, 4, 0], ![0, 0, 0, 4, 0, 4, 1, 0],
    ![0, 0, 4, 0, 0, 4, 0, 6], ![0, 0, 0, 2, 0, 2, 1, 0], ![0, 0, 0, 2, 2, 0, 0, 6],
    ![0, 0, 0, 2, 1, 0, 0, 2], ![0, 0, 0, 2, 0, 4, 4, 0]]

/-- The frame with points `a, b, a + b`. -/
def fr3 (a b : Fin 8) : Fin 3 → Fin 8 := ![a, b, a ^^^ b]

theorem eq_fr3 {f : Fin 3 → Fin 8} (hf : Valid f) : f = fr3 (f 0) (f 1) := by
  funext c
  fin_cases c
  · rfl
  · rfl
  · exact hf.2.2.2

set_option maxRecDepth 100000 in
/-- The meet of two lines and the third line through it. -/
theorem meet_lines : ∀ n₁ n₂ n : Fin 7, n₁ ≠ n₂ → OnL n (Qtab n₁ n₂) →
    n = n₁ ∨ n = n₂ ∨ n = Mtab n₁ n₂ := by
  decide +kernel

set_option maxRecDepth 100000 in
/-- **Fano fact A**: the first test map on the lines other than `n₁, n₂`. -/
theorem good_A : ∀ n₁ n₂ : Fin 7, n₁ ≠ n₂ → ∀ a b : Fin 8, Valid (fr3 a b) →
    lineOf (fr3 a b) ≠ n₁ → lineOf (fr3 a b) ≠ n₂ →
    Good (psiA (Qtab n₁ n₂) (Utab n₁ n₂)) (if lineOf (fr3 a b) = Mtab n₁ n₂ then 1 else 0)
      (fr3 a b) := by
  decide +kernel

set_option maxRecDepth 100000 in
/-- **Fano fact B**: the second test map on the four lines that avoid `P₀`. -/
theorem good_B : ∀ P0 a b : Fin 8, P0 ≠ 0 → Valid (fr3 a b) → ¬OnL (lineOf (fr3 a b)) P0 →
    Good (psiB P0) 1 (fr3 a b) := by
  decide +kernel

theorem qtab_ne_zero : ∀ n₁ n₂ : Fin 7, n₁ ≠ n₂ → Qtab n₁ n₂ ≠ 0 := by decide +kernel

variable {X : Type*} [AddCommGroup X] [Module (ZMod 2) X]

omit [Module (ZMod 2) X] in
theorem TestForm.zero_left (b : TestForm X) (w : X) : b.f 0 w = 0 := by
  have h := b.xor 0 0 w
  have e : (0 : Fin 8) ^^^ 0 = 0 := rfl
  rw [e] at h
  have key : ∀ x : ZMod 2, x = x + x → x = 0 := by decide
  exact key _ h

theorem zmod_add_self (x : ZMod 2) : x + x = 0 := by revert x; decide

variable {Ω : Type*} [DecidableEq Ω] {fr : Ω → Fin 3 → Fin 8} {R : Ω → Fin 3 → X}

/-- **One term**: under `Good ψ e (fr t)`, the test map sees `e` times the class of `t`. -/
theorem term_test (b : TestForm X) (hv : ∀ t, Valid (fr t))
    (hRsum : ∀ t, R t 0 + R t 1 + R t 2 = 0) (hdiag : ∀ t c, b.f (fr t c) (R t c) = 0)
    (ψ : Fin 8 → Fin 8) (e : ZMod 2) (t : Ω) (hg : Good ψ e (fr t)) :
    ∑ c, b.f (ψ (fr t c)) (R t c) = e * b.f (fr t 0) (R t 1) := by
  obtain ⟨h0n, h1n, h01, h2⟩ := hv t
  have h02 : fr t 0 ≠ fr t 2 := fun h => by
    have := valid_inj _ (hv t) 0 2 h; exact absurd this (by decide)
  have h12 : fr t 1 ≠ fr t 2 := fun h => by
    have := valid_inj _ (hv t) 1 2 h; exact absurd this (by decide)
  have hR2 := R_two hRsum t
  set κ := b.f (fr t 0) (R t 1) with hκ
  have d0 := hdiag t 0
  have d1 := hdiag t 1
  have d2 := hdiag t 2
  rw [h2, hR2, b.xor, map_add, map_add] at d2
  -- `b (P₁, ρ₀) = κ`
  have k10 : b.f (fr t 1) (R t 0) = κ := by
    have : b.f (fr t 0) (R t 0) + κ + (b.f (fr t 1) (R t 0) + b.f (fr t 1) (R t 1)) = 0 := d2
    rw [d0, d1] at this
    have e2 : ∀ x y : ZMod 2, 0 + x + (y + 0) = 0 → y = x := by decide
    exact e2 _ _ this
  have ev0 : ∀ y, InLine (fr t) y → b.f y (R t 0) = v0 (fr t) y * κ := by
    intro y hy
    rcases hy with rfl | rfl | rfl | rfl
    · rw [TestForm.zero_left]
      simp [v0, (hv t).1, (hv t).2.1, Ne.symm h0n, Ne.symm h1n, valid_ne_zero _ (hv t) 2,
        (valid_ne_zero _ (hv t) 2).symm]
    · rw [d0]; simp [v0, h01, h02]
    · rw [k10]; simp [v0]
    · have e2 : b.f (fr t 2) (R t 0) = κ := by rw [h2, b.xor, d0, k10, zero_add]
      rw [e2]; simp [v0]
  have ev1 : ∀ z, InLine (fr t) z → b.f z (R t 1) = v1 (fr t) z * κ := by
    intro z hz
    rcases hz with rfl | rfl | rfl | rfl
    · rw [TestForm.zero_left]
      simp [v1, Ne.symm h0n, (valid_ne_zero _ (hv t) 2).symm]
    · simp [v1, κ]
    · rw [d1]; simp [v1, Ne.symm h01, h12]
    · have e2 : b.f (fr t 2) (R t 1) = κ := by rw [h2, b.xor, d1, add_zero]
      rw [e2]; simp [v1]
  obtain ⟨hy, hz, he⟩ := hg
  rw [Fin.sum_univ_three, hR2, map_add]
  calc b.f (ψ (fr t 0)) (R t 0) + b.f (ψ (fr t 1)) (R t 1) +
        (b.f (ψ (fr t 2)) (R t 0) + b.f (ψ (fr t 2)) (R t 1))
      = b.f (ψ (fr t 0) ^^^ ψ (fr t 2)) (R t 0) + b.f (ψ (fr t 1) ^^^ ψ (fr t 2)) (R t 1) := by
        rw [b.xor, b.xor]; ring
    _ = e * κ := by rw [ev0 _ hy, ev1 _ hz, ← he]; ring

/-- **A relation**: the test sum vanishes, whatever the test map. -/
theorem sum_test_eq_zero (b : TestForm X) {T : Finset Ω} (hT : IsRel fr R T)
    (ψ : Fin 8 → Fin 8) : ∑ t ∈ T, ∑ c, b.f (ψ (fr t c)) (R t c) = 0 := by
  rw [Finset.sum_comm]
  refine Finset.sum_eq_zero fun c _ => ?_
  rw [← Finset.sum_fiberwise T (fun t => fr t c)]
  refine Finset.sum_eq_zero fun P _ => ?_
  have e : ∑ t ∈ T with fr t c = P, b.f (ψ (fr t c)) (R t c) =
      ∑ t ∈ T with fr t c = P, b.f (ψ P) (R t c) := by
    refine Finset.sum_congr rfl fun t ht => ?_
    rw [(Finset.mem_filter.mp ht).2]
  rw [e, ← map_sum]
  have := hT P c
  rw [this, map_zero]

/-- Weighted form of the two previous lemmas. -/
theorem weighted_zero (b : TestForm X) (hv : ∀ t, Valid (fr t))
    (hRsum : ∀ t, R t 0 + R t 1 + R t 2 = 0) (hdiag : ∀ t c, b.f (fr t c) (R t c) = 0)
    {T : Finset Ω} (hT : IsRel fr R T) (ψ : Fin 8 → Fin 8) (e : Ω → ZMod 2)
    (hg : ∀ t ∈ T, Good ψ (e t) (fr t)) :
    ∑ t ∈ T, e t * b.f (fr t 0) (R t 1) = 0 := by
  rw [← sum_test_eq_zero b hT ψ]
  exact Finset.sum_congr rfl fun t ht => (term_test b hv hRsum hdiag ψ (e t) t (hg t ht)).symm

/-- **(L), abstract form.** -/
theorem six_le_lines (𝓑 : Set (TestForm X)) (hv : ∀ t, Valid (fr t))
    (hRsum : ∀ t, R t 0 + R t 1 + R t 2 = 0)
    (hdiag : ∀ b ∈ 𝓑, ∀ t c, b.f (fr t c) (R t c) = 0)
    (hind : ∀ S : Finset Ω, (∀ b ∈ 𝓑, ∑ t ∈ S, b.f (fr t 0) (R t 1) = 0) → S = ∅)
    {T : Finset Ω} (hT : IsRel fr R T) (hne : T.Nonempty) : 6 ≤ (lines fr T).card := by
  by_contra hlt
  push Not at hlt
  -- two missed lines
  have hc : 1 < (univ \ lines fr T).card := by
    rw [Finset.card_sdiff_of_subset (Finset.subset_univ _), Finset.card_univ, Fintype.card_fin]
    omega
  obtain ⟨n₁, hn₁, n₂, hn₂, h12⟩ := Finset.one_lt_card.mp hc
  simp only [Finset.mem_sdiff, Finset.mem_univ, true_and] at hn₁ hn₂
  have hoff : ∀ t ∈ T, lineOf (fr t) ≠ n₁ ∧ lineOf (fr t) ≠ n₂ := by
    intro t ht
    constructor
    · intro h; exact hn₁ (Finset.mem_image.mpr ⟨t, ht, h⟩)
    · intro h; exact hn₂ (Finset.mem_image.mpr ⟨t, ht, h⟩)
  -- step A: the third line through the meet is missed
  have hM : ∀ t ∈ T, lineOf (fr t) ≠ Mtab n₁ n₂ := by
    have hS : T.filter (fun t => lineOf (fr t) = Mtab n₁ n₂) = ∅ := by
      apply hind
      intro b hb
      have hw := weighted_zero b hv hRsum (hdiag b hb) hT (psiA (Qtab n₁ n₂) (Utab n₁ n₂))
        (fun t => if lineOf (fr t) = Mtab n₁ n₂ then 1 else 0) (fun t ht => by
          have := good_A n₁ n₂ h12 (fr t 0) (fr t 1) (by rw [← eq_fr3 (hv t)]; exact hv t)
            (by rw [← eq_fr3 (hv t)]; exact (hoff t ht).1)
            (by rw [← eq_fr3 (hv t)]; exact (hoff t ht).2)
          rw [← eq_fr3 (hv t)] at this
          exact this)
      rw [Finset.sum_filter]
      refine Eq.trans ?_ hw
      refine Finset.sum_congr rfl fun t _ => ?_
      split_ifs <;> simp
    intro t ht h
    have : t ∈ T.filter (fun t => lineOf (fr t) = Mtab n₁ n₂) := Finset.mem_filter.mpr ⟨ht, h⟩
    rw [hS] at this
    simp at this
  -- step B: all lines of `T` avoid the meet, so `T = ∅`
  have hP0 := qtab_ne_zero n₁ n₂ h12
  have hT0 : T = ∅ := by
    apply hind
    intro b hb
    have hw := weighted_zero b hv hRsum (hdiag b hb) hT (psiB (Qtab n₁ n₂)) (fun _ => 1)
      (fun t ht => by
        have hnot : ¬OnL (lineOf (fr t)) (Qtab n₁ n₂) := by
          intro hon
          rcases meet_lines n₁ n₂ _ h12 hon with h | h | h
          · exact (hoff t ht).1 h
          · exact (hoff t ht).2 h
          · exact hM t ht h
        have := good_B (Qtab n₁ n₂) (fr t 0) (fr t 1) hP0
          (by rw [← eq_fr3 (hv t)]; exact hv t) (by rw [← eq_fr3 (hv t)]; exact hnot)
        rw [← eq_fr3 (hv t)] at this
        exact this)
    simpa using hw
  rw [hT0] at hne
  exact Finset.not_nonempty_empty hne

end Abstract

/-! ## The concrete test forms `N ⊥ V₀` -/

/-- Coordinates of a point of the encoded Fano plane. -/
def decode : Fin 8 → Fin 3 → ZMod 2 :=
  ![![0, 0, 0], ![1, 0, 0], ![0, 1, 0], ![1, 1, 0], ![0, 0, 1], ![1, 0, 1], ![0, 1, 1],
    ![1, 1, 1]]

set_option maxRecDepth 100000 in
theorem decode_encode : ∀ v : Fin 3 → ZMod 2, decode (encode v) = v := by decide +kernel

set_option maxRecDepth 100000 in
theorem decode_xor : ∀ P Q : Fin 8, decode (P ^^^ Q) = decode P + decode Q := by decide +kernel

section Concrete

variable {m r : ℕ} (alg : BilinearAlgorithm (ZMod 2) 3 2 m r)

/-- The test form of `N`: `(P, w) ↦ decode(P)ᵀ N w`. -/
def testOf (N : E m) : TestForm (Fin m → ZMod 2) where
  f P := { toFun := fun w => Qf N (decode P) w
           map_zero' := Qf_zero_right N _
           map_add' := fun w w' => Qf_add_right N _ w w' }
  xor P Q w := by
    simp only [AddMonoidHom.coe_mk, ZeroHom.coe_mk]
    rw [decode_xor, Qf_add_left]

/-- The test forms of `V₀^⊥`. -/
def testSet : Set (TestForm (Fin m → ZMod 2)) :=
  {b | ∃ N ∈ LinearMap.ker (Gm alg).mulVecLin, b = testOf N}

theorem qf_perp {N : E m} (hN : N ∈ LinearMap.ker (Gm alg).mulVecLin) (t : Fin r) (c : Fin 3) :
    Qf N (leftVal alg t c) (rightVal alg t c) = 0 := by
  have := congrFun (LinearMap.mem_ker.mp hN) (t, c)
  simpa [Matrix.mulVecLin_apply, Matrix.mulVec, dotProduct, Gm, pv, Qf] using this

theorem testSet_diag : ∀ b ∈ testSet alg, ∀ (t : OmegaT alg) c,
    b.f (frameOf alg t c) (rval alg t c) = 0 := by
  rintro b ⟨N, hN, rfl⟩ t c
  simp only [testOf, AddMonoidHom.coe_mk, ZeroHom.coe_mk, frameOf, rval, decode_encode]
  exact qf_perp alg hN t.1 c

/-- **(T2)**: in the tight case `ν : V₀^⊥ → F₂^{Ω′}` is onto, so the classes are independent. -/
theorem testSet_indep (hI : IndepProducts alg) (h : Fintype.card (OmegaT alg) + r ≤ 6 * m) :
    ∀ S : Finset (OmegaT alg),
      (∀ b ∈ testSet alg, ∑ t ∈ S, b.f (frameOf alg t 0) (rval alg t 1) = 0) → S = ∅ := by
  intro S hS
  -- dimensions
  have hY := card_le_card_Omega_add alg
  have h0 := card_Y_add_finrank_D_le alg hI 0
  have h1 := card_Y_add_finrank_D_le alg hI 1
  have h2 := card_Y_add_finrank_D_le alg hI 2
  have hV := finrank_V_add_le alg
  have hV0 := finrank_V0_le alg
  have hp := finrank_perp_add alg
  have hΩ := card_OmegaT alg
  have hsub := Finset.card_le_card (omega'_subset alg)
  have hdim : (Omega' alg).card ≤ finrank (ZMod 2) (LinearMap.ker (Gm alg).mulVecLin) := by
    omega
  have hc := count_le alg hI
  have heq := Finset.eq_of_subset_of_card_le (omega'_subset alg) (by omega)
  have hmem : ∀ t : OmegaT alg, t.1 ∈ Omega' alg := by
    intro t
    rw [heq]
    simpa using t.2
  -- `ν` restricted to `V₀^⊥` and to `Ω′`
  let Rr : (Fin r → ZMod 2) →ₗ[ZMod 2] (Omega' alg → ZMod 2) :=
    LinearMap.funLeft (ZMod 2) (ZMod 2) Subtype.val
  let φ := (Rr.comp (nuMap alg)).domRestrict (LinearMap.ker (Gm alg).mulVecLin)
  have hinj : Function.Injective φ := by
    rw [← LinearMap.ker_eq_bot, LinearMap.ker_eq_bot']
    intro N hN
    have h0 : nuMap alg N.1 = 0 := by
      funext t
      by_cases ht : t ∈ Omega' alg
      · have := congrFun hN ⟨t, ht⟩
        simpa [φ, Rr, LinearMap.funLeft_apply] using this
      · exact nuMap_eq_zero_off alg N.1 N.2 t ht
    exact Subtype.ext (nuMap_injective alg (by simp [h0]))
  have hfr : finrank (ZMod 2) (LinearMap.ker (Gm alg).mulVecLin) =
      finrank (ZMod 2) (Omega' alg → ZMod 2) := by
    rw [Module.finrank_fintype_fun_eq_card, Fintype.card_coe]
    exact le_antisymm (finrank_perp_le alg) hdim
  have hsurj : Function.Surjective φ :=
    (LinearMap.injective_iff_surjective_of_finrank_eq_finrank hfr).mp hinj
  by_contra hne
  obtain ⟨t₀, ht₀⟩ := Finset.nonempty_iff_ne_empty.mpr hne
  obtain ⟨N, hN⟩ := hsurj (Pi.single ⟨t₀.1, hmem t₀⟩ 1)
  have hsum := hS (testOf N.1) ⟨N.1, N.2, rfl⟩
  have hval : ∀ t : OmegaT alg, (testOf N.1).f (frameOf alg t 0) (rval alg t 1) =
      if t = t₀ then 1 else 0 := by
    intro t
    have e1 : (testOf N.1).f (frameOf alg t 0) (rval alg t 1) = nuMap alg N.1 t.1 := by
      simp only [testOf, AddMonoidHom.coe_mk, ZeroHom.coe_mk, frameOf, rval, decode_encode]
      rw [nuMap_apply]
      rfl
    have e2 : nuMap alg N.1 t.1 = φ N ⟨t.1, hmem t⟩ := by
      simp [φ, Rr, LinearMap.funLeft_apply]
    rw [e1, e2, hN]
    by_cases ht : t = t₀
    · subst ht; simp
    · have : (⟨t.1, hmem t⟩ : Omega' alg) ≠ ⟨t₀.1, hmem t₀⟩ := by
        intro h
        apply ht
        have h' : t.1 = t₀.1 := congrArg (fun x : (Omega' alg) => (x : Fin r)) h
        rcases t with ⟨t, htt⟩
        rcases t₀ with ⟨t₀, htt₀⟩
        simp only at h'
        subst h'
        rfl
      simp [this, ht]
  rw [Finset.sum_congr rfl fun t _ => hval t, Finset.sum_ite_eq' S t₀] at hsum
  simp [ht₀] at hsum

/-- **(L) for tight algorithms**: every nonempty relation among the rank-two terms of an
algorithm with independent products and `|Ω| + r ≤ 6m` meets at least six lines. -/
theorem six_le_lines_of_tight (hI : IndepProducts alg)
    (h : Fintype.card (OmegaT alg) + r ≤ 6 * m) {T : Finset (OmegaT alg)}
    (hT : IsRel (frameOf alg) (rval alg) T) (hne : T.Nonempty) :
    6 ≤ (lines (frameOf alg) T).card :=
  six_le_lines (testSet alg) (frame_valid alg) (rightVal_sum alg) (testSet_diag alg)
    (testSet_indep alg hI h) hT hne

end Concrete

/-- **(L) at `m = 10`**: the first part of `RestA10` for every algorithm of length 49. -/
theorem ten_lines (alg : BilinearAlgorithm (ZMod 2) 3 2 10 49) :
    ∀ T, IsMinRel (frameOf alg) (rval alg) T → 6 ≤ (lines (frameOf alg) T).card := by
  intro T hT
  have hI := indepProducts_of_le alg ten_rank_ge_49
  have h11 := (ten_omega_rval alg).1
  exact six_le_lines_of_tight alg hI (by omega) hT.1 hT.2.1

/-- **(L) at `m = 11`** for the algorithms of length 54 with twelve rank-two terms (profile
`A₁₁`, see `eleven_omega_rval`). -/
theorem eleven_lines (alg : BilinearAlgorithm (ZMod 2) 3 2 11 54)
    (h12 : Fintype.card (OmegaT alg) = 12) :
    ∀ T, IsMinRel (frameOf alg) (rval alg) T → 6 ≤ (lines (frameOf alg) T).card := by
  intro T hT
  have hI := indepProducts_of_le alg Slope.Binary.binary_eleven_rank_ge_54
  exact six_le_lines_of_tight alg hI (by omega) hT.1 hT.2.1

/-- The two parts of `RestA10` left after (L). -/
def RestA10' {m r : ℕ} (alg : BilinearAlgorithm (ZMod 2) 3 2 m r) : Prop :=
  PointS1 (frameOf alg) (rval alg) ∧
    ∃ T₁ T₂ : Finset (OmegaT alg), IsRel (frameOf alg) (rval alg) T₁ ∧
      IsRel (frameOf alg) (rval alg) T₂ ∧ T₁.Nonempty ∧ T₂.Nonempty ∧ T₁ ≠ T₂

theorem restA10_iff (alg : BilinearAlgorithm (ZMod 2) 3 2 10 49) :
    RestA10 alg ↔ RestA10' alg :=
  ⟨fun ⟨_, h⟩ => h, fun h => ⟨ten_lines alg, h⟩⟩

/-- **Reduction at `m = 10`**: `PointS1` and two different nonempty relations for every
algorithm of length 49 give `50 ≤ R_{F₂}(⟨3,2,10⟩)`. -/
theorem ten_rank_of_rest' (hRest : ∀ alg : BilinearAlgorithm (ZMod 2) 3 2 10 49, RestA10' alg) :
    50 ≤ tensorRank (ZMod 2) 3 2 10 :=
  ten_rank_of_rest fun alg => (restA10_iff alg).mpr (hRest alg)

/-- **Reduction at `m = 11`**: the exclusion of `E₁₁` and the two remaining parts for every
algorithm of length 54 give `55 ≤ R_{F₂}(⟨3,2,11⟩)`. -/
theorem eleven_rank_of_rest' (hE : Slope.Binary.NoProfile11 (ZMod 2) Slope.Binary.profileE11)
    (hRest : ∀ alg : BilinearAlgorithm (ZMod 2) 3 2 11 54, RestA10' alg) :
    55 ≤ tensorRank (ZMod 2) 3 2 11 := by
  refine eleven_rank_of_rest hE fun alg => ?_
  refine ⟨?_, hRest alg⟩
  rcases eleven_omega_rval alg with ⟨h1, -⟩ | ⟨alg', M, hb, hm, hs, hf, hP⟩
  · exact eleven_lines alg h1
  · exact absurd hP (hE alg' M hb hm hs hf)

end YangBounds.A10
