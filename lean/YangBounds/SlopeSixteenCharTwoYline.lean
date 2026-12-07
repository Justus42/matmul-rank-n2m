module

public import YangBounds.SlopeSixteenCharTwoClose

@[expose] public section

/-! # `C16` in characteristic 2: the `Y`-line branch closed

Prose sources: `erkundung/char2-allgemein/chatgpt-c16-char2-abschluss.md`, §2.3–§2.4
((A22)–(A30)), and the cross reading `erkundung/char2-allgemein/gegenlesung-c16-char2-claude.md`,
§6 and §7, item 6.

* `pair_rel`: `b₀u_λ − w_λ = c_λψ` on `H`, globally, for every direction.
* `Lsp` (`𝓛 = {f ∈ K′ : f|_Y ∈ M_Y}`), `finrank_Lsp_le` (`dim 𝓛 ≤ u + ℓ`), `uOnH_mem_Lsp`
  (all first errors lie in `𝓛`), `Lsp_split` ((A23), second half: `𝓛 = U ⊕ Fy₀`).
* `f_zero_of_sq_mem`: `f_zero_of_sq_span` with `f ∈ span(c₁²h, c₂²h)` and `u ≤ 2` in place of
  `U = span(c₁²h, c₂²h)` ((A27)).
* `rank_contra_of_Om_zero`: the rank contradiction (A28)–(A30); only the `Ω`-parts of the
  first errors vanish on `h₀P₂`, the `Y`-parts lie in `M_Y` (`ℓ = 1`).
* `c16_Yline_false`: the `Y`-line branch (`w = 1`, `B = 3`, `R = 0`, `u = q = 1`) is
  impossible in characteristic 2. -/

noncomputable section

namespace YangBounds.Slope.Brent

open S4BedingterAusschluss K327 Fam Fam3 Module
open R328 (cLam lVec)

universe v

section YLineClose

variable {k : Type v} [Field k] {m r : ℕ}
variable {alg : BilinearAlgorithm k 3 2 m r}
variable {M : BilinearAlgorithm (RatFunc k) 3 2 m r}

local notation "F" => RatFunc k
local notation "V" => (Fin r → F)
local notation "H" => S8.f0N

theorem cLam_zero_off_Om (hs : Scaled M) (l : Fin 2 → F) {t : Fin r} (ht : t ∉ Om M) :
    cLam M l t = 0 := by
  simp only [R328.cLam, Pi.add_apply, Pi.smul_apply, smul_eq_mul, cVec_zero_off_Om M hs ht,
    mul_zero, add_zero]

theorem psi_zero_off_Om (x : H M) {t : Fin r} (ht : t ∉ Om M) : psi M x t = 0 := by
  change onSet (Om M) _ t = 0
  simp [onSet_apply, ht]

/-- (A2), third line, globally and for every direction: `b₀u_λ − w_λ = c_λψ` on `H`. -/
theorem pair_rel (hs : Scaled M) (l : Fin 2 → F) (h : H M) :
    bVec M 0 * uOnH M l h - directionalW M l (Submodule.inclusion (f0N_le_HLambda M l) h) =
      cLam M l * psi M h := by
  have hG := (directional_d2 M hs l (Submodule.inclusion (f0N_le_HLambda M l) h)).2
  rw [R328.Gmap_apply] at hG
  change bVec M 0 * uOnH M l h - directionalW M l _ =
    cLam M l * (R328.piN M h + bVec M 0 * (h : V)) at hG
  rw [hG]
  funext t
  simp only [Pi.mul_apply]
  by_cases ht : t ∈ Om M
  · congr 1
    change _ = onSet (Om M) (R328.piN M h + bVec M 0 * (h : V)) t
    simp only [onSet_apply, ht, ite_true]
  · rw [cLam_zero_off_Om hs l ht, zero_mul, zero_mul]

theorem dirW_mem_Kprime (hs : Scaled M) (l : Fin 2 → F) (h : H M) :
    directionalW M l (Submodule.inclusion (f0N_le_HLambda M l) h) ∈ Kprime M :=
  (Submodule.mem_inf.mp (directional_d2 M hs l (Submodule.inclusion (f0N_le_HLambda M l) h)).1).1.2

variable (M) in
/-- `𝓛 = {f ∈ K′ : f|_Y ∈ M_Y}` of §2.3. -/
def Lsp : Submodule F V := Kprime M ⊓ (MY M).comap (onSet (Yset M))

/-- §2.3: `dim 𝓛 ≤ u + ℓ` (restriction to `Y`, kernel inside `U`). -/
theorem finrank_Lsp_le (hs : Scaled M) : finrank F (Lsp M) ≤ uDim M + ell M := by
  have hr := YangN3Teil3.finrank_map_add_finrank_inf_ker (onSet (K := F) (Yset M)) (Lsp M)
  have hmap : (Lsp M).map (onSet (Yset M)) ≤ MY M := by
    rintro _ ⟨f, hf, rfl⟩
    exact (Submodule.mem_inf.mp hf).2
  have hker : Lsp M ⊓ LinearMap.ker (onSet (Yset M)) ≤ R328.Usp M := by
    intro f hf
    obtain ⟨hfL, hfk⟩ := Submodule.mem_inf.mp hf
    have : f ∈ Kprime M ⊓ LinearMap.ker (onSet (Yset M)) :=
      Submodule.mem_inf.mpr ⟨(Submodule.mem_inf.mp hfL).1, hfk⟩
    rw [inf_ker_onSet_Y M hs] at this
    exact this
  have h1 := Submodule.finrank_mono hmap
  have h2 := Submodule.finrank_mono hker
  have e1 : uDim M = finrank F (R328.Usp M) := rfl
  have e2 : ell M = finrank F (MY M) := rfl
  omega

