module

public import YangBounds.RigidCubicE

@[expose] public section

/-! # Profile A for ⟨3,2,9⟩: no vector of `S` is supported on a line (item 21, G5)

Let `f` be the diagonal witness (items 6, 7) and `R₀ = f₀X₀² + f₁X₁² + f₂X₂²`. For a nonzero
linear form `ℓ`, let `sitesOn ℓ` be the set of all 44 sites whose `a`-point lies on the
projective line `ℓ = 0`.

* `formal_line_identity`: if `ℓ · Q = g · R₀` as cubics with coefficients in `H` (formal
  identity), with `ℓ ≠ 0` and `f` linearly independent, then `Q = c · R₀`. First `g` is
  proportional to `ℓ`: evaluating the identity at the point `ℓ_j e_i − ℓ_i e_j` of the line
  gives `(g_i ℓ_j − g_j ℓ_i) • (ℓ_j² f_i + ℓ_i² f_j) = 0`. Then `ℓ · (Q − c R₀) = 0`, and
  multiplication by a nonzero linear form is injective.
* `no_line_support`: `S ⊓ K^{sitesOn ℓ} = ⊥`. For `v = ev₂ Q` supported on `sitesOn ℓ`,
  `ev₃ (ℓ · Q) = ℓ(a) · v = 0` on all 44 sites, so `ℓ · Q ∈ ker ev₃ = R₀ · P₁` (item 11). -/

noncomputable section

namespace YangBounds.Rigid

open S4BedingterAusschluss K327 Fam Fam3 Module
open Slope Slope.Brent
open Matrix

universe u

local notation "J" => S4BedingterAusschluss.Jspace
local notation "H" => S8.f0N

/-! ## The formal identity `ℓ Q = g R₀` -/

section Formal

variable {K : Type u} [Field K] {E : Type*} [AddCommGroup E] [Module K E]

theorem lin3_eq_zero {f : Fin 3 → E} (hf : LinearIndependent K f) {a b c : K}
    (h : a • f 0 + b • f 1 + c • f 2 = 0) : a = 0 ∧ b = 0 ∧ c = 0 := by
  have := Fintype.linearIndependent_iff.mp hf ![a, b, c] (by simpa [Fin.sum_univ_three] using h)
  exact ⟨this 0, this 1, this 2⟩

/-- `c • (a • x + b • y) = 0` with `x, y` independent and `(a, b) ≠ 0` forces `c = 0`. -/
theorem eq_zero_of_smul_pair {x y : E} (hxy : ∀ a b : K, a • x + b • y = 0 → a = 0 ∧ b = 0)
    {a b c : K} (hab : a ≠ 0 ∨ b ≠ 0) (h : c • (a • x + b • y) = 0) : c = 0 := by
  rcases smul_eq_zero.mp h with h | h
  · exact h
  · obtain ⟨ha, hb⟩ := hxy a b h
    rcases hab with hab | hab <;> contradiction

