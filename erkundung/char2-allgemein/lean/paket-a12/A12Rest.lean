module

public import YangBounds.M11Rest

@[expose] public section

/-! # The profile `A₁₂` at `m = 12` over `F₂`

Außerhalb der Stufen, ungeprüft, kein Status.

Prose source: `erkundung/a10-a12/fable-beweisarchitektur.md`, §§4–6 (Satz 3), and the plan
`erkundung/lean-machbarkeit/opus-f2-lean-plan.md`, §4.3 and §5 (Auftrag L2), taken over as
Auftrag L-D in `erkundung/lean-machbarkeit/opus-f2-lean-plan-zwei.md`, §6. The file transcribes the
chain of `M11Rest.lean` (`eleven_not_A11`) from `(m, r) = (11, 54)` to `(12, 59)`.

Let `alg` be an algorithm of length 59 for `⟨3,2,12⟩` over `ZMod 2`. Then `|Ω| + 59 ≥ 72`
(`six_mul_le`, with `59 ≤ R(⟨3,2,12⟩)` from `binary_slope`). The **case hypothesis** of `A₁₂` is
`Fintype.card (OmegaT alg) = 13`, the tight case `|Ω| + r = 6m`. `twelve_A12_of_profile` connects
it with the moving-frame profile: the profiles at length 59 are `A₁₂ = (3,0,0,0,4,3,0)` and
`C₁₂ = (4,0,1,0,1,4,0)` (`binary_rest_profile_omega`), and at `A₁₂` (`g = d = 0`) the bound
`|Ω| + r ≤ 6m + 4g + 4d` gives `|Ω| = 13`.

In the case `|Ω| = 13`, per colour `c` with `r_c = dim S_c`, `w_c = dim W_c`, `e_c = dim Z_c`:

* `13 + r_c ≤ 3 w_c` (`card_add_finrank_S_le`),
* `3 e_c + 2 w_c ≤ 2 r_c` (`three_mul_add_le`, with S2 from `twelve_s1`, `twelve_S2`),
* `r_0 + r_1 + r_2 ≤ 23` (S1 for `U′ = X`, `twelve_sum_S`),
* `2 ≤ b + e_0 + e_1 + e_2` (`twelve_b_bound`).

S1 at `m = 12` (`twelve_s1`) uses `R(⟨3,2,11⟩) ≥ 55` for `dim U′ = 1` and `R(⟨3,2,10⟩) ≥ 50` for
`dim U′ = 2`; both enter **only as hypotheses** `h55`, `h50`. The file imports neither
`paket-e11*` nor uses `ten_rank_ge_50` from `K7Rel.lean`.

The arithmetic (`defect_arith_twelve`) gives `e_c = 0` for every colour: there is no exception
like `r = (9,6,6)` at `m = 11`. Hence the algorithm is point-direct, `PointS1` holds
(`twelve_pointS1_of_direct`) and `b ≥ 2` gives two different nonempty relations. They are
excluded by `no_two_relations_twelve`: every minimal relation has at least nine terms (at least
eight by `eight_le_card_of_minRel`; the eight-term case falls by Fable's table `eightCore` and the
triangle lemma `no_triangle`), and three minimal relations inside `T₁`, `T₂`, `T₁ Δ T₂` would need
`27 > 26 = 2 · 13` terms.

**Results.** `twelve_not_A12`, `twelve_A12_of_profile` and
`twelve_rank_of_noC12 : 50 ≤ R(10) → 55 ≤ R(11) → NoProfile12 (ZMod 2) profileC12 → 60 ≤ R(12)`. -/

namespace YangBounds.A12

open Finset Module
open YangBounds.A10

/-! ## Profiles and the lower bound 59 -/

/-- The profile `A₁₂` in Dot's tuple order `(v, g, d, e, h*, n, s)`. -/
def profileA12 : ℤ × ℤ × ℤ × ℤ × ℤ × ℤ × ℤ := (3, 0, 0, 0, 4, 3, 0)

