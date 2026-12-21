module

public import YangBounds.K5Restrict

@[expose] public section

/-! # K6: point directness and `PointS1` at `m = 10`

Außerhalb der Stufen, ungeprüft, kein Status.

Prose source: `erkundung/a10-a12/fable-beweisarchitektur.md`, §4 (Lemma H, Lemma P, the
inequality taken over from Astra `codex-astra-a11-a12-f2.md` §3, Folgerung P1) and §3
(Folgerung S2).

For a colour `c` and a point `P` let `G_{P,c}` be the span of the right values `R_t(c)` of the
rank-two terms with point `P` at colour `c` (`Gsp`). Write `S_c = Σ_P P ⊗ G_{P,c}` and
`W_c = Σ_P G_{P,c}`; here both are spans over the finite set `Fall` of all pairs `(P, g)` with
`g ∈ G_{P,c}` (`Sof`, `Wof`). Fable's `r_c` is `dim S_c`, `w_c` is `dim W_c`.

* **Lemma H** (`lemH`, `para`): seven vectors `w_P` with `Σ_P P ⊗ w_P = 0` are affine in `P`.
  The finite core (`lemH_fin`) is checked by `decide +kernel` coordinate by coordinate.
* **Lemma Q** (`lemQ`): under S2, a relation `Σ_P P ⊗ w_P = 0` with `w_P ∈ G_{P,c}` that
  vanishes at two points vanishes everywhere.
* **Lemma P** in the form `dim W_c + 2 ≤ dim S_c` (`two_add_finrank_W_le`): a nonzero relation
  gives `|A| − 1` independent pure tensors (`A` the points with `w_P ≠ 0`) whose right factors
  span at most `|A| − 3` dimensions; an extension lemma (`ext_le`, pure tensors added one by
  one) carries the gap of two to all of `S_c`. Without a relation the same lemma gives
  `dim W_c ≤ dim S_c` (`finrank_W_le_S`).
* **Astra's inequality** in the form `|Ω| + dim S_c ≤ 3 dim W_c` (`card_add_finrank_S_le`), for
  every tight algorithm: every class has a representative with right factor in `W_c`, and the
  classes are independent modulo `V₀` (`exists_dual`, from (T2)).
* **P1 at `m = 10`** (`ten_point_direct`): with `Σ_c dim S_c ≤ 19` (S1 for `U′ = X`) the four
  inequalities leave no room for a nonzero relation.
* **`ten_pointS1`**: `PointS1` for every algorithm of length 49 for `⟨3,2,10⟩` over `ZMod 2`. -/

namespace YangBounds.A10

open Finset Module

/-! ## Pure tensors -/

section Pure

variable {m : ℕ}

/-- `w ↦ u ⊗ w ∈ E = F₂^{3×m}`. -/
def outerL (u : Fin 3 → ZMod 2) : (Fin m → ZMod 2) →ₗ[ZMod 2] E m where
  toFun w p := u p.1 * w p.2
  map_add' w w' := by funext p; simp [mul_add]
  map_smul' a w := by funext p; simp only [Pi.smul_apply, smul_eq_mul, RingHom.id_apply]; ring

theorem outerL_apply (u : Fin 3 → ZMod 2) (w : Fin m → ZMod 2) (p : Fin 3 × Fin m) :
    outerL u w p = u p.1 * w p.2 := rfl

/-- Contraction of `E` with a covector `f` of `F₂³`. -/
def contr (f : Fin 3 → ZMod 2) : E m →ₗ[ZMod 2] (Fin m → ZMod 2) where
  toFun M j := ∑ i, f i * M (i, j)
  map_add' M M' := by funext j; simp [mul_add, sum_add_distrib]
  map_smul' a M := by
    funext j
    simp only [Pi.smul_apply, smul_eq_mul, RingHom.id_apply]
    rw [Finset.mul_sum]
    exact sum_congr rfl fun i _ => by ring

theorem contr_outer (f u : Fin 3 → ZMod 2) (w : Fin m → ZMod 2) :
    contr f (outerL u w) = (∑ i, f i * u i) • w := by
  funext j
  simp only [contr, outerL, LinearMap.coe_mk, AddHom.coe_mk, Pi.smul_apply, smul_eq_mul]
  rw [Finset.sum_mul]
  exact sum_congr rfl fun i _ => by ring

set_option maxRecDepth 100000 in
theorem exists_cov : ∀ P : Fin 8, P ≠ 0 → ∃ f : Fin 3 → ZMod 2, ∑ i, f i * decode P i = 1 := by
  decide +kernel

theorem exists_contr {P : Fin 8} (hP : P ≠ 0) :
    ∃ f : Fin 3 → ZMod 2, ∀ w : Fin m → ZMod 2, contr f (outerL (decode P) w) = w := by
  obtain ⟨f, hf⟩ := exists_cov P hP
  exact ⟨f, fun w => by rw [contr_outer, hf, one_smul]⟩

theorem outer_eq_zero {P : Fin 8} (hP : P ≠ 0) {w : Fin m → ZMod 2}
    (h : outerL (decode P) w = 0) : w = 0 := by
  obtain ⟨f, hf⟩ := exists_contr (m := m) hP
  rw [← hf w, h, map_zero]

