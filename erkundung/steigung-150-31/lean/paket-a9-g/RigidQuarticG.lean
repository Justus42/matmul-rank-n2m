module

public import YangBounds.RigidQuotF2

@[expose] public section

set_option linter.unusedSimpArgs false

/-! # Profile A for ⟨3,2,9⟩: the binary quartic and the line dichotomy (item 17)

Notation as in packages A–F′: `F = RatFunc k`, `V = rowSpace F ⊆ A ⊗ A ⊗ B₀`, blocks
`X P = P² ⊗ G P` (`Xblk`), and for a site `t ∈ Ω` the raw line `L = ⟨a, b⟩` with
`a = aPt M t`, `b = bPt M t`, normal `n = a × b` and `ν = n^[2]`.

* `OnL t P`: `n ⬝ᵥ P = 0`; `ptsL t`: the block points on `L`; `XL t = ⊕_{P ∈ L} X P`.
* `markPts t`: the block points `P ∈ L` with `ν ∈ G P` (marked points), `marks t` their number.
* `jPts t`: the block points `P ∈ L` with `G P ⊄ F ν` (nonzero image modulo `F ν`), `jL t`.
* `UL t = span {z_t, T z_t, N z_t} = λ (a², a b + b a, b²) ⊗ ν`.

Results, in characteristic two:

* `finrank_XL`, `quartic_cut` (item 17): `dim X_L = m_L + j_L` and
  `dim (U_L ∩ X_L) = dim X_L − min 5 j_L`. A two-dimensional block is marked and has nonzero
  image modulo `F ν` (it is all of `(P^[2])^⊥ ∋ ν`). The rank `min 5 j_L` comes from
  `ψ = (contraction of the last factor with a^[2], with b^[2])`: its kernel on `X_L` is
  `U_L ∩ X_L`, and its image is spanned by `v_P = (t² P², s² P²)` for `P = s a + t b`,
  `P ∈ jPts`, whose coordinates are the five binary quartic monomials. Independence of at most
  five of them is homogeneous interpolation (`binary_vandermonde`), the point at infinity
  `s = 0` included.
* `classify_line` (item 17): if `U_L ≤ X_L`, then `m_L = 3`, `U_L` is spanned by the marked
  vectors `P² ⊗ ν` and `j_L ≤ 5` (regular line), or `dim X_L = 8` and `5 < j_L` (exceptional
  line). -/

noncomputable section

namespace YangBounds.Rigid

open S4BedingterAusschluss K327 Fam Fam3 Module
open Slope Slope.Brent
open Matrix

universe u

local notation "J" => S4BedingterAusschluss.Jspace
local notation "H" => S8.f0N

/-! ## Linear algebra over an arbitrary field -/

section Generic

variable {K : Type u} [Field K]

/-- `T ⊗ g ∈ A ⊗ A ⊗ B₀` for `T ∈ A ⊗ A`. -/
def sym3 (T : Ten2 K) (g : Fin 3 → K) : Ten3 K := fun i j l => T i j * g l

@[simp] theorem sym3_apply (T : Ten2 K) (g : Fin 3 → K) (i j l : Fin 3) :
    sym3 T g i j l = T i j * g l := rfl

theorem pureSq_eq_sym3 (x h : Fin 3 → K) : pureSq x h = sym3 (tens2 x x) h := by
  funext i j l
  simp [pureSq_apply, mul_assoc]

/-- The symmetric product `a b + b a`. -/
def symT (a b : Fin 3 → K) : Ten2 K := tens2 a b + tens2 b a

/-- Contraction of the last factor with `ℓ`. -/
def lastC (ℓ : Fin 3 → K) : Ten3 K →ₗ[K] Ten2 K where
  toFun u := fun i j => ∑ l, u i j l * ℓ l
  map_add' u v := by
    funext i j
    simp [add_mul, Finset.sum_add_distrib]
  map_smul' c u := by
    funext i j
    simp [Finset.mul_sum, mul_assoc]

theorem lastC_apply (ℓ : Fin 3 → K) (u : Ten3 K) (i j : Fin 3) :
    lastC ℓ u i j = ∑ l, u i j l * ℓ l := rfl

theorem lastC_sym3 (ℓ : Fin 3 → K) (T : Ten2 K) (g : Fin 3 → K) :
    lastC ℓ (sym3 T g) = (g ⬝ᵥ ℓ) • T := by
  funext i j
  simp only [lastC_apply, sym3_apply, Pi.smul_apply, smul_eq_mul, dotProduct, Finset.sum_mul,
    Finset.mul_sum]
  refine Finset.sum_congr rfl fun l _ => ?_
  ring

/-- `ψ = (lastC a^[2], lastC b^[2])`. -/
def psiL (a b : Fin 3 → K) : Ten3 K →ₗ[K] Ten2 K × Ten2 K :=
  (lastC (sqVec a)).prod (lastC (sqVec b))

theorem psiL_sym3 (a b : Fin 3 → K) (T : Ten2 K) (g : Fin 3 → K) :
    psiL a b (sym3 T g) = ((g ⬝ᵥ sqVec a) • T, (g ⬝ᵥ sqVec b) • T) := by
  simp [psiL, lastC_sym3]

/-- The bilinear evaluation `T ↦ Σ xᵢ Tᵢⱼ yⱼ`. -/
def bilL (x y : Fin 3 → K) : Ten2 K →ₗ[K] K where
  toFun T := ∑ i, ∑ j, x i * T i j * y j
  map_add' T T' := by
    simp only [Pi.add_apply, mul_add, add_mul, Finset.sum_add_distrib]
  map_smul' c T := by
    simp only [Pi.smul_apply, smul_eq_mul, RingHom.id_apply, Finset.mul_sum]
    refine Finset.sum_congr rfl fun i _ => Finset.sum_congr rfl fun j _ => ?_
    ring

theorem bilL_tens2 (x y a b : Fin 3 → K) : bilL x y (tens2 a b) = (x ⬝ᵥ a) * (b ⬝ᵥ y) := by
  simp only [bilL, LinearMap.coe_mk, AddHom.coe_mk, tens2_apply, dotProduct, Fin.sum_univ_three]
  ring

theorem bilL_symT (x y a b : Fin 3 → K) :
    bilL x y (symT a b) = (x ⬝ᵥ a) * (b ⬝ᵥ y) + (x ⬝ᵥ b) * (a ⬝ᵥ y) := by
  rw [symT, map_add, bilL_tens2, bilL_tens2]

/-- `a², a b + b a, b²` are independent for independent `a`, `b` (any characteristic). -/
theorem sym_indep {a b : Fin 3 → K} (hn : crossProduct a b ≠ 0) {c₁ c₂ c₃ : K}
    (h : c₁ • tens2 a a + c₂ • symT a b + c₃ • tens2 b b = 0) :
    c₁ = 0 ∧ c₂ = 0 ∧ c₃ = 0 := by
  obtain ⟨i, hi⟩ : ∃ i, crossProduct a b i ≠ 0 := by
    by_contra hall
    push Not at hall
    exact hn (funext hall)
  set w : Fin 3 → K := Pi.single i 1
  set d := crossProduct a b ⬝ᵥ w with hd
  have hd0 : d ≠ 0 := by simpa [hd, w] using hi
  set x := crossProduct b w
  set y := crossProduct a w
  have hxa : x ⬝ᵥ a = d := by
    simp only [x, hd, cross_apply, dotProduct, Fin.sum_univ_three]
    simp
    ring
  have hxb : x ⬝ᵥ b = 0 := by
    simp only [x, cross_apply, dotProduct, Fin.sum_univ_three]
    simp
    ring
  have hya : y ⬝ᵥ a = 0 := by
    simp only [y, cross_apply, dotProduct, Fin.sum_univ_three]
    simp
    ring
  have hyb : y ⬝ᵥ b = -d := by
    simp only [y, hd, cross_apply, dotProduct, Fin.sum_univ_three]
    simp
    ring
  have e1 := congrArg (bilL x x) h
  have e2 := congrArg (bilL y y) h
  have e3 := congrArg (bilL x y) h
  simp only [map_add, map_smul, bilL_tens2, bilL_symT, map_zero, smul_eq_mul] at e1 e2 e3
  rw [dotProduct_comm a x, dotProduct_comm b x] at e1
  rw [dotProduct_comm a y, dotProduct_comm b y] at e2 e3
  rw [hxa, hxb] at e1 e3
  rw [hya, hyb] at e2 e3
  have hc₁ : c₁ = 0 := by
    have : c₁ * (d * d) = 0 := by linear_combination e1
    simpa [hd0] using this
  have hc₃ : c₃ = 0 := by
    have : c₃ * (d * d) = 0 := by linear_combination e2
    simpa [hd0] using this
  refine ⟨hc₁, ?_, hc₃⟩
  have : c₂ * (d * d) = 0 := by linear_combination -e3
  simpa [hd0] using this

theorem sqVec_ne_zero {v : Fin 3 → K} (hv : v ≠ 0) : sqVec v ≠ 0 := by
  intro h0
  apply hv
  funext i
  have := congrFun h0 i
  simpa [sqVec] using this