/-- **The formal identity `ℓ Q = g R₀`.** The ten equations are the cubic coordinates of
`ℓ · Q` and of `g · R₀` (`R₀ = f₀X₀² + f₁X₁² + f₂X₂²`), in the monomial order of `ev₃`. -/
theorem formal_line_identity {f : Fin 3 → E} (hf : LinearIndependent K f) {l g : Fin 3 → K}
    (hl : l ≠ 0) {Q : Fin 6 → E}
    (e0 : l 0 • Q 0 = g 0 • f 0)
    (e1 : l 0 • Q 1 + l 1 • Q 0 = g 1 • f 0)
    (e2 : l 0 • Q 2 + l 2 • Q 0 = g 2 • f 0)
    (e3 : l 0 • Q 3 + l 1 • Q 1 = g 0 • f 1)
    (e4 : l 0 • Q 4 + l 1 • Q 2 + l 2 • Q 1 = 0)
    (e5 : l 0 • Q 5 + l 2 • Q 2 = g 0 • f 2)
    (e6 : l 1 • Q 3 = g 1 • f 1)
    (e7 : l 1 • Q 4 + l 2 • Q 3 = g 2 • f 1)
    (e8 : l 1 • Q 5 + l 2 • Q 4 = g 1 • f 2)
    (e9 : l 2 • Q 5 = g 2 • f 2) :
    ∃ c : K, g = c • l ∧ Q = ![c • f 0, 0, 0, c • f 1, 0, c • f 2] := by
  -- independence of the pairs `f i, f j`
  have p01 : ∀ a b : K, a • f 0 + b • f 1 = 0 → a = 0 ∧ b = 0 := fun a b h => by
    obtain ⟨h1, h2, -⟩ := lin3_eq_zero hf (a := a) (b := b) (c := 0) (by simpa using h)
    exact ⟨h1, h2⟩
  have p02 : ∀ a b : K, a • f 0 + b • f 2 = 0 → a = 0 ∧ b = 0 := fun a b h => by
    obtain ⟨h1, -, h2⟩ := lin3_eq_zero hf (a := a) (b := 0) (c := b) (by simpa using h)
    exact ⟨h1, h2⟩
  have p12 : ∀ a b : K, a • f 1 + b • f 2 = 0 → a = 0 ∧ b = 0 := fun a b h => by
    obtain ⟨-, h1, h2⟩ := lin3_eq_zero hf (a := 0) (b := a) (c := b) (by simpa using h)
    exact ⟨h1, h2⟩
  -- evaluation at a point of the line: `g` vanishes there
  have q01 : (g 0 * l 1 - g 1 * l 0) • (l 1 ^ 2 • f 0 + l 0 ^ 2 • f 1) = 0 := by
    linear_combination (norm := module) (-(l 1 ^ 3)) • e0 + (l 1 ^ 2 * l 0) • e1 -
      (l 1 * l 0 ^ 2) • e3 + (l 0 ^ 3) • e6
  have q02 : (g 0 * l 2 - g 2 * l 0) • (l 2 ^ 2 • f 0 + l 0 ^ 2 • f 2) = 0 := by
    linear_combination (norm := module) (-(l 2 ^ 3)) • e0 + (l 2 ^ 2 * l 0) • e2 -
      (l 2 * l 0 ^ 2) • e5 + (l 0 ^ 3) • e9
  have q12 : (g 1 * l 2 - g 2 * l 1) • (l 2 ^ 2 • f 1 + l 1 ^ 2 • f 2) = 0 := by
    linear_combination (norm := module) (-(l 2 ^ 3)) • e6 + (l 2 ^ 2 * l 1) • e7 -
      (l 2 * l 1 ^ 2) • e8 + (l 1 ^ 3) • e9
  have r : ∀ {i j : Fin 3} {x y : E}, (∀ a b : K, a • x + b • y = 0 → a = 0 ∧ b = 0) →
      (g i * l j - g j * l i) • (l j ^ 2 • x + l i ^ 2 • y) = 0 → g i * l j = g j * l i := by
    intro i j x y hxy h
    by_cases hij : l j ≠ 0 ∨ l i ≠ 0
    · exact sub_eq_zero.mp (eq_zero_of_smul_pair hxy (by simpa using hij) h)
    · push Not at hij
      rw [hij.1, hij.2]
      ring
  have r01 := r p01 q01
  have r02 := r p02 q02
  have r12 := r p12 q12
  -- `g = c • l`
  obtain ⟨c, hc0, hc1, hc2⟩ : ∃ c : K, g 0 = c * l 0 ∧ g 1 = c * l 1 ∧ g 2 = c * l 2 := by
    by_cases h0 : l 0 ≠ 0
    · refine ⟨g 0 / l 0, by field_simp, ?_, ?_⟩
      · field_simp
        linear_combination -r01
      · field_simp
        linear_combination -r02
    by_cases h1 : l 1 ≠ 0
    · push Not at h0
      refine ⟨g 1 / l 1, ?_, by field_simp, ?_⟩
      · rw [h0, mul_zero]
        have := r01
        rw [h0, mul_zero] at this
        exact (mul_eq_zero.mp this).resolve_right h1
      · field_simp
        linear_combination -r12
    have h2 : l 2 ≠ 0 := by
      push Not at h0 h1
      intro h2
      exact hl (by funext i; fin_cases i <;> simp [h0, h1, h2])
    push Not at h0 h1
    refine ⟨g 2 / l 2, ?_, ?_, by field_simp⟩
    · rw [h0, mul_zero]
      have := r02
      rw [h0, mul_zero] at this
      exact (mul_eq_zero.mp this).resolve_right h2
    · rw [h1, mul_zero]
      have := r12
      rw [h1, mul_zero] at this
      exact (mul_eq_zero.mp this).resolve_right h2
  refine ⟨c, by funext i; fin_cases i <;> simp [hc0, hc1, hc2], ?_⟩
  rw [hc0] at e0 e3 e5
  rw [hc1] at e1 e6 e8
  rw [hc2] at e2 e7 e9
  -- the homogeneous system `ℓ · D = 0` for `D = Q − c R₀`
  set D0 := Q 0 - c • f 0 with hD0
  set D3 := Q 3 - c • f 1 with hD3
  set D5 := Q 5 - c • f 2 with hD5
  have h0 : l 0 • D0 = 0 := by rw [hD0]; linear_combination (norm := module) e0
  have h1 : l 0 • Q 1 + l 1 • D0 = 0 := by rw [hD0]; linear_combination (norm := module) e1
  have h2 : l 0 • Q 2 + l 2 • D0 = 0 := by rw [hD0]; linear_combination (norm := module) e2
  have h3 : l 0 • D3 + l 1 • Q 1 = 0 := by rw [hD3]; linear_combination (norm := module) e3
  have h4 : l 0 • Q 4 + l 1 • Q 2 + l 2 • Q 1 = 0 := e4
  have h5 : l 0 • D5 + l 2 • Q 2 = 0 := by rw [hD5]; linear_combination (norm := module) e5
  have h6 : l 1 • D3 = 0 := by rw [hD3]; linear_combination (norm := module) e6
  have h7 : l 1 • Q 4 + l 2 • D3 = 0 := by rw [hD3]; linear_combination (norm := module) e7
  have h8 : l 1 • D5 + l 2 • Q 4 = 0 := by rw [hD5]; linear_combination (norm := module) e8
  have h9 : l 2 • D5 = 0 := by rw [hD5]; linear_combination (norm := module) e9
  have key : D0 = 0 ∧ Q 1 = 0 ∧ Q 2 = 0 ∧ D3 = 0 ∧ Q 4 = 0 ∧ D5 = 0 := by
    have cancel : ∀ {a : K} {x : E}, a ≠ 0 → a • x = 0 → x = 0 :=
      fun ha h => (smul_eq_zero.mp h).resolve_left ha
    by_cases a0 : l 0 ≠ 0
    · have z0 := cancel a0 h0
      rw [z0, smul_zero, add_zero] at h1 h2
      have z1 := cancel a0 h1
      have z2 := cancel a0 h2
      rw [z1, smul_zero, add_zero] at h3
      rw [z1, z2, smul_zero, smul_zero, add_zero, add_zero] at h4
      rw [z2, smul_zero, add_zero] at h5
      exact ⟨z0, z1, z2, cancel a0 h3, cancel a0 h4, cancel a0 h5⟩
    by_cases a1 : l 1 ≠ 0
    · have z3 := cancel a1 h6
      rw [z3, smul_zero, add_zero] at h7
      have z4 := cancel a1 h7
      rw [z4, smul_zero, add_zero] at h8
      have z5 := cancel a1 h8
      rw [z3, smul_zero, zero_add] at h3
      have z1 := cancel a1 h3
      rw [z4, z1, smul_zero, smul_zero, zero_add, add_zero] at h4
      have z2 := cancel a1 h4
      rw [z1, smul_zero, zero_add] at h1
      exact ⟨cancel a1 h1, z1, z2, z3, z4, z5⟩
    have a2 : l 2 ≠ 0 := by
      push Not at a0 a1
      intro a2
      exact hl (by funext i; fin_cases i <;> simp [a0, a1, a2])
    have z5 := cancel a2 h9
    rw [z5, smul_zero, zero_add] at h8
    have z4 := cancel a2 h8
    rw [z4, smul_zero, zero_add] at h7
    have z3 := cancel a2 h7
    rw [z5, smul_zero, zero_add] at h5
    have z2 := cancel a2 h5
    rw [z4, z2, smul_zero, smul_zero, zero_add, zero_add] at h4
    have z1 := cancel a2 h4
    rw [z2, smul_zero, zero_add] at h2
    exact ⟨cancel a2 h2, z1, z2, z3, z4, z5⟩
  obtain ⟨z0, z1, z2, z3, z4, z5⟩ := key
  funext i
  fin_cases i
  · exact sub_eq_zero.mp z0
  · exact z1
  · exact z2
  · exact sub_eq_zero.mp z3
  · exact z4
  · exact sub_eq_zero.mp z5

