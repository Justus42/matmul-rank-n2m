module
-- Außerhalb der Stufen, ungeprüft, kein Status.

public import YangBounds.B425LineMinor

@[expose] public section

/-!
# `⟨4,2,5⟩`, step B2: the minors of the Koszul matrix

Exploration package `erkundung/n2n/lean/paket-425/`, stage 1 (outside the project stages,
not checked, no status).

Source: the reading `erkundung/opus-gegenlesung-425-b2-minoren.md`, §§1–5 and §7 (Lemmas 12
and 13 of the prose), the statement B1 and the genericity in
`erkundung/chatgpt-425-geschlossene-beweisfassung.md`, §7.2.

## Statement

`b2_plane` is Satz B2 as an algebraic statement with the external inputs as hypotheses:

* `𝔐(X) = k μ_D` with `μ_D ≠ 0` (`hMX`, from B1),
* B1 on generic lines (`hgen`): there is a nonzero polynomial `G(α, β)` such that every line
  `s ↦ s α + β` with `G(α, β) ≠ 0` satisfies `B1Line` (independence, `dim 𝔐(P₂) = 2`, profile
  value `δ = 1`). This is the polynomial form of the genericity (R3),
* the field is infinite.

The matrix is the Koszul matrix `N(ξ)` of the reading (§1.1, the structure of Lemma 5) with
`Φ : k⁴ → Mat_{p × (n+2)}(k)` linear; in the application `p = 26`, `n + 2 = 31`, so the minors of
size `n + 1 = 30` and `n = 29` are those of Lemmas 12 and 13.

Conclusions: there is `x_∞ ≠ 0` such that

1. the linear form `ξ ↦ ξ(x_∞)` divides every minor of size `n + 1` (Lemma 12),
2. all minors of size `n + 1` vanish on `x_∞^⊥` (Lemma 12),
3. some minor of size `n` does not vanish identically on `x_∞^⊥` (Lemma 13, R4).

## Route (deviations from the lemma list of the reading, §7)

* Lower bound (reading §3.2, items 9–11): instead of two generic combinations and a resultant,
  `exists_common_factor` (file `B425Lines.lean`) uses the principal ideal domain `Frac(k[β])[s]`
  and Gauss's lemma; the shear `β ↦ β − s α` turns the common factor into one in `k[ξ]`.
* Upper bound (reading §3.1): the common factor `h` restricted to a second generic line has
  degree `deg h`; it divides `ℓ_i^{n+1} M` for all coordinates `ℓ_i`, two of which are coprime, so
  it divides the minor `M` of degree at most one (`B1Data.exists_linear_mem_span`). Hence
  `deg h = 1`.
* Homogeneity of the minors removes the constant term of `h`.
* R4 (reading §4): on the second generic line the zero of `h` gives a point of `x_∞^⊥` where some
  minor of size `n` is nonzero (`B1Data.exists_minor_ne_zero`).
-/

namespace YangBounds
namespace B425

open Module Submodule Matrix Polynomial

variable {k : Type*} [Field k] {p n : ℕ}

section Aux

/-- A nonzero polynomial over an infinite field has a point where it does not vanish. -/
theorem exists_eval_ne_zero [Infinite k] {σ : Type*} {P : MvPolynomial σ k} (hP : P ≠ 0) :
    ∃ v : σ → k, MvPolynomial.eval v P ≠ 0 := by
  by_contra hc
  push_neg at hc
  exact hP (MvPolynomial.funext fun v => by rw [hc v, map_zero])

theorem rename_ne_zero_of_injective {σ τ : Type*} {f : σ → τ} (hf : Function.Injective f)
    {P : MvPolynomial σ k} (hP : P ≠ 0) : MvPolynomial.rename f P ≠ 0 := fun h =>
  hP (MvPolynomial.rename_injective f hf (by rw [h, map_zero]))

