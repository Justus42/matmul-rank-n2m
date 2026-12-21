module

public import YangBounds.E11Cubic
public import YangBounds.SlopeGrowth
public import YangBounds.SlopeQuadratic
public import YangBounds.M11Reduce

@[expose] public section

/-! # Bridge from `paket-e11` to the frame spaces of the main tree, and the E₁₁ frame data

Außerhalb der Stufen, ungeprüft, kein Status.

Prose source: `erkundung/a10-a12/codex-astra-e11-c12-f2.md` §1 (frame data) and §2 (cubic
budget). For a scaled algorithm `M` (`aVec M 0 = 1`) the abstract spaces of `MovingSpaces` with
`A = F^r` and `a = aVec M` are the frame spaces of the main tree:

* `subP1_eq`: `Fam.subP1 M X = mulP1 (aVec M) X`,
* `hsp_eq`, `f0N_eq`, `V0_eq`: `S8.f0N M = Hsp a J`, `Fam.V0 M = Hsp a (f0N M)`,
* `HP2_eq`: `Slope.Brent.HP2 M = HP a (f0N M) 2`,
* `J30_eq`: `K327.J30 M = Tsp a J`,
* `Kprime_eq`, `Kpp_eq` (with `g = 0`): `K′ = J·P₁ = S`, `K″ = S·P₁ = C`,
* `k35a` (moving frame): K35a for `J`, from `Slope.Brent.degree_one_independent`.

`e11_data`: for the profile `E₁₁` at `m = 11`, length `54`, all frame statements of Astra §1 that
the abstract package uses hold in Lean: `dim J = 11`, `dim S = 21`, `dim C = 34`, `dim H = 4`,
`dim T = 12`, no nonzero `h ∈ H` with `P₁h ⊆ H`, and K35a.

`e11_cubic`: the parts (a), (b), (d), (e) of Astra's cubic budget in the frame (part (c), the
inequality `L − u + 12 ≤ dim HP₃`, enters (e) as a hypothesis), and `e11_frame_k11`: in the case
`k = dim HP₁ = 11`, the conclusion of `e11_frame` (Astra §4, first paragraph). -/

noncomputable section

namespace YangBounds.E11Bridge

open Module MvPolynomial S4BedingterAusschluss K327 Fam
open MovingFrame (mulP1 HP Hsp Tsp K35a piU mem_Hsp mem_piU mul_mem_mulP1 mulP1_le_iff)

universe u

section General

variable {F : Type u} [Field F] {m r : ℕ} (M : BilinearAlgorithm F 3 2 m r)

/-- `X·P₁` of the main tree is `X·P₁` of the package. -/
theorem subP1_eq (hs : Scaled M) (X : Submodule F (Fin r → F)) :
    subP1 M X = mulP1 (aVec M) X := by
  have h0 := decomp_aVec_zero M hs
  apply le_antisymm
  · refine sup_le (sup_le ?_ ?_) ?_
    · intro x hx
      simpa [h0] using mul_mem_mulP1 (a := aVec M) hx 0
    · rintro _ ⟨x, hx, rfl⟩; exact mul_mem_mulP1 hx 1
    · rintro _ ⟨x, hx, rfl⟩; exact mul_mem_mulP1 hx 2
  · refine mulP1_le_iff.2 fun i x hx => ?_
    fin_cases i
    · have e : aVec M 0 * x = x := by rw [h0, one_mul]
      simp only [Fin.zero_eta, e]
      exact Submodule.mem_sup_left (Submodule.mem_sup_left hx)
    · exact Submodule.mem_sup_left (Submodule.mem_sup_right ⟨x, hx, rfl⟩)
    · exact Submodule.mem_sup_right ⟨x, hx, rfl⟩

