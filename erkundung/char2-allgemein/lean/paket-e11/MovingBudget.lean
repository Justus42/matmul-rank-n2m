module

public import YangBounds.MovingFormal

@[expose] public section

/-! # Frame inputs as dimension statements: E₁₁ at `(k_H, L) = (11, 21)`, C₁₂ cases E1 and E2

Außerhalb der Stufen, ungeprüft, kein Status.

Prose sources: `erkundung/a10-a12/codex-astra-e11-c12-f2.md` §1 (frame data), §4 (first
paragraph: `J = HP₁` with one linear relation `R`; the formal kernels in degree two and three are
the multiples of `R`; no nonzero vector of `S` has a linear annihilator) and
`erkundung/a10-a12/opus-c12-eingaenge.md` A, E1 and E2 (only dimension counts are used there).

The frame data enter as hypotheses: `h` is a basis of `H` (four vectors, linearly independent),
`a₀ = 1`, `J = H·P₁` (E₁₁) or `J = H·P₁ + Kg` (C₁₂), `S = J·P₁`, `C = S·P₁`, the dimensions
`dim J`, `dim S`, `dim C`, `dim H·P_i`, and K35a: for `j ∈ J`, `j ≠ 0`, a nonzero linear form
`ℓ` has `ℓ(a)·j ≠ 0`.

Results:
* `rankTwo_of_K35a`: every nonzero linear relation of `H` has rank at least two (`RankTwo`),
* `e11_frame` (E₁₁, `m = 11`, `k_H = 11`, `L = 21`): there is a linear relation `R ≠ 0` of rank
  two; the formal relations of degree one, two, three are exactly `K·R`, `P₁R`, `P₂R`; and no
  nonzero vector of `S` has a linear annihilator,
* `c12_E1` (C₁₂, `m = 12`, `(11, 20)`): `dim HP₃ = 31`, `S = HP₂ ⊕ gP₁`, `C = HP₃ ⊕ gP₂` and the
  cubic relations are `P₂R ⊕ P₁Q` for a quadratic relation `Q ∉ P₁R`,
* `c12_E2` (C₁₂, `(11, 21)`): quadratic relations `P₁R`, `dim HP₃ ≤ 34`, `dim gP₁ = 3`,
  `dim (gP₁ ∩ HP₂) = 1`,
* `c12_E2_cubic` (with `dim C = 37`): `dim HP₃ = 34`, the cubic relations are `P₂R` and no
  nonzero vector of `HP₂` has a linear annihilator. -/

noncomputable section

namespace YangBounds.MovingFrame

open Module MvPolynomial

universe u v

variable {K : Type u} [Field K] {A : Type v} [CommRing A] [Algebra K A]

local notation "Pol" => MvPolynomial (Fin 3) K

/-- K35a: for a nonzero `j ∈ J` the three vectors `a_i j` are independent, i.e. no nonzero linear
form `ℓ` has `ℓ(a)·j = 0`. -/
def K35a (a : Fin 3 → A) (J : Submodule K A) : Prop :=
  ∀ j ∈ J, ∀ ℓ : Pol, ℓ.IsHomogeneous 1 → aeval a ℓ * j = 0 → ℓ = 0 ∨ j = 0

variable {a : Fin 3 → A}

/-- With `h` independent and `H ⊆ J`, K35a gives `RankTwo` for every nonzero linear relation. -/
theorem rankTwo_of_K35a {J : Submodule K A} {k : ℕ} {h : Fin k → A} (hind : LinearIndependent K h)
    (hHJ : Submodule.span K (Set.range h) ≤ J) (hK : K35a a J) {R : Fin k → Pol}
    (hR : R ∈ Rel K a h 1) (hR0 : R ≠ 0) : RankTwo R := by
  intro ℓ hℓ
  choose c hc using hℓ
  obtain ⟨l, hl⟩ := Function.ne_iff.1 hR0
  have hcl : c l ≠ 0 := by
    intro h0; apply hl; rw [hc l, h0]; simp
  have hℓ1 : ℓ.IsHomogeneous 1 := by
    have := ((mem_Rel.1 hR).1 l).C_mul (c l)⁻¹
    rwa [hc l, ← mul_assoc, ← C_mul, inv_mul_cancel₀ hcl, C_1, one_mul] at this
  set j : A := ∑ l, c l • h l with hj
  have hjJ : j ∈ J := hHJ (Submodule.sum_mem _ fun l _ =>
    Submodule.smul_mem _ _ (Submodule.subset_span ⟨l, rfl⟩))
  have hev : aeval a ℓ * j = 0 := by
    have := (mem_Rel.1 hR).2
    rw [fev_apply] at this
    rw [← this, hj, Finset.mul_sum]
    refine Finset.sum_congr rfl fun l _ => ?_
    rw [hc l, map_mul, aeval_C, Algebra.smul_def]
    ring
  rcases hK j hjJ ℓ hℓ1 hev with h1 | h1
  · apply hl; rw [hc l, h1]; simp
  · have := Fintype.linearIndependent_iff.1 hind c h1.symm.symm
    exact hcl (this l)

