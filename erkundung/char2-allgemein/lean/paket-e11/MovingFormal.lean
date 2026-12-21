module

public import YangBounds.MovingSpaces

@[expose] public section

/-! # Formal relations on `H`: the spaces `H·P_i` as images of vectors of forms

Außerhalb der Stufen, ungeprüft, kein Status.

Prose sources: `erkundung/a10-a12/codex-astra-e11-c12-f2.md` §2 ("Hier und bei formalen Produkten
sind `P_i` vor Auswertung die vollen Polynomräume"), §4 (formal kernels in degree two and three
on `H` are the multiples of `R`; no linear annihilator) and `erkundung/a10-a12/opus-c12-eingaenge.md`
A (E1: `P₂R + P₁Q` is direct of dimension 9; E2: kernel `P₁R` in degree two, `dim HP₃ ≤ 34`).

Let `h : Fin k → A` be a family (in the applications a basis of `H`, `k = dim H`). A formal
element of `H ⊗ P_i` is a vector `f : Fin k → K[x₀,x₁,x₂]` of forms of degree `i` (`Fdeg k i`),
and `fev K a h f = Σ_j f_j(a) h_j`. Formal relations of degree `i` are `Rel K a h i`.

Results:
* `map_fev`: `fev(Fdeg k i) = H·P_i` (`HP a (span h) i`),
* `finrank_HP_add_Rel`: `dim H·P_i + dim Rel_i = k · dim P_i`, with `dim P_i = 1, 3, 6, 10` for
  `i = 0, 1, 2, 3` (`finrank_Pdeg_zero` … `finrank_Pdeg_three`),
* `mulVec_mem_Rel`, `finrank_Pdeg_le_Rel`: `P_j·R ⊆ Rel_{j+i}` has dimension `dim P_j`, hence
  `HP_budget`: `dim H·P_{j+i} + dim P_j ≤ k · dim P_{j+i}`,
* `dvd_of_mul_eq` (rank-two lemma): `D·Q = B·R` with `D` a nonzero linear form and `R` a vector of
  linear forms of rank at least two gives `D ∣ B`,
* `finrank_E1`: for a quadratic relation `Q ∉ P₁R`, `P₂R + P₁Q` has dimension `dim P₂ + dim P₁`,
* `eq_zero_of_lin_annihilator`: if the relations of degree `n + 1` are the multiples of `R`, no
  nonzero vector of `H·P_n` has a linear annihilator. -/

noncomputable section

namespace YangBounds.MovingFrame

open Module MvPolynomial

universe u v

variable {K : Type u} [Field K]

local notation "Pol" => MvPolynomial (Fin 3) K

section General

variable {B : Type v} [CommRing B] [Algebra K B]

/-- `X·P₁` is the product with the span of the three columns. -/
theorem mulP1_eq_span_mul (b : Fin 3 → B) (W : Submodule K B) :
    mulP1 b W = Submodule.span K (Set.range b) * W := by
  apply le_antisymm
  · exact mulP1_le_iff.2 fun i x hx => Submodule.mul_mem_mul (Submodule.subset_span ⟨i, rfl⟩) hx
  · rw [Submodule.mul_le]
    intro m hm n hn
    induction hm using Submodule.span_induction with
    | mem x hx => obtain ⟨i, rfl⟩ := hx; exact mul_mem_mulP1 hn i
    | zero => simp
    | add x y _ _ hx hy => rw [add_mul]; exact add_mem hx hy
    | smul c x _ hx => rw [smul_mul_assoc]; exact Submodule.smul_mem _ c hx