/-- In characteristic two, a vector orthogonal to `a^[2]` and `b^[2]` is a multiple of
`ν = (a × b)^[2]`. -/
theorem eq_smul_sqVec_cross (hTwo : (2 : K) = 0) {a b : Fin 3 → K} (hn : crossProduct a b ≠ 0)
    {g : Fin 3 → K} (h₁ : g ⬝ᵥ sqVec a = 0) (h₂ : g ⬝ᵥ sqVec b = 0) :
    ∃ c : K, g = c • sqVec (crossProduct a b) := by
  rw [sqVec_cross hTwo]
  have hne : crossProduct (sqVec a) (sqVec b) ≠ 0 := by
    rw [← sqVec_cross hTwo]
    exact sqVec_ne_zero hn
  exact eq_smul_cross_of_dot _ _ _ hne (by rwa [dotProduct_comm]) (by rwa [dotProduct_comm])

/-- `ν ⬝ᵥ x^[2] = (n ⬝ᵥ x)²` in characteristic two. -/
theorem sqVec_dot_sqVec (hTwo : (2 : K) = 0) (n x : Fin 3 → K) :
    sqVec n ⬝ᵥ sqVec x = (n ⬝ᵥ x) * (n ⬝ᵥ x) := by
  simp only [sqVec, dotProduct, Fin.sum_univ_three, Pi.mul_apply]
  linear_combination (-(n 0 * x 0 * n 1 * x 1) - n 0 * x 0 * n 2 * x 2 - n 1 * x 1 * n 2 * x 2)
    * hTwo

theorem dotL_surjective {v : Fin 3 → K} (hv : v ≠ 0) : Function.Surjective (dotL v) := by
  obtain ⟨i, hi⟩ : ∃ i, v i ≠ 0 := by
    by_contra hall
    push Not at hall
    exact hv (funext hall)
  intro c
  refine ⟨(c / v i) • Pi.single i 1, ?_⟩
  simp [dotL, dotProduct_smul, dotProduct_single, hi]

theorem finrank_ker_dotL' {v : Fin 3 → K} (hv : v ≠ 0) :
    finrank K (LinearMap.ker (dotL v)) = 2 := by
  have h := LinearMap.finrank_range_add_finrank_ker (dotL v)
  rw [LinearMap.range_eq_top.mpr (dotL_surjective hv), finrank_top, Module.finrank_self,
    Module.finrank_fin_fun] at h
  omega