theorem outer_inj_left {u u' : Fin 3 → ZMod 2} {w : Fin m → ZMod 2} (hw : w ≠ 0)
    (h : outerL u w = outerL u' w) : u = u' := by
  obtain ⟨j, hj⟩ := Function.ne_iff.mp hw
  have hj1 : w j = 1 := by
    have : ∀ x : ZMod 2, x ≠ 0 → x = 1 := by decide
    exact this _ hj
  funext i
  have := congrFun h (i, j)
  simpa [outerL_apply, hj1] using this

set_option maxRecDepth 100000 in
theorem decode_inj : ∀ P Q : Fin 8, decode P = decode Q → P = Q := by decide +kernel

set_option maxRecDepth 100000 in
theorem xor_ne_zero : ∀ P Q : Fin 8, P ≠ Q → P ^^^ Q ≠ 0 := by decide +kernel

set_option maxRecDepth 100000 in
theorem xor3_ne_zero : ∀ P Q R : Fin 8, R ≠ P ^^^ Q → P ^^^ Q ^^^ R ≠ 0 := by decide +kernel

set_option maxRecDepth 100000 in
theorem xor3_ne : ∀ P Q R : Fin 8, P ≠ Q → R ≠ P ^^^ Q ^^^ R := by decide +kernel

/-- Two different nonzero vectors in a subspace over `F₂` force dimension two. -/
theorem two_le_finrank {V : Type*} [AddCommGroup V] [Module (ZMod 2) V]
    [FiniteDimensional (ZMod 2) V] (M : Submodule (ZMod 2) V) {x y : V} (hx : x ∈ M)
    (hy : y ∈ M) (hx0 : x ≠ 0) (hy0 : y ≠ 0) (hxy : x ≠ y) : 2 ≤ finrank (ZMod 2) M := by
  have hny : y ∉ (ZMod 2) ∙ x := by
    intro h
    obtain ⟨a, ha⟩ := Submodule.mem_span_singleton.mp h
    have : ∀ a : ZMod 2, a = 0 ∨ a = 1 := by decide
    rcases this a with rfl | rfl
    · exact hy0 (by rw [← ha, zero_smul])
    · exact hxy (by rw [← ha, one_smul])
  have hdis : Disjoint ((ZMod 2) ∙ x) ((ZMod 2) ∙ y) :=
    (Submodule.disjoint_span_singleton' hy0).mpr hny
  have e := Submodule.finrank_sup_add_finrank_inf_eq ((ZMod 2) ∙ x) ((ZMod 2) ∙ y)
  rw [hdis.eq_bot, finrank_bot, finrank_span_singleton hx0, finrank_span_singleton hy0] at e
  have hle : (ZMod 2) ∙ x ⊔ (ZMod 2) ∙ y ≤ M :=
    sup_le ((Submodule.span_singleton_le_iff_mem _ _).mpr hx)
      ((Submodule.span_singleton_le_iff_mem _ _).mpr hy)
  have := Submodule.finrank_mono hle
  omega

/-! ## The extension lemma for spans of pure tensors -/

/-- `Σ P ⊗ g` over a finite set of pairs `(P, g)`. -/
noncomputable def Sof (F : Finset (Fin 8 × (Fin m → ZMod 2))) : Submodule (ZMod 2) (E m) :=
  Submodule.span (ZMod 2)
    ((fun x : Fin 8 × (Fin m → ZMod 2) => outerL (decode x.1) x.2) '' (F : Set _))

/-- `Σ g` over a finite set of pairs `(P, g)`. -/
noncomputable def Wof (F : Finset (Fin 8 × (Fin m → ZMod 2))) :
    Submodule (ZMod 2) (Fin m → ZMod 2) :=
  Submodule.span (ZMod 2) ((Prod.snd : Fin 8 × (Fin m → ZMod 2) → _) '' (F : Set _))

theorem Sof_le_comap (F : Finset (Fin 8 × (Fin m → ZMod 2))) (f : Fin 3 → ZMod 2) :
    Sof F ≤ (Wof F).comap (contr f) := by
  rw [Sof, Submodule.span_le]
  rintro _ ⟨x, hx, rfl⟩
  rw [SetLike.mem_coe, Submodule.mem_comap, contr_outer]
  exact Submodule.smul_mem _ _ (Submodule.subset_span ⟨x, hx, rfl⟩)

theorem ext_step (F : Finset (Fin 8 × (Fin m → ZMod 2))) (x : Fin 8 × (Fin m → ZMod 2))
    (hx : x.1 = 0 → x.2 = 0) :
    finrank (ZMod 2) (Wof (insert x F)) + finrank (ZMod 2) (Sof F) ≤
      finrank (ZMod 2) (Sof (insert x F)) + finrank (ZMod 2) (Wof F) := by
  classical
  have hS : Sof (insert x F) = (ZMod 2) ∙ outerL (decode x.1) x.2 ⊔ Sof F := by
    simp only [Sof, coe_insert, Set.image_insert_eq, Submodule.span_insert]
  have hW : Wof (insert x F) = (ZMod 2) ∙ x.2 ⊔ Wof F := by
    simp only [Wof, coe_insert, Set.image_insert_eq, Submodule.span_insert]
  by_cases hmem : outerL (decode x.1) x.2 ∈ Sof F
  · have h1 : Sof (insert x F) = Sof F := by
      rw [hS]; exact sup_eq_right.mpr ((Submodule.span_singleton_le_iff_mem _ _).mpr hmem)
    have hg : x.2 ∈ Wof F := by
      by_cases h0 : x.1 = 0
      · rw [hx h0]; exact zero_mem _
      · obtain ⟨f, hf⟩ := exists_contr (m := m) h0
        have := Sof_le_comap F f hmem
        rwa [Submodule.mem_comap, hf] at this
    have h2 : Wof (insert x F) = Wof F := by
      rw [hW]; exact sup_eq_right.mpr ((Submodule.span_singleton_le_iff_mem _ _).mpr hg)
    rw [h1, h2]; omega
  · have hne : outerL (decode x.1) x.2 ≠ 0 := fun h => hmem (h ▸ zero_mem _)
    have hdis : Disjoint (Sof F) ((ZMod 2) ∙ outerL (decode x.1) x.2) :=
      (Submodule.disjoint_span_singleton' hne).mpr hmem
    have e1 := Submodule.finrank_sup_add_finrank_inf_eq
      ((ZMod 2) ∙ outerL (decode x.1) x.2) (Sof F)
    rw [inf_comm, hdis.eq_bot, finrank_bot, finrank_span_singleton hne] at e1
    have e2 := Submodule.finrank_sup_add_finrank_inf_eq ((ZMod 2) ∙ x.2) (Wof F)
    have e3 : finrank (ZMod 2) ((ZMod 2) ∙ x.2) ≤ 1 :=
      (finrank_span_le_card ({x.2} : Set (Fin m → ZMod 2))).trans (by simp)
    rw [hS, hW]
    omega

/-- **Extension lemma**: adding pure tensors raises `dim Σ g` at most as much as `dim Σ P ⊗ g`. -/
theorem ext_le (F J : Finset (Fin 8 × (Fin m → ZMod 2)))
    (hJ : ∀ x ∈ J, x.1 = 0 → x.2 = 0) :
    finrank (ZMod 2) (Wof (J ∪ F)) + finrank (ZMod 2) (Sof F) ≤
      finrank (ZMod 2) (Sof (J ∪ F)) + finrank (ZMod 2) (Wof F) := by
  classical
  revert hJ
  refine Finset.induction_on J (fun _ => by rw [empty_union]; omega) ?_
  intro a J _ ih hJ
  have h1 := ext_step (J ∪ F) a (hJ a (mem_insert_self a J))
  have h2 := ih (fun x hx => hJ x (mem_insert_of_mem hx))
  rw [insert_union]
  omega

end Pure

/-! ## Lemma H, Lemma Q and Lemma P for one colour -/

section Point

variable {m : ℕ}

/-- The points `e₁, e₂, e₃`. -/
def unitPt : Fin 3 → Fin 8 := ![1, 2, 4]

set_option maxRecDepth 100000 in
/-- **Lemma H, finite core** (one coordinate): values with `Σ_P P a_P = 0` are affine. -/
theorem lemH_fin : ∀ a : Fin 8 → ZMod 2, a 0 = 0 → (∀ i : Fin 3, ∑ P, decode P i * a P = 0) →
    ∀ P : Fin 8, P ≠ 0 →
      a P = ∑ i, decode P i * (a (unitPt i) + ∑ Q, a Q) + ∑ Q, a Q := by
  decide +kernel

variable (w : Fin 8 → (Fin m → ZMod 2))

/-- `x₀ = Σ_P w_P`. -/
def sw : Fin m → ZMod 2 := ∑ Q, w Q

/-- `x(e_i) = w_{e_i} + x₀`. -/
def yv (i : Fin 3) : Fin m → ZMod 2 := w (unitPt i) + sw w

/-- The linear part `x`. -/
def xv (v : Fin 3 → ZMod 2) : Fin m → ZMod 2 := ∑ i, v i • yv w i

theorem xv_add (v v' : Fin 3 → ZMod 2) : xv w (v + v') = xv w v + xv w v' := by
  simp [xv, add_smul, sum_add_distrib]

theorem xv_mem (v : Fin 3 → ZMod 2) :
    xv w v ∈ Submodule.span (ZMod 2) (Set.range (yv w)) :=
  sum_mem fun i _ => Submodule.smul_mem _ _ (Submodule.subset_span ⟨i, rfl⟩)

variable {w}

/-- **Lemma H** (Fable §4): `w_P = x(P) + x₀`. -/
theorem lemH (hw0 : w 0 = 0) (hrel : ∑ P, outerL (decode P) (w P) = 0) (P : Fin 8)
    (hP : P ≠ 0) : w P = xv w (decode P) + sw w := by
  funext j
  have h := lemH_fin (fun Q => w Q j) (by simp [hw0]) (fun i => by
    have := congrFun hrel (i, j)
    simpa [outerL_apply, Finset.sum_apply] using this) P hP
  convert h using 1
  simp only [xv, yv, sw, Finset.sum_apply, Pi.add_apply, Pi.smul_apply, smul_eq_mul]

/-- Parallelogram law from Lemma H. -/
theorem para (hw0 : w 0 = 0) (hrel : ∑ P, outerL (decode P) (w P) = 0) {P Q R : Fin 8}
    (hP : P ≠ 0) (hQ : Q ≠ 0) (hR : R ≠ 0) (hS : P ^^^ Q ^^^ R ≠ 0) :
    w P + w Q + w R + w (P ^^^ Q ^^^ R) = 0 := by
  rw [lemH hw0 hrel P hP, lemH hw0 hrel Q hQ, lemH hw0 hrel R hR, lemH hw0 hrel _ hS,
    decode_xor, decode_xor, xv_add, xv_add]
  have h2 : ∀ x : Fin m → ZMod 2, x + x = 0 := two_smul_zmod
  set a := xv w (decode P)
  set b := xv w (decode Q)
  set c := xv w (decode R)
  set s := sw w
  calc a + s + (b + s) + (c + s) + (a + b + c + s)
      = (a + a) + (b + b) + (c + c) + ((s + s) + (s + s)) := by abel
    _ = 0 := by simp [h2]

variable (G : Fin 8 → Submodule (ZMod 2) (Fin m → ZMod 2))

/-- Folgerung S2 for one colour: a nonzero vector lies in at most one `G_P`. -/
def S2 : Prop := ∀ P Q : Fin 8, P ≠ Q → P ≠ 0 → Q ≠ 0 → ∀ u, u ∈ G P → u ∈ G Q → u = 0

variable {G}

/-- **Lemma Q**: a relation in the `G_P` that vanishes at two points vanishes. -/
theorem lemQ (hS2 : S2 G) (hw : ∀ P, w P ∈ G P) (hw0 : w 0 = 0)
    (hrel : ∑ P, outerL (decode P) (w P) = 0) {P Q : Fin 8} (hPQ : P ≠ Q) (hP : P ≠ 0)
    (hQ : Q ≠ 0) (h1 : w P = 0) (h2 : w Q = 0) : ∀ R, w R = 0 := by
  have hv : P ^^^ Q ≠ 0 := xor_ne_zero P Q hPQ
  have hoff : ∀ R, R ≠ P ^^^ Q → w R = 0 := by
    intro R hR
    by_cases hR0 : R = 0
    · rw [hR0]; exact hw0
    have hS : P ^^^ Q ^^^ R ≠ 0 := xor3_ne_zero P Q R hR
    have hRS : R ≠ P ^^^ Q ^^^ R := xor3_ne P Q R hPQ
    have := para hw0 hrel hP hQ hR0 hS
    rw [h1, h2, zero_add, zero_add] at this
    have heq : w (P ^^^ Q ^^^ R) = w R := eq_of_add_eq_zero' this
    exact hS2 R _ hRS hR0 hS (w R) (hw R) (heq ▸ hw _)
  intro R
  by_cases hR : R = P ^^^ Q
  · subst hR
    have hsum : ∑ S, outerL (decode S) (w S) = outerL (decode (P ^^^ Q)) (w (P ^^^ Q)) := by
      rw [Finset.sum_eq_single (P ^^^ Q)]
      · intro S _ hS; rw [hoff S hS, map_zero]
      · simp
    rw [hsum] at hrel
    exact outer_eq_zero hv hrel
  · exact hoff R hR

/-- The coefficient vectors of the relations among the tensors `P ⊗ w_P`. -/
theorem ker_cases (hS2 : S2 G) (hw : ∀ P, w P ∈ G P) (hw0 : w 0 = 0)
    (hrel : ∑ P, outerL (decode P) (w P) = 0) (a : Fin 8 → ZMod 2)
    (ha : ∑ P, a P • outerL (decode P) (w P) = 0) :
    (∀ P, w P ≠ 0 → a P = 0) ∨ (∀ P, w P ≠ 0 → a P = 1) := by
  have d : ∀ x : ZMod 2, x = 0 ∨ x = 1 := by decide
  -- the two relations `a w` and `(a + 1) w`
  have hrel1 : ∑ P, outerL (decode P) (a P • w P) = 0 := by
    simp_rw [map_smul]; exact ha
  have hrel2 : ∑ P, outerL (decode P) ((a P + 1) • w P) = 0 := by
    simp_rw [map_smul, add_smul, one_smul, sum_add_distrib]
    rw [ha, hrel, add_zero]
  have hw1 : ∀ P, a P • w P ∈ G P := fun P => Submodule.smul_mem _ _ (hw P)
  have hw2 : ∀ P, (a P + 1) • w P ∈ G P := fun P => Submodule.smul_mem _ _ (hw P)
  have pc : ∀ P Q : Fin 8, P ≠ Q → P ≠ 0 → Q ≠ 0 → a P = a Q →
      (∀ P, w P ≠ 0 → a P = 0) ∨ (∀ P, w P ≠ 0 → a P = 1) := by
    intro P Q hPQ hP hQ he
    rcases d (a P) with h0 | h1
    · left
      have hz := lemQ (w := fun P => a P • w P) hS2 hw1 (by simp [hw0]) hrel1 hPQ hP hQ
        (by simp [h0]) (by simp [← he, h0])
      intro R hR
      rcases d (a R) with h | h
      · exact h
      · exact absurd (by simpa [h] using hz R) hR
    · right
      have h11 : (1 : ZMod 2) + 1 = 0 := by decide
      have hz := lemQ (w := fun P => (a P + 1) • w P) hS2 hw2 (by simp [hw0]) hrel2 hPQ hP hQ
        (by simp [h1, h11]) (by simp [← he, h1, h11])
      intro R hR
      rcases d (a R) with h | h
      · exact absurd (by simpa [h] using hz R) hR
      · exact h
  have p3 : ∀ x y z : ZMod 2, x = y ∨ x = z ∨ y = z := by decide
  rcases p3 (a 1) (a 2) (a 4) with h | h | h
  · exact pc 1 2 (by decide) (by decide) (by decide) h
  · exact pc 1 4 (by decide) (by decide) (by decide) h
  · exact pc 2 4 (by decide) (by decide) (by decide) h

theorem Sof_image (w : Fin 8 → (Fin m → ZMod 2)) :
    Sof (univ.image fun P => (P, w P)) =
      Submodule.span (ZMod 2) (Set.range fun P => outerL (decode P) (w P)) := by
  classical
  unfold Sof
  congr 1
  ext y
  simp

theorem Wof_image (w : Fin 8 → (Fin m → ZMod 2)) :
    Wof (univ.image fun P => (P, w P)) = Submodule.span (ZMod 2) (Set.range w) := by
  classical
  unfold Wof
  congr 1
  ext y
  simp

/-- **Lemma P, local form**: for a nonzero relation in the `G_P`, the pure tensors `P ⊗ w_P` span
two dimensions more than their right factors. -/
theorem rel_dim (hS2 : S2 G) (hw : ∀ P, w P ∈ G P) (hw0 : w 0 = 0)
    (hrel : ∑ P, outerL (decode P) (w P) = 0) (hne : ∃ P, w P ≠ 0) :
    finrank (ZMod 2) (Wof (univ.image fun P => (P, w P))) + 2 ≤
      finrank (ZMod 2) (Sof (univ.image fun P => (P, w P))) := by
  classical
  rw [Sof_image, Wof_image]
  set Lt := Fintype.linearCombination (ZMod 2) (fun P => outerL (decode P) (w P)) with hLt
  have hrange : LinearMap.range Lt =
      Submodule.span (ZMod 2) (Set.range fun P => outerL (decode P) (w P)) :=
    Fintype.range_linearCombination _ _
  have hLapply : ∀ a, Lt a = ∑ P, a P • outerL (decode P) (w P) := fun a => by
    rw [hLt, Fintype.linearCombination_apply]
  have hrn := LinearMap.finrank_range_add_finrank_ker Lt
  rw [hrange, Module.finrank_fintype_fun_eq_card, Fintype.card_fin] at hrn
  have hkc : ∀ a ∈ LinearMap.ker Lt,
      (∀ P, w P ≠ 0 → a P = 0) ∨ (∀ P, w P ≠ 0 → a P = 1) := fun a ha =>
    ker_cases hS2 hw hw0 hrel a (by rw [← hLapply]; exact ha)
  have d : ∀ x : ZMod 2, x = 0 ∨ x = 1 := by decide
  -- the right factors
  have hWle : Submodule.span (ZMod 2) (Set.range w) ≤
      Submodule.span (ZMod 2) (Set.range (yv w)) ⊔ (ZMod 2) ∙ sw w := by
    rw [Submodule.span_le]
    rintro _ ⟨P, rfl⟩
    by_cases hP : P = 0
    · rw [hP, hw0]; exact zero_mem _
    · rw [lemH hw0 hrel P hP]
      exact Submodule.add_mem_sup (xv_mem w _) (Submodule.mem_span_singleton_self _)
  have hy3 : finrank (ZMod 2) (Submodule.span (ZMod 2) (Set.range (yv w))) ≤ 3 :=
    (finrank_range_le_card _).trans (by simp)
  by_cases hz : ∃ P₀, P₀ ≠ 0 ∧ w P₀ = 0
  · obtain ⟨P₀, hP₀, hwP₀⟩ := hz
    -- `w` vanishes only at `0` and `P₀`
    have hnz : ∀ P, P ≠ 0 → P ≠ P₀ → w P ≠ 0 := by
      intro P hP hPP h
      obtain ⟨Q, hQ⟩ := hne
      exact hQ (lemQ hS2 hw hw0 hrel hPP hP hP₀ h hwP₀ Q)
    -- right factors in `span (range yv)`
    have hs : sw w = xv w (decode P₀) := by
      have := lemH hw0 hrel P₀ hP₀
      rw [hwP₀] at this
      exact eq_of_add_eq_zero' this.symm
    have hW3 : Submodule.span (ZMod 2) (Set.range w) ≤
        Submodule.span (ZMod 2) (Set.range (yv w)) := by
      rw [Submodule.span_le]
      rintro _ ⟨P, rfl⟩
      by_cases hP : P = 0
      · rw [hP, hw0]; exact zero_mem _
      · rw [lemH hw0 hrel P hP, hs, ← xv_add]
        exact xv_mem w _
    have hW := Submodule.finrank_mono hW3
    -- the kernel
    let B : Fin 3 → (Fin 8 → ZMod 2) := ![Pi.single 0 1, Pi.single P₀ 1, fun _ => 1]
    have hker : LinearMap.ker Lt ≤ Submodule.span (ZMod 2) (Set.range B) := by
      intro a ha
      have m0 : B 0 ∈ Submodule.span (ZMod 2) (Set.range B) := Submodule.subset_span ⟨0, rfl⟩
      have m1 : B 1 ∈ Submodule.span (ZMod 2) (Set.range B) := Submodule.subset_span ⟨1, rfl⟩
      have m2 : B 2 ∈ Submodule.span (ZMod 2) (Set.range B) := Submodule.subset_span ⟨2, rfl⟩
      rcases hkc a ha with h | h
      · have key : a = a 0 • B 0 + a P₀ • B 1 := by
          funext P
          simp only [B, Matrix.cons_val_zero, Matrix.cons_val_one, Pi.add_apply, Pi.smul_apply,
            smul_eq_mul, Pi.single_apply]
          by_cases hP : P = 0
          · subst hP; simp [Ne.symm hP₀]
          · by_cases hPP : P = P₀
            · subst hPP; simp [hP]
            · simp [hP, hPP, h P (hnz P hP hPP)]
        rw [key]
        exact add_mem (Submodule.smul_mem _ _ m0) (Submodule.smul_mem _ _ m1)
      · have key : a = (a 0 + 1) • B 0 + (a P₀ + 1) • B 1 + B 2 := by
          funext P
          simp only [B, Matrix.cons_val_zero, Matrix.cons_val_one, Matrix.cons_val_two,
            Pi.add_apply, Pi.smul_apply, smul_eq_mul, Pi.single_apply]
          have h11 : ∀ x : ZMod 2, x + 1 + 1 = x := by decide
          by_cases hP : P = 0
          · subst hP; simp [Ne.symm hP₀, h11]
          · by_cases hPP : P = P₀
            · subst hPP; simp [hP, h11]
            · simp [hP, hPP, h P (hnz P hP hPP)]
        rw [key]
        exact add_mem (add_mem (Submodule.smul_mem _ _ m0) (Submodule.smul_mem _ _ m1)) m2
    have hk := (Submodule.finrank_mono hker).trans (finrank_range_le_card B)
    simp only [Fintype.card_fin] at hk
    omega
  · push Not at hz
    have hnz : ∀ P, P ≠ 0 → w P ≠ 0 := fun P hP h => hz P hP h
    have e := Submodule.finrank_sup_add_finrank_inf_eq
      (Submodule.span (ZMod 2) (Set.range (yv w))) ((ZMod 2) ∙ sw w)
    have e3 : finrank (ZMod 2) ((ZMod 2) ∙ sw w) ≤ 1 :=
      (finrank_span_le_card ({sw w} : Set (Fin m → ZMod 2))).trans (by simp)
    have hW := Submodule.finrank_mono hWle
    let B : Fin 2 → (Fin 8 → ZMod 2) := ![Pi.single 0 1, fun _ => 1]
    have hker : LinearMap.ker Lt ≤ Submodule.span (ZMod 2) (Set.range B) := by
      intro a ha
      have m0 : B 0 ∈ Submodule.span (ZMod 2) (Set.range B) := Submodule.subset_span ⟨0, rfl⟩
      have m1 : B 1 ∈ Submodule.span (ZMod 2) (Set.range B) := Submodule.subset_span ⟨1, rfl⟩
      rcases hkc a ha with h | h
      · have key : a = a 0 • B 0 := by
          funext P
          simp only [B, Matrix.cons_val_zero, Pi.smul_apply, smul_eq_mul, Pi.single_apply]
          by_cases hP : P = 0
          · subst hP; simp
          · simp [hP, h P (hnz P hP)]
        rw [key]
        exact Submodule.smul_mem _ _ m0
      · have key : a = (a 0 + 1) • B 0 + B 1 := by
          funext P
          simp only [B, Matrix.cons_val_zero, Matrix.cons_val_one, Pi.add_apply, Pi.smul_apply,
            smul_eq_mul, Pi.single_apply]
          have h11 : ∀ x : ZMod 2, x + 1 + 1 = x := by decide
          by_cases hP : P = 0
          · subst hP; simp [h11]
          · simp [hP, h P (hnz P hP)]
        rw [key]
        exact add_mem (Submodule.smul_mem _ _ m0) m1
    have hk := (Submodule.finrank_mono hker).trans (finrank_range_le_card B)
    simp only [Fintype.card_fin] at hk
    omega

variable (G) in
open Classical in
/-- All pairs `(P, g)` with `g ∈ G_P`. -/
noncomputable def Fall : Finset (Fin 8 × (Fin m → ZMod 2)) := univ.filter fun x => x.2 ∈ G x.1

theorem mem_Fall {x : Fin 8 × (Fin m → ZMod 2)} : x ∈ Fall G ↔ x.2 ∈ G x.1 := by
  classical
  simp [Fall]

theorem Fall_zero (hG0 : G 0 = ⊥) : ∀ x ∈ Fall G, x.1 = 0 → x.2 = 0 := by
  intro x hx h0
  have := mem_Fall.mp hx
  rw [h0, hG0, Submodule.mem_bot] at this
  exact this

/-- `dim W_c ≤ dim S_c`. -/
theorem finrank_W_le_S (hG0 : G 0 = ⊥) :
    finrank (ZMod 2) (Wof (Fall G)) ≤ finrank (ZMod 2) (Sof (Fall G)) := by
  have h := ext_le ∅ (Fall G) (Fall_zero hG0)
  rw [union_empty] at h
  have e1 : Sof (m := m) ∅ = ⊥ := by simp [Sof]
  have e2 : Wof (m := m) ∅ = ⊥ := by simp [Wof]
  rw [e1, e2, finrank_bot, finrank_bot] at h
  omega

/-- **Lemma P**: a nonzero relation `Σ_P P ⊗ w_P = 0` with `w_P ∈ G_P` gives
`dim W_c + 2 ≤ dim S_c`. -/
theorem two_add_finrank_W_le (hS2 : S2 G) (hG0 : G 0 = ⊥) (hw : ∀ P, w P ∈ G P)
    (hrel : ∑ P, outerL (decode P) (w P) = 0) (hne : ∃ P, w P ≠ 0) :
    finrank (ZMod 2) (Wof (Fall G)) + 2 ≤ finrank (ZMod 2) (Sof (Fall G)) := by
  classical
  have hw0 : w 0 = 0 := by
    have := hw 0
    rwa [hG0, Submodule.mem_bot] at this
  have hsub : (univ.image fun P => (P, w P)) ⊆ Fall G := by
    intro x hx
    obtain ⟨P, -, rfl⟩ := mem_image.mp hx
    exact mem_Fall.mpr (hw P)
  have h := ext_le (univ.image fun P => (P, w P)) (Fall G) (Fall_zero hG0)
  rw [union_eq_left.mpr hsub] at h
  have h2 := rel_dim hS2 hw hw0 hrel hne
  omega

end Point

/-! ## Astra's inequality for tight algorithms -/

section Class

variable {X : Type*} [AddCommGroup X] [Module (ZMod 2) X]
variable {Ω : Type*} [DecidableEq Ω] {fr : Ω → Fin 3 → Fin 8} {R : Ω → Fin 3 → X}

set_option maxRecDepth 100000 in
theorem good_swap : ∀ a b : Fin 8, Valid (fr3 a b) → ∀ c c' : Fin 3, c ≠ c' →
    Good (fun P => if P = fr3 a b c then fr3 a b c' else 0) 1 (fr3 a b) := by
  decide +kernel

/-- Every pair of different colours represents the class of a term. -/
theorem class_rep (b : TestForm X) (hv : ∀ t, Valid (fr t))
    (hRsum : ∀ t, R t 0 + R t 1 + R t 2 = 0) (hdiag : ∀ t c, b.f (fr t c) (R t c) = 0)
    (t : Ω) {c c' : Fin 3} (hcc : c ≠ c') :
    b.f (fr t c') (R t c) = b.f (fr t 0) (R t 1) := by
  have hg := good_swap (fr t 0) (fr t 1) (by rw [← eq_fr3 (hv t)]; exact hv t) c c' hcc
  rw [← eq_fr3 (hv t)] at hg
  have := term_test b hv hRsum hdiag _ 1 t hg
  rw [one_mul] at this
  rw [← this, Finset.sum_eq_single c]
  · simp
  · intro c'' _ hc''
    have : fr t c'' ≠ fr t c := fun h => hc'' (valid_inj _ (hv t) _ _ h)
    simp [this, TestForm.zero_left]
  · simp

end Class

section Concrete

variable {m r : ℕ} (alg : BilinearAlgorithm (ZMod 2) 3 2 m r)

/-- **(T2) as a dual family**: in the tight case every class has a form `N ⊥ V₀` that sees it
and no other class. -/
theorem exists_dual (hI : IndepProducts alg) (h : Fintype.card (OmegaT alg) + r ≤ 6 * m)
    (t₀ : OmegaT alg) : ∃ N ∈ LinearMap.ker (Gm alg).mulVecLin, ∀ t : OmegaT alg,
      (testOf N).f (frameOf alg t 0) (rval alg t 1) = if t = t₀ then 1 else 0 := by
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
  obtain ⟨N, hN⟩ := hsurj (Pi.single ⟨t₀.1, hmem t₀⟩ 1)
  refine ⟨N.1, N.2, fun t => ?_⟩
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

theorem finrank_Wrow (U : Submodule (ZMod 2) (Fin m → ZMod 2)) :
    finrank (ZMod 2) (Wrow U) = 3 * finrank (ZMod 2) U := by
  have hr : LinearMap.range (rowEmb U) = Wrow U := by
    apply le_antisymm
    · rintro _ ⟨u, rfl⟩; exact rowEmb_mem U u
    · intro N hN
      exact ⟨fun i => ⟨fun j => N (i, j), hN i⟩, rfl⟩
  rw [← hr, LinearMap.finrank_range_of_inj (rowEmb_injective U), Module.finrank_pi_fintype]
  simp

/-- The colour spaces `G_{P,c}`. -/
noncomputable abbrev Gc (c : Fin 3) (P : Fin 8) : Submodule (ZMod 2) (Fin m → ZMod 2) :=
  Gsp (frameOf alg) (rval alg) P c

theorem Gc_zero (c : Fin 3) : Gc alg c 0 = ⊥ := by
  rw [Gc, Gsp, Submodule.span_eq_bot]
  rintro _ ⟨t, ht, rfl⟩
  exact absurd ht (valid_ne_zero _ (frame_valid alg t) c)

theorem outer_mem_D {c : Fin 3} {P : Fin 8} {g : Fin m → ZMod 2} (hg : g ∈ Gc alg c P) :
    outerL (decode P) g ∈ Dsp alg c := by
  have : Gc alg c P ≤ (Dsp alg c).comap (outerL (decode P)) := by
    rw [Gc, Gsp, Submodule.span_le]
    rintro _ ⟨t, hP, rfl⟩
    rw [SetLike.mem_coe, Submodule.mem_comap, ← hP]
    have e : outerL (decode (frameOf alg t c)) (rval alg t c) = pv alg t.1 c := by
      funext p
      simp [outerL_apply, frameOf, decode_encode, rval, pv]
    rw [e]
    exact Submodule.subset_span ⟨t.1, rfl⟩
  exact this hg

theorem outer_mem_Wrow {U : Submodule (ZMod 2) (Fin m → ZMod 2)} (u : Fin 3 → ZMod 2)
    {g : Fin m → ZMod 2} (hg : g ∈ U) : outerL u g ∈ Wrow U := by
  intro i
  have : (fun j => outerL u g (i, j)) = u i • g := by funext j; rfl
  rw [this]
  exact U.smul_mem _ hg

theorem Sof_le_D (c : Fin 3) : Sof (Fall (Gc alg c)) ≤ Dsp alg c := by
  rw [Sof, Submodule.span_le]
  rintro _ ⟨x, hx, rfl⟩
  exact outer_mem_D alg (mem_Fall.mp hx)

theorem Sof_le_Wrow (c : Fin 3) : Sof (Fall (Gc alg c)) ≤ Wrow (Wof (Fall (Gc alg c))) := by
  rw [Sof, Submodule.span_le]
  rintro _ ⟨x, hx, rfl⟩
  exact outer_mem_Wrow _ (Submodule.subset_span ⟨x, hx, rfl⟩)

theorem rval_mem_W (c : Fin 3) (t : OmegaT alg) : rval alg t c ∈ Wof (Fall (Gc alg c)) :=
  Submodule.subset_span ⟨(frameOf alg t c, rval alg t c),
    mem_Fall.mpr (Submodule.subset_span ⟨t, rfl, rfl⟩), rfl⟩

theorem ne_add_one : ∀ c : Fin 3, c ≠ c + 1 := by decide

/-- **Astra's inequality** `m + 1 ≤ 3 w_c − r_c` in the form `|Ω| + dim S_c ≤ 3 dim W_c`. -/
theorem card_add_finrank_S_le (hI : IndepProducts alg)
    (h : Fintype.card (OmegaT alg) + r ≤ 6 * m) (c : Fin 3) :
    Fintype.card (OmegaT alg) + finrank (ZMod 2) (Sof (Fall (Gc alg c))) ≤
      3 * finrank (ZMod 2) (Wof (Fall (Gc alg c))) := by
  classical
  have hd := fun t₀ => exists_dual alg hI h t₀
  choose N hN hval using hd
  set W := Wof (Fall (Gc alg c))
  set S := Sof (Fall (Gc alg c))
  let Φ : E m →ₗ[ZMod 2] (OmegaT alg → ZMod 2) :=
    { toFun := fun M t₀ => ∑ p, N t₀ p * M p
      map_add' := fun M M' => by funext t₀; simp [mul_add, sum_add_distrib]
      map_smul' := fun a M => by
        funext t₀
        simp only [Pi.smul_apply, smul_eq_mul, RingHom.id_apply]
        rw [Finset.mul_sum]
        exact sum_congr rfl fun p _ => by ring }
  have hΦ : ∀ M t₀, Φ M t₀ = ∑ p, N t₀ p * M p := fun _ _ => rfl
  have hΦpv : ∀ (t : Fin r) t₀, Φ (pv alg t c) t₀ = 0 := by
    intro t t₀
    rw [hΦ, ← qf_perp alg (hN t₀) t c]
    simp only [Qf, pv]
    exact sum_congr rfl fun p _ => by ring
  have hSker : S ≤ LinearMap.ker Φ := by
    refine (Sof_le_D alg c).trans ?_
    rw [Dsp, Submodule.span_le]
    rintro _ ⟨t, rfl⟩
    rw [SetLike.mem_coe, LinearMap.mem_ker]
    funext t₀
    exact hΦpv t t₀
  -- the class representatives with right factor in `W`
  set c' := c + 1
  have hq : ∀ t t₀ : OmegaT alg,
      Φ (outerL (leftVal alg t.1 c') (rightVal alg t.1 c)) t₀ = if t = t₀ then 1 else 0 := by
    intro t t₀
    have hb := class_rep (testOf (N t₀)) (frame_valid alg) (rightVal_sum alg)
      (testSet_diag alg _ ⟨N t₀, hN t₀, rfl⟩) t (ne_add_one c)
    rw [hval t₀ t] at hb
    rw [← hb, hΦ]
    simp only [testOf, AddMonoidHom.coe_mk, ZeroHom.coe_mk, frameOf, rval, decode_encode, Qf,
      outerL_apply]
    exact sum_congr rfl fun p _ => by ring
  set Y := Wrow W
  let Ψ := Φ.domRestrict Y
  have hsurj : LinearMap.range Ψ = ⊤ := by
    rw [LinearMap.range_eq_top]
    intro y
    refine ⟨⟨∑ t, y t • outerL (leftVal alg t.1 c') (rightVal alg t.1 c), ?_⟩, ?_⟩
    · exact sum_mem fun t _ => Y.smul_mem _ (outer_mem_Wrow _ (rval_mem_W alg c t))
    · funext t₀
      simp only [Ψ, LinearMap.domRestrict_apply, map_sum, map_smul, Finset.sum_apply,
        Pi.smul_apply, smul_eq_mul, hq]
      simp
  have hrn := LinearMap.finrank_range_add_finrank_ker Ψ
  rw [hsurj, finrank_top, Module.finrank_fintype_fun_eq_card, finrank_Wrow] at hrn
  have hSY : S ≤ Y := Sof_le_Wrow alg c
  have hk : S.comap Y.subtype ≤ LinearMap.ker Ψ := by
    intro x hx
    rw [LinearMap.mem_ker, LinearMap.domRestrict_apply]
    exact hSker hx
  have hS := Submodule.finrank_mono hk
  rw [(Submodule.comapSubtypeEquivOfLe hSY).finrank_eq] at hS
  omega

end Concrete

/-! ## `m = 10` -/

/-- **S2 at `m = 10`.** -/
theorem ten_S2 (alg : BilinearAlgorithm (ZMod 2) 3 2 10 49) (c : Fin 3) : S2 (Gc alg c) := by
  intro P Q hPQ hP hQ u hu hu'
  by_contra hu0
  have hU : ((ZMod 2) ∙ u) ≠ ⊥ := by
    rw [Ne, Submodule.span_singleton_eq_bot]; exact hu0
  have hs := ten_s1 alg _ hU
  rw [finrank_span_singleton hu0] at hs
  have hsingle := Finset.single_le_sum (f := fun c => finrank (ZMod 2)
    (Dsp alg c ⊓ Wrow ((ZMod 2) ∙ u) : Submodule _ _)) (fun _ _ => Nat.zero_le _)
    (mem_univ c)
  have hmem : ∀ X : Fin 8, u ∈ Gc alg c X →
      outerL (decode X) u ∈ (Dsp alg c ⊓ Wrow ((ZMod 2) ∙ u) : Submodule _ _) := fun X hX =>
    Submodule.mem_inf.mpr ⟨outer_mem_D alg hX,
      outer_mem_Wrow _ (Submodule.mem_span_singleton_self u)⟩
  have h2 := two_le_finrank _ (hmem P hu) (hmem Q hu')
    (fun h => hu0 (outer_eq_zero hP h)) (fun h => hu0 (outer_eq_zero hQ h))
    (fun h => hPQ (decode_inj _ _ (outer_inj_left hu0 h)))
  omega

/-- `Σ_c dim S_c ≤ 2m − 1 = 19` (S1 for `U′ = X`). -/
theorem ten_sum_S (alg : BilinearAlgorithm (ZMod 2) 3 2 10 49) :
    finrank (ZMod 2) (Sof (Fall (Gc alg 0))) + finrank (ZMod 2) (Sof (Fall (Gc alg 1))) +
      finrank (ZMod 2) (Sof (Fall (Gc alg 2))) ≤ 19 := by
  have hs := ten_s1 alg ⊤ top_ne_bot
  rw [finrank_top, Module.finrank_fintype_fun_eq_card, Fintype.card_fin, Fin.sum_univ_three] at hs
  have hle : ∀ c, Sof (Fall (Gc alg c)) ≤ (Dsp alg c ⊓ Wrow ⊤ : Submodule _ _) := fun c =>
    le_inf (Sof_le_D alg c) (fun x _ i => Submodule.mem_top)
  have h0 := Submodule.finrank_mono (hle 0)
  have h1 := Submodule.finrank_mono (hle 1)
  have h2 := Submodule.finrank_mono (hle 2)
  omega

/-- **P1 at `m = 10`** (Fable §4, `e_c = 0`): the sum `Σ_P P ⊗ G_{P,c}` is direct. -/
theorem ten_point_direct (alg : BilinearAlgorithm (ZMod 2) 3 2 10 49) (c : Fin 3)
    (w : Fin 8 → (Fin 10 → ZMod 2)) (hw : ∀ P, w P ∈ Gc alg c P)
    (hrel : ∑ P, outerL (decode P) (w P) = 0) : w = 0 := by
  by_contra hne
  have hne' : ∃ P, w P ≠ 0 := by
    by_contra h
    push Not at h
    exact hne (funext h)
  have hI := indepProducts_of_le alg ten_rank_ge_49
  have h11 := (ten_omega_rval alg).1
  have ht : Fintype.card (OmegaT alg) + 49 ≤ 6 * 10 := by omega
  have hA0 := card_add_finrank_S_le alg hI ht 0
  have hA1 := card_add_finrank_S_le alg hI ht 1
  have hA2 := card_add_finrank_S_le alg hI ht 2
  have hB0 := finrank_W_le_S (Gc_zero alg 0)
  have hB1 := finrank_W_le_S (Gc_zero alg 1)
  have hB2 := finrank_W_le_S (Gc_zero alg 2)
  have hC := ten_sum_S alg
  have hD := two_add_finrank_W_le (ten_S2 alg c) (Gc_zero alg c) hw hrel hne'
  rw [h11] at hA0 hA1 hA2
  fin_cases c <;> simp at hD <;> omega

/-- **`PointS1` at `m = 10`** (Fable's K6 with K5): for every algorithm of length 49 for
`⟨3,2,10⟩` over `ZMod 2`. -/
theorem ten_pointS1 (alg : BilinearAlgorithm (ZMod 2) 3 2 10 49) :
    PointS1 (frameOf alg) (rval alg) := by
  intro U hU G' hG'
  have hs1 := ten_s1 alg U hU
  have key : ∀ c, ∑ P : Fin 8, finrank (ZMod 2) (G' (P, c)) ≤
      finrank (ZMod 2) (Dsp alg c ⊓ Wrow U : Submodule _ _) := by
    intro c
    let Ψ : (∀ P : Fin 8, ↥(G' (P, c))) →ₗ[ZMod 2] E 10 :=
      ∑ P, (outerL (decode P)).comp ((G' (P, c)).subtype.comp (LinearMap.proj P))
    have hΨ : ∀ v, Ψ v = ∑ P, outerL (decode P) (v P : Fin 10 → ZMod 2) := by
      intro v; simp [Ψ]
    have hmem : ∀ (v : ∀ P : Fin 8, ↥(G' (P, c))) P,
        (v P : Fin 10 → ZMod 2) ∈ U ∧ (v P : Fin 10 → ZMod 2) ∈ Gc alg c P := fun v P =>
      Submodule.mem_inf.mp (hG' (P, c) (v P).2)
    have hinj : Function.Injective Ψ := by
      rw [← LinearMap.ker_eq_bot, LinearMap.ker_eq_bot']
      intro v hv
      have := ten_point_direct alg c (fun P => (v P : Fin 10 → ZMod 2))
        (fun P => (hmem v P).2) (by rw [← hΨ]; exact hv)
      funext P
      exact Subtype.ext (congrFun this P)
    have hle : LinearMap.range Ψ ≤ (Dsp alg c ⊓ Wrow U : Submodule _ _) := by
      rintro _ ⟨v, rfl⟩
      rw [hΨ]
      exact Submodule.mem_inf.mpr ⟨sum_mem fun P _ => outer_mem_D alg (hmem v P).2,
        sum_mem fun P _ => outer_mem_Wrow _ (hmem v P).1⟩
    have := Submodule.finrank_mono hle
    rwa [LinearMap.finrank_range_of_inj hinj, Module.finrank_pi_fintype] at this
  have hsum : ∑ g : Fin 8 × Fin 3, finrank (ZMod 2) (G' g) =
      ∑ c, ∑ P : Fin 8, finrank (ZMod 2) (G' (P, c)) := by
    rw [Fintype.sum_prod_type, Finset.sum_comm]
  rw [hsum]
  have := Finset.sum_le_sum fun c (_ : c ∈ univ) => key c
  omega

end YangBounds.A10
