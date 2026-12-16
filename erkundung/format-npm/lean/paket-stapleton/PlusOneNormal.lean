module
-- Außerhalb der Stufen, ungeprüft, kein Status.

public import YangBounds.PlusOneFrame

@[expose] public section

/-!
# Stapleton plus one, stage E1: strong normalisation with `p = a + 1` inner rows

Exploration package `erkundung/format-npm/lean/paket-stapleton/`, outside the project stages,
not checked, no status. Prose source: `erkundung/format-npm/chatgpt-stapleton-plus-eins.md`
(S1), §3 (SN).

This file is a copy of section `Lemma6` of `lean/YangBounds/YangN4Haupt.lean` (Yang's Lemma 6,
`exists_normalized`), with `Fin 2` replaced by `Fin (a + 1)` throughout (the inner dimension),
the variables `Var d` replaced by `Var d a` and `YangN3Teil2.exists_vecMul_ne_zero` copied with
`Fin (a + 1)` (`exists_vecMul_ne_zero'`). The reductions R2 (`removeZeroAlpha`) and R3
(`changeBasis`) and the polynomial-function infrastructure of `YangN3Teil2` are already stated
for every inner dimension and are used unchanged. No other change of the proofs.

Result: `exists_normalized`: over an infinite field, every algorithm of `⟨d+1, a+1, m⟩` of length
`r` gives one of length `r' ≤ r` with (SN1) and (SN2) of `PlusOneFrame.lean`.

Relation to S1: S1 works at the generic point `P₀ = (1, z_1, …, z_a)` over `K(z)`; here, as in
Yang's file, a generic change of basis in the inner and the left dimension over an infinite field
gives (SN) for the constant points `e₀, …, e_d`. The generic point with `a` derivatives (S1 (9))
belongs to stage E3 and is not in this file.
-/

namespace YangBounds
namespace PlusOne

open Module

universe u

theorem exists_vecMul_ne_zero' {K : Type u} [Field K] {a m : ℕ}
    {w : Matrix (Fin (a + 1)) (Fin m) K} (hw : w ≠ 0) :
    ∃ p : Fin (a + 1) → K, Matrix.vecMul p w ≠ 0 := by
  obtain ⟨j, l, hjl⟩ : ∃ j l, w j l ≠ 0 := by
    by_contra h
    push Not at h
    exact hw (Matrix.ext h)
  refine ⟨YangN3Teil2.basisVec j, fun h => hjl ?_⟩
  have := congrFun h l
  simpa [Matrix.vecMul, dotProduct, YangN3Teil2.basisVec] using this

section Lemma6

open Matrix

open YangN3Teil2 (IsPolyFun IsNonzeroPolyFun outer basisVec outer_apply outer_add_left
  outer_smul_left outer_add_right outer_smul_right outer_mul sum_smul_outer outer_basisVec
  mul_unitMatrix_mul linearForm_eq_zero_of_unitMatrix changeBasis
  changeBasis_alpha_apply changeBasis_beta_apply removeZeroAlpha removeZeroAlpha_alpha_ne_zero
  removeZeroAlpha_length_le)

variable {K : Type u} [Field K] {d a m r : ℕ}

theorem fv_apply_apply (alg : BilinearAlgorithm K (d + 1) (a + 1) m r) (i : Fin (d + 1))
    (x : Matrix (Fin (a + 1)) (Fin m) K) (k : Fin r) :
    fv alg i x k = alg.alpha k (unitMatrix i 0) * alg.beta k x := rfl