end Formal

/-! ## Sites on a line -/

section Sites

variable {K : Type u} [Field K] {m r : ℕ}

open Classical in
/-- The sites whose `a`-point lies on the projective line `ℓ = 0`. -/
def sitesOn (M : BilinearAlgorithm K 3 2 m r) (ℓ : Fin 3 → K) : Finset (Fin r) :=
  Finset.univ.filter fun t => ℓ ⬝ᵥ aPt M t = 0

theorem mem_sitesOn {M : BilinearAlgorithm K 3 2 m r} {ℓ : Fin 3 → K} {t : Fin r} :
    t ∈ sitesOn M ℓ ↔ ℓ ⬝ᵥ aPt M t = 0 := by
  classical
  simp [sitesOn]

/-- `ℓ · Q = ℓ₀ X₀ Q + ℓ₁ X₁ Q + ℓ₂ X₂ Q` in the cubic coordinates of `ev₃`. -/
def mulLinQ (M : BilinearAlgorithm K 3 2 m r) (ℓ : Fin 3 → K) (Q : Fin 6 → H M) :
    Fin 10 → H M :=
  ℓ 0 • mulX0 M Q + ℓ 1 • mulX1 M Q + ℓ 2 • mulX2 M Q

theorem ev3_mulLinQ (M : BilinearAlgorithm K 3 2 m r) (ℓ : Fin 3 → K) (Q : Fin 6 → H M) :
    ev3 M (mulLinQ M ℓ Q) =
      (ℓ 0 • (1 : Fin r → K) + ℓ 1 • aVec M 1 + ℓ 2 • aVec M 2) * ev2 M Q := by
  rw [mulLinQ, map_add, map_add, map_smul, map_smul, map_smul, ev3_mulX0, ev3_mulX1, ev3_mulX2]
  funext t
  simp only [Pi.add_apply, Pi.smul_apply, Pi.mul_apply, Pi.one_apply, smul_eq_mul]
  ring

