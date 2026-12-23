module

public import YangBounds.BinaryFanoImageRank

@[expose] public section

/-! # A basis-free count of the admissible spaces over the Fano plane

Prose sources: `erkundung/char2-allgemein/chatgpt-m19-bildrang-kurzbeweis.md` (§§1–3) and
`erkundung/char2-allgemein/chatgpt-m19-f2-kopplungspreis-abschluss.md` (§3).

`BinaryFanoImageRank` proves `∑_N dim E_N ≤ 4j − 4` for an *adapted basis* of the image
(`LocalImage`). Here the same count is done without choosing such a basis, for an arbitrary
family `v : Fin n → V3 → V3` of value tables, under three hypotheses:
* every table is zero at `0` and has value sum `0` (true for every binary vector quadric);
* local generation (`LocGen`): every `η` is a sum of `η_P` whose quadric `Q^{η_P}` is parallel
  at every point `U ≠ P`;
* mixed rank three (`hmix`).

With `G = {(η, ℓ) | Q^η = X ℓ(X)}` (the global gauges, `gaugeSp`) the result is
`∑_{N ≠ 0} dim E_N ≤ 4n − 4 + 3 dim G` (`sum_finrank_E_le`). For `n = 6` and no gauge this is
the bound `20` of the prose; the term `3 dim G` is what the gauge coordinates cost.

The proof: `Z_S` is the space of `η` with `Q^η` parallel at all points of `S`. Local generation
gives `dim Z_S + ∑_{P ∈ S} rk ε_P = n` (`finrank_Z_add`). Each point lies on three lines,
so `∑_N dim Z_{N^⊥} = 4n + 3 dim Z_univ`. On a line, `E_N ⊆ Z_{N^⊥} ∩ ker σ_N` with the line sum
`σ_N` of (2). A parallel table with value sum `0` is `(c + ℓ·U) U` (`parallel_parity`), so
`dim Z_univ ≤ dim G + 1`, and if `Z_univ` is not inside the gauges, all seven lines are active.
Otherwise mixed rank three gives four active lines, as in `four_active`. -/

noncomputable section

namespace YangBounds.Slope.Binary.Fano

open Module

/-! ## Finite facts -/

/-- The eight points of `F₂³`. -/
def pt8 : Fin 8 → V3 :=
  ![![0, 0, 0], ![1, 0, 0], ![0, 1, 0], ![1, 1, 0], ![0, 0, 1], ![1, 0, 1], ![0, 1, 1],
    ![1, 1, 1]]

theorem pt8_bijective : Function.Bijective pt8 := by decide

theorem sum_V3 {M : Type*} [AddCommMonoid M] (g : V3 → M) :
    ∑ U, g U = ∑ i : Fin 8, g (pt8 i) :=
  (Fintype.sum_bijective pt8 pt8_bijective _ _ fun _ => rfl).symm

theorem forall_V3' {P : V3 → Prop} : (∀ x, P x) ↔ ∀ i : Fin 8, P (pt8 i) := by
  constructor
  · intro h i
    exact h _
  · intro h x
    obtain ⟨i, rfl⟩ := pt8_bijective.2 x
    exact h i

theorem coef_zero' (w : V3) : coef 0 w = 0 := coef_zero w