/-- `X ∩ a₁⁻¹X ∩ a₂⁻¹X = Hsp a X` when `a₀ = 1`. -/
theorem hsp_eq (hs : Scaled M) (X : Submodule F (Fin r → F)) :
    X ⊓ X.comap (LinearMap.mulLeft F (aVec M 1)) ⊓ X.comap (LinearMap.mulLeft F (aVec M 2)) =
      Hsp (aVec M) X := by
  have h0 := decomp_aVec_zero M hs
  ext x
  rw [mem_Hsp]
  simp only [Submodule.mem_inf, Submodule.mem_comap, LinearMap.mulLeft_apply]
  constructor
  · rintro ⟨⟨hx, h1⟩, h2⟩
    refine ⟨hx, fun i => ?_⟩
    fin_cases i
    · simpa [h0] using hx
    · exact h1
    · exact h2
  · rintro ⟨hx, h⟩
    exact ⟨⟨hx, h 1⟩, h 2⟩

/-- `H = f₀(N)`. -/
theorem f0N_eq (hs : Scaled M) : S8.f0N M = Hsp (aVec M) (Jspace M) := hsp_eq M hs _

/-- `V₀ = Hsp a H`: the `h ∈ H` with `P₁h ⊆ H`. -/
theorem V0_eq (hs : Scaled M) : V0 M = Hsp (aVec M) (S8.f0N M) := hsp_eq M hs _

/-- `HP₂` of the main tree is `H·P₂` of the package. -/
theorem HP2_eq (hs : Scaled M) : Slope.Brent.HP2 M = HP (aVec M) (S8.f0N M) 2 := by
  have h0 := decomp_aVec_zero M hs
  have hw : ∀ x : Fin 6 → Fin r → F,
      MovingFrame.eval2 F (aVec M) x = ∑ i, Slope.Brent.quadWeight M i * x i := by
    intro x
    rw [MovingFrame.eval2_apply]
    simp [Fin.sum_univ_six, MovingFrame.w2, Slope.Brent.quadWeight, h0]
  change _ = mulP1 (aVec M) (mulP1 (aVec M) (S8.f0N M))
  rw [← MovingFrame.map_eval2]
  ext y
  constructor
  · rintro ⟨x, rfl⟩
    refine ⟨fun i => (x i : Fin r → F), mem_piU.2 fun i => (x i).2, ?_⟩
    rw [hw]
    simp [Slope.Brent.quadraticEval, LinearMap.sum_apply]
  · rintro ⟨x, hx, rfl⟩
    refine ⟨fun i => ⟨x i, mem_piU.1 hx i⟩, ?_⟩
    rw [hw]
    simp [Slope.Brent.quadraticEval, LinearMap.sum_apply]

/-- `J³₀ = T`. -/
theorem J30_eq (hs : Scaled M) : J30 M = Tsp (aVec M) (Jspace M) := by
  have h0 := decomp_aVec_zero M hs
  ext j
  rw [mem_J30, MovingFrame.mem_Tsp, h0, one_mul]

/-- With `g = 0`: `K′ = S = J·P₁`. -/
theorem Kprime_eq (hs : Scaled M) (hg : Slope.g M = 0) :
    Kprime M = mulP1 (aVec M) (Jspace M) := by
  rw [← subP1_eq M hs]
  have h := Slope.syzygy_dimension M hs
  unfold Slope.g at hg
  exact (Submodule.eq_of_le_of_finrank_eq h.1 (by omega)).symm

/-- With `g = 0`: `K″ = C = S·P₁`. -/
theorem Kpp_eq (hs : Scaled M) (hg : Slope.g M = 0) :
    Kpp M = mulP1 (aVec M) (mulP1 (aVec M) (Jspace M)) := by
  change subP1 M (Kprime M) = _
  rw [subP1_eq M hs, Kprime_eq M hs hg]

end General

section Moving

variable {k : Type u} [Field k] {m r : ℕ} {alg : BilinearAlgorithm k 3 2 m r}
  {M : BilinearAlgorithm (RatFunc k) 3 2 m r}