/-- The profile `C₁₂`. -/
def profileC12 : ℤ × ℤ × ℤ × ℤ × ℤ × ℤ × ℤ := (4, 0, 1, 0, 1, 4, 0)

/-- The open profile exclusion at `m = 12`, length 59, over the field `K` (the body of
`NoProfile11` with `(11, 54)` replaced by `(12, 59)`). -/
def NoProfile12 (K : Type*) [Field K] (P : ℤ × ℤ × ℤ × ℤ × ℤ × ℤ × ℤ) : Prop :=
  ∀ (alg : BilinearAlgorithm (RatFunc K) 3 2 12 59)
    (M : BilinearAlgorithm (RatFunc (RatFunc K)) 3 2 12 59),
    Slope.Binary.BinaryFrame alg → Slope.Moves alg M → K327.Scaled M → K327.FiberProp M →
      (Slope.v M, Slope.g M, Slope.d M, Slope.e M, Slope.hStar M, Slope.n M, Slope.s M) ≠ P

/-- Over `F₂`: `59 ≤ tensorRank (ZMod 2) 3 2 12` (from `binary_slope`, `39 m ≤ 8 r`). -/
theorem binary_twelve_rank_ge_59 : 59 ≤ tensorRank (ZMod 2) 3 2 12 := by
  obtain ⟨alg⟩ := tensorRank_attained (K := ZMod 2) (n := 3) (l := 2) (m := 12)
  have := Slope.Binary.binary_slope (by decide) alg (Slope.Binary.binaryCoeffs_zmod_two alg)
  omega

/-! ## Two relations at `|Ω| ≤ 13` -/

section Thirteen

variable {X : Type*} [AddCommGroup X] [Module (ZMod 2) X]

/-- Under the hypotheses of `no_two_relations_eleven`, every minimal relation has at least nine
terms: eight by `eight_le_card_of_minRel`, and the eight-term case contains a triangle
(`EightCore`), which `no_triangle` excludes. -/
theorem nine_le_card_of_minRel {Ω : Type} [DecidableEq Ω] {fr : Ω → Fin 3 → Fin 8}
    {R : Ω → Fin 3 → X} [FiniteDimensional (ZMod 2) X]
    (hCore : EightCore) (hv : ∀ t, Valid (fr t))
    (hRsum : ∀ t, R t 0 + R t 1 + R t 2 = 0) (hRne : ∀ t c, R t c ≠ 0)
    (hL : ∀ T, IsMinRel fr R T → 6 ≤ (lines fr T).card) (hPS : PointS1 fr R)
    {T : Finset Ω} (hmin : IsMinRel fr R T) : 9 ≤ T.card := by
  have h8 := eight_le_card_of_minRel hv hRsum hRne hmin (hL T hmin)
    (card_le_finrank_of_minRel hRsum hRne hPS hmin)
  by_contra hlt
  have hT8 : T.card = 8 := by omega
  have h9 := card_groups_le_nine hRsum hRne hPS hmin hT8
  have hG := groupCond_of_rel hRne hmin.1
  have htri := hCore Ω fr T hv hG hT8 (hL T hmin) h9
  exact no_triangle hRsum hRne hPS hmin (by omega) htri