theorem span_range_single (g : A) : Submodule.span K (Set.range ![g]) = K ∙ g := by
  rw [Set.range_unique]; rfl

/-- `dim g·P_i ≤ dim P_i`. -/
theorem finrank_HP_single_le (g : A) (i : ℕ) :
    finrank K (HP a (K ∙ g) i) ≤ finrank K (Pdeg K i) := by
  have e := finrank_HP_add_Rel (K := K) (a := a) (h := ![g]) i
  rw [span_range_single] at e
  omega

/-- With K35a and `0 ≠ g ∈ J`: `dim g·P₁ = 3`. -/
theorem finrank_HP_single_one {J : Submodule K A} (hK : K35a a J) {g : A} (hg : g ∈ J)
    (hg0 : g ≠ 0) : finrank K (HP a (K ∙ g) 1) = 3 := by
  have e := finrank_HP_add_Rel (K := K) (a := a) (h := ![g]) 1
  rw [span_range_single] at e
  have hbot : Rel K a ![g] 1 = ⊥ := by
    rw [eq_bot_iff]
    intro f hf
    rw [Submodule.mem_bot]
    obtain ⟨hf1, hf2⟩ := mem_Rel.1 hf
    rw [fev_apply, Fin.sum_univ_one] at hf2
    rcases hK g hg (f 0) (hf1 0) (by simpa using hf2) with h1 | h1
    · funext l; fin_cases l; simpa using h1
    · exact absurd h1 hg0
  rw [hbot, finrank_bot] at e
  simpa using e

theorem exists_rel_of_finrank {k : ℕ} {h : Fin k → A} {i : ℕ}
    (hlt : finrank K (HP a (Submodule.span K (Set.range h)) i) < k * finrank K (Pdeg K i)) :
    ∃ R ∈ Rel K a h i, R ≠ 0 := by
  have e := finrank_HP_add_Rel (K := K) (a := a) (h := h) i
  have hpos : 0 < finrank K (Rel K a h i) := by omega
  obtain ⟨R, hR, hR0⟩ := Submodule.exists_mem_ne_zero_of_ne_bot
    (Submodule.one_le_finrank_iff.1 hpos)
  exact ⟨R, hR, hR0⟩