/-- A point on the line `⟨a, b⟩` is a combination of `a` and `b`. -/
theorem exists_coords {a b P : Fin 3 → K} (hn : crossProduct a b ≠ 0)
    (hP : crossProduct a b ⬝ᵥ P = 0) : ∃ s t : K, P = s • a + t • b := by
  have hli : LinearIndependent K ![a, b] := crossProduct_ne_zero_iff_linearIndependent.mp hn
  have hle : Submodule.span K (Set.range ![a, b]) ≤ LinearMap.ker (dotL (crossProduct a b)) := by
    rw [Submodule.span_le]
    rintro _ ⟨i, rfl⟩
    fin_cases i
    · change crossProduct a b ⬝ᵥ a = 0
      rw [dotProduct_comm]
      exact dot_self_cross a b
    · change crossProduct a b ⬝ᵥ b = 0
      rw [dotProduct_comm]
      exact dot_cross_self a b
  have heq := Submodule.eq_of_le_of_finrank_eq hle (by
    rw [finrank_span_eq_card hli, finrank_ker_dotL' hn, Fintype.card_fin])
  have hmem : P ∈ Submodule.span K (Set.range ![a, b]) := by
    rw [heq]
    exact hP
  obtain ⟨c, hc⟩ := (Submodule.mem_span_range_iff_exists_fun (R := K)).mp hmem
  refine ⟨c 0, c 1, ?_⟩
  rw [← hc, Fin.sum_univ_two]
  rfl

theorem sqVec_comb (hTwo : (2 : K) = 0) (s t : K) (a b : Fin 3 → K) :
    sqVec (s • a + t • b) = (s * s) • sqVec a + (t * t) • sqVec b := by
  funext i
  simp only [sqVec, Pi.mul_apply, Pi.add_apply, Pi.smul_apply, smul_eq_mul]
  linear_combination (s * t * a i * b i) * hTwo

theorem tens2_comb (s t : K) (a b : Fin 3 → K) :
    tens2 (s • a + t • b) (s • a + t • b) =
      (s * s) • tens2 a a + (s * t) • symT a b + (t * t) • tens2 b b := by
  funext i j
  simp only [symT, tens2_apply, Pi.add_apply, Pi.smul_apply, smul_eq_mul]
  ring

/-- In characteristic two, `s² ℓ₁ + t² ℓ₂ = 0` with `(s, t) ≠ 0` forces
`(ℓ₁, ℓ₂) = c (t², s²)`. -/
theorem exists_quartic_coeff (hTwo : (2 : K) = 0) {s t ℓ₁ ℓ₂ : K} (hst : s ≠ 0 ∨ t ≠ 0)
    (h : s * s * ℓ₁ + t * t * ℓ₂ = 0) : ∃ c : K, ℓ₁ = c * (t * t) ∧ ℓ₂ = c * (s * s) := by
  rcases hst with hs | ht
  · refine ⟨ℓ₂ / (s * s), ?_, ?_⟩
    · have hss : s * s ≠ 0 := mul_ne_zero hs hs
      field_simp
      linear_combination h + (- (t * t * ℓ₂)) * hTwo
    · field_simp
  · refine ⟨ℓ₁ / (t * t), ?_, ?_⟩
    · field_simp
    · by_cases hs : s = 0
      · subst hs
        have htt : t * t ≠ 0 := mul_ne_zero ht ht
        have : ℓ₂ = 0 := by
          have h' : t * t * ℓ₂ = 0 := by simpa using h
          exact (mul_eq_zero.mp h').resolve_left htt
        simp [this]
      · have htt : t * t ≠ 0 := mul_ne_zero ht ht
        field_simp
        linear_combination (-h) + (s * s * ℓ₁ + ℓ₂ * t ^ 2 - s ^ 2 * ℓ₁) * hTwo

/-- **Homogeneous interpolation.** For at most `d + 1` pairwise non-proportional nonzero points
`(s p, t p)`, the vectors of the binary monomials `s^k t^(d-k)` are independent. -/
theorem binary_vandermonde {ι : Type*} [DecidableEq ι] (s t : ι → K) :
    ∀ (S : Finset ι), (∀ p ∈ S, s p ≠ 0 ∨ t p ≠ 0) →
      (∀ p ∈ S, ∀ q ∈ S, p ≠ q → s p * t q ≠ s q * t p) →
      ∀ (d : ℕ), S.card ≤ d + 1 → ∀ γ : ι → K,
        (∀ k ≤ d, ∑ p ∈ S, γ p * (s p ^ k * t p ^ (d - k)) = 0) → ∀ p ∈ S, γ p = 0 := by
  intro S
  induction S using Finset.induction_on with
  | empty => intro _ _ _ _ _ _ p hp; simp at hp
  | @insert q S hq ih =>
    intro hnz hdist d hcard γ hγ
    have hS : ∀ p ∈ S, γ p = 0 := by
      rcases d with _ | e
      · -- `S` is empty
        have : S.card = 0 := by rw [Finset.card_insert_of_notMem hq] at hcard; omega
        rw [Finset.card_eq_zero] at this
        subst this
        simp
      · set γ' : ι → K := fun p => γ p * (t q * s p - s q * t p) with hγ'
        have hγ'S : ∀ k ≤ e, ∑ p ∈ S, γ' p * (s p ^ k * t p ^ (e - k)) = 0 := by
          intro k hk
          have hk1 := hγ (k + 1) (by omega)
          have hk0 := hγ k (by omega)
          rw [Finset.sum_insert hq] at hk1 hk0
          have e1 : e + 1 - (k + 1) = e - k := by omega
          have e0 : e + 1 - k = e - k + 1 := by omega
          rw [e1] at hk1
          rw [e0] at hk0
          have hsplit : ∑ p ∈ S, γ' p * (s p ^ k * t p ^ (e - k)) =
              t q * ∑ p ∈ S, γ p * (s p ^ (k + 1) * t p ^ (e - k)) -
                s q * ∑ p ∈ S, γ p * (s p ^ k * t p ^ (e - k + 1)) := by
            rw [Finset.mul_sum, Finset.mul_sum, ← Finset.sum_sub_distrib]
            refine Finset.sum_congr rfl fun p _ => ?_
            simp only [hγ']
            ring
          rw [hsplit]
          linear_combination t q * hk1 - s q * hk0
        have hcard' : S.card ≤ e + 1 := by
          rw [Finset.card_insert_of_notMem hq] at hcard
          omega
        have h0 := ih (fun p hp => hnz p (Finset.mem_insert_of_mem hp))
          (fun p hp p' hp' hne => hdist p (Finset.mem_insert_of_mem hp) p'
            (Finset.mem_insert_of_mem hp') hne) e hcard' γ' hγ'S
        intro p hp
        have hpq : p ≠ q := fun e => hq (e ▸ hp)
        have hfac : t q * s p - s q * t p ≠ 0 := by
          intro h0
          apply hdist p (Finset.mem_insert_of_mem hp) q (Finset.mem_insert_self q S) hpq
          linear_combination h0
        exact (mul_eq_zero.mp (h0 p hp)).resolve_right hfac
    have hq0 : γ q = 0 := by
      have hred : ∀ k ≤ d, γ q * (s q ^ k * t q ^ (d - k)) = 0 := by
        intro k hk
        have := hγ k hk
        rw [Finset.sum_insert hq, Finset.sum_eq_zero fun p hp => by rw [hS p hp, zero_mul],
          add_zero] at this
        exact this
      rcases hnz q (Finset.mem_insert_self q S) with hs | ht
      · have := hred d le_rfl
        simp only [Nat.sub_self, pow_zero, mul_one] at this
        exact (mul_eq_zero.mp this).resolve_right (pow_ne_zero _ hs)
      · have := hred 0 (Nat.zero_le _)
        simp only [pow_zero, one_mul, Nat.sub_zero] at this
        exact (mul_eq_zero.mp this).resolve_right (pow_ne_zero _ ht)
    intro p hp
    rcases Finset.mem_insert.mp hp with rfl | hp
    · exact hq0
    · exact hS p hp

/-- The dimension of an independent finite supremum is the sum of the dimensions. -/
theorem finrank_biSup_eq_sum {ι E : Type*} [DecidableEq ι] [AddCommGroup E] [Module K E]
    [FiniteDimensional K E] {X : ι → Submodule K E} (hX : iSupIndep X) (s : Finset ι) :
    finrank K (⨆ i ∈ s, X i : Submodule K E) = ∑ i ∈ s, finrank K (X i) := by
  induction s using Finset.induction_on with
  | empty => simp
  | @insert a s ha ih =>
    rw [Finset.sum_insert ha, ← ih]
    have hsup : (⨆ i ∈ insert a s, X i : Submodule K E) = X a ⊔ ⨆ i ∈ s, X i := by
      rw [Finset.iSup_insert]
    have hdisj : Disjoint (X a) (⨆ i ∈ s, X i) := by
      have := hX.disjoint_biSup (y := (s : Set ι)) (x := a) (by simpa using ha)
      simpa using this
    rw [hsup, ← Submodule.finrank_sup_add_finrank_inf_eq, hdisj.eq_bot, finrank_bot, add_zero]

/-- Rank–nullity on a subspace: `dim (X ∩ ker ψ) + dim ψ(X) = dim X`. -/
theorem finrank_inf_ker_add_map {E W : Type*} [AddCommGroup E] [Module K E]
    [FiniteDimensional K E] [AddCommGroup W] [Module K W] (X : Submodule K E) (ψ : E →ₗ[K] W) :
    finrank K ↥(X ⊓ LinearMap.ker ψ) + finrank K (X.map ψ) = finrank K X := by
  have h := LinearMap.finrank_range_add_finrank_ker (ψ.domRestrict X)
  rw [LinearMap.range_domRestrict, LinearMap.ker_domRestrict] at h
  rw [← Submodule.map_comap_subtype, Submodule.finrank_map_subtype_eq, ← h, add_comm]

end Generic

/-! ## The quartic image -/

section Quartic

variable {K : Type u} [Field K]

/-- `Φ (g₀, g₁, g₂) = a² ⊗ g₀ + (a b + b a) ⊗ g₁ + b² ⊗ g₂`. -/
def phiLin (a b : Fin 3 → K) : (Fin 3 → Fin 3 → K) →ₗ[K] Ten3 K where
  toFun g := sym3 (tens2 a a) (g 0) + sym3 (symT a b) (g 1) + sym3 (tens2 b b) (g 2)
  map_add' g g' := by
    funext i j l
    simp only [sym3_apply, Pi.add_apply]
    ring
  map_smul' c g := by
    funext i j l
    simp only [sym3_apply, Pi.add_apply, Pi.smul_apply, smul_eq_mul, RingHom.id_apply]
    ring

theorem phiLin_apply (a b : Fin 3 → K) (g : Fin 3 → Fin 3 → K) :
    phiLin a b g = sym3 (tens2 a a) (g 0) + sym3 (symT a b) (g 1) + sym3 (tens2 b b) (g 2) :=
  rfl

theorem psiL_phiLin (a b : Fin 3 → K) (g : Fin 3 → Fin 3 → K) :
    psiL a b (phiLin a b g) =
      ((g 0 ⬝ᵥ sqVec a) • tens2 a a + (g 1 ⬝ᵥ sqVec a) • symT a b + (g 2 ⬝ᵥ sqVec a) • tens2 b b,
        (g 0 ⬝ᵥ sqVec b) • tens2 a a + (g 1 ⬝ᵥ sqVec b) • symT a b +
          (g 2 ⬝ᵥ sqVec b) • tens2 b b) := by
  rw [phiLin_apply, map_add, map_add, psiL_sym3, psiL_sym3, psiL_sym3]
  rfl

theorem pureSq_comb (s t : K) (a b g : Fin 3 → K) :
    pureSq (s • a + t • b) g = phiLin a b ![(s * s) • g, (s * t) • g, (t * t) • g] := by
  funext i j l
  simp [pureSq_apply, phiLin_apply, sym3_apply, symT, tens2_apply]
  ring

/-- The kernel of `ψ` on the image of `Φ` is `Φ (F ν)³`. -/
theorem phiLin_ker (hTwo : (2 : K) = 0) {a b : Fin 3 → K} (hn : crossProduct a b ≠ 0)
    {g : Fin 3 → Fin 3 → K} (h : psiL a b (phiLin a b g) = 0) :
    ∃ c : Fin 3 → K, phiLin a b g =
      c 0 • sym3 (tens2 a a) (sqVec (crossProduct a b)) +
      c 1 • sym3 (symT a b) (sqVec (crossProduct a b)) +
      c 2 • sym3 (tens2 b b) (sqVec (crossProduct a b)) := by
  rw [psiL_phiLin, Prod.mk_eq_zero] at h
  obtain ⟨a0, a1, a2⟩ := sym_indep hn h.1
  obtain ⟨b0, b1, b2⟩ := sym_indep hn h.2
  obtain ⟨c0, e0⟩ := eq_smul_sqVec_cross hTwo hn a0 b0
  obtain ⟨c1, e1⟩ := eq_smul_sqVec_cross hTwo hn a1 b1
  obtain ⟨c2, e2⟩ := eq_smul_sqVec_cross hTwo hn a2 b2
  refine ⟨![c0, c1, c2], ?_⟩
  rw [phiLin_apply, e0, e1, e2]
  funext i j l
  simp [sym3_apply]
  ring

/-- On the trace zero part: `g₀ ⬝ᵥ a^[2] = g₂ ⬝ᵥ b^[2]`. -/
theorem trace_phiLin (hTwo : (2 : K) = 0) (a b : Fin 3 → K) (g : Fin 3 → Fin 3 → K)
    (h : phiLin a b g 0 0 0 + phiLin a b g 1 1 1 + phiLin a b g 2 2 2 = 0) :
    g 0 ⬝ᵥ sqVec a = g 2 ⬝ᵥ sqVec b := by
  simp only [phiLin_apply, Pi.add_apply, sym3_apply, symT, tens2_apply] at h
  simp only [dotProduct, sqVec, Pi.mul_apply, Fin.sum_univ_three]
  linear_combination h + (-(a 0 * b 0 * g 1 0) - a 1 * b 1 * g 1 1 - a 2 * b 2 * g 1 2 -
    g 2 0 * (b 0 * b 0) - g 2 1 * (b 1 * b 1) - g 2 2 * (b 2 * b 2)) * hTwo

/-- The five fixed vectors containing `ψ` of the trace zero part of `Φ`. -/
def fiveVec (a b : Fin 3 → K) : Fin 5 → Ten2 K × Ten2 K :=
  ![(tens2 a a, tens2 b b), (symT a b, 0), (tens2 b b, 0), (0, tens2 a a), (0, symT a b)]

theorem psiL_mem_five (hTwo : (2 : K) = 0) (a b : Fin 3 → K) (g : Fin 3 → Fin 3 → K)
    (h : phiLin a b g 0 0 0 + phiLin a b g 1 1 1 + phiLin a b g 2 2 2 = 0) :
    psiL a b (phiLin a b g) ∈ Submodule.span K (Set.range (fiveVec a b)) := by
  have ht := trace_phiLin hTwo a b g h
  have key : psiL a b (phiLin a b g) =
      (g 0 ⬝ᵥ sqVec a) • fiveVec a b 0 + (g 1 ⬝ᵥ sqVec a) • fiveVec a b 1 +
        (g 2 ⬝ᵥ sqVec a) • fiveVec a b 2 + (g 0 ⬝ᵥ sqVec b) • fiveVec a b 3 +
        (g 1 ⬝ᵥ sqVec b) • fiveVec a b 4 := by
    rw [psiL_phiLin, ← ht]
    simp only [fiveVec, Matrix.cons_val_zero, Matrix.cons_val_one, Matrix.cons_val_two,
      Matrix.cons_val_three, Matrix.cons_val_four]
    refine Prod.ext ?_ ?_ <;> simp
    abel
  rw [key]
  have m : ∀ i, fiveVec a b i ∈ Submodule.span K (Set.range (fiveVec a b)) := fun i =>
    Submodule.subset_span ⟨i, rfl⟩
  exact add_mem (add_mem (add_mem (add_mem (Submodule.smul_mem _ _ (m 0))
    (Submodule.smul_mem _ _ (m 1))) (Submodule.smul_mem _ _ (m 2)))
    (Submodule.smul_mem _ _ (m 3))) (Submodule.smul_mem _ _ (m 4))

/-- `v(s, t) = (t² T, s² T)` with `T = (s a + t b)²`. -/
def vq (a b : Fin 3 → K) (s t : K) : Ten2 K × Ten2 K :=
  ((t * t) • tens2 (s • a + t • b) (s • a + t • b), (s * s) • tens2 (s • a + t • b) (s • a + t • b))

/-- `ψ (P² ⊗ g) = c · v(s, t)` for `g ⊥ P^[2]`, `P = s a + t b ≠ 0`; `c = 0` only if
`g ∈ F ν`. -/
theorem psiL_pureSq (hTwo : (2 : K) = 0) {a b : Fin 3 → K} {s t : K} (hst : s ≠ 0 ∨ t ≠ 0)
    {g : Fin 3 → K} (hg : sqVec (s • a + t • b) ⬝ᵥ g = 0) :
    ∃ c : K, psiL a b (pureSq (s • a + t • b) g) = c • vq a b s t ∧
      (c = 0 → g ⬝ᵥ sqVec a = 0 ∧ g ⬝ᵥ sqVec b = 0) := by
  rw [sqVec_comb hTwo, add_dotProduct, smul_dotProduct, smul_dotProduct, smul_eq_mul,
    smul_eq_mul, dotProduct_comm (sqVec a), dotProduct_comm (sqVec b)] at hg
  obtain ⟨c, h1, h2⟩ := exists_quartic_coeff hTwo hst hg
  refine ⟨c, ?_, fun hc => ⟨by rw [h1, hc, zero_mul], by rw [h2, hc, zero_mul]⟩⟩
  rw [pureSq_eq_sym3, psiL_sym3, h1, h2, vq, Prod.smul_mk, smul_smul, smul_smul]

theorem sum_vq {ι : Type*} (S : Finset ι) (γ s t : ι → K) (a b : Fin 3 → K) :
    ∑ p ∈ S, γ p • vq a b (s p) (t p) =
      ((∑ p ∈ S, γ p * (s p ^ 2 * t p ^ 2)) • tens2 a a +
          (∑ p ∈ S, γ p * (s p ^ 1 * t p ^ 3)) • symT a b +
          (∑ p ∈ S, γ p * (s p ^ 0 * t p ^ 4)) • tens2 b b,
        (∑ p ∈ S, γ p * (s p ^ 4 * t p ^ 0)) • tens2 a a +
          (∑ p ∈ S, γ p * (s p ^ 3 * t p ^ 1)) • symT a b +
          (∑ p ∈ S, γ p * (s p ^ 2 * t p ^ 2)) • tens2 b b) := by
  refine Prod.ext ?_ ?_
  · funext i j
    simp only [Prod.fst_sum, Finset.sum_apply, vq, Prod.smul_mk, Pi.add_apply, Pi.smul_apply,
      smul_eq_mul, Finset.sum_mul, ← Finset.sum_add_distrib, symT, tens2_apply]
    refine Finset.sum_congr rfl fun p _ => ?_
    ring
  · funext i j
    simp only [Prod.snd_sum, Finset.sum_apply, vq, Prod.smul_mk, Pi.add_apply, Pi.smul_apply,
      smul_eq_mul, Finset.sum_mul, ← Finset.sum_add_distrib, symT, tens2_apply]
    refine Finset.sum_congr rfl fun p _ => ?_
    ring

/-- **Independence of at most five quartic vectors.** -/
theorem vq_indep {ι : Type*} [DecidableEq ι] {a b : Fin 3 → K} (hn : crossProduct a b ≠ 0)
    (S : Finset ι) (hS : S.card ≤ 5) (s t : ι → K) (hnz : ∀ p ∈ S, s p ≠ 0 ∨ t p ≠ 0)
    (hdist : ∀ p ∈ S, ∀ q ∈ S, p ≠ q → s p * t q ≠ s q * t p) (γ : ι → K)
    (h : ∑ p ∈ S, γ p • vq a b (s p) (t p) = 0) : ∀ p ∈ S, γ p = 0 := by
  rw [sum_vq, Prod.mk_eq_zero] at h
  obtain ⟨e22, e13, e04⟩ := sym_indep hn h.1
  obtain ⟨e40, e31, -⟩ := sym_indep hn h.2
  refine binary_vandermonde s t S hnz hdist 4 hS γ fun k hk => ?_
  interval_cases k
  · exact e04
  · exact e13
  · exact e22
  · exact e31
  · exact e40

end Quartic

/-! ## Lines of ⟨3,2,9⟩ -/

section Nine

variable {k : Type u} [Field k]
variable {alg : BilinearAlgorithm k 3 2 9 44} {M : BilinearAlgorithm (RatFunc k) 3 2 9 44}

local notation "F" => RatFunc k
local notation "V" => (Fin 44 → RatFunc k)

variable {f : Fin 3 → H M}

/-- `P` lies on the raw line of the site `t`: `n_t ⬝ᵥ P = 0`. -/
def OnL (M : BilinearAlgorithm (RatFunc k) 3 2 9 44) (t : Fin 44) (P : Fin 3 → F) : Prop :=
  normal M t ⬝ᵥ P = 0

open Classical in
/-- The block points on the raw line of `t`. -/
def ptsL (M : BilinearAlgorithm (RatFunc k) 3 2 9 44) (t : Fin 44) : Finset (Fin 3 → F) :=
  (Ypts M).filter (OnL M t)

theorem mem_ptsL {t : Fin 44} {P : Fin 3 → F} : P ∈ ptsL M t ↔ P ∈ Ypts M ∧ OnL M t P := by
  classical
  simp [ptsL]

/-- `X_L = ⊕_{P ∈ L} X P`. -/
def XL (M : BilinearAlgorithm (RatFunc k) 3 2 9 44) (f : Fin 3 → H M) (t : Fin 44) :
    Submodule F (rowSpace F) :=
  ⨆ P ∈ ptsL M t, Xblk M f P

open Classical in
/-- The marked points of the line of `t`: `ν_t ∈ G P`. -/
def markPts (M : BilinearAlgorithm (RatFunc k) 3 2 9 44) (f : Fin 3 → H M) (t : Fin 44) :
    Finset (Fin 3 → F) :=
  (ptsL M t).filter fun P => sqVec (normal M t) ∈ Gsp M f P

/-- `m_L`. -/
def marks (M : BilinearAlgorithm (RatFunc k) 3 2 9 44) (f : Fin 3 → H M) (t : Fin 44) : ℕ :=
  (markPts M f t).card

open Classical in
/-- The block points of the line of `t` with nonzero image modulo `F ν_t`: `G P ⊄ F ν_t`. -/
def jPts (M : BilinearAlgorithm (RatFunc k) 3 2 9 44) (f : Fin 3 → H M) (t : Fin 44) :
    Finset (Fin 3 → F) :=
  (ptsL M t).filter fun P => ¬ Gsp M f P ≤ F ∙ sqVec (normal M t)

/-- `j_L`. -/
def jL (M : BilinearAlgorithm (RatFunc k) 3 2 9 44) (f : Fin 3 → H M) (t : Fin 44) : ℕ :=
  (jPts M f t).card

/-- The row `z_t` as an element of `V`. -/
def zRow (hf : DiagWitness M f) (t : Fin 44) : rowSpace F := ⟨rowZ M f t, rowZ_mem hf t⟩

/-- The span of the marked vectors `P² ⊗ ν_t`, `P ∈ markPts t`. -/
def markSpan (M : BilinearAlgorithm (RatFunc k) 3 2 9 44) (f : Fin 3 → H M) (t : Fin 44) :
    Submodule F (rowSpace F) :=
  Submodule.span F {x | ∃ P ∈ markPts M f t, (x : Ten3 F) = pureSq P (sqVec (normal M t))}

theorem markPts_subset (t : Fin 44) : markPts M f t ⊆ ptsL M t := by
  classical
  intro P hP
  simp only [markPts, Finset.mem_filter] at hP
  exact hP.1

theorem jPts_subset (t : Fin 44) : jPts M f t ⊆ ptsL M t := by
  classical
  intro P hP
  simp only [jPts, Finset.mem_filter] at hP
  exact hP.1

theorem mem_markPts {t : Fin 44} {P : Fin 3 → F} :
    P ∈ markPts M f t ↔ P ∈ ptsL M t ∧ sqVec (normal M t) ∈ Gsp M f P := by
  classical
  simp [markPts]

theorem mem_jPts {t : Fin 44} {P : Fin 3 → F} :
    P ∈ jPts M f t ↔ P ∈ ptsL M t ∧ ¬ Gsp M f P ≤ F ∙ sqVec (normal M t) := by
  classical
  simp [jPts]

/-- Off `Y` there is no block. -/
theorem Xblk_eq_bot {P : Fin 3 → F} (hP : P ∉ Ypts M) : Xblk M f P = ⊥ := by
  rw [eq_bot_iff]
  intro x hx
  have hx' : (x : Ten3 F) ∈ Xsp M f P := hx
  rw [Xsp_eq_span] at hx'
  have hempty : (fiberY M P : Set (Fin 44)) = ∅ := by
    ext s
    simp only [Finset.mem_coe, Set.mem_empty_iff_false, iff_false]
    intro hs
    exact hP ((mem_Ypts M).mpr ⟨s, ((mem_fiberY M).mp hs).1, ((mem_fiberY M).mp hs).2⟩)
  rw [hempty, Set.image_empty, Submodule.span_empty, Submodule.mem_bot] at hx'
  rw [Submodule.mem_bot]
  exact Subtype.ext hx'

theorem sqTens_injective {P : Fin 3 → F} (hP : P 0 = 1) : Function.Injective (sqTens P) := by
  rw [← LinearMap.ker_eq_bot, Submodule.eq_bot_iff]
  intro h hh
  rw [LinearMap.mem_ker, sqTens_apply] at hh
  funext l
  have := congrFun (congrFun (congrFun hh 0) 0) l
  simpa [pureSq_apply, hP] using this

theorem finrank_Xblk (hf : DiagWitness M f) {P : Fin 3 → F} (hP : P 0 = 1) :
    finrank F (Xblk M f P) = finrank F (Gsp M f P) := by
  rw [Xblk, LinearEquiv.finrank_eq (Submodule.comapSubtypeEquivOfLe (Xsp_le hf P)), Xsp]
  exact (LinearEquiv.finrank_eq
    (Submodule.equivMapOfInjective _ (sqTens_injective hP) (Gsp M f P))).symm

theorem Xblk_le_XL {t : Fin 44} {P : Fin 3 → F} (hP : P ∈ ptsL M t) :
    Xblk M f P ≤ XL M f t := by
  intro x hx
  exact (Submodule.mem_iSup_of_mem P (Submodule.mem_iSup_of_mem hP hx))

section CharTwo

variable [CharP k 2]

/-- `U_L = span {z, T z, N z}`. -/
def UL (hA : CaseA alg M) (hf : DiagWitness M f) (t : Fin 44) : Submodule F (rowSpace F) :=
  Submodule.span F {zRow hf t, rowT hA hf (zRow hf t), rowN hA hf (zRow hf t)}

/-- The blocks are independent, as a family over all of `F³`. -/
theorem iSupIndep_Xblk' (hA : CaseA alg M) (hf : DiagWitness M f) :
    iSupIndep fun P : Fin 3 → F => Xblk M f P := by
  classical
  rw [iSupIndep_def]
  intro P
  by_cases hP : P ∈ Ypts M
  swap
  · rw [Xblk_eq_bot hP]
    exact disjoint_bot_left
  rw [Submodule.disjoint_def]
  intro x hx hx'
  rw [← Module.forall_dual_apply_eq_zero_iff F x]
  intro φ
  obtain ⟨ψ, hψ⟩ := exists_fiber_functional hA hf φ (Ypts_zero hA.scaled hP)
  have h1 : φ x = ψ x := by
    refine dual_eq_on_Xblk hf P φ ψ (fun s hs => ?_) x hx
    obtain ⟨hsY, hsP⟩ := (mem_fiberY M).mp hs
    rw [hψ s hsY, ite_eq_left hsP]
  have h2 : (⨆ (j : Fin 3 → F) (_ : j ≠ P), Xblk M f j) ≤ LinearMap.ker ψ := by
    refine iSup₂_le fun j hj y hy => ?_
    rw [LinearMap.mem_ker]
    refine (dual_eq_on_Xblk hf j ψ 0 (fun s hs => ?_) y hy).trans rfl
    obtain ⟨hsY, hsj⟩ := (mem_fiberY M).mp hs
    rw [hψ s hsY, ite_eq_right, LinearMap.zero_apply]
    intro hsP
    exact hj (hsj.symm.trans hsP)
  rw [h1]
  exact h2 hx'

/-- `ν_t ⊥ P^[2]` for `P` on the line of `t`. -/
theorem sqVec_P_dot_nu {t : Fin 44} {P : Fin 3 → F} (hP : OnL M t P) :
    sqVec P ⬝ᵥ sqVec (normal M t) = 0 := by
  rw [dotProduct_comm, sqVec_dot_sqVec two_eq_zero_ratFunc, hP, mul_zero]

omit [CharP k 2] in
theorem normal_eq_cross (t : Fin 44) : normal M t = crossProduct (aPt M t) (bPt M t) := rfl

open Classical in
/-- The per-point count: `dim G P = [ν ∈ G P] + [G P ⊄ F ν]` for a block point on the line. -/
theorem finrank_Gsp_eq (hA : CaseA alg M) (hf : DiagWitness M f) {t : Fin 44} (ht : t ∈ Om M)
    {P : Fin 3 → F} (hP : P ∈ ptsL M t) :
    finrank F (Gsp M f P) = (if sqVec (normal M t) ∈ Gsp M f P then 1 else 0) +
      (if ¬ Gsp M f P ≤ F ∙ sqVec (normal M t) then 1 else 0) := by
  obtain ⟨hY, hon⟩ := mem_ptsL.mp hP
  obtain ⟨hperp, h1, h2⟩ := Gsp_props hA hf hY
  set ν := sqVec (normal M t)
  have hν : ν ≠ 0 := sqVec_ne_zero (normal_ne_zero M hA.scaled ht)
  have hfν : finrank F (F ∙ ν) = 1 := finrank_span_singleton hν
  have hP0 : P 0 = 1 := Ypts_zero hA.scaled hY
  have hsq0 : sqVec P ≠ 0 := by
    intro h0
    have := congrFun h0 0
    simp [sqVec, hP0] at this
  have hle : Gsp M f P ≤ LinearMap.ker (dotL (sqVec P)) := fun g hg => hperp g hg
  have hνker : ν ∈ LinearMap.ker (dotL (sqVec P)) := sqVec_P_dot_nu hon
  rcases Nat.lt_or_ge (finrank F (Gsp M f P)) 2 with hlt | hge
  · have h1' : finrank F (Gsp M f P) = 1 := by omega
    by_cases hmem : ν ∈ Gsp M f P
    · have hspan : (F ∙ ν) ≤ Gsp M f P := (Submodule.span_singleton_le_iff_mem _ _).mpr hmem
      have heq := Submodule.eq_of_le_of_finrank_eq hspan (by rw [hfν, h1'])
      simp only [hmem, heq.ge, not_true_eq_false, ite_true, ite_false, h1']
    · have hnle : ¬ Gsp M f P ≤ F ∙ ν := by
        intro hle'
        have heq := Submodule.eq_of_le_of_finrank_eq hle' (by rw [hfν, h1'])
        exact hmem (heq ▸ Submodule.mem_span_singleton_self ν)
      simp only [hmem, hnle, not_false_eq_true, ite_true, ite_false, h1']
  · have h2' : finrank F (Gsp M f P) = 2 := by omega
    have heq := Submodule.eq_of_le_of_finrank_eq hle (by rw [h2', finrank_ker_dotL' hsq0])
    have hmem : ν ∈ Gsp M f P := heq ▸ hνker
    have hnle : ¬ Gsp M f P ≤ F ∙ ν := by
      intro hle'
      have := Submodule.finrank_mono hle'
      omega
    simp only [hmem, hnle, not_false_eq_true, ite_true, h2']

theorem finrank_XL_eq_sum (hA : CaseA alg M) (hf : DiagWitness M f) (t : Fin 44) :
    finrank F (XL M f t) = ∑ P ∈ ptsL M t, finrank F (Gsp M f P) := by
  classical
  rw [XL, finrank_biSup_eq_sum (iSupIndep_Xblk' hA hf)]
  refine Finset.sum_congr rfl fun P hP => ?_
  exact finrank_Xblk hf (Ypts_zero hA.scaled (mem_ptsL.mp hP).1)

/-- **Item 17, first half (C9):** `dim X_L = m_L + j_L`. -/
theorem finrank_XL (hA : CaseA alg M) (hf : DiagWitness M f) {t : Fin 44} (ht : t ∈ Om M) :
    finrank F (XL M f t) = marks M f t + jL M f t := by
  classical
  rw [finrank_XL_eq_sum hA hf, Finset.sum_congr rfl fun P hP => finrank_Gsp_eq hA hf ht hP,
    Finset.sum_add_distrib, marks, jL, markPts, jPts, Finset.card_filter, Finset.card_filter]

end CharTwo

/-! ### The map `ψ` on a line -/

/-- `ψ_t` on `V`: contraction of the last factor with `a_t^[2]` and with `b_t^[2]`. -/
def psiRow (M : BilinearAlgorithm (RatFunc k) 3 2 9 44) (t : Fin 44) :
    rowSpace F →ₗ[F] Ten2 F × Ten2 F :=
  (psiL (aPt M t) (bPt M t)).comp (rowSpace F).subtype

theorem psiRow_apply (t : Fin 44) (x : rowSpace F) :
    psiRow M t x = psiL (aPt M t) (bPt M t) (x : Ten3 F) := rfl

open Classical in
/-- Coordinates `P = s a + t b` on the line, chosen. -/
def crd (M : BilinearAlgorithm (RatFunc k) 3 2 9 44) (t : Fin 44) (P : Fin 3 → F) : F × F :=
  if h : ∃ st : F × F, P = st.1 • aPt M t + st.2 • bPt M t then h.choose else 0

theorem crd_spec {t : Fin 44} {P : Fin 3 → F} (h : ∃ s t' : F, P = s • aPt M t + t' • bPt M t) :
    P = (crd M t P).1 • aPt M t + (crd M t P).2 • bPt M t := by
  have h' : ∃ st : F × F, P = st.1 • aPt M t + st.2 • bPt M t := by
    obtain ⟨s, t', e⟩ := h
    exact ⟨(s, t'), e⟩
  simp only [crd, h', ↓reduceDIte]
  exact h'.choose_spec

/-- The quartic vector `v_P` of a point of the line. -/
def vP (M : BilinearAlgorithm (RatFunc k) 3 2 9 44) (t : Fin 44) (P : Fin 3 → F) :
    Ten2 F × Ten2 F :=
  vq (aPt M t) (bPt M t) (crd M t P).1 (crd M t P).2

theorem zRow_coe (hf : DiagWitness M f) {t : Fin 44} (ht : t ∈ Om M) :
    (zRow hf t : Ten3 F) = lam hf t • sym3 (tens2 (aPt M t) (aPt M t)) (sqVec (normal M t)) := by
  rw [zRow, Submodule.coe_mk, rowZ_omega hf ht, pureSq_eq_sym3]

section CharTwo

variable [CharP k 2]

omit [CharP k 2] in
theorem normal_ne_zero' (hA : CaseA alg M) {t : Fin 44} (ht : t ∈ Om M) :
    crossProduct (aPt M t) (bPt M t) ≠ 0 :=
  normal_ne_zero M hA.scaled ht

theorem rowT_zRow_coe (hA : CaseA alg M) (hf : DiagWitness M f) {t : Fin 44} (ht : t ∈ Om M) :
    (rowT hA hf (zRow hf t) : Ten3 F) =
      lam hf t • sym3 (symT (aPt M t) (bPt M t)) (sqVec (normal M t)) := by
  rw [zRow, rowT_rowZ, rowTZ_omega hA ht, vals_eq_lam hf ht]
  funext i j l
  simp [symT]
  ring

theorem rowN_zRow_coe (hA : CaseA alg M) (hf : DiagWitness M f) {t : Fin 44} (ht : t ∈ Om M) :
    (rowN hA hf (zRow hf t) : Ten3 F) =
      lam hf t • sym3 (tens2 (bPt M t) (bPt M t)) (sqVec (normal M t)) := by
  rw [zRow, rowN_rowZ, rowNZ_omega hA ht, vals_eq_lam hf ht, pureSq_eq_sym3]
  funext i j l
  simp
  ring

theorem nu_dot_sqVec_a (t : Fin 44) : sqVec (normal M t) ⬝ᵥ sqVec (aPt M t) = 0 := by
  rw [sqVec_dot_sqVec two_eq_zero_ratFunc, normal_eq_cross, dotProduct_comm, dot_self_cross,
    mul_zero]

theorem nu_dot_sqVec_b (t : Fin 44) : sqVec (normal M t) ⬝ᵥ sqVec (bPt M t) = 0 := by
  rw [sqVec_dot_sqVec two_eq_zero_ratFunc, normal_eq_cross, dotProduct_comm, dot_cross_self,
    mul_zero]

theorem psiL_sym3_nu (t : Fin 44) (T : Ten2 F) :
    psiL (aPt M t) (bPt M t) (sym3 T (sqVec (normal M t))) = 0 := by
  simp [psiL_sym3, nu_dot_sqVec_a, nu_dot_sqVec_b]

/-- `U_L ⊆ ker ψ`. -/
theorem UL_le_ker (hA : CaseA alg M) (hf : DiagWitness M f) {t : Fin 44} (ht : t ∈ Om M) :
    UL hA hf t ≤ LinearMap.ker (psiRow M t) := by
  rw [UL, Submodule.span_le]
  intro x hx
  simp only [Set.mem_insert_iff, Set.mem_singleton_iff] at hx
  rw [SetLike.mem_coe, LinearMap.mem_ker, psiRow_apply]
  rcases hx with rfl | rfl | rfl
  · rw [zRow_coe hf ht, map_smul, psiL_sym3_nu, smul_zero]
  · rw [rowT_zRow_coe hA hf ht, map_smul, psiL_sym3_nu, smul_zero]
  · rw [rowN_zRow_coe hA hf ht, map_smul, psiL_sym3_nu, smul_zero]

omit [CharP k 2] in
omit [CharP k 2] in
/-- Every element of `X_L` lies in the image of `Φ`. -/
theorem XL_le_phi (hA : CaseA alg M) {t : Fin 44} (ht : t ∈ Om M) :
    XL M f t ≤ (LinearMap.range (phiLin (aPt M t) (bPt M t))).comap (rowSpace F).subtype := by
  refine iSup₂_le fun P hP x hx => ?_
  obtain ⟨g, -, hg⟩ := Submodule.mem_map.mp (show (x : Ten3 F) ∈ Xsp M f P from hx)
  obtain ⟨s, t', e⟩ := exists_coords (normal_ne_zero' hA ht) (mem_ptsL.mp hP).2
  refine ⟨![(s * s) • g, (s * t') • g, (t' * t') • g], ?_⟩
  rw [Submodule.subtype_apply, ← hg, sqTens_apply, e, pureSq_comb]

/-- `ker ψ ∩ X_L ⊆ U_L`. -/
theorem mem_UL_of_psi (hA : CaseA alg M) (hf : DiagWitness M f) {t : Fin 44} (ht : t ∈ Om M)
    {x : rowSpace F} (hx : x ∈ XL M f t) (h0 : psiRow M t x = 0) : x ∈ UL hA hf t := by
  obtain ⟨g, hg⟩ := XL_le_phi hA ht hx
  rw [Submodule.subtype_apply] at hg
  rw [psiRow_apply, ← hg] at h0
  obtain ⟨c, hc⟩ := phiLin_ker two_eq_zero_ratFunc (normal_ne_zero' hA ht) h0
  rw [hg, ← normal_eq_cross] at hc
  have hl := lam_ne_zero hA hf ht
  have hx' : x = (c 0 / lam hf t) • zRow hf t + (c 1 / lam hf t) • rowT hA hf (zRow hf t) +
      (c 2 / lam hf t) • rowN hA hf (zRow hf t) := by
    apply Subtype.ext
    simp only [Submodule.coe_add, Submodule.coe_smul, zRow_coe hf ht, rowT_zRow_coe hA hf ht,
      rowN_zRow_coe hA hf ht, hc, smul_smul, div_mul_cancel₀ _ hl]
  rw [hx', UL]
  refine add_mem (add_mem (Submodule.smul_mem _ _ (Submodule.subset_span ?_))
    (Submodule.smul_mem _ _ (Submodule.subset_span ?_)))
    (Submodule.smul_mem _ _ (Submodule.subset_span ?_)) <;> simp

/-- **`U_L ∩ X_L = X_L ∩ ker ψ`.** -/
theorem UL_inf_XL (hA : CaseA alg M) (hf : DiagWitness M f) {t : Fin 44} (ht : t ∈ Om M) :
    UL hA hf t ⊓ XL M f t = XL M f t ⊓ LinearMap.ker (psiRow M t) := by
  apply le_antisymm
  · exact le_inf inf_le_right (inf_le_left.trans (UL_le_ker hA hf ht))
  · intro x hx
    exact ⟨mem_UL_of_psi hA hf ht hx.1 hx.2, hx.1⟩

/-- `dim (U_L ∩ X_L) + rank (ψ|X_L) = dim X_L`. -/
theorem finrank_UL_inf_XL_add (hA : CaseA alg M) (hf : DiagWitness M f) {t : Fin 44}
    (ht : t ∈ Om M) :
    finrank F ↥(UL hA hf t ⊓ XL M f t) + finrank F ((XL M f t).map (psiRow M t)) =
      finrank F (XL M f t) := by
  rw [UL_inf_XL hA hf ht]
  exact finrank_inf_ker_add_map _ _

omit [CharP k 2] in
/-- The point coordinates on the line. -/
theorem crd_of_mem (hA : CaseA alg M) {t : Fin 44} (ht : t ∈ Om M) {P : Fin 3 → F}
    (hP : P ∈ ptsL M t) :
    P = (crd M t P).1 • aPt M t + (crd M t P).2 • bPt M t :=
  crd_spec (exists_coords (normal_ne_zero' hA ht) (mem_ptsL.mp hP).2)

omit [CharP k 2] in
theorem crd_ne_zero (hA : CaseA alg M) {t : Fin 44} (ht : t ∈ Om M) {P : Fin 3 → F}
    (hP : P ∈ ptsL M t) : (crd M t P).1 ≠ 0 ∨ (crd M t P).2 ≠ 0 := by
  by_contra h
  push Not at h
  have e := crd_of_mem hA ht hP
  rw [h.1, h.2, zero_smul, zero_smul, add_zero] at e
  have := Ypts_zero hA.scaled (mem_ptsL.mp hP).1
  rw [e] at this
  simp at this

omit [CharP k 2] in
theorem crd_dist (hA : CaseA alg M) {t : Fin 44} (ht : t ∈ Om M) {P Q : Fin 3 → F}
    (hP : P ∈ ptsL M t) (hQ : Q ∈ ptsL M t) (hPQ : P ≠ Q) :
    (crd M t P).1 * (crd M t Q).2 ≠ (crd M t Q).1 * (crd M t P).2 := by
  intro h
  apply hPQ
  have eP := crd_of_mem hA ht hP
  have eQ := crd_of_mem hA ht hQ
  set sP := (crd M t P).1
  set tP := (crd M t P).2
  set sQ := (crd M t Q).1
  set tQ := (crd M t Q).2
  have h1 : tQ • P = tP • Q := by
    rw [eP, eQ]
    funext i
    simp only [Pi.add_apply, Pi.smul_apply, smul_eq_mul]
    linear_combination aPt M t i * h
  have h2 : sQ • P = sP • Q := by
    rw [eP, eQ]
    funext i
    simp only [Pi.add_apply, Pi.smul_apply, smul_eq_mul]
    linear_combination -(bPt M t i * h)
  have hP0 := Ypts_zero hA.scaled (mem_ptsL.mp hP).1
  have hQ0 := Ypts_zero hA.scaled (mem_ptsL.mp hQ).1
  have e1 := congrFun h1 0
  have e2 := congrFun h2 0
  simp only [Pi.smul_apply, smul_eq_mul, hP0, hQ0, mul_one] at e1 e2
  rw [eP, eQ, e1, e2]

/-- On a block of the line, `ψ` is a multiple of `v_P`. -/
theorem psiRow_Xblk (hA : CaseA alg M) (hf : DiagWitness M f) {t : Fin 44} (ht : t ∈ Om M)
    {P : Fin 3 → F} (hP : P ∈ ptsL M t) {x : rowSpace F} (hx : x ∈ Xblk M f P) :
    ∃ c : F, psiRow M t x = c • vP M t P := by
  obtain ⟨g, hgG, hg⟩ := Submodule.mem_map.mp (show (x : Ten3 F) ∈ Xsp M f P from hx)
  have hperp := (Gsp_props hA hf (mem_ptsL.mp hP).1).1 g hgG
  have e := crd_of_mem hA ht hP
  rw [e] at hperp
  obtain ⟨c, hc, -⟩ := psiL_pureSq two_eq_zero_ratFunc (crd_ne_zero hA ht hP) hperp
  refine ⟨c, ?_⟩
  rw [psiRow_apply, ← hg, sqTens_apply]
  conv_lhs => rw [e]
  rw [hc]
  rfl

/-- Off `jPts`, `ψ` vanishes on the block. -/
theorem psiRow_Xblk_off {t : Fin 44} {P : Fin 3 → F} (hj : Gsp M f P ≤ F ∙ sqVec (normal M t))
    {x : rowSpace F} (hx : x ∈ Xblk M f P) : psiRow M t x = 0 := by
  obtain ⟨g, hgG, hg⟩ := Submodule.mem_map.mp (show (x : Ten3 F) ∈ Xsp M f P from hx)
  obtain ⟨d, rfl⟩ := Submodule.mem_span_singleton.mp (hj hgG)
  rw [psiRow_apply, ← hg, sqTens_apply, pureSq_eq_sym3, psiL_sym3, smul_dotProduct,
    smul_dotProduct, nu_dot_sqVec_a, nu_dot_sqVec_b]
  simp

/-- On `jPts`, `v_P` lies in the image of the block. -/
theorem vP_mem_map (hA : CaseA alg M) (hf : DiagWitness M f) {t : Fin 44} (ht : t ∈ Om M)
    {P : Fin 3 → F} (hP : P ∈ jPts M f t) : vP M t P ∈ (XL M f t).map (psiRow M t) := by
  obtain ⟨hPL, hnle⟩ := mem_jPts.mp hP
  obtain ⟨g, hgG, hgν⟩ : ∃ g ∈ Gsp M f P, g ∉ F ∙ sqVec (normal M t) := by
    by_contra hall
    push Not at hall
    exact hnle hall
  have hperp := (Gsp_props hA hf (mem_ptsL.mp hPL).1).1 g hgG
  have e := crd_of_mem hA ht hPL
  rw [e] at hperp
  obtain ⟨c, hc, hc0⟩ := psiL_pureSq two_eq_zero_ratFunc (crd_ne_zero hA ht hPL) hperp
  have hcne : c ≠ 0 := by
    intro h0
    obtain ⟨h1, h2⟩ := hc0 h0
    obtain ⟨d, hd⟩ := eq_smul_sqVec_cross two_eq_zero_ratFunc (normal_ne_zero' hA ht) h1 h2
    exact hgν (Submodule.mem_span_singleton.mpr ⟨d, hd.symm⟩)
  have hmem : pureSq P g ∈ rowSpace F := Xsp_le hf P (Submodule.mem_map.mpr ⟨g, hgG, rfl⟩)
  have hX : (⟨pureSq P g, hmem⟩ : rowSpace F) ∈ XL M f t :=
    Xblk_le_XL hPL (Submodule.mem_map.mpr ⟨g, hgG, rfl⟩)
  refine ⟨c⁻¹ • (⟨pureSq P g, hmem⟩ : rowSpace F), Submodule.smul_mem _ _ hX, ?_⟩
  rw [map_smul, psiRow_apply, Submodule.coe_mk]
  conv_lhs => rw [e]
  rw [hc, smul_smul, inv_mul_cancel₀ hcne, one_smul]
  rfl

end CharTwo


/-! ### The rank of `ψ` on `X_L` and the dichotomy -/

section CharTwo

variable [CharP k 2]

/-- `ψ(X_L) = span {v_P : P ∈ jPts}`. -/
theorem map_psiRow_XL (hA : CaseA alg M) (hf : DiagWitness M f) {t : Fin 44} (ht : t ∈ Om M) :
    (XL M f t).map (psiRow M t) = Submodule.span F (vP M t '' (jPts M f t : Set (Fin 3 → F))) := by
  apply le_antisymm
  · rw [Submodule.map_le_iff_le_comap, XL]
    refine iSup₂_le fun P hP x hx => ?_
    rw [Submodule.mem_comap]
    by_cases hj : P ∈ jPts M f t
    · obtain ⟨c, hc⟩ := psiRow_Xblk hA hf ht hP hx
      rw [hc]
      exact Submodule.smul_mem _ _ (Submodule.subset_span ⟨P, hj, rfl⟩)
    · have hle : Gsp M f P ≤ F ∙ sqVec (normal M t) := by
        by_contra hn
        exact hj (mem_jPts.mpr ⟨hP, hn⟩)
      rw [psiRow_Xblk_off hle hx]
      exact zero_mem _
  · rw [Submodule.span_le]
    rintro _ ⟨P, hP, rfl⟩
    exact vP_mem_map hA hf ht hP

theorem rank_psi_le_five (hA : CaseA alg M) {t : Fin 44} (ht : t ∈ Om M) :
    finrank F ((XL M f t).map (psiRow M t)) ≤ 5 := by
  have hle : (XL M f t).map (psiRow M t) ≤
      Submodule.span F (Set.range (fiveVec (aPt M t) (bPt M t))) := by
    rintro _ ⟨x, hx, rfl⟩
    obtain ⟨g, hg⟩ := XL_le_phi hA ht hx
    rw [Submodule.subtype_apply] at hg
    have htr := (mem_rowSpace.mp x.2).2
    rw [← hg] at htr
    rw [psiRow_apply, ← hg]
    exact psiL_mem_five two_eq_zero_ratFunc _ _ g htr
  calc finrank F ((XL M f t).map (psiRow M t))
      ≤ finrank F (Submodule.span F (Set.range (fiveVec (aPt M t) (bPt M t)))) :=
        Submodule.finrank_mono hle
    _ ≤ Fintype.card (Fin 5) := finrank_range_le_card _
    _ = 5 := Fintype.card_fin 5

theorem rank_psi_le_j (hA : CaseA alg M) (hf : DiagWitness M f) {t : Fin 44} (ht : t ∈ Om M) :
    finrank F ((XL M f t).map (psiRow M t)) ≤ jL M f t := by
  classical
  rw [map_psiRow_XL hA hf ht, ← Finset.coe_image]
  exact (finrank_span_finset_le_card _).trans Finset.card_image_le

theorem rank_psi_ge (hA : CaseA alg M) (hf : DiagWitness M f) {t : Fin 44} (ht : t ∈ Om M) :
    min 5 (jL M f t) ≤ finrank F ((XL M f t).map (psiRow M t)) := by
  classical
  obtain ⟨S, hS, hcard⟩ := Finset.exists_subset_card_eq
    (show min 5 (jL M f t) ≤ (jPts M f t).card from min_le_right _ _)
  set v : S → Ten2 F × Ten2 F := fun P => vP M t P.1 with hv
  have hli : LinearIndependent F v := by
    rw [Fintype.linearIndependent_iff]
    intro g hg i
    set γ : (Fin 3 → F) → F := fun P => if h : P ∈ S then g ⟨P, h⟩ else 0 with hγ
    have hsum : ∑ P ∈ S, γ P • vq (aPt M t) (bPt M t) (crd M t P).1 (crd M t P).2 = 0 := by
      rw [← hg, ← Finset.sum_coe_sort S]
      refine Finset.sum_congr rfl fun P _ => ?_
      simp [hγ, hv, vP]
    have h0 := vq_indep (normal_ne_zero' hA ht) S (hcard ▸ min_le_left _ _)
      (fun P => (crd M t P).1) (fun P => (crd M t P).2)
      (fun P hP => crd_ne_zero hA ht (jPts_subset t (hS hP)))
      (fun P hP Q hQ hPQ => crd_dist hA ht (jPts_subset t (hS hP)) (jPts_subset t (hS hQ)) hPQ)
      γ hsum i.1 i.2
    simpa [hγ] using h0
  have h1 := finrank_span_eq_card hli
  rw [Fintype.card_coe, hcard] at h1
  rw [← h1, map_psiRow_XL hA hf ht]
  refine Submodule.finrank_mono (Submodule.span_mono ?_)
  rintro _ ⟨P, rfl⟩
  exact ⟨P.1, hS P.2, rfl⟩

/-- The rank of `ψ` on `X_L` is `min 5 j_L`. -/
theorem rank_psi (hA : CaseA alg M) (hf : DiagWitness M f) {t : Fin 44} (ht : t ∈ Om M) :
    finrank F ((XL M f t).map (psiRow M t)) = min 5 (jL M f t) :=
  le_antisymm (le_min (rank_psi_le_five hA ht) (rank_psi_le_j hA hf ht)) (rank_psi_ge hA hf ht)

/-- **Item 17 (`quartic_cut`):** `dim X_L = m_L + j_L` and
`dim (U_L ∩ X_L) = dim X_L − min 5 j_L`. -/
theorem quartic_cut (hA : CaseA alg M) (hf : DiagWitness M f) {t : Fin 44} (ht : t ∈ Om M) :
    finrank F (XL M f t) = marks M f t + jL M f t ∧
      finrank F ↥(UL hA hf t ⊓ XL M f t) = finrank F (XL M f t) - min 5 (jL M f t) := by
  refine ⟨finrank_XL hA hf ht, ?_⟩
  have h := finrank_UL_inf_XL_add hA hf ht
  rw [rank_psi hA hf ht] at h
  omega

/-- `dim U_L = 3`. -/
theorem finrank_UL (hA : CaseA alg M) (hf : DiagWitness M f) {t : Fin 44} (ht : t ∈ Om M) :
    finrank F (UL hA hf t) = 3 := by
  set w : Fin 3 → rowSpace F := ![zRow hf t, rowT hA hf (zRow hf t), rowN hA hf (zRow hf t)]
    with hw
  have hrange : Set.range w = {zRow hf t, rowT hA hf (zRow hf t), rowN hA hf (zRow hf t)} := by
    simp only [hw, Matrix.range_cons, Matrix.range_empty, Set.union_empty, Set.singleton_union]
  have hν : sqVec (normal M t) ≠ 0 := sqVec_ne_zero (normal_ne_zero M hA.scaled ht)
  obtain ⟨i, hi⟩ : ∃ i, sqVec (normal M t) i ≠ 0 := by
    by_contra hall
    push Not at hall
    exact hν (funext hall)
  have hl := lam_ne_zero hA hf ht
  have hli : LinearIndependent F w := by
    rw [Fintype.linearIndependent_iff]
    intro c hc
    rw [Fin.sum_univ_three] at hc
    have w0 : w 0 = zRow hf t := rfl
    have w1 : w 1 = rowT hA hf (zRow hf t) := rfl
    have w2 : w 2 = rowN hA hf (zRow hf t) := rfl
    rw [w0, w1, w2] at hc
    have e := congrArg (fun x : rowSpace F => lastC (Pi.single i 1) (x : Ten3 F)) hc
    simp only [Fin.sum_univ_three, hw, Matrix.cons_val_zero, Matrix.cons_val_one,
      Matrix.cons_val_two, Matrix.vecHead, Matrix.vecTail, Function.comp_apply,
      Submodule.coe_add, Submodule.coe_smul, zRow_coe hf ht,
      rowT_zRow_coe hA hf ht, rowN_zRow_coe hA hf ht, map_add, map_smul, lastC_sym3,
      Submodule.coe_zero, map_zero, smul_smul, dotProduct_single, mul_one] at e
    obtain ⟨h0, h1, h2⟩ := sym_indep (normal_ne_zero' hA ht) e
    have hd : lam hf t * sqVec (normal M t) i ≠ 0 := mul_ne_zero hl hi
    intro j
    fin_cases j
    · exact (mul_eq_zero.mp ((mul_eq_zero.mp h0).resolve_right hi)).resolve_right hl
    · exact (mul_eq_zero.mp ((mul_eq_zero.mp h1).resolve_right hi)).resolve_right hl
    · exact (mul_eq_zero.mp ((mul_eq_zero.mp h2).resolve_right hi)).resolve_right hl
  rw [UL, ← hrange, finrank_span_eq_card hli, Fintype.card_fin]

omit [CharP k 2] in
theorem pureSq_nu_mem (hf : DiagWitness M f) {t : Fin 44} {P : Fin 3 → F}
    (hP : P ∈ markPts M f t) : pureSq P (sqVec (normal M t)) ∈ rowSpace F :=
  Xsp_le hf P (Submodule.mem_map.mpr ⟨_, (mem_markPts.mp hP).2, rfl⟩)

/-- The marked vectors span a subspace of `U_L` of dimension `m_L`. -/
theorem markSpan_props (hA : CaseA alg M) (hf : DiagWitness M f) {t : Fin 44} (ht : t ∈ Om M) :
    markSpan M f t ≤ UL hA hf t ∧ finrank F (markSpan M f t) = marks M f t := by
  classical
  set w : markPts M f t → rowSpace F := fun P => ⟨_, pureSq_nu_mem hf P.2⟩ with hw
  have hrange : markSpan M f t = Submodule.span F (Set.range w) := by
    rw [markSpan]
    congr 1
    ext x
    constructor
    · rintro ⟨P, hP, hx⟩
      exact ⟨⟨P, hP⟩, Subtype.ext hx.symm⟩
    · rintro ⟨P, rfl⟩
      exact ⟨P.1, P.2, rfl⟩
  have hmemX : ∀ P : markPts M f t, w P ∈ Xblk M f P.1 := fun P =>
    Submodule.mem_map.mpr ⟨_, (mem_markPts.mp P.2).2, rfl⟩
  refine ⟨?_, ?_⟩
  · rw [hrange, Submodule.span_le]
    rintro _ ⟨P, rfl⟩
    refine mem_UL_of_psi hA hf ht (Xblk_le_XL (markPts_subset t P.2) (hmemX P)) ?_
    rw [psiRow_apply, hw]
    simp only
    rw [pureSq_eq_sym3, psiL_sym3_nu]
  · have hne : ∀ P : markPts M f t, w P ≠ 0 := by
      intro P h0
      have hP0 := Ypts_zero hA.scaled (mem_ptsL.mp (markPts_subset t P.2)).1
      have hν : sqVec (normal M t) ≠ 0 := sqVec_ne_zero (normal_ne_zero M hA.scaled ht)
      apply hν
      funext l
      have := congrFun (congrFun (congrFun (congrArg Subtype.val h0) 0) 0) l
      simpa [hw, pureSq_apply, hP0] using this
    have hli : LinearIndependent F w :=
      ((iSupIndep_Xblk' hA hf).comp Subtype.val_injective).linearIndependent _ hmemX hne
    rw [hrange, finrank_span_eq_card hli, Fintype.card_coe, marks]

/-- **Item 17 (`classify_line`):** for `U_L ≤ X_L`, the line is regular (three marked points
whose vectors span `U_L`, `j_L ≤ 5`) or exceptional (`dim X_L = 8`, `j_L > 5`). -/
theorem classify_line (hA : CaseA alg M) (hf : DiagWitness M f) {t : Fin 44} (ht : t ∈ Om M)
    (h : UL hA hf t ≤ XL M f t) :
    (marks M f t = 3 ∧ UL hA hf t = markSpan M f t ∧ jL M f t ≤ 5) ∨
      (finrank F (XL M f t) = 8 ∧ 5 < jL M f t) := by
  obtain ⟨hd, hcut⟩ := quartic_cut hA hf ht
  rw [inf_of_le_left h, finrank_UL hA hf ht] at hcut
  by_cases hj : jL M f t ≤ 5
  · left
    have hmin : min 5 (jL M f t) = jL M f t := min_eq_right hj
    rw [hmin, hd] at hcut
    have hm : marks M f t = 3 := by omega
    obtain ⟨hle, hfin⟩ := markSpan_props hA hf ht
    refine ⟨hm, (Submodule.eq_of_le_of_finrank_eq hle ?_).symm, hj⟩
    rw [hfin, hm, finrank_UL hA hf ht]
  · right
    have hmin : min 5 (jL M f t) = 5 := min_eq_left (by omega)
    rw [hmin] at hcut
    exact ⟨by omega, by omega⟩

end CharTwo

end Nine

end YangBounds.Rigid

#print axioms YangBounds.Rigid.binary_vandermonde
#print axioms YangBounds.Rigid.vq_indep
#print axioms YangBounds.Rigid.finrank_XL
#print axioms YangBounds.Rigid.rank_psi
#print axioms YangBounds.Rigid.quartic_cut
#print axioms YangBounds.Rigid.finrank_UL
#print axioms YangBounds.Rigid.markSpan_props
#print axioms YangBounds.Rigid.classify_line