/-- `j·P₁` is spanned by `j, a₁j, a₂j` (with `a₀ = 1`). -/
theorem mulP1_single_eq {F : Type u} [Field F] {r : ℕ} {a : Fin 3 → Fin r → F} (h0 : a 0 = 1)
    (j : Fin r → F) :
    mulP1 a (F ∙ j) = Submodule.span F (Set.range ![j, a 1 * j, a 2 * j]) := by
  apply le_antisymm
  · refine mulP1_le_iff.2 fun i x hx => ?_
    obtain ⟨c, rfl⟩ := Submodule.mem_span_singleton.1 hx
    rw [mul_smul_comm]
    refine Submodule.smul_mem _ c (Submodule.subset_span ?_)
    fin_cases i
    · exact ⟨0, by simp [h0]⟩
    · exact ⟨1, rfl⟩
    · exact ⟨2, rfl⟩
  · rw [Submodule.span_le]
    rintro _ ⟨i, rfl⟩
    have hj : j ∈ (F ∙ j) := Submodule.mem_span_singleton_self j
    fin_cases i
    · simpa [h0] using mul_mem_mulP1 (a := a) hj 0
    · exact mul_mem_mulP1 hj 1
    · exact mul_mem_mulP1 hj 2

/-- **K35a** in the form of the package, from `degree_one_independent`. -/
theorem k35a (hm : Slope.Moves alg M) (hs : Scaled M) : K35a (aVec M) (Jspace M) := by
  have h0 := decomp_aVec_zero M hs
  intro j hj ℓ hℓ hz
  by_cases hj0 : j = 0
  · exact Or.inr hj0
  left
  have hli := Slope.Brent.degree_one_independent hm hj hj0
  let φ := (LinearMap.mulRight (RatFunc k) j).comp (aeval (aVec M)).toLinearMap
  have hmap := MovingFrame.HP_single_eq_map (K := RatFunc k) (a := aVec M) j 1
  change mulP1 (aVec M) ((RatFunc k) ∙ j) = _ at hmap
  rw [mulP1_single_eq h0] at hmap
  have hdim := MovingFrame.finrank_map_add_inf_ker φ (MovingFrame.Pdeg (RatFunc k) 1)
  rw [← hmap, finrank_span_eq_card hli, MovingFrame.finrank_Pdeg_one] at hdim
  simp only [Fintype.card_fin] at hdim
  have hker : MovingFrame.Pdeg (RatFunc k) 1 ⊓ LinearMap.ker φ = ⊥ :=
    Submodule.finrank_eq_zero.1 (by omega)
  have hmem : ℓ ∈ MovingFrame.Pdeg (RatFunc k) 1 ⊓ LinearMap.ker φ :=
    ⟨(mem_homogeneousSubmodule 1 ℓ).2 hℓ, by
      show aeval (aVec M) ℓ * j = 0
      exact hz⟩
  rw [hker] at hmem
  exact (Submodule.mem_bot _).1 hmem

end Moving

section E11

variable {k : Type u} [Field k] {alg : BilinearAlgorithm k 3 2 11 54}
  {M : BilinearAlgorithm (RatFunc k) 3 2 11 54}

/-- The profile equation `(v, g, d, e, h*, n, s) = E₁₁` in components. -/
theorem profile_components
    (hP : (Slope.v M, Slope.g M, Slope.d M, Slope.e M, Slope.hStar M, Slope.n M, Slope.s M) =
      Slope.Binary.profileE11) :
    Slope.g M = 0 ∧ Slope.d M = 1 ∧ Slope.n M = 4 ∧ Slope.s M = 0 := by
  simp only [Slope.Binary.profileE11, Prod.mk.injEq] at hP
  exact ⟨hP.2.1, hP.2.2.1, hP.2.2.2.2.2.1, hP.2.2.2.2.2.2⟩

