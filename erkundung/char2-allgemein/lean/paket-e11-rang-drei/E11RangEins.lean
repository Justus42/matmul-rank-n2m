module

public import YangBounds.E11Festigkeit

@[expose] public section

/-! # E₁₁, the case `(k, L) = (11, 21)` with `u = 2`, rank one: Astra §5, paragraphs 1–4

Außerhalb der Stufen, ungeprüft, kein Status.

Prose source: `erkundung/a10-a12/codex-astra-e11-c12-f2.md` §5, paragraphs 1–4, and the section
"Nächster Schritt (genau benannt)", point 1, of `erkundung/char2-allgemein/opus-lean-e11-festigkeit.md`.

Main results:

* `sec5`: the linear algebra of Astra §5, paragraphs 1–4, over any field with `2 = 0`. Local
  kernels `K_q ⊆ K⁴` at the seven binary points with `Σ dim K_q ≤ 9` and `⨆ K_q = ⊤`, a relation
  `R` of rank at least two with `R(q) ∈ K_q`, and a carrier `A` with `A(q) ∈ K_q` exactly off one
  point `p₀`. Then `R` has exactly one binary zero `C ≠ p₀`, `A(C) = 0`, `im A ⊆ im R`, and
  `R(q) ∥ A(q)` at every point except `p₀` and the third point of the line `C p₀`.
  The count `l ≤ 5 + b` is done through the quotient by `im R` (`count_le`); the case `r = 3`
  (no binary zero) is excluded by the scalar lemma `E11RangDrei.scalar_of_quad`.
* `sec5_xy`: the normal form `A = μ R + X·w` along two independent binary lines `X, Y` through `C`.
* `local_kernels`, `exists_rel`: the local kernels and the relation of rank at least two for the
  algorithm, from `E11RangDrei.sup_ker_e11`, `E11Sieben.sum_local_ge` and
  `E11Elf.no_annihilator`.
* `normal_form`, `exists_normal_form`: a nonzero fixed carrier `j ∈ J` carried in one point class
  `Y_p` satisfies `j = X·h₁ = Y·h₂` with `h₁, h₂ ∈ H`, `X = C × q₂`, `Y = C × q₃`, `C ≠ p`.
-/

noncomputable section

namespace YangBounds.E11RangEins

open Module S4BedingterAusschluss K327 Fam Fam3
open MovingFrame (mulP1 HP Hsp Tsp piU mem_Hsp mem_piU mul_mem_mulP1)
open E11Elf (crs3 Par)
open scoped Matrix

universe u

/-! ## The Fano plane over `F₂`, transported to a field with `2 = 0` -/

section Fano

/-- The third point on the line through two binary points (`third a b = a + b` for `a ≠ b`). -/
def third : Fin 7 → Fin 7 → Fin 7 :=
  ![![0, 3, 4, 1, 2, 6, 5], ![3, 1, 5, 0, 6, 2, 4], ![4, 5, 2, 6, 0, 1, 3],
    ![1, 0, 6, 3, 5, 4, 2], ![2, 6, 0, 5, 4, 3, 1], ![6, 2, 1, 4, 3, 5, 0],
    ![5, 4, 3, 2, 1, 0, 6]]

theorem third_bin : ∀ a b : Fin 7, a ≠ b →
    E11Quadrik.bpt (ZMod 2) (third a b) = E11Quadrik.bpt (ZMod 2) a + E11Quadrik.bpt (ZMod 2) b := by
  decide

theorem third_ne_left : ∀ a b : Fin 7, a ≠ b → third a b ≠ a := by decide

theorem third_ne_right : ∀ a b : Fin 7, a ≠ b → third a b ≠ b := by decide

theorem third_third : ∀ a b : Fin 7, a ≠ b → third a (third a b) = b := by decide

set_option maxRecDepth 100000 in
/-- **A set of binary points closed under `third` with at least four elements is everything.** -/
theorem closed_card_bool : ∀ s : Fin 7 → Bool, (∀ a b, s a = true → s b = true → a ≠ b →
    s (third a b) = true) → 4 ≤ (Finset.univ.filter fun i => s i = true).card → ∀ i, s i = true := by
  decide

/-- Two binary points `C ≠ p` lie on a line; there are two further points `q₂`, `q₃` off it
whose lines through `C` are different (the plane `C × q₂` and `C × q₃` are not parallel). -/
theorem exists_q23 : ∀ C p : Fin 7, C ≠ p → ∃ q₂ q₃ : Fin 7,
    q₂ ≠ C ∧ q₂ ≠ p ∧ q₂ ≠ third C p ∧ q₃ ≠ C ∧ q₃ ≠ p ∧ q₃ ≠ third C p ∧
      crs3 (crs3 (E11Quadrik.bpt (ZMod 2) C) (E11Quadrik.bpt (ZMod 2) q₂))
        (crs3 (E11Quadrik.bpt (ZMod 2) C) (E11Quadrik.bpt (ZMod 2) q₃)) ≠ 0 := by
  decide

theorem crs3_bin_ne : ∀ a b : Fin 7, a ≠ b →
    crs3 (E11Quadrik.bpt (ZMod 2) a) (E11Quadrik.bpt (ZMod 2) b) ≠ 0 := by
  decide

variable {K : Type*} [Field K]

/-- The ring map `F₂ → K` for a field with `2 = 0`. -/
def phi (h2 : (2 : K) = 0) : ZMod 2 →+* K :=
  haveI : CharP K 2 := CharTwo.of_one_ne_zero_of_two_eq_zero one_ne_zero h2
  ZMod.castHom (dvd_refl 2) K

theorem bpt_map (h2 : (2 : K) = 0) (q : Fin 7) :
    E11Quadrik.bpt K q = fun i => phi h2 (E11Quadrik.bpt (ZMod 2) q i) := by
  funext i
  fin_cases q <;> fin_cases i <;> simp [E11Quadrik.bpt]

theorem crs3_map' (h2 : (2 : K) = 0) (u v : Fin 3 → ZMod 2) :
    crs3 (fun i => phi h2 (u i)) (fun i => phi h2 (v i)) = fun i => phi h2 (crs3 u v i) := by
  funext i
  fin_cases i <;> simp [crs3]

theorem map_ne_zero' (h2 : (2 : K) = 0) {u : Fin 3 → ZMod 2} (hu : u ≠ 0) :
    (fun i => phi h2 (u i)) ≠ 0 := by
  intro h
  apply hu
  funext i
  have e := congrFun h i
  simp only [Pi.zero_apply] at e ⊢
  have : u i = 0 ∨ u i = 1 := (by decide : ∀ x : ZMod 2, x = 0 ∨ x = 1) (u i)
  rcases this with h0 | h1
  · exact h0
  · rw [h1, map_one] at e
    exact absurd e one_ne_zero

theorem third_pt (h2 : (2 : K) = 0) {a b : Fin 7} (hab : a ≠ b) :
    E11Quadrik.bpt K (third a b) = E11Quadrik.bpt K a + E11Quadrik.bpt K b := by
  rw [bpt_map h2, bpt_map h2, bpt_map h2, third_bin a b hab]
  funext i
  simp