/-- **Fable's Satz 3 at `m = 12`, abstract form.** With at most thirteen terms, (L), `PointS1`
and the eight-term table there are no two different nonempty relations. -/
theorem no_two_relations_twelve {Ω : Type} [DecidableEq Ω] {fr : Ω → Fin 3 → Fin 8}
    {R : Ω → Fin 3 → X} [Fintype Ω] [FiniteDimensional (ZMod 2) X]
    (hCore : EightCore) (hΩ : Fintype.card Ω ≤ 13) (hv : ∀ t, Valid (fr t))
    (hRsum : ∀ t, R t 0 + R t 1 + R t 2 = 0) (hRne : ∀ t c, R t c ≠ 0)
    (hL : ∀ T, IsMinRel fr R T → 6 ≤ (lines fr T).card) (hPS : PointS1 fr R)
    {T₁ T₂ : Finset Ω} (h₁ : IsRel fr R T₁) (h₂ : IsRel fr R T₂) (hn₁ : T₁.Nonempty)
    (hn₂ : T₂.Nonempty) (hne : T₁ ≠ T₂) : False := by
  classical
  have big : ∀ T, IsRel fr R T → T.Nonempty →
      ∃ T0 ⊆ T, IsMinRel fr R T0 ∧ 9 ≤ T0.card := by
    intro T hT hTn
    obtain ⟨T0, hsub, hmin⟩ := exists_minRel hT hTn
    exact ⟨T0, hsub, hmin, nine_le_card_of_minRel hCore hv hRsum hRne hL hPS hmin⟩
  have hD : ((T₁ \ T₂) ∪ (T₂ \ T₁)).Nonempty := by
    rw [nonempty_iff_ne_empty]
    intro hD
    rw [union_eq_empty, sdiff_eq_empty_iff_subset, sdiff_eq_empty_iff_subset] at hD
    exact hne (Subset.antisymm hD.1 hD.2)
  obtain ⟨M1, hM1s, -, b1⟩ := big T₁ h₁ hn₁
  obtain ⟨M2, hM2s, -, b2⟩ := big T₂ h₂ hn₂
  obtain ⟨M3, hM3s, -, b3⟩ := big _ (isRel_symm h₁ h₂) hD
  have s1 := card_le_card hM1s
  have s2 := card_le_card hM2s
  have s3 := card_le_card hM3s
  rw [card_union_of_disjoint disjoint_sdiff_sdiff] at s3
  have c1 := card_sdiff_add_card_inter T₁ T₂
  have c2 := card_sdiff_add_card_inter T₂ T₁
  have c3 := card_union_add_card_inter T₁ T₂
  have c4 : (T₁ ∪ T₂).card ≤ 13 := (card_le_univ _).trans hΩ
  rw [inter_comm T₂ T₁] at c2
  omega

end Thirteen

/-! ## The arithmetic at `m = 12` -/

/-- **The defect arithmetic at `m = 12`**: no colour has a defect. -/
theorem defect_arith_twelve (r w e : Fin 3 → ℕ) (hA : ∀ c, 13 + r c ≤ 3 * w c)
    (hD : ∀ c, 3 * e c + 2 * w c ≤ 2 * r c) (hC : r 0 + r 1 + r 2 ≤ 23) : ∀ c, e c = 0 := by
  have := hA 0; have := hA 1; have := hA 2
  have := hD 0; have := hD 1; have := hD 2
  intro c
  fin_cases c <;> simp <;> omega

/-! ## The chain at `m = 12`, `r = 59`, `|Ω| = 13` -/

section Twelve

variable (alg : BilinearAlgorithm (ZMod 2) 3 2 12 59)

/-- **Folgerung S1 at `m = 12`** for the algorithms of length 59 with thirteen rank-two terms;
for `dim U′ = 1` it needs `55 ≤ R(⟨3,2,11⟩)`, for `dim U′ = 2` it needs `50 ≤ R(⟨3,2,10⟩)`. -/
theorem twelve_s1 (h50 : 50 ≤ tensorRank (ZMod 2) 3 2 10)
    (h55 : 55 ≤ tensorRank (ZMod 2) 3 2 11) (h13 : Fintype.card (OmegaT alg) = 13)
    (U : Submodule (ZMod 2) (Fin 12 → ZMod 2)) (hU : U ≠ ⊥) :
    ∑ c, finrank (ZMod 2) (Dsp alg c ⊓ Wrow U : Submodule _ _) + 1 ≤
      2 * finrank (ZMod 2) U := by
  have hI := indepProducts_of_le alg binary_twelve_rank_ge_59
  have hs := s1_of_tight' alg hI (by omega) U
  have hpos : finrank (ZMod 2) U ≠ 0 := fun h0 => hU (Submodule.finrank_eq_zero.mp h0)
  have hle : finrank (ZMod 2) U ≤ 12 := by
    have := Submodule.finrank_le U
    simpa [Module.finrank_fintype_fun_eq_card] using this
  by_cases h1 : finrank (ZMod 2) U = 1
  · rw [h1] at hs ⊢
    simp only [show 12 - 1 = 11 from rfl] at hs
    omega
  · by_cases h2 : finrank (ZMod 2) U = 2
    · rw [h2] at hs ⊢
      simp only [show 12 - 2 = 10 from rfl] at hs
      omega
    · have h5 := five_mul_le_rank (k := 12 - finrank (ZMod 2) U) (by omega)
      omega