/-- **The E₁₁ frame data** (Astra §1, the parts used by the package). For a scaled moving frame
with profile `E₁₁` at `m = 11`, length `54`, with `a = aVec M`, `J = Jspace M`:
`a₀ = 1`; `K′ = S = J·P₁`, `K″ = C = S·P₁`, `H = f₀(N) = Hsp a J`, `HP₂ = H·P₂`, `J³₀ = T`;
`dim J = 11`, `dim S = 21`, `dim C = 34`, `dim H = 4`, `dim T = 12`; no nonzero `h ∈ H` has
`P₁h ⊆ H`; and K35a. -/
theorem e11_data (hm : Slope.Moves alg M) (hs : Scaled M)
    (hP : (Slope.v M, Slope.g M, Slope.d M, Slope.e M, Slope.hStar M, Slope.n M, Slope.s M) =
      Slope.Binary.profileE11) :
    aVec M 0 = 1 ∧
      Kprime M = mulP1 (aVec M) (Jspace M) ∧
      Kpp M = mulP1 (aVec M) (mulP1 (aVec M) (Jspace M)) ∧
      S8.f0N M = Hsp (aVec M) (Jspace M) ∧
      Slope.Brent.HP2 M = HP (aVec M) (Hsp (aVec M) (Jspace M)) 2 ∧
      J30 M = Tsp (aVec M) (Jspace M) ∧
      finrank (RatFunc k) (Jspace M) = 11 ∧
      finrank (RatFunc k) (mulP1 (aVec M) (Jspace M)) = 21 ∧
      finrank (RatFunc k) (mulP1 (aVec M) (mulP1 (aVec M) (Jspace M))) = 34 ∧
      finrank (RatFunc k) (Hsp (aVec M) (Jspace M)) = 4 ∧
      finrank (RatFunc k) (Tsp (aVec M) (Jspace M)) = 12 ∧
      Hsp (aVec M) (Hsp (aVec M) (Jspace M)) = ⊥ ∧
      K35a (aVec M) (Jspace M) := by
  obtain ⟨hg, hd, hn, hsV⟩ := profile_components hP
  have h0 := decomp_aVec_zero M hs
  have hK := Kprime_eq M hs hg
  have hKK := Kpp_eq M hs hg
  have hH := f0N_eq M hs
  have hT := J30_eq M hs
  have hJ := S8.finrank_Jspace M
  have hK' := decomp_finrank_Kprime M
  have hsyz := (Slope.syzygy_dimension M hs).2
  rw [subP1_eq M hs, ← hK] at hsyz
  have hdS : finrank (RatFunc k) (mulP1 (aVec M) (Jspace M)) = 21 := by rw [← hK]; omega
  have hdT : finrank (RatFunc k) (Tsp (aVec M) (Jspace M)) = 12 := by rw [← hT]; omega
  have hdC : finrank (RatFunc k) (mulP1 (aVec M) (mulP1 (aVec M) (Jspace M))) = 34 := by
    unfold Slope.d at hd
    rw [← hKK]; omega
  have hdH : finrank (RatFunc k) (Hsp (aVec M) (Jspace M)) = 4 := by
    unfold Slope.n at hn; rw [← hH]; omega
  have hV : Hsp (aVec M) (Hsp (aVec M) (Jspace M)) = ⊥ := by
    unfold Slope.s at hsV
    rw [← hH, ← V0_eq M hs]
    exact Submodule.finrank_eq_zero.1 (by omega)
  refine ⟨h0, hK, hKK, hH, ?_, hT, hJ, hdS, hdC, hdH, hdT, hV, k35a hm hs⟩
  rw [HP2_eq M hs, hH]