/-- The top homogeneous component of a nonzero polynomial is nonzero. -/
theorem homogeneousComponent_totalDegree_ne_zero {σ : Type*} {P : MvPolynomial σ k}
    (hP : P ≠ 0) : MvPolynomial.homogeneousComponent P.totalDegree P ≠ 0 := by
  have hne : P.support.Nonempty :=
    Finset.nonempty_iff_ne_empty.mpr (by rwa [Ne, MvPolynomial.support_eq_empty])
  obtain ⟨d, hd, hdeg⟩ := Finset.exists_mem_eq_sup P.support hne fun s => s.sum fun _ e => e
  intro h0
  have := congr_arg (fun P : MvPolynomial σ k => P.coeff d) h0
  rw [MvPolynomial.coeff_homogeneousComponent, if_pos] at this
  · exact (MvPolynomial.mem_support_iff.mp hd) (by simpa using this)
  · rw [MvPolynomial.totalDegree, hdeg]
    rfl

/-- Substituting `α` for the first block of variables. -/
theorem eval_bind₁_elim (α β : Fin 4 → k) (G : MvPolynomial (Fin 4 ⊕ Fin 4) k) :
    MvPolynomial.eval β (MvPolynomial.bind₁ (Sum.elim (MvPolynomial.C ∘ α) MvPolynomial.X) G) =
      MvPolynomial.eval (Sum.elim α β) G := by
  induction G using MvPolynomial.induction_on with
  | C a => simp
  | add P Q hP hQ => simp [hP, hQ]
  | mul_X P i hP => cases i <;> simp [hP]

/-- A polynomial of degree one has a zero. -/
theorem exists_eval_eq_zero_of_natDegree_eq_one {q : k[X]} (hq : q.natDegree = 1) :
    ∃ s : k, q.eval s = 0 := by
  have hq0 : q ≠ 0 := by
    rintro rfl
    simp at hq
  have hc : q.coeff 1 ≠ 0 := by
    rw [← hq]
    exact leadingCoeff_ne_zero.mpr hq0
  have e := eq_X_add_C_of_natDegree_le_one hq.le
  set a := q.coeff 1
  set b := q.coeff 0
  refine ⟨-b / a, ?_⟩
  rw [e]
  simp only [eval_add, eval_mul, eval_C, eval_X]
  field_simp
  ring

/-- A coordinate of a line point is nonzero as a polynomial when its direction entry is. -/
theorem lineSubst_X_ne_zero {α β : Fin 4 → k} {i : Fin 4} (hi : α i ≠ 0) :
    lineSubst α β (MvPolynomial.X i) ≠ 0 := by
  intro h
  have := congr_arg (fun q : k[X] => q.coeff 1) h
  simp only [lineSubst_X, coeff_linear_one, Algebra.algebraMap_self, RingHom.id_apply,
    coeff_zero] at this
  exact hi this