/-- **S2 at `m = 12`** (thirteen rank-two terms). -/
theorem twelve_S2 (h50 : 50 ≤ tensorRank (ZMod 2) 3 2 10)
    (h55 : 55 ≤ tensorRank (ZMod 2) 3 2 11) (h13 : Fintype.card (OmegaT alg) = 13)
    (c : Fin 3) : S2 (Gc alg c) := by
  intro P Q hPQ hP hQ u hu hu'
  by_contra hu0
  have hU : ((ZMod 2) ∙ u) ≠ ⊥ := by
    rw [Ne, Submodule.span_singleton_eq_bot]; exact hu0
  have hs := twelve_s1 alg h50 h55 h13 _ hU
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

/-- S1 for a subspace `U′` containing all `W_c`: `Σ_c r_c + 1 ≤ 2 dim U′`. -/
theorem twelve_sum_S_le (h50 : 50 ≤ tensorRank (ZMod 2) 3 2 10)
    (h55 : 55 ≤ tensorRank (ZMod 2) 3 2 11) (h13 : Fintype.card (OmegaT alg) = 13)
    (U : Submodule (ZMod 2) (Fin 12 → ZMod 2)) (hU : U ≠ ⊥)
    (hW : ∀ c, Wof (Fall (Gc alg c)) ≤ U) :
    finrank (ZMod 2) (Sof (Fall (Gc alg 0))) + finrank (ZMod 2) (Sof (Fall (Gc alg 1))) +
      finrank (ZMod 2) (Sof (Fall (Gc alg 2))) + 1 ≤ 2 * finrank (ZMod 2) U := by
  have hs := twelve_s1 alg h50 h55 h13 U hU
  rw [Fin.sum_univ_three] at hs
  have hle : ∀ c, Sof (Fall (Gc alg c)) ≤ (Dsp alg c ⊓ Wrow U : Submodule _ _) := fun c =>
    le_inf (Sof_le_D alg c) ((Sof_le_Wrow alg c).trans (Wrow_mono (hW c)))
  have h0 := Submodule.finrank_mono (hle 0)
  have h1 := Submodule.finrank_mono (hle 1)
  have h2 := Submodule.finrank_mono (hle 2)
  omega

/-- `Σ_c r_c ≤ 2m − 1 = 23` (S1 for `U′ = X`). -/
theorem twelve_sum_S (h50 : 50 ≤ tensorRank (ZMod 2) 3 2 10)
    (h55 : 55 ≤ tensorRank (ZMod 2) 3 2 11) (h13 : Fintype.card (OmegaT alg) = 13) :
    finrank (ZMod 2) (Sof (Fall (Gc alg 0))) + finrank (ZMod 2) (Sof (Fall (Gc alg 1))) +
      finrank (ZMod 2) (Sof (Fall (Gc alg 2))) ≤ 23 := by
  have h := twelve_sum_S_le alg h50 h55 h13 ⊤ top_ne_bot fun _ => le_top
  rw [finrank_top, Module.finrank_fintype_fun_eq_card, Fintype.card_fin] at h
  omega