local notation "Hᴱ" => Hsp (aVec M) (Jspace M)
local notation "HP₁ᴱ" => mulP1 (aVec M) (Hsp (aVec M) (Jspace M))
local notation "HP₂ᴱ" => mulP1 (aVec M) (mulP1 (aVec M) (Hsp (aVec M) (Jspace M)))
local notation "HP₃ᴱ" =>
  mulP1 (aVec M) (mulP1 (aVec M) (mulP1 (aVec M) (Hsp (aVec M) (Jspace M))))

/-- **Astra's cubic budget in the E₁₁ frame.** With `H = Hsp a J`, `k = dim HP₁`,
`L = dim HP₂`:
* (a) `12 ≤ dim T(HP₁)`, the cross product on `H³` being injective;
* (b) `3k − L = 12` (`t = 0`, since `t ≤ m − 11 = 0`);
* `k ≤ 11`, `L ≤ 21`, and `L = 21` if `k = 11`;
* (d) `dim HP₃ + 6(11 − k) + 3(3k − L) ≤ 34 + 36`;
* (e) for every `u ≤ 2` with `L − u + 12 ≤ dim HP₃` (Astra §2, part (c), not formalized):
  `(k, L) = (11, 21)` or `(k, L, u) = (10, 18, 2)`. -/
theorem e11_cubic (hm : Slope.Moves alg M) (hs : Scaled M)
    (hP : (Slope.v M, Slope.g M, Slope.d M, Slope.e M, Slope.hStar M, Slope.n M, Slope.s M) =
      Slope.Binary.profileE11) :
    12 ≤ finrank (RatFunc k) (Tsp (aVec M) HP₁ᴱ) ∧
      3 * finrank (RatFunc k) HP₁ᴱ = 12 + finrank (RatFunc k) HP₂ᴱ ∧
      finrank (RatFunc k) HP₁ᴱ ≤ 11 ∧ finrank (RatFunc k) HP₂ᴱ ≤ 21 ∧
      (finrank (RatFunc k) HP₁ᴱ = 11 → finrank (RatFunc k) HP₂ᴱ = 21) ∧
      finrank (RatFunc k) HP₃ᴱ + 6 * (11 - finrank (RatFunc k) HP₁ᴱ) +
          3 * (3 * finrank (RatFunc k) HP₁ᴱ - finrank (RatFunc k) HP₂ᴱ) ≤ 34 + 36 ∧
      ∀ u : ℕ, u ≤ 2 →
        finrank (RatFunc k) HP₂ᴱ + 12 ≤ finrank (RatFunc k) HP₃ᴱ + u →
        (finrank (RatFunc k) HP₁ᴱ = 11 ∧ finrank (RatFunc k) HP₂ᴱ = 21) ∨
          (finrank (RatFunc k) HP₁ᴱ = 10 ∧ finrank (RatFunc k) HP₂ᴱ = 18 ∧ u = 2) := by
  obtain ⟨h0, -, -, -, -, -, dJ, dS, dC, dH, dT, hV, -⟩ := e11_data hm hs hP
  have e1 : finrank (RatFunc k) (HP (aVec M) Hᴱ 1) = finrank (RatFunc k) HP₁ᴱ := rfl
  have e2 : finrank (RatFunc k) (HP (aVec M) Hᴱ 2) = finrank (RatFunc k) HP₂ᴱ := rfl
  have e3 : finrank (RatFunc k) (HP (aVec M) Hᴱ 3) = finrank (RatFunc k) HP₃ᴱ := rfl
  have hXJ : HP₁ᴱ ≤ Jspace M := MovingFrame.mulP1_Hsp_le _
  have ha := MovingFrame.finrank_cross_le h0 hV (H := Hᴱ)
  rw [dH] at ha
  have hb := MovingFrame.t_bounds (J := Jspace M) h0 hXJ hV
  rw [dH, dT] at hb
  have hd := MovingFrame.cubic_budget_frame h0 dJ dS dC dH (by norm_num)
  have hk : finrank (RatFunc k) HP₁ᴱ ≤ 11 := by
    have := Submodule.finrank_mono hXJ; omega
  have hL : finrank (RatFunc k) HP₂ᴱ ≤ 21 := by
    have := Submodule.finrank_mono (MovingFrame.mulP1_mono (a := aVec M) hXJ); omega
  have hkL : finrank (RatFunc k) HP₁ᴱ = 11 → finrank (RatFunc k) HP₂ᴱ = 21 := by
    intro h11
    have he : HP₁ᴱ = Jspace M :=
      Submodule.eq_of_le_of_finrank_eq hXJ (by rw [h11, dJ])
    rw [he, dS]
  refine ⟨ha, by omega, hk, hL, hkL, by omega, fun u hu hc => ?_⟩
  exact MovingFrame.budget_table_e11 (c3 := finrank (RatFunc k) HP₃ᴱ) hk hL hkL (by omega) (by omega) (by omega) (by omega) hu