theorem Usp_le_Lsp (hs : Scaled M) : R328.Usp M ≤ Lsp M := by
  intro f hf
  have hf' : f ∈ Kprime M ⊓ LinearMap.ker (onSet (Yset M)) := by
    rw [inf_ker_onSet_Y M hs]; exact hf
  refine Submodule.mem_inf.mpr ⟨(Submodule.mem_inf.mp hf').1, ?_⟩
  rw [Submodule.mem_comap, LinearMap.mem_ker.mp (Submodule.mem_inf.mp hf').2]
  exact (MY M).zero_mem

/-- All first directional errors on `H` lie in `𝓛`. -/
theorem uOnH_mem_Lsp (hs : Scaled M) (l : Fin 2 → F) (h : H M) : uOnH M l h ∈ Lsp M := by
  set h' := Submodule.inclusion (f0N_le_HLambda M l) h
  have hu' : uOnH M l h = directionalU M l h' := rfl
  obtain ⟨eu, -⟩ := dirU_eq M hs l h'
  obtain ⟨h1, -, -⟩ := brent_pair_facts M hs (directionSyzygy M l h')
  rw [hu', eu]
  refine Submodule.mem_inf.mpr ⟨(Kprime M).neg_mem h1, ?_⟩
  rw [Submodule.mem_comap, map_neg]
  exact (MY M).neg_mem (brentU_Y_mem M hs _)

/-- (A23), second half: if `dim 𝓛 ≤ u + 1` and `0 ≠ y₀ ∈ 𝓛` vanishes on `Ω`, then
`𝓛 = U ⊕ Fy₀`. -/
theorem Lsp_split (hs : Scaled M) (hL : finrank F (Lsp M) ≤ uDim M + 1) {y₀ : V}
    (hy : y₀ ∈ Lsp M) (hyO : onSet (Om M) y₀ = 0) (hy0 : y₀ ≠ 0) :
    Lsp M = R328.Usp M ⊔ F ∙ y₀ := by
  have hle : R328.Usp M ⊔ F ∙ y₀ ≤ Lsp M :=
    sup_le (Usp_le_Lsp hs) ((Submodule.span_singleton_le_iff_mem _ _).mpr hy)
  have hdisj : R328.Usp M ⊓ F ∙ y₀ = ⊥ := by
    rw [eq_bot_iff]
    intro x hx
    obtain ⟨hxU, hxy⟩ := Submodule.mem_inf.mp hx
    obtain ⟨c, rfl⟩ := Submodule.mem_span_singleton.mp hxy
    have hK := (Submodule.mem_inf.mp hxU).2
    rw [Submodule.mem_bot]
    funext t
    by_cases ht : t ∈ Om M
    · have := congrFun hyO t
      simp only [onSet_apply, ht, ite_true, Pi.zero_apply] at this
      simp [this]
    · exact mem_KOn.mp hK t ht
  have hfr := Submodule.finrank_sup_add_finrank_inf_eq (R328.Usp M) (F ∙ y₀)
  rw [hdisj, finrank_bot, finrank_span_singleton hy0] at hfr
  have : uDim M = finrank F (R328.Usp M) := rfl
  exact (Submodule.eq_of_le_of_finrank_le hle (by omega)).symm

/-- Consequence of the splitting: the `Ω`-part of every element of `𝓛` lies in `U`, and an
element of `𝓛` vanishing on `Ω` is a multiple of `y₀`. -/
theorem Lsp_split_parts (hsplit : Lsp M = R328.Usp M ⊔ F ∙ y₀) (hyO : onSet (Om M) y₀ = 0)
    {e : V} (he : e ∈ Lsp M) :
    onSet (Om M) e ∈ R328.Usp M ∧ (onSet (Om M) e = 0 → ∃ c : F, e = c • y₀) := by
  rw [hsplit] at he
  obtain ⟨u, hu, z, hz, rfl⟩ := Submodule.mem_sup.mp he
  obtain ⟨c, rfl⟩ := Submodule.mem_span_singleton.mp hz
  have hu' : onSet (Om M) u = u := onSet_of_mem_KOn (Submodule.mem_inf.mp hu).2
  rw [map_add, map_smul, hyO, smul_zero, add_zero, hu']
  refine ⟨hu, fun h0 => ⟨c, by rw [h0, zero_add]⟩⟩
/-- (A27), the one-dimensional form of `f_zero_of_sq_span`: for `0 ≠ h ∈ V₀`, `u ≤ 2` and
`f ∈ span(c₁²h, c₂²h)` with `f, a₁f, a₂f ∈ U`, `f = 0`. Same proof; only the dependence of
`f, a₁f, a₂f` in `U` and the form (9) of `f` are used. -/
theorem f_zero_of_sq_mem (hm : Moves alg M) (hs : Scaled M) [CharP F 2] {h : V}
    (hW : h ∈ V0 M) (h0 : h ≠ 0) (hu : uDim M ≤ 2)
    {f : V} (hfm : f ∈ Submodule.span F
      (Set.range ![cVec M 1 * cVec M 1 * h, cVec M 2 * cVec M 2 * h]))
    (hf : f ∈ R328.Usp M) (hf1 : aVec M 1 * f ∈ R328.Usp M)
    (hf2 : aVec M 2 * f ∈ R328.Usp M) : f = 0 := by
  classical
  by_contra hne
  -- three vectors in the plane `U` are dependent
  obtain ⟨L, hL, hL0⟩ : ∃ L : Fin 3 → F, (∀ t, affEval M L t * f t = 0) ∧ L ≠ 0 := by
    let v : Fin 3 → R328.Usp M := ![⟨f, hf⟩, ⟨aVec M 1 * f, hf1⟩, ⟨aVec M 2 * f, hf2⟩]
    have hdep : ¬ LinearIndependent F v := by
      intro hli
      have := hli.fintype_card_le_finrank
      simp only [Fintype.card_fin] at this
      have hu' : finrank F (R328.Usp M) ≤ 2 := hu
      omega
    obtain ⟨g, hg, i, hi⟩ := Fintype.not_linearIndependent_iff.mp hdep
    refine ⟨g, fun t => ?_, fun e => hi (by rw [e]; rfl)⟩
    have := congrArg (fun x : R328.Usp M => (x : V) t) hg
    simp only [Fin.sum_univ_three, v, Submodule.coe_add, Submodule.coe_smul, Pi.add_apply,
      Pi.smul_apply, smul_eq_mul, Matrix.cons_val_zero, Matrix.cons_val_one,
      Matrix.cons_val_two, Matrix.head_cons, Matrix.tail_cons, Pi.mul_apply,
      Submodule.coe_zero, Pi.zero_apply] at this
    simp only [affEval]
    linear_combination this
  -- the form (9)
  obtain ⟨cf, hcf⟩ := Submodule.mem_span_range_iff_exists_fun F |>.mp hfm
  set α := cf 0
  set β := cf 1
  have hft : ∀ t, f t = (α * (cVec M 1 t * cVec M 1 t) + β * (cVec M 2 t * cVec M 2 t)) * h t := by
    intro t
    rw [← hcf]
    simp [Fin.sum_univ_two, α, β]
    ring
  have hf9 : f = (α • (cVec M 1 * cVec M 1) + β • (cVec M 2 * cVec M 2)) * h := by
    funext t; rw [hft]; simp
  have hpair : ∀ (a b : Fin 2 → F), a = direction 0 → b = direction 1 →
      LinearIndependent F ![a, b] ∧ LinearIndependent F ![b, a] := by
    rintro _ _ rfl rfl
    constructor <;> refine LinearIndependent.pair_iff.mpr fun s u hsu => ?_ <;>
      have e0 := congrFun hsu 0 <;> have e1 := congrFun hsu 1 <;>
      simp [direction] at e0 e1 <;> exact ⟨by assumption, by assumption⟩
  obtain ⟨hind01, hind10⟩ := hpair _ _ rfl rfl
  have hc1 : ∀ t, cLam M (direction 0) t = cVec M 1 t := fun t => by
    rw [cLam_direction]; rfl
  have hc2 : ∀ t, cLam M (direction 1) t = cVec M 2 t := fun t => by
    rw [cLam_direction]; rfl
  have hAff : ∀ t, f t ≠ 0 → affEval M L t = 0 := fun t ht =>
    (mul_eq_zero.mp (hL t)).resolve_right ht
  have hc2z : ∀ t, h t ≠ 0 → f t = 0 → cVec M 1 t = 0 → β ≠ 0 → cVec M 2 t = 0 := by
    intro t hh hf0 hc hβ
    rw [hft, hc] at hf0
    have : β * (cVec M 2 t * cVec M 2 t) = 0 := by
      have := (mul_eq_zero.mp hf0).resolve_right hh
      linear_combination this
    have := (mul_eq_zero.mp this).resolve_left hβ
    exact mul_self_eq_zero.mp this
  by_cases hβ : β = 0
  · have hα : α ≠ 0 := by
      intro hα
      apply hne
      rw [hf9, hα, hβ]
      simp
    have := support_line_ratio hm hs hW h0 L hind10 0 (fun t ht => by
      by_cases hh : h t = 0
      · left; simp [hh]
      · by_cases hc : cVec M 1 t = 0
        · right; rw [hc1, hc]; simp
        · left
          have hft0 : f t ≠ 0 := by rw [hft, hβ]; simp [hα, hc, hh]
          rw [hAff t hft0, zero_mul])
    exact hL0 this
  · obtain ⟨r₀, hr₀⟩ : ∃ r₀ : F, ∀ t, cVec M 1 t ≠ 0 → h t ≠ 0 → f t = 0 →
        cVec M 2 t = r₀ * cVec M 1 t := by
      by_cases hex : ∃ t₀, cVec M 1 t₀ ≠ 0 ∧ h t₀ ≠ 0 ∧ f t₀ = 0
      · obtain ⟨t₀, hc₀, hh₀, hf₀⟩ := hex
        refine ⟨cVec M 2 t₀ / cVec M 1 t₀, fun t hc hh hf0 => ?_⟩
        have hf0' : (α • (cVec M 1 * cVec M 1) + β • (cVec M 2 * cVec M 2)) * h ≠ 0 :=
          hf9 ▸ hne
        have e := L2_ratio_const hf0' hc hc₀ hh hh₀ (by rw [← hf9]; exact hf0)
          (by rw [← hf9]; exact hf₀)
        rw [← e]
        field_simp
      · push Not at hex
        exact ⟨0, fun t hc hh hf0 => absurd hf0 (hex t hc hh)⟩
    have := support_line_ratio hm hs hW h0 L hind01 r₀ (fun t ht => by
      by_cases hh : h t = 0
      · left; simp [hh]
      · by_cases hf0 : f t = 0
        · right
          rw [hc1, hc2]
          by_cases hc : cVec M 1 t = 0
          · rw [hc2z t hh hf0 hc hβ, hc, mul_zero]
          · exact hr₀ t hc hh hf0
        · left; rw [hAff t hf0, zero_mul])
    exact hL0 this

/-- (A28)–(A30): the rank contradiction when only the `Ω`-parts of the first errors vanish on
`h₀P₂`. For a direction `λ` with `c_λ ≠ 0` on `Ω`, the map `q ↦ w_λ(q·h₀)` has kernel inside the
kernel of `q ↦ ψ(q·h₀)` (rank `≥ 3`), but its image lies in `K′`: the part vanishing on `Y` lies
in `U` (`dim ≤ 1`), and the `Y`-part is `b₀` times the `Y`-part of a first error, inside
`b₀M_Y` (`ℓ ≤ 1`). -/
theorem rank_contra_of_Om_zero (hs : Scaled M) {l : Fin 2 → F}
    (hnz : ∀ p ∈ Om M, cLam M l p ≠ 0) (hu : uDim M ≤ 1) (hell : ell M ≤ 1)
    {h₀ : V} (hI : h₀ ∈ Isp M)
    (hrk : 3 ≤ finrank F (LinearMap.range ((psi M).comp (quadP hI))))
    (hUl : ∀ q : Fin 6 → F, onSet (Om M) (uOnH M l (quadP hI q)) = 0) : False := by
  set φ : (Fin 6 → F) →ₗ[F] V := (directionalW M l).comp
    ((Submodule.inclusion (f0N_le_HLambda M l)).comp (quadP hI)) with hφdef
  have hφ (q : Fin 6 → F) : φ q =
      directionalW M l (Submodule.inclusion (f0N_le_HLambda M l) (quadP hI q)) := rfl
  have hkerle : LinearMap.ker φ ≤ LinearMap.ker ((psi M).comp (quadP hI)) := by
    intro q hq
    rw [LinearMap.mem_ker] at hq ⊢
    funext t
    by_cases ht : t ∈ Om M
    · have hrel := congrFun (pair_rel hs l (quadP hI q)) t
      have hu0 := congrFun (hUl q) t
      simp only [onSet_apply, ht, ite_true, Pi.zero_apply] at hu0
      rw [← hφ, hq] at hrel
      simp only [Pi.sub_apply, Pi.mul_apply, hu0, mul_zero, Pi.zero_apply, sub_zero] at hrel
      exact (mul_eq_zero.mp hrel.symm).resolve_left (hnz t ht)
    · exact psi_zero_off_Om _ ht
  have hY : (LinearMap.range φ).map (onSet (Yset M)) ≤
      (MY M).map (LinearMap.mulLeft F (bVec M 0)) := by
    rintro _ ⟨_, ⟨q, rfl⟩, rfl⟩
    refine ⟨onSet (Yset M) (uOnH M l (quadP hI q)),
      (Submodule.mem_inf.mp (uOnH_mem_Lsp hs l (quadP hI q))).2, ?_⟩
    have hrel := pair_rel hs l (quadP hI q)
    funext t
    simp only [LinearMap.mulLeft_apply, Pi.mul_apply, onSet_apply]
    split_ifs with htY
    · have := congrFun hrel t
      have hnO : t ∉ Om M := fun hO => R328.fas_not_mem_Y_of_Om M hO htY
      simp only [Pi.sub_apply, Pi.mul_apply, psi_zero_off_Om _ hnO, mul_zero] at this
      rw [hφ]
      linear_combination this
    · simp
  have hker2 : LinearMap.range φ ⊓ LinearMap.ker (onSet (Yset M)) ≤ R328.Usp M := by
    have hK : LinearMap.range φ ≤ Kprime M := by
      rintro _ ⟨q, rfl⟩
      exact dirW_mem_Kprime hs l _
    intro x hx
    have hx' : x ∈ Kprime M ⊓ LinearMap.ker (onSet (Yset M)) :=
      Submodule.mem_inf.mpr ⟨hK (Submodule.mem_inf.mp hx).1, (Submodule.mem_inf.mp hx).2⟩
    rw [inf_ker_onSet_Y M hs] at hx'
    exact hx'
  have hrn := LinearMap.finrank_range_add_finrank_ker φ
  have hrn2 := LinearMap.finrank_range_add_finrank_ker ((psi M).comp (quadP hI))
  have hk := Submodule.finrank_mono hkerle
  have hsp := YangN3Teil3.finrank_map_add_finrank_inf_ker (onSet (K := F) (Yset M))
    (LinearMap.range φ)
  have h1 := Submodule.finrank_mono hker2
  have h2 := (Submodule.finrank_mono hY).trans (Submodule.finrank_map_le _ _)
  have e1 : uDim M = finrank F (R328.Usp M) := rfl
  have e2 : ell M = finrank F (MY M) := rfl
  omega

/-- (A28): if `ψ(aᵢh₀) = −cᵢh₀` and `ψ(a₁a₂h₀) = −(a₁c₂ + a₂c₁)h₀`, then `q ↦ ψ(q·h₀)` has
rank at least three ((A3) `c_comb_Kprime` and K35a). -/
theorem psi_quad_rank (hm : Moves alg M) (hs : Scaled M) {h₀ : V} (hI : h₀ ∈ Isp M)
    (h0 : h₀ ≠ 0)
    (p1 : psi M (quadP hI (Pi.single 1 1)) = -(cVec M 1 * h₀))
    (p2 : psi M (quadP hI (Pi.single 2 1)) = -(cVec M 2 * h₀))
    (p4 : psi M (quadP hI (Pi.single 4 1)) =
      -((aVec M 1 * cVec M 2 + aVec M 2 * cVec M 1) * h₀)) :
    3 ≤ finrank F (LinearMap.range ((psi M).comp (quadP hI))) := by
  set φ := (psi M).comp (quadP hI)
  let v : Fin 3 → V := ![φ (Pi.single 1 1), φ (Pi.single 2 1), φ (Pi.single 4 1)]
  obtain ⟨q0, q1, q2, -, -, -⟩ := inner_mul_mem_H hI
  have hli : LinearIndependent F v := by
    rw [Fintype.linearIndependent_iff]
    intro g hg
    simp only [Fin.sum_univ_three, v, Matrix.cons_val_zero, Matrix.cons_val_one,
      Matrix.cons_val_two, Matrix.tail_cons, Matrix.head_cons] at hg
    change g 0 • psi M (quadP hI (Pi.single 1 1)) + g 1 • psi M (quadP hI (Pi.single 2 1)) +
      g 2 • psi M (quadP hI (Pi.single 4 1)) = 0 at hg
    rw [p1, p2, p4] at hg
    have hA : g 0 • h₀ + g 2 • (aVec M 2 * h₀) ∈ H M :=
      add_mem ((H M).smul_mem _ q0) ((H M).smul_mem _ q2)
    have hB : g 1 • h₀ + g 2 • (aVec M 1 * h₀) ∈ H M :=
      add_mem ((H M).smul_mem _ q0) ((H M).smul_mem _ q1)
    have hc := c_comb_Kprime M hs hA hB (by
      have e : cVec M 1 * (g 0 • h₀ + g 2 • (aVec M 2 * h₀)) +
          cVec M 2 * (g 1 • h₀ + g 2 • (aVec M 1 * h₀)) = 0 := by
        funext t
        have := congrFun hg t
        simp only [Pi.add_apply, Pi.smul_apply, Pi.mul_apply, Pi.neg_apply, smul_eq_mul,
          Pi.zero_apply] at this ⊢
        linear_combination -this
      rw [e]
      exact (Kprime M).zero_mem)
    have hl := Fintype.linearIndependent_iff.mp
      (degree_one_independent hm (H_mem_J q0) h0)
    have r1 := hl ![g 0, 0, g 2] (by
      rw [Fin.sum_univ_three]
      simp only [Matrix.cons_val_zero, Matrix.cons_val_one, Matrix.cons_val_two,
        Matrix.tail_cons, Matrix.head_cons, zero_smul, add_zero]
      exact hc.1)
    have r2 := hl ![g 1, g 2, 0] (by
      rw [Fin.sum_univ_three]
      simp only [Matrix.cons_val_zero, Matrix.cons_val_one, Matrix.cons_val_two,
        Matrix.tail_cons, Matrix.head_cons, zero_smul, add_zero]
      exact hc.2)
    intro i
    fin_cases i
    · simpa using r1 0
    · simpa using r2 0
    · simpa using r1 2
  have hle : Submodule.span F (Set.range v) ≤ LinearMap.range φ := by
    rw [Submodule.span_le]
    rintro _ ⟨j, rfl⟩
    fin_cases j <;> exact ⟨_, rfl⟩
  have := Submodule.finrank_mono hle
  rw [finrank_span_eq_card hli, Fintype.card_fin] at this
  exact this

/-- §2.3–§2.4, the `Y`-line branch (`w = 1`, `B = 3`, `R = 0`, `u = q = 1`), characteristic 2:
impossible. (A21)/(A22) from `c16_Yline_square_plane`, `c16_Yline_lift`; (A23) with
`Lsp_split`; (A24) puts a nonzero combination of the squares into `U`; (A25)/(A26) with
`uOnH_liftH_comm`; (A27) `f = 0` with `f_zero_of_sq_mem`; (A28)–(A30) with `psi_quad_rank` and
`rank_contra_of_Om_zero` for the good direction. -/
theorem c16_Yline_false (hm : Moves alg M) (hs : Scaled M) (hTwo : (2 : F) = 0)
    (hg : g M = 0) (hd : d M = 1) (hn : n M = 7) (hsv : s M = 3) (hB : bE M = 3)
    {l : Fin 2 → F} (hgood : GoodDirection M l) (hR : rE M l = 0) (hu1 : uDim M = 1)
    (hq1 : qDim M = 1) {h₀ : V} (hI : h₀ ∈ Isp M) (h0 : h₀ ≠ 0) : False := by
  classical
  have : CharP F 2 := CharTwo.of_one_ne_zero_of_two_eq_zero one_ne_zero hTwo
  obtain ⟨q0, q1, q2, q3, q4, q5⟩ := inner_mul_mem_H hI
  obtain ⟨hV, hV1, hV2⟩ := mem_Isp_iff.mp hI
  have hell : ell M = 1 := by have := ell_eq M hs; omega
  -- `EE = 0`: the first errors vanish on `E`
  have hEE : EE M = ⊥ := by
    have := rank_EE_le M l hgood
    rw [hR] at this
    exact Submodule.finrank_eq_zero.mp (by omega)
  have huE : ∀ (i : Fin 2) (x : H M), psi M x = 0 → uOnH M (direction i) x = 0 := by
    intro i x hx
    have hmem : uOnH M (direction i) x ∈ EE M := by
      fin_cases i
      · exact Submodule.mem_sup_left ⟨⟨x, hx⟩, rfl⟩
      · exact Submodule.mem_sup_right ⟨⟨x, hx⟩, rfl⟩
    rw [hEE] at hmem
    exact (Submodule.mem_bot F).mp hmem
  obtain ⟨p0, p11, p22⟩ := c16_Yline_square_plane hm hs hTwo hg hd hn hsv hB hgood hR hI h0
  have hx : ∀ i : Fin 2, aVec M i.succ * h₀ ∈ H M := fun i => by
    fin_cases i
    · exact q1
    · exact q2
  let x0 : H M := ⟨h₀, q0⟩
  let x1 : H M := ⟨aVec M 1 * h₀, q1⟩
  let x2 : H M := ⟨aVec M 2 * h₀, q2⟩
  let x11 : H M := ⟨aVec M 1 * aVec M 1 * h₀, q3⟩
  let x12 : H M := ⟨aVec M 1 * aVec M 2 * h₀, q4⟩
  let x22 : H M := ⟨aVec M 2 * aVec M 2 * h₀, q5⟩
  have ex1 : (⟨_, hx 0⟩ : H M) = x1 := rfl
  have ex2 : (⟨_, hx 1⟩ : H M) = x2 := rfl
  have u0 (i : Fin 2) : uOnH M (direction i) x0 = 0 := huE i x0 p0
  have u11 (i : Fin 2) : uOnH M (direction i) x11 = 0 := huE i x11 p11
  have u22 (i : Fin 2) : uOnH M (direction i) x22 = 0 := huE i x22 p22
  -- (A22)
  have lift (i : Fin 2) {t : Fin r} (ht : t ∈ Om M) :=
    c16_Yline_lift hm hs hTwo hg hd hn hsv hB hgood hR hI h0 i (hx i) ht
  have psiA (i : Fin 2) : psi M ⟨_, hx i⟩ = -(cVec M i.succ * h₀) := by
    funext t
    by_cases ht : t ∈ Om M
    · exact (lift i ht).1
    · rw [psi_zero_off_Om _ ht]
      simp [cVec_zero_off_Om M hs ht]
  set e : Fin 2 → V := fun i => uOnH M (direction i) ⟨_, hx i⟩ with he_def
  have eO (i : Fin 2) : onSet (Om M) (e i) = 0 := by
    funext t
    simp only [onSet_apply, Pi.zero_apply]
    split_ifs with ht
    · exact (lift i ht).2
    · rfl
  have eL (i : Fin 2) : e i ∈ Lsp M := uOnH_mem_Lsp hs _ _
  have hne : ¬ (e 0 = 0 ∧ e 1 = 0) :=
    c16_Yline_errors_not_both_zero hm hs hTwo hg hd hn hsv hB hgood hR hu1 hI h0 hx
  -- (A23)
  obtain ⟨j, hj⟩ : ∃ j, e j ≠ 0 := by
    by_contra hc
    push Not at hc
    exact hne ⟨hc 0, hc 1⟩
  have hL : finrank F (Lsp M) ≤ uDim M + 1 := (finrank_Lsp_le hs).trans (by omega)
  have hsplit := Lsp_split hs hL (eL j) (eO j) hj
  have parts {x : V} (hxL : x ∈ Lsp M) := Lsp_split_parts hsplit (eO j) hxL
  obtain ⟨α, hα⟩ := (parts (eL 0)).2 (eO 0)
  obtain ⟨β, hβ⟩ := (parts (eL 1)).2 (eO 1)
  have hαβ : ¬ (α = 0 ∧ β = 0) := by
    rintro ⟨rfl, rfl⟩
    exact hne ⟨by rw [hα, zero_smul], by rw [hβ, zero_smul]⟩
  -- (A24)
  have wA (i : Fin 2) : directionalW M (direction i)
      (Submodule.inclusion (f0N_le_HLambda M (direction i)) ⟨_, hx i⟩) =
      bVec M 0 * e i + cVec M i.succ * cVec M i.succ * h₀ := by
    have := pair_rel hs (direction i) ⟨_, hx i⟩
    rw [psiA, cLam_direction'] at this
    rw [he_def]
    linear_combination -this
  set v : V := β • (cVec M 1 * cVec M 1 * h₀) - α • (cVec M 2 * cVec M 2 * h₀) with hv_def
  have hvU : v ∈ R328.Usp M := by
    refine Submodule.mem_inf.mpr ⟨?_, mem_KOn.mpr fun t ht => ?_⟩
    · have hw := (Kprime M).sub_mem
        ((Kprime M).smul_mem β (dirW_mem_Kprime hs (direction 0) ⟨_, hx 0⟩))
        ((Kprime M).smul_mem α (dirW_mem_Kprime hs (direction 1) ⟨_, hx 1⟩))
      rw [wA 0, wA 1] at hw
      convert hw using 1
      rw [hv_def, hα, hβ]
      funext t
      simp only [Pi.sub_apply, Pi.smul_apply, Pi.add_apply, Pi.mul_apply, smul_eq_mul]
      simp only [Fin.succ_zero_eq_one, Fin.succ_one_eq_two]
      ring
    · simp [hv_def, cVec_zero_off_Om M hs ht]
  have hv0 : v ≠ 0 := by
    intro hv
    have hli := sq_minors_independent M hs q0 h0
    have := (LinearIndependent.pair_iff.mp hli) β (-α) (by
      rw [← hv, hv_def, neg_smul, sub_eq_add_neg])
    exact hαβ ⟨neg_eq_zero.mp this.2, this.1⟩
  have hUv : R328.Usp M = F ∙ v := by
    refine (Submodule.eq_of_le_of_finrank_le
      ((Submodule.span_singleton_le_iff_mem _ _).mpr hvU) ?_).symm
    rw [finrank_span_singleton hv0]
    have : uDim M = finrank F (R328.Usp M) := rfl
    omega
  have hUsq : R328.Usp M ≤ Submodule.span F
      (Set.range ![cVec M 1 * cVec M 1 * h₀, cVec M 2 * cVec M 2 * h₀]) := by
    rw [hUv, Submodule.span_singleton_le_iff_mem, hv_def]
    refine Submodule.sub_mem _ (Submodule.smul_mem _ _ (Submodule.subset_span ⟨0, rfl⟩))
      (Submodule.smul_mem _ _ (Submodule.subset_span ⟨1, rfl⟩))
  -- (A25), (A26)
  have liftEq (l' : Fin 2 → F) (y : H M) (hy : (y : V) ∈ V0 M) (z : H M)
      (hz : lVec M l' * (y : V) = (z : V)) : liftH M l' y hy = z := Subtype.ext hz
  have c0 := uOnH_liftH_comm (direction 0) (direction 1) x0 hV
  have c1 := uOnH_liftH_comm (direction 0) (direction 1) x1 hV1
  have c2 := uOnH_liftH_comm (direction 0) (direction 1) x2 hV2
  rw [liftEq _ x0 hV x2 (by rw [lVec_direction']; rfl),
    liftEq _ x0 hV x1 (by rw [lVec_direction']; rfl)] at c0
  simp only [u0, mul_zero, add_zero] at c0
  rw [liftEq _ x1 hV1 x12 (by rw [lVec_direction']; show aVec M _ * (aVec M 1 * h₀) = _; simp only [Fin.succ_one_eq_two]; ring),
    liftEq _ x1 hV1 x11 (by rw [lVec_direction']; show aVec M _ * (aVec M 1 * h₀) = _; simp only [Fin.succ_zero_eq_one]; ring), u11] at c1
  rw [liftEq _ x2 hV2 x22 (by rw [lVec_direction']; show aVec M _ * (aVec M 2 * h₀) = _; simp only [Fin.succ_one_eq_two]; ring),
    liftEq _ x2 hV2 x12 (by rw [lVec_direction']; show aVec M _ * (aVec M 2 * h₀) = _; simp only [Fin.succ_zero_eq_one]; ring), u22] at c2
  -- `c0 : u₁(a₂h₀) = u₂(a₁h₀) =: f₁₂`
  set f₁₂ := uOnH M (direction 0) x2 with hf₁₂
  have hf : onSet (Om M) f₁₂ ∈ R328.Usp M := (parts (uOnH_mem_Lsp hs _ _)).1
  have e0 : e 0 = uOnH M (direction 0) x1 := rfl
  have e1 : e 1 = uOnH M (direction 1) x2 := rfl
  have ee1 : uOnH M (direction 0) x12 = aVec M 2 * e 0 - aVec M 1 * f₁₂ := by
    rw [e0, c0]
    rw [lVec_direction', lVec_direction'] at c1
    simp only [Fin.succ_zero_eq_one, Fin.succ_one_eq_two] at c1
    linear_combination c1
  have ee2 : uOnH M (direction 1) x12 = aVec M 1 * e 1 - aVec M 2 * f₁₂ := by
    rw [e1]
    rw [lVec_direction', lVec_direction'] at c2
    simp only [Fin.succ_zero_eq_one, Fin.succ_one_eq_two] at c2
    linear_combination -c2
  have o1 : onSet (Om M) (uOnH M (direction 0) x12) = -(aVec M 1 * onSet (Om M) f₁₂) := by
    rw [ee1, map_sub, onSet_mul, onSet_mul, eO 0, mul_zero, zero_sub]
  have o2 : onSet (Om M) (uOnH M (direction 1) x12) = -(aVec M 2 * onSet (Om M) f₁₂) := by
    rw [ee2, map_sub, onSet_mul, onSet_mul, eO 1, mul_zero, zero_sub]
  have hf1 : aVec M 1 * onSet (Om M) f₁₂ ∈ R328.Usp M := by
    have h := (parts (uOnH_mem_Lsp hs (direction 0) x12)).1
    rw [o1] at h
    simpa using (R328.Usp M).neg_mem h
  have hf2 : aVec M 2 * onSet (Om M) f₁₂ ∈ R328.Usp M := by
    have h := (parts (uOnH_mem_Lsp hs (direction 1) x12)).1
    rw [o2] at h
    simpa using (R328.Usp M).neg_mem h
  -- (A27)
  have hf0 : onSet (Om M) f₁₂ = 0 :=
    f_zero_of_sq_mem hm hs hV h0 (by omega) (hUsq hf) hf hf1 hf2
  have f12O {t : Fin r} (ht : t ∈ Om M) : f₁₂ t = 0 := by
    have := congrFun hf0 t
    simpa [onSet_apply, ht] using this
  -- the `Ω`-parts of both first errors vanish on `h₀P₂`
  have hq0 : quadP hI (Pi.single 0 1) = x0 := Subtype.ext (by rw [quadP_single]; simp [quadWeight, x0])
  have hq1 : quadP hI (Pi.single 1 1) = x1 := Subtype.ext (by rw [quadP_single]; simp [quadWeight, x1])
  have hq2 : quadP hI (Pi.single 2 1) = x2 := Subtype.ext (by rw [quadP_single]; simp [quadWeight, x2])
  have hq3 : quadP hI (Pi.single 3 1) = x11 := Subtype.ext (by rw [quadP_single]; simp [quadWeight, x11])
  have hq4 : quadP hI (Pi.single 4 1) = x12 := Subtype.ext (by rw [quadP_single]; simp [quadWeight, x12])
  have hq5 : quadP hI (Pi.single 5 1) = x22 := Subtype.ext (by rw [quadP_single]; simp [quadWeight, x22])
  have hOm (i : Fin 2) (b : Fin 6) :
      onSet (Om M) (uOnH M (direction i) (quadP hI (Pi.single b 1))) = 0 := by
    fin_cases b
    · rw [show (⟨0, by omega⟩ : Fin 6) = 0 from rfl, hq0, u0, map_zero]
    · rw [show (⟨1, by omega⟩ : Fin 6) = 1 from rfl, hq1]
      fin_cases i
      · exact eO 0
      · rw [show ((⟨1, by omega⟩ : Fin 2)) = 1 from rfl, ← c0]
        exact hf0
    · rw [show (⟨2, by omega⟩ : Fin 6) = 2 from rfl, hq2]
      fin_cases i
      · exact hf0
      · exact eO 1
    · rw [show (⟨3, by omega⟩ : Fin 6) = 3 from rfl, hq3, u11, map_zero]
    · rw [show (⟨4, by omega⟩ : Fin 6) = 4 from rfl, hq4]
      fin_cases i
      · rw [show ((⟨0, by omega⟩ : Fin 2)) = 0 from rfl, o1, hf0, mul_zero, neg_zero]
      · rw [show ((⟨1, by omega⟩ : Fin 2)) = 1 from rfl, o2, hf0, mul_zero, neg_zero]
    · rw [show (⟨5, by omega⟩ : Fin 6) = 5 from rfl, hq5, u22, map_zero]
  have hUl : ∀ q : Fin 6 → F, onSet (Om M) (uOnH M l (quadP hI q)) = 0 := by
    have hz (i : Fin 2) :
        (onSet (Om M)).comp ((uOnH M (direction i)).comp (quadP hI)) = 0 :=
      (Pi.basisFun F (Fin 6)).ext fun b => by
        rw [Pi.basisFun_apply]
        exact hOm i b
    intro q
    have z0 := LinearMap.congr_fun (hz 0) q
    have z1 := LinearMap.congr_fun (hz 1) q
    simp only [LinearMap.comp_apply, LinearMap.zero_apply] at z0 z1
    rw [uOnH_lin, map_add, map_smul, map_smul, z0, z1, smul_zero, smul_zero, add_zero]
  -- (A28)
  have p1 : psi M (quadP hI (Pi.single 1 1)) = -(cVec M 1 * h₀) := by
    rw [hq1, ← ex1, psiA 0]; rfl
  have p2 : psi M (quadP hI (Pi.single 2 1)) = -(cVec M 2 * h₀) := by
    rw [hq2, ← ex2, psiA 1]; rfl
  have p4 : psi M (quadP hI (Pi.single 4 1)) =
      -((aVec M 1 * cVec M 2 + aVec M 2 * cVec M 1) * h₀) := by
    rw [hq4]
    have hxa : aVec M (0 : Fin 2).succ * (x2 : V) ∈ H M := by
      change aVec M 1 * (aVec M 2 * h₀) ∈ H M
      rw [← mul_assoc]; exact q4
    have ex : (⟨_, hxa⟩ : H M) = x12 := Subtype.ext (by
      change aVec M 1 * (aVec M 2 * h₀) = aVec M 1 * aVec M 2 * h₀; ring)
    funext t
    by_cases ht : t ∈ Om M
    · have hl := psi_lift 0 x2 hxa ht
      rw [ex, ← ex2, psiA 1] at hl
      rw [hl, ex2, ← hf₁₂, f12O ht]
      simp only [Pi.neg_apply, Pi.mul_apply, Pi.add_apply, Fin.succ_zero_eq_one,
        Fin.succ_one_eq_two]
      change _ + 0 - cVec M 1 t * (aVec M 2 t * h₀ t) = _
      ring
    · rw [psi_zero_off_Om _ ht]
      simp [cVec_zero_off_Om M hs ht]
  exact rank_contra_of_Om_zero hs hgood.1 (by omega) (by omega) hI
    (psi_quad_rank hm hs hI h0 p1 p2 p4) hUl

/-- `w = 1`, `B = 3` in characteristic 2 with `FiberProp`: impossible. `c16_B3_w1_Yline` leaves
only the `Y`-line branch, and `c16_Yline_false` excludes it. -/
theorem c16_B3_w1_false (hm : Moves alg M) (hs : Scaled M) (hF : FiberProp M)
    (hTwo : (2 : F) = 0) (hg : g M = 0) (hd : d M = 1) (hn : n M = 7) (hsv : s M = 3)
    (hB : bE M = 3) (hw : finrank F (Isp M) = 1) : False := by
  obtain ⟨l, hgood, -, hR, hu, hq, -, -⟩ := c16_B3_w1_Yline hm hs hF hTwo hg hd hn hsv hB hw
  obtain ⟨h₀, hI, h0⟩ : ∃ h₀ ∈ Isp M, h₀ ≠ 0 :=
    Submodule.exists_mem_ne_zero_of_ne_bot (fun hb => by rw [hb, finrank_bot] at hw; omega)
  exact c16_Yline_false hm hs hTwo hg hd hn hsv hB hgood hR hu hq hI h0

/-- `c16_B3_w1_false` with the fibre property of the moving frame from that of `alg`. -/
theorem c16_B3_w1_false_of_alg (hsa : Scaled alg) (hfa : FiberProp alg) (hm : Moves alg M)
    (hs : Scaled M) (hTwo : (2 : F) = 0) (hg : g M = 0) (hd : d M = 1) (hn : n M = 7)
    (hsv : s M = 3) (hB : bE M = 3) (hw : finrank F (Isp M) = 1) : False :=
  c16_B3_w1_false hm hs (moving_fiberProp hsa hfa hs hm) hTwo hg hd hn hsv hB hw

/-- Remainder list for `B = 3` in characteristic 2 with `FiberProp`: only `w = 0` is left
(`c16_B3_branch_any` gives `w ≤ 1`, `c16_B3_w1_false` excludes `w = 1`). -/
theorem c16_B3_char_two_w_zero (hm : Moves alg M) (hs : Scaled M) (hF : FiberProp M)
    (hTwo : (2 : F) = 0) (hg : g M = 0) (hd : d M = 1) (hn : n M = 7) (hsv : s M = 3)
    (hB : bE M = 3) : finrank F (Isp M) = 0 := by
  obtain ⟨-, -, hw, -⟩ := c16_B3_branch_any hm hs hg hd hn hsv hB
  rcases Nat.lt_or_ge (finrank F (Isp M)) 1 with h | h
  · omega
  · exact (c16_B3_w1_false hm hs hF hTwo hg hd hn hsv hB (by omega)).elim

/-- `c16_B3_char_two_w_zero` with the fibre property of the moving frame from that of `alg`. -/
theorem c16_B3_char_two_w_zero_of_alg (hsa : Scaled alg) (hfa : FiberProp alg)
    (hm : Moves alg M) (hs : Scaled M) (hTwo : (2 : F) = 0) (hg : g M = 0) (hd : d M = 1)
    (hn : n M = 7) (hsv : s M = 3) (hB : bE M = 3) : finrank F (Isp M) = 0 :=
  c16_B3_char_two_w_zero hm hs (moving_fiberProp hsa hfa hs hm) hTwo hg hd hn hsv hB

end YLineClose

end YangBounds.Slope.Brent
open YangBounds.Slope.Brent in
#print axioms cLam_zero_off_Om
open YangBounds.Slope.Brent in
#print axioms pair_rel
open YangBounds.Slope.Brent in
#print axioms finrank_Lsp_le
open YangBounds.Slope.Brent in
#print axioms Usp_le_Lsp
open YangBounds.Slope.Brent in
#print axioms uOnH_mem_Lsp
open YangBounds.Slope.Brent in
#print axioms Lsp_split
open YangBounds.Slope.Brent in
#print axioms Lsp_split_parts
open YangBounds.Slope.Brent in
#print axioms f_zero_of_sq_mem
open YangBounds.Slope.Brent in
#print axioms rank_contra_of_Om_zero
open YangBounds.Slope.Brent in
#print axioms psi_quad_rank
open YangBounds.Slope.Brent in
#print axioms c16_Yline_false
open YangBounds.Slope.Brent in
#print axioms c16_B3_w1_false
open YangBounds.Slope.Brent in
#print axioms c16_B3_w1_false_of_alg
open YangBounds.Slope.Brent in
#print axioms c16_B3_char_two_w_zero
open YangBounds.Slope.Brent in
#print axioms c16_B3_char_two_w_zero_of_alg
