module

public import YangBounds.KernsatzB
public import YangBounds.KernsatzNet
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.FinCases

@[expose] public section

/-!
# The net family (Fable's Satz F)

This file formalises §5.1–§5.2 of `erkundung/steigung-fuenf/pappus/claude/fable-kernsatz.md`.

A `PairedSystem n np` consists of `n` atoms on the nine-line net (`KernsatzNet`) and `np` pairs
of redirections that partition all redirections. A `Realization K` is a faithful realisation of
the net in `K³`: points `pt x`, normals `nrm τ`, with `nrm τ ⬝ᵥ pt x = 0` exactly for incident
pairs. `PairedSystem.kern` is the kernel of §5.1; `satzF` states its parameters and the
resulting bound `R(⟨3,2,m⟩) ≤ 27 n_T + 32 n_S` with `2m = 11 n_T + 13 n_S`.
-/

set_option linter.unusedSectionVars false

namespace MatMulRank.Kernsatz

open Matrix Module Submodule Net

variable {K : Type*} [Field K]

/-! ## Faithful realisations -/

/-- A faithful realisation of the net: `nrm τ ⬝ᵥ pt x = 0` iff `x` lies on `τ`. -/
structure Realization (K : Type*) [Field K] where
  /-- the vectors of the net points -/
  pt : Pt → Fin 3 → K
  /-- the normals of the net lines -/
  nrm : Ln → Fin 3 → K
  /-- faithfulness -/
  faithful : ∀ x τ, nrm τ ⬝ᵥ pt x = 0 ↔ On x τ

namespace Realization

variable (ρ : Realization K)

theorem nrm_ne_zero (τ : Ln) : ρ.nrm τ ≠ 0 := by
  intro h
  obtain ⟨x, hx⟩ := exists_not_on_ln τ
  exact hx ((ρ.faithful x τ).1 (by rw [h, zero_dotProduct]))

theorem pt_ne_zero (x : Pt) : ρ.pt x ≠ 0 := by
  intro h
  obtain ⟨τ, hτ⟩ := exists_not_on_pt x
  exact hτ ((ρ.faithful x τ).1 (by rw [h, dotProduct_zero]))

theorem pt_indep {x y : Pt} (hxy : x ≠ y) : LinearIndependent K ![ρ.pt x, ρ.pt y] := by
  rw [LinearIndependent.pair_iff]
  intro s t hst
  obtain ⟨τ, hx, hy⟩ := exists_line_on_not_on hxy
  have h := congrArg (ρ.nrm τ ⬝ᵥ ·) hst
  simp only [dotProduct_add, dotProduct_smul, (ρ.faithful x τ).2 hx, smul_eq_mul, mul_zero,
    zero_add, dotProduct_zero] at h
  have ht : t = 0 := by
    rcases mul_eq_zero.1 h with h | h
    · exact h
    · exact absurd ((ρ.faithful y τ).1 h) hy
  subst ht
  rw [zero_smul, add_zero, smul_eq_zero] at hst
  exact ⟨hst.resolve_right (ρ.pt_ne_zero x), rfl⟩