/-- **Case `k = 11`** (Astra §4, first paragraph, in the frame of the main tree): for a basis
`h` of `H`, if `dim HP₁ = 11`, then the conclusion of `MovingFrame.e11_frame` holds: one linear
relation `R ≠ 0` of rank two, the formal relations of degree one, two, three are `K·R`, `P₁R`,
`P₂R`, and no nonzero vector of `S` has a linear annihilator. -/
theorem e11_frame_k11 (hm : Slope.Moves alg M) (hs : Scaled M)
    (hP : (Slope.v M, Slope.g M, Slope.d M, Slope.e M, Slope.hStar M, Slope.n M, Slope.s M) =
      Slope.Binary.profileE11)
    (h : Fin 4 → Fin 54 → RatFunc k) (hb : LinearIndependent (RatFunc k) h)
    (hspan : Submodule.span (RatFunc k) (Set.range h) = Hsp (aVec M) (Jspace M))
    (hk : finrank (RatFunc k) (mulP1 (aVec M) (Hsp (aVec M) (Jspace M))) = 11) :
    ∃ R ∈ MovingFrame.Rel (RatFunc k) (aVec M) h 1, R ≠ 0 ∧ MovingFrame.RankTwo R ∧
      MovingFrame.Rel (RatFunc k) (aVec M) h 1 =
        (MovingFrame.Pdeg (RatFunc k) 0).map (MovingFrame.byVec 4 R) ∧
      MovingFrame.Rel (RatFunc k) (aVec M) h 2 =
        (MovingFrame.Pdeg (RatFunc k) 1).map (MovingFrame.byVec 4 R) ∧
      MovingFrame.Rel (RatFunc k) (aVec M) h 3 =
        (MovingFrame.Pdeg (RatFunc k) 2).map (MovingFrame.byVec 4 R) ∧
      ∀ D : MvPolynomial (Fin 3) (RatFunc k), D.IsHomogeneous 1 → D ≠ 0 →
        ∀ x ∈ mulP1 (aVec M) (Jspace M), aeval (aVec M) D * x = 0 →
          x = 0 := by
  obtain ⟨h0, -, -, -, -, -, dJ, dS, dC, -, -, -, hK⟩ := e11_data hm hs hP
  have hXJ : mulP1 (aVec M) (Hsp (aVec M) (Jspace M)) ≤ Jspace M := MovingFrame.mulP1_Hsp_le _
  have he : mulP1 (aVec M) (Hsp (aVec M) (Jspace M)) = Jspace M :=
    Submodule.eq_of_le_of_finrank_eq hXJ (by rw [hk, dJ])
  have hJ : mulP1 (aVec M) (Submodule.span (RatFunc k) (Set.range h)) = Jspace M := by
    rw [hspan, he]
  have := MovingFrame.e11_frame (a := aVec M) h hb h0 (by rw [hJ]; exact hK) (by rw [hJ, dJ])
    (by rw [hJ, dS]) (by rw [hJ, dC])
  rwa [hJ] at this

end E11

end YangBounds.E11Bridge