/-- **E₁₁ at `(k_H, L) = (11, 21)`** (`m = 11`, `J = H·P₁`, `dim S = 21`, `dim C = 34`). -/
theorem e11_frame (h : Fin 4 → A) (hind : LinearIndependent K h) (h0 : a 0 = 1)
    (hK : K35a a (mulP1 a (Submodule.span K (Set.range h))))
    (dJ : finrank K (mulP1 a (Submodule.span K (Set.range h))) = 11)
    (dS : finrank K (mulP1 a (mulP1 a (Submodule.span K (Set.range h)))) = 21)
    (dC : finrank K (mulP1 a (mulP1 a (mulP1 a (Submodule.span K (Set.range h))))) = 34) :
    ∃ R ∈ Rel K a h 1, R ≠ 0 ∧ RankTwo R ∧
      Rel K a h 1 = (Pdeg K 0).map (byVec 4 R) ∧
      Rel K a h 2 = (Pdeg K 1).map (byVec 4 R) ∧
      Rel K a h 3 = (Pdeg K 2).map (byVec 4 R) ∧
      ∀ D : Pol, D.IsHomogeneous 1 → D ≠ 0 →
        ∀ x ∈ mulP1 a (mulP1 a (Submodule.span K (Set.range h))), aeval a D * x = 0 → x = 0 := by
  set H := Submodule.span K (Set.range h)
  have e1 : HP a H 1 = mulP1 a H := rfl
  have e2 : HP a H 2 = mulP1 a (mulP1 a H) := rfl
  have e3 : HP a H 3 = mulP1 a (mulP1 a (mulP1 a H)) := rfl
  obtain ⟨R, hR, hR0⟩ := exists_rel_of_finrank (K := K) (a := a) (h := h) (i := 1)
    (by rw [e1, dJ, finrank_Pdeg_one]; norm_num)
  have hR2 : RankTwo R := rankTwo_of_K35a hind (le_mulP1 h0 H) hK hR hR0
  have r1 : Rel K a h (0 + 1) = (Pdeg K 0).map (byVec 4 R) :=
    Rel_eq_of_finrank hR hR0 (by simp; exact dJ)
  have r2 : Rel K a h (1 + 1) = (Pdeg K 1).map (byVec 4 R) :=
    Rel_eq_of_finrank hR hR0 (by simp; exact dS)
  have r3 : Rel K a h (2 + 1) = (Pdeg K 2).map (byVec 4 R) :=
    Rel_eq_of_finrank hR hR0 (by simp; exact dC)
  refine ⟨R, hR, hR0, hR2, r1, r2, r3, fun D hD hD0 x hx hDx => ?_⟩
  refine eq_zero_of_lin_annihilator (n := 2) hR hR2 ?_ hD hD0 (by rwa [e2]) hDx
  rw [add_comm]; exact r3.le

/-- **C₁₂, E1** (`m = 12`, `J = H·P₁ + Kg`, `(k_H, L) = (11, 20)`, `dim S = 23`, `dim C = 37`). -/
theorem c12_E1 (h : Fin 4 → A) (hind : LinearIndependent K h) (h0 : a 0 = 1) (g : A)
    (J : Submodule K A) (hJ : J = mulP1 a (Submodule.span K (Set.range h)) ⊔ K ∙ g)
    (hK : K35a a J)
    (d1 : finrank K (HP a (Submodule.span K (Set.range h)) 1) = 11)
    (d2 : finrank K (HP a (Submodule.span K (Set.range h)) 2) = 20)
    (dS : finrank K (mulP1 a J) = 23) (dC : finrank K (mulP1 a (mulP1 a J)) = 37) :
    finrank K (HP a (Submodule.span K (Set.range h)) 3) = 31 ∧
      finrank K (HP a (K ∙ g) 1) = 3 ∧
      HP a (Submodule.span K (Set.range h)) 2 ⊓ HP a (K ∙ g) 1 = ⊥ ∧
      finrank K (HP a (K ∙ g) 2) = 6 ∧
      HP a (Submodule.span K (Set.range h)) 3 ⊓ HP a (K ∙ g) 2 = ⊥ ∧
      ∃ R ∈ Rel K a h 1, ∃ Q ∈ Rel K a h 2, R ≠ 0 ∧ RankTwo R ∧
        Q ∉ (Pdeg K 1).map (byVec 4 R) ∧
        Rel K a h 3 = (Pdeg K 2).map (byVec 4 R) ⊔ (Pdeg K 1).map (byVec 4 Q) := by
  set H := Submodule.span K (Set.range h)
  have : FiniteDimensional K H := FiniteDimensional.span_of_finite K (Set.finite_range h)
  obtain ⟨R, hR, hR0⟩ := exists_rel_of_finrank (K := K) (a := a) (h := h) (i := 1)
    (by rw [d1, finrank_Pdeg_one]; norm_num)
  have hHJ : H ≤ J := hJ ▸ (le_mulP1 h0 H).trans le_sup_left
  have hR2 : RankTwo R := rankTwo_of_K35a hind hHJ hK hR hR0
  -- a quadratic relation outside `P₁R`
  have eR2 := finrank_HP_add_Rel (K := K) (a := a) (h := h) 2
  rw [d2, finrank_Pdeg_two] at eR2
  have hlt : (Pdeg K 1).map (byVec 4 R) < Rel K a h 2 := by
    refine Submodule.lt_of_le_of_finrank_lt_finrank (map_byVec_le_Rel (j := 1) hR) ?_
    rw [finrank_map_byVec hR0, finrank_Pdeg_one]; omega
  obtain ⟨Q, hQ, hQR⟩ := IsConcreteLE.exists_of_lt hlt
  obtain ⟨hE1, hE1le⟩ := finrank_E1 hR hR0 hR2 hQ hQR
  rw [finrank_Pdeg_two, finrank_Pdeg_one] at hE1
  have eR3 : finrank K (HP a H 3) + finrank K (Rel K a h 3) = 4 * finrank K (Pdeg K 3) :=
    finrank_HP_add_Rel 3
  rw [finrank_Pdeg_three] at eR3
  have hR3 := Submodule.finrank_mono hE1le
  -- `C = HP₃ + gP₂`, `S = HP₂ + gP₁`
  have hC : mulP1 a (mulP1 a J) = HP a H 3 ⊔ HP a (K ∙ g) 2 := HP_split g hJ 2
  have hS : mulP1 a J = HP a H 2 ⊔ HP a (K ∙ g) 1 := HP_split g hJ 1
  have eC := Submodule.finrank_sup_add_finrank_inf_eq (HP a H 3) (HP a (K ∙ g) 2)
  have eS := Submodule.finrank_sup_add_finrank_inf_eq (HP a H 2) (HP a (K ∙ g) 1)
  rw [← hC, dC] at eC
  rw [← hS, dS] at eS
  have g1 := finrank_HP_single_le (K := K) (a := a) g 1
  have g2 := finrank_HP_single_le (K := K) (a := a) g 2
  rw [finrank_Pdeg_one] at g1
  rw [finrank_Pdeg_two] at g2
  have i3 : finrank K ↥(HP a H 3 ⊓ HP a (K ∙ g) 2) = 0 := by omega
  have i2 : finrank K ↥(HP a H 2 ⊓ HP a (K ∙ g) 1) = 0 := by omega
  refine ⟨by omega, by omega, Submodule.finrank_eq_zero.1 i2, by omega,
    Submodule.finrank_eq_zero.1 i3, R, hR, Q, hQ, hR0, hR2, hQR, ?_⟩
  exact (Submodule.eq_of_le_of_finrank_eq hE1le (by omega)).symm