theorem twelve_Gloc_univ (P : Fin 8) (c : Fin 3) :
    Gloc (frameOf alg) (rval alg) univ (P, c) = Gc alg c P := by
  unfold Gloc Gc Gsp
  congr 1
  ext x
  simp

/-- `Σ_{P,c} dim G_{P,c} = Σ_c (r_c + e_c)`. -/
theorem twelve_sum_finrank_Gloc :
    ∑ g, finrank (ZMod 2) (Gloc (frameOf alg) (rval alg) univ g) =
      ∑ c, (finrank (ZMod 2) (Sof (Fall (Gc alg c))) +
        finrank (ZMod 2) (LinearMap.ker (sumT (Gc alg c)))) := by
  rw [Fintype.sum_prod_type, Finset.sum_comm]
  refine sum_congr rfl fun c _ => ?_
  rw [← finrank_Dsum_eq_S, finrank_Dsum]
  exact sum_congr rfl fun P _ => by rw [twelve_Gloc_univ]

theorem twelve_mem_Gloc_univ {c : Fin 3} {P : Fin 8} {g : Fin 12 → ZMod 2}
    (hg : g ∈ Gc alg c P) : g ∈ Gloc (frameOf alg) (rval alg) univ (P, c) := by
  rwa [twelve_Gloc_univ]

/-- `W_c ≤ X′`, `X′` the range of the summation `σ`. -/
theorem twelve_Wof_le_range_sigma (c : Fin 3) :
    Wof (Fall (Gc alg c)) ≤ LinearMap.range (sigma (frameOf alg) (rval alg) univ) := by
  classical
  rw [Wof, Submodule.span_le]
  -- destructure the pair: with `x.1`, `x.2` the elaboration unfolds `Fall` over `F₂¹²`
  rintro _ ⟨⟨P, v⟩, hx, rfl⟩
  have hx' : v ∈ Gc alg c P := mem_Fall.mp hx
  refine ⟨Pi.single (P, c) ⟨v, twelve_mem_Gloc_univ alg hx'⟩, ?_⟩
  rw [sigma_apply, sum_eq_single (P, c)]
  · simp
  · intro g _ hg
    simp [Pi.single_eq_of_ne hg]
  · simp

/-- **Lemma R1 with defects at `m = 12`**: `2 ≤ b + e_0 + e_1 + e_2`. -/
theorem twelve_b_bound (h50 : 50 ≤ tensorRank (ZMod 2) 3 2 10)
    (h55 : 55 ≤ tensorRank (ZMod 2) 3 2 11) (h13 : Fintype.card (OmegaT alg) = 13)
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
    have hmem := twelve_Wof_le_range_sigma alg 0 (rval_mem_W alg 0 t₀)
    rw [h, Submodule.mem_bot] at hmem
    exact hRne t₀ 0 hmem
  have hS := twelve_sum_S_le alg h50 h55 h13 _ hU (twelve_Wof_le_range_sigma alg)
  have hpsi : LinearMap.range (psi (frameOf alg) (rval alg) univ) ≤ LinearMap.ker σ := by
    rintro _ ⟨x, rfl⟩
    rw [LinearMap.mem_ker]
    simp only [σ, psi, LinearMap.sum_apply, LinearMap.smulRight_apply, map_sum, map_smul,
      sigma_phi (rightVal_sum alg), smul_zero, sum_const_zero]
  have h2 := Submodule.finrank_mono hpsi
  have h3 := LinearMap.finrank_range_add_finrank_ker σ
  have h4 := LinearMap.finrank_range_add_finrank_ker (psi (frameOf alg) (rval alg) univ)
  have h7 : finrank (ZMod 2) (↥(univ : Finset (OmegaT alg)) → ZMod 2) = 13 := by
    rw [Module.finrank_fintype_fun_eq_card, Fintype.card_coe, card_univ, h13]
  have hX := Submodule.finrank_le (LinearMap.range σ)
  rw [Module.finrank_fintype_fun_eq_card, Fintype.card_fin] at hX
  rw [finrank_Wsum, twelve_sum_finrank_Gloc, Fin.sum_univ_three] at h3
  omega