theorem crs3_pt_ne (h2 : (2 : K) = 0) {a b : Fin 7} (hab : a ≠ b) :
    crs3 (E11Quadrik.bpt K a) (E11Quadrik.bpt K b) ≠ 0 := by
  rw [bpt_map h2, bpt_map h2, crs3_map']
  exact map_ne_zero' h2 (crs3_bin_ne a b hab)

theorem exists_q23_K (h2 : (2 : K) = 0) {C p : Fin 7} (hCp : C ≠ p) : ∃ q₂ q₃ : Fin 7,
    q₂ ≠ C ∧ q₂ ≠ p ∧ q₂ ≠ third C p ∧ q₃ ≠ C ∧ q₃ ≠ p ∧ q₃ ≠ third C p ∧
      crs3 (crs3 (E11Quadrik.bpt K C) (E11Quadrik.bpt K q₂))
        (crs3 (E11Quadrik.bpt K C) (E11Quadrik.bpt K q₃)) ≠ 0 := by
  obtain ⟨q₂, q₃, h1, h2', h3, h4, h5, h6, h7⟩ := exists_q23 C p hCp
  refine ⟨q₂, q₃, h1, h2', h3, h4, h5, h6, ?_⟩
  rw [bpt_map h2, bpt_map h2, bpt_map h2, crs3_map', crs3_map', crs3_map']
  exact map_ne_zero' h2 h7

/-- Distinct binary points are linearly independent. -/
theorem pt_indep (h2 : (2 : K) = 0) {a b : Fin 7} (hab : a ≠ b) :
    LinearIndependent K ![E11Quadrik.bpt K a, E11Quadrik.bpt K b] := by
  rw [LinearIndependent.pair_iff]
  intro s t hst
  have hc := crs3_pt_ne h2 hab
  have e1 : s • crs3 (E11Quadrik.bpt K a) (E11Quadrik.bpt K b) = 0 := by
    have : crs3 (s • E11Quadrik.bpt K a + t • E11Quadrik.bpt K b) (E11Quadrik.bpt K b) =
        s • crs3 (E11Quadrik.bpt K a) (E11Quadrik.bpt K b) := by
      funext i; fin_cases i <;> simp [crs3] <;> ring
    rw [← this, hst]
    funext i; fin_cases i <;> simp [crs3]
  have e2 : t • crs3 (E11Quadrik.bpt K a) (E11Quadrik.bpt K b) = 0 := by
    have : crs3 (E11Quadrik.bpt K a) (s • E11Quadrik.bpt K a + t • E11Quadrik.bpt K b) =
        t • crs3 (E11Quadrik.bpt K a) (E11Quadrik.bpt K b) := by
      funext i; fin_cases i <;> simp [crs3] <;> ring
    rw [← this, hst]
    funext i; fin_cases i <;> simp [crs3]
  exact ⟨(smul_eq_zero.1 e1).resolve_right hc, (smul_eq_zero.1 e2).resolve_right hc⟩

/-- The three unit points span: a linear map vanishing at `e₀, e₁, e₂` is zero. -/
theorem lin_eq_zero {W : Type*} [AddCommGroup W] [Module K W] (G : (Fin 3 → K) →ₗ[K] W)
    (h0 : G (E11Quadrik.bpt K 0) = 0) (h1 : G (E11Quadrik.bpt K 1) = 0)
    (h2 : G (E11Quadrik.bpt K 2) = 0) : G = 0 := by
  apply LinearMap.ext
  intro x
  have hx : x = x 0 • E11Quadrik.bpt K 0 + x 1 • E11Quadrik.bpt K 1 + x 2 • E11Quadrik.bpt K 2 := by
    funext i; fin_cases i <;> simp [E11Quadrik.bpt]
  rw [hx, map_add, map_add, map_smul, map_smul, map_smul, h0, h1, h2]
  simp

end Fano

/-! ## Vectors in `K⁴`, quadrics at the seven points, the count of local kernels -/

section Lin

variable {K : Type*} [Field K]

local notation "pt" => E11Quadrik.bpt K

/-- `v ∥ w` in `K⁴`: all `2 × 2` minors vanish. -/
def Par4 (v w : Fin 4 → K) : Prop := ∀ i l, v i * w l = v l * w i

theorem par4_zero_left (w : Fin 4 → K) : Par4 0 w := fun i l => by simp

theorem par4_of_mem {v w : Fin 4 → K} (h : w ∈ K ∙ v) : Par4 v w := by
  obtain ⟨c, rfl⟩ := Submodule.mem_span_singleton.1 h
  intro i l; simp; ring

theorem par4_symm {v w : Fin 4 → K} (h : Par4 v w) : Par4 w v := fun i l => by
  linear_combination -(h i l)

theorem exists_smul_of_par4 {v w : Fin 4 → K} (hv : v ≠ 0) (h : Par4 v w) :
    ∃ c : K, w = c • v := by
  obtain ⟨k, hk⟩ := Function.ne_iff.1 hv
  have hk' : v k ≠ 0 := hk
  refine ⟨w k / v k, funext fun l => ?_⟩
  have e := h k l
  simp only [Pi.smul_apply, smul_eq_mul]
  field_simp
  linear_combination e

theorem mem_of_par4 {v w : Fin 4 → K} (hv : v ≠ 0) (h : Par4 v w) : w ∈ K ∙ v := by
  obtain ⟨c, rfl⟩ := exists_smul_of_par4 hv h
  exact Submodule.smul_mem _ _ (Submodule.mem_span_singleton_self v)

/-- Lower bounds for `dim span{v, w}`. -/
theorem one_le_span_left {v : Fin 4 → K} (w : Fin 4 → K) (hv : v ≠ 0) :
    1 ≤ finrank K (Submodule.span K {v, w}) := by
  have := Submodule.finrank_mono (Submodule.span_mono (R := K) (s := {v}) (t := {v, w})
    (Set.singleton_subset_iff.2 (Set.mem_insert v _)))
  rwa [finrank_span_singleton hv] at this

theorem one_le_span_right (v : Fin 4 → K) {w : Fin 4 → K} (hw : w ≠ 0) :
    1 ≤ finrank K (Submodule.span K {v, w}) := by
  have := Submodule.finrank_mono (Submodule.span_mono (R := K) (s := {w}) (t := {v, w})
    (Set.singleton_subset_iff.2 (Set.mem_insert_of_mem v rfl)))
  rwa [finrank_span_singleton hw] at this

theorem two_le_span {v w : Fin 4 → K} (hv : v ≠ 0) (hw : w ∉ K ∙ v) :
    2 ≤ finrank K (Submodule.span K {v, w}) := by
  have hli : LinearIndependent K ![v, w] := by
    rw [LinearIndependent.pair_iff]
    intro s t hst
    by_cases ht : t = 0
    · subst ht
      simp only [zero_smul, add_zero] at hst
      exact ⟨(smul_eq_zero.1 hst).resolve_right hv, rfl⟩
    · exfalso
      apply hw
      have : w = (-(s / t)) • v := by
        have e : t • w = -(s • v) := by linear_combination (exp := 1) hst
        calc w = t⁻¹ • (t • w) := by rw [smul_smul, inv_mul_cancel₀ ht, one_smul]
          _ = _ := by rw [e, smul_neg, smul_smul, neg_smul, div_eq_inv_mul]
      rw [this]
      exact Submodule.smul_mem _ _ (Submodule.mem_span_singleton_self v)
  have := finrank_span_eq_card hli
  rw [Fintype.card_fin] at this
  rw [show ({v, w} : Set (Fin 4 → K)) = Set.range ![v, w] by
    rw [Matrix.range_cons, Matrix.range_cons, Matrix.range_empty, Set.union_empty,
      Set.singleton_union]]
  omega

open Classical in
/-- **The local lower bound:** `dim span{v, w} ≥ [v ≠ 0] + [w ∉ P]` for `v ∈ P`. -/
theorem lb_span (v w : Fin 4 → K) (P : Submodule K (Fin 4 → K)) (hv : v ∈ P) :
    (if v ≠ 0 then 1 else 0) + (if w ∉ P then 1 else 0) ≤
      finrank K (Submodule.span K {v, w}) := by
  by_cases h0 : v = 0
  · subst h0
    by_cases hw : w ∈ P
    · have e1 : (if (0 : Fin 4 → K) ≠ 0 then 1 else 0) = 0 := by simp
      have e2 : (if w ∉ P then 1 else 0) = 0 := by simp [hw]
      rw [e1, e2]; exact Nat.zero_le _
    · have e1 : (if (0 : Fin 4 → K) ≠ 0 then 1 else 0) = 0 := by simp
      have e2 : (if w ∉ P then 1 else 0) = 1 := by simp [hw]
      rw [e1, e2]
      exact one_le_span_right 0 (fun h => hw (by rw [h]; exact P.zero_mem))
  · have e1 : (if v ≠ 0 then 1 else 0) = 1 := by simp [h0]
    rw [e1]
    by_cases hw : w ∈ P
    · have e2 : (if w ∉ P then 1 else 0) = 0 := by simp [hw]
      rw [e2]
      exact one_le_span_left w h0
    · have e2 : (if w ∉ P then 1 else 0) = 1 := by simp [hw]
      rw [e2]
      exact two_le_span h0 fun h => hw ((Submodule.span_singleton_le_iff_mem _ _).2 hv h)

/-- **The count** (Astra §5, first paragraph, "weil der Schnitt null ist"): if subspaces
`N_q ⊆ K_q ∩ B` are given and the `K_q` span `V`, then
`dim V + Σ dim N_q ≤ Σ dim K_q + dim B`. -/
theorem count_le {V : Type*} [AddCommGroup V] [Module K V] [FiniteDimensional K V]
    (Ks N : Fin 7 → Submodule K V) (B : Submodule K V) (hN : ∀ q, N q ≤ Ks q ⊓ B)
    (htop : ⨆ q, Ks q = ⊤) :
    finrank K V + ∑ q, finrank K (N q) ≤ ∑ q, finrank K (Ks q) + finrank K B := by
  set π := B.mkQ
  have h1 (q : Fin 7) : finrank K ((Ks q).map π) + finrank K (N q) ≤ finrank K (Ks q) := by
    have e := MovingFrame.finrank_map_add_inf_ker π (Ks q)
    rw [Submodule.ker_mkQ] at e
    have := Submodule.finrank_mono (hN q)
    omega
  have h2 : finrank K (V ⧸ B) ≤ ∑ q, finrank K ((Ks q).map π) := by
    have e : (⊤ : Submodule K (V ⧸ B)) = ⨆ q, (Ks q).map π := by
      rw [← Submodule.map_iSup, htop, Submodule.map_top, Submodule.range_mkQ]
    rw [← finrank_top K (V ⧸ B), e]
    exact E11RangDrei.finrank_iSup_le' _
  have h3 := Submodule.finrank_quotient_add_finrank B
  have h4 := Finset.sum_le_sum fun q (_ : q ∈ Finset.univ) => h1 q
  rw [Finset.sum_add_distrib] at h4
  omega

/-- **Quadrics at six of the seven binary points** (Astra §3, "Die Quadriken haben als einzige
Zeilenrelation die Summe aller sieben Zeilen"): in characteristic two, a quadratic form vanishing
at six binary points vanishes identically. -/
theorem quad_zero_of_six (h2 : (2 : K) = 0) (c : Matrix (Fin 3) (Fin 3) K) (p₀ : Fin 7)
    (h : ∀ q, q ≠ p₀ → ∑ i, ∑ k, c i k * pt q i * pt q k = 0) (x : Fin 3 → K) :
    ∑ i, ∑ k, c i k * x i * x k = 0 := by
  set Q : Fin 7 → K := fun q => ∑ i, ∑ k, c i k * pt q i * pt q k with hQ
  have hsum : ∑ q, Q q = 0 := by
    simp only [hQ, Fin.sum_univ_seven, Fin.sum_univ_three, E11Quadrik.bpt]
    simp
    linear_combination (2 * (c 0 0 + c 1 1 + c 2 2) + c 0 1 + c 1 0 + c 0 2 + c 2 0 + c 1 2 +
      c 2 1) * h2
  have hp : Q p₀ = 0 := by
    rw [← hsum, Finset.sum_eq_single p₀ (fun q _ hq => h q hq) (by simp)]
  have hall (q : Fin 7) : Q q = 0 := by
    by_cases hq : q = p₀
    · rw [hq]; exact hp
    · exact h q hq
  have e0 := hall 0
  have e1 := hall 1
  have e2 := hall 2
  have e3 := hall 3
  have e4 := hall 4
  have e5 := hall 5
  simp only [hQ, Fin.sum_univ_three, E11Quadrik.bpt] at e0 e1 e2 e3 e4 e5
  simp at e0 e1 e2 e3 e4 e5
  simp only [Fin.sum_univ_three]
  linear_combination x 0 ^ 2 * e0 + x 1 ^ 2 * e1 + x 2 ^ 2 * e2 +
    x 0 * x 1 * (e3 - e0 - e1) + x 0 * x 2 * (e4 - e0 - e2) + x 1 * x 2 * (e5 - e1 - e2)

theorem minor_eq (R A : Matrix (Fin 4) (Fin 3) K) (i l : Fin 4) (x : Fin 3 → K) :
    (R *ᵥ x) i * (A *ᵥ x) l - (R *ᵥ x) l * (A *ᵥ x) i =
      ∑ k, ∑ k', (R i k * A l k' - R l k * A i k') * x k * x k' := by
  simp only [Matrix.mulVec, dotProduct, Fin.sum_univ_three]
  ring

/-- **Parallel at six binary points, hence everywhere.** -/
theorem par4_all (h2 : (2 : K) = 0) (R A : Matrix (Fin 4) (Fin 3) K) (p₀ : Fin 7)
    (h : ∀ q, q ≠ p₀ → Par4 (R *ᵥ pt q) (A *ᵥ pt q)) (x : Fin 3 → K) :
    Par4 (R *ᵥ x) (A *ᵥ x) := by
  intro i l
  have := quad_zero_of_six h2 (Matrix.of fun k k' => R i k * A l k' - R l k * A i k') p₀
    (fun q hq => by
      have e := h q hq i l
      rw [← sub_eq_zero, minor_eq] at e
      simpa using e) x
  rw [← sub_eq_zero, minor_eq]
  simpa using this

/-- If all values of `R` are parallel, `R` has rank at most one. -/
theorem finrank_le_one_of_par (R : Matrix (Fin 4) (Fin 3) K)
    (h : ∀ x y, Par4 (R *ᵥ x) (R *ᵥ y)) : finrank K (LinearMap.range R.mulVecLin) ≤ 1 := by
  by_cases h0 : ∀ x, R *ᵥ x = 0
  · have : LinearMap.range R.mulVecLin = ⊥ := by
      rw [eq_bot_iff]; rintro _ ⟨x, rfl⟩; simp [h0 x]
    rw [this, finrank_bot]; omega
  · push Not at h0
    obtain ⟨x₀, hx₀⟩ := h0
    have hle : LinearMap.range R.mulVecLin ≤ K ∙ (R *ᵥ x₀) := by
      rintro _ ⟨y, rfl⟩
      exact mem_of_par4 hx₀ (h x₀ y)
    calc _ ≤ finrank K (K ∙ (R *ᵥ x₀)) := Submodule.finrank_mono hle
      _ = 1 := finrank_span_singleton hx₀

/-- Two values with the same constant of parallelism. -/
theorem pair_const (R A : Matrix (Fin 4) (Fin 3) K) (hpar : ∀ x, Par4 (R *ᵥ x) (A *ᵥ x))
    {x y : Fin 3 → K} (hxy : ¬ Par4 (R *ᵥ x) (R *ᵥ y)) :
    ∃ c : K, A *ᵥ x = c • (R *ᵥ x) ∧ A *ᵥ y = c • (R *ᵥ y) := by
  have hx0 : R *ᵥ x ≠ 0 := fun h => hxy (h ▸ par4_zero_left _)
  have hy0 : R *ᵥ y ≠ 0 := fun h => hxy (par4_symm (h ▸ par4_zero_left _))
  have hxy0 : R *ᵥ (x + y) ≠ 0 := by
    intro h
    rw [Matrix.mulVec_add, add_eq_zero_iff_eq_neg] at h
    apply hxy
    rw [h]; intro i l; simp; ring
  obtain ⟨α, hα⟩ := exists_smul_of_par4 hx0 (hpar x)
  obtain ⟨β, hβ⟩ := exists_smul_of_par4 hy0 (hpar y)
  obtain ⟨γ, hγ⟩ := exists_smul_of_par4 hxy0 (hpar (x + y))
  rw [Matrix.mulVec_add, Matrix.mulVec_add, hα, hβ, smul_add] at hγ
  have e : (α - γ) • (R *ᵥ x) + (β - γ) • (R *ᵥ y) = 0 := by
    rw [sub_smul, sub_smul, sub_add_sub_comm, hγ, sub_self]
  have hli : LinearIndependent K ![R *ᵥ x, R *ᵥ y] := by
    rw [LinearIndependent.pair_iff]
    intro s t hst
    by_contra hne
    apply hxy
    by_cases hs : s = 0
    · subst hs
      have ht : t ≠ 0 := fun ht => hne ⟨rfl, ht⟩
      simp only [zero_smul, zero_add] at hst
      exact absurd ((smul_eq_zero.1 hst).resolve_left ht) hy0
    · have : R *ᵥ x = (-(t / s)) • (R *ᵥ y) := by
        have e2 : s • (R *ᵥ x) = -(t • (R *ᵥ y)) := by linear_combination (exp := 1) hst
        calc R *ᵥ x = s⁻¹ • (s • (R *ᵥ x)) := by rw [smul_smul, inv_mul_cancel₀ hs, one_smul]
          _ = _ := by rw [e2, smul_neg, smul_smul, neg_smul, div_eq_inv_mul]
      rw [this]; intro i l; simp; ring
  obtain ⟨h1, h2⟩ := LinearIndependent.pair_iff.1 hli _ _ e
  refine ⟨α, hα, ?_⟩
  rw [hβ, show β = α by linear_combination h2 - h1]

theorem const_eq {v w : Fin 4 → K} (hv : v ≠ 0) {a b : K} (h1 : w = a • v) (h2 : w = b • v) :
    a = b := by
  have h' : (a - b) • v = 0 := by rw [sub_smul, ← h1, ← h2, sub_self]
  exact sub_eq_zero.1 ((smul_eq_zero.1 h').resolve_right hv)

/-- **Locally parallel maps are proportional** (Astra §5, third paragraph, "Das wäre
Proportionalität"): if `A x ∥ R x` for all `x` and `R` has rank at least two, then `A = c R`. -/
theorem eq_smul_of_par (R A : Matrix (Fin 4) (Fin 3) K)
    (hR : 2 ≤ finrank K (LinearMap.range R.mulVecLin)) (hpar : ∀ x, Par4 (R *ᵥ x) (A *ᵥ x)) :
    ∃ c : K, ∀ x, A *ᵥ x = c • (R *ᵥ x) := by
  have : ∃ x y, ¬ Par4 (R *ᵥ x) (R *ᵥ y) := by
    by_contra hc
    push Not at hc
    have := finrank_le_one_of_par R hc
    omega
  obtain ⟨x, y, hxy⟩ := this
  have hx0 : R *ᵥ x ≠ 0 := fun h => hxy (h ▸ par4_zero_left _)
  have hy0 : R *ᵥ y ≠ 0 := fun h => hxy (par4_symm (h ▸ par4_zero_left _))
  obtain ⟨c, hcx, hcy⟩ := pair_const R A hpar hxy
  refine ⟨c, fun z => ?_⟩
  by_cases hz : Par4 (R *ᵥ x) (R *ᵥ z)
  · by_cases hz0 : R *ᵥ z = 0
    · have hxz : ¬ Par4 (R *ᵥ (x + z)) (R *ᵥ y) := by
        rwa [Matrix.mulVec_add, hz0, add_zero]
      obtain ⟨c', h1, h2⟩ := pair_const R A hpar hxz
      have e : c' = c := const_eq hy0 h2 hcy
      rw [Matrix.mulVec_add, Matrix.mulVec_add, hz0, add_zero, hcx, e] at h1
      rw [hz0, smul_zero]
      have := congrArg (fun v => v - c • (R *ᵥ x)) h1
      simpa using this
    · have hyz : ¬ Par4 (R *ᵥ y) (R *ᵥ z) := by
        intro h
        apply hxy
        obtain ⟨a, ha⟩ := exists_smul_of_par4 hx0 hz
        obtain ⟨b, hb⟩ := exists_smul_of_par4 hz0 (par4_symm h)
        rw [hb, ha, smul_smul]
        intro i l; simp; ring
      obtain ⟨d, hd1, hd2⟩ := pair_const R A hpar hyz
      rw [hd2, const_eq hy0 hd1 hcy]
  · obtain ⟨d, hd1, hd2⟩ := pair_const R A hpar hz
    rw [hd2, const_eq hx0 hd1 hcx]

end Lin

/-! ## Astra §5, paragraphs 1–4, at the seven points -/

section Main

variable {K : Type*} [Field K]

local notation "pt" => E11Quadrik.bpt K

theorem zero_closed (h2 : (2 : K) = 0) {W : Type*} [AddCommGroup W] [Module K W]
    (G : (Fin 3 → K) →ₗ[K] W) {a b : Fin 7} (hab : a ≠ b) (ha : G (pt a) = 0)
    (hb : G (pt b) = 0) : G (pt (third a b)) = 0 := by
  rw [third_pt h2 hab, map_add, ha, hb, add_zero]

open Classical in
/-- **A nonzero linear map vanishes at no more than three binary points.** -/
theorem card_zero_le_three (h2 : (2 : K) = 0) {W : Type*} [AddCommGroup W] [Module K W]
    (G : (Fin 3 → K) →ₗ[K] W) (hG : G ≠ 0) :
    (Finset.univ.filter fun q => G (pt q) = 0).card ≤ 3 := by
  by_contra hc
  apply hG
  have hall := closed_card_bool (fun q => decide (G (pt q) = 0))
    (fun a b ha hb hab => by
      simp only [decide_eq_true_eq] at ha hb ⊢
      exact zero_closed h2 G hab ha hb)
    (by simp only [decide_eq_true_eq]; omega)
  exact lin_eq_zero G (by simpa using hall 0) (by simpa using hall 1) (by simpa using hall 2)

theorem finrank_span_pt (h2 : (2 : K) = 0) {a b : Fin 7} (hab : a ≠ b) :
    finrank K (Submodule.span K {pt a, pt b}) = 2 := by
  have := finrank_span_eq_card (pt_indep h2 hab)
  rw [Fintype.card_fin] at this
  rw [show ({pt a, pt b} : Set (Fin 3 → K)) = Set.range ![pt a, pt b] by
    rw [Matrix.range_cons, Matrix.range_cons, Matrix.range_empty, Set.union_empty,
      Set.singleton_union]]
  exact this

/-- **Two binary zeros: rank at most one.** -/
theorem finrank_range_le_one (h2 : (2 : K) = 0) {W : Type*} [AddCommGroup W] [Module K W]
    (G : (Fin 3 → K) →ₗ[K] W) {a b : Fin 7} (hab : a ≠ b) (ha : G (pt a) = 0)
    (hb : G (pt b) = 0) : finrank K (LinearMap.range G) ≤ 1 := by
  have hker : Submodule.span K {pt a, pt b} ≤ LinearMap.ker G := by
    rw [Submodule.span_le]
    rintro v (rfl | rfl)
    · exact ha
    · exact hb
  have h1 := LinearMap.finrank_range_add_finrank_ker G
  have h3 := Submodule.finrank_mono hker
  rw [finrank_span_pt h2 hab] at h3
  rw [Module.finrank_fin_fun] at h1
  omega

/-- **One zero: rank at most two.** -/
theorem finrank_range_le_two {W : Type*} [AddCommGroup W] [Module K W]
    (G : (Fin 3 → K) →ₗ[K] W) {v : Fin 3 → K} (hv : v ≠ 0) (ha : G v = 0) :
    finrank K (LinearMap.range G) ≤ 2 := by
  have hker : K ∙ v ≤ LinearMap.ker G := (Submodule.span_singleton_le_iff_mem _ _).2 ha
  have h1 := LinearMap.finrank_range_add_finrank_ker G
  have h3 := Submodule.finrank_mono hker
  rw [finrank_span_singleton hv] at h3
  rw [Module.finrank_fin_fun] at h1
  omega

theorem pt_ne_zero (q : Fin 7) : pt q ≠ 0 := by
  intro h
  have e0 := congrFun h 0
  have e1 := congrFun h 1
  have e2 := congrFun h 2
  fin_cases q <;> simp [E11Quadrik.bpt] at e0 e1 e2

open Classical in
/-- **Astra §5, paragraphs 1–4, in the coordinates of a basis of `H`.** `Ks q ⊆ K⁴` are the local
kernels at the seven binary points (`Σ dim ≤ 9`, spanning `K⁴`), `R` is the linear relation
(rank at least two), `A` the linear representation of a form `j` carried on `Y` only at `p₀`:
`A(q) ∈ K_q` for `q ≠ p₀`, but `A(p₀) ∉ K_{p₀}`. Then the relation has rank two with a binary
zero `C ≠ p₀`, `A(C) = 0`, `A` takes values in the image of `R`, and `A(q) ∥ R(q)` at every
binary point except `p₀` and the third point `C + p₀` of their line, where it fails. -/
theorem sec5 (h2 : (2 : K) = 0) (Ks : Fin 7 → Submodule K (Fin 4 → K))
    (hsum : ∑ q, finrank K (Ks q) ≤ 9) (htop : ⨆ q, Ks q = ⊤)
    (R A : Matrix (Fin 4) (Fin 3) K) (hR2 : 2 ≤ finrank K (LinearMap.range R.mulVecLin))
    (hRK : ∀ q, R *ᵥ pt q ∈ Ks q) (p₀ : Fin 7) (hAK : ∀ q, q ≠ p₀ → A *ᵥ pt q ∈ Ks q)
    (hAp : A *ᵥ pt p₀ ∉ Ks p₀) :
    ∃ C : Fin 7, C ≠ p₀ ∧ R *ᵥ pt C = 0 ∧ A *ᵥ pt C = 0 ∧ (∀ q, q ≠ C → R *ᵥ pt q ≠ 0) ∧
      LinearMap.range A.mulVecLin ≤ LinearMap.range R.mulVecLin ∧
      (∀ q, q ≠ p₀ → q ≠ third C p₀ → Par4 (R *ᵥ pt q) (A *ᵥ pt q)) ∧
      ¬ Par4 (R *ᵥ pt (third C p₀)) (A *ᵥ pt (third C p₀)) := by
  -- `A` is not a multiple of `R`
  have hnot : ¬ ∃ c : K, ∀ x, A *ᵥ x = c • (R *ᵥ x) := by
    rintro ⟨c, hc⟩
    exact hAp (by rw [hc]; exact Submodule.smul_mem _ _ (hRK p₀))
  have hsix : ∀ p', ¬ ∀ q, q ≠ p' → Par4 (R *ᵥ pt q) (A *ᵥ pt q) := fun p' h =>
    hnot (eq_smul_of_par R A hR2 (par4_all h2 R A p' h))
  -- the count of Astra §5, first paragraph
  set B := LinearMap.range R.mulVecLin ⊔ LinearMap.range A.mulVecLin with hBdef
  have master : ∀ P : Fin 7 → Submodule K (Fin 4 → K), (∀ q, R *ᵥ pt q ∈ P q) →
      4 + (Finset.univ.filter fun q => R *ᵥ pt q ≠ 0).card +
        (Finset.univ.filter fun q => q ≠ p₀ ∧ A *ᵥ pt q ∉ P q).card ≤ 9 + finrank K B := by
    intro P hP
    obtain ⟨N, hNdef⟩ : ∃ N : Fin 7 → Submodule K (Fin 4 → K), N = fun q =>
      Submodule.span K {R *ᵥ pt q, if q = p₀ then 0 else A *ᵥ pt q} := ⟨_, rfl⟩
    have hN : ∀ q, N q ≤ Ks q ⊓ B := by
      intro q
      simp only [hNdef]
      rw [Submodule.span_le]
      rintro v (rfl | rfl)
      · exact ⟨hRK q, Submodule.mem_sup_left ⟨_, rfl⟩⟩
      · by_cases hq : q = p₀
        · simp only [hq, ite_true]; exact zero_mem _
        · simp only [hq, ite_false]; exact ⟨hAK q hq, Submodule.mem_sup_right ⟨_, rfl⟩⟩
    have hc := count_le Ks N B hN htop
    rw [Module.finrank_fin_fun] at hc
    have hlb : ∀ q, (if R *ᵥ pt q ≠ 0 then 1 else 0) +
        (if q ≠ p₀ ∧ A *ᵥ pt q ∉ P q then 1 else 0) ≤ finrank K (N q) := by
      intro q
      rw [hNdef]
      have := lb_span (R *ᵥ pt q) (if q = p₀ then 0 else A *ᵥ pt q) (P q) (hP q)
      by_cases hq : q = p₀
      · have e : (if q ≠ p₀ ∧ A *ᵥ pt q ∉ P q then 1 else 0) = 0 := by simp [hq]
        rw [e, add_zero]
        exact le_trans (Nat.le_add_right _ _) this
      · have e1 : (if q = p₀ then 0 else A *ᵥ pt q) = A *ᵥ pt q := by simp [hq]
        have e2 : (if q ≠ p₀ ∧ A *ᵥ pt q ∉ P q then 1 else 0) =
            (if A *ᵥ pt q ∉ P q then 1 else 0) := by simp [hq]
        rw [e1] at this
        beta_reduce
        rw [e1, e2]
        exact this
    have hs := Finset.sum_le_sum fun q (_ : q ∈ Finset.univ) => hlb q
    rw [Finset.sum_add_distrib, ← Finset.card_filter, ← Finset.card_filter] at hs
    omega
  -- at most one binary zero of `R`
  set ZR := Finset.univ.filter fun q => R *ᵥ pt q = 0 with hZR
  have hZR1 : ZR.card ≤ 1 := by
    by_contra h
    obtain ⟨a, ha, b, hb, hab⟩ := Finset.one_lt_card.1 (by omega : 1 < ZR.card)
    have := finrank_range_le_one h2 R.mulVecLin hab (by simpa [hZR] using ha)
      (by simpa [hZR] using hb)
    omega
  have hcardR : (Finset.univ.filter fun q => R *ᵥ pt q ≠ 0).card + ZR.card = 7 := by
    rw [add_comm, hZR]
    have := Finset.card_filter_add_card_filter_not (s := Finset.univ)
      (fun q : Fin 7 => R *ᵥ pt q = 0)
    simpa using this
  have hBle : finrank K B ≤ 4 := by
    have := Submodule.finrank_le B
    rwa [Module.finrank_fin_fun] at this
  -- step 1: `A` takes values in the image of `R` (Astra §5, paragraphs 2 and 3)
  have hAR : LinearMap.range A.mulVecLin ≤ LinearMap.range R.mulVecLin := by
    by_contra hnle
    set π := (LinearMap.range R.mulVecLin).mkQ with hπ
    set G := π ∘ₗ A.mulVecLin with hG
    have hG0 : G ≠ 0 := by
      intro h0
      apply hnle
      rintro _ ⟨x, rfl⟩
      have := LinearMap.congr_fun h0 x
      simpa [hG, hπ, Submodule.Quotient.mk_eq_zero] using this
    have hZG := card_zero_le_three h2 G hG0
    have hGmem (q : Fin 7) : G (pt q) ≠ 0 → A *ᵥ pt q ∉ LinearMap.range R.mulVecLin := by
      intro h hm
      apply h
      simpa [hG, hπ, Submodule.Quotient.mk_eq_zero] using hm
    have hbad : 7 - (Finset.univ.filter fun q => G (pt q) = 0).card - 1 ≤
        (Finset.univ.filter fun q => q ≠ p₀ ∧
          A *ᵥ pt q ∉ LinearMap.range R.mulVecLin).card := by
      have hsub : (Finset.univ.filter fun q => G (pt q) ≠ 0).erase p₀ ⊆
          Finset.univ.filter fun q => q ≠ p₀ ∧ A *ᵥ pt q ∉ LinearMap.range R.mulVecLin := by
        intro q hq
        obtain ⟨hq0, hq1⟩ := Finset.mem_erase.1 hq
        simp only [Finset.mem_filter, Finset.mem_univ, true_and] at hq1 ⊢
        exact ⟨hq0, hGmem q hq1⟩
      have h1 := Finset.card_le_card hsub
      have h2' := Finset.pred_card_le_card_erase (s := Finset.univ.filter fun q => G (pt q) ≠ 0)
        (a := p₀)
      have h3 : (Finset.univ.filter fun q => G (pt q) ≠ 0).card +
          (Finset.univ.filter fun q => G (pt q) = 0).card = 7 := by
        rw [add_comm]
        have := Finset.card_filter_add_card_filter_not (s := Finset.univ)
          (fun q : Fin 7 => G (pt q) = 0)
        simpa using this
      omega
    have hm := master (fun _ => LinearMap.range R.mulVecLin) (fun q => ⟨pt q, rfl⟩)
    -- `dim B = rank R + rank G`
    have hBdim : finrank K B ≤ finrank K (LinearMap.range R.mulVecLin) +
        finrank K (LinearMap.range G) := by
      have e := MovingFrame.finrank_map_add_inf_ker π B
      rw [Submodule.ker_mkQ] at e
      have e2 : B.map π = LinearMap.range G := by
        rw [hBdef, Submodule.map_sup, hG, LinearMap.range_comp]
        rw [Submodule.mkQ_map_self, bot_sup_eq]
      rw [e2] at e
      have := Submodule.finrank_mono (inf_le_right : B ⊓ LinearMap.range R.mulVecLin ≤ _)
      omega
    rcases Nat.lt_or_ge ZR.card 1 with h0 | h1
    · omega
    · obtain ⟨C, hC⟩ := Finset.card_pos.1 (by omega : 0 < ZR.card)
      have hRC : R *ᵥ pt C = 0 := by simpa [hZR] using hC
      have hr2 := finrank_range_le_two R.mulVecLin (pt_ne_zero C) hRC
      by_cases hG2 : 2 ≤ (Finset.univ.filter fun q => G (pt q) = 0).card
      · obtain ⟨a, ha, b, hb, hab⟩ := Finset.one_lt_card.1 (by omega :
          1 < (Finset.univ.filter fun q => G (pt q) = 0).card)
        have := finrank_range_le_one h2 G hab (by simpa using ha) (by simpa using hb)
        omega
      · omega
  -- step 2: now `B` is the image of `R`
  have hB : B = LinearMap.range R.mulVecLin := sup_eq_left.2 hAR
  have hm2 := master (fun q => K ∙ (R *ᵥ pt q)) (fun q => Submodule.mem_span_singleton_self _)
  rw [hB] at hm2
  set Bad := Finset.univ.filter fun q => q ≠ p₀ ∧ A *ᵥ pt q ∉ K ∙ (R *ᵥ pt q) with hBad
  have hgood : ∀ q, q ≠ p₀ → q ∉ Bad → Par4 (R *ᵥ pt q) (A *ᵥ pt q) := by
    intro q hq hb
    apply par4_of_mem
    by_contra h
    exact hb (Finset.mem_filter.2 ⟨Finset.mem_univ _, hq, h⟩)
  have hR3 : finrank K (LinearMap.range R.mulVecLin) ≤ 3 := by
    have := LinearMap.finrank_range_le R.mulVecLin
    rwa [Module.finrank_fin_fun] at this
  rcases Nat.lt_or_ge ZR.card 1 with h0 | h1
  · -- no binary zero of `R`
    exfalso
    have hRne : ∀ q, R *ᵥ pt q ≠ 0 := by
      intro q hq
      have : q ∈ ZR := by simp [hZR, hq]
      have := Finset.card_pos.2 ⟨q, this⟩
      omega
    by_cases hinj : LinearMap.ker R.mulVecLin = ⊥
    · -- rank three (Astra §5, second paragraph): `A = R E` with `E` having five eigenpoints
      have hBad1 : Bad.card ≤ 1 := by omega
      obtain ⟨Lm, hLm⟩ := LinearMap.exists_leftInverse_of_injective R.mulVecLin hinj
      set E := LinearMap.toMatrix' (Lm ∘ₗ A.mulVecLin) with hE
      have hRE : ∀ x, R *ᵥ (E *ᵥ x) = A *ᵥ x := by
        intro x
        obtain ⟨y, hy⟩ := hAR ⟨x, rfl⟩
        have hy' : R *ᵥ y = A *ᵥ x := hy
        have : E *ᵥ x = y := by
          rw [hE, LinearMap.toMatrix'_mulVec, LinearMap.comp_apply, Matrix.mulVecLin_apply,
            ← hy']
          exact LinearMap.congr_fun hLm y
        rw [this, hy']
      have hRinj : Function.Injective R.mulVecLin := LinearMap.ker_eq_bot.1 hinj
      have hcov : (insert p₀ Bad).card ≤ 2 :=
        (Finset.card_insert_le _ _).trans (by omega)
      obtain ⟨i, j, hij⟩ := E11RangDrei.exists_two_cover hcov
      obtain ⟨l, hl⟩ := E11RangDrei.exists_quad i j
      have heig : ∀ m, crs3 (pt (E11RangDrei.quad l m)) (E *ᵥ pt (E11RangDrei.quad l m)) = 0 := by
        intro m
        set q := E11RangDrei.quad l m
        have hq : q ∉ insert p₀ Bad := fun h => by
          rcases hij q h with e | e
          · exact (hl m).1 e
          · exact (hl m).2 e
        have hqp : q ≠ p₀ := fun e => hq (e ▸ Finset.mem_insert_self _ _)
        have hqb : q ∉ Bad := fun e => hq (Finset.mem_insert_of_mem e)
        obtain ⟨c, hc⟩ := exists_smul_of_par4 (hRne q) (hgood q hqp hqb)
        have : E *ᵥ pt q = c • pt q := by
          apply hRinj
          simp only [Matrix.mulVecLin_apply]
          rw [hRE, hc, Matrix.mulVec_smul]
        rw [this]
        exact E11Elf.crs3_smul_self _ _
      have hsc := E11RangDrei.scalar_of_quad l heig
      exact hnot ⟨E 0 0, fun x => by rw [← hRE, hsc.mulVec, Matrix.mulVec_smul]⟩
    · -- rank two, no binary zero: no bad point
      obtain ⟨d, hd, hd0⟩ := Submodule.exists_mem_ne_zero_of_ne_bot hinj
      have hr2 := finrank_range_le_two R.mulVecLin hd0 hd
      have hBad0 : Bad.card = 0 := by omega
      exact hsix p₀ fun q hq => hgood q hq (by simp [Finset.card_eq_zero.1 hBad0])
  · -- one binary zero `C`
    obtain ⟨C, hC⟩ := Finset.card_pos.1 (by omega : 0 < ZR.card)
    have hRC : R *ᵥ pt C = 0 := by simpa [hZR] using hC
    have hZC : ZR = {C} := by
      obtain ⟨C', hC'⟩ := Finset.card_eq_one.1 (by omega : ZR.card = 1)
      rw [hC'] at hC ⊢
      rw [Finset.mem_singleton.1 hC]
    have hRne : ∀ q, q ≠ C → R *ᵥ pt q ≠ 0 := by
      intro q hq h
      have : q ∈ ZR := by simp [hZR, h]
      rw [hZC, Finset.mem_singleton] at this
      exact hq this
    have hr2 := finrank_range_le_two R.mulVecLin (pt_ne_zero C) hRC
    have hBad1 : Bad.card ≤ 1 := by omega
    have hparC : Par4 (R *ᵥ pt C) (A *ᵥ pt C) := by rw [hRC]; exact par4_zero_left _
    -- a bad point exists
    have hne : Bad.Nonempty := by
      rw [Finset.nonempty_iff_ne_empty]
      intro h
      exact hsix p₀ fun q hq => hgood q hq (by simp [h])
    obtain ⟨q₁, hq₁⟩ := hne
    have hBq : Bad = {q₁} := Finset.eq_singleton_iff_unique_mem.2
      ⟨hq₁, fun q hq => Finset.card_le_one.1 hBad1 q hq q₁ hq₁⟩
    have hq₁p : q₁ ≠ p₀ := (Finset.mem_filter.1 hq₁).2.1
    have hgood' : ∀ q, q ≠ p₀ → q ≠ q₁ → Par4 (R *ᵥ pt q) (A *ᵥ pt q) := fun q hq hq' =>
      hgood q hq (by rw [hBq, Finset.mem_singleton]; exact hq')
    -- `C ≠ p₀`
    have hCp : C ≠ p₀ := by
      rintro rfl
      exact hsix q₁ fun q hq => by
        by_cases hqC : q = C
        · rw [hqC]; exact hparC
        · exact hgood' q hqC hq
    -- `q₁ ≠ C`
    have hq₁C : q₁ ≠ C := by
      rintro rfl
      exact hsix p₀ fun q hq => by
        by_cases hqC : q = q₁
        · rw [hqC]; exact hparC
        · exact hgood' q hq hqC
    -- `A(C) = 0`
    have hAC : A *ᵥ pt C = 0 := by
      have hCb : C ∉ Bad := by rw [hBq, Finset.mem_singleton]; exact fun e => hq₁C e.symm
      have : A *ᵥ pt C ∈ K ∙ (R *ᵥ pt C) := by
        by_contra h
        exact hCb (Finset.mem_filter.2 ⟨Finset.mem_univ _, hCp, h⟩)
      rw [hRC, Submodule.span_singleton_eq_bot.2 rfl, Submodule.mem_bot] at this
      exact this
    -- `q₁` is not parallel
    have hq₁par : ¬ Par4 (R *ᵥ pt q₁) (A *ᵥ pt q₁) := fun h =>
      hsix p₀ fun q hq => by
        by_cases hqq : q = q₁
        · rw [hqq]; exact h
        · exact hgood' q hq hqq
    -- `q₁ = C + p₀`
    have hq₁eq : q₁ = third C p₀ := by
      set q' := third C q₁
      have hRq : R *ᵥ pt q' = R *ᵥ pt q₁ := by
        rw [third_pt h2 (Ne.symm hq₁C), Matrix.mulVec_add, hRC, zero_add]
      have hAq : A *ᵥ pt q' = A *ᵥ pt q₁ := by
        rw [third_pt h2 (Ne.symm hq₁C), Matrix.mulVec_add, hAC, zero_add]
      by_cases hq' : q' = p₀
      · rw [← hq', third_third C q₁ (Ne.symm hq₁C)]
      · exfalso
        apply hq₁par
        rw [← hRq, ← hAq]
        exact hgood' q' hq' (third_ne_right C q₁ (Ne.symm hq₁C))
    refine ⟨C, hCp, hRC, hAC, hRne, hAR, fun q hq hq' => hgood' q hq (hq₁eq ▸ hq'), ?_⟩
    rw [← hq₁eq]
    exact hq₁par

end Main

/-! ## The normal form `j = X h₁ = Y h₂` (Astra §5, fourth paragraph) -/

section XY

variable {K : Type*} [Field K]

local notation "pt" => E11Quadrik.bpt K

/-- A matrix of linear forms vanishing at two distinct binary points `C`, `q` is
`w ⊗ (C × q)`. -/
theorem rank_one_form (h2 : (2 : K) = 0) (G : Matrix (Fin 4) (Fin 3) K) {C q : Fin 7}
    (hCq : C ≠ q) (hC : G *ᵥ pt C = 0) (hq : G *ᵥ pt q = 0) :
    ∃ w : Fin 4 → K, ∀ x, G *ᵥ x = E11Quadrik.Lf (crs3 (pt C) (pt q)) x • w := by
  set X := crs3 (pt C) (pt q) with hX
  have hX0 : X ≠ 0 := crs3_pt_ne h2 hCq
  obtain ⟨k0, hk0⟩ := Function.ne_iff.1 hX0
  have hk0' : X k0 ≠ 0 := hk0
  have hpar (m : Fin 4) : Par (fun k => G m k) X := by
    apply E11Elf.par_of_perp
    · have := congrFun hC m
      simpa [Matrix.mulVec, dotProduct] using this
    · have := congrFun hq m
      simpa [Matrix.mulVec, dotProduct] using this
  refine ⟨fun m => G m k0 / X k0, fun x => funext fun m => ?_⟩
  have hrow (i : Fin 3) : G m i = G m k0 / X k0 * X i := by
    have := hpar m i k0
    field_simp
    linear_combination this
  simp only [Matrix.mulVec, dotProduct, Pi.smul_apply, smul_eq_mul, E11Quadrik.Lf,
    Fin.sum_univ_three]
  rw [hrow 0, hrow 1, hrow 2]
  ring

/-- **Astra §5, fourth paragraph** ("R=(X,Y,0,0), j=Xh₁=Yh₂ mit X,Y binären Formen durch C"):
in the situation of `sec5` there are binary points `q₂`, `q₃` on two different lines through `C`
(other than the line through `C` and `p₀`) and constants `μ₂`, `μ₃` with
`A − μ₂ R = w₂ ⊗ X`, `A − μ₃ R = w₃ ⊗ Y`, `X = C × q₂`, `Y = C × q₃`; both forms vanish at `C` and
not at `p₀`, and they are not proportional. -/
theorem sec5_xy (h2 : (2 : K) = 0) (Ks : Fin 7 → Submodule K (Fin 4 → K))
    (hsum : ∑ q, finrank K (Ks q) ≤ 9) (htop : ⨆ q, Ks q = ⊤)
    (R A : Matrix (Fin 4) (Fin 3) K) (hR2 : 2 ≤ finrank K (LinearMap.range R.mulVecLin))
    (hRK : ∀ q, R *ᵥ pt q ∈ Ks q) (p₀ : Fin 7) (hAK : ∀ q, q ≠ p₀ → A *ᵥ pt q ∈ Ks q)
    (hAp : A *ᵥ pt p₀ ∉ Ks p₀) :
    ∃ C q₂ q₃ : Fin 7, C ≠ p₀ ∧ q₂ ≠ C ∧ q₃ ≠ C ∧ R *ᵥ pt C = 0 ∧ A *ᵥ pt C = 0 ∧
      crs3 (crs3 (pt C) (pt q₂)) (crs3 (pt C) (pt q₃)) ≠ 0 ∧
      E11Quadrik.Lf (crs3 (pt C) (pt q₂)) (pt p₀) ≠ 0 ∧
      E11Quadrik.Lf (crs3 (pt C) (pt q₃)) (pt p₀) ≠ 0 ∧
      ∃ μ₂ μ₃ : K, ∃ w₂ w₃ : Fin 4 → K,
        (∀ x, A *ᵥ x = μ₂ • (R *ᵥ x) + E11Quadrik.Lf (crs3 (pt C) (pt q₂)) x • w₂) ∧
        (∀ x, A *ᵥ x = μ₃ • (R *ᵥ x) + E11Quadrik.Lf (crs3 (pt C) (pt q₃)) x • w₃) := by
  obtain ⟨C, hCp, hRC, hAC, hRne, -, hpar, -⟩ :=
    sec5 h2 Ks hsum htop R A hR2 hRK p₀ hAK hAp
  obtain ⟨q₂, q₃, h21, h22, h23, h31, h32, h33, hX⟩ := exists_q23_K (K := K) h2 hCp
  have form (q : Fin 7) (hqC : q ≠ C) (hqp : q ≠ p₀) (hq3 : q ≠ third C p₀) :
      ∃ μ : K, ∃ w : Fin 4 → K, (∀ x, A *ᵥ x = μ • (R *ᵥ x) +
        E11Quadrik.Lf (crs3 (pt C) (pt q)) x • w) ∧
        E11Quadrik.Lf (crs3 (pt C) (pt q)) (pt p₀) ≠ 0 := by
    obtain ⟨μ, hμ⟩ := exists_smul_of_par4 (hRne q hqC) (hpar q hqp hq3)
    obtain ⟨w, hw⟩ := rank_one_form h2 (A - μ • R) (Ne.symm hqC)
      (by rw [Matrix.sub_mulVec, Matrix.smul_mulVec, hAC, hRC, smul_zero, sub_zero])
      (by rw [Matrix.sub_mulVec, Matrix.smul_mulVec, hμ, sub_self])
    have hAx (x : Fin 3 → K) : A *ᵥ x = μ • (R *ᵥ x) + E11Quadrik.Lf (crs3 (pt C) (pt q)) x • w := by
      rw [← hw, Matrix.sub_mulVec, Matrix.smul_mulVec]; abel
    refine ⟨μ, w, hAx, fun h0 => hAp ?_⟩
    rw [hAx, h0, zero_smul, add_zero]
    exact Submodule.smul_mem _ _ (hRK p₀)
  obtain ⟨μ₂, w₂, hA₂, hX₂⟩ := form q₂ h21 h22 h23
  obtain ⟨μ₃, w₃, hA₃, hX₃⟩ := form q₃ h31 h32 h33
  exact ⟨C, q₂, q₃, hCp, h21, h31, hRC, hAC, hX, hX₂, hX₃, μ₂, μ₃, w₂, w₃, hA₂, hA₃⟩

end XY

/-! ## The algorithm: local kernels, the relation, the carrier -/

section Frame

variable {k : Type u} [Field k] {alg : BilinearAlgorithm k 3 2 11 54}
  {M : BilinearAlgorithm (RatFunc k) 3 2 11 54}
  {c : Fin 54 → Fin 3 → Fin 2 → k} {S : Matrix (Fin 3) (Fin 3) k}
  {T : Matrix (Fin 2) (Fin 2) k} {ν : Fin 54 → k}

local notation "F" => RatFunc k
local notation "V" => (Fin 54 → RatFunc k)
local notation "ι" => algebraMap k (RatFunc k)
local notation "ã" => E11Rahmen.aT c S T
local notation "Hᴱ" => Hsp (aVec M) (Jspace M)
local notation "HP₁ᴱ" => mulP1 (aVec M) (Hsp (aVec M) (Jspace M))
local notation "Dᴱ" => E11Sieben.Dloc (aVec M) (Yset M) (Hsp (aVec M) (Jspace M))
local notation "pt" => E11Quadrik.bpt (RatFunc k)

/-- **The local kernels at the seven points** (Astra §3/§4, "Σ dim D_P = 19, ⋂ D_P = 0"), in the
coordinates of a basis `b` of `H`: `K_p = {γ : Σ γ_m b_m = 0 on Y_p}` has `Σ_p dim K_p ≤ 9`, and
the `K_p` span `F⁴`. -/
theorem local_kernels (h2 : (2 : k) = 0) (hF : E11Rahmen.IsFrame alg c S T ν)
    (hm : Slope.Moves alg M) (hs : Scaled M)
    (hP : (Slope.v M, Slope.g M, Slope.d M, Slope.e M, Slope.hStar M, Slope.n M, Slope.s M) =
      Slope.Binary.profileE11) (hk : finrank F HP₁ᴱ = 11) (hu : Slope.Brent.uDim M = 2)
    {b : Fin 4 → V} (hbli : LinearIndependent F b) (hbH : Submodule.span F (Set.range b) = Hᴱ) :
    ∃ Ks : Fin 7 → Submodule F (Fin 4 → F),
      (∀ p γ, γ ∈ Ks p ↔ ∀ t ∈ E11Festigkeit.Ys M S p, ∑ n, γ n * b n t = 0) ∧
      ∑ p, finrank F (Ks p) ≤ 9 ∧ ⨆ p, Ks p = ⊤ := by
  classical
  obtain ⟨h0, -, -, -, -, -, -, dS, -, dH, -⟩ := E11Bridge.e11_data hm hs hP
  set Ys : Fin 7 → Finset (Fin 54) := fun p => E11Festigkeit.Ys M S p with hYs
  set e := Fintype.linearCombination F b with he
  have heinj : Function.Injective e :=
    linearIndependent_iff_injective_fintypeLinearCombination.1 hbli
  have hrange : LinearMap.range e = Hᴱ := by rw [he, Fintype.range_linearCombination, hbH]
  set Kl : Fin 7 → Submodule F V := fun p => Hᴱ ⊓ LinearMap.ker (onSet (Ys p)) with hKl
  set Ks : Fin 7 → Submodule F (Fin 4 → F) := fun p => (Kl p).comap e with hKs
  have hev (γ : Fin 4 → F) (t : Fin 54) : e γ t = ∑ n, γ n * b n t := by
    simp [he, Fintype.linearCombination_apply, Finset.sum_apply]
  have hmemKs (p : Fin 7) (γ : Fin 4 → F) :
      γ ∈ Ks p ↔ ∀ t ∈ Ys p, ∑ n, γ n * b n t = 0 := by
    have hγH : e γ ∈ Hᴱ := hrange ▸ LinearMap.mem_range_self e γ
    change e γ ∈ Hᴱ ⊓ LinearMap.ker (onSet (Ys p)) ↔ _
    rw [Submodule.mem_inf, LinearMap.mem_ker]
    constructor
    · rintro ⟨-, hk0⟩ t ht
      have := congrFun hk0 t
      simp only [onSet_apply, ht, ↓reduceIte, Pi.zero_apply] at this
      rwa [← hev]
    · intro h
      refine ⟨hγH, funext fun t => ?_⟩
      simp only [onSet_apply, Pi.zero_apply]
      split_ifs with ht
      · rw [hev]; exact h t ht
      · rfl
  have hdim (p : Fin 7) :
      finrank F (Ks p) + Dᴱ (E11Sieben.framePt S (E11Quadrik.fano p)) = 4 := by
    have h1 : finrank F (Ks p) = finrank F (Kl p) :=
      E11RangDrei.finrank_comap_of_le heinj (hrange ▸ inf_le_left)
    have h2 := MovingFrame.finrank_map_add_inf_ker (onSet (Ys p)) Hᴱ
    rw [dH] at h2
    unfold E11Sieben.Dloc
    rw [h1, add_comm]
    exact h2
  -- `Σ_P dim H_{Y_P} ≥ 19`, hence `Σ_P dim K_P ≤ 9`
  have hL : finrank F (mulP1 (aVec M) (mulP1 (aVec M) Hᴱ)) = 21 := by
    have := dS
    rwa [← E11Elf.J_eq_HP1 hm hs hP hk] at this
  have hge := E11Sieben.sum_local_ge hm hs hP
  rw [hL, hu] at hge
  have hle7 : ∑ q ∈ E11Sieben.pts (aVec M) (Yset M), Dᴱ q ≤
      ∑ i : Fin 7, Dᴱ (E11Sieben.framePt S (E11Quadrik.fano i)) :=
    calc _ ≤ ∑ q ∈ Finset.univ.image (fun i => E11Sieben.framePt S (E11Quadrik.fano i)), Dᴱ q :=
          Finset.sum_le_sum_of_subset (E11Quadrik.pts_subset_fano hF hm hs)
      _ ≤ _ := Finset.sum_image_le_of_nonneg fun _ _ => Nat.zero_le _
  have hsum28 : ∑ p : Fin 7, (finrank F (Ks p) +
      Dᴱ (E11Sieben.framePt S (E11Quadrik.fano p))) = ∑ _p : Fin 7, 4 :=
    Finset.sum_congr rfl fun p _ => hdim p
  rw [Finset.sum_add_distrib, Finset.sum_const, Finset.card_univ, Fintype.card_fin,
    smul_eq_mul] at hsum28
  have hsumK : ∑ p, finrank F (Ks p) ≤ 9 := by omega
  refine ⟨Ks, hmemKs, hsumK, ?_⟩
  by_cases hne : ∀ p, (Ys p).Nonempty
  · have hsT (p : Fin 7) : E11Quadrik.sTu S p ≠ 0 := by
      obtain ⟨t, ht⟩ := hne p
      exact E11RangDrei.sTu_ne_of_mem hs ht
    have hpts (p : Fin 7) :
        E11Sieben.framePt S (E11Quadrik.fano p) ∈ E11Sieben.pts (aVec M) (Yset M) := by
      obtain ⟨t, ht⟩ := hne p
      obtain ⟨htY, hval⟩ := E11Sieben.mem_Yc.1 ht
      exact hval ▸ E11Sieben.val_mem_pts htY
    have hsum := (E11RangDrei.sum_D_le_CY h2 hF hm hs).trans (E11RangDrei.CY_le hm hs hP hk hu)
    have hsup := E11RangDrei.sup_ker_e11 h2 hF hm hs hP hk hu hsT hpts hsum
    have hmapK (p : Fin 7) : (Ks p).map e = Kl p :=
      Submodule.map_comap_eq_self (hrange ▸ inf_le_left)
    apply Submodule.map_injective_of_injective heinj
    rw [Submodule.map_iSup, Submodule.map_top, hrange]
    simp only [hmapK]
    exact hsup
  · push Not at hne
    obtain ⟨p, hp⟩ := hne
    rw [eq_top_iff]
    intro γ _
    refine Submodule.mem_iSup_of_mem p ((hmemKs p γ).2 fun t ht => ?_)
    rw [hp] at ht
    exact absurd ht (Finset.notMem_empty t)

variable (c S T) in
/-- The evaluation `G ↦ Σ_m (G ã)_m b_m` of a matrix of linear forms on a basis of `H`. -/
def evH (b : Fin 4 → V) : Matrix (Fin 4) (Fin 3) F →ₗ[F] V where
  toFun G := ∑ m, ∑ i, G m i • (ã i * b m)
  map_add' G G' := by
    simp only [Matrix.add_apply, add_smul, Finset.sum_add_distrib]
  map_smul' r G := by
    simp only [Matrix.smul_apply, smul_eq_mul, mul_smul, Finset.smul_sum, RingHom.id_apply]

theorem evH_apply (b : Fin 4 → V) (G : Matrix (Fin 4) (Fin 3) F) (t : Fin 54) :
    evH c S T b G t = ∑ m, b m t * (G *ᵥ fun i => ã i t) m := by
  simp only [evH, LinearMap.coe_mk, AddHom.coe_mk, Finset.sum_apply, Pi.smul_apply,
    Pi.mul_apply, smul_eq_mul, Matrix.mulVec, dotProduct, Finset.mul_sum]
  exact Finset.sum_congr rfl fun m _ => Finset.sum_congr rfl fun i _ => by ring

/-- On `Y_q` the frame vector is `(Sᵀu_q)₀⁻¹ u_q`. -/
theorem evH_on_Ys (hF : E11Rahmen.IsFrame alg c S T ν) (hm : Slope.Moves alg M) (b : Fin 4 → V)
    (G : Matrix (Fin 4) (Fin 3) F) {q : Fin 7} {t : Fin 54} (ht : t ∈ E11Festigkeit.Ys M S q) :
    evH c S T b G t = (ι (E11Quadrik.sTu S q))⁻¹ * ∑ n, (G *ᵥ pt q) n * b n t := by
  have hA : (fun i => ã i t) = (ι (E11Quadrik.sTu S q))⁻¹ • pt q := by
    funext n
    rw [E11Quadrik.aT_on_Yc hF hm ht n]
    rfl
  rw [evH_apply, hA, Matrix.mulVec_smul, Finset.mul_sum]
  exact Finset.sum_congr rfl fun m _ => by simp only [Pi.smul_apply, smul_eq_mul]; ring

/-- **The relation**: some `R ≠ 0` with `Σ_m (R ã)_m b_m = 0`, and `R` has rank at least two
(Astra §4, first paragraph, and K35a). -/
theorem exists_rel (hF : E11Rahmen.IsFrame alg c S T ν) (hm : Slope.Moves alg M) (hs : Scaled M)
    (hP : (Slope.v M, Slope.g M, Slope.d M, Slope.e M, Slope.hStar M, Slope.n M, Slope.s M) =
      Slope.Binary.profileE11) (hk : finrank F HP₁ᴱ = 11)
    {b : Fin 4 → V} (hbli : LinearIndependent F b) (hbH : Submodule.span F (Set.range b) = Hᴱ) :
    ∃ R : Matrix (Fin 4) (Fin 3) F, evH c S T b R = 0 ∧
      2 ≤ finrank F (LinearMap.range R.mulVecLin) := by
  obtain ⟨h0, -, -, -, -, -, dJ, -⟩ := E11Bridge.e11_data hm hs hP
  have hJ : Jspace M = mulP1 ã Hᴱ := by
    rw [E11Quadrik.mulP1_aT_eq hF hm]
    exact (E11Elf.J_eq_HP1 hm hs hP hk).symm
  have hbmem (m : Fin 4) : b m ∈ Hᴱ := hbH ▸ Submodule.subset_span ⟨m, rfl⟩
  have hrangeJ : LinearMap.range (evH c S T b) ≤ Jspace M := by
    rintro _ ⟨G, rfl⟩
    rw [hJ]
    change ∑ m, ∑ i, G m i • (ã i * b m) ∈ _
    refine Submodule.sum_mem _ fun m _ => Submodule.sum_mem _ fun i _ =>
      Submodule.smul_mem _ _ (mul_mem_mulP1 (hbmem m) i)
  have hdim := LinearMap.finrank_range_add_finrank_ker (evH c S T b)
  rw [Module.finrank_matrix, Module.finrank_self] at hdim
  have hr := Submodule.finrank_mono hrangeJ
  rw [dJ] at hr
  have hker : LinearMap.ker (evH c S T b) ≠ ⊥ := by
    intro h
    rw [h, finrank_bot] at hdim
    simp at hdim
    omega
  obtain ⟨R, hR, hR0⟩ := Submodule.exists_mem_ne_zero_of_ne_bot hker
  refine ⟨R, hR, ?_⟩
  by_contra hlt
  have h1 : finrank F (LinearMap.range R.mulVecLin) ≤ 1 := by omega
  obtain ⟨v, hv⟩ := finrank_le_one_iff.1 h1
  -- `R x = (cc · x) v`
  choose cc hcc using fun i : Fin 3 => hv ⟨R *ᵥ Pi.single i 1, ⟨_, rfl⟩⟩
  have hRx (x : Fin 3 → F) : R *ᵥ x = E11Quadrik.Lf (fun i => cc i) x • (v : Fin 4 → F) := by
    have hx : x = ∑ i, x i • (Pi.single i 1 : Fin 3 → F) := by
      funext j; simp [Finset.sum_apply, Pi.single_apply]
    conv_lhs => rw [hx]
    rw [Matrix.mulVec_sum]
    simp only [Matrix.mulVec_smul]
    have e (i : Fin 3) : R *ᵥ Pi.single i 1 = cc i • (v : Fin 4 → F) := by
      have := congrArg Subtype.val (hcc i)
      simpa using this.symm
    simp only [e, smul_smul, ← Finset.sum_smul, E11Quadrik.Lf, Fin.sum_univ_three]
    congr 1; ring
  have hcc0 : (fun i => cc i) ≠ 0 := by
    intro h
    apply hR0
    ext m i
    have := congrFun (hRx (Pi.single i 1)) m
    simp [h, E11Quadrik.Lf] at this
    simpa [Matrix.mulVec, dotProduct, Pi.single_apply] using this
  have hv0 : (v : Fin 4 → F) ≠ 0 := by
    intro h
    apply hR0
    ext m i
    have := congrFun (hRx (Pi.single i 1)) m
    simp [h] at this
    simpa [Matrix.mulVec, dotProduct, Pi.single_apply] using this
  -- `h = Σ v_m b_m ∈ H` is annihilated by a linear form
  set h := ∑ m, (v : Fin 4 → F) m • b m with hh
  have hhH : h ∈ Hᴱ := Submodule.sum_mem _ fun m _ => Submodule.smul_mem _ _ (hbmem m)
  have hh0 : h ≠ 0 := by
    intro h'
    apply hv0
    have := Fintype.linearIndependent_iff.1 hbli (v : Fin 4 → F) h'
    funext m; exact this m
  set ST : Matrix (Fin 3) (Fin 3) F := (E11Rahmen.SF S)ᵀ with hST
  have hu' : IsUnit (E11Rahmen.SF S).det := E11Rahmen.isUnit_det_SF hF.2.1
  have haS (t : Fin 54) : (fun i => aVec M i t) = ST *ᵥ (fun i => ã i t) := by
    funext i
    rw [E11Rahmen.aVec_eq hF hm i t]
    simp only [hST, Matrix.mulVec, dotProduct, Matrix.transpose_apply, E11Rahmen.SF_apply]
  set z := (E11Rahmen.SF S)⁻¹ *ᵥ (fun i => cc i) with hz
  have hLf (t : Fin 54) : E11Quadrik.Lf z (fun i => aVec M i t) =
      E11Quadrik.Lf (fun i => cc i) (fun i => ã i t) := by
    rw [haS, hST, E11RangDrei.Lf_mulVec, hz, Matrix.mulVec_mulVec,
      Matrix.mul_nonsing_inv _ hu', Matrix.one_mulVec]
  have hz0 : z ≠ 0 := by
    intro h'
    apply hcc0
    have : E11Rahmen.SF S *ᵥ z = fun i => cc i := by
      rw [hz, Matrix.mulVec_mulVec, Matrix.mul_nonsing_inv _ hu', Matrix.one_mulVec]
    rw [← this, h', Matrix.mulVec_zero]
  set D : MvPolynomial (Fin 3) F := ∑ i, MvPolynomial.C (z i) * MvPolynomial.X i with hDdef
  have hDh : D.IsHomogeneous 1 :=
    MvPolynomial.IsHomogeneous.sum _ _ _ fun i _ => MvPolynomial.isHomogeneous_C_mul_X _ i
  have hD0 : D ≠ 0 := by
    intro h'
    apply hz0
    funext i
    have := congrArg (MvPolynomial.eval (Pi.single i 1)) h'
    simpa [hDdef, Pi.single_apply] using this
  have hhS : h ∈ mulP1 (aVec M) (Jspace M) := by
    have hhJ : h ∈ Jspace M := MovingFrame.mulP1_Hsp_le _ (by
      have := mul_mem_mulP1 (a := aVec M) hhH 0
      rwa [h0, one_mul] at this)
    have := mul_mem_mulP1 (a := aVec M) hhJ 0
    rwa [h0, one_mul] at this
  apply hh0
  refine E11Elf.no_annihilator hm hs hP hk hDh hD0 hhS ?_
  funext t
  have et := congrFun hR t
  rw [evH_apply, Pi.zero_apply] at et
  simp only [hRx, Pi.smul_apply, smul_eq_mul] at et
  simp only [hDdef, map_sum, map_mul, MvPolynomial.aeval_C, MvPolynomial.aeval_X,
    Pi.mul_apply, Finset.sum_apply, Pi.zero_apply, hh, Pi.smul_apply, smul_eq_mul]
  simp only [Pi.algebraMap_apply, Algebra.algebraMap_self, RingHom.id_apply]
  have e2 : ∑ i, z i * aVec M i t = E11Quadrik.Lf (fun i => cc i) (fun i => ã i t) := by
    rw [← hLf]; simp [E11Quadrik.Lf, Fin.sum_univ_three]
  rw [e2, Finset.mul_sum]
  rw [← et]
  exact Finset.sum_congr rfl fun m _ => by ring

/-- **Astra §5, paragraphs 1–4, at the algorithm**: a nonzero `f ∈ J` carried on `Y` only in
the point class `Y_p` has the normal form `f = X·h₁ = Y·h₂` with `h₁, h₂ ∈ H` and two
independent binary lines `X = C × q₂`, `Y = C × q₃` through a binary point `C ≠ p`, both off `p`.
Here `X·h` is the function `t ↦ X(ã(t)) h(t)`. -/
theorem normal_form (h2 : (2 : k) = 0) (hF : E11Rahmen.IsFrame alg c S T ν)
    (hm : Slope.Moves alg M) (hs : Scaled M)
    (hP : (Slope.v M, Slope.g M, Slope.d M, Slope.e M, Slope.hStar M, Slope.n M, Slope.s M) =
      Slope.Binary.profileE11) (hk : finrank F HP₁ᴱ = 11) (hu : Slope.Brent.uDim M = 2)
    {p : Fin 7} {f : V} (hfJ : f ∈ Jspace M) (hf0 : f ≠ 0)
    (hcar : E11Festigkeit.CarriedAt M S p f) :
    ∃ C q₂ q₃ : Fin 7, C ≠ p ∧ q₂ ≠ C ∧ q₃ ≠ C ∧
      crs3 (crs3 (pt C) (pt q₂)) (crs3 (pt C) (pt q₃)) ≠ 0 ∧
      E11Quadrik.Lf (crs3 (pt C) (pt q₂)) (pt p) ≠ 0 ∧
      E11Quadrik.Lf (crs3 (pt C) (pt q₃)) (pt p) ≠ 0 ∧
      ∃ h₁ ∈ Hᴱ, ∃ h₂ ∈ Hᴱ, ∀ t,
        f t = E11Quadrik.Lf (crs3 (pt C) (pt q₂)) (fun i => ã i t) * h₁ t ∧
        f t = E11Quadrik.Lf (crs3 (pt C) (pt q₃)) (fun i => ã i t) * h₂ t := by
  classical
  obtain ⟨-, -, -, -, -, -, -, -, -, dH, -⟩ := E11Bridge.e11_data hm hs hP
  -- a basis of `H`
  have b' : Module.Basis (Fin 4) F Hᴱ := Module.finBasisOfFinrankEq F Hᴱ dH
  obtain ⟨b, hbdef⟩ : ∃ b : Fin 4 → V, b = Hᴱ.subtype ∘ b' := ⟨_, rfl⟩
  have hbli : LinearIndependent F b := by
    rw [hbdef]; exact b'.linearIndependent.map' Hᴱ.subtype (Submodule.ker_subtype _)
  have hbH : Submodule.span F (Set.range b) = Hᴱ := by
    rw [hbdef, Set.range_comp, Submodule.span_image, b'.span_eq, Submodule.map_top,
      Submodule.range_subtype]
  have hbmem (m : Fin 4) : b m ∈ Hᴱ := by rw [hbdef]; exact (b' m).2
  obtain ⟨Ks, hmemKs, hsum, htop⟩ := local_kernels h2 hF hm hs hP hk hu hbli hbH
  obtain ⟨R, hR, hR2⟩ := exists_rel hF hm hs hP hk hbli hbH
  -- the carrier in coordinates
  have hj : (![f, 0, 0] : Fin 3 → V) ∈ piU 3 (Jspace M) := by
    rw [mem_piU]
    intro i; fin_cases i
    · exact hfJ
    · exact (Jspace M).zero_mem
    · exact (Jspace M).zero_mem
  obtain ⟨L, hL⟩ := E11RangDrei.exists_rep hF hm hs hP hk hbH hj
  set A : Matrix (Fin 4) (Fin 3) F := Matrix.of fun m i => L m 0 i with hA
  have hfA : ∀ t, f t = evH c S T b A t := by
    intro t
    have := congrFun (hL t) 0
    simp only [Matrix.cons_val_zero, Finset.sum_apply, Pi.smul_apply, smul_eq_mul] at this
    rw [this, evH_apply]
    refine Finset.sum_congr rfl fun m _ => ?_
    simp [hA, Matrix.mulVec, dotProduct]
  have hsT {q : Fin 7} {t : Fin 54} (ht : t ∈ E11Festigkeit.Ys M S q) :
      ι (E11Quadrik.sTu S q) ≠ 0 :=
    (map_ne_zero _).2 (E11RangDrei.sTu_ne_of_mem hs ht)
  have hzero (G : Matrix (Fin 4) (Fin 3) F) (q : Fin 7)
      (hG : ∀ t ∈ E11Festigkeit.Ys M S q, evH c S T b G t = 0) : G *ᵥ pt q ∈ Ks q := by
    rw [hmemKs]
    intro t ht
    have e := hG t ht
    rw [evH_on_Ys hF hm b G ht] at e
    exact (mul_eq_zero.1 e).resolve_left (inv_ne_zero (hsT ht))
  have hRK (q : Fin 7) : R *ᵥ pt q ∈ Ks q :=
    hzero R q fun t _ => by rw [hR]; rfl
  have hAK (q : Fin 7) (hq : q ≠ p) : A *ᵥ pt q ∈ Ks q :=
    hzero A q fun t ht => by
      rw [← hfA]
      exact hcar t (E11Festigkeit.Ys_sub q ht) fun h' => E11Festigkeit.Ys_disj hF hs hq ht h'
  have hAp : A *ᵥ pt p ∉ Ks p := by
    intro hmem
    rw [hmemKs] at hmem
    apply hf0
    refine E11Elf.eq_zero_of_onY hm hs hP hfJ ?_
    funext t
    simp only [onSet_apply, Pi.zero_apply]
    split_ifs with htY
    · obtain ⟨q, hq⟩ := E11Festigkeit.Ys_cover hF hm hs htY
      by_cases hqp : q = p
      · subst hqp
        rw [hfA, evH_on_Ys hF hm b A hq, hmem t hq, mul_zero]
      · exact hcar t htY fun h' => E11Festigkeit.Ys_disj hF hs hqp hq h'
    · rfl
  have h2F : (2 : F) = 0 := by
    rw [show (2 : F) = ι 2 from (map_ofNat ι 2).symm, h2, map_zero]
  obtain ⟨C, q₂, q₃, hCp, hq₂, hq₃, -, -, hXY, hX, hY, μ₂, μ₃, w₂, w₃, hA₂, hA₃⟩ :=
    sec5_xy h2F Ks hsum htop R A hR2 hRK p hAK hAp
  have hform (μ : F) (X : Fin 3 → F) (w : Fin 4 → F)
      (hAx : ∀ x, A *ᵥ x = μ • (R *ᵥ x) + E11Quadrik.Lf X x • w) (t : Fin 54) :
      f t = E11Quadrik.Lf X (fun i => ã i t) * (∑ m, w m • b m) t := by
    rw [hfA, evH_apply, Finset.sum_apply]
    have e0 := congrFun hR t
    rw [evH_apply, Pi.zero_apply] at e0
    simp only [hAx, Pi.add_apply, Pi.smul_apply, smul_eq_mul, mul_add, Finset.sum_add_distrib,
      Finset.mul_sum]
    have e1 : ∑ m, b m t * (μ * (R *ᵥ fun i => ã i t) m) =
        μ * ∑ m, b m t * (R *ᵥ fun i => ã i t) m := by
      rw [Finset.mul_sum]; exact Finset.sum_congr rfl fun m _ => by ring
    rw [e1, e0, mul_zero, zero_add]
    exact Finset.sum_congr rfl fun m _ => by ring
  have hHmem (w : Fin 4 → F) : ∑ m, w m • b m ∈ Hᴱ :=
    Submodule.sum_mem _ fun m _ => Submodule.smul_mem _ _ (hbmem m)
  exact ⟨C, q₂, q₃, hCp, hq₂, hq₃, hXY, hX, hY, _, hHmem w₂, _, hHmem w₃,
    fun t => ⟨hform μ₂ _ w₂ hA₂ t, hform μ₃ _ w₃ hA₃ t⟩⟩

/-- **The normal form in the case `(11, 21)` with `u = 2`** (Astra §5, end of paragraph 4):
a nonzero fixed `j = Σ Λ_j q_j ∈ J`, `Λ` over `k`, carried in one point class `Y_p`, with
`j = X·h₁ = Y·h₂` as in `normal_form`. -/
theorem exists_normal_form (h2 : (2 : k) = 0) (hF : E11Rahmen.IsFrame alg c S T ν)
    (hm : Slope.Moves alg M) (hs : Scaled M)
    (hP : (Slope.v M, Slope.g M, Slope.d M, Slope.e M, Slope.hStar M, Slope.n M, Slope.s M) =
      Slope.Binary.profileE11) (hk : finrank F HP₁ᴱ = 11) (hu : Slope.Brent.uDim M = 2) :
    ∃ p : Fin 7, ∃ Λ : Fin 11 → k, (∑ j, ι (Λ j) • qVec M j) ≠ 0 ∧
      E11Festigkeit.CarriedAt M S p (∑ j, ι (Λ j) • qVec M j) ∧
      ∃ C q₂ q₃ : Fin 7, C ≠ p ∧ q₂ ≠ C ∧ q₃ ≠ C ∧
        crs3 (crs3 (pt C) (pt q₂)) (crs3 (pt C) (pt q₃)) ≠ 0 ∧
        E11Quadrik.Lf (crs3 (pt C) (pt q₂)) (pt p) ≠ 0 ∧
        E11Quadrik.Lf (crs3 (pt C) (pt q₃)) (pt p) ≠ 0 ∧
        ∃ h₁ ∈ Hᴱ, ∃ h₂ ∈ Hᴱ, ∀ t,
          (∑ j, ι (Λ j) • qVec M j) t =
              E11Quadrik.Lf (crs3 (pt C) (pt q₂)) (fun i => ã i t) * h₁ t ∧
          (∑ j, ι (Λ j) • qVec M j) t =
              E11Quadrik.Lf (crs3 (pt C) (pt q₃)) (fun i => ã i t) * h₂ t := by
  obtain ⟨p, Λ, hf0, hcar⟩ := E11Festigkeit.exists_fixed_carrier h2 hF hm hs hP hk hu
  have hfJ : (∑ j, ι (Λ j) • qVec M j) ∈ Jspace M := (mem_Jspace M).2 ⟨_, rfl⟩
  exact ⟨p, Λ, hf0, hcar, normal_form h2 hF hm hs hP hk hu hfJ hf0 hcar⟩

end Frame

end YangBounds.E11RangEins