/-- **C₁₂, E2** (`m = 12`, `J = H·P₁ + Kg`, `(k_H, L) = (11, 21)`, `dim S = 23`, `dim C = 37`):
the quadratic relations are `P₁R`, `dim HP₃ ≤ 34`, `dim (gP₁ ∩ HP₂) = 1`, and no nonzero vector of
`HP₂` has a linear annihilator once the cubic relations are `P₂R`. -/
theorem c12_E2 (h : Fin 4 → A) (hind : LinearIndependent K h) (h0 : a 0 = 1) (g : A)
    (J : Submodule K A) (hJ : J = mulP1 a (Submodule.span K (Set.range h)) ⊔ K ∙ g)
    (hK : K35a a J)
    (d1 : finrank K (HP a (Submodule.span K (Set.range h)) 1) = 11)
    (d2 : finrank K (HP a (Submodule.span K (Set.range h)) 2) = 21)
    (dS : finrank K (mulP1 a J) = 23) :
    ∃ R ∈ Rel K a h 1, R ≠ 0 ∧ RankTwo R ∧
      Rel K a h 2 = (Pdeg K 1).map (byVec 4 R) ∧
      finrank K (HP a (Submodule.span K (Set.range h)) 3) ≤ 34 ∧
      finrank K (HP a (K ∙ g) 1) = 3 ∧
      finrank K ↥(HP a (Submodule.span K (Set.range h)) 2 ⊓ HP a (K ∙ g) 1) = 1 ∧
      (finrank K (HP a (Submodule.span K (Set.range h)) 3) = 34 →
        Rel K a h 3 = (Pdeg K 2).map (byVec 4 R) ∧
        ∀ D : Pol, D.IsHomogeneous 1 → D ≠ 0 →
          ∀ x ∈ HP a (Submodule.span K (Set.range h)) 2, aeval a D * x = 0 → x = 0) := by
  set H := Submodule.span K (Set.range h)
  have : FiniteDimensional K H := FiniteDimensional.span_of_finite K (Set.finite_range h)
  obtain ⟨R, hR, hR0⟩ := exists_rel_of_finrank (K := K) (a := a) (h := h) (i := 1)
    (by rw [d1, finrank_Pdeg_one]; norm_num)
  have hHJ : H ≤ J := hJ ▸ (le_mulP1 h0 H).trans le_sup_left
  have hR2 : RankTwo R := rankTwo_of_K35a hind hHJ hK hR hR0
  have r2 : Rel K a h (1 + 1) = (Pdeg K 1).map (byVec 4 R) :=
    Rel_eq_of_finrank hR hR0 (by simp; exact d2)
  have b3 : finrank K (HP a H 3) + finrank K (Pdeg K 2) ≤ 4 * finrank K (Pdeg K 3) :=
    HP_budget hR hR0 2
  rw [finrank_Pdeg_two, finrank_Pdeg_three] at b3
  have hS : mulP1 a J = HP a H 2 ⊔ HP a (K ∙ g) 1 := HP_split g hJ 1
  have eS := Submodule.finrank_sup_add_finrank_inf_eq (HP a H 2) (HP a (K ∙ g) 1)
  rw [← hS, dS, d2] at eS
  have hgJ : g ∈ J := hJ ▸ Submodule.mem_sup_right (Submodule.mem_span_singleton_self g)
  have hg0 : g ≠ 0 := by
    rintro rfl
    have : HP a (K ∙ (0 : A)) 1 = ⊥ := by
      simp [HP, mulP1_bot]
    rw [this, finrank_bot] at eS
    have := Submodule.finrank_mono (inf_le_left : HP a H 2 ⊓ (⊥ : Submodule K A) ≤ HP a H 2)
    have := Submodule.finrank_mono (inf_le_right : HP a H 2 ⊓ (⊥ : Submodule K A) ≤ ⊥)
    simp at this
    omega
  have g1 := finrank_HP_single_one hK hgJ hg0
  refine ⟨R, hR, hR0, hR2, r2, by omega, g1, by omega, fun d3 => ?_⟩
  have r3 : Rel K a h (2 + 1) = (Pdeg K 2).map (byVec 4 R) :=
    Rel_eq_of_finrank hR hR0 (by simp; exact d3)
  refine ⟨r3, fun D hD hD0 x hx hDx => ?_⟩
  refine eq_zero_of_lin_annihilator (n := 2) hR hR2 ?_ hD hD0 hx hDx
  rw [add_comm]; exact r3.le