/-- **`PointS1` at `m = 12`** when every colour is point-direct. -/
theorem twelve_pointS1_of_direct (h50 : 50 ≤ tensorRank (ZMod 2) 3 2 10)
    (h55 : 55 ≤ tensorRank (ZMod 2) 3 2 11) (h13 : Fintype.card (OmegaT alg) = 13)
    (hdir : ∀ c, finrank (ZMod 2) (LinearMap.ker (sumT (Gc alg c))) = 0) :
    PointS1 (frameOf alg) (rval alg) := by
  intro U hU G' hG'
  have hs1 := twelve_s1 alg h50 h55 h13 U hU
  have key : ∀ c, ∑ P : Fin 8, finrank (ZMod 2) (G' (P, c)) ≤
      finrank (ZMod 2) (Dsp alg c ⊓ Wrow U : Submodule _ _) := by
    intro c
    let Ψ : (∀ P : Fin 8, ↥(G' (P, c))) →ₗ[ZMod 2] E 12 :=
      ∑ P, (outerL (decode P)).comp ((G' (P, c)).subtype.comp (LinearMap.proj P))
    have hΨ : ∀ v, Ψ v = ∑ P, outerL (decode P) (v P : Fin 12 → ZMod 2) := by
      intro v; simp [Ψ]
    have hmem : ∀ (v : ∀ P : Fin 8, ↥(G' (P, c))) P,
        (v P : Fin 12 → ZMod 2) ∈ U ∧ (v P : Fin 12 → ZMod 2) ∈ Gc alg c P := fun v P =>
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
      have h1 : ((z P : ↥(Gc alg c P)) : Fin 12 → ZMod 2) = 0 := by rw [hz]; rfl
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

/-- **(L) at `m = 12`** for the algorithms of length 59 with thirteen rank-two terms. -/
theorem twelve_lines (h13 : Fintype.card (OmegaT alg) = 13) :
    ∀ T, IsMinRel (frameOf alg) (rval alg) T → 6 ≤ (lines (frameOf alg) T).card := by
  intro T hT
  have hI := indepProducts_of_le alg binary_twelve_rank_ge_59
  exact six_le_lines_of_tight alg hI (by omega) hT.1 hT.2.1

/-- **`A₁₂` is impossible**: under `R(⟨3,2,10⟩) ≥ 50` and `R(⟨3,2,11⟩) ≥ 55`, no algorithm of
length 59 for `⟨3,2,12⟩` over `ZMod 2` has thirteen rank-two terms. -/
theorem twelve_not_A12 (h50 : 50 ≤ tensorRank (ZMod 2) 3 2 10)
    (h55 : 55 ≤ tensorRank (ZMod 2) 3 2 11) (alg : BilinearAlgorithm (ZMod 2) 3 2 12 59)
    (h13 : Fintype.card (OmegaT alg) = 13) : False := by
  have hI := indepProducts_of_le alg binary_twelve_rank_ge_59
  have ht : Fintype.card (OmegaT alg) + 59 ≤ 6 * 12 := by omega
  have hRne := rightVal_ne_zero_of_card_le alg hI ht
  have hA : ∀ c, 13 + finrank (ZMod 2) (Sof (Fall (Gc alg c))) ≤
      3 * finrank (ZMod 2) (Wof (Fall (Gc alg c))) := fun c => by
    have := card_add_finrank_S_le alg hI ht c
    rwa [h13] at this
  have hD := fun c => three_mul_add_le (twelve_S2 alg h50 h55 h13 c) (Gc_zero alg c)
  have hC := twelve_sum_S alg h50 h55 h13
  have hb := twelve_b_bound alg h50 h55 h13 hRne
  have hdir := defect_arith_twelve (fun c => finrank (ZMod 2) (Sof (Fall (Gc alg c))))
    (fun c => finrank (ZMod 2) (Wof (Fall (Gc alg c))))
    (fun c => finrank (ZMod 2) (LinearMap.ker (sumT (Gc alg c)))) hA hD hC
  have hPS := twelve_pointS1_of_direct alg h50 h55 h13 hdir
  have h0 := hdir 0
  have h1 := hdir 1
  have h2 := hdir 2
  have hb2 : 2 ≤ finrank (ZMod 2) (LinearMap.ker (psi (frameOf alg) (rval alg) univ)) := by
    omega
  obtain ⟨x, hx, y, hy, hx0, hy0, hxy⟩ := exists_two_ne _ hb2
  exact no_two_relations_twelve eightCore h13.le (frame_valid alg) (rightVal_sum alg) hRne
    (twelve_lines alg h13) hPS (isRel_relOf hx) (isRel_relOf hy) (relOf_nonempty hx0)
    (relOf_nonempty hy0) fun h => hxy (relOf_injective h)

end Twelve

/-! ## Connection with the profile -/

/-- **The case hypothesis and the profile.** Every algorithm of length 59 for `⟨3,2,12⟩` over
`ZMod 2` has exactly thirteen rank-two terms (the profile `A₁₂`, `g = d = 0`, of the moving
frame), or a binary frame whose moving frame has the profile `C₁₂`. -/
theorem twelve_A12_of_profile (alg : BilinearAlgorithm (ZMod 2) 3 2 12 59) :
    Fintype.card (OmegaT alg) = 13 ∨
      ∃ (alg' : BilinearAlgorithm (RatFunc (ZMod 2)) 3 2 12 59)
        (M : BilinearAlgorithm (RatFunc (RatFunc (ZMod 2))) 3 2 12 59),
        Slope.Binary.BinaryFrame alg' ∧ Slope.Moves alg' M ∧ K327.Scaled M ∧
          K327.FiberProp M ∧
          (Slope.v M, Slope.g M, Slope.d M, Slope.e M, Slope.hStar M, Slope.n M, Slope.s M) =
            profileC12 := by
  have hI := indepProducts_of_le alg binary_twelve_rank_ge_59
  obtain ⟨alg', M, hb, hm, hs, hf, hP, hc⟩ :=
    Slope.Binary.binary_rest_profile_omega (by norm_num) (by norm_num) (by norm_num) alg hI
  simp only [Slope.Binary.restProfiles, List.mem_cons, List.not_mem_nil, or_false] at hP
  rcases hP with hP | hP
  · left
    simp only [Prod.mk.injEq] at hP
    obtain ⟨-, hg, hd, -⟩ := hP
    have hlow := six_mul_le alg hI
    rw [hg, hd] at hc
    omega
  · right
    exact ⟨alg', M, hb, hm, hs, hf, hP⟩

/-- **Reduction of `60 ≤ R_{F₂}(⟨3,2,12⟩)` to `C₁₂`**: with `A₁₂` excluded (`twelve_not_A12`),
only the profile `C₁₂` remains. The ranks at `m = 10, 11` enter as hypotheses. -/
theorem twelve_rank_of_noC12 (h50 : 50 ≤ tensorRank (ZMod 2) 3 2 10)
    (h55 : 55 ≤ tensorRank (ZMod 2) 3 2 11) (hC : NoProfile12 (ZMod 2) profileC12) :
    60 ≤ tensorRank (ZMod 2) 3 2 12 := by
  have h59 := binary_twelve_rank_ge_59
  by_contra h
  have heq : tensorRank (ZMod 2) 3 2 12 = 59 := by omega
  obtain ⟨alg⟩ := tensorRank_attained (K := ZMod 2) (n := 3) (l := 2) (m := 12)
  rw [heq] at alg
  rcases twelve_A12_of_profile alg with h13 | ⟨alg', M, hb, hm, hs, hf, hP⟩
  · exact twelve_not_A12 h50 h55 alg h13
  · exact hC alg' M hb hm hs hf hP

end YangBounds.A12