/-- **A parallel table with value sum `0` is `(c + ℓ·U) U`.** -/
theorem parallel_parity (w : V3 → V3) (h0 : w 0 = 0) (hsum : ∑ U, w U = 0)
    (hpar : ∀ U, cross U (w U) = 0) : ∃ (c : ZMod 2) (l : V3), ∀ U, w U = (c + dot l U) • U := by
  set f : V3 → ZMod 2 := fun U => coef U (w U) with hf
  have hw : ∀ U, w U = f U • U := by
    intro U
    by_cases hU : U = 0
    · subst hU
      rw [h0, smul_zero]
    · exact par_coef U (w U) hU (hpar U)
  have hs : ∑ U, f U • U = 0 := by
    rw [← hsum]
    exact Finset.sum_congr rfl fun U _ => (hw U).symm
  rw [sum_V3] at hs
  have hs0 := congrFun hs 0
  have hs1 := congrFun hs 1
  have hs2 := congrFun hs 2
  simp [Fin.sum_univ_eight, pt8] at hs0 hs1 hs2
  refine ⟨f ![1, 0, 0] + f ![0, 1, 0] + f ![1, 1, 0],
    ![f ![0, 1, 0] + f ![1, 1, 0], f ![1, 0, 0] + f ![1, 1, 0],
      f ![0, 0, 1] + f ![1, 0, 0] + f ![0, 1, 0] + f ![1, 1, 0]], fun U => ?_⟩
  rw [hw U]
  revert U
  rw [forall_V3']
  intro i
  fin_cases i <;> simp [pt8, dot] <;>
    first
    | (ring_nf; reduce_mod_char; done)
    | (linear_combination (norm := (ring_nf; try reduce_mod_char)) hs0; done)
    | (linear_combination (norm := (ring_nf; try reduce_mod_char)) hs1; done)
    | (linear_combination (norm := (ring_nf; try reduce_mod_char)) hs2; done)
    | (linear_combination (norm := (ring_nf; try reduce_mod_char)) hs0 + hs1; done)
    | (linear_combination (norm := (ring_nf; try reduce_mod_char)) hs0 + hs2; done)
    | (linear_combination (norm := (ring_nf; try reduce_mod_char)) hs1 + hs2; done)
    | (linear_combination (norm := (ring_nf; try reduce_mod_char)) hs0 + hs1 + hs2; done)

/-- Each nonzero point lies on three lines. -/
theorem card_dot_zero : ∀ P : V3, P ≠ 0 →
    ∑ N ∈ nz, (if dot N P = 0 then 1 else 0 : ℕ) = 3 := by
  simp only [forall_V3]
  decide

theorem mem_line {N U : V3} : U ∈ line N ↔ dot N U = 0 := by
  simp [line]


theorem cross_zero_left (x : V3) : cross 0 x = 0 := by
  ext i
  fin_cases i <;> simp [cross]

/-- The line sum of an affine table `(c + ℓ·U) U` is `c`. -/
theorem line_sum_affine : ∀ N l : V3, ∀ c : ZMod 2, N ≠ 0 →
    ∑ U ∈ line N, coef U ((c + dot l U) • U) = c := by
  simp only [forall_V3]
  decide

/-! ## The count -/

section Count

variable {n : ℕ} (v : Fin n → V3 → V3)

/-- `η ↦ Q^η(U) = ∑ η_i v_i(U)`. -/
def qvL (U : V3) : (Fin n → ZMod 2) →ₗ[ZMod 2] V3 :=
  ∑ i, (LinearMap.proj i : (Fin n → ZMod 2) →ₗ[ZMod 2] ZMod 2).smulRight (v i U)

theorem qvL_apply (U : V3) (η : Fin n → ZMod 2) : qvL v U η = ∑ i, η i • v i U := by
  simp [qvL]

/-- The parallelity error `ε_P(η) = P × Q^η(P)`. -/
def eps (P : V3) : (Fin n → ZMod 2) →ₗ[ZMod 2] V3 := (crossL P).comp (qvL v P)

theorem eps_apply (P : V3) (η : Fin n → ZMod 2) : eps v P η = cross P (∑ i, η i • v i P) := by
  simp only [eps, LinearMap.comp_apply, qvL_apply]
  rfl

theorem eps_zero_pt (η : Fin n → ZMod 2) : eps v 0 η = 0 := by
  rw [eps_apply, cross_zero_left]

/-- `Z_S`: the `η` with `Q^η` parallel at every point of `S`. -/
def Zs (S : Finset V3) : Submodule (ZMod 2) (Fin n → ZMod 2) where
  carrier := {η | ∀ P ∈ S, eps v P η = 0}
  zero_mem' := by
    intro P _
    simp
  add_mem' := by
    intro a b ha hb P hP
    rw [map_add, ha P hP, hb P hP, add_zero]
  smul_mem' := by
    intro c a ha P hP
    rw [map_smul, ha P hP, smul_zero]

theorem mem_Zs {S : Finset V3} {η : Fin n → ZMod 2} : η ∈ Zs v S ↔ ∀ P ∈ S, eps v P η = 0 :=
  Iff.rfl

/-- **Local generation**: every `η` is a sum of `η_P` with `Q^{η_P}` parallel off `P`. -/
def LocGen : Prop :=
  ∀ η : Fin n → ZMod 2, ∃ ηP : V3 → Fin n → ZMod 2, η = ∑ P, ηP P ∧
    ∀ P U, U ≠ P → eps v U (ηP P) = 0

/-- The line sum `σ_N(η) = ∑_{U ∈ N^⊥} coef_U(Q^η(U))` of (2). -/
def lsum (N : V3) : (Fin n → ZMod 2) →ₗ[ZMod 2] ZMod 2 :=
  ∑ U ∈ line N, (dotL (pick U)).comp (qvL v U)

/-- `N` is active: the line sum is not zero on `Z_{N^⊥}`. -/
def ActiveZ (N : V3) : Prop := ∃ η ∈ Zs v (line N), lsum v N η ≠ 0

noncomputable instance (N : V3) : Decidable (ActiveZ v N) := Classical.dec _

/-- The global gauges `G = {(η, ℓ) | Q^η = X ℓ(X)}`. -/
def gaugeSp : Submodule (ZMod 2) ((Fin n → ZMod 2) × V3) where
  carrier := {p | ∀ U, ∑ i, p.1 i • v i U = dot p.2 U • U}
  zero_mem' := by
    intro U
    simp [dot_zero_left]
  add_mem' := by
    intro a b ha hb U
    simp only [Prod.fst_add, Prod.snd_add, Pi.add_apply, add_smul, Finset.sum_add_distrib, ha U,
      hb U, dot_add_left]
  smul_mem' := by
    intro c a ha U
    simp only [Prod.smul_fst, Prod.smul_snd, Pi.smul_apply, smul_eq_mul, mul_smul,
      ← Finset.smul_sum, ha U, dot_smul_left]

/-- The mixed coefficient `η ↦ ∑_U U × Q^η(U)`. -/
def mixL : (Fin n → ZMod 2) →ₗ[ZMod 2] V3 := ∑ U, (crossL U).comp (qvL v U)

variable {v}

theorem exists_local (hL : LocGen v) (P : V3) (η : Fin n → ZMod 2) :
    ∃ η', eps v P η' = eps v P η ∧ ∀ U, U ≠ P → eps v U η' = 0 := by
  obtain ⟨ηP, hsum, hloc⟩ := hL η
  refine ⟨ηP P, ?_, fun U hU => hloc P U hU⟩
  conv_rhs => rw [hsum]
  rw [map_sum, Finset.sum_eq_single P (fun Q _ hQ => hloc Q P (Ne.symm hQ)) (by simp)]

/-- **`dim Z_S + ∑_{P ∈ S} rk ε_P = n`** under local generation. -/
theorem finrank_Z_add (hL : LocGen v) (S : Finset V3) :
    finrank (ZMod 2) (Zs v S) + ∑ P ∈ S, finrank (ZMod 2) (LinearMap.range (eps v P)) = n := by
  induction S using Finset.induction_on with
  | empty =>
    have : Zs v (∅ : Finset V3) = ⊤ := by
      ext η
      simp [mem_Zs]
    rw [this, finrank_top, Module.finrank_fin_fun, Finset.sum_empty, add_zero]
  | insert P S hP ih =>
    rw [Finset.sum_insert hP]
    let f : Zs v S →ₗ[ZMod 2] V3 := (eps v P).comp (Zs v S).subtype
    have hrange : LinearMap.range f = LinearMap.range (eps v P) := by
      apply le_antisymm
      · rintro _ ⟨x, rfl⟩
        exact ⟨x, rfl⟩
      · rintro _ ⟨η, rfl⟩
        obtain ⟨η', h1, h2⟩ := exists_local hL P η
        refine ⟨⟨η', fun U hU => h2 U fun e => hP (e ▸ hU)⟩, ?_⟩
        simpa [f] using h1
    have hle : Zs v (insert P S) ≤ Zs v S := fun η h U hU => h U (Finset.mem_insert_of_mem hU)
    have hker : LinearMap.ker f = (Zs v (insert P S)).comap (Zs v S).subtype := by
      ext ⟨η, hη⟩
      simp only [LinearMap.mem_ker, Submodule.mem_comap, Submodule.subtype_apply, f,
        LinearMap.comp_apply]
      constructor
      · intro h U hU
        rcases Finset.mem_insert.mp hU with rfl | hU
        · exact h
        · exact hη U hU
      · intro h
        exact h P (Finset.mem_insert_self P S)
    have h1 := LinearMap.finrank_range_add_finrank_ker f
    rw [hrange, hker, (Submodule.comapSubtypeEquivOfLe hle).finrank_eq] at h1
    omega

theorem lsum_apply (N : V3) (η : Fin n → ZMod 2) :
    lsum v N η = ∑ U ∈ line N, coef U (∑ i, η i • v i U) := by
  simp only [lsum, LinearMap.sum_apply, LinearMap.comp_apply, qvL_apply]
  rfl

theorem E_le_Z (N : V3) : E v N ≤ Zs v (line N) := by
  rintro η ⟨lam, hl⟩ U hU
  rw [eps_apply, hl U (mem_line.mp hU), cross_smul_self]

theorem lsum_E {N : V3} {η : Fin n → ZMod 2} (hη : η ∈ E v N) : lsum v N η = 0 := by
  obtain ⟨lam, hl⟩ := hη
  rw [lsum_apply]
  rw [Finset.sum_congr rfl fun U hU => by rw [hl U (mem_line.mp hU), coef_smul_self]]
  exact line_sum_dot N lam

open Classical in
/-- **`dim E_N + [N active] ≤ dim Z_{N^⊥}`.** -/
theorem finrank_E_add_Z (N : V3) :
    finrank (ZMod 2) (E v N) + (if ActiveZ v N then 1 else 0) ≤
      finrank (ZMod 2) (Zs v (line N)) := by
  split_ifs with hact
  · obtain ⟨η0, hη0, hne⟩ := hact
    let g : Zs v (line N) →ₗ[ZMod 2] ZMod 2 := (lsum v N).comp (Zs v (line N)).subtype
    have hsurj : Function.Surjective g := by
      intro c
      refine ⟨c • ⟨η0, hη0⟩, ?_⟩
      have h1 : lsum v N η0 = 1 := eq_one_of_ne_zero _ hne
      simp [g, h1]
    have hr : finrank (ZMod 2) (LinearMap.range g) = 1 := by
      rw [LinearMap.range_eq_top.mpr hsurj, finrank_top, Module.finrank_self]
    have h2 := LinearMap.finrank_range_add_finrank_ker g
    have hle : E v N ≤ (LinearMap.ker g).map (Zs v (line N)).subtype := by
      intro η hη
      exact ⟨⟨η, E_le_Z N hη⟩, lsum_E hη, rfl⟩
    have h3 := Submodule.finrank_mono hle
    rw [Submodule.finrank_map_subtype_eq] at h3
    omega
  · simpa using Submodule.finrank_mono (E_le_Z (v := v) N)

theorem mixL_apply (η : Fin n → ZMod 2) :
    mixL v η = ∑ U, cross U (∑ i, η i • v i U) := by
  simp only [mixL, LinearMap.sum_apply, LinearMap.comp_apply, qvL_apply]
  rfl

section Tables

variable (h0 : ∀ i, v i 0 = 0) (hpar : ∀ i, ∑ U, v i U = 0)
include h0 hpar

omit hpar in
theorem qv_zero (η : Fin n → ZMod 2) : ∑ i, η i • v i 0 = 0 := by
  simp [h0]

omit h0 in
theorem qv_parity (η : Fin n → ZMod 2) : ∑ U, ∑ i, η i • v i U = 0 := by
  rw [Finset.sum_comm]
  simp [← Finset.smul_sum, hpar]

/-- The line value (5) of a table that is parallel off `P`, on a line not through `P`. -/
theorem lsum_local {η : Fin n → ZMod 2} {P N : V3}
    (hloc : ∀ U, U ≠ P → cross U (∑ i, η i • v i U) = 0) (hNP : dot N P = 1) :
    lsum v N η =
      (∑ U, if U = P then 0 else coef U (∑ i, η i • v i U)) + dot N (∑ i, η i • v i P) := by
  set w : V3 → V3 := fun U => ∑ i, η i • v i U with hw
  have hw0 : w 0 = 0 := qv_zero h0 η
  have hwsum : ∑ U, w U = 0 := qv_parity hpar η
  set g : V3 → ZMod 2 := fun U => if U = P then 0 else coef U (w U) with hg
  have hval : ∀ U, w U = (if U = P then w P else 0) + g U • U := by
    intro U
    by_cases hUP : U = P
    · subst hUP
      simp [hg]
    · simp only [hUP, ite_false, zero_add, hg]
      by_cases hU0 : U = 0
      · subst hU0
        simp [hw0]
      · exact par_coef U (w U) hU0 (hloc U hUP)
  have h4 : w P = ∑ U, g U • U := by
    have hsum := hwsum
    rw [Finset.sum_congr rfl fun U _ => hval U, Finset.sum_add_distrib,
      Finset.sum_ite_eq' Finset.univ P] at hsum
    simp only [Finset.mem_univ, ite_true] at hsum
    have := congrArg (fun x => x + ∑ U, g U • U) hsum
    simp only [zero_add, add_assoc, add_self_V3, add_zero] at this
    exact this
  have hline : lsum v N η = ∑ U, (1 + dot N U) * g U := by
    rw [lsum_apply, line, Finset.sum_filter]
    refine Finset.sum_congr rfl fun U _ => ?_
    rw [← indicator_line]
    by_cases hU : dot N U = 0
    · have hUP : U ≠ P := by
        rintro rfl
        rw [hU] at hNP
        exact zero_ne_one hNP
      simp [hU, hg, hUP, hw]
    · simp [hU]
  change lsum v N η = (∑ U, g U) + dot N (w P)
  rw [hline, h4, dot_sum]
  simp only [add_mul, one_mul, Finset.sum_add_distrib, dot_smul]
  congr 1
  exact Finset.sum_congr rfl fun U _ => mul_comm _ _

/-- **Mixed rank three forces four active lines.** -/
theorem four_activeZ (hL : LocGen v) (hmix : ∀ w : V3, w ≠ 0 → ∃ η, dot w (mixL v η) ≠ 0) :
    4 ≤ (nz.filter (ActiveZ v)).card := by
  classical
  by_contra hlt
  replace hlt := Nat.lt_of_not_le hlt
  obtain ⟨a, b, c, habc⟩ : ∃ a b c : V3,
      ∀ N ∈ nz.filter (ActiveZ v), N = a ∨ N = b ∨ N = c := by
    set S := nz.filter (ActiveZ v)
    interval_cases hS : S.card
    · exact ⟨0, 0, 0, fun N hN => by simp [Finset.card_eq_zero.mp hS] at hN⟩
    · obtain ⟨x, hx⟩ := Finset.card_eq_one.mp hS
      exact ⟨x, x, x, fun N hN => by rw [hx] at hN; simp at hN; exact Or.inl hN⟩
    · obtain ⟨x, y, -, hxy⟩ := Finset.card_eq_two.mp hS
      exact ⟨x, y, y, fun N hN => by rw [hxy] at hN; simp at hN; tauto⟩
    · obtain ⟨x, y, z, -, -, -, hxyz⟩ := Finset.card_eq_three.mp hS
      exact ⟨x, y, z, fun N hN => by rw [hxyz] at hN; simpa using hN⟩
  obtain ⟨w, hw0, hab, hac, hbc⟩ := pair_lemma a b c
  have hpair : ∀ N ∈ nz.filter (ActiveZ v), ∀ N' ∈ nz.filter (ActiveZ v),
      dot w (N + N') = 0 := by
    intro N hN N' hN'
    rcases habc N hN with rfl | rfl | rfl <;> rcases habc N' hN' with rfl | rfl | rfl <;>
      first
      | rw [add_self_V3, dot_zero]
      | assumption
      | rwa [add_comm]
  -- the mixed coefficient of a table that is parallel off `P`
  have hloc : ∀ (P : V3) (η : Fin n → ZMod 2), (∀ U, U ≠ P → eps v U η = 0) →
      dot w (mixL v η) = 0 := by
    intro P η hη
    have hmixed : mixL v η = eps v P η := by
      rw [mixL_apply, eps_apply]
      exact Finset.sum_eq_single P (fun U _ hUP => by rw [← eps_apply]; exact hη U hUP)
        (by simp)
    rw [hmixed]
    by_cases hne : eps v P η = 0
    · rw [hne, dot_zero]
    have hP0 : P ≠ 0 := by
      rintro rfl
      exact hne (eps_zero_pt v η)
    have hloc' : ∀ U, U ≠ P → cross U (∑ i, η i • v i U) = 0 := fun U hU => by
      rw [← eps_apply]; exact hη U hU
    rw [eps_apply] at hne ⊢
    obtain ⟨N, N', hN, hN', hc, hc', hsum⟩ :=
      two_normals P (∑ i, η i • v i P)
        (∑ U, if U = P then 0 else coef U (∑ i, η i • v i U)) hne
    have hact : ∀ M, dot M P = 1 →
        (∑ U, if U = P then 0 else coef U (∑ i, η i • v i U)) +
          dot M (∑ i, η i • v i P) = 1 → M ∈ nz.filter (ActiveZ v) := by
      intro M hM hval
      refine Finset.mem_filter.mpr ⟨?_, η, ?_, ?_⟩
      · refine Finset.mem_filter.mpr ⟨Finset.mem_univ _, ?_⟩
        rintro rfl
        rw [dot_zero_left] at hM
        exact zero_ne_one hM
      · intro U hU
        apply hη U
        rintro rfl
        rw [mem_line.mp hU] at hM
        exact zero_ne_one hM
      · rw [lsum_local h0 hpar hloc' hM, hval]
        exact one_ne_zero
    rw [← hsum]
    exact hpair N (hact N hN hc) N' (hact N' hN' hc')
  obtain ⟨η1, hη1⟩ := hmix w hw0
  apply hη1
  obtain ⟨ηP, hsum, hl⟩ := hL η1
  rw [hsum, map_sum, dot_sum]
  exact Finset.sum_eq_zero fun P _ => hloc P (ηP P) (hl P)

/-- The parallel part `Z_univ` is at most one dimension above the gauges, and if it is not
inside them, every line is active. -/
theorem Z_univ_wall :
    finrank (ZMod 2) (Zs v Finset.univ) ≤ finrank (ZMod 2) (gaugeSp v) + 1 ∧
      (finrank (ZMod 2) (gaugeSp v) < finrank (ZMod 2) (Zs v Finset.univ) →
        ∀ N ∈ nz, ActiveZ v N) := by
  classical
  let N0 : V3 := ![1, 0, 0]
  have hN0 : N0 ≠ 0 := by decide
  -- every `η ∈ Z_univ` is an affine table
  have haff : ∀ η ∈ Zs v Finset.univ, ∃ (c : ZMod 2) (l : V3),
      ∀ U, ∑ i, η i • v i U = (c + dot l U) • U := by
    intro η hη
    apply parallel_parity _ (qv_zero h0 η) (qv_parity hpar η)
    intro U
    rw [← eps_apply]
    exact hη U (Finset.mem_univ U)
  have hlsum : ∀ η ∈ Zs v Finset.univ, ∀ N, N ≠ 0 → lsum v N η = lsum v N0 η := by
    intro η hη N hN
    obtain ⟨c, l, hcl⟩ := haff η hη
    rw [lsum_apply, lsum_apply]
    simp only [hcl]
    rw [line_sum_affine N l c hN, line_sum_affine N0 l c hN0]
  let g : Zs v Finset.univ →ₗ[ZMod 2] ZMod 2 := (lsum v N0).comp (Zs v Finset.univ).subtype
  have hkerle : (LinearMap.ker g).map (Zs v Finset.univ).subtype ≤ (gaugeSp v).map (LinearMap.fst _ _ _) := by
    rintro _ ⟨⟨η, hη⟩, hg, rfl⟩
    obtain ⟨c, l, hcl⟩ := haff η hη
    have hc : c = 0 := by
      have := line_sum_affine N0 l c hN0
      have hg' : lsum v N0 η = 0 := hg
      rw [lsum_apply] at hg'
      simp only [hcl] at hg'
      rw [← this, hg']
    refine ⟨(η, l), fun U => ?_, rfl⟩
    rw [hcl U, hc, zero_add]
  have hfst : finrank (ZMod 2) ((gaugeSp v).map (LinearMap.fst _ _ _)) ≤
      finrank (ZMod 2) (gaugeSp v) := Submodule.finrank_map_le _ _
  have hk := Submodule.finrank_mono hkerle
  rw [Submodule.finrank_map_subtype_eq] at hk
  have h2 := LinearMap.finrank_range_add_finrank_ker g
  have hr : finrank (ZMod 2) (LinearMap.range g) ≤ 1 := by
    have := Submodule.finrank_le (LinearMap.range g)
    rwa [Module.finrank_self] at this
  refine ⟨by omega, fun hlt N hN => ?_⟩
  have hr1 : finrank (ZMod 2) (LinearMap.range g) ≠ 0 := by omega
  obtain ⟨⟨η, hη⟩, hne⟩ : ∃ x : Zs v Finset.univ, g x ≠ 0 := by
    by_contra hall
    push Not at hall
    apply hr1
    rw [Submodule.finrank_eq_zero, eq_bot_iff]
    rintro _ ⟨x, rfl⟩
    exact (Submodule.mem_bot _).mpr (hall x)
  refine ⟨η, fun U _ => hη U (Finset.mem_univ U), ?_⟩
  rw [hlsum η hη N (Finset.mem_filter.mp hN).2]
  exact hne

end Tables

/-- Each point lies on three lines: the double count of `∑_N ∑_{P ∈ N^⊥}`. -/
theorem sum_line_sum (f : V3 → ℕ) (hf : f 0 = 0) :
    ∑ N ∈ nz, ∑ P ∈ line N, f P = 3 * ∑ P, f P := by
  classical
  simp only [line, Finset.sum_filter]
  rw [Finset.sum_comm, Finset.mul_sum]
  refine Finset.sum_congr rfl fun P _ => ?_
  by_cases hP : P = 0
  · subst hP
    simp [hf]
  · have := card_dot_zero P hP
    calc ∑ N ∈ nz, (if dot N P = 0 then f P else 0)
        = ∑ N ∈ nz, (if dot N P = 0 then 1 else 0 : ℕ) * f P := by
          refine Finset.sum_congr rfl fun N _ => ?_
          split_ifs <;> simp
      _ = 3 * f P := by rw [← Finset.sum_mul, this]

/-- **The basis-free count.** `∑_{N ≠ 0} dim E_N + 4 ≤ 4n + 3 dim G`. -/
theorem sum_finrank_E_le (h0 : ∀ i, v i 0 = 0) (hpar : ∀ i, ∑ U, v i U = 0) (hL : LocGen v)
    (hmix : ∀ w : V3, w ≠ 0 → ∃ η, dot w (mixL v η) ≠ 0) :
    ∑ N ∈ nz, finrank (ZMod 2) (E v N) + 4 ≤ 4 * n + 3 * finrank (ZMod 2) (gaugeSp v) := by
  classical
  set r : V3 → ℕ := fun P => finrank (ZMod 2) (LinearMap.range (eps v P)) with hr
  have hr0 : r 0 = 0 := by
    simp only [hr]
    rw [Submodule.finrank_eq_zero, eq_bot_iff]
    rintro _ ⟨η, rfl⟩
    exact (Submodule.mem_bot _).mpr (eps_zero_pt v η)
  have hZN : ∀ N, finrank (ZMod 2) (Zs v (line N)) + ∑ P ∈ line N, r P = n :=
    fun N => finrank_Z_add hL (line N)
  have hZ0 : finrank (ZMod 2) (Zs v Finset.univ) + ∑ P, r P = n := finrank_Z_add hL _
  have hdc := sum_line_sum r hr0
  have hsumZ : ∑ N ∈ nz, finrank (ZMod 2) (Zs v (line N)) + 3 * ∑ P, r P = 7 * n := by
    rw [← hdc, ← Finset.sum_add_distrib, Finset.sum_congr rfl fun N _ => hZN N,
      Finset.sum_const, show nz.card = 7 from card_nonzero, smul_eq_mul]
  have hsumE : ∑ N ∈ nz, finrank (ZMod 2) (E v N) + (nz.filter (ActiveZ v)).card ≤
      ∑ N ∈ nz, finrank (ZMod 2) (Zs v (line N)) := by
    rw [Finset.card_filter, ← Finset.sum_add_distrib]
    exact Finset.sum_le_sum fun N _ => finrank_E_add_Z N
  obtain ⟨hw1, hw2⟩ := Z_univ_wall h0 hpar
  by_cases hwall : finrank (ZMod 2) (gaugeSp v) < finrank (ZMod 2) (Zs v Finset.univ)
  · have hall : nz.filter (ActiveZ v) = nz :=
      Finset.filter_true_of_mem fun N hN => hw2 hwall N hN
    rw [hall, show nz.card = 7 from card_nonzero] at hsumE
    omega
  · have h4 := four_activeZ h0 hpar hL hmix
    omega

end Count

end YangBounds.Slope.Binary.Fano

open YangBounds.Slope.Binary.Fano in
#print axioms sum_finrank_E_le