/-- `g·P_i` is the image of the forms of degree `i` under `p ↦ p(a)·g`. -/
theorem HP_single_eq_map (g : A) (i : ℕ) :
    HP a (K ∙ g) i = (Pdeg K i).map ((LinearMap.mulRight K g).comp (aeval a).toLinearMap) := by
  rw [← span_range_single, ← map_fev]
  ext x
  constructor
  · rintro ⟨f, hf, rfl⟩
    exact ⟨f 0, mem_Fdeg.1 hf 0, by simp [fev_apply]⟩
  · rintro ⟨p, hp, rfl⟩
    exact ⟨fun _ => p, mem_Fdeg.2 fun _ => hp, by simp [fev_apply]⟩

/-- `ℓ(a)·y ∈ W·P₁` for a linear form `ℓ` and `y ∈ W`. -/
theorem aeval_lin_mul_mem {ℓ : Pol} (hℓ : ℓ.IsHomogeneous 1) {W : Submodule K A} {y : A}
    (hy : y ∈ W) : aeval a ℓ * y ∈ mulP1 a W := by
  rw [mulP1_eq_span_mul, ← pow_one (Submodule.span K (Set.range a)), ← map_aeval_Pdeg]
  exact Submodule.mul_mem_mul ⟨ℓ, hℓ, rfl⟩ hy