/-- The ten coordinates of `g · R₀ = ℓ · Q`. -/
theorem coords_of_mulR_eq (M : BilinearAlgorithm K 3 2 m r) (f : Fin 3 → H M) {g ℓ : Fin 3 → K} {Q : Fin 6 → H M}
    (h : mulR M f g = mulLinQ M ℓ Q) :
    ℓ 0 • Q 0 = g 0 • f 0 ∧ ℓ 0 • Q 1 + ℓ 1 • Q 0 = g 1 • f 0 ∧
      ℓ 0 • Q 2 + ℓ 2 • Q 0 = g 2 • f 0 ∧ ℓ 0 • Q 3 + ℓ 1 • Q 1 = g 0 • f 1 ∧
      ℓ 0 • Q 4 + ℓ 1 • Q 2 + ℓ 2 • Q 1 = 0 ∧ ℓ 0 • Q 5 + ℓ 2 • Q 2 = g 0 • f 2 ∧
      ℓ 1 • Q 3 = g 1 • f 1 ∧ ℓ 1 • Q 4 + ℓ 2 • Q 3 = g 2 • f 1 ∧
      ℓ 1 • Q 5 + ℓ 2 • Q 4 = g 1 • f 2 ∧ ℓ 2 • Q 5 = g 2 • f 2 := by
  have e : ∀ i, mulLinQ M ℓ Q i = mulR M f g i := fun i => (congrFun h i).symm
  refine ⟨?_, ?_, ?_, ?_, ?_, ?_, ?_, ?_, ?_, ?_⟩
  · simpa [mulR_apply, mulLinQ, mulX0, mulX1, mulX2] using e 0
  · simpa [mulR_apply, mulLinQ, mulX0, mulX1, mulX2] using e 1
  · simpa [mulR_apply, mulLinQ, mulX0, mulX1, mulX2] using e 2
  · simpa [mulR_apply, mulLinQ, mulX0, mulX1, mulX2] using e 3
  · simpa [mulR_apply, mulLinQ, mulX0, mulX1, mulX2] using e 4
  · simpa [mulR_apply, mulLinQ, mulX0, mulX1, mulX2] using e 5
  · simpa [mulR_apply, mulLinQ, mulX0, mulX1, mulX2] using e 6
  · simpa [mulR_apply, mulLinQ, mulX0, mulX1, mulX2] using e 7
  · simpa [mulR_apply, mulLinQ, mulX0, mulX1, mulX2] using e 8
  · simpa [mulR_apply, mulLinQ, mulX0, mulX1, mulX2] using e 9

end Sites

/-! ## Item 21 -/

section Nine

variable {k : Type u} [Field k]
variable {alg : BilinearAlgorithm k 3 2 9 44} {M : BilinearAlgorithm (RatFunc k) 3 2 9 44}