/-- Two coordinates with a nonzero `2 × 2` minor are coprime on the line. -/
theorem isCoprime_lineSubst_X {α β : Fin 4 → k} {i i' : Fin 4}
    (h : α i * β i' - α i' * β i ≠ 0) :
    IsCoprime (lineSubst α β (MvPolynomial.X i)) (lineSubst α β (MvPolynomial.X i')) := by
  refine ⟨C (-α i' / (α i * β i' - α i' * β i)), C (α i / (α i * β i' - α i' * β i)), ?_⟩
  have e1 : -α i' / (α i * β i' - α i' * β i) * β i + α i / (α i * β i' - α i' * β i) * β i' =
      1 := by
    field_simp
    ring
  have e2 : -α i' / (α i * β i' - α i' * β i) * α i + α i / (α i * β i' - α i' * β i) * α i' =
      0 := by
    field_simp
    ring
  simp only [lineSubst_X, Algebra.algebraMap_self, RingHom.id_apply]
  calc _ = C (-α i' / (α i * β i' - α i' * β i) * β i +
          α i / (α i * β i' - α i' * β i) * β i') +
        C (-α i' / (α i * β i' - α i' * β i) * α i +
          α i / (α i * β i' - α i' * β i) * α i') * X := by
        simp only [map_add, map_mul]
        ring
    _ = 1 := by rw [e1, e2, map_zero, zero_mul, add_zero, map_one]

/-- The minors are homogeneous: `m(t ξ) = t^r m(ξ)`. -/
theorem eval_smul_det_koszul (Φ : (Fin 4 → k) →ₗ[k] Matrix (Fin p) (Fin (n + 2)) k) {r : ℕ}
    (t : k) (ξ : Fin 4 → k) (f : Fin r → Fin 4 × Fin 4 × Fin p) (g : Fin r → Fin (n + 2)) :
    MvPolynomial.eval (t • ξ) ((koszul Φ).submatrix f g).det =
      t ^ r * MvPolynomial.eval ξ ((koszul Φ).submatrix f g).det := by
  rw [eval_det_koszul, eval_det_koszul, koszulAt_smul,
    show (t • koszulAt Φ ξ).submatrix f g = t • (koszulAt Φ ξ).submatrix f g from rfl, det_smul,
    Fintype.card_fin]

end Aux

/-- **Satz B2** (Lemmas 12 and 13 of the prose, in the form of the reading): with `𝔐(X) = k μ_D`
and B1 on all lines off a hypersurface `G = 0`, there is `x_∞ ≠ 0` such that the linear form
`ξ(x_∞)` divides all minors of size `n + 1` of the Koszul matrix, these minors vanish on
`x_∞^⊥`, and some minor of size `n` does not vanish identically on `x_∞^⊥`. -/
theorem b2_plane [Infinite k] (Φ : (Fin 4 → k) →ₗ[k] Matrix (Fin p) (Fin (n + 2)) k)
    {μD : Fin (n + 2) → k} (hμD : μD ≠ 0) (hMX : ∀ μ, (∀ x, Φ x *ᵥ μ = 0) ↔ μ ∈ k ∙ μD)
    (G : MvPolynomial (Fin 4 ⊕ Fin 4) k) (hG : G ≠ 0)
    (hgen : ∀ α β : Fin 4 → k, MvPolynomial.eval (Sum.elim α β) G ≠ 0 → B1Line Φ α β) :
    ∃ xinf : Fin 4 → k, xinf ≠ 0 ∧
      (∀ (f : Fin (n + 1) → Fin 4 × Fin 4 × Fin p) (g : Fin (n + 1) → Fin (n + 2)),
        (∑ i, MvPolynomial.C (xinf i) * MvPolynomial.X i) ∣ ((koszul Φ).submatrix f g).det) ∧
      (∀ (f : Fin (n + 1) → Fin 4 × Fin 4 × Fin p) (g : Fin (n + 1) → Fin (n + 2))
        (ξ : Fin 4 → k), ξ ⬝ᵥ xinf = 0 → ((koszulAt Φ ξ).submatrix f g).det = 0) ∧
      (∃ (f : Fin n → Fin 4 × Fin 4 × Fin p) (g : Fin n → Fin (n + 2)) (ξ : Fin 4 → k),
        ξ ⬝ᵥ xinf = 0 ∧ ((koszulAt Φ ξ).submatrix f g).det ≠ 0) := by
  classical
  -- the family of minors of size `n + 1`
  let ι := (Fin (n + 1) → Fin 4 × Fin 4 × Fin p) × (Fin (n + 1) → Fin (n + 2))
  let m : ι → MvPolynomial (Fin 4) k := fun fg => ((koszul Φ).submatrix fg.1 fg.2).det
  let top : MvPolynomial (Fin 4) k → MvPolynomial (Fin 4) k := fun P =>
    MvPolynomial.homogeneousComponent P.totalDegree P
  -- a first B1 line, and a nonzero minor
  obtain ⟨v0, hv0⟩ := exists_eval_ne_zero hG
  have hL0 : B1Line Φ (v0 ∘ Sum.inl) (v0 ∘ Sum.inr) :=
    hgen _ _ (by rwa [Sum.elim_comp_inl_inr])
  obtain ⟨d0⟩ := nonempty_b1Data Φ hμD hMX hL0
  obtain ⟨j0, hj0⟩ : ∃ j0, m j0 ≠ 0 := by
    by_contra hc
    push_neg at hc
    obtain ⟨M, hM0, -, hM⟩ := d0.exists_linear_mem_span hMX
    obtain ⟨i, hi⟩ : ∃ i, (v0 ∘ Sum.inl) i ≠ 0 := by
      by_contra h
      push_neg at h
      have := hL0.indep.ne_zero 0
      exact this (funext h)
    have hle : Ideal.span (Set.range fun fg : ι =>
        lineSubst (v0 ∘ Sum.inl) (v0 ∘ Sum.inr) ((koszul Φ).submatrix fg.1 fg.2).det) ≤ ⊥ := by
      rw [Ideal.span_le]
      rintro _ ⟨fg, rfl⟩
      change lineSubst _ _ (m fg) ∈ (⊥ : Ideal _)
      rw [hc fg, map_zero]
      exact Submodule.zero_mem _
    have h0 := hle (hM i)
    rw [Ideal.mem_bot, mul_eq_zero] at h0
    rcases h0 with h0 | h0
    · exact lineSubst_X_ne_zero hi (pow_eq_zero_iff (Nat.succ_ne_zero n) |>.mp h0)
    · exact hM0 h0
  -- the direction `α` of the lower bound
  obtain ⟨v, hv⟩ := exists_eval_ne_zero (mul_ne_zero (mul_ne_zero hG
    (rename_ne_zero_of_injective Sum.inl_injective (homogeneousComponent_totalDegree_ne_zero hj0)))
    (rename_ne_zero_of_injective Sum.inl_injective hj0))
  set α := v ∘ Sum.inl with hα
  rw [map_mul, map_mul, MvPolynomial.eval_rename, MvPolynomial.eval_rename] at hv
  have hvG : MvPolynomial.eval v G ≠ 0 := left_ne_zero_of_mul (left_ne_zero_of_mul hv)
  have htop : MvPolynomial.eval α (top (m j0)) ≠ 0 :=
    right_ne_zero_of_mul (left_ne_zero_of_mul hv)
  have hmα : MvPolynomial.eval α (m j0) ≠ 0 := right_ne_zero_of_mul hv
  have H : ∀ D : MvPolynomial (Fin 4) k, D ≠ 0 → ∃ β : Fin 4 → k,
      MvPolynomial.eval β D ≠ 0 ∧ ∃ s : k, ∀ j, MvPolynomial.eval (s • α + β) (m j) = 0 := by
    intro D hD
    set Gα := MvPolynomial.bind₁ (Sum.elim (MvPolynomial.C ∘ α) MvPolynomial.X) G
    have hGα : Gα ≠ 0 := by
      intro h0
      have h1 := eval_bind₁_elim α (v ∘ Sum.inr) G
      have e : Sum.elim α (v ∘ Sum.inr) = v := Sum.elim_comp_inl_inr v
      change MvPolynomial.eval _ Gα = _ at h1
      rw [e, h0, map_zero] at h1
      exact hvG h1.symm
    obtain ⟨β, hβ⟩ := exists_eval_ne_zero (mul_ne_zero hD hGα)
    rw [map_mul] at hβ
    have hGβ : MvPolynomial.eval (Sum.elim α β) G ≠ 0 := by
      rw [← eval_bind₁_elim]
      exact right_ne_zero_of_mul hβ
    obtain ⟨d⟩ := nonempty_b1Data Φ hμD hMX (hgen α β hGβ)
    obtain ⟨s, hs⟩ := d.exists_point_minors_eq_zero hMX
      ⟨j0.1, j0.2, by rw [← eval_det_koszul]; exact hmα⟩
    exact ⟨β, left_ne_zero_of_mul hβ, s, fun j => by
      change MvPolynomial.eval _ ((koszul Φ).submatrix j.1 j.2).det = 0
      rw [eval_det_koszul]
      exact hs j.1 j.2⟩
  -- the common factor
  obtain ⟨h, hnu, hdvd⟩ := exists_common_factor m j0 hj0 α htop H
  have hh0 : h ≠ 0 := by
    rintro rfl
    exact hj0 (zero_dvd_iff.mp (hdvd j0))
  have htd0 : h.totalDegree ≠ 0 := by
    intro h0
    rw [MvPolynomial.totalDegree_eq_zero_iff_eq_C] at h0
    apply hnu
    rw [h0]
    refine IsUnit.map MvPolynomial.C (Ne.isUnit fun hc => hh0 ?_)
    rw [h0, hc, map_zero]
  -- a second generic line for the upper bound
  obtain ⟨v', hv'⟩ := exists_eval_ne_zero (mul_ne_zero hG
    (rename_ne_zero_of_injective Sum.inl_injective (homogeneousComponent_totalDegree_ne_zero hh0)))
  set α' := v' ∘ Sum.inl with hα'
  set β' := v' ∘ Sum.inr with hβ'
  rw [map_mul, MvPolynomial.eval_rename] at hv'
  have hG' : MvPolynomial.eval (Sum.elim α' β') G ≠ 0 := by
    rw [hα', hβ', Sum.elim_comp_inl_inr]
    exact left_ne_zero_of_mul hv'
  have htop' : MvPolynomial.eval α' (top h) ≠ 0 := right_ne_zero_of_mul hv'
  obtain ⟨d'⟩ := nonempty_b1Data Φ hμD hMX (hgen α' β' hG')
  obtain ⟨M, hM0, hM1, hM⟩ := d'.exists_linear_mem_span hMX
  set hL := lineSubst α' β' h with hhL
  have hdeg := lineSubst_natDegree_le_and_coeff α' β' h le_rfl
  have hLdeg : hL.natDegree = h.totalDegree := by
    refine natDegree_eq_of_le_of_coeff_ne_zero hdeg.1 ?_
    rw [hdeg.2, Algebra.algebraMap_self, RingHom.id_apply]
    exact htop'
  have hLdvd : ∀ i, hL ∣ lineSubst α' β' (MvPolynomial.X i) ^ (n + 1) * M := by
    intro i
    have hle : Ideal.span (Set.range fun fg : ι =>
        lineSubst α' β' ((koszul Φ).submatrix fg.1 fg.2).det) ≤ Ideal.span {hL} := by
      rw [Ideal.span_le]
      rintro _ ⟨fg, rfl⟩
      rw [SetLike.mem_coe, Ideal.mem_span_singleton]
      exact map_dvd _ (hdvd fg)
    exact Ideal.mem_span_singleton.mp (hle (hM i))
  obtain ⟨i, i', hii⟩ := exists_minor2_ne_zero d'.indep
  have hLM : hL ∣ M := by
    obtain ⟨u, w, huw⟩ := (isCoprime_lineSubst_X (β := β') hii).pow (m := n + 1) (n := n + 1)
    rw [← one_mul M, ← huw, add_mul, mul_assoc, mul_assoc]
    exact dvd_add (dvd_mul_of_dvd_right (hLdvd i) _) (dvd_mul_of_dvd_right (hLdvd i') _)
  have htd : h.totalDegree ≤ 1 := by
    rw [← hLdeg]
    exact (Polynomial.natDegree_le_of_dvd hLM hM0).trans hM1
  -- `h = c + ∑ aᵢ ξᵢ`
  set a : Fin 4 → k := fun i => h.coeff (Finsupp.single i 1) with ha
  set c := h.coeff 0 with hc
  have hform := eq_C_add_sum_of_totalDegree_le_one h htd
  have heval : ∀ ξ, MvPolynomial.eval ξ h = c + ξ ⬝ᵥ a := by
    intro ξ
    rw [eval_eq_of_totalDegree_le_one h htd]
    simp only [dotProduct, ha, hc, mul_comm]
  have hnc : h - MvPolynomial.C c ≠ 0 := by
    intro h0
    apply htd0
    rw [sub_eq_zero.mp h0, MvPolynomial.totalDegree_C]
  have hevalnc : ∀ ξ, MvPolynomial.eval ξ (h - MvPolynomial.C c) = ξ ⬝ᵥ a := by
    intro ξ
    rw [map_sub, heval, MvPolynomial.eval_C, add_sub_cancel_left]
  -- the constant term vanishes, by homogeneity of the minors
  have hc0 : c = 0 := by
    by_contra hc0
    apply hj0
    have hz : ∀ ξ, (ξ ⬝ᵥ a) * MvPolynomial.eval ξ (m j0) = 0 := by
      intro ξ
      by_cases hξ : ξ ⬝ᵥ a = 0
      · rw [hξ, zero_mul]
      · set t := -c / (ξ ⬝ᵥ a)
        have ht : t ≠ 0 := div_ne_zero (neg_ne_zero.mpr hc0) hξ
        have hht : MvPolynomial.eval (t • ξ) h = 0 := by
          rw [heval, smul_dotProduct, smul_eq_mul]
          simp only [t]
          field_simp
          ring
        obtain ⟨q, hq⟩ := hdvd j0
        have h1 : MvPolynomial.eval (t • ξ) (m j0) = 0 := by
          rw [hq, map_mul, hht, zero_mul]
        have h2 := eval_smul_det_koszul Φ t ξ j0.1 j0.2
        change MvPolynomial.eval (t • ξ) (m j0) = t ^ (n + 1) * MvPolynomial.eval ξ (m j0) at h2
        rw [h1] at h2
        rw [(mul_eq_zero.mp h2.symm).resolve_left (pow_ne_zero _ ht), mul_zero]
    have hpoly : (h - MvPolynomial.C c) * m j0 = 0 :=
      MvPolynomial.funext fun ξ => by rw [map_mul, hevalnc, hz, map_zero]
    exact (mul_eq_zero.mp hpoly).resolve_left hnc
  have hhform : h = ∑ i, MvPolynomial.C (a i) * MvPolynomial.X i := by
    conv_lhs => rw [hform]
    rw [← hc, hc0, map_zero, zero_add]
  refine ⟨a, ?_, ?_, ?_, ?_⟩
  · -- `x_∞ ≠ 0`
    intro ha0
    apply hnc
    refine MvPolynomial.funext fun ξ => ?_
    rw [hevalnc, ha0, dotProduct_zero, map_zero]
  · -- divisibility
    intro f g
    rw [← hhform]
    exact hdvd (f, g)
  · -- vanishing on `x_∞^⊥`
    intro f g ξ hξ
    rw [← eval_det_koszul]
    obtain ⟨q, hq⟩ := hdvd (f, g)
    change MvPolynomial.eval ξ (m (f, g)) = 0
    rw [hq, map_mul, heval, hc0, hξ, add_zero, zero_mul]
  · -- a minor of size `n` on `x_∞^⊥`
    have hL1 : hL.natDegree = 1 := by
      rw [hLdeg]
      omega
    obtain ⟨s, hs⟩ := exists_eval_eq_zero_of_natDegree_eq_one hL1
    rw [hhL, eval_lineSubst, heval, hc0, zero_add] at hs
    obtain ⟨f, g, hfg⟩ := d'.exists_minor_ne_zero s
    exact ⟨f, g, s • α' + β', hs, hfg⟩

/-- **Satz B2 for `⟨4,2,5⟩`**: `b2_plane` with `p = 26` rows per block and `31` columns, so the
minors of size `30` vanish on `x_∞^⊥` and some minor of size `29` does not. -/
theorem b2_plane_425 [Infinite k] (Φ : (Fin 4 → k) →ₗ[k] Matrix (Fin 26) (Fin 31) k)
    {μD : Fin 31 → k} (hμD : μD ≠ 0) (hMX : ∀ μ, (∀ x, Φ x *ᵥ μ = 0) ↔ μ ∈ k ∙ μD)
    (G : MvPolynomial (Fin 4 ⊕ Fin 4) k) (hG : G ≠ 0)
    (hgen : ∀ α β : Fin 4 → k, MvPolynomial.eval (Sum.elim α β) G ≠ 0 → B1Line Φ α β) :
    ∃ xinf : Fin 4 → k, xinf ≠ 0 ∧
      (∀ (f : Fin 30 → Fin 4 × Fin 4 × Fin 26) (g : Fin 30 → Fin 31),
        (∑ i, MvPolynomial.C (xinf i) * MvPolynomial.X i) ∣ ((koszul Φ).submatrix f g).det) ∧
      (∀ (f : Fin 30 → Fin 4 × Fin 4 × Fin 26) (g : Fin 30 → Fin 31) (ξ : Fin 4 → k),
        ξ ⬝ᵥ xinf = 0 → ((koszulAt Φ ξ).submatrix f g).det = 0) ∧
      (∃ (f : Fin 29 → Fin 4 × Fin 4 × Fin 26) (g : Fin 29 → Fin 31) (ξ : Fin 4 → k),
        ξ ⬝ᵥ xinf = 0 ∧ ((koszulAt Φ ξ).submatrix f g).det ≠ 0) :=
  b2_plane (n := 29) Φ hμD hMX G hG hgen

end B425
end YangBounds