/-- `α(u p) = ∑ₐ u_a α(e_a p)`. -/
theorem linearForm_outer_eq_sum' {a b : ℕ} (φ : Matrix (Fin a) (Fin b) K →ₗ[K] K)
    (u : Fin a → K) (p : Fin b → K) :
    φ (outer u p) = ∑ x, u x * φ (outer (basisVec x) p) := by
  let F : (Fin a → K) →ₗ[K] K :=
    { toFun := fun u => φ (outer u p)
      map_add' := fun u v => by simp [outer_add_left]
      map_smul' := fun c u => by simp [outer_smul_left] }
  have hF : φ (outer u p) = F u := rfl
  rw [hF, F.pi_apply_eq_sum_univ u]
  rfl

variable (alg : BilinearAlgorithm K (d + 1) (a + 1) m r)

/-- The support `{k : ℬ(w)_k ≠ 0}`. -/
noncomputable def supp (w : Matrix (Fin (a + 1)) (Fin m) K) : Finset (Fin r) := by
  classical
  exact Finset.univ.filter fun k => alg.beta k w ≠ 0

/-- `a ↦ D(a p) ℬ(w)` from `K^{d+1}` to `K^r`. -/
def lmap (p : Fin (a + 1) → K) (w : Matrix (Fin (a + 1)) (Fin m) K) :
    (Fin (d + 1) → K) →ₗ[K] (Fin r → K) where
  toFun a k := alg.alpha k (outer a p) * alg.beta k w
  map_add' a b := by ext k; simp [outer_add_left, add_mul]
  map_smul' c a := by ext k; simp [outer_smul_left, mul_assoc]

@[simp] theorem lmap_apply (p : Fin (a + 1) → K) (w : Matrix (Fin (a + 1)) (Fin m) K)
    (a : Fin (d + 1) → K) (k : Fin r) :
    lmap alg p w a k = alg.alpha k (outer a p) * alg.beta k w := rfl

theorem lmap_add_left (p q : Fin (a + 1) → K) (w : Matrix (Fin (a + 1)) (Fin m) K) :
    lmap alg (p + q) w = lmap alg p w + lmap alg q w := by
  ext a k; simp [outer_add_right, add_mul]

theorem lmap_smul_left (c : K) (p : Fin (a + 1) → K) (w : Matrix (Fin (a + 1)) (Fin m) K) :
    lmap alg (c • p) w = c • lmap alg p w := by
  ext a k; simp [outer_smul_right, mul_assoc]

theorem lmap_injective {p : Fin (a + 1) → K} {w : Matrix (Fin (a + 1)) (Fin m) K} (hpw : p ᵥ* w ≠ 0) :
    Function.Injective (lmap alg p w) := by
  rw [← LinearMap.ker_eq_bot, LinearMap.ker_eq_bot']
  intro a ha
  have h1 : outer a p * w = 0 := by
    rw [alg.correct]
    apply Finset.sum_eq_zero
    intro k _
    have hk : alg.alpha k (outer a p) * alg.beta k w = 0 := congrFun ha k
    simp [hk]
  rw [outer_mul] at h1
  obtain ⟨l, hl⟩ : ∃ l, (p ᵥ* w) l ≠ 0 := by
    by_contra h
    push Not at h
    exact hpw (funext h)
  funext i
  have hi : a i * (p ᵥ* w) l = 0 := by
    simpa only [outer_apply, Matrix.zero_apply] using congrFun (congrFun h1 i) l
  exact (mul_eq_zero.mp hi).resolve_right hl

theorem lmap_injective_of_supp {p : Fin (a + 1) → K} {w w' : Matrix (Fin (a + 1)) (Fin m) K}
    (h : supp alg w = supp alg w') (hinj : Function.Injective (lmap alg p w)) :
    Function.Injective (lmap alg p w') := by
  classical
  have h' : ∀ k, alg.beta k w = 0 ↔ alg.beta k w' = 0 := by
    intro k
    have hk := Finset.ext_iff.mp h k
    simp only [supp, Finset.mem_filter, Finset.mem_univ, true_and] at hk
    exact not_iff_not.mp hk
  rw [← LinearMap.ker_eq_bot, LinearMap.ker_eq_bot'] at hinj ⊢
  intro a ha
  apply hinj a
  funext k
  have hk : alg.alpha k (outer a p) * alg.beta k w' = 0 := congrFun ha k
  simp only [lmap_apply, Pi.zero_apply, mul_eq_zero] at hk ⊢
  rcases hk with hk | hk
  · exact Or.inl hk
  · exact Or.inr ((h' k).mpr hk)

/-- The variables of the generic basis change: entries of `S` and `T`. -/
abbrev Var (d a : ℕ) := (Fin (d + 1) × Fin (d + 1)) ⊕ (Fin (a + 1) × Fin (a + 1))

def matS (x : Var d a → K) : Matrix (Fin (d + 1)) (Fin (d + 1)) K :=
  Matrix.of fun i j => x (Sum.inl (i, j))

def matT (x : Var d a → K) : Matrix (Fin (a + 1)) (Fin (a + 1)) K := Matrix.of fun i j => x (Sum.inr (i, j))

def colS (x : Var d a → K) : Fin (d + 1) → K := fun a => x (Sum.inl (a, 0))

def rowT (x : Var d a → K) : Fin (a + 1) → K := fun j => x (Sum.inr (0, j))

theorem rowT_add (x y : Var d a → K) : rowT (x + y) = rowT x + rowT y := rfl

theorem rowT_smul (c : K) (x : Var d a → K) : rowT (c • x) = c • rowT x := rfl

theorem exists_suppPoly [Infinite K] (sp : Finset (Fin r)) :
    ∃ φ : (Var d a → K) → K, IsNonzeroPolyFun φ ∧ ∀ x, φ x ≠ 0 →
      ∀ w : Matrix (Fin (a + 1)) (Fin m) K, w ≠ 0 → supp alg w = sp →
        Function.Injective (lmap alg (rowT x) w) := by
  classical
  by_cases hex : ∃ w : Matrix (Fin (a + 1)) (Fin m) K, w ≠ 0 ∧ supp alg w = sp
  · obtain ⟨w0, hw0, hs0⟩ := hex
    obtain ⟨p0, hp0⟩ := exists_vecMul_ne_zero' hw0
    have hinj0 := lmap_injective alg hp0
    obtain ⟨G, hG⟩ := LinearMap.exists_leftInverse_of_injective (lmap alg p0 w0)
      (LinearMap.ker_eq_bot.mpr hinj0)
    have hdet : ∀ x : Var d a → K, LinearMap.det (G ∘ₗ lmap alg (rowT x) w0) =
        (Matrix.of fun i j =>
          G (lmap alg (rowT x) w0 (fun j' => if j' = j then 1 else 0)) i).det := by
      intro x
      rw [← LinearMap.det_toMatrix']
      congr 1
      ext i j
      simp only [LinearMap.toMatrix'_apply, LinearMap.coe_comp, Function.comp_apply, Matrix.of_apply]
      have hs : (Pi.single j 1 : Fin (d + 1) → K) = fun j' => if j' = j then 1 else 0 := by
        funext j'
        simp [Pi.single_apply]
      rw [hs]
    refine ⟨fun x => LinearMap.det (G ∘ₗ lmap alg (rowT x) w0), ⟨?_, ?_⟩, ?_⟩
    · simp only [hdet]
      apply YangN3Teil2.IsPolyFun.det
      intro i j
      apply YangN3Teil2.IsPolyFun.of_linear
      · intro x y
        simp [rowT_add, lmap_add_left]
      · intro c x
        simp [rowT_smul, lmap_smul_left]
    · refine ⟨Sum.elim 0 (fun ab => if ab.1 = 0 then p0 ab.2 else 0), ?_⟩
      have hrow : rowT (Sum.elim 0 (fun ab => if ab.1 = 0 then p0 ab.2 else 0) : Var d a → K) =
          p0 := by
        funext j; simp [rowT]
      simp only [hrow, hG, LinearMap.det_id]
      exact one_ne_zero
    · intro x hx w hw hs
      have hcomp : Function.Injective (G ∘ₗ lmap alg (rowT x) w0) := by
        rw [← LinearMap.ker_eq_bot, LinearMap.ker_eq_bot']
        intro a ha
        have hmat := Matrix.eq_zero_of_mulVec_eq_zero
          (M := LinearMap.toMatrix' (G ∘ₗ lmap alg (rowT x) w0))
          (by rwa [LinearMap.det_toMatrix']) (v := a)
          (by rw [← Matrix.toLin'_apply, Matrix.toLin'_toMatrix']; exact ha)
        exact hmat
      have hL : Function.Injective (lmap alg (rowT x) w0) := by
        intro a b hab
        apply hcomp
        simp [hab]
      exact lmap_injective_of_supp alg (hs0.trans hs.symm) hL
  · refine ⟨fun _ => 1, ⟨YangN3Teil2.IsPolyFun.const 1, 0, one_ne_zero⟩, ?_⟩
    intro x _ w hw hs
    exact absurd ⟨w, hw, hs⟩ hex

theorem alpha_isNonzeroPolyFun (k : Fin r) (hk : alg.alpha k ≠ 0) :
    IsNonzeroPolyFun (fun x : Var d a → K => alg.alpha k (outer (colS x) (rowT x))) := by
  classical
  refine ⟨?_, ?_⟩
  · have hfun : (fun x : Var d a → K => alg.alpha k (outer (colS x) (rowT x))) =
        fun x => ∑ a, x (Sum.inl (a, 0)) * alg.alpha k (outer (basisVec a) (rowT x)) := by
      funext x
      exact linearForm_outer_eq_sum' (alg.alpha k) (colS x) (rowT x)
    rw [hfun]
    apply YangN3Teil2.IsPolyFun.sum
    intro a _
    apply (YangN3Teil2.IsPolyFun.coord _).mul
    apply YangN3Teil2.IsPolyFun.of_linear
    · intro x y; simp [rowT_add, outer_add_right]
    · intro c x; simp [rowT_smul, outer_smul_right]
  · obtain ⟨i, j, hij⟩ : ∃ i j, alg.alpha k (unitMatrix i j) ≠ 0 := by
      by_contra h
      push Not at h
      exact hk (linearForm_eq_zero_of_unitMatrix _ h)
    refine ⟨Sum.elim (fun ab => if i = ab.1 then 1 else 0) (fun ab => if j = ab.2 then 1 else 0),
      ?_⟩
    have hcol : colS (Sum.elim (fun ab => if i = ab.1 then 1 else 0)
        (fun ab => if j = ab.2 then 1 else 0) : Var d a → K) = basisVec i := rfl
    have hrow : rowT (Sum.elim (fun ab => if i = ab.1 then 1 else 0)
        (fun ab => if j = ab.2 then 1 else 0) : Var d a → K) = basisVec j := rfl
    simp only [hcol, hrow, outer_basisVec]
    exact hij

theorem detS_isNonzeroPolyFun : IsNonzeroPolyFun (fun x : Var d a → K => (matS x).det) := by
  classical
  refine ⟨YangN3Teil2.IsPolyFun.det _ fun i j => YangN3Teil2.IsPolyFun.coord _, ?_⟩
  refine ⟨Sum.elim (fun ab => (1 : Matrix (Fin (d + 1)) (Fin (d + 1)) K) ab.1 ab.2) 0, ?_⟩
  have h1 : matS (Sum.elim (fun ab => (1 : Matrix (Fin (d + 1)) (Fin (d + 1)) K) ab.1 ab.2) 0 :
      Var d a → K) = 1 := by
    ext i j; simp [matS]
  show (matS _).det ≠ 0
  rw [h1, Matrix.det_one]
  exact one_ne_zero

theorem detT_isNonzeroPolyFun : IsNonzeroPolyFun (fun x : Var d a → K => (matT x).det) := by
  classical
  refine ⟨YangN3Teil2.IsPolyFun.det _ fun i j => YangN3Teil2.IsPolyFun.coord _, ?_⟩
  refine ⟨Sum.elim 0 (fun ab => (1 : Matrix (Fin (a + 1)) (Fin (a + 1)) K) ab.1 ab.2), ?_⟩
  have h1 : matT (Sum.elim 0 (fun ab => (1 : Matrix (Fin (a + 1)) (Fin (a + 1)) K) ab.1 ab.2) :
      Var d a → K) = 1 := by
    ext i j; simp [matT]
  show (matT _).det ≠ 0
  rw [h1, Matrix.det_one]
  exact one_ne_zero

/-- **Lemma 6** (strong normalization, `n = d + 1`). Over an infinite field, if no `α_k` is
the zero form, some change of basis R3 gives (N1) and (N2). -/
theorem lemma6 [Infinite K] (h : ∀ k, alg.alpha k ≠ 0) :
    ∃ (S : Matrix (Fin (d + 1)) (Fin (d + 1)) K) (T : Matrix (Fin (a + 1)) (Fin (a + 1)) K)
      (hS : IsUnit S.det) (hT : IsUnit T.det),
      SN1 (changeBasis alg S T hS hT) ∧ SN2 (changeBasis alg S T hS hT) := by
  classical
  choose φ hφ hφinj using fun sp : Finset (Fin r) => exists_suppPoly (d := d) (a := a) alg sp
  have hall := (detS_isNonzeroPolyFun (K := K) (d := d) (a := a)).mul
    ((detT_isNonzeroPolyFun (K := K) (d := d) (a := a)).mul
    ((YangN3Teil2.IsNonzeroPolyFun.prod Finset.univ fun k _ => alpha_isNonzeroPolyFun alg k (h k)).mul
      (YangN3Teil2.IsNonzeroPolyFun.prod Finset.univ fun sp _ => hφ sp)))
  obtain ⟨x, hx⟩ := hall.2
  simp only [ne_eq, mul_eq_zero, not_or, Finset.prod_eq_zero_iff, Finset.mem_univ, true_and,
    not_exists] at hx
  obtain ⟨hxS, hxT, hxα, hxφ⟩ := hx
  have hS : IsUnit (matS x).det := isUnit_iff_ne_zero.mpr hxS
  have hT : IsUnit (matT x).det := isUnit_iff_ne_zero.mpr hxT
  refine ⟨matS x, matT x, hS, hT, ?_, ?_⟩
  · intro k
    show (changeBasis alg (matS x) (matT x) hS hT).alpha k (unitMatrix 0 0) ≠ 0
    rw [changeBasis_alpha_apply, mul_unitMatrix_mul]
    exact hxα k
  · intro v hv
    rw [Fintype.linearIndependent_iff]
    intro g hg
    have hw : (matT x)⁻¹ * v ≠ 0 := by
      intro h0
      apply hv
      rw [← Matrix.one_mul v, ← Matrix.mul_nonsing_inv (matT x) hT, Matrix.mul_assoc, h0,
        Matrix.mul_zero]
    have hinj := hφinj _ x (hxφ _) ((matT x)⁻¹ * v) hw rfl
    have hL : lmap alg (rowT x) ((matT x)⁻¹ * v) (matS x *ᵥ g) = 0 := by
      funext k
      have hk := congrFun hg k
      simp only [Finset.sum_apply, Pi.smul_apply, smul_eq_mul, Pi.zero_apply, fv_apply_apply,
        changeBasis_alpha_apply, changeBasis_beta_apply, mul_unitMatrix_mul] at hk
      rw [Pi.zero_apply, ← hk, lmap_apply, ← sum_smul_outer, map_sum, Finset.sum_mul]
      refine Finset.sum_congr rfl fun i _ => ?_
      rw [map_smul, smul_eq_mul, mul_assoc]
      rfl
    have hSg : matS x *ᵥ g = 0 := hinj (hL.trans (map_zero _).symm)
    have hg0 : g = 0 := by
      have := congrArg (fun y => (matS x)⁻¹ *ᵥ y) hSg
      simpa [Matrix.mulVec_mulVec, Matrix.nonsing_inv_mul _ hS] using this
    intro i
    simp [hg0]

/-- **R2 and Lemma 6.** Over an infinite field, every decomposition of `⟨d+1,2,m⟩` of length
`r` gives one of length `r' ≤ r` with (N1) and (N2). -/
theorem exists_normalized [Infinite K] (alg : BilinearAlgorithm K (d + 1) (a + 1) m r) :
    ∃ r' ≤ r, ∃ alg' : BilinearAlgorithm K (d + 1) (a + 1) m r', SN1 alg' ∧ SN2 alg' := by
  classical
  obtain ⟨S, T, hS, hT, hSN⟩ :=
    lemma6 (removeZeroAlpha alg) (removeZeroAlpha_alpha_ne_zero alg)
  exact ⟨_, removeZeroAlpha_length_le alg, _, hSN⟩

end Lemma6

end PlusOne
end YangBounds