local notation "F" => RatFunc k
local notation "V" => (Fin 44 → RatFunc k)

variable {f : Fin 3 → H M}

variable [CharP k 2]

omit [CharP k 2] in
/-- `ev₃ (ℓ · Q) = 0` when `ev₂ Q` vanishes off the line `ℓ = 0`. -/
theorem ev3_mulLinQ_eq_zero (hA : CaseA alg M) {ℓ : Fin 3 → F} {Q : Fin 6 → H M}
    (hQ : ev2 M Q ∈ KOn (K := F) (sitesOn M ℓ)) : ev3 M (mulLinQ M ℓ Q) = 0 := by
  rw [ev3_mulLinQ]
  funext t
  simp only [Pi.mul_apply, Pi.add_apply, Pi.smul_apply, Pi.one_apply, smul_eq_mul, mul_one,
    Pi.zero_apply]
  by_cases ht : t ∈ sitesOn M ℓ
  · have h := mem_sitesOn.mp ht
    have h0 : aPt M t 0 = 1 := congrFun (decomp_aVec_zero M hA.scaled) t
    simp only [dotProduct, Fin.sum_univ_three] at h
    rw [h0] at h
    have e : ℓ 0 + ℓ 1 * aVec M 1 t + ℓ 2 * aVec M 2 t = 0 := by
      simpa [aPt] using h
    rw [e, zero_mul]
  · rw [(mem_KOn).mp hQ t ht, mul_zero]

/-- **Item 21 (`no_line_support`), G5.** No nonzero vector of `S` is supported on the sites of
one projective line: `S ⊓ K^{sitesOn ℓ} = ⊥` for `ℓ ≠ 0`. All 44 sites count. -/
theorem no_line_support (hA : CaseA alg M) (hf : DiagWitness M f) {ℓ : Fin 3 → F}
    (hℓ : ℓ ≠ 0) : subP1 M (J M) ⊓ KOn (K := F) (sitesOn M ℓ) = ⊥ := by
  rw [eq_bot_iff]
  rintro v ⟨hvS, hvK⟩
  rw [Submodule.mem_bot]
  rw [← (eval_spaces hA).1] at hvS
  obtain ⟨Q, rfl⟩ := hvS
  have hC : mulLinQ M ℓ Q ∈ LinearMap.ker (ev3 M) := ev3_mulLinQ_eq_zero hA hvK
  rw [cubic_kernel_eq hA hf] at hC
  obtain ⟨g, hg⟩ := hC
  obtain ⟨e0, e1, e2, e3, e4, e5, e6, e7, e8, e9⟩ := coords_of_mulR_eq M f hg
  have hli : LinearIndependent F f := witness_linearIndependent hA hf
  obtain ⟨c, -, hc⟩ := formal_line_identity (K := F) (E := H M) (f := f) (l := ℓ) (g := g)
    (Q := Q) hli hℓ e0 e1 e2 e3 e4 e5 e6 e7 e8 e9
  have hQ : Q = c • diagLift f := by
    rw [hc]
    funext i
    fin_cases i <;> simp [diagLift]
  rw [hQ, map_smul, ev2_diagLift hf, smul_zero]

/-- The form used by item 22: a vector of `S` vanishing at every site off the line is zero. -/
theorem eq_zero_of_line_support (hA : CaseA alg M) (hf : DiagWitness M f) {ℓ : Fin 3 → F}
    (hℓ : ℓ ≠ 0) {v : V} (hv : v ∈ subP1 M (J M))
    (hoff : ∀ t, ℓ ⬝ᵥ aPt M t ≠ 0 → v t = 0) : v = 0 := by
  have hK : v ∈ KOn (K := F) (sitesOn M ℓ) := fun t ht => hoff t (fun h => ht (mem_sitesOn.mpr h))
  have h : v ∈ subP1 M (J M) ⊓ KOn (K := F) (sitesOn M ℓ) := ⟨hv, hK⟩
  rw [no_line_support hA hf hℓ, Submodule.mem_bot] at h
  exact h

end Nine

#print axioms lin3_eq_zero
#print axioms eq_zero_of_smul_pair
#print axioms formal_line_identity
#print axioms mem_sitesOn
#print axioms ev3_mulLinQ
#print axioms coords_of_mulR_eq
#print axioms ev3_mulLinQ_eq_zero
#print axioms no_line_support
#print axioms eq_zero_of_line_support

end YangBounds.Rigid