/-- `X·P_i = (span a)^i · X`. -/
theorem HP_eq_pow_mul (b : Fin 3 → B) (X : Submodule K B) (i : ℕ) :
    HP b X i = Submodule.span K (Set.range b) ^ i * X := by
  induction i with
  | zero => simp
  | succ i ih => rw [HP_succ, ih, mulP1_eq_span_mul, ← mul_assoc, ← pow_succ']

end General

variable (K) in
/-- Ternary forms of degree `i`. -/
abbrev Pdeg (i : ℕ) : Submodule K Pol := homogeneousSubmodule (Fin 3) K i

instance (i : ℕ) : FiniteDimensional K (Pdeg K i) :=
  Module.Finite.iff_fg.mpr (homogeneousSubmodule_fg _ _ i)

/-- The forms of degree `i + 1` are `X·P_i` in the polynomial ring. -/
theorem Pdeg_succ (i : ℕ) : Pdeg K (i + 1) = mulP1 (X : Fin 3 → Pol) (Pdeg K i) := by
  rw [mulP1_eq_span_mul, ← homogeneousSubmodule_one_eq_span_X, Pdeg, Pdeg,
    ← homogeneousSubmodule_one_pow (σ := Fin 3) (R := K) (i + 1),
    ← homogeneousSubmodule_one_pow (σ := Fin 3) (R := K) i, pow_succ']

/-- `dim P_i` is the number of exponent vectors of degree `i`. -/
theorem finrank_Pdeg (i : ℕ) :
    finrank K (Pdeg K i) = (Finset.Nat.antidiagonalTuple 3 i).card := by
  have e : Pdeg K i = restrictSupport K {d : Fin 3 →₀ ℕ | d.degree = i} :=
    homogeneousSubmodule_eq_finsupp_supported _ _ i
  rw [e, Module.finrank_eq_nat_card_basis (basisRestrictSupport K _)]
  rw [← Fintype.card_coe, ← Nat.card_eq_fintype_card]
  apply Nat.card_congr
  exact (Finsupp.equivFunOnFinite).subtypeEquiv fun d => by
    simp [Finset.Nat.mem_antidiagonalTuple, Finsupp.degree_eq_sum]

@[simp] theorem finrank_Pdeg_zero : finrank K (Pdeg K 0) = 1 := by rw [finrank_Pdeg]; rfl
@[simp] theorem finrank_Pdeg_one : finrank K (Pdeg K 1) = 3 := by rw [finrank_Pdeg]; rfl
@[simp] theorem finrank_Pdeg_two : finrank K (Pdeg K 2) = 6 := by rw [finrank_Pdeg]; rfl
@[simp] theorem finrank_Pdeg_three : finrank K (Pdeg K 3) = 10 := by rw [finrank_Pdeg]; rfl

section Formal

variable {A : Type v} [CommRing A] [Algebra K A] (a : Fin 3 → A) {k : ℕ} (h : Fin k → A)

/-- The evaluation of a forms vector at the columns, `aeval a`. -/
theorem map_aeval_Pdeg (i : ℕ) :
    (Pdeg K i).map (aeval a).toLinearMap = Submodule.span K (Set.range a) ^ i := by
  rw [Pdeg, ← homogeneousSubmodule_one_pow, Submodule.map_pow, homogeneousSubmodule_one_eq_span_X,
    Submodule.map_span, ← Set.range_comp]
  congr 3
  funext j
  simp

variable (K) in
/-- `f ↦ Σ_j f_j(a) h_j`, the evaluation `H ⊗ P → A`. -/
def fev : (Fin k → Pol) →ₗ[K] A :=
  ∑ j, (LinearMap.mulRight K (h j)).comp ((aeval a).toLinearMap.comp (LinearMap.proj j))

variable (K k) in
/-- Formal elements of `H ⊗ P_i`: vectors of forms of degree `i`. -/
def Fdeg (i : ℕ) : Submodule K (Fin k → Pol) := piU k (Pdeg K i)

variable (K) in
/-- Formal relations of degree `i`. -/
def Rel (i : ℕ) : Submodule K (Fin k → Pol) := Fdeg K k i ⊓ LinearMap.ker (fev K a h)

variable {a h}

theorem fev_apply (f : Fin k → Pol) : fev K a h f = ∑ j, aeval a (f j) * h j := by
  simp [fev, LinearMap.sum_apply]

theorem mem_Fdeg {i : ℕ} {f : Fin k → Pol} : f ∈ Fdeg K k i ↔ ∀ j, (f j).IsHomogeneous i := by
  simp [Fdeg, mem_piU]

theorem mem_Rel {i : ℕ} {f : Fin k → Pol} :
    f ∈ Rel K a h i ↔ (∀ j, (f j).IsHomogeneous i) ∧ fev K a h f = 0 := by
  simp [Rel, mem_Fdeg]

instance (i : ℕ) : FiniteDimensional K (Fdeg K k i) := by unfold Fdeg; infer_instance

instance (i : ℕ) : FiniteDimensional K (Rel K a h i) :=
  Submodule.finiteDimensional_of_le inf_le_left

/-- **The spaces `H·P_i`.** `fev(H ⊗ P_i) = H·P_i`. -/
theorem map_fev (i : ℕ) : (Fdeg K k i).map (fev K a h) = HP a (Submodule.span K (Set.range h)) i := by
  rw [HP_eq_pow_mul, ← map_aeval_Pdeg]
  apply le_antisymm
  · rintro _ ⟨f, hf, rfl⟩
    rw [fev_apply]
    refine Submodule.sum_mem _ fun j _ => Submodule.mul_mem_mul ⟨f j, ?_, rfl⟩
      (Submodule.subset_span ⟨j, rfl⟩)
    exact mem_piU.1 hf j
  · rw [Submodule.mul_le]
    rintro _ ⟨p, hp, rfl⟩ n hn
    induction hn using Submodule.span_induction with
    | mem x hx =>
      obtain ⟨j, rfl⟩ := hx
      refine ⟨Pi.single j p, mem_piU.2 fun l => ?_, ?_⟩
      · by_cases hl : l = j
        · subst hl; simpa using hp
        · simp [hl]
      · rw [fev_apply, Finset.sum_eq_single j]
        · simp
        · intro l _ hl; simp [hl]
        · simp
    | zero => simp
    | add x y _ _ hx hy => rw [mul_add]; exact add_mem hx hy
    | smul c x _ hx => rw [mul_smul_comm]; exact Submodule.smul_mem _ c hx

/-- **Dimension formula.** `dim H·P_i + dim Rel_i = k · dim P_i`. -/
theorem finrank_HP_add_Rel (i : ℕ) :
    finrank K (HP a (Submodule.span K (Set.range h)) i) + finrank K (Rel K a h i) =
      k * finrank K (Pdeg K i) := by
  have e := finrank_map_add_inf_ker (fev K a h) (Fdeg K k i)
  rw [map_fev, Fdeg, finrank_piU] at e
  exact e

/-- Multiplication of a forms vector by a form. -/
def mulVec (p : Pol) : (Fin k → Pol) →ₗ[K] (Fin k → Pol) :=
  LinearMap.pi fun j => (LinearMap.mulLeft K p).comp (LinearMap.proj j)

variable (k) in
/-- `p ↦ p·f`, for a fixed vector `f`. -/
def byVec (f : Fin k → Pol) : Pol →ₗ[K] (Fin k → Pol) :=
  LinearMap.pi fun j => LinearMap.mulRight K (f j)

@[simp] theorem mulVec_apply (p : Pol) (f : Fin k → Pol) (j : Fin k) : mulVec p f j = p * f j := rfl

@[simp] theorem byVec_apply (f : Fin k → Pol) (p : Pol) : byVec k f p = mulVec p f := rfl

theorem fev_mulVec (p : Pol) (f : Fin k → Pol) : fev K a h (mulVec p f) = aeval a p * fev K a h f := by
  simp only [fev_apply, mulVec_apply, map_mul, Finset.mul_sum, mul_assoc]

theorem mulVec_mem_Fdeg {i j : ℕ} {p : Pol} (hp : p.IsHomogeneous j) {f : Fin k → Pol}
    (hf : f ∈ Fdeg K k i) : mulVec p f ∈ Fdeg K k (j + i) :=
  mem_Fdeg.2 fun l => hp.mul (mem_Fdeg.1 hf l)

/-- Multiples of a relation are relations. -/
theorem mulVec_mem_Rel {i j : ℕ} {p : Pol} (hp : p.IsHomogeneous j) {f : Fin k → Pol}
    (hf : f ∈ Rel K a h i) : mulVec p f ∈ Rel K a h (j + i) := by
  refine ⟨mulVec_mem_Fdeg hp hf.1, ?_⟩
  change fev K a h (mulVec p f) = 0
  rw [fev_mulVec, show fev K a h f = 0 from hf.2, mul_zero]

theorem byVec_injective {f : Fin k → Pol} (hf : f ≠ 0) : Function.Injective (byVec k f) := by
  refine (injective_iff_map_eq_zero _).2 fun p hp => ?_
  obtain ⟨l, hl⟩ := Function.ne_iff.1 hf
  have := congrFun hp l
  simp only [byVec_apply, mulVec_apply, Pi.zero_apply] at this
  exact (mul_eq_zero.1 this).resolve_right hl

theorem map_byVec_le_Rel {i j : ℕ} {f : Fin k → Pol} (hf : f ∈ Rel K a h i) :
    (Pdeg K j).map (byVec k f) ≤ Rel K a h (j + i) := by
  rintro _ ⟨p, hp, rfl⟩
  exact mulVec_mem_Rel hp hf

theorem finrank_map_byVec {j : ℕ} {f : Fin k → Pol} (hf : f ≠ 0) :
    finrank K ((Pdeg K j).map (byVec k f)) = finrank K (Pdeg K j) :=
  (LinearEquiv.finrank_eq (Submodule.equivMapOfInjective _ (byVec_injective hf) _)).symm

/-- `dim P_j·R = dim P_j ≤ dim Rel_{j+i}` for a nonzero relation `R` of degree `i`. -/
theorem finrank_Pdeg_le_Rel {i : ℕ} {R : Fin k → Pol} (hR : R ∈ Rel K a h i) (hR0 : R ≠ 0)
    (j : ℕ) : finrank K (Pdeg K j) ≤ finrank K (Rel K a h (j + i)) := by
  rw [← finrank_map_byVec (j := j) hR0]
  exact Submodule.finrank_mono (map_byVec_le_Rel hR)

/-- **Budget from one relation.** A nonzero relation of degree `i` gives
`dim H·P_{j+i} + dim P_j ≤ k · dim P_{j+i}`. -/
theorem HP_budget {i : ℕ} {R : Fin k → Pol} (hR : R ∈ Rel K a h i) (hR0 : R ≠ 0) (j : ℕ) :
    finrank K (HP a (Submodule.span K (Set.range h)) (j + i)) + finrank K (Pdeg K j) ≤
      k * finrank K (Pdeg K (j + i)) := by
  have e := finrank_HP_add_Rel (K := K) (a := a) (h := h) (j + i)
  have := finrank_Pdeg_le_Rel hR hR0 j
  omega

/-- If the dimension count is sharp, the relations of degree `j + i` are exactly `P_j·R`. -/
theorem Rel_eq_of_finrank {i j : ℕ} {R : Fin k → Pol} (hR : R ∈ Rel K a h i) (hR0 : R ≠ 0)
    (hdim : finrank K (HP a (Submodule.span K (Set.range h)) (j + i)) + finrank K (Pdeg K j) =
      k * finrank K (Pdeg K (j + i))) :
    Rel K a h (j + i) = (Pdeg K j).map (byVec k R) := by
  have e := finrank_HP_add_Rel (K := K) (a := a) (h := h) (j + i)
  refine (Submodule.eq_of_le_of_finrank_eq (map_byVec_le_Rel hR) ?_).symm
  rw [finrank_map_byVec hR0]
  omega

end Formal

section RankTwo

/-- A vector of forms has rank at least two if it is not a vector of multiples of one form. -/
def RankTwo {k : ℕ} (R : Fin k → Pol) : Prop := ∀ ℓ : Pol, ¬ ∀ j, ∃ c : K, R j = C c * ℓ

theorem irreducible_of_lin {D : Pol} (hD : D.IsHomogeneous 1) (hD0 : D ≠ 0) : Irreducible D := by
  refine irreducible_of_totalDegree_eq_one (hD.totalDegree hD0) fun x hx => ?_
  obtain ⟨d, hd⟩ := ne_zero_iff.1 hD0
  have hx0 : x ≠ 0 := by
    rintro rfl
    exact hd (zero_dvd_iff.1 (hx d))
  exact isUnit_iff_ne_zero.2 hx0

/-- A factor `g` of a linear form `D·g` (with `D` linear) is a constant. -/
theorem eq_C_of_lin_mul {D g : Pol} (hD : D.IsHomogeneous 1) (hD0 : D ≠ 0)
    (hDg : (D * g).IsHomogeneous 1) : g = C (g.coeff 0) := by
  by_cases hg : g = 0
  · simp [hg]
  have h1 := hDg.totalDegree (mul_ne_zero hD0 hg)
  rw [totalDegree_mul_of_isDomain hD0 hg, hD.totalDegree hD0] at h1
  exact totalDegree_eq_zero_iff_eq_C.1 (by omega)

/-- **Rank-two lemma.** If `D·Q = B·R` (componentwise) with `D` a nonzero linear form and `R` a
vector of linear forms of rank at least two, then `D ∣ B`. -/
theorem dvd_of_mul_eq {k : ℕ} {D B : Pol} {Q R : Fin k → Pol} (hD : D.IsHomogeneous 1)
    (hD0 : D ≠ 0) (hR : ∀ j, (R j).IsHomogeneous 1) (hR2 : RankTwo R)
    (hQ : ∀ j, D * Q j = B * R j) : D ∣ B := by
  have hp : Prime D := (irreducible_of_lin hD hD0).prime
  by_contra hB
  have hdiv : ∀ j, D ∣ R j := fun j =>
    (hp.dvd_or_dvd ⟨Q j, (hQ j).symm⟩).resolve_left hB
  apply hR2 D
  intro j
  obtain ⟨g, hg⟩ := hdiv j
  refine ⟨g.coeff 0, ?_⟩
  have hc := eq_C_of_lin_mul hD hD0 (hg ▸ hR j)
  rw [hg, hc, mul_comm]
  simp

theorem homogeneousComponent_mul_lin {f q : Pol} (hq : q.IsHomogeneous 1) (n : ℕ) :
    homogeneousComponent (n + 1) (f * q) = homogeneousComponent n f * q := by
  have := weightedHomogeneousComponent_mul_of_isWeightedHomogeneous_right (f := f) hq
    (show 1 ≤ n + 1 by omega)
  simpa [homogeneousComponent] using this

end RankTwo

section Budgets

variable {A : Type v} [CommRing A] [Algebra K A] {a : Fin 3 → A} {k : ℕ} {h : Fin k → A}

/-- **E1, independence.** Let `R` be a linear relation of rank two and `Q` a quadratic relation
with `Q ∉ P₁R`. Then `P₂R ∩ P₁Q = 0`. -/
theorem disjoint_E1 {R Q : Fin k → Pol} (hR : ∀ j, (R j).IsHomogeneous 1) (hR2 : RankTwo R)
    (hQ : ∀ j, (Q j).IsHomogeneous 2) (hQR : Q ∉ (Pdeg K 1).map (byVec k R)) :
    (Pdeg K 2).map (byVec k R) ⊓ (Pdeg K 1).map (byVec k Q) = ⊥ := by
  rw [eq_bot_iff]
  rintro x ⟨⟨B, hB, rfl⟩, ⟨D, hD, hDx⟩⟩
  simp only [byVec_apply] at hDx ⊢
  by_cases hD0 : D = 0
  · subst hD0
    rw [← hDx]; ext j; simp
  have hQj : ∀ j, D * Q j = B * R j := fun j => by
    have := congrFun hDx j; simpa using this
  obtain ⟨B', rfl⟩ := dvd_of_mul_eq hD hD0 hR hR2 hQj
  have hQ' : ∀ j, Q j = B' * R j := fun j => by
    have := hQj j
    rw [mul_assoc] at this
    exact mul_left_cancel₀ hD0 this
  exfalso
  apply hQR
  refine ⟨homogeneousComponent 1 B', homogeneousComponent_isHomogeneous _ _, ?_⟩
  funext j
  simp only [byVec_apply, mulVec_apply]
  rw [← homogeneousComponent_mul_lin (hR j) 1, ← hQ' j]
  rw [homogeneousComponent_of_mem (hQ j)]
  simp

/-- **E1, dimension.** `dim (P₂R + P₁Q) = dim P₂ + dim P₁`, and this space lies in the cubic
relations. -/
theorem finrank_E1 {R Q : Fin k → Pol} (hRrel : R ∈ Rel K a h 1) (hR0 : R ≠ 0)
    (hR2 : RankTwo R) (hQrel : Q ∈ Rel K a h 2) (hQR : Q ∉ (Pdeg K 1).map (byVec k R)) :
    finrank K ↥((Pdeg K 2).map (byVec k R) ⊔ (Pdeg K 1).map (byVec k Q)) =
        finrank K (Pdeg K 2) + finrank K (Pdeg K 1) ∧
      (Pdeg K 2).map (byVec k R) ⊔ (Pdeg K 1).map (byVec k Q) ≤ Rel K a h 3 := by
  have hR := (mem_Rel.1 hRrel).1
  have hQ := (mem_Rel.1 hQrel).1
  have hQ0 : Q ≠ 0 := by
    rintro rfl; exact hQR ⟨0, Submodule.zero_mem _, by ext; simp⟩
  have hd := disjoint_E1 hR hR2 hQ hQR
  have e := Submodule.finrank_sup_add_finrank_inf_eq ((Pdeg K 2).map (byVec k R))
    ((Pdeg K 1).map (byVec k Q))
  rw [hd, finrank_bot, finrank_map_byVec hR0, finrank_map_byVec hQ0] at e
  refine ⟨by omega, sup_le ?_ ?_⟩
  · exact map_byVec_le_Rel (j := 2) hRrel
  · exact map_byVec_le_Rel (j := 1) hQrel

/-- **No linear annihilator.** Let `R` be a linear relation of rank two such that every relation
of degree `1 + n` is a multiple `B·R`. Then no nonzero vector of `H·P_n` is killed by a nonzero
linear form. (E2 with `n = 2`; the hypothesis there is the dimension count `dim HP₃ = 34`.) -/
theorem eq_zero_of_lin_annihilator {n : ℕ} {R : Fin k → Pol} (hRrel : R ∈ Rel K a h 1)
    (hR2 : RankTwo R) (hRel : Rel K a h (1 + n) ≤ (Pdeg K n).map (byVec k R)) {D : Pol}
    (hD : D.IsHomogeneous 1) (hD0 : D ≠ 0) {x : A}
    (hx : x ∈ HP a (Submodule.span K (Set.range h)) n) (hDx : aeval a D * x = 0) : x = 0 := by
  rw [← map_fev] at hx
  obtain ⟨Q, hQ, rfl⟩ := hx
  have hDQ : mulVec D Q ∈ Rel K a h (1 + n) :=
    ⟨mulVec_mem_Fdeg hD hQ, by change fev K a h (mulVec D Q) = 0; rw [fev_mulVec]; exact hDx⟩
  obtain ⟨B, -, hB⟩ := hRel hDQ
  have hQj : ∀ j, D * Q j = B * R j := fun j => by
    have := congrFun hB j; simpa using this.symm
  obtain ⟨B', rfl⟩ := dvd_of_mul_eq hD hD0 (mem_Rel.1 hRrel).1 hR2 hQj
  have hQ' : Q = mulVec B' R := by
    funext j
    have := hQj j
    rw [mul_assoc] at this
    exact mul_left_cancel₀ hD0 this
  rw [hQ', fev_mulVec, show fev K a h R = 0 from hRrel.2, mul_zero]

end Budgets

end YangBounds.MovingFrame
