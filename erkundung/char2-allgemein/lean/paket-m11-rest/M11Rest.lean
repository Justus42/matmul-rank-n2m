module

public import YangBounds.M11Defect

@[expose] public section

/-! # K6 and K7 at `m = 11`: the profile `A₁₁` is impossible

Außerhalb der Stufen, ungeprüft, kein Status.

Prose source: `erkundung/a10-a12/fable-beweisarchitektur.md`, §4 (Folgerung P1 and the exception
`m = 11`, `r = (9,6,6)`), §5 (Lemma R1), and `erkundung/a10-a12/codex-astra-a11-a12-f2.md`, §3 last
paragraph and §4 last paragraph (Astra's treatment of the exception).

Let `alg` be an algorithm of length 54 for `⟨3,2,11⟩` over `ZMod 2` with twelve rank-two terms
(profile `A₁₁`, `eleven_omega_rval`). Per colour `c` write `r_c = dim S_c`, `w_c = dim W_c`,
`e_c = dim Z_c` (`M11Defect.lean`). The numbers satisfy

* `12 + r_c ≤ 3 w_c` (Astra's inequality, `card_add_finrank_S_le`),
* `3 e_c + 2 w_c ≤ 2 r_c` (`three_mul_add_le`, with S2 from `eleven_s1`, `eleven_S2`),
* `r_0 + r_1 + r_2 ≤ 21` (S1 for `U′ = X`, `eleven_sum_S`),
* `2 ≤ b + e_0 + e_1 + e_2`, `b = dim Λ` the dimension of the relation space (`eleven_b_bound`;
  Fable's `b ≥ 2 + 2l − Σ e_c` with S1 for `U′ = X′` in place of the count of `V₀ ∩ F₂³ ⊗ X′`).

**Direct case** (`e = 0`): `PointS1` (`eleven_pointS1_of_direct`) and `b ≥ 2` give two different
nonempty relations, which `not_openA11` excludes.

**Exception** (`e_c ≥ 1` for some `c`): the numbers force `r_c = 9`, `e_c = 1`, `e_{c'} = 0` else,
hence `b ≥ 1`. A nonzero relation contains a minimal one, which meets at least six lines (`(L)`,
`eleven_lines`) and hence at least three points in colour `c` (`three_points`). Its pieces at
these points are three independent vectors in the kernel `K_c` of `F₂^Ω → ⊕_P G_{P,c}`, which
has dimension `12 − (r_c + e_c) ≤ 2` (`finrank_Kc`). This is Astra's argument; the bound
`e_c ≤ 1` comes from `three_mul_add_le` instead of Astra's column argument.

**Results.** `eleven_not_A11` and
`eleven_rank_of_noE11 : NoProfile11 (ZMod 2) profileE11 → 55 ≤ tensorRank (ZMod 2) 3 2 11`. -/

namespace YangBounds.A10

open Finset Module

/-- Two points lie on at most five lines together. -/
theorem lines_two_pts : ∀ P Q : Fin 8,
    (univ.filter fun n : Fin 7 => OnL n P ∨ OnL n Q).card ≤ 5 := by
  decide +kernel

/-- A frame set meeting at least six lines meets at least three points in every colour. -/
theorem three_points {Ω : Type*} [DecidableEq Ω] {fr : Ω → Fin 3 → Fin 8}
    (hv : ∀ t, Valid (fr t)) {T : Finset Ω} (hT : 6 ≤ (lines fr T).card) (c : Fin 3) :
    ∃ t₁ ∈ T, ∃ t₂ ∈ T, ∃ t₃ ∈ T, fr t₁ c ≠ fr t₂ c ∧ fr t₁ c ≠ fr t₃ c ∧ fr t₂ c ≠ fr t₃ c := by
  by_contra h
  push Not at h
  have hne : T.Nonempty := by
    rw [Finset.nonempty_iff_ne_empty]
    rintro rfl
    simp [lines] at hT
  obtain ⟨t₁, h₁⟩ := hne
  have key : ∃ Q, ∀ t ∈ T, fr t c = fr t₁ c ∨ fr t c = Q := by
    by_cases hall : ∀ t ∈ T, fr t c = fr t₁ c
    · exact ⟨fr t₁ c, fun t ht => Or.inl (hall t ht)⟩
    · push Not at hall
      obtain ⟨t₂, h₂, h12⟩ := hall
      refine ⟨fr t₂ c, fun t ht => ?_⟩
      by_contra hc
      push Not at hc
      exact hc.2 (h t₁ h₁ t₂ h₂ t ht (Ne.symm h12) (Ne.symm hc.1)).symm
  obtain ⟨Q, hQ⟩ := key
  have hsub : lines fr T ⊆ univ.filter fun n : Fin 7 => OnL n (fr t₁ c) ∨ OnL n Q := by
    intro n hn
    obtain ⟨t, ht, rfl⟩ := Finset.mem_image.mp hn
    refine mem_filter.mpr ⟨mem_univ _, ?_⟩
    rcases hQ t ht with h' | h'
    · exact Or.inl (h' ▸ onL_lineOf _ (hv t) c)
    · exact Or.inr (h' ▸ onL_lineOf _ (hv t) c)
  have := (card_le_card hsub).trans (lines_two_pts _ _)
  omega

section Eleven

variable (alg : BilinearAlgorithm (ZMod 2) 3 2 11 54)

/-- **S2 at `m = 11`** (twelve rank-two terms). -/
theorem eleven_S2 (h12 : Fintype.card (OmegaT alg) = 12) (c : Fin 3) : S2 (Gc alg c) := by
  intro P Q hPQ hP hQ u hu hu'
  by_contra hu0
  have hU : ((ZMod 2) ∙ u) ≠ ⊥ := by
    rw [Ne, Submodule.span_singleton_eq_bot]; exact hu0
  have hs := eleven_s1 ten_rank_ge_50 alg h12 _ hU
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

theorem Wrow_mono {m : ℕ} {U U' : Submodule (ZMod 2) (Fin m → ZMod 2)} (h : U ≤ U') :
    Wrow U ≤ Wrow U' := fun _ hN i => h (hN i)

/-- S1 for a subspace `U′` containing all `W_c`: `Σ_c r_c + 1 ≤ 2 dim U′`. -/
theorem eleven_sum_S_le (h12 : Fintype.card (OmegaT alg) = 12)
    (U : Submodule (ZMod 2) (Fin 11 → ZMod 2)) (hU : U ≠ ⊥)
    (hW : ∀ c, Wof (Fall (Gc alg c)) ≤ U) :
    finrank (ZMod 2) (Sof (Fall (Gc alg 0))) + finrank (ZMod 2) (Sof (Fall (Gc alg 1))) +
      finrank (ZMod 2) (Sof (Fall (Gc alg 2))) + 1 ≤ 2 * finrank (ZMod 2) U := by
  have hs := eleven_s1 ten_rank_ge_50 alg h12 U hU
  rw [Fin.sum_univ_three] at hs
  have hle : ∀ c, Sof (Fall (Gc alg c)) ≤ (Dsp alg c ⊓ Wrow U : Submodule _ _) := fun c =>
    le_inf (Sof_le_D alg c) ((Sof_le_Wrow alg c).trans (Wrow_mono (hW c)))
  have h0 := Submodule.finrank_mono (hle 0)
  have h1 := Submodule.finrank_mono (hle 1)
  have h2 := Submodule.finrank_mono (hle 2)
  omega

/-- `Σ_c r_c ≤ 2m − 1 = 21` (S1 for `U′ = X`). -/
theorem eleven_sum_S (h12 : Fintype.card (OmegaT alg) = 12) :
    finrank (ZMod 2) (Sof (Fall (Gc alg 0))) + finrank (ZMod 2) (Sof (Fall (Gc alg 1))) +
      finrank (ZMod 2) (Sof (Fall (Gc alg 2))) ≤ 21 := by
  have h := eleven_sum_S_le alg h12 ⊤ top_ne_bot fun _ => le_top
  rw [finrank_top, Module.finrank_fintype_fun_eq_card, Fintype.card_fin] at h
  omega

theorem Gloc_univ (P : Fin 8) (c : Fin 3) :
    Gloc (frameOf alg) (rval alg) univ (P, c) = Gc alg c P := by
  unfold Gloc Gc Gsp
  congr 1
  ext x
  simp

/-- `Σ_{P,c} dim G_{P,c} = Σ_c (r_c + e_c)`. -/
theorem sum_finrank_Gloc :
    ∑ g, finrank (ZMod 2) (Gloc (frameOf alg) (rval alg) univ g) =
      ∑ c, (finrank (ZMod 2) (Sof (Fall (Gc alg c))) +
        finrank (ZMod 2) (LinearMap.ker (sumT (Gc alg c)))) := by
  rw [Fintype.sum_prod_type, Finset.sum_comm]
  refine sum_congr rfl fun c _ => ?_
  rw [← finrank_Dsum_eq_S, finrank_Dsum]
  exact sum_congr rfl fun P _ => by rw [Gloc_univ]

theorem mem_Gloc_univ {c : Fin 3} {P : Fin 8} {g : Fin 11 → ZMod 2} (hg : g ∈ Gc alg c P) :
    g ∈ Gloc (frameOf alg) (rval alg) univ (P, c) := by
  rwa [Gloc_univ]

/-- `W_c ≤ X′`, `X′` the range of the summation `σ`. -/
theorem Wof_le_range_sigma (c : Fin 3) :
    Wof (Fall (Gc alg c)) ≤ LinearMap.range (sigma (frameOf alg) (rval alg) univ) := by
  classical
  rw [Wof, Submodule.span_le]
  rintro _ ⟨x, hx, rfl⟩
  refine ⟨Pi.single (x.1, c) ⟨x.2, mem_Gloc_univ alg (mem_Fall.mp hx)⟩, ?_⟩
  rw [sigma_apply, sum_eq_single (x.1, c)]
  · simp
  · intro g _ hg
    simp [Pi.single_eq_of_ne hg]
  · simp

/-- **Lemma R1 with defects**: `2 ≤ b + e_0 + e_1 + e_2`. -/
theorem eleven_b_bound (h12 : Fintype.card (OmegaT alg) = 12)
    (hRne : ∀ t c, rval alg t c ≠ 0) :
    2 ≤ finrank (ZMod 2) (LinearMap.ker (psi (frameOf alg) (rval alg) univ)) +
      (finrank (ZMod 2) (LinearMap.ker (sumT (Gc alg 0))) +
        finrank (ZMod 2) (LinearMap.ker (sumT (Gc alg 1))) +
          finrank (ZMod 2) (LinearMap.ker (sumT (Gc alg 2)))) := by
  classical
  set σ := sigma (frameOf alg) (rval alg) (univ : Finset (OmegaT alg))
  have hpos : 0 < Fintype.card (OmegaT alg) := by omega
  obtain ⟨t₀⟩ := Fintype.card_pos_iff.mp hpos
  have hU : LinearMap.range σ ≠ ⊥ := by
    intro h
    have hmem := Wof_le_range_sigma alg 0 (rval_mem_W alg 0 t₀)
    rw [h, Submodule.mem_bot] at hmem
    exact hRne t₀ 0 hmem
  have hS := eleven_sum_S_le alg h12 _ hU (Wof_le_range_sigma alg)
  have hpsi : LinearMap.range (psi (frameOf alg) (rval alg) univ) ≤ LinearMap.ker σ := by
    rintro _ ⟨x, rfl⟩
    rw [LinearMap.mem_ker]
    simp only [σ, psi, LinearMap.sum_apply, LinearMap.smulRight_apply, map_sum, map_smul,
      sigma_phi (rightVal_sum alg), smul_zero, sum_const_zero]
  have h2 := Submodule.finrank_mono hpsi
  have h3 := LinearMap.finrank_range_add_finrank_ker σ
  have h4 := LinearMap.finrank_range_add_finrank_ker (psi (frameOf alg) (rval alg) univ)
  have h7 : finrank (ZMod 2) (↥(univ : Finset (OmegaT alg)) → ZMod 2) = 12 := by
    rw [Module.finrank_fintype_fun_eq_card, Fintype.card_coe, card_univ, h12]
  have hX := Submodule.finrank_le (LinearMap.range σ)
  rw [Module.finrank_fintype_fun_eq_card, Fintype.card_fin] at hX
  rw [finrank_Wsum, sum_finrank_Gloc, Fin.sum_univ_three] at h3
  omega

/-- **`PointS1` at `m = 11`** when every colour is point-direct. -/
theorem eleven_pointS1_of_direct (h12 : Fintype.card (OmegaT alg) = 12)
    (hdir : ∀ c, finrank (ZMod 2) (LinearMap.ker (sumT (Gc alg c))) = 0) :
    PointS1 (frameOf alg) (rval alg) := by
  intro U hU G' hG'
  have hs1 := eleven_s1 ten_rank_ge_50 alg h12 U hU
  have key : ∀ c, ∑ P : Fin 8, finrank (ZMod 2) (G' (P, c)) ≤
      finrank (ZMod 2) (Dsp alg c ⊓ Wrow U : Submodule _ _) := by
    intro c
    let Ψ : (∀ P : Fin 8, ↥(G' (P, c))) →ₗ[ZMod 2] E 11 :=
      ∑ P, (outerL (decode P)).comp ((G' (P, c)).subtype.comp (LinearMap.proj P))
    have hΨ : ∀ v, Ψ v = ∑ P, outerL (decode P) (v P : Fin 11 → ZMod 2) := by
      intro v; simp [Ψ]
    have hmem : ∀ (v : ∀ P : Fin 8, ↥(G' (P, c))) P,
        (v P : Fin 11 → ZMod 2) ∈ U ∧ (v P : Fin 11 → ZMod 2) ∈ Gc alg c P := fun v P =>
      Submodule.mem_inf.mp (hG' (P, c) (v P).2)
    have hker : LinearMap.ker (sumT (Gc alg c)) = ⊥ :=
      Submodule.finrank_eq_zero.mp (hdir c)
    have hinj : Function.Injective Ψ := by
      rw [← LinearMap.ker_eq_bot, LinearMap.ker_eq_bot']
      intro v hv
      let z : Dsum (Gc alg c) := fun P => ⟨v P, (hmem v P).2⟩
      have hz : z ∈ LinearMap.ker (sumT (Gc alg c)) := by
        rw [LinearMap.mem_ker, sumT_apply, ← hv, hΨ]
      rw [hker, Submodule.mem_bot] at hz
      funext P
      have h1 : ((z P : ↥(Gc alg c P)) : Fin 11 → ZMod 2) = 0 := by rw [hz]; rfl
      exact Subtype.ext h1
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

/-! ## The kernel `K_c` of one colour -/

/-- Restriction of `⊕_{P,c} G_{P,c}` to one colour. -/
noncomputable def projC (c : Fin 3) :
    Wsum (frameOf alg) (rval alg) univ →ₗ[ZMod 2]
      ∀ P : Fin 8, ↥(Gloc (frameOf alg) (rval alg) univ (P, c)) :=
  LinearMap.pi fun P => LinearMap.proj (P, c)

/-- `F₂^Ω → ⊕_P G_{P,c}`. -/
noncomputable def psiC (c : Fin 3) :=
  (projC alg c).comp (psi (frameOf alg) (rval alg) univ)

theorem psiC_coe (c : Fin 3) (x : ↥(univ : Finset (OmegaT alg)) → ZMod 2) (P : Fin 8) :
    ((psiC alg c x P : ↥(Gloc (frameOf alg) (rval alg) univ (P, c))) : Fin 11 → ZMod 2) =
      ∑ t : ↥(univ : Finset (OmegaT alg)),
        x t • (if frameOf alg t.1 c = P then rval alg t.1 c else 0) := by
  simp only [psiC, projC, LinearMap.coe_comp, Function.comp_apply, LinearMap.pi_apply,
    LinearMap.proj_apply]
  rw [psi_apply]
  simp_rw [phi_coe]

theorem psiC_surjective (c : Fin 3) : Function.Surjective (psiC alg c) := by
  classical
  rw [← LinearMap.range_eq_top]
  set Rg := LinearMap.range (psiC alg c)
  have hsingle : ∀ P (g : ↥(Gloc (frameOf alg) (rval alg) univ (P, c))),
      Pi.single (M := fun Q : Fin 8 => ↥(Gloc (frameOf alg) (rval alg) univ (Q, c))) P g ∈ Rg := by
    intro P
    let L := LinearMap.single (ZMod 2)
      (fun Q : Fin 8 => ↥(Gloc (frameOf alg) (rval alg) univ (Q, c))) P
    suffices hs : ∀ x ∈ ({x | ∃ t ∈ (univ : Finset (OmegaT alg)), frameOf alg t c = P ∧
        rval alg t c = x} : Set (Fin 11 → ZMod 2)),
        x ∈ (Rg.comap L).map (Gloc (frameOf alg) (rval alg) univ (P, c)).subtype by
      intro g
      have hg : (g : Fin 11 → ZMod 2) ∈
          (Rg.comap L).map (Gloc (frameOf alg) (rval alg) univ (P, c)).subtype :=
        (Submodule.span_le.mpr hs : Submodule.span (ZMod 2) _ ≤ _) g.2
      obtain ⟨g', hg', he⟩ := hg
      have : g' = g := Subtype.ext he
      rw [← this]
      exact hg'
    rintro _ ⟨t, -, hP, rfl⟩
    refine ⟨⟨rval alg t c, by rw [← hP]; exact mem_Gloc (frameOf alg) (rval alg) univ (mem_univ t) c⟩,
      ?_, rfl⟩
    · rw [SetLike.mem_coe, Submodule.mem_comap]
      refine ⟨Pi.single ⟨t, mem_univ t⟩ 1, ?_⟩
      funext Q
      apply Subtype.ext
      rw [psiC_coe]
      rw [sum_eq_single ⟨t, mem_univ t⟩]
      · by_cases hQ : Q = P
        · subst hQ
          simp [L, hP]
        · have : frameOf alg t c ≠ Q := fun h => hQ (h.symm.trans hP)
          simp [L, this, Pi.single_eq_of_ne hQ]
      · intro s _ hs
        simp [Pi.single_eq_of_ne hs]
      · simp
  rw [eq_top_iff]
  intro v _
  rw [← Finset.univ_sum_single v]
  exact sum_mem fun P _ => hsingle P (v P)

/-- `dim K_c + r_c + e_c = 12`. -/
theorem finrank_Kc (h12 : Fintype.card (OmegaT alg) = 12) (c : Fin 3) :
    finrank (ZMod 2) (LinearMap.ker (psiC alg c)) + (finrank (ZMod 2) (Sof (Fall (Gc alg c))) +
      finrank (ZMod 2) (LinearMap.ker (sumT (Gc alg c)))) = 12 := by
  have h := LinearMap.finrank_range_add_finrank_ker (psiC alg c)
  rw [LinearMap.range_eq_top.mpr (psiC_surjective alg c), finrank_top,
    Module.finrank_pi_fintype, Module.finrank_fintype_fun_eq_card, Fintype.card_coe, card_univ,
    h12] at h
  rw [← finrank_Dsum_eq_S, finrank_Dsum]
  have : ∑ P, finrank (ZMod 2) (Gloc (frameOf alg) (rval alg) univ (P, c)) =
      ∑ P, finrank (ZMod 2) (Gc alg c P) := sum_congr rfl fun P _ => by rw [Gloc_univ]
  omega

/-- The piece of a relation at one point of colour `c`. -/
noncomputable def piece (T : Finset (OmegaT alg)) (c : Fin 3) (P : Fin 8) :
    ↥(univ : Finset (OmegaT alg)) → ZMod 2 :=
  fun t => if t.1 ∈ T ∧ frameOf alg t.1 c = P then 1 else 0

theorem piece_mem {T : Finset (OmegaT alg)} (hT : IsRel (frameOf alg) (rval alg) T) (c : Fin 3)
    (P : Fin 8) : piece alg T c P ∈ LinearMap.ker (psiC alg c) := by
  classical
  rw [LinearMap.mem_ker]
  funext Q
  apply Subtype.ext
  rw [psiC_coe]
  change _ = (0 : Fin 11 → ZMod 2)
  let g : OmegaT alg → (Fin 11 → ZMod 2) := fun t =>
    (if t ∈ T ∧ frameOf alg t c = P then (1 : ZMod 2) else 0) •
      (if frameOf alg t c = Q then rval alg t c else 0)
  change ∑ t : ↥(univ : Finset (OmegaT alg)), g t.1 = 0
  rw [Finset.sum_coe_sort univ g]
  by_cases hQ : Q = P
  · subst hQ
    calc ∑ t ∈ univ, g t
        = ∑ t ∈ univ, (if t ∈ T.filter (fun t => frameOf alg t c = Q) then rval alg t c
            else 0) := by
          refine sum_congr rfl fun t _ => ?_
          by_cases h1 : t ∈ T <;> by_cases h2 : frameOf alg t c = Q <;> simp [g, h1, h2]
      _ = ∑ t ∈ T.filter (fun t => frameOf alg t c = Q), rval alg t c := by
          rw [Finset.sum_ite_mem, Finset.univ_inter]
      _ = 0 := hT Q c
  · refine sum_eq_zero fun t _ => ?_
    by_cases h : frameOf alg t c = P
    · have : frameOf alg t c ≠ Q := fun h' => hQ (h' ▸ h)
      simp [g, this]
    · simp [g, h]

/-- Three pieces at three different points are independent: `3 ≤ dim K_c`. -/
theorem three_le_finrank_Kc {T : Finset (OmegaT alg)} (hT : IsRel (frameOf alg) (rval alg) T)
    (c : Fin 3) {t₁ t₂ t₃ : OmegaT alg} (h₁ : t₁ ∈ T) (h₂ : t₂ ∈ T) (h₃ : t₃ ∈ T)
    (h12 : frameOf alg t₁ c ≠ frameOf alg t₂ c) (h13 : frameOf alg t₁ c ≠ frameOf alg t₃ c)
    (h23 : frameOf alg t₂ c ≠ frameOf alg t₃ c) :
    3 ≤ finrank (ZMod 2) (LinearMap.ker (psiC alg c)) := by
  classical
  let pts : Fin 3 → OmegaT alg := ![t₁, t₂, t₃]
  let v : Fin 3 → ↥(LinearMap.ker (psiC alg c)) := fun j =>
    ⟨piece alg T c (frameOf alg (pts j) c), piece_mem alg hT c _⟩
  have hpts : ∀ j, pts j ∈ T := by
    intro j; fin_cases j <;> simp [pts, h₁, h₂, h₃]
  have hdist : ∀ i j, frameOf alg (pts i) c = frameOf alg (pts j) c → i = j := by
    intro i j h
    fin_cases i <;> fin_cases j <;> simp_all [pts, eq_comm]
  have hli : LinearIndependent (ZMod 2) v := by
    rw [Fintype.linearIndependent_iff]
    intro g hg j
    have h0 := congrArg (fun y : ↥(LinearMap.ker (psiC alg c)) =>
      (y : ↥(univ : Finset (OmegaT alg)) → ZMod 2) ⟨pts j, mem_univ _⟩) hg
    simp only [Submodule.coe_sum, Submodule.coe_smul, Finset.sum_apply, Pi.smul_apply,
      smul_eq_mul, ZeroMemClass.coe_zero, Pi.zero_apply, v, piece] at h0
    rw [sum_eq_single j] at h0
    · simpa [hpts j] using h0
    · intro i _ hij
      have : ¬(frameOf alg (pts j) c = frameOf alg (pts i) c) :=
        fun h => hij (hdist i j h.symm)
      simp [this]
    · simp
  have := hli.fintype_card_le_finrank
  simpa using this

/-- The arithmetic of the four inequalities: at most one colour has a defect, and there
`r_c + e_c = 10`. -/
theorem defect_arith (r w e : Fin 3 → ℕ) (hA : ∀ c, 12 + r c ≤ 3 * w c)
    (hD : ∀ c, 3 * e c + 2 * w c ≤ 2 * r c) (hC : r 0 + r 1 + r 2 ≤ 21) :
    e 0 + e 1 + e 2 ≤ 1 ∧ ∀ c, 1 ≤ e c → r c + e c = 10 := by
  have := hA 0; have := hA 1; have := hA 2
  have := hD 0; have := hD 1; have := hD 2
  refine ⟨by omega, fun c hc => ?_⟩
  fin_cases c <;> simp at hc ⊢ <;> omega

/-- **`A₁₁` is impossible**: no algorithm of length 54 for `⟨3,2,11⟩` over `ZMod 2` has twelve
rank-two terms. -/
theorem eleven_not_A11 (h12 : Fintype.card (OmegaT alg) = 12) : False := by
  have hI := indepProducts_of_le alg Slope.Binary.binary_eleven_rank_ge_54
  have ht : Fintype.card (OmegaT alg) + 54 ≤ 6 * 11 := by omega
  have hRne := rightVal_ne_zero_of_card_le alg hI ht
  have hA : ∀ c, 12 + finrank (ZMod 2) (Sof (Fall (Gc alg c))) ≤
      3 * finrank (ZMod 2) (Wof (Fall (Gc alg c))) := fun c => by
    have := card_add_finrank_S_le alg hI ht c
    rwa [h12] at this
  have hD := fun c => three_mul_add_le (eleven_S2 alg h12 c) (Gc_zero alg c)
  have hC := eleven_sum_S alg h12
  have hb := eleven_b_bound alg h12 hRne
  obtain ⟨hsum, hone⟩ := defect_arith (fun c => finrank (ZMod 2) (Sof (Fall (Gc alg c))))
    (fun c => finrank (ZMod 2) (Wof (Fall (Gc alg c))))
    (fun c => finrank (ZMod 2) (LinearMap.ker (sumT (Gc alg c)))) hA hD hC
  by_cases hdir : ∀ c, finrank (ZMod 2) (LinearMap.ker (sumT (Gc alg c))) = 0
  · -- the direct case
    have hPS := eleven_pointS1_of_direct alg h12 hdir
    have h0 := hdir 0
    have h1 := hdir 1
    have h2 := hdir 2
    have hb2 : 2 ≤ finrank (ZMod 2) (LinearMap.ker (psi (frameOf alg) (rval alg) univ)) := by
      omega
    obtain ⟨x, hx, y, hy, hx0, hy0, hxy⟩ := exists_two_ne _ hb2
    exact not_openA11 alg ⟨h12.le, hRne, eleven_lines alg h12, hPS, relOf univ x, relOf univ y,
      isRel_relOf hx, isRel_relOf hy, relOf_nonempty hx0, relOf_nonempty hy0,
      fun h => hxy (relOf_injective h)⟩
  · -- the exception `r = (9,6,6)`
    push Not at hdir
    obtain ⟨c, hc⟩ := hdir
    have hrc := hone c (Nat.one_le_iff_ne_zero.mpr hc)
    have hKc := finrank_Kc alg h12 c
    have hb1 : 1 ≤ finrank (ZMod 2) (LinearMap.ker (psi (frameOf alg) (rval alg) univ)) := by
      omega
    have hne : LinearMap.ker (psi (frameOf alg) (rval alg) univ) ≠ ⊥ := by
      intro h; rw [h, finrank_bot] at hb1; omega
    obtain ⟨x, hx, hx0⟩ := Submodule.exists_mem_ne_zero_of_ne_bot hne
    obtain ⟨T₀, -, hmin⟩ := exists_minRel (isRel_relOf hx) (relOf_nonempty hx0)
    have hL := eleven_lines alg h12 T₀ hmin
    obtain ⟨t₁, h₁, t₂, h₂, t₃, h₃, d12, d13, d23⟩ := three_points (frame_valid alg) hL c
    have h3 := three_le_finrank_Kc alg hmin.1 c h₁ h₂ h₃ d12 d13 d23
    omega

end Eleven

/-- **Reduction of `55 ≤ R_{F₂}(⟨3,2,11⟩)` to `E₁₁`**: with `A₁₁` excluded (`eleven_not_A11`),
only the profile `E₁₁` remains. -/
theorem eleven_rank_of_noE11 (hE : Slope.Binary.NoProfile11 (ZMod 2) Slope.Binary.profileE11) :
    55 ≤ tensorRank (ZMod 2) 3 2 11 := by
  have h54 := Slope.Binary.binary_eleven_rank_ge_54
  by_contra h
  have heq : tensorRank (ZMod 2) 3 2 11 = 54 := by omega
  obtain ⟨alg⟩ := tensorRank_attained (K := ZMod 2) (n := 3) (l := 2) (m := 11)
  rw [heq] at alg
  rcases eleven_omega_rval alg with ⟨h1, -⟩ | ⟨alg', M, hb, hm, hs, hf, hP⟩
  · exact eleven_not_A11 alg h1
  · exact hE alg' M hb hm hs hf hP

end YangBounds.A10