theorem nrm_indep {τ τ' : Ln} (h : τ ≠ τ') : LinearIndependent K ![ρ.nrm τ, ρ.nrm τ'] := by
  rw [LinearIndependent.pair_iff]
  intro s t hst
  obtain ⟨x, hx, hx'⟩ := exists_on_not_on h
  have h := congrArg (· ⬝ᵥ ρ.pt x) hst
  simp only [add_dotProduct, smul_dotProduct, (ρ.faithful x τ).2 hx, smul_eq_mul, mul_zero,
    zero_add, zero_dotProduct] at h
  have ht : t = 0 := by
    rcases mul_eq_zero.1 h with h | h
    · exact h
    · exact absurd ((ρ.faithful x τ').1 h) hx'
  subst ht
  rw [zero_smul, add_zero, smul_eq_zero] at hst
  exact ⟨hst.resolve_right (ρ.nrm_ne_zero τ), rfl⟩

/-- The intersection point `η_σ × η_σ'` of two lines. -/
def meet (σ σ' : Ln) : Fin 3 → K := crossProduct (ρ.nrm σ) (ρ.nrm σ')

theorem meet_ne_zero {σ σ' : Ln} (h : σ ≠ σ') : ρ.meet σ σ' ≠ 0 :=
  crossProduct_ne_zero_iff_linearIndependent.2 (ρ.nrm_indep h)

theorem nrm_meet_left (σ σ' : Ln) : ρ.nrm σ ⬝ᵥ ρ.meet σ σ' = 0 := dot_self_cross _ _

theorem nrm_meet_right (σ σ' : Ln) : ρ.nrm σ' ⬝ᵥ ρ.meet σ σ' = 0 := dot_cross_self _ _

/-- For disjoint lines, the meet is independent of every net point of either line. -/
theorem meet_indep {σ σ' : Ln} (hd : ∀ x, ¬ (On x σ ∧ On x σ')) (hne : σ ≠ σ') {y : Pt}
    (hy : On y σ ∨ On y σ') : LinearIndependent K ![ρ.meet σ σ', ρ.pt y] := by
  rw [LinearIndependent.pair_iff]
  intro s t hst
  have key : ∀ τ, ρ.nrm τ ⬝ᵥ ρ.meet σ σ' = 0 → ¬ On y τ → t = 0 := by
    intro τ hτ hy'
    have h := congrArg (ρ.nrm τ ⬝ᵥ ·) hst
    simp only [dotProduct_add, dotProduct_smul, hτ, smul_eq_mul, mul_zero, zero_add,
      dotProduct_zero] at h
    rcases mul_eq_zero.1 h with h | h
    · exact h
    · exact absurd ((ρ.faithful y τ).1 h) hy'
  have ht : t = 0 := by
    rcases hy with hy | hy
    · exact key σ' (ρ.nrm_meet_right σ σ') fun h' => hd y ⟨hy, h'⟩
    · exact key σ (ρ.nrm_meet_left σ σ') fun h' => hd y ⟨h', hy⟩
  subst ht
  rw [zero_smul, add_zero, smul_eq_zero] at hst
  exact ⟨hst.resolve_right (ρ.meet_ne_zero hne), rfl⟩

end Realization

/-! ## Frames -/

/-- The functional `v ↦ η ⬝ᵥ v`. -/
def dotLin (η : Fin 3 → K) : (Fin 3 → K) →ₗ[K] K where
  toFun v := η ⬝ᵥ v
  map_add' := dotProduct_add η
  map_smul' c v := by simp only [dotProduct_smul, RingHom.id_apply]

/-- The kernel of `v ↦ η ⬝ᵥ v`. -/
def dotKer (η : Fin 3 → K) : Submodule K (Fin 3 → K) := LinearMap.ker (dotLin η)

theorem mem_dotKer {η v : Fin 3 → K} : v ∈ dotKer η ↔ η ⬝ᵥ v = 0 := LinearMap.mem_ker

theorem finrank_dotKer {η : Fin 3 → K} (hη : η ≠ 0) : finrank K (dotKer η) ≤ 2 := by
  have hlt : dotKer η ≠ ⊤ := by
    intro h
    apply hη
    funext i
    have : Pi.single i 1 ∈ dotKer η := h ▸ Submodule.mem_top
    simpa [dotProduct_single] using mem_dotKer.1 this
  have := Submodule.finrank_lt hlt
  simp only [finrank_fin_fun] at this
  omega

/-- Three pairwise independent vectors in a plane: the third is a combination of the first two
with nonzero coefficients. -/
theorem exists_frame {η Q0 Q1 Q2 : Fin 3 → K} (hη : η ≠ 0) (h0 : η ⬝ᵥ Q0 = 0)
    (h1 : η ⬝ᵥ Q1 = 0) (h2 : η ⬝ᵥ Q2 = 0) (h01 : LinearIndependent K ![Q0, Q1])
    (h02 : LinearIndependent K ![Q0, Q2]) (h12 : LinearIndependent K ![Q1, Q2]) :
    ∃ α β : K, α ≠ 0 ∧ β ≠ 0 ∧ α • Q0 + β • Q1 = Q2 := by
  have hle : span K (Set.range ![Q0, Q1]) ≤ dotKer η := by
    rw [span_le]
    rintro _ ⟨i, rfl⟩
    fin_cases i
    · exact mem_dotKer.2 h0
    · exact mem_dotKer.2 h1
  have heq : span K (Set.range ![Q0, Q1]) = dotKer η :=
    Submodule.eq_of_le_of_finrank_le hle (by
      rw [finrank_span_eq_card h01, Fintype.card_fin]; exact finrank_dotKer hη)
  have hQ2 : Q2 ∈ span K (Set.range ![Q0, Q1]) := heq ▸ mem_dotKer.2 h2
  obtain ⟨c, hc⟩ := (Submodule.mem_span_range_iff_exists_fun K).1 hQ2
  rw [Fin.sum_univ_two] at hc
  simp only [Matrix.cons_val_zero, Matrix.cons_val_one] at hc
  refine ⟨c 0, c 1, fun h => ?_, fun h => ?_, hc⟩
  · rw [h, zero_smul, zero_add] at hc
    have := (LinearIndependent.pair_iff.1 h12) (c 1) (-1) (by rw [← hc]; simp)
    exact absurd this.2 (by simp)
  · rw [h, zero_smul, add_zero] at hc
    have := (LinearIndependent.pair_iff.1 h02) (c 0) (-1) (by rw [← hc]; simp)
    exact absurd this.2 (by simp)

/-! ## Paired systems -/

/-- Atoms on the net with a pairing of all their redirections (Fable §5.1). Pair `q` consists of
the redirections `(red q s on line q s)`, `s = 0, 1`, of colour `col q`. -/
structure PairedSystem (n np : ℕ) where
  /-- the atoms -/
  atom : Fin n → Atom
  /-- the atoms are valid -/
  valid : ∀ v, AtomValid (atom v)
  /-- the colour of a pair -/
  col : Fin np → Fin 3
  /-- the two redirected atoms of a pair -/
  red : Fin np → Fin 2 → Fin n
  /-- the two redirection lines of a pair -/
  line : Fin np → Fin 2 → Ln
  /-- the redirections are redirections -/
  redir_eq : ∀ q s, redir (atom (red q s)) (col q) = some (line q s)
  /-- the two lines of a pair are disjoint -/
  disjoint : ∀ q x, ¬ (On x (line q 0) ∧ On x (line q 1))
  /-- each atom of a pair is pure on the line of the other -/
  partner_pure : ∀ q s, Pure (atom (red q (1 - s))) (line q s)
  /-- every redirection occurs at most once -/
  inj : ∀ q s q' s', red q s = red q' s' → col q = col q' → q = q' ∧ s = s'
  /-- every redirection occurs -/
  surj : ∀ v X τ, redir (atom v) X = some τ → ∃ q s, red q s = v ∧ col q = X

namespace PairedSystem

variable {n np : ℕ} (P : PairedSystem n np)

/-- The terms: pure terms `(v, τ)` and the two terms of every pair. -/
abbrev Term := {vτ : Fin n × Ln // Pure (P.atom vτ.1) vτ.2} ⊕ (Fin np × Fin 2)

/-- The line of a term. -/
def lineOf : P.Term → Ln
  | .inl t => t.1.2
  | .inr qs => P.line qs.1 qs.2

/-- The star of a term in colour `k`. -/
def star (k : Fin 3) : P.Term → (Pt ⊕ Fin np)
  | .inl t => .inl (netPt t.1.2 k)
  | .inr qs => if k = P.col qs.1 then .inr qs.1 else .inl (netPt (P.line qs.1 qs.2) k)

/-- The weight of a term. -/
def wt : P.Term → Fin n → K
  | .inl t => Pi.single t.1.1 1
  | .inr qs => Pi.single (P.red qs.1 0) 1 + Pi.single (P.red qs.1 1) 1

theorem red_ne (q : Fin np) (s : Fin 2) : P.red q s ≠ P.red q (1 - s) := by
  intro h
  have h1 := redir_missing (P.valid _) (P.redir_eq q s)
  have h2 := P.partner_pure q s
  rw [← h] at h2
  exact h2 _ h1.1

theorem line_ne (q : Fin np) : P.line q 0 ≠ P.line q 1 := by
  intro h
  apply P.disjoint q (netPt (P.line q 0) 0)
  exact ⟨on_netPt _ _, h ▸ on_netPt _ _⟩

theorem line_ne' (q : Fin np) (s : Fin 2) : P.line q s ≠ P.line q (1 - s) := by
  fin_cases s
  · exact P.line_ne q
  · exact (P.line_ne q).symm

theorem not_on_both (q : Fin np) (s : Fin 2) (x : Pt) :
    ¬ (On x (P.line q s) ∧ On x (P.line q (1 - s))) := by
  fin_cases s
  · exact P.disjoint q x
  · exact fun h => P.disjoint q x ⟨h.2, h.1⟩

variable (ρ : Realization K)

/-- The meet point of a pair. -/
def zPt (q : Fin np) : Fin 3 → K := ρ.meet (P.line q 0) (P.line q 1)

/-- The vector of a star. -/
def starVec : (Pt ⊕ Fin np) → Fin 3 → K
  | .inl x => ρ.pt x
  | .inr q => P.zPt ρ q

/-- The corner point of colour `k` of a term (up to the frame scalar). -/
def cornerPt (k : Fin 3) (t : P.Term) : Fin 3 → K := P.starVec ρ (P.star k t)

theorem zPt_on (q : Fin np) (s : Fin 2) : ρ.nrm (P.line q s) ⬝ᵥ P.zPt ρ q = 0 := by
  fin_cases s
  · exact ρ.nrm_meet_left _ _
  · exact ρ.nrm_meet_right _ _

theorem cornerPt_on (k : Fin 3) (t : P.Term) : ρ.nrm (P.lineOf t) ⬝ᵥ P.cornerPt ρ k t = 0 := by
  rcases t with t | ⟨q, s⟩
  · exact (ρ.faithful _ _).2 (on_netPt _ _)
  · simp only [cornerPt, star, lineOf]
    split_ifs
    · exact P.zPt_on ρ q s
    · exact (ρ.faithful _ _).2 (on_netPt _ _)

theorem zPt_indep (q : Fin np) (s : Fin 2) (k : Fin 3) :
    LinearIndependent K ![P.zPt ρ q, ρ.pt (netPt (P.line q s) k)] := by
  apply ρ.meet_indep (P.disjoint q) (P.line_ne q)
  fin_cases s
  · exact Or.inl (on_netPt _ _)
  · exact Or.inr (on_netPt _ _)

theorem cornerPt_indep (t : P.Term) {k k' : Fin 3} (hk : k ≠ k') :
    LinearIndependent K ![P.cornerPt ρ k t, P.cornerPt ρ k' t] := by
  rcases t with t | ⟨q, s⟩
  · exact ρ.pt_indep fun h => hk (netPt_injective _ h)
  · simp only [cornerPt, star]
    split_ifs with h1 h2 h2
    · exact absurd (h1.trans h2.symm) hk
    · exact P.zPt_indep ρ q s k'
    · exact LinearIndependent.pair_symm_iff.1 (P.zPt_indep ρ q s k)
    · exact ρ.pt_indep fun h => hk (netPt_injective _ h)

theorem exists_frame_term (t : P.Term) :
    ∃ α β : K, α ≠ 0 ∧ β ≠ 0 ∧ α • P.cornerPt ρ 0 t + β • P.cornerPt ρ 1 t = P.cornerPt ρ 2 t :=
  exists_frame (ρ.nrm_ne_zero _) (P.cornerPt_on ρ 0 t) (P.cornerPt_on ρ 1 t)
    (P.cornerPt_on ρ 2 t) (P.cornerPt_indep ρ t (by decide)) (P.cornerPt_indep ρ t (by decide))
    (P.cornerPt_indep ρ t (by decide))

/-- The frame scalars. -/
noncomputable def fα (t : P.Term) : K := (P.exists_frame_term ρ t).choose
noncomputable def fβ (t : P.Term) : K := (P.exists_frame_term ρ t).choose_spec.choose

theorem fα_ne (t : P.Term) : P.fα ρ t ≠ 0 :=
  (P.exists_frame_term ρ t).choose_spec.choose_spec.1
theorem fβ_ne (t : P.Term) : P.fβ ρ t ≠ 0 :=
  (P.exists_frame_term ρ t).choose_spec.choose_spec.2.1
theorem frame_sum (t : P.Term) :
    P.fα ρ t • P.cornerPt ρ 0 t + P.fβ ρ t • P.cornerPt ρ 1 t = P.cornerPt ρ 2 t :=
  (P.exists_frame_term ρ t).choose_spec.choose_spec.2.2

/-- The frame scalar of colour `k`. -/
noncomputable def scal (t : P.Term) : Fin 3 → K := ![P.fα ρ t, P.fβ ρ t, 1]

theorem scal_ne (t : P.Term) (k : Fin 3) : P.scal ρ t k ≠ 0 := by
  fin_cases k
  · exact P.fα_ne ρ t
  · exact P.fβ_ne ρ t
  · exact one_ne_zero

theorem corner_eq (t : P.Term) (k : Fin 3) :
    ![P.fα ρ t • P.cornerPt ρ 0 t, P.fβ ρ t • P.cornerPt ρ 1 t,
      P.fα ρ t • P.cornerPt ρ 0 t + P.fβ ρ t • P.cornerPt ρ 1 t] k =
      P.scal ρ t k • P.cornerPt ρ k t := by
  fin_cases k
  · rfl
  · rfl
  · rw [frame_sum]; simp [scal]

/-- The kernel of a paired system and a faithful realisation (Fable §5.1). -/
noncomputable def kern : Kern K P.Term (Pt ⊕ Fin np) n where
  g t := P.fα ρ t • P.cornerPt ρ 0 t
  h t := P.fβ ρ t • P.cornerPt ρ 1 t
  a := P.wt
  star := P.star
  normal_ne t := by
    show crossProduct _ _ ≠ 0
    rw [crossProduct_ne_zero_iff_linearIndependent]
    have := P.cornerPt_indep ρ t (k := 0) (k' := 1) (by decide)
    rw [LinearIndependent.pair_iff] at this ⊢
    intro s s' h
    have h' := this (s * P.fα ρ t) (s' * P.fβ ρ t) (by rw [mul_smul, mul_smul]; exact h)
    exact ⟨(mul_eq_zero.1 h'.1).resolve_right (P.fα_ne ρ t),
      (mul_eq_zero.1 h'.2).resolve_right (P.fβ_ne ρ t)⟩
  prop k t t' hst := by
    refine ⟨P.scal ρ t' k / P.scal ρ t k, ?_⟩
    rw [P.corner_eq ρ t k, P.corner_eq ρ t' k, smul_smul, div_mul_cancel₀ _ (P.scal_ne ρ t k)]
    simp only [cornerPt, hst]

end PairedSystem

/-! ## Injectivity of `Ψ` -/

/-- Three pairwise independent vectors: in a vanishing combination, one coefficient vanishes
only if all do. -/
theorem all_or_none {η : Fin 3 → Fin 3 → K}
    (hη : ∀ r r', r ≠ r' → LinearIndependent K ![η r, η r']) {e : Fin 3 → K}
    (h : ∑ r, e r • η r = 0) (r r' : Fin 3) (hr : e r = 0) : e r' = 0 := by
  have two : ∀ b c, b ≠ c → e b • η b + e c • η c = 0 → e b = 0 ∧ e c = 0 :=
    fun b c hbc h => LinearIndependent.pair_iff.1 (hη b c hbc) _ _ h
  rw [Fin.sum_univ_three] at h
  obtain rfl | rfl | rfl : r = 0 ∨ r = 1 ∨ r = 2 := by fin_cases r <;> simp
  · rw [hr, zero_smul, zero_add] at h
    have := two 1 2 (by decide) h
    obtain rfl | rfl | rfl : r' = 0 ∨ r' = 1 ∨ r' = 2 := by fin_cases r' <;> simp
    exacts [hr, this.1, this.2]
  · rw [hr, zero_smul, add_zero] at h
    have := two 0 2 (by decide) h
    obtain rfl | rfl | rfl : r' = 0 ∨ r' = 1 ∨ r' = 2 := by fin_cases r' <;> simp
    exacts [this.1, hr, this.2]
  · rw [hr, zero_smul, add_zero] at h
    have := two 0 1 (by decide) h
    obtain rfl | rfl | rfl : r' = 0 ∨ r' = 1 ∨ r' = 2 := by fin_cases r' <;> simp
    exacts [this.1, this.2, hr]

theorem sum_lineThrough {M : Type*} [AddCommMonoid M] (p : Pt) (τ : Ln) (y : M) :
    ∑ r, (if τ = lineThrough p r then y else 0) = if On p τ then y else 0 := by
  by_cases h : On p τ
  · obtain ⟨r0, hr0⟩ := exists_lineThrough h
    rw [Finset.sum_eq_single r0]
    · simp [h, hr0]
    · intro r _ hr
      have : τ ≠ lineThrough p r := fun h' =>
        hr (lineThrough_injective p (h'.symm.trans hr0.symm))
      simp [this]
    · simp
  · have : ∀ r, τ ≠ lineThrough p r := by
      rintro r rfl
      exact h (on_lineThrough p r)
    simp [h, this]

namespace PairedSystem

variable {n np : ℕ} (P : PairedSystem n np) (ρ : Realization K)

theorem kern_normal_ex (t : P.Term) :
    ∃ c : K, c ≠ 0 ∧ (P.kern ρ).normal t = c • ρ.nrm (P.lineOf t) := by
  have hne := (P.kern ρ).normal_ne t
  obtain ⟨i, hi⟩ := Function.ne_iff.1 hne
  have hg : (P.kern ρ).g t ⬝ᵥ ρ.nrm (P.lineOf t) = 0 := by
    show (P.fα ρ t • P.cornerPt ρ 0 t) ⬝ᵥ _ = 0
    rw [smul_dotProduct, dotProduct_comm, P.cornerPt_on ρ 0 t, smul_zero]
  have hh : (P.kern ρ).h t ⬝ᵥ ρ.nrm (P.lineOf t) = 0 := by
    show (P.fβ ρ t • P.cornerPt ρ 1 t) ⬝ᵥ _ = 0
    rw [smul_dotProduct, dotProduct_comm, P.cornerPt_on ρ 1 t, smul_zero]
  have key := eq_smul_cross hg hh i hi
  set c' := ρ.nrm (P.lineOf t) i / crossProduct ((P.kern ρ).g t) ((P.kern ρ).h t) i
  have hc' : c' ≠ 0 := by
    intro h0
    rw [h0, zero_smul] at key
    exact ρ.nrm_ne_zero _ key
  refine ⟨c'⁻¹, inv_ne_zero hc', ?_⟩
  rw [key, smul_smul, inv_mul_cancel₀ hc', one_smul]
  rfl

/-- The scalar with `η_t = nc t • nrm (lineOf t)`. -/
noncomputable def nc (t : P.Term) : K := (P.kern_normal_ex ρ t).choose

theorem nc_ne (t : P.Term) : P.nc ρ t ≠ 0 := (P.kern_normal_ex ρ t).choose_spec.1

theorem normal_eq (t : P.Term) : (P.kern ρ).normal t = P.nc ρ t • ρ.nrm (P.lineOf t) :=
  (P.kern_normal_ex ρ t).choose_spec.2

theorem wt_inl_ne {t : {vτ : Fin n × Ln // Pure (P.atom vτ.1) vτ.2}} {v : Fin n}
    (h : (P.wt (Sum.inl t) : Fin n → K) v ≠ 0) : v = t.1.1 := by
  by_contra hv
  simp [wt, hv] at h

theorem wt_inr_ne {q : Fin np} {s : Fin 2} {v : Fin n}
    (h : (P.wt (Sum.inr (q, s)) : Fin n → K) v ≠ 0) : v = P.red q s ∨ v = P.red q (1 - s) := by
  by_contra hv
  push Not at hv
  apply h
  obtain rfl | rfl : s = 0 ∨ s = 1 := by fin_cases s <;> simp
  · simp at hv
    simp [wt, hv.1, hv.2]
  · simp at hv
    simp [wt, hv.1, hv.2]

theorem wt_inr_self (q : Fin np) (s : Fin 2) :
    (P.wt (Sum.inr (q, s)) : Fin n → K) (P.red q s) = 1 := by
  have h1 := P.red_ne q s
  obtain rfl | rfl : s = 0 ∨ s = 1 := by fin_cases s <;> simp
  · simp [wt, (show P.red q 1 ≠ P.red q 0 from fun h => h1 h.symm)]
  · simp [wt, (show P.red q 0 ≠ P.red q 1 from fun h => h1 h.symm)]

theorem not_pure_red (q : Fin np) (s : Fin 2) : ¬ Pure (P.atom (P.red q s)) (P.line q s) :=
  fun h => h _ (redir_missing (P.valid _) (P.redir_eq q s)).1

theorem star_inl_ne (q : Fin np) (k : Fin 3) (t) : P.star k (Sum.inl t) ≠ Sum.inr q := by
  simp [star]

theorem star_inr_eq (q q' : Fin np) (s : Fin 2) :
    P.star (P.col q) (Sum.inr (q', s)) = Sum.inr q ↔ q' = q := by
  by_cases h : P.col q = P.col q'
  · simp [star, h, eq_comm]
  · simp only [star, h, ↓reduceIte, reduceCtorEq, false_iff]
    rintro rfl
    exact h rfl

theorem starSet_pair (q : Fin np) :
    (Finset.univ.filter fun t => P.star (P.col q) t = Sum.inr q) =
      {Sum.inr (q, 0), Sum.inr (q, 1)} := by
  ext t
  rw [Finset.mem_filter]
  rcases t with t | ⟨q', s⟩
  · simp [P.star_inl_ne q]
  · rw [P.star_inr_eq]
    obtain rfl | rfl : s = 0 ∨ s = 1 := by fin_cases s <;> simp
    · simp
    · simp

section inj

variable (z : (P.Term → K) × (P.Term → K))

/-- `λ_k(t)`. -/
def lam (k : Fin 3) (t : P.Term) : K := lamX k * z.1 t + lamY k * z.2 t

/-- `μ_k(t) = λ_k(t) · nc t`. -/
noncomputable def mu (k : Fin 3) (t : P.Term) : K := P.lam z k t * P.nc ρ t

/-- `E^v_{k,τ}`: the coefficient of `η_τ` at coordinate `v` in colour `k`. -/
noncomputable def ecoef (v : Fin n) (k : Fin 3) (τ : Ln) : K :=
  ∑ t, if P.lineOf t = τ then P.mu ρ z k t * P.wt t v else 0

variable {P ρ z}
variable (hz : (P.kern ρ).psiMap z = 0)
include hz

theorem psi_entry (k : Fin 3) (c : Pt ⊕ Fin np) (v : Fin n) :
    ∑ t, (if P.star k t = c then (P.mu ρ z k t * P.wt t v) • ρ.nrm (P.lineOf t) else 0) = 0 := by
  funext j
  have h := congrFun (congrFun (congrFun hz (k, c)) v) j
  change (∑ t ∈ (P.kern ρ).starSet k c,
    (lamX k * z.1 t + lamY k * z.2 t) • vecMulVec ((P.kern ρ).a t) ((P.kern ρ).normal t) :
      Matrix (Fin n) (Fin 3) K) v j = 0 at h
  rw [Matrix.sum_apply, Kern.starSet, Finset.sum_filter] at h
  rw [Finset.sum_apply, Pi.zero_apply, ← h]
  refine Finset.sum_congr rfl fun t _ => ?_
  change _ = if P.star k t = c then _ else _
  split_ifs
  · have e1 : ((lamX k * z.1 t + lamY k * z.2 t) •
        vecMulVec ((P.kern ρ).a t) ((P.kern ρ).normal t) : Matrix (Fin n) (Fin 3) K) v j =
        (lamX k * z.1 t + lamY k * z.2 t) * (P.wt t v * (P.kern ρ).normal t j) := rfl
    rw [e1, P.normal_eq]
    simp only [Pi.smul_apply, smul_eq_mul, mu, lam]
    ring
  · rfl

theorem mu_pair (q : Fin np) (s : Fin 2) : P.mu ρ z (P.col q) (Sum.inr (q, s)) = 0 := by
  have h := psi_entry hz (P.col q) (Sum.inr q) (P.red q 0)
  rw [← Finset.sum_filter, starSet_pair, Finset.sum_pair (by simp)] at h
  have h0 := P.wt_inr_self (K := K) q 0
  have h1 : (P.wt (Sum.inr (q, 1)) : Fin n → K) (P.red q 0) = 1 := by
    have := P.wt_inr_self (K := K) q 0
    simpa [wt] using this
  rw [h0, h1, mul_one, mul_one] at h
  have := LinearIndependent.pair_iff.1 (ρ.nrm_indep (P.line_ne q)) _ _ h
  fin_cases s
  · exact this.1
  · exact this.2

theorem net_eq (v : Fin n) (p : Pt) :
    ∑ r, P.ecoef ρ z v p.1 (lineThrough p r) • ρ.nrm (lineThrough p r) = 0 := by
  have h := psi_entry hz p.1 (Sum.inl p) v
  have h2 : ∀ t, (if P.star p.1 t = Sum.inl p then
        (P.mu ρ z p.1 t * P.wt t v) • ρ.nrm (P.lineOf t) else 0) =
      if On p (P.lineOf t) then (P.mu ρ z p.1 t * P.wt t v) • ρ.nrm (P.lineOf t) else 0 := by
    intro t
    rcases t with t | ⟨q, s⟩
    · simp only [star, lineOf, Sum.inl.injEq]
      rfl
    · by_cases hc : p.1 = P.col q
      · have h0 : P.mu ρ z (P.col q) (Sum.inr (q, s)) = 0 := mu_pair hz q s
        simp [star, hc, h0]
      · simp only [star, hc, ↓reduceIte, Sum.inl.injEq, lineOf]
        rfl
  rw [Finset.sum_congr rfl (fun t _ => h2 t)] at h
  calc ∑ r, P.ecoef ρ z v p.1 (lineThrough p r) • ρ.nrm (lineThrough p r)
      = ∑ r, ∑ t, (if P.lineOf t = lineThrough p r then
          (P.mu ρ z p.1 t * P.wt t v) • ρ.nrm (P.lineOf t) else 0) := by
        refine Finset.sum_congr rfl fun r _ => ?_
        rw [ecoef, Finset.sum_smul]
        refine Finset.sum_congr rfl fun t _ => ?_
        split_ifs with hl
        · rw [hl]
        · rw [zero_smul]
    _ = ∑ t, ∑ r, (if P.lineOf t = lineThrough p r then
          (P.mu ρ z p.1 t * P.wt t v) • ρ.nrm (P.lineOf t) else 0) := Finset.sum_comm
    _ = 0 := by
        exact (Finset.sum_congr rfl fun t _ => sum_lineThrough p _ _).trans h

theorem ecoef_zero_of_on (v : Fin n) (p : Pt) {τ τ' : Ln} (hτ : On p τ) (hτ' : On p τ')
    (h : P.ecoef ρ z v p.1 τ = 0) : P.ecoef ρ z v p.1 τ' = 0 := by
  obtain ⟨r, rfl⟩ := exists_lineThrough hτ
  obtain ⟨r', rfl⟩ := exists_lineThrough hτ'
  exact all_or_none (η := fun r => ρ.nrm (lineThrough p r))
    (e := fun r => P.ecoef ρ z v p.1 (lineThrough p r))
    (fun r r' h => ρ.nrm_indep fun h' => h (lineThrough_injective p h')) (net_eq hz v p) r r' h

theorem line_eq (v : Fin n) (τ : Ln) : ∑ k, P.ecoef ρ z v k τ = 0 := by
  unfold ecoef
  rw [Finset.sum_comm]
  refine Finset.sum_eq_zero fun t _ => ?_
  split_ifs
  · simp only [mu, lam]
    rw [← Finset.sum_mul, ← Finset.sum_mul, lam_sum, zero_mul, zero_mul]
  · simp

theorem runs_of_ne (v : Fin n) (k : Fin 3) (τ : Ln) (h : P.ecoef ρ z v k τ ≠ 0) :
    Runs (P.atom v) (netPt τ k) τ := by
  by_contra hR
  apply h
  unfold ecoef
  refine Finset.sum_eq_zero fun t _ => ?_
  split_ifs with hl
  · by_contra hne
    have hw := right_ne_zero_of_mul hne
    have hm := left_ne_zero_of_mul hne
    rcases t with ⟨⟨u, τ'⟩, hu⟩ | ⟨q, s⟩
    · have e := P.wt_inl_ne hw
      simp only [lineOf] at hl e
      subst hl e
      exact hR ⟨on_netPt _ _, Or.inl hu⟩
    · simp only [lineOf] at hl
      subst hl
      rcases P.wt_inr_ne hw with rfl | rfl
      · by_cases hk : k = P.col q
        · subst hk
          exact hm (mu_pair hz q s)
        · exact hR ⟨on_netPt _ _, Or.inr ⟨P.col q, P.redir_eq q s, hk⟩⟩
      · exact hR ⟨on_netPt _ _, Or.inl (P.partner_pure q s)⟩
  · rfl

theorem ecoef_eq_zero (v : Fin n) (k : Fin 3) (τ : Ln) : P.ecoef ρ z v k τ = 0 := by
  classical
  set N := Finset.univ.filter fun p : Pt => P.ecoef ρ z v p.1 (lineThrough p 0) ≠ 0 with hNdef
  have hN : ∀ p ∈ N, ∀ τ, On p τ → P.ecoef ρ z v p.1 τ ≠ 0 := by
    intro p hp τ hτ h0
    exact (Finset.mem_filter.1 hp).2
      (ecoef_zero_of_on hz v p hτ (on_lineThrough p 0) h0)
  have hsub : N ⊆ cov (P.atom v) := by
    intro p hp
    refine Finset.mem_filter.2 ⟨Finset.mem_univ _, fun τ hτ => ?_⟩
    have := runs_of_ne hz v p.1 τ (hN p hp τ hτ)
    rwa [show netPt τ p.1 = p from hτ] at this
  have hcard : N.card ≤ 4 := (Finset.card_le_card hsub).trans (card_cov_le (P.valid v))
  have hNe : N = ∅ := by
    by_contra hne
    obtain ⟨p, hp, τ, hτ, huniq⟩ := peel N (Finset.nonempty_iff_ne_empty.2 hne) hcard
    have hl := line_eq hz v τ
    rw [Finset.sum_eq_single p.1] at hl
    · exact hN p hp τ hτ hl
    · intro k _ hk
      by_contra h0
      have hq : On (netPt τ k) τ := on_netPt τ k
      have hqN : netPt τ k ∈ N := Finset.mem_filter.2 ⟨Finset.mem_univ _,
        fun h' => h0 (ecoef_zero_of_on hz v (netPt τ k) (on_lineThrough _ 0) hq h')⟩
      have e := huniq _ hqN hq
      apply hk
      rw [← e]
      rfl
    · simp
  by_contra h0
  have : netPt τ k ∈ N := Finset.mem_filter.2 ⟨Finset.mem_univ _,
    fun h' => h0 (ecoef_zero_of_on hz v (netPt τ k) (on_lineThrough _ 0) (on_netPt τ k) h')⟩
  rw [hNe] at this
  simp at this

theorem mu_inr (k : Fin 3) (q : Fin np) (s : Fin 2) : P.mu ρ z k (Sum.inr (q, s)) = 0 := by
  have h := ecoef_eq_zero hz (P.red q s) k (P.line q s)
  unfold ecoef at h
  rw [Finset.sum_eq_single (Sum.inr (q, s))] at h
  · simpa [lineOf, wt_inr_self] using h
  · intro t _ ht
    split_ifs with hl
    · by_contra hne
      have hw := right_ne_zero_of_mul hne
      rcases t with ⟨⟨u, τ'⟩, hu⟩ | ⟨q', s'⟩
      · have e := P.wt_inl_ne hw
        simp only [lineOf] at hl e
        subst hl
        rw [← e] at hu
        exact P.not_pure_red q s hu
      · simp only [lineOf] at hl
        rcases P.wt_inr_ne hw with e | e
        · have h1 : redir (P.atom (P.red q' s')) (P.col q) = some (P.line q' s') := by
            rw [← e, hl]
            exact P.redir_eq q s
          have hc := redir_inj (P.valid _) (P.redir_eq q' s') h1
          obtain ⟨rfl, rfl⟩ := P.inj q s q' s' e hc.symm
          exact ht rfl
        · have h1 := P.partner_pure q' s'
          rw [← e, hl] at h1
          exact P.not_pure_red q s h1
    · rfl
  · intro h
    simp at h

theorem mu_inl (k : Fin 3) (t : {vτ : Fin n × Ln // Pure (P.atom vτ.1) vτ.2}) :
    P.mu ρ z k (Sum.inl t) = 0 := by
  have h := ecoef_eq_zero hz t.1.1 k t.1.2
  unfold ecoef at h
  rw [Finset.sum_eq_single (Sum.inl t)] at h
  · simpa [lineOf, wt] using h
  · intro t' _ ht
    split_ifs with hl
    · rcases t' with t' | ⟨q, s⟩
      · by_contra hne
        have e := P.wt_inl_ne (right_ne_zero_of_mul hne)
        simp only [lineOf] at hl
        apply ht
        congr 1
        exact Subtype.ext (Prod.ext e.symm hl)
      · rw [mu_inr hz, zero_mul]
    · rfl
  · intro h
    simp at h


end inj

theorem psi_injective : Function.Injective (P.kern ρ).psiMap := by
  rw [← LinearMap.ker_eq_bot, LinearMap.ker_eq_bot']
  intro z hz
  have hmu : ∀ k t, P.mu ρ z k t = 0 := by
    intro k t
    rcases t with t | ⟨q, s⟩
    · exact mu_inl hz k t
    · exact mu_inr hz k q s
  have hl : ∀ k t, P.lam z k t = 0 := fun k t =>
    (mul_eq_zero.1 (hmu k t)).resolve_right (P.nc_ne ρ t)
  ext t
  · have := hl 1 t
    simpa [lam, lamX, lamY] using this
  · have := hl 0 t
    simpa [lam, lamX, lamY] using this

/-- `rk Ψ = 2ℓ`. -/
theorem rkPsi_eq : (P.kern ρ).rkPsi = 2 * Fintype.card P.Term := by
  unfold Kern.rkPsi
  rw [LinearMap.finrank_range_of_inj (P.psi_injective ρ), Module.finrank_prod,
    Module.finrank_fintype_fun_eq_card]
  ring


/-! ## Counting -/

/-- `n_T`, the number of triangle atoms. -/
def nT : ℕ := ∑ v, triInd (P.atom v)

/-- `n_S`, the number of point atoms. -/
def nS : ℕ := ∑ v, ptInd (P.atom v)

theorem n_eq : n = P.nT + P.nS := by
  simp only [nT, nS, ← Finset.sum_add_distrib, triInd_add_ptInd, Finset.sum_const,
    Finset.card_univ, Fintype.card_fin, smul_eq_mul, mul_one]

theorem card_pureTerms :
    Fintype.card {vτ : Fin n × Ln // Pure (P.atom vτ.1) vτ.2} = ∑ v, pureCount (P.atom v) := by
  rw [Fintype.card_subtype, Finset.card_filter, Fintype.sum_prod_type]
  simp only [pureCount, Finset.card_filter]

theorem two_np : 2 * np = ∑ v, redCount (P.atom v) := by
  have : Fintype.card (Fin np × Fin 2) =
      Fintype.card {vX : Fin n × Fin 3 // (redir (P.atom vX.1) vX.2).isSome} := by
    apply Fintype.card_of_bijective
      (f := fun qs => ⟨(P.red qs.1 qs.2, P.col qs.1), by simp [P.redir_eq]⟩)
    constructor
    · rintro ⟨q, s⟩ ⟨q', s'⟩ h
      simp only [Subtype.mk.injEq, Prod.mk.injEq] at h
      obtain ⟨rfl, rfl⟩ := P.inj q s q' s' h.1 h.2
      rfl
    · rintro ⟨⟨v, X⟩, hv⟩
      obtain ⟨τ, hτ⟩ := Option.isSome_iff_exists.1 hv
      obtain ⟨q, s, rfl, rfl⟩ := P.surj v X τ hτ
      exact ⟨(q, s), rfl⟩
  rw [Fintype.card_prod, Fintype.card_fin, Fintype.card_fin, mul_comm] at this
  rw [this, Fintype.card_subtype, Finset.card_filter, Fintype.sum_prod_type]
  simp only [redCount, Finset.card_filter]

theorem card_term_eq_sum : Fintype.card P.Term = ∑ v, pureCount (P.atom v) + 2 * np := by
  rw [Fintype.card_sum, card_pureTerms, Fintype.card_prod, Fintype.card_fin, Fintype.card_fin,
    mul_comm]

/-- `ℓ = 6 n_T + 7 n_S`. -/
theorem card_term : Fintype.card P.Term = 6 * P.nT + 7 * P.nS := by
  rw [card_term_eq_sum, two_np, ← Finset.sum_add_distrib,
    Finset.sum_congr rfl fun v _ => pureCount_add_redCount (P.valid v)]
  simp [nT, nS, Finset.sum_add_distrib, Finset.mul_sum]

theorem weightRank_eq : (P.kern ρ).weightRank = n := by
  have htop : span K (Set.range (P.kern ρ).a) = ⊤ := by
    rw [eq_top_iff, ← (Pi.basisFun K (Fin n)).span_eq, span_le]
    rintro _ ⟨v, rfl⟩
    obtain ⟨τ, hτ⟩ := exists_pure (P.valid v)
    apply subset_span
    exact ⟨Sum.inl ⟨(v, τ), hτ⟩, by simp [kern, wt]⟩
  unfold Kern.weightRank
  rw [htop, finrank_top, finrank_fin_fun]

theorem finrank_span_range_le {ι : Type*} (f : ι → Fin n → K) (M : Submodule K (Fin n → K))
    (h : ∀ i, f i ∈ M) : finrank K (span K (Set.range f)) ≤ finrank K M :=
  Submodule.finrank_mono (span_le.2 (by rintro _ ⟨i, rfl⟩; exact h i))

/-- The atoms whose missing set avoids `p`. -/
def okSet (p : Pt) : Finset (Fin n) := Finset.univ.filter fun v => p ∉ missing (P.atom v)

theorem red_cases (q : Fin np) (s s' : Fin 2) :
    P.red q s' = P.red q s ∨ P.red q s' = P.red q (1 - s) := by
  obtain rfl | rfl : s = 0 ∨ s = 1 := by fin_cases s <;> simp
  · obtain rfl | rfl : s' = 0 ∨ s' = 1 := by fin_cases s' <;> simp
    · simp
    · simp
  · obtain rfl | rfl : s' = 0 ∨ s' = 1 := by fin_cases s' <;> simp
    · simp
    · simp

theorem starRank_inl (k : Fin 3) (p : Pt) :
    (P.kern ρ).starRank k (Sum.inl p) ≤ if p.1 = k then (P.okSet p).card else 0 := by
  classical
  unfold Kern.starRank Kern.starSpan
  split_ifs with hk
  · set M : Submodule K (Fin n → K) :=
      span K ((P.okSet p).image fun v => (Pi.single v 1 : Fin n → K) : Set (Fin n → K))
    have hmem : ∀ v, p ∉ missing (P.atom v) → (Pi.single v 1 : Fin n → K) ∈ M := fun v hv =>
      subset_span (Finset.mem_coe.2 (Finset.mem_image_of_mem _
        (Finset.mem_filter.2 ⟨Finset.mem_univ _, hv⟩)))
    refine (finrank_span_range_le _ M ?_).trans
      ((finrank_span_finset_le_card _).trans Finset.card_image_le)
    rintro ⟨t, ht⟩
    change P.wt t ∈ M
    rcases t with ⟨⟨u, τ⟩, hu⟩ | ⟨q, s⟩
    · change Sum.inl (netPt τ k) = Sum.inl p at ht
      cases ht
      exact hmem u (not_missing_of_pure hu (on_netPt τ k))
    · change P.star k (Sum.inr (q, s)) = Sum.inl p at ht
      simp only [star] at ht
      split_ifs at ht with hc
      cases ht
      have h1 : netPt (P.line q s) k ∉ missing (P.atom (P.red q s)) :=
        (redir_missing (P.valid _) (P.redir_eq q s)).2 k hc
      have h2 : netPt (P.line q s) k ∉ missing (P.atom (P.red q (1 - s))) :=
        not_missing_of_pure (P.partner_pure q s) (on_netPt _ _)
      have h3 : ∀ s', netPt (P.line q s) k ∉ missing (P.atom (P.red q s')) := by
        intro s'
        rcases P.red_cases q s s' with e | e <;> rw [e]
        exacts [h1, h2]
      exact add_mem (hmem _ (h3 0)) (hmem _ (h3 1))
  · refine (finrank_span_range_le _ ⊥ ?_).trans (by rw [finrank_bot])
    rintro ⟨t, ht⟩
    exfalso
    rcases t with ⟨⟨u, τ⟩, hu⟩ | ⟨q, s⟩
    · change Sum.inl (netPt τ k) = Sum.inl p at ht
      cases ht
      exact hk rfl
    · change P.star k (Sum.inr (q, s)) = Sum.inl p at ht
      simp only [star] at ht
      split_ifs at ht with hc
      cases ht
      exact hk rfl

theorem starRank_inr (k : Fin 3) (q : Fin np) :
    (P.kern ρ).starRank k (Sum.inr q) ≤ if k = P.col q then 1 else 0 := by
  unfold Kern.starRank Kern.starSpan
  split_ifs with hk
  · set w : Fin n → K := Pi.single (P.red q 0) 1 + Pi.single (P.red q 1) 1
    refine (finrank_span_range_le _ (span K {w}) ?_).trans
      ((finrank_span_le_card ({w} : Set (Fin n → K))).trans (by simp))
    rintro ⟨t, ht⟩
    change P.wt t ∈ span K {w}
    rcases t with ⟨⟨u, τ⟩, hu⟩ | ⟨q', s⟩
    · exact absurd ht (P.star_inl_ne q k _)
    · change P.star k (Sum.inr (q', s)) = Sum.inr q at ht
      simp only [star] at ht
      split_ifs at ht with hc
      cases ht
      exact subset_span rfl
  · refine (finrank_span_range_le _ ⊥ ?_).trans (by rw [finrank_bot])
    rintro ⟨t, ht⟩
    exfalso
    rcases t with ⟨⟨u, τ⟩, hu⟩ | ⟨q', s⟩
    · exact P.star_inl_ne q k _ ht
    · change P.star k (Sum.inr (q', s)) = Sum.inr q at ht
      simp only [star] at ht
      split_ifs at ht with hc
      cases ht
      exact hk hc

theorem bigD_le : (P.kern ρ).bigD ≤ ∑ p, (P.okSet p).card + np := by
  unfold Kern.bigD
  calc ∑ kc : Fin 3 × (Pt ⊕ Fin np), (P.kern ρ).starRank kc.1 kc.2
      ≤ ∑ kc : Fin 3 × (Pt ⊕ Fin np), Sum.elim
          (fun p => if p.1 = kc.1 then (P.okSet p).card else 0)
          (fun q => if kc.1 = P.col q then 1 else 0) kc.2 := by
        refine Finset.sum_le_sum fun kc _ => ?_
        rcases kc with ⟨k, p | q⟩
        · exact P.starRank_inl ρ k p
        · exact P.starRank_inr ρ k q
    _ = ∑ p, (P.okSet p).card + np := by
        rw [Fintype.sum_prod_type]
        simp only [Fintype.sum_sum_type, Sum.elim_inl, Sum.elim_inr, Finset.sum_add_distrib]
        rw [Finset.sum_comm, Finset.sum_comm (f := fun k q => if k = P.col q then 1 else 0)]
        simp

theorem sum_okSet : ∑ p, (P.okSet p).card = ∑ v, okCount (P.atom v) := by
  simp only [okSet, okCount, Finset.card_filter]
  exact Finset.sum_comm

/-- `2D ≤ 2ℓ + 3e`. -/
theorem two_bigD_le : 2 * (P.kern ρ).bigD ≤ 2 * Fintype.card P.Term + 3 * n := by
  have h1 := P.bigD_le ρ
  rw [sum_okSet] at h1
  have h2 : ∑ v, 2 * okCount (P.atom v) ≤
      ∑ v, (2 * pureCount (P.atom v) + redCount (P.atom v) + 3) :=
    Finset.sum_le_sum fun v _ => two_okCount_le (P.valid v)
  rw [← Finset.mul_sum, Finset.sum_add_distrib, Finset.sum_add_distrib, ← Finset.mul_sum,
    Finset.sum_const, Finset.card_univ, Fintype.card_fin, smul_eq_mul] at h2
  have h3 := P.two_np
  have h4 := P.card_term_eq_sum
  omega

/-- **Satz F.** For a paired system with `n_T` triangle atoms and `n_S` point atoms and a
faithful realisation over `K`, the kernel has `e = n_T + n_S`, `ℓ = 6 n_T + 7 n_S`,
`2D = 15 n_T + 17 n_S` and `rk Ψ = 2ℓ`; hence `R(⟨3,2,m⟩) ≤ 27 n_T + 32 n_S` for
`2m = 11 n_T + 13 n_S`. -/
theorem satzF :
    (P.kern ρ).weightRank = P.nT + P.nS ∧
    Fintype.card P.Term = 6 * P.nT + 7 * P.nS ∧
    2 * (P.kern ρ).bigD = 15 * P.nT + 17 * P.nS ∧
    (P.kern ρ).rkPsi = 2 * Fintype.card P.Term ∧
    ∀ m, 2 * m = 11 * P.nT + 13 * P.nS → tensorRank K 3 2 m ≤ 27 * P.nT + 32 * P.nS := by
  have he := P.weightRank_eq ρ
  have hn := P.n_eq
  have hl := P.card_term
  have hΨ := P.rkPsi_eq ρ
  have hD : 2 * (P.kern ρ).bigD ≤ 2 * Fintype.card P.Term + 3 * (P.kern ρ).weightRank := by
    rw [he]; exact P.two_bigD_le ρ
  obtain ⟨-, h2, h3⟩ := (P.kern ρ).folgerungB' hΨ hD
  refine ⟨by omega, hl, by omega, hΨ, fun m hm => ?_⟩
  have := h3 m (by omega)
  omega

end PairedSystem

end MatMulRank.Kernsatz