/-- **C₁₂, E2, the cubic step** (`dim C = 37`): `dim HP₃ = 34`, the cubic relations are `P₂R`
and no nonzero vector of `HP₂` has a linear annihilator. The proof uses the form `D` with
`D(a)·g ∈ HP₂`: `D·P₁` maps into `HP₃`, so `C/HP₃` has dimension at most `6 − 3`. -/
theorem c12_E2_cubic (h : Fin 4 → A) (hind : LinearIndependent K h) (h0 : a 0 = 1) (g : A)
    (J : Submodule K A) (hJ : J = mulP1 a (Submodule.span K (Set.range h)) ⊔ K ∙ g)
    (hK : K35a a J)
    (d1 : finrank K (HP a (Submodule.span K (Set.range h)) 1) = 11)
    (d2 : finrank K (HP a (Submodule.span K (Set.range h)) 2) = 21)
    (dS : finrank K (mulP1 a J) = 23) (dC : finrank K (mulP1 a (mulP1 a J)) = 37) :
    finrank K (HP a (Submodule.span K (Set.range h)) 3) = 34 ∧
      ∃ R ∈ Rel K a h 1, R ≠ 0 ∧ RankTwo R ∧
        Rel K a h 2 = (Pdeg K 1).map (byVec 4 R) ∧
        Rel K a h 3 = (Pdeg K 2).map (byVec 4 R) ∧
        ∀ D : Pol, D.IsHomogeneous 1 → D ≠ 0 →
          ∀ x ∈ HP a (Submodule.span K (Set.range h)) 2, aeval a D * x = 0 → x = 0 := by
  obtain ⟨R, hR, hR0, hR2, r2, b3, -, gi, hfin⟩ := c12_E2 h hind h0 g J hJ hK d1 d2 dS
  set H := Submodule.span K (Set.range h)
  have : FiniteDimensional K H := FiniteDimensional.span_of_finite K (Set.finite_range h)
  -- the form `D` with `D(a)·g ∈ HP₂`
  have hne : HP a H 2 ⊓ HP a (K ∙ g) 1 ≠ ⊥ :=
    Submodule.one_le_finrank_iff.1 (by omega)
  obtain ⟨x, hx, hx0⟩ := Submodule.exists_mem_ne_zero_of_ne_bot hne
  have hxg := hx.2
  rw [HP_single_eq_map] at hxg
  obtain ⟨D, hD, rfl⟩ := hxg
  have hDg : aeval a D * g ∈ HP a H 2 := by simpa using hx.1
  have hD0 : D ≠ 0 := by rintro rfl; apply hx0; simp
  -- the map `ψ : p ↦ p(a)·g`
  set ψ : Pol →ₗ[K] A := (LinearMap.mulRight K g).comp (aeval a).toLinearMap with hψ
  have hY : HP a (K ∙ g) 2 = (Pdeg K 2).map ψ := HP_single_eq_map g 2
  set W : Submodule K Pol := (Pdeg K 1).map (LinearMap.mulLeft K D) with hWdef
  have hW : W ≤ Pdeg K 2 := by
    rintro _ ⟨ℓ, hℓ, rfl⟩
    exact hD.mul hℓ
  have dW : finrank K W = 3 := by
    have hinj : Function.Injective (LinearMap.mulLeft K D) := fun p q hpq =>
      mul_left_cancel₀ hD0 hpq
    rw [hWdef, ← (LinearEquiv.finrank_eq (Submodule.equivMapOfInjective _ hinj (Pdeg K 1)))]
    exact finrank_Pdeg_one
  have hWX : W.map ψ ≤ HP a H 3 ⊓ HP a (K ∙ g) 2 := by
    rintro _ ⟨_, ⟨ℓ, hℓ, rfl⟩, rfl⟩
    refine ⟨?_, hY ▸ ⟨D * ℓ, hW ⟨ℓ, hℓ, rfl⟩, rfl⟩⟩
    have : ψ (LinearMap.mulLeft K D ℓ) = aeval a ℓ * (aeval a D * g) := by
      simp [hψ]; ring
    rw [this]
    exact aeval_lin_mul_mem hℓ hDg
  have eY := finrank_map_add_inf_ker ψ (Pdeg K 2)
  rw [← hY, finrank_Pdeg_two] at eY
  have eW := finrank_map_add_inf_ker ψ W
  rw [dW] at eW
  have hk := Submodule.finrank_mono (inf_le_inf_right (LinearMap.ker ψ) hW)
  have hX := Submodule.finrank_mono hWX
  have hC : mulP1 a (mulP1 a J) = HP a H 3 ⊔ HP a (K ∙ g) 2 := HP_split g hJ 2
  have eC := Submodule.finrank_sup_add_finrank_inf_eq (HP a H 3) (HP a (K ∙ g) 2)
  rw [← hC, dC] at eC
  have d3 : finrank K (HP a H 3) = 34 := by omega
  obtain ⟨r3, hann⟩ := hfin d3
  exact ⟨d3, R, hR, hR0, hR2, r2, r3, hann⟩

end YangBounds.MovingFrame
