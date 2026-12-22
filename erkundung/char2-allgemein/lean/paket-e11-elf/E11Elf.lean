module

public import YangBounds.E11Quadrik

@[expose] public section

/-! # E₁₁, the case `(k, L) = (11, 21)` with `u = 2`: formal relations, the space `D`, the
symmetric matrix and its rank

Außerhalb der Stufen, ungeprüft, kein Status.

Prose source for the outline: `erkundung/a10-a12/codex-astra-e11-c12-f2.md` §4 and the section
"Nächster Schritt (genau benannt)", step 2, of `erkundung/char2-allgemein/opus-lean-e11-quadrik.md`.
-/

noncomputable section

namespace YangBounds.E11Elf

open Module S4BedingterAusschluss K327 Fam Fam3 MvPolynomial
open MovingFrame (mulP1 HP Hsp Tsp piU mem_Hsp mem_piU mul_mem_mulP1)

universe u

/-! ## Vectors in `K³`: parallelism, cross products, eigenvectors -/

section Vec

variable {K : Type*} [Field K]

/-- The cross product in `K³`. -/
def crs3 (v w : Fin 3 → K) : Fin 3 → K :=
  ![v 1 * w 2 - v 2 * w 1, v 2 * w 0 - v 0 * w 2, v 0 * w 1 - v 1 * w 0]

/-- `v ∥ w`: all `2 × 2` minors vanish. -/
def Par (v w : Fin 3 → K) : Prop := ∀ i l, v i * w l = v l * w i

theorem par_symm {v w : Fin 3 → K} (h : Par v w) : Par w v := fun i l => by
  linear_combination -(h i l)

theorem par_trans {u v w : Fin 3 → K} (huv : Par u v) (hvw : Par v w) (hv : v ≠ 0) :
    Par u w := by
  obtain ⟨k, hk⟩ := Function.ne_iff.1 hv
  intro i l
  apply mul_right_cancel₀ (mul_ne_zero hk hk)
  linear_combination (w l * v k) * huv i k - (w i * v k) * huv l k +
    -(u k * v i) * hvw l k + (u k * v l) * hvw i k

/-- A vector orthogonal to `a` and `e` is parallel to `a × e` (`v × (a × e) = a(v·e) − e(v·a)`). -/
theorem par_of_perp {v a e : Fin 3 → K} (hva : ∑ i, v i * a i = 0) (hve : ∑ i, v i * e i = 0) :
    Par v (crs3 a e) := by
  simp only [Fin.sum_univ_three] at hva hve
  intro i l
  fin_cases i <;> fin_cases l <;>
    simp only [crs3, Fin.isValue, Fin.zero_eta, Fin.mk_one, Fin.reduceFinMk, Matrix.cons_val] <;>
    first | linear_combination a 0 * hve - e 0 * hva |
      linear_combination -(a 0 * hve - e 0 * hva) | linear_combination a 1 * hve - e 1 * hva |
      linear_combination -(a 1 * hve - e 1 * hva) | linear_combination a 2 * hve - e 2 * hva |
      linear_combination -(a 2 * hve - e 2 * hva)

/-- `(a × e) ∥ (b × e)` with `e ≠ 0` forces `det(a, e, b) = 0`, since
`(a × e) × (b × e) = −det(a, e, b) e`. -/
theorem det_zero_of_par_crs {a b e : Fin 3 → K} (h : Par (crs3 a e) (crs3 b e)) (he : e ≠ 0) :
    ∑ i, a i * crs3 e b i = 0 := by
  obtain ⟨k, hk⟩ := Function.ne_iff.1 he
  have h12 := h 1 2
  have h20 := h 2 0
  have h01 := h 0 1
  simp only [crs3, Fin.isValue, Matrix.cons_val] at h12 h20 h01 ⊢
  simp only [Fin.sum_univ_three, Fin.isValue, Matrix.cons_val]
  apply mul_right_cancel₀ hk
  fin_cases k <;> simp only [Fin.isValue, Fin.zero_eta, Fin.mk_one, Fin.reduceFinMk] <;>
    first | linear_combination h12 | linear_combination -h12 | linear_combination h20 |
      linear_combination -h20 | linear_combination h01 | linear_combination -h01

/-- **A `2 × 2` matrix with three pairwise independent eigenvectors is scalar.** In the form
used: the binary quadric `β y² + δ x y − γ x²` (the eigen condition `det(Bv, v) = 0` for
`B = [[α, β], [γ, α + δ]]`) vanishes at three pairwise independent points, so `β = δ = γ = 0`. -/
theorem quad_zero {x y : Fin 3 → K} (h01 : x 0 * y 1 - x 1 * y 0 ≠ 0)
    (h02 : x 0 * y 2 - x 2 * y 0 ≠ 0) (h12 : x 1 * y 2 - x 2 * y 1 ≠ 0) {β δ γ : K}
    (he : ∀ k, β * y k ^ 2 + δ * (x k * y k) - γ * x k ^ 2 = 0) : β = 0 ∧ δ = 0 ∧ γ = 0 := by
  have e1 := he 0
  have e2 := he 1
  have e3 := he 2
  have hd : (x 0 * y 1 - x 1 * y 0) * (x 0 * y 2 - x 2 * y 0) * (x 1 * y 2 - x 2 * y 1) ≠ 0 :=
    mul_ne_zero (mul_ne_zero h01 h02) h12
  refine ⟨?_, ?_, ?_⟩ <;> apply (mul_eq_zero.1 _).resolve_left hd
  · linear_combination (x 1 * x 2 * (x 1 * y 2 - x 2 * y 1)) * e1 -
      (x 0 * x 2 * (x 0 * y 2 - x 2 * y 0)) * e2 + (x 0 * x 1 * (x 0 * y 1 - x 1 * y 0)) * e3
  · linear_combination -((x 1 * y 2 - x 2 * y 1) * (x 1 * y 2 + x 2 * y 1)) * e1 +
      ((x 0 * y 2 - x 2 * y 0) * (x 0 * y 2 + x 2 * y 0)) * e2 -
      ((x 0 * y 1 - x 1 * y 0) * (x 0 * y 1 + x 1 * y 0)) * e3
  · linear_combination -(y 1 * y 2 * (x 1 * y 2 - x 2 * y 1)) * e1 +
      (y 0 * y 2 * (x 0 * y 2 - x 2 * y 0)) * e2 - (y 0 * y 1 * (x 0 * y 1 - x 1 * y 0)) * e3

/-- The sum over `Fin 3` starting at `r`. -/
theorem sum_rot {A : Type*} [AddCommMonoid A] (f : Fin 3 → A) (r : Fin 3) :
    ∑ i, f i = f r + f (r + 1) + f (r + 2) := by
  rw [Fin.sum_univ_three]
  fin_cases r <;> simp <;> abel

theorem crs3_single (e : Fin 3 → K) (r : Fin 3) : crs3 e (Pi.single (r + 1) 1) (r + 2) = e r := by
  fin_cases r <;> simp [crs3]

/-- `a · (e × g) = (a × e) · g`. -/
theorem dot_crs3 (a e g : Fin 3 → K) :
    ∑ i, crs3 e g i * a i = ∑ i, crs3 a e i * g i := by
  simp only [crs3, Fin.sum_univ_three, Fin.isValue, Matrix.cons_val]
  ring

theorem crs3_anti (a e : Fin 3 → K) : crs3 e a = -crs3 a e := by
  funext i
  fin_cases i <;> simp [crs3] <;> ring

theorem fin3_cases (r i : Fin 3) : i = r ∨ i = r + 1 ∨ i = r + 2 := by
  fin_cases r <;> fin_cases i <;> simp

/-- With `e · v = e · w = 0` and `e_r ≠ 0`, the minor at `(r + 1, r + 2)` decides `v ∥ w`. -/
theorem par_of_minor {v w e : Fin 3 → K} {r : Fin 3} (hr : e r ≠ 0)
    (hv : ∑ i, e i * v i = 0) (hw : ∑ i, e i * w i = 0)
    (hm : v (r + 1) * w (r + 2) = v (r + 2) * w (r + 1)) : Par v w := by
  rw [sum_rot _ r] at hv hw
  have hA : v r * w (r + 1) = v (r + 1) * w r := by
    apply mul_right_cancel₀ hr
    linear_combination w (r + 1) * hv - v (r + 1) * hw + e (r + 2) * hm
  have hB : v r * w (r + 2) = v (r + 2) * w r := by
    apply mul_right_cancel₀ hr
    linear_combination w (r + 2) * hv - v (r + 2) * hw - e (r + 1) * hm
  intro i l
  rcases fin3_cases r i with hi | hi | hi <;> rcases fin3_cases r l with hl | hl | hl <;>
    rw [hi, hl] <;>
    first
      | exact hA | exact hA.symm | exact hB | exact hB.symm | exact hm | exact hm.symm

/-- `x × y = 0` with `x ≠ 0` gives `y ∈ K·x`. -/
theorem eq_smul_of_crs3 {x y : Fin 3 → K} (hx : x ≠ 0) (h : crs3 x y = 0) : ∃ μ : K, y = μ • x := by
  obtain ⟨k, hk⟩ := Function.ne_iff.1 hx
  have hk' : x k ≠ 0 := hk
  have h0 := congrFun h 0
  have h1 := congrFun h 1
  have h2 := congrFun h 2
  simp only [crs3, Fin.isValue, Matrix.cons_val, Pi.zero_apply] at h0 h1 h2
  refine ⟨y k / x k, funext fun i => ?_⟩
  simp only [Pi.smul_apply, smul_eq_mul]
  field_simp
  fin_cases k <;> fin_cases i <;>
    simp only [Fin.isValue, Fin.zero_eta, Fin.mk_one, Fin.reduceFinMk] <;>
    first | linear_combination h0 | linear_combination -h0 | linear_combination h1 |
      linear_combination -h1 | linear_combination h2 | linear_combination -h2

/-- The antisymmetric differences of a `3 × 3` matrix (column `l` is `N l`, entry `(k, l)` is
`N l k`). -/
def anti {A : Type*} [AddCommGroup A] [Module K A] : (Fin 3 → Fin 3 → A) →ₗ[K] (Fin 3 → A) where
  toFun N := ![N 2 1 - N 1 2, N 0 2 - N 2 0, N 1 0 - N 0 1]
  map_add' x y := by
    funext i; fin_cases i <;> simp <;> abel
  map_smul' c x := by
    funext i; fin_cases i <;> simp [smul_sub]

theorem crs3_smul_self (x : Fin 3 → K) (μ : K) : crs3 x (μ • x) = 0 := by
  funext i; fin_cases i <;> simp [crs3] <;> ring

end Vec

section E11

variable {k : Type u} [Field k] {alg : BilinearAlgorithm k 3 2 11 54}
  {M : BilinearAlgorithm (RatFunc k) 3 2 11 54}

local notation "F" => RatFunc k
local notation "V" => (Fin 54 → RatFunc k)
local notation "Hᴱ" => Hsp (aVec M) (Jspace M)
local notation "HP₁ᴱ" => mulP1 (aVec M) (Hsp (aVec M) (Jspace M))
local notation "HP₂ᴱ" => mulP1 (aVec M) (mulP1 (aVec M) (Hsp (aVec M) (Jspace M)))

/-- In the case `k = 11`: `J = H·P₁`. -/
theorem J_eq_HP1 (hm : Slope.Moves alg M) (hs : Scaled M)
    (hP : (Slope.v M, Slope.g M, Slope.d M, Slope.e M, Slope.hStar M, Slope.n M, Slope.s M) =
      Slope.Binary.profileE11) (hk : finrank F HP₁ᴱ = 11) :
    HP₁ᴱ = Jspace M := by
  obtain ⟨-, -, -, -, -, -, dJ, -⟩ := E11Bridge.e11_data hm hs hP
  exact Submodule.eq_of_le_of_finrank_eq (MovingFrame.mulP1_Hsp_le _) (by rw [hk, dJ])

/-- A family spanning `H` (four vectors). -/
theorem exists_span_H (hm : Slope.Moves alg M) (hs : Scaled M)
    (hP : (Slope.v M, Slope.g M, Slope.d M, Slope.e M, Slope.hStar M, Slope.n M, Slope.s M) =
      Slope.Binary.profileE11) :
    ∃ h : Fin 4 → V, Submodule.span F (Set.range h) = Hᴱ := by
  obtain ⟨-, -, -, -, -, -, -, -, -, dH, -⟩ := E11Bridge.e11_data hm hs hP
  let b := Module.finBasisOfFinrankEq F Hᴱ dH
  refine ⟨fun i => (b i : V), ?_⟩
  have e : Set.range (fun i => (b i : V)) = Hᴱ.subtype '' Set.range b := by
    rw [← Set.range_comp]; rfl
  rw [e, Submodule.span_image, b.span_eq, Submodule.map_top, Submodule.range_subtype]

/-- **Step 2(a)** (Astra §4, first paragraph): for every family `h` spanning `H`, there is a
linear relation `R ≠ 0` of rank two, the formal relations of degree one, two and three are
exactly `K·R`, `P₁R`, `P₂R`, and no nonzero vector of `S = J·P₁` has a linear annihilator. -/
theorem e11_rel (hm : Slope.Moves alg M) (hs : Scaled M)
    (hP : (Slope.v M, Slope.g M, Slope.d M, Slope.e M, Slope.hStar M, Slope.n M, Slope.s M) =
      Slope.Binary.profileE11) (hk : finrank F HP₁ᴱ = 11) (h : Fin 4 → V)
    (hh : Submodule.span F (Set.range h) = Hᴱ) :
    LinearIndependent F h ∧
    ∃ R ∈ MovingFrame.Rel F (aVec M) h 1, R ≠ 0 ∧ MovingFrame.RankTwo R ∧
      MovingFrame.Rel F (aVec M) h 1 = (MovingFrame.Pdeg F 0).map (MovingFrame.byVec 4 R) ∧
      MovingFrame.Rel F (aVec M) h 2 = (MovingFrame.Pdeg F 1).map (MovingFrame.byVec 4 R) ∧
      MovingFrame.Rel F (aVec M) h 3 = (MovingFrame.Pdeg F 2).map (MovingFrame.byVec 4 R) ∧
      ∀ D : MvPolynomial (Fin 3) F, D.IsHomogeneous 1 → D ≠ 0 →
        ∀ x ∈ mulP1 (aVec M) (Jspace M), aeval (aVec M) D * x = 0 → x = 0 := by
  obtain ⟨h0, -, -, -, -, -, dJ, dS, dC, dH, -, -, hK⟩ := E11Bridge.e11_data hm hs hP
  have hJ := J_eq_HP1 hm hs hP hk
  have hind : LinearIndependent F h := by
    rw [linearIndependent_iff_card_eq_finrank_span, Set.finrank, hh, dH]; simp
  have hJ' : mulP1 (aVec M) (Submodule.span F (Set.range h)) = Jspace M := by rw [hh]; exact hJ
  obtain ⟨R, hR, hR0, hR2, r1, r2, r3, hD⟩ := MovingFrame.e11_frame h hind h0
    (by rw [hJ']; exact hK) (by rw [hJ']; exact dJ) (by rw [hJ']; exact dS)
    (by rw [hJ']; exact dC)
  exact ⟨hind, R, hR, hR0, hR2, r1, r2, r3, fun D hD1 hD0 x hx => hD D hD1 hD0 x
    (by rw [hJ']; exact hx)⟩

/-- No nonzero vector of `S = J·P₁` has a linear annihilator (case `k = 11`). -/
theorem no_annihilator (hm : Slope.Moves alg M) (hs : Scaled M)
    (hP : (Slope.v M, Slope.g M, Slope.d M, Slope.e M, Slope.hStar M, Slope.n M, Slope.s M) =
      Slope.Binary.profileE11) (hk : finrank F HP₁ᴱ = 11) {D : MvPolynomial (Fin 3) F}
    (hD : D.IsHomogeneous 1) (hD0 : D ≠ 0) {x : V} (hx : x ∈ mulP1 (aVec M) (Jspace M))
    (hDx : aeval (aVec M) D * x = 0) : x = 0 := by
  obtain ⟨h, hh⟩ := exists_span_H hm hs hP
  obtain ⟨-, -, -, -, -, -, -, -, hN⟩ := e11_rel hm hs hP hk h hh
  exact hN D hD hD0 x hx hDx

/-- **`J → J_Y` is injective** (Astra §2, "J→J_Y ist injektiv nach K35a"): a nonzero `f ∈ J`
vanishing on `Y` would give three independent vectors `aᵢf` in `U`, but `u ≤ 2`. -/
theorem eq_zero_of_onY (hm : Slope.Moves alg M) (hs : Scaled M)
    (hP : (Slope.v M, Slope.g M, Slope.d M, Slope.e M, Slope.hStar M, Slope.n M, Slope.s M) =
      Slope.Binary.profileE11) {f : V} (hf : f ∈ Jspace M) (hY : onSet (Yset M) f = 0) :
    f = 0 := by
  by_contra hf0
  obtain ⟨h0, hKp, -⟩ := E11Bridge.e11_data hm hs hP
  have hli := Slope.Brent.degree_one_independent hm hf hf0
  have hU : Submodule.span F (Set.range ![f, aVec M 1 * f, aVec M 2 * f]) ≤ R328.Usp M := by
    rw [Submodule.span_le]
    rintro _ ⟨i, rfl⟩
    have hmem : ∀ i : Fin 3, aVec M i * f ∈ R328.Usp M := by
      intro i
      refine ⟨by rw [hKp]; exact mul_mem_mulP1 hf i, ?_⟩
      intro t ht
      have htY := Slope.Brent.mem_Y_of_not_mem_Om hm ht
      have e := congrFun hY t
      simp only [onSet_apply, htY, ↓reduceIte] at e
      simp [e]
    fin_cases i
    · simpa [h0] using hmem 0
    · simpa using hmem 1
    · simpa using hmem 2
  have h3 := finrank_span_eq_card hli
  have hle := Submodule.finrank_mono hU
  have hu := E11Kubik.u_le_two hs hP
  unfold Slope.Brent.uDim at hu
  simp at h3
  omega

/-! ## `u = 2`: the space `D` is larger than `a·H` -/

/-- `T(J) = a × H³` (both have dimension `12`). -/
theorem Tsp_eq_cross (hm : Slope.Moves alg M) (hs : Scaled M)
    (hP : (Slope.v M, Slope.g M, Slope.d M, Slope.e M, Slope.hStar M, Slope.n M, Slope.s M) =
      Slope.Binary.profileE11) :
    (piU 3 Hᴱ).map (MovingFrame.cross F (aVec M)) = Tsp (aVec M) (Jspace M) := by
  obtain ⟨h0, -, -, -, -, -, -, -, -, dH, dT, hV, -⟩ := E11Bridge.e11_data hm hs hP
  have hle : (piU 3 Hᴱ).map (MovingFrame.cross F (aVec M)) ≤ Tsp (aVec M) (Jspace M) := by
    rintro _ ⟨h, hh, rfl⟩
    exact MovingFrame.Tsp_mono (MovingFrame.mulP1_Hsp_le _) (MovingFrame.cross_mem_Tsp hh)
  have hker : piU 3 Hᴱ ⊓ LinearMap.ker (MovingFrame.cross F (aVec M)) = ⊥ := by
    rw [eq_bot_iff]
    rintro h ⟨hh, hc⟩
    exact (Submodule.mem_bot _).2 (MovingFrame.cross_injective h0 hV hh hc)
  have hr := MovingFrame.finrank_map_add_inf_ker (MovingFrame.cross F (aVec M)) (piU 3 Hᴱ)
  rw [hker, finrank_bot, MovingFrame.finrank_piU, dH] at hr
  exact Submodule.eq_of_le_of_finrank_le hle (by omega)

/-- **`SyzU` fails in the case `(11, 21)` with `u = 2`.** The argument of
`E11KZehn.k10_excluded` (Astra §3, last two paragraphs) applies verbatim: `SyzU` and `ℓ₀ = 0`
kill every linear relation on `H`, but `dim T(H) = 3 · 4 − 11 = 1`. -/
theorem syzU_false (hm : Slope.Moves alg M) (hs : Scaled M)
    (hP : (Slope.v M, Slope.g M, Slope.d M, Slope.e M, Slope.hStar M, Slope.n M, Slope.s M) =
      Slope.Binary.profileE11) (hk : finrank F HP₁ᴱ = 11) (hu : Slope.Brent.uDim M = 2)
    (hU : E11KZehn.SyzU M) : False := by
  obtain ⟨-, -, -, -, -, -, -, -, -, dH, -, -, -⟩ := E11Bridge.e11_data hm hs hP
  have hℓ := E11KZehn.ell_eq_zero hs hP hu
  have hH := E11Bridge.f0N_eq M hs
  have hδ := fun h t ht => E11KZehn.delta_zero_on_Om M hs hℓ hU h (t := t) ht
  have hbot : Tsp (aVec M) Hᴱ = ⊥ := by
    rw [eq_bot_iff]
    intro j hj
    obtain ⟨hjH, hsum⟩ := MovingFrame.mem_Tsp.1 hj
    have hj' (i : Fin 3) : j i ∈ S8.f0N M := by rw [hH]; exact hjH i
    rw [decomp_aVec_zero M hs, one_mul] at hsum
    exact (Submodule.mem_bot _).2 (E11KZehn.relation_zero M hs hδ hj' hsum)
  have hc := MovingFrame.finrank_Tsp (K := F) (a := aVec M) (J := Hᴱ)
  rw [hbot, finrank_bot, hk, dH] at hc
  omega

/-- `CrossU` fails in the case `(11, 21)` with `u = 2`. -/
theorem not_crossU (hm : Slope.Moves alg M) (hs : Scaled M)
    (hP : (Slope.v M, Slope.g M, Slope.d M, Slope.e M, Slope.hStar M, Slope.n M, Slope.s M) =
      Slope.Binary.profileE11) (hk : finrank F HP₁ᴱ = 11) (hu : Slope.Brent.uDim M = 2) :
    ¬ E11KZehn.CrossU M := fun hC =>
  syzU_false hm hs hP hk hu (E11KZehn.syzU_of_crossU hm hs hP hC)

variable (M) in
/-- Astra's space `D` (§4, third paragraph): triples `j ∈ J³` with `a × j ∈ U³`. By
`mem_Dtr_iff` these are the `j ∈ J³` with `j(t) ∥ a(t)` on `Y`, i.e. the maps `W → F³` with
`W_P ↦ F·P`. -/
def Dtr : Submodule F (Fin 3 → V) :=
  piU 3 (Jspace M) ⊓ (piU 3 (R328.Usp M)).comap (MovingFrame.cross F (aVec M))

variable (M) in
/-- The kernel of `a×` on `J³`: the triples `a·h`, `h ∈ H`. -/
def Dker : Submodule F (Fin 3 → V) :=
  piU 3 (Jspace M) ⊓ LinearMap.ker (MovingFrame.cross F (aVec M))

/-- `j ∈ J³` lies in `D` iff `a × j` vanishes on `Y`. -/
theorem mem_Dtr_iff (hm : Slope.Moves alg M) (hs : Scaled M)
    (hP : (Slope.v M, Slope.g M, Slope.d M, Slope.e M, Slope.hStar M, Slope.n M, Slope.s M) =
      Slope.Binary.profileE11) {j : Fin 3 → V} (hj : j ∈ piU 3 (Jspace M)) :
    j ∈ Dtr M ↔ ∀ i, onSet (Yset M) (MovingFrame.cross F (aVec M) j i) = 0 := by
  obtain ⟨-, hKp, -⟩ := E11Bridge.e11_data hm hs hP
  constructor
  · rintro ⟨-, hc⟩ i
    exact Slope.Brent.onSet_Y_eq_zero_of_KOn M (mem_piU.1 hc i).2
  · intro hY
    refine ⟨hj, mem_piU.2 fun i => ⟨?_, mem_KOn.mpr fun t ht => ?_⟩⟩
    · rw [hKp]; exact mem_piU.1 (MovingFrame.cross_mem_Tsp hj).1 i
    · have e := congrFun (hY i) t
      simp only [onSet_apply, Slope.Brent.mem_Y_of_not_mem_Om hm ht, ↓reduceIte] at e
      exact e

/-- `dim (a·H) = 4`. -/
theorem finrank_Dker (hm : Slope.Moves alg M) (hs : Scaled M)
    (hP : (Slope.v M, Slope.g M, Slope.d M, Slope.e M, Slope.hStar M, Slope.n M, Slope.s M) =
      Slope.Binary.profileE11) : finrank F (Dker M) = 4 := by
  obtain ⟨h0, -, -, -, -, -, -, -, -, dH, -⟩ := E11Bridge.e11_data hm hs hP
  apply le_antisymm
  · have := E11KZehn.finrank_ker_cross_le h0 (Jspace M)
    rw [dH] at this
    exact this
  · let φ : V →ₗ[F] (Fin 3 → V) := LinearMap.pi fun i => LinearMap.mulLeft F (aVec M i)
    have hφ : Function.Injective φ := fun x y e => by
      have := congrFun e 0
      simpa [φ, h0] using this
    have hle : Hᴱ.map φ ≤ Dker M := by
      rintro _ ⟨x, hx, rfl⟩
      refine ⟨mem_piU.2 fun i => (mem_Hsp.1 hx).2 i, ?_⟩
      change MovingFrame.cross F (aVec M) (φ x) = 0
      funext i
      fin_cases i <;>
        simp only [φ, MovingFrame.cross_apply, LinearMap.pi_apply, LinearMap.mulLeft_apply,
          Pi.zero_apply, Matrix.cons_val, Fin.isValue, Fin.zero_eta, Fin.mk_one,
          Fin.reduceFinMk] <;> ring
    have e := LinearEquiv.finrank_eq (Submodule.equivMapOfInjective φ hφ Hᴱ)
    rw [dH] at e
    have := Submodule.finrank_mono hle
    omega

/-- **`D` is larger than four-dimensional** (Astra §4, third paragraph): `dim D ≥ 5` in the
case `(11, 21)` with `u = 2`. -/
theorem five_le_finrank_D (hm : Slope.Moves alg M) (hs : Scaled M)
    (hP : (Slope.v M, Slope.g M, Slope.d M, Slope.e M, Slope.hStar M, Slope.n M, Slope.s M) =
      Slope.Binary.profileE11) (hk : finrank F HP₁ᴱ = 11) (hu : Slope.Brent.uDim M = 2) :
    Dker M < Dtr M ∧ 5 ≤ finrank F (Dtr M) := by
  have hle : Dker M ≤ Dtr M := by
    rintro j ⟨hj, hc⟩
    refine ⟨hj, ?_⟩
    change MovingFrame.cross F (aVec M) j ∈ piU 3 (R328.Usp M)
    rw [LinearMap.mem_ker.1 hc]
    exact zero_mem _
  have hne : Dker M ≠ Dtr M := by
    intro e
    apply not_crossU hm hs hP hk hu
    intro j hj hjU
    have h1 : j ∈ Dtr M := ⟨hj, mem_piU.2 hjU⟩
    rw [← e] at h1
    exact LinearMap.mem_ker.1 h1.2
  have hlt := lt_of_le_of_ne hle hne
  have := Submodule.finrank_lt_finrank_of_lt hlt
  rw [finrank_Dker hm hs hP] at this
  exact ⟨hlt, by omega⟩

/-! ## The components of `a × j` and the direction `d` -/

/-- **Rank two from a missing linear annihilator.** If no nonzero vector of `W` has a linear
annihilator and `x ∈ W³` is a nonzero `a`-syzygy, its components span at least two
dimensions. -/
theorem two_le_finrank_span {W : Submodule F V}
    (hW : ∀ D : MvPolynomial (Fin 3) F, D.IsHomogeneous 1 → D ≠ 0 →
      ∀ v ∈ W, aeval (aVec M) D * v = 0 → v = 0)
    {x : Fin 3 → V} (hx : ∀ i, x i ∈ W) (hsum : ∑ i, aVec M i * x i = 0) (hx0 : x ≠ 0) :
    2 ≤ finrank F (Submodule.span F (Set.range x)) := by
  by_contra hlt
  have h1 : finrank F (Submodule.span F (Set.range x)) ≤ 1 := by omega
  obtain ⟨v, hv⟩ := finrank_le_one_iff.1 h1
  choose μ hμ using fun i => hv ⟨x i, Submodule.subset_span ⟨i, rfl⟩⟩
  have hxi : ∀ i, x i = μ i • (v : V) := fun i => by
    have := congrArg Subtype.val (hμ i); simpa using this.symm
  have hvW : (v : V) ∈ W := by
    have hle : Submodule.span F (Set.range x) ≤ W := by
      rw [Submodule.span_le]; rintro _ ⟨i, rfl⟩; exact hx i
    exact hle v.2
  set D : MvPolynomial (Fin 3) F := ∑ i, C (μ i) * X i with hD
  have hDh : D.IsHomogeneous 1 :=
    IsHomogeneous.sum _ _ _ fun i _ => isHomogeneous_C_mul_X (μ i) i
  have hDv : aeval (aVec M) D * (v : V) = 0 := by
    rw [← hsum, hD, map_sum, Finset.sum_mul]
    refine Finset.sum_congr rfl fun i _ => ?_
    rw [hxi i, map_mul, aeval_C, aeval_X, Algebra.algebraMap_eq_smul_one, smul_mul_assoc,
      one_mul, smul_mul_assoc, mul_smul_comm]
  by_cases hD0 : D = 0
  · apply hx0
    funext i
    have e := congrArg (eval (Pi.single i 1)) hD0
    simp [hD, Pi.single_apply] at e
    rw [hxi i, e, zero_smul, Pi.zero_apply]
  · have := hW D hDh hD0 v hvW hDv
    apply hx0
    funext i
    rw [hxi i, this, smul_zero, Pi.zero_apply]

/-- **The components of `a × j` span `U`** (Astra §4, fourth paragraph): for `j ∈ D` outside
`a·H`, otherwise `a · (a × j) = 0` would contradict the missing linear annihilator. -/
theorem span_cross_eq_U (hm : Slope.Moves alg M) (hs : Scaled M)
    (hP : (Slope.v M, Slope.g M, Slope.d M, Slope.e M, Slope.hStar M, Slope.n M, Slope.s M) =
      Slope.Binary.profileE11) (hk : finrank F HP₁ᴱ = 11) (hu : Slope.Brent.uDim M = 2)
    {j : Fin 3 → V} (hj : j ∈ Dtr M) (hc : MovingFrame.cross F (aVec M) j ≠ 0) :
    Submodule.span F (Set.range (MovingFrame.cross F (aVec M) j)) = R328.Usp M := by
  obtain ⟨-, hKp, -⟩ := E11Bridge.e11_data hm hs hP
  have hle : Submodule.span F (Set.range (MovingFrame.cross F (aVec M) j)) ≤ R328.Usp M := by
    rw [Submodule.span_le]; rintro _ ⟨i, rfl⟩; exact mem_piU.1 hj.2 i
  have hU2 : finrank F (R328.Usp M) = 2 := hu
  apply Submodule.eq_of_le_of_finrank_eq hle
  have h2 := two_le_finrank_span (M := M) (W := mulP1 (aVec M) (Jspace M))
    (fun D hD hD0 v hv hDv => no_annihilator hm hs hP hk hD hD0 hv hDv)
    (fun i => by rw [← hKp]; exact (mem_piU.1 hj.2 i).1)
    (by rw [← MovingFrame.lin_apply (K := F)]; exact MovingFrame.lin_cross j) hc
  have := Submodule.finrank_mono hle
  omega

/-- **The direction `d` is unique up to a scalar** (Astra §4, fourth paragraph, "Die eine
konstante Relation zwischen den drei Komponenten"): the constant relations `Σ dᵢ (a × j)ᵢ = 0`
form a line. -/
theorem finrank_dirs (hm : Slope.Moves alg M) (hs : Scaled M)
    (hP : (Slope.v M, Slope.g M, Slope.d M, Slope.e M, Slope.hStar M, Slope.n M, Slope.s M) =
      Slope.Binary.profileE11) (hk : finrank F HP₁ᴱ = 11) (hu : Slope.Brent.uDim M = 2)
    {j : Fin 3 → V} (hj : j ∈ Dtr M) (hc : MovingFrame.cross F (aVec M) j ≠ 0) :
    finrank F (LinearMap.ker (Fintype.linearCombination F (MovingFrame.cross F (aVec M) j))) =
      1 := by
  have r := LinearMap.finrank_range_add_finrank_ker
    (Fintype.linearCombination F (MovingFrame.cross F (aVec M) j))
  rw [Fintype.range_linearCombination, span_cross_eq_U hm hs hP hk hu hj hc] at r
  have hU2 : finrank F (R328.Usp M) = 2 := hu
  simp only [hU2, Module.finrank_fin_fun] at r
  omega

/-- Constant vectors. -/
def cst (d : Fin 3 → F) : Fin 3 → V := fun i _ => d i

/-- A triple with `x × d = 0` is `d ⊗ f`. -/
theorem eq_smul_of_cross_cst {x : Fin 3 → V} {d : Fin 3 → F} {i0 : Fin 3} (hi0 : d i0 ≠ 0)
    (hx : MovingFrame.cross F x (cst d) = 0) (i : Fin 3) (t : Fin 54) :
    x i t = d i * ((d i0)⁻¹ * x i0 t) := by
  have e0 := congrFun (congrFun hx 0) t
  have e1 := congrFun (congrFun hx 1) t
  have e2 := congrFun (congrFun hx 2) t
  simp only [MovingFrame.cross_apply, cst, Matrix.cons_val, Fin.isValue, Pi.sub_apply,
    Pi.mul_apply, Pi.zero_apply] at e0 e1 e2
  have p : x i t * d i0 = x i0 t * d i := by
    fin_cases i <;> fin_cases i0 <;>
      simp only [Fin.isValue, Fin.zero_eta, Fin.mk_one, Fin.reduceFinMk] <;>
      first | linear_combination e0 | linear_combination -e0 | linear_combination e1 |
        linear_combination -e1 | linear_combination e2 | linear_combination -e2
  rw [show x i t = x i t * d i0 * (d i0)⁻¹ by rw [mul_assoc, mul_inv_cancel₀ hi0, mul_one], p]
  ring

/-- **The direction `d` is a zero of the relation or a point of `a(Y)`** (Astra §4, fourth
paragraph, "Also ist d ein binärer Punkt oder R(d)=0"). Let `j ∈ J³` with `(a × j)_Y = 0` and
`a × j ≠ 0`, and let `d ≠ 0` be constant with `Σ dᵢ (a × j)ᵢ = 0`. Then the linear relation on
`H` vanishes at `d` (a nonzero `w ∈ T(H)` with `Σ dᵢwᵢ = 0`), or `d ∥ a(t)` for a `t ∈ Y`.
Coordinate-free proof: `j × d ∈ T(J) = a × H³`, say `j × d = a × g`; `w = g × d ∈ T(H)` and
`Σ dᵢwᵢ = 0`. If `w = 0`, then `g = d ⊗ G`, `j = a G + d ⊗ f` with `G ∈ H`, `f ∈ J`, and
`a × j = f · (a × d)`; then `f` vanishes on `Y` unless `d ∥ a(t)` there, and `J → J_Y` is
injective. -/
theorem zero_or_point (hm : Slope.Moves alg M) (hs : Scaled M)
    (hP : (Slope.v M, Slope.g M, Slope.d M, Slope.e M, Slope.hStar M, Slope.n M, Slope.s M) =
      Slope.Binary.profileE11) {j : Fin 3 → V} (hj : j ∈ piU 3 (Jspace M))
    (hY : ∀ i, onSet (Yset M) (MovingFrame.cross F (aVec M) j i) = 0)
    (hc : MovingFrame.cross F (aVec M) j ≠ 0) {d : Fin 3 → F} (hd0 : d ≠ 0)
    (hd : ∑ i, d i • MovingFrame.cross F (aVec M) j i = 0) :
    (∃ w ∈ Tsp (aVec M) Hᴱ, w ≠ 0 ∧ ∑ i, d i • w i = 0) ∨
      ∃ t ∈ Yset M, ∀ i, d i = d 0 * aVec M i t := by
  obtain ⟨h0, -⟩ := E11Bridge.e11_data hm hs hP
  have h0t : ∀ t, aVec M 0 t = 1 := fun t => congrFun h0 t
  have hjm := mem_piU.1 hj
  have hcst : ∀ (x : V) (n : Fin 3), x * cst d n = d n • x := fun x n => by
    funext t; simp [cst, mul_comm]
  have hcrossW : ∀ (W : Submodule F V) (x : Fin 3 → V), (∀ i, x i ∈ W) →
      MovingFrame.cross F x (cst d) ∈ piU 3 W := fun W x hx => mem_piU.2 fun i => by
    rw [MovingFrame.cross_apply]
    fin_cases i <;> simp only [Matrix.cons_val, Fin.isValue, Fin.zero_eta, Fin.mk_one,
      Fin.reduceFinMk, hcst] <;>
      exact Submodule.sub_mem _ (Submodule.smul_mem _ _ (hx _)) (Submodule.smul_mem _ _ (hx _))
  set v := MovingFrame.cross F j (cst d) with hv
  have hvT : v ∈ Tsp (aVec M) (Jspace M) := by
    refine ⟨hcrossW _ j hjm, ?_⟩
    change MovingFrame.lin F (aVec M) v = 0
    rw [MovingFrame.lin_apply]
    funext t
    have e := congrFun hd t
    simp only [hv, cst, MovingFrame.cross_apply, Matrix.cons_val, Fin.isValue, Pi.sub_apply, Pi.mul_apply, Pi.zero_apply, Pi.smul_apply, smul_eq_mul, Finset.sum_apply, Fin.sum_univ_three] at e ⊢
    linear_combination e
  rw [← Tsp_eq_cross hm hs hP] at hvT
  obtain ⟨g, hg, hgv⟩ := hvT
  have hgm := mem_piU.1 hg
  have hgv' : ∀ i t, MovingFrame.cross F (aVec M) g i t = v i t := fun i t => by rw [hgv]
  set w := MovingFrame.cross F g (cst d) with hw
  have hwT : w ∈ Tsp (aVec M) Hᴱ := by
    refine ⟨hcrossW _ g hgm, ?_⟩
    change MovingFrame.lin F (aVec M) w = 0
    rw [MovingFrame.lin_apply]
    funext t
    have e0 := hgv' 0 t
    have e1 := hgv' 1 t
    have e2 := hgv' 2 t
    simp only [hv, hw, cst, MovingFrame.cross_apply, Matrix.cons_val, Fin.isValue, Pi.sub_apply, Pi.mul_apply, Pi.zero_apply, Finset.sum_apply, Fin.sum_univ_three] at e0 e1 e2 ⊢
    linear_combination d 0 * e0 + d 1 * e1 + d 2 * e2
  have hdw : ∑ i, d i • w i = 0 := by
    funext t
    simp only [hw, cst, MovingFrame.cross_apply, Matrix.cons_val, Fin.isValue, Pi.sub_apply, Pi.mul_apply, Pi.zero_apply, Pi.smul_apply, smul_eq_mul, Finset.sum_apply, Fin.sum_univ_three]
    ring
  by_cases hw0 : w = 0
  swap
  · exact Or.inl ⟨w, hwT, hw0, hdw⟩
  right
  by_contra hno
  simp only [not_exists, not_and, not_forall] at hno
  obtain ⟨i0, hi0⟩ := Function.ne_iff.1 hd0
  set G : V := (d i0)⁻¹ • g i0 with hG
  have hGH : G ∈ Hᴱ := Submodule.smul_mem _ _ (hgm i0)
  have hgG : ∀ i t, g i t = d i * G t := fun i t => by
    rw [eq_smul_of_cross_cst hi0 hw0 i t]; simp [hG]
  set y : Fin 3 → V := fun i => j i - aVec M i * G with hy
  have hyJ : ∀ i, y i ∈ Jspace M := fun i => Submodule.sub_mem _ (hjm i) ((mem_Hsp.1 hGH).2 i)
  have hy0 : MovingFrame.cross F y (cst d) = 0 := by
    funext i t
    have e := hgv' i t
    fin_cases i <;>
      simp only [hy, hv, cst, MovingFrame.cross_apply, hgG, Fin.zero_eta, Fin.mk_one,
        Fin.reduceFinMk, Matrix.cons_val, Fin.isValue, Pi.sub_apply, Pi.mul_apply, Pi.zero_apply] at e ⊢ <;>
      linear_combination -e
  set f : V := (d i0)⁻¹ • y i0 with hf
  have hfJ : f ∈ Jspace M := Submodule.smul_mem _ _ (hyJ i0)
  have hjf : ∀ i t, j i t = aVec M i t * G t + d i * f t := fun i t => by
    have := eq_smul_of_cross_cst hi0 hy0 i t
    simp only [hy, Pi.sub_apply, Pi.mul_apply] at this
    simp only [hf, Pi.smul_apply, smul_eq_mul, hy, Pi.sub_apply, Pi.mul_apply]
    linear_combination this
  have hfY : onSet (Yset M) f = 0 := by
    funext t
    simp only [onSet_apply, Pi.zero_apply]
    split_ifs with ht
    swap
    · rfl
    obtain ⟨i, hi⟩ := hno t ht
    have c1 := congrFun (hY 1) t
    have c2 := congrFun (hY 2) t
    simp only [onSet_apply, ht, ↓reduceIte, MovingFrame.cross_apply, hjf, h0t, Matrix.cons_val, Fin.isValue, Pi.sub_apply, Pi.mul_apply, Pi.zero_apply] at c1 c2
    fin_cases i
    · simp [h0t] at hi
    · simp only [Fin.isValue, Fin.mk_one] at hi
      have e : f t * (d 1 - aVec M 1 t * d 0) = 0 := by linear_combination c2
      exact (mul_eq_zero.1 e).resolve_right
        (sub_ne_zero.2 fun h => hi (by rw [h, mul_comm]))
    · simp only [Fin.isValue, Fin.reduceFinMk] at hi
      have e : f t * (aVec M 2 t * d 0 - d 2) = 0 := by linear_combination c1
      exact (mul_eq_zero.1 e).resolve_right
        (sub_ne_zero.2 fun h => hi (by rw [← h, mul_comm]))
  have hf0 := eq_zero_of_onY hm hs hP hfJ hfY
  have hft : ∀ t, f t = 0 := fun t => by rw [hf0]; rfl
  apply hc
  funext i t
  fin_cases i <;>
    simp only [MovingFrame.cross_apply, hjf, hft, Fin.zero_eta, Fin.mk_one, Fin.reduceFinMk,
      Matrix.cons_val, Fin.isValue, Pi.sub_apply, Pi.mul_apply, Pi.zero_apply] <;> ring

/-- `dim T(H) = 1`: in the case `k = 11` there is exactly one linear relation on `H`. -/
theorem finrank_Tsp_H (hm : Slope.Moves alg M) (hs : Scaled M)
    (hP : (Slope.v M, Slope.g M, Slope.d M, Slope.e M, Slope.hStar M, Slope.n M, Slope.s M) =
      Slope.Binary.profileE11) (hk : finrank F HP₁ᴱ = 11) :
    finrank F (Tsp (aVec M) Hᴱ) = 1 := by
  obtain ⟨-, -, -, -, -, -, -, -, -, dH, -⟩ := E11Bridge.e11_data hm hs hP
  have hc := MovingFrame.finrank_Tsp (K := F) (a := aVec M) (J := Hᴱ)
  rw [hk, dH] at hc
  omega

/-- **A nonzero relation has at most one projective zero** (Astra §3, "eine Kombination hat
höchstens einen projektiven Nullpunkt", here for arbitrary points): by K35a. -/
theorem zero_unique (hm : Slope.Moves alg M) (hs : Scaled M)
    (hP : (Slope.v M, Slope.g M, Slope.d M, Slope.e M, Slope.hStar M, Slope.n M, Slope.s M) =
      Slope.Binary.profileE11) {w : Fin 3 → V} (hw : w ∈ Tsp (aVec M) Hᴱ) (hw0 : w ≠ 0)
    {d d' : Fin 3 → F} (hd0 : d ≠ 0) (hd : ∑ i, d i • w i = 0) (hd' : ∑ i, d' i • w i = 0) :
    ∃ μ : F, d' = μ • d := by
  obtain ⟨-, -, -, -, -, -, -, -, -, -, -, -, hK⟩ := E11Bridge.e11_data hm hs hP
  have h2 := two_le_finrank_span (M := M) (W := Jspace M)
    (fun D hD hD0 v hv hDv => (hK v hv D hD hDv).resolve_left hD0)
    (fun i => MovingFrame.Hsp_le _ (mem_piU.1 hw.1 i))
    (by rw [← MovingFrame.lin_apply (K := F)]; exact LinearMap.mem_ker.1 hw.2) hw0
  have r := LinearMap.finrank_range_add_finrank_ker (Fintype.linearCombination F w)
  rw [Fintype.range_linearCombination] at r
  simp only [Module.finrank_fin_fun] at r
  have hker : finrank F (LinearMap.ker (Fintype.linearCombination F w)) ≤ 1 := by omega
  have hdk : d ∈ LinearMap.ker (Fintype.linearCombination F w) := by
    rw [LinearMap.mem_ker, Fintype.linearCombination_apply]; exact hd
  have hdk' : d' ∈ LinearMap.ker (Fintype.linearCombination F w) := by
    rw [LinearMap.mem_ker, Fintype.linearCombination_apply]; exact hd'
  obtain ⟨v, hv⟩ := finrank_le_one_iff.1 hker
  obtain ⟨c, hc⟩ := hv ⟨d, hdk⟩
  obtain ⟨c', hc'⟩ := hv ⟨d', hdk'⟩
  have e := congrArg Subtype.val hc
  have e' := congrArg Subtype.val hc'
  simp only [Submodule.coe_smul] at e e'
  have hc0 : c ≠ 0 := by
    rintro rfl
    apply hd0
    rw [← e, zero_smul]
  refine ⟨c' * c⁻¹, ?_⟩
  rw [← e', ← e, smul_smul, mul_assoc, inv_mul_cancel₀ hc0, mul_one]

/-- **Finitely many directions** (Astra §4, fourth paragraph, "Nur endlich viele projektive d
sind möglich"): there is a vector `d₀` (a zero of the relation on `H`, or `0`) such that the
direction `d` of every `j ∈ J³` with `(a × j)_Y = 0`, `a × j ≠ 0` is a multiple of `d₀` or
parallel to `a(t)` for a `t ∈ Y`. -/
theorem dirs_finite (hm : Slope.Moves alg M) (hs : Scaled M)
    (hP : (Slope.v M, Slope.g M, Slope.d M, Slope.e M, Slope.hStar M, Slope.n M, Slope.s M) =
      Slope.Binary.profileE11) (hk : finrank F HP₁ᴱ = 11) :
    ∃ d₀ : Fin 3 → F, ∀ j ∈ piU 3 (Jspace M),
      (∀ i, onSet (Yset M) (MovingFrame.cross F (aVec M) j i) = 0) →
      MovingFrame.cross F (aVec M) j ≠ 0 → ∀ d : Fin 3 → F, d ≠ 0 →
      ∑ i, d i • MovingFrame.cross F (aVec M) j i = 0 →
      (∃ μ : F, d = μ • d₀) ∨ ∃ t ∈ Yset M, ∀ i, d i = d 0 * aVec M i t := by
  have h1 : finrank F (Tsp (aVec M) Hᴱ) = 1 := finrank_Tsp_H hm hs hP hk
  obtain ⟨w₀, hw₀0, hw₀⟩ := finrank_eq_one_iff'.1 h1
  have hw₀m := w₀.2
  have hw₀0' : (w₀ : Fin 3 → V) ≠ 0 := fun h => hw₀0 (Subtype.ext h)
  by_cases hz : ∃ d₀ : Fin 3 → F, d₀ ≠ 0 ∧ ∑ i, d₀ i • (w₀ : Fin 3 → V) i = 0
  · obtain ⟨d₀, hd₀0, hd₀⟩ := hz
    refine ⟨d₀, fun j hj hY hc d hd0 hd => ?_⟩
    rcases zero_or_point hm hs hP hj hY hc hd0 hd with ⟨w, hw, hw0, hdw⟩ | h
    · left
      obtain ⟨c, hc⟩ := hw₀ ⟨w, hw⟩
      have e := congrArg Subtype.val hc
      simp only [Submodule.coe_smul] at e
      have hc0 : c ≠ 0 := by rintro rfl; apply hw0; rw [← e, zero_smul]
      have hd' : ∑ i, d i • (w₀ : Fin 3 → V) i = 0 := by
        rw [← e] at hdw
        simp only [Pi.smul_apply, smul_comm (d _) c, ← Finset.smul_sum] at hdw
        exact (smul_eq_zero.1 hdw).resolve_left hc0
      exact zero_unique hm hs hP hw₀m hw₀0' hd₀0 hd₀ hd'
    · exact Or.inr h
  · refine ⟨0, fun j hj hY hc d hd0 hd => ?_⟩
    rcases zero_or_point hm hs hP hj hY hc hd0 hd with ⟨w, hw, hw0, hdw⟩ | h
    · exfalso
      obtain ⟨c, hc⟩ := hw₀ ⟨w, hw⟩
      have e := congrArg Subtype.val hc
      simp only [Submodule.coe_smul] at e
      have hc0 : c ≠ 0 := by rintro rfl; apply hw0; rw [← e, zero_smul]
      apply hz
      refine ⟨d, hd0, ?_⟩
      rw [← e] at hdw
      simp only [Pi.smul_apply, smul_comm (d _) c, ← Finset.smul_sum] at hdw
      exact (smul_eq_zero.1 hdw).resolve_left hc0
    · exact Or.inr h

/-! ## `dim D = 5` -/

/-- **One common direction** (Astra §4, fifth paragraph, "wegen des unendlichen Körpers …
endliche Vereinigung linearer Unterräume"): there is `e ≠ 0` with `Σ eᵢ (a × j)ᵢ = 0` for every
`j ∈ D`. -/
theorem common_dir (hm : Slope.Moves alg M) (hs : Scaled M)
    (hP : (Slope.v M, Slope.g M, Slope.d M, Slope.e M, Slope.hStar M, Slope.n M, Slope.s M) =
      Slope.Binary.profileE11) (hk : finrank F HP₁ᴱ = 11) (hu : Slope.Brent.uDim M = 2) :
    ∃ e : Fin 3 → F, e ≠ 0 ∧ ∀ j ∈ Dtr M, ∑ i, e i • MovingFrame.cross F (aVec M) j i = 0 := by
  obtain ⟨d₀, hd₀⟩ := dirs_finite hm hs hP hk
  obtain ⟨h0, -⟩ := E11Bridge.e11_data hm hs hP
  let E : Option (Fin 54) → (Fin 3 → F) := fun o => match o with
    | none => d₀
    | some t => fun i => aVec M i t
  let φ : (Fin 3 → F) → (Dtr M →ₗ[F] V) := fun e =>
    (∑ i, e i • (LinearMap.proj i).comp (MovingFrame.cross F (aVec M))).comp (Dtr M).subtype
  have hφ : ∀ e (j : Dtr M), φ e j = ∑ i, e i • MovingFrame.cross F (aVec M) (j : Fin 3 → V) i :=
    fun e j => by simp [φ]
  by_contra hno
  simp only [not_exists, not_and] at hno
  classical
  let p : Option (Fin 54) → Submodule F (Dtr M) := fun o =>
    if E o = 0 then ⊥ else LinearMap.ker (φ (E o))
  have hnt : Nontrivial (Dtr M) := by
    apply Module.nontrivial_of_finrank_pos (R := F)
    have := (five_le_finrank_D hm hs hP hk hu).2
    omega
  have hp : ∀ o, p o ≠ ⊤ := by
    intro o
    by_cases hE : E o = 0
    · simp only [p, hE, ↓reduceIte]
      exact bot_ne_top
    · simp only [p, hE, ↓reduceIte]
      intro htop
      apply hno (E o) hE
      intro j hj
      rw [← hφ (E o) ⟨j, hj⟩]
      rw [LinearMap.ker_eq_top.1 htop]
      rfl
  obtain ⟨x, hx⟩ := Submodule.exists_forall_notMem_of_forall_ne_top p hp
  have hmem : ∀ o, E o ≠ 0 → ∑ i, E o i • MovingFrame.cross F (aVec M) (x : Fin 3 → V) i = 0 →
      x ∈ p o := by
    intro o hE h
    simp only [p, hE, ↓reduceIte, LinearMap.mem_ker, hφ]
    exact h
  have hEt : ∀ t, E (some t) ≠ 0 := by
    intro t h
    have := congrFun h 0
    simp only [E, Pi.zero_apply, h0, Pi.one_apply] at this
    exact one_ne_zero this
  by_cases hc : MovingFrame.cross F (aVec M) (x : Fin 3 → V) = 0
  · exact hx (some 0) (hmem (some 0) (hEt 0) (by simp [hc]))
  have hdim := finrank_dirs hm hs hP hk hu x.2 hc
  obtain ⟨d, hd, hd0⟩ := Submodule.exists_mem_ne_zero_of_ne_bot
    (Submodule.one_le_finrank_iff.1 (le_of_eq hdim.symm))
  rw [LinearMap.mem_ker, Fintype.linearCombination_apply] at hd
  have hxm := x.2
  have hY := (mem_Dtr_iff hm hs hP hxm.1).1 hxm
  rcases hd₀ x hxm.1 hY hc d hd0 hd with ⟨μ, hμ⟩ | ⟨t, -, ht⟩
  · have hμ0 : μ ≠ 0 := by rintro rfl; apply hd0; rw [hμ, zero_smul]
    have hd₀0 : d₀ ≠ 0 := by rintro rfl; apply hd0; rw [hμ, smul_zero]
    apply hx none (hmem none hd₀0 ?_)
    have e : ∑ i, d i • MovingFrame.cross F (aVec M) (x : Fin 3 → V) i =
        μ • ∑ i, d₀ i • MovingFrame.cross F (aVec M) (x : Fin 3 → V) i := by
      rw [Finset.smul_sum]
      refine Finset.sum_congr rfl fun i _ => ?_
      rw [hμ, Pi.smul_apply, smul_eq_mul, mul_smul]
    rw [hd, eq_comm, smul_eq_zero] at e
    exact e.resolve_left hμ0
  · have hd00 : d 0 ≠ 0 := by
      intro h; apply hd0; funext i; rw [ht i, h, zero_mul, Pi.zero_apply]
    apply hx (some t) (hmem (some t) (hEt t) ?_)
    · have e : ∑ i, d i • MovingFrame.cross F (aVec M) (x : Fin 3 → V) i =
          d 0 • ∑ i, E (some t) i • MovingFrame.cross F (aVec M) (x : Fin 3 → V) i := by
        rw [Finset.smul_sum]
        refine Finset.sum_congr rfl fun i _ => ?_
        rw [ht i, mul_smul]
      rw [hd, eq_comm, smul_eq_zero] at e
      exact e.resolve_left hd00

/-- **Two elements of `D` with a common direction have proportional cross products**
(Astra §4, fifth paragraph: "Ein Basiswechsel mit mindestens drei Eigenrichtungen ist skalar").
Let `c = a × j ≠ 0`, `c' = a × j'` with `j, j' ∈ D` and `e · c = e · c' = 0`, `e ≠ 0`, `e_r ≠ 0`.
Then `c_{r+1}, c_{r+2}` is a basis of `U`, and `c'_{r+1}, c'_{r+2}` are given by a constant
`2 × 2` matrix `B`. At a point `t` with `a(t) × e ≠ 0`, both `c(t)` and `c'(t)` are parallel to
`a(t) × e`, so `(c_{r+1}(t), c_{r+2}(t))` is an eigenvector of `B`. Three pairwise independent
such eigenvectors make `B` scalar. If there are no three, a nonzero `u ∈ U` and a nonzero linear
form vanishing at `e` (through a second class `s'`, or arbitrary) give `ℓ(a)·u = 0`, against the
missing linear annihilator. -/
theorem cross_smul (hm : Slope.Moves alg M) (hs : Scaled M)
    (hP : (Slope.v M, Slope.g M, Slope.d M, Slope.e M, Slope.hStar M, Slope.n M, Slope.s M) =
      Slope.Binary.profileE11) (hk : finrank F HP₁ᴱ = 11) (hu : Slope.Brent.uDim M = 2)
    {e : Fin 3 → F} (he : e ≠ 0) {j j' : Fin 3 → V} (hj : j ∈ Dtr M) (hj' : j' ∈ Dtr M)
    (hc : MovingFrame.cross F (aVec M) j ≠ 0)
    (hej : ∑ i, e i • MovingFrame.cross F (aVec M) j i = 0)
    (hej' : ∑ i, e i • MovingFrame.cross F (aVec M) j' i = 0) :
    ∃ β : F, MovingFrame.cross F (aVec M) j' = β • MovingFrame.cross F (aVec M) j := by
  obtain ⟨-, hKp, -⟩ := E11Bridge.e11_data hm hs hP
  have hspanU := span_cross_eq_U hm hs hP hk hu hj hc
  set c := MovingFrame.cross F (aVec M) j with hcdef
  set c' := MovingFrame.cross F (aVec M) j' with hc'def
  have hU2 : finrank F (R328.Usp M) = 2 := hu
  have hcU : ∀ i, c i ∈ R328.Usp M := fun i => mem_piU.1 hj.2 i
  have hc'U : ∀ i, c' i ∈ R328.Usp M := fun i => mem_piU.1 hj'.2 i
  obtain ⟨r, hr⟩ := Function.ne_iff.1 he
  have hr' : e r ≠ 0 := hr
  have hrel : ∀ x : Fin 3 → V, ∑ i, e i • x i = 0 → ∀ t,
      x r t = -((e r)⁻¹ * (e (r + 1) * x (r + 1) t + e (r + 2) * x (r + 2) t)) := by
    intro x hx t
    rw [sum_rot _ r] at hx
    have h := congrFun hx t
    simp only [Pi.add_apply, Pi.smul_apply, smul_eq_mul, Pi.zero_apply] at h
    rw [← mul_right_inj' hr']
    rw [mul_neg, ← mul_assoc, mul_inv_cancel₀ hr', one_mul]
    linear_combination h
  have hcr := hrel c hej
  have hc'r := hrel c' hej'
  have hE : ∀ x : Fin 3 → V, ∑ i, e i • x i = 0 → ∀ t, ∑ i, e i * x i t = 0 := by
    intro x hx t
    have h := congrFun hx t
    simpa [Finset.sum_apply] using h
  have hA : ∀ (x : Fin 3 → V) t, ∑ i, MovingFrame.cross F (aVec M) x i t * aVec M i t = 0 := by
    intro x t
    have h := congrFun (MovingFrame.lin_cross (K := F) (a := aVec M) x) t
    rw [MovingFrame.lin_apply] at h
    simpa [Finset.sum_apply, mul_comm] using h
  have hEc : ∀ t, ∑ i, c i t * e i = 0 := fun t => by
    rw [← hE c hej t]; exact Finset.sum_congr rfl fun i _ => mul_comm _ _
  have hEc' : ∀ t, ∑ i, c' i t * e i = 0 := fun t => by
    rw [← hE c' hej' t]; exact Finset.sum_congr rfl fun i _ => mul_comm _ _
  have hparN : ∀ t, Par (fun i => c i t) (crs3 (fun i => aVec M i t) e) := fun t =>
    par_of_perp (hA j t) (hEc t)
  have hparN' : ∀ t, Par (fun i => c' i t) (crs3 (fun i => aVec M i t) e) := fun t =>
    par_of_perp (hA j' t) (hEc' t)
  -- the pair basis of `U`
  have hcr' : c r = (-((e r)⁻¹ * e (r + 1))) • c (r + 1) + (-((e r)⁻¹ * e (r + 2))) • c (r + 2) := by
    funext t
    rw [hcr t]
    simp only [Pi.add_apply, Pi.smul_apply, smul_eq_mul]
    ring
  have hspan2 : Submodule.span F {c (r + 1), c (r + 2)} = R328.Usp M := by
    apply le_antisymm
    · rw [Submodule.span_le]
      rintro _ (rfl | rfl)
      · exact hcU _
      · exact hcU _
    · rw [← hspanU, Submodule.span_le]
      rintro _ ⟨i, rfl⟩
      rcases fin3_cases r i with h | h | h <;> rw [h]
      · rw [hcr']
        exact add_mem (Submodule.smul_mem _ _ (Submodule.subset_span (Set.mem_insert _ _)))
          (Submodule.smul_mem _ _ (Submodule.subset_span (Set.mem_insert_of_mem _ rfl)))
      · exact Submodule.subset_span (Set.mem_insert _ _)
      · exact Submodule.subset_span (Set.mem_insert_of_mem _ rfl)
  have hli : LinearIndependent F ![c (r + 1), c (r + 2)] := by
    rw [linearIndependent_iff_card_eq_finrank_span, Set.finrank, Matrix.range_cons_cons_empty,
      hspan2, hU2]
    simp
  obtain ⟨α, β, hαβ⟩ := Submodule.mem_span_pair.1 (show c' (r + 1) ∈
    Submodule.span F {c (r + 1), c (r + 2)} by rw [hspan2]; exact hc'U _)
  obtain ⟨γ, δ, hγδ⟩ := Submodule.mem_span_pair.1 (show c' (r + 2) ∈
    Submodule.span F {c (r + 1), c (r + 2)} by rw [hspan2]; exact hc'U _)
  have hαβt : ∀ t, c' (r + 1) t = α * c (r + 1) t + β * c (r + 2) t := fun t => by
    rw [← hαβ]; rfl
  have hγδt : ∀ t, c' (r + 2) t = γ * c (r + 1) t + δ * c (r + 2) t := fun t => by
    rw [← hγδ]; rfl
  -- the eigen condition
  have heig : ∀ t, crs3 (fun i => aVec M i t) e ≠ 0 →
      β * c (r + 2) t ^ 2 + (α - δ) * (c (r + 1) t * c (r + 2) t) - γ * c (r + 1) t ^ 2 = 0 := by
    intro t hn
    have h1 := par_trans (hparN t) (par_symm (hparN' t)) hn (r + 1) (r + 2)
    rw [hαβt, hγδt] at h1
    linear_combination -h1
  -- points where `c` vanishes
  have hG : ∀ t, (fun i => c i t) ≠ 0 → ¬(c (r + 1) t = 0 ∧ c (r + 2) t = 0) := by
    rintro t hct ⟨h1, h2⟩
    apply hct
    funext i
    rcases fin3_cases r i with h | h | h <;> rw [h]
    · rw [Pi.zero_apply, hcr t, h1, h2]; ring
    · exact h1
    · exact h2
  -- points with `a(t) ∥ e`
  have hN : ∀ t (g : Fin 3 → F), crs3 (fun i => aVec M i t) e = 0 →
      ∑ i, crs3 e g i * aVec M i t = 0 := by
    intro t g hn
    have h := dot_crs3 (fun i => aVec M i t) e g
    rw [h, hn]
    simp
  -- two points of one class
  have hL : ∀ t s, (fun i => c i t) ≠ 0 → (fun i => c i s) ≠ 0 →
      c (r + 1) t * c (r + 2) s = c (r + 2) t * c (r + 1) s →
      ∑ i, crs3 e (fun i => aVec M i s) i * aVec M i t = 0 := by
    intro t s ht hs hmn
    have hts : Par (fun i => c i t) (fun i => c i s) :=
      par_of_minor hr' (hE c hej t) (hE c hej s) hmn
    have h1 := par_trans (par_symm (hparN t)) hts ht
    have h2 := par_trans h1 (hparN s) hs
    have h3 := det_zero_of_par_crs h2 he
    rw [← h3]
    exact Finset.sum_congr rfl fun i _ => mul_comm _ _
  -- the annihilator contradiction
  have ann : ∀ g : Fin 3 → F, crs3 e g ≠ 0 → ∀ μ ν : F, ¬(μ = 0 ∧ ν = 0) →
      (∀ t, μ * c (r + 1) t + ν * c (r + 2) t = 0 ∨ ∑ i, crs3 e g i * aVec M i t = 0) →
      False := by
    intro g hg μ ν hμν hall
    set u : V := μ • c (r + 1) + ν • c (r + 2) with hudef
    have huU : u ∈ R328.Usp M :=
      add_mem (Submodule.smul_mem _ _ (hcU _)) (Submodule.smul_mem _ _ (hcU _))
    have huS : u ∈ mulP1 (aVec M) (Jspace M) := by rw [← hKp]; exact huU.1
    have hu0 : u ≠ 0 := fun h0 => hμν (LinearIndependent.pair_iff.1 hli μ ν h0)
    set D : MvPolynomial (Fin 3) F := ∑ i, C (crs3 e g i) * X i with hD
    have hDh : D.IsHomogeneous 1 :=
      IsHomogeneous.sum _ _ _ fun i _ => isHomogeneous_C_mul_X (crs3 e g i) i
    have hD0 : D ≠ 0 := by
      intro h
      apply hg
      funext i
      have e := congrArg (eval (Pi.single i 1)) h
      simp [hD, Pi.single_apply] at e
      simpa using e
    apply hu0
    refine no_annihilator hm hs hP hk hDh hD0 huS ?_
    funext t
    have haev : (aeval (aVec M) D) t = ∑ i, crs3 e g i * aVec M i t := by
      simp [hD, Finset.sum_apply, Algebra.algebraMap_eq_smul_one]
    simp only [Pi.mul_apply, haev, Pi.zero_apply, hudef, Pi.add_apply, Pi.smul_apply,
      smul_eq_mul]
    rcases hall t with h | h
    · rw [h, mul_zero]
    · rw [h, zero_mul]
  have hg₀ : crs3 e (Pi.single (r + 1) 1) ≠ 0 := fun h =>
    hr' (by rw [← crs3_single e r, h]; rfl)
  -- three pairwise independent eigenvectors
  have key : ∃ t₁ t₂ t₃ : Fin 54,
      crs3 (fun i => aVec M i t₁) e ≠ 0 ∧ crs3 (fun i => aVec M i t₂) e ≠ 0 ∧
      crs3 (fun i => aVec M i t₃) e ≠ 0 ∧
      c (r + 1) t₁ * c (r + 2) t₂ - c (r + 1) t₂ * c (r + 2) t₁ ≠ 0 ∧
      c (r + 1) t₁ * c (r + 2) t₃ - c (r + 1) t₃ * c (r + 2) t₁ ≠ 0 ∧
      c (r + 1) t₂ * c (r + 2) t₃ - c (r + 1) t₃ * c (r + 2) t₂ ≠ 0 := by
    by_contra H3
    simp only [not_exists, not_and, not_not] at H3
    by_cases hA' : ∃ s, crs3 (fun i => aVec M i s) e ≠ 0 ∧ (fun i => c i s) ≠ 0
    · obtain ⟨s, hns, hcs⟩ := hA'
      have hGs := hG s hcs
      by_cases hB : ∃ s', crs3 (fun i => aVec M i s') e ≠ 0 ∧ (fun i => c i s') ≠ 0 ∧
          c (r + 1) s * c (r + 2) s' - c (r + 1) s' * c (r + 2) s ≠ 0
      · obtain ⟨s', hns', hcs', hm'⟩ := hB
        refine ann (fun i => aVec M i s') ?_ (c (r + 2) s) (-c (r + 1) s) ?_ ?_
        · rw [crs3_anti]; exact neg_ne_zero.2 hns'
        · rintro ⟨h1, h2⟩; exact hGs ⟨neg_eq_zero.1 h2, h1⟩
        · intro t
          by_cases hct : (fun i => c i t) = 0
          · left
            have h1 := congrFun hct (r + 1)
            have h2 := congrFun hct (r + 2)
            simp only [Pi.zero_apply] at h1 h2
            rw [h1, h2]; ring
          by_cases hnt : crs3 (fun i => aVec M i t) e = 0
          · right; exact hN t _ hnt
          by_cases hts : c (r + 1) s * c (r + 2) t - c (r + 1) t * c (r + 2) s = 0
          · left; linear_combination -hts
          · right
            have h23 := H3 s s' t hns hns' hnt hm' hts
            exact hL t s' hct hcs' (by linear_combination -h23)
      · simp only [not_exists, not_and, not_not] at hB
        refine ann (Pi.single (r + 1) 1) hg₀ (c (r + 2) s) (-c (r + 1) s) ?_ ?_
        · rintro ⟨h1, h2⟩; exact hGs ⟨neg_eq_zero.1 h2, h1⟩
        · intro t
          by_cases hct : (fun i => c i t) = 0
          · left
            have h1 := congrFun hct (r + 1)
            have h2 := congrFun hct (r + 2)
            simp only [Pi.zero_apply] at h1 h2
            rw [h1, h2]; ring
          by_cases hnt : crs3 (fun i => aVec M i t) e = 0
          · right; exact hN t _ hnt
          · left
            have h := hB t hnt hct
            linear_combination -h
    · refine ann (Pi.single (r + 1) 1) hg₀ 1 0 (by simp) ?_
      intro t
      by_cases hct : (fun i => c i t) = 0
      · left
        have h1 := congrFun hct (r + 1)
        simp only [Pi.zero_apply] at h1
        rw [h1]; ring
      by_cases hnt : crs3 (fun i => aVec M i t) e = 0
      · right; exact hN t _ hnt
      · exact absurd ⟨t, hnt, hct⟩ hA'
  obtain ⟨t₁, t₂, t₃, hn1, hn2, hn3, m12, m13, m23⟩ := key
  obtain ⟨hβ, hαδ, hγ⟩ := quad_zero (x := ![c (r + 1) t₁, c (r + 1) t₂, c (r + 1) t₃])
    (y := ![c (r + 2) t₁, c (r + 2) t₂, c (r + 2) t₃]) (by simpa using m12) (by simpa using m13)
    (by simpa using m23) (β := β) (δ := α - δ) (γ := γ) (fun k => by
      fin_cases k
      · simpa using heig t₁ hn1
      · simpa using heig t₂ hn2
      · simpa using heig t₃ hn3)
  have hδ : δ = α := by linear_combination -hαδ
  refine ⟨α, ?_⟩
  funext i t
  simp only [Pi.smul_apply, smul_eq_mul]
  rcases fin3_cases r i with h | h | h <;> rw [h]
  · rw [hc'r t, hcr t, hαβt, hγδt, hβ, hγ, hδ]; ring
  · rw [hαβt, hβ]; ring
  · rw [hγδt, hγ, hδ]; ring

/-- **`dim D = 5`** (Astra §4, fifth paragraph, "Also gibt es nur eine Klasse bis auf
Skalierung"): in the case `(11, 21)` with `u = 2`, `D = a·H ⊕ F·j₁`. -/
theorem finrank_D (hm : Slope.Moves alg M) (hs : Scaled M)
    (hP : (Slope.v M, Slope.g M, Slope.d M, Slope.e M, Slope.hStar M, Slope.n M, Slope.s M) =
      Slope.Binary.profileE11) (hk : finrank F HP₁ᴱ = 11) (hu : Slope.Brent.uDim M = 2) :
    finrank F (Dtr M) = 5 := by
  obtain ⟨hlt, h5⟩ := five_le_finrank_D hm hs hP hk hu
  obtain ⟨j₁, hj₁, hj₁n⟩ := IsConcreteLE.exists_of_lt hlt
  have hc₁ : MovingFrame.cross F (aVec M) j₁ ≠ 0 := fun h => hj₁n ⟨hj₁.1, h⟩
  obtain ⟨e, he, hed⟩ := common_dir hm hs hP hk hu
  have hle : Dtr M ≤ Dker M ⊔ F ∙ j₁ := by
    intro j hj
    obtain ⟨β, hβ⟩ := cross_smul hm hs hP hk hu he hj₁ hj hc₁ (hed j₁ hj₁) (hed j hj)
    have hk' : j - β • j₁ ∈ Dker M := by
      refine ⟨Submodule.sub_mem _ hj.1 (Submodule.smul_mem _ _ hj₁.1), ?_⟩
      change MovingFrame.cross F (aVec M) (j - β • j₁) = 0
      rw [map_sub, map_smul, hβ, sub_self]
    rw [Submodule.mem_sup]
    exact ⟨_, hk', β • j₁, Submodule.mem_span_singleton.2 ⟨β, rfl⟩, by abel⟩
  have h1 := Submodule.finrank_mono hle
  have h2 := Submodule.finrank_add_le_finrank_add_finrank (Dker M) (F ∙ j₁)
  have h3 := finrank_span_singleton (K := F) (fun h : j₁ = 0 => hc₁ (by rw [h, map_zero]))
  rw [finrank_Dker hm hs hP] at h2
  omega

/-! ## Step 2(d): the symmetric matrix -/

/-- On `Y` an element of `D` is parallel to `a`: `jₖ(t) = aₖ(t) j₀(t)`. -/
theorem col_on_Y (hm : Slope.Moves alg M) (hs : Scaled M)
    (hP : (Slope.v M, Slope.g M, Slope.d M, Slope.e M, Slope.hStar M, Slope.n M, Slope.s M) =
      Slope.Binary.profileE11) {x : Fin 3 → V} (hx : x ∈ Dtr M) {t : Fin 54} (ht : t ∈ Yset M)
    (k : Fin 3) : x k t = aVec M k t * x 0 t := by
  obtain ⟨h0, -⟩ := E11Bridge.e11_data hm hs hP
  have hY := (mem_Dtr_iff hm hs hP hx.1).1 hx
  have c1 := congrFun (hY 1) t
  have c2 := congrFun (hY 2) t
  simp only [onSet_apply, ht, ↓reduceIte, MovingFrame.cross_apply, Matrix.cons_val,
    Pi.sub_apply, Pi.mul_apply, Fin.isValue, Pi.zero_apply] at c1 c2
  have e0 : aVec M 0 t = 1 := congrFun h0 t
  rw [e0] at c1 c2
  fin_cases k
  · simp [e0]
  · simp only [Fin.mk_one, Fin.isValue]; linear_combination c2
  · simp only [Fin.reduceFinMk, Fin.isValue]; linear_combination -c1

/-- `dim S_Y = 21 − u = 19`. -/
theorem finrank_SY (hm : Slope.Moves alg M) (hs : Scaled M)
    (hP : (Slope.v M, Slope.g M, Slope.d M, Slope.e M, Slope.hStar M, Slope.n M, Slope.s M) =
      Slope.Binary.profileE11) (hu : Slope.Brent.uDim M = 2) :
    finrank F ((mulP1 (aVec M) (Jspace M)).map (onSet (Yset M))) = 19 := by
  obtain ⟨-, hKp, -, -, -, -, -, dS, -⟩ := E11Bridge.e11_data hm hs hP
  have hker : mulP1 (aVec M) (Jspace M) ⊓ LinearMap.ker (onSet (Yset M)) = R328.Usp M := by
    ext x
    constructor
    · rintro ⟨hx, hx0⟩
      refine ⟨by rw [hKp]; exact hx, mem_KOn.mpr fun t ht => ?_⟩
      have e := congrFun (LinearMap.mem_ker.1 hx0) t
      simp only [onSet_apply, Slope.Brent.mem_Y_of_not_mem_Om hm ht, ↓reduceIte,
        Pi.zero_apply] at e
      exact e
    · rintro ⟨hx, hx0⟩
      exact ⟨by rw [← hKp]; exact hx,
        LinearMap.mem_ker.2 (Slope.Brent.onSet_Y_eq_zero_of_KOn M hx0)⟩
  have e := MovingFrame.finrank_map_add_inf_ker (onSet (Yset M)) (mulP1 (aVec M) (Jspace M))
  rw [hker, dS] at e
  have hU2 : finrank F (R328.Usp M) = 2 := hu
  omega

/-- The triples in `J³` orthogonal to `a` on `Y` form a space of dimension `33 − 19 = 14`. -/
theorem finrank_K0 (hm : Slope.Moves alg M) (hs : Scaled M)
    (hP : (Slope.v M, Slope.g M, Slope.d M, Slope.e M, Slope.hStar M, Slope.n M, Slope.s M) =
      Slope.Binary.profileE11) (hu : Slope.Brent.uDim M = 2) :
    finrank F ↥(piU 3 (Jspace M) ⊓
      LinearMap.ker ((onSet (Yset M)).comp (MovingFrame.lin F (aVec M)))) = 14 := by
  obtain ⟨-, -, -, -, -, -, dJ, -⟩ := E11Bridge.e11_data hm hs hP
  have e := MovingFrame.finrank_map_add_inf_ker
    ((onSet (Yset M)).comp (MovingFrame.lin F (aVec M))) (piU 3 (Jspace M))
  rw [Submodule.map_comp, MovingFrame.map_lin, finrank_SY hm hs hP hu, MovingFrame.finrank_piU,
    dJ] at e
  omega

/-- **Step 2(d), existence** (Astra §4, sixth paragraph): there is a nonzero symmetric matrix `N`
of elements of `J` with all columns in `D`. The antisymmetric differences of `N ∈ D³` are
orthogonal to `a` on `Y`; the source has dimension `15`, the target `14`. -/
theorem exists_sym (hm : Slope.Moves alg M) (hs : Scaled M)
    (hP : (Slope.v M, Slope.g M, Slope.d M, Slope.e M, Slope.hStar M, Slope.n M, Slope.s M) =
      Slope.Binary.profileE11) (hk : finrank F HP₁ᴱ = 11) (hu : Slope.Brent.uDim M = 2) :
    ∃ N : Fin 3 → Fin 3 → V, N ≠ 0 ∧ (∀ l, N l ∈ Dtr M) ∧ ∀ k l, N l k = N k l := by
  have hle : (piU 3 (Dtr M)).map (anti (K := F)) ≤ piU 3 (Jspace M) ⊓
      LinearMap.ker ((onSet (Yset M)).comp (MovingFrame.lin F (aVec M))) := by
    rintro _ ⟨N, hN, rfl⟩
    have hNm := mem_piU.1 hN
    have hJ : ∀ l k, N l k ∈ Jspace M := fun l k => mem_piU.1 (hNm l).1 k
    refine ⟨mem_piU.2 fun i => ?_, ?_⟩
    · fin_cases i <;> simp only [anti, LinearMap.coe_mk, AddHom.coe_mk, Fin.zero_eta,
        Fin.mk_one, Fin.reduceFinMk, Fin.isValue, Matrix.cons_val] <;>
        exact Submodule.sub_mem _ (hJ _ _) (hJ _ _)
    · rw [SetLike.mem_coe, LinearMap.mem_ker, LinearMap.comp_apply, MovingFrame.lin_apply]
      funext t
      simp only [onSet_apply, Pi.zero_apply]
      split_ifs with ht
      · have hc := fun l k => col_on_Y hm hs hP (hNm l) ht k
        simp only [Finset.sum_apply, Pi.mul_apply, Fin.sum_univ_three, anti, LinearMap.coe_mk,
          AddHom.coe_mk, Matrix.cons_val, Fin.isValue, Pi.sub_apply]
        obtain ⟨h0, -⟩ := E11Bridge.e11_data hm hs hP
        have e0 : aVec M 0 t = 1 := congrFun h0 t
        rw [hc 2 1, hc 1 2, hc 0 2, hc 0 1, e0]
        ring
      · rfl
  have e := MovingFrame.finrank_map_add_inf_ker (anti (K := F) (A := Fin 54 → F))
    (piU 3 (Dtr M))
  rw [MovingFrame.finrank_piU, finrank_D hm hs hP hk hu] at e
  have h14 := Submodule.finrank_mono hle
  rw [finrank_K0 hm hs hP hu] at h14
  have hpos : 1 ≤ finrank F ↥(piU 3 (Dtr M) ⊓ LinearMap.ker (anti (K := F) (A := Fin 54 → F))) := by
    omega
  obtain ⟨N, hN, hN0⟩ := Submodule.exists_mem_ne_zero_of_ne_bot
    (Submodule.one_le_finrank_iff.1 hpos)
  have ha := LinearMap.mem_ker.1 hN.2
  have a0 : N 2 1 = N 1 2 := sub_eq_zero.1 (by simpa [anti] using congrFun ha 0)
  have a1 : N 0 2 = N 2 0 := sub_eq_zero.1 (by simpa [anti] using congrFun ha 1)
  have a2 : N 1 0 = N 0 1 := sub_eq_zero.1 (by simpa [anti] using congrFun ha 2)
  refine ⟨N, hN0, fun l => mem_piU.1 hN.1 l, fun k l => ?_⟩
  fin_cases k <;> fin_cases l <;>
    simp only [Fin.zero_eta, Fin.mk_one, Fin.reduceFinMk, Fin.isValue] <;>
    first | exact a0 | exact a0.symm | exact a1 | exact a1.symm | exact a2 | exact a2.symm

/-- **On `Y` the matrix is a multiple of `a aᵀ`** (Astra §4, sixth paragraph, "Auf W_P ist M
ein Vielfaches von PPᵀ"). -/
theorem sym_on_Y (hm : Slope.Moves alg M) (hs : Scaled M)
    (hP : (Slope.v M, Slope.g M, Slope.d M, Slope.e M, Slope.hStar M, Slope.n M, Slope.s M) =
      Slope.Binary.profileE11) {N : Fin 3 → Fin 3 → V} (hN : ∀ l, N l ∈ Dtr M)
    (hsym : ∀ k l, N l k = N k l) {t : Fin 54} (ht : t ∈ Yset M) (k l : Fin 3) :
    N l k t = N 0 0 t * aVec M k t * aVec M l t := by
  rw [col_on_Y hm hs hP (hN l) ht k, hsym 0 l, col_on_Y hm hs hP (hN 0) ht l]
  ring

/-- `N x` on `Y`, first component: `N₀₀ · (a · x)`. -/
theorem Nx_on_Y (hm : Slope.Moves alg M) (hs : Scaled M)
    (hP : (Slope.v M, Slope.g M, Slope.d M, Slope.e M, Slope.hStar M, Slope.n M, Slope.s M) =
      Slope.Binary.profileE11) {N : Fin 3 → Fin 3 → V} (hN : ∀ l, N l ∈ Dtr M)
    (hsym : ∀ k l, N l k = N k l) {t : Fin 54} (ht : t ∈ Yset M) (z : Fin 3 → F) :
    Fintype.linearCombination F N z 0 t = N 0 0 t * ∑ l, z l * aVec M l t := by
  obtain ⟨h0, -⟩ := E11Bridge.e11_data hm hs hP
  have e0 : aVec M 0 t = 1 := congrFun h0 t
  rw [Fintype.linearCombination_apply, Finset.mul_sum]
  simp only [Finset.sum_apply, Pi.smul_apply, smul_eq_mul]
  refine Finset.sum_congr rfl fun l _ => ?_
  rw [sym_on_Y hm hs hP hN hsym ht 0 l, e0]
  ring

/-- Elements of `a·H`: `y = a·y₀` with `y₀ ∈ H`. -/
theorem mem_Dker_iff (hm : Slope.Moves alg M) (hs : Scaled M)
    (hP : (Slope.v M, Slope.g M, Slope.d M, Slope.e M, Slope.hStar M, Slope.n M, Slope.s M) =
      Slope.Binary.profileE11) {y : Fin 3 → V} (hy : y ∈ Dker M) :
    y 0 ∈ Hᴱ ∧ ∀ k, y k = aVec M k * y 0 := by
  obtain ⟨h0, -⟩ := E11Bridge.e11_data hm hs hP
  have hc : MovingFrame.cross F (aVec M) y = 0 := LinearMap.mem_ker.1 hy.2
  have e1 := congrFun hc 1
  have e2 := congrFun hc 2
  simp only [MovingFrame.cross_apply, Matrix.cons_val, Pi.zero_apply, h0, one_mul,
    Fin.isValue] at e1 e2
  have hk : ∀ k, y k = aVec M k * y 0 := by
    intro k
    fin_cases k
    · simp [h0]
    · simp only [Fin.mk_one, Fin.isValue]; linear_combination e2
    · simp only [Fin.reduceFinMk, Fin.isValue]; linear_combination -e1
  have hym := mem_piU.1 hy.1
  exact ⟨mem_Hsp.2 ⟨hym 0, fun i => by rw [← hk i]; exact hym i⟩, hk⟩

/-- **Rank two is impossible** (Astra §4, seventh paragraph): for a symmetric `N` with columns
in `D`, the map `x ↦ N x` does not have rank two. Its image meets `a·H` in some `a h ≠ 0`; on `Y`
all values are carried where `a · x₀ = 0` (`x₀` spanning the kernel), so `(x₀ · a) h ∈ J`
vanishes on `Y`, against K35a. -/
theorem rank_ne_two (hm : Slope.Moves alg M) (hs : Scaled M)
    (hP : (Slope.v M, Slope.g M, Slope.d M, Slope.e M, Slope.hStar M, Slope.n M, Slope.s M) =
      Slope.Binary.profileE11) (hk : finrank F HP₁ᴱ = 11) (hu : Slope.Brent.uDim M = 2)
    {N : Fin 3 → Fin 3 → V} (hN : ∀ l, N l ∈ Dtr M) (hsym : ∀ k l, N l k = N k l) :
    finrank F (LinearMap.range (Fintype.linearCombination F N)) ≠ 2 := by
  intro h2
  obtain ⟨h0, -, -, -, -, -, -, -, -, -, -, -, hK⟩ := E11Bridge.e11_data hm hs hP
  set φ := Fintype.linearCombination F N with hφdef
  have hrange : LinearMap.range φ ≤ Dtr M := by
    rw [hφdef, Fintype.range_linearCombination, Submodule.span_le]
    rintro _ ⟨l, rfl⟩
    exact hN l
  have hDle : Dker M ≤ Dtr M := (five_le_finrank_D hm hs hP hk hu).1.le
  have e := Submodule.finrank_sup_add_finrank_inf_eq (LinearMap.range φ) (Dker M)
  have hsup := Submodule.finrank_mono (sup_le hrange hDle)
  rw [finrank_D hm hs hP hk hu] at hsup
  rw [h2, finrank_Dker hm hs hP] at e
  have hpos : 1 ≤ finrank F ↥(LinearMap.range φ ⊓ Dker M) := by omega
  obtain ⟨y, ⟨⟨x, rfl⟩, hyK⟩, hy0⟩ := Submodule.exists_mem_ne_zero_of_ne_bot
    (Submodule.one_le_finrank_iff.1 hpos)
  have r := LinearMap.finrank_range_add_finrank_ker φ
  rw [h2, Module.finrank_fin_fun] at r
  obtain ⟨x₀, hx₀, hx₀0⟩ := Submodule.exists_mem_ne_zero_of_ne_bot
    (Submodule.one_le_finrank_iff.1 (by omega : 1 ≤ finrank F ↥(LinearMap.ker φ)))
  obtain ⟨hH, hyk⟩ := mem_Dker_iff hm hs hP hyK
  set h := φ x 0 with hhdef
  have hh0 : h ≠ 0 := fun h' => hy0 (funext fun k => by rw [hyk k, h', mul_zero]; rfl)
  have hx₀Y : ∀ t ∈ Yset M, N 0 0 t * ∑ l, x₀ l * aVec M l t = 0 := by
    intro t ht
    rw [← Nx_on_Y hm hs hP hN hsym ht x₀, LinearMap.mem_ker.1 hx₀]
    rfl
  set ℓ : MvPolynomial (Fin 3) F := ∑ i, C (x₀ i) * X i with hℓ
  have hℓh : ℓ.IsHomogeneous 1 := IsHomogeneous.sum _ _ _ fun i _ => isHomogeneous_C_mul_X _ i
  have haev : ∀ t, (aeval (aVec M) ℓ) t = ∑ i, x₀ i * aVec M i t := fun t => by
    simp [hℓ, Finset.sum_apply, Algebra.algebraMap_eq_smul_one]
  have hfJ : aeval (aVec M) ℓ * h ∈ Jspace M :=
    MovingFrame.mulP1_Hsp_le _ (MovingFrame.aeval_lin_mul_mem hℓh hH)
  have hfY : onSet (Yset M) (aeval (aVec M) ℓ * h) = 0 := by
    funext t
    simp only [onSet_apply, Pi.zero_apply]
    split_ifs with ht
    · rw [Pi.mul_apply, haev, hhdef, Nx_on_Y hm hs hP hN hsym ht x]
      linear_combination (∑ l, x l * aVec M l t) * hx₀Y t ht
    · rfl
  have hf0 := eq_zero_of_onY hm hs hP hfJ hfY
  rcases hK h (MovingFrame.Hsp_le _ hH) ℓ hℓh hf0 with hl0 | hh
  · apply hx₀0
    funext i
    have e := congrArg (eval (Pi.single i 1)) hl0
    simp [hℓ, Pi.single_apply] at e
    simpa using e
  · exact hh0 hh

/-- Symmetry of `N`: `xᵀ (N y) = yᵀ (N x)`. -/
theorem sym_pair {N : Fin 3 → Fin 3 → V} (hsym : ∀ k l, N l k = N k l) (x y : Fin 3 → F) :
    ∑ k, x k • Fintype.linearCombination F N y k =
      ∑ k, y k • Fintype.linearCombination F N x k := by
  simp only [Fintype.linearCombination_apply, Finset.sum_apply, Pi.smul_apply, Finset.smul_sum,
    smul_smul]
  rw [Finset.sum_comm]
  refine Finset.sum_congr rfl fun k _ => Finset.sum_congr rfl fun l _ => ?_
  rw [hsym]
  congr 1
  ring

/-- **Rank one** (Astra §4, seventh paragraph, the remaining special case): if `x ↦ N x` has
rank one, there is a nonzero `f ∈ J` and a nonzero constant vector `c` such that on `Y` the
function `f` is carried only at places `t` where `a(t)` is parallel to `c`. -/
theorem rank_one (hm : Slope.Moves alg M) (hs : Scaled M)
    (hP : (Slope.v M, Slope.g M, Slope.d M, Slope.e M, Slope.hStar M, Slope.n M, Slope.s M) =
      Slope.Binary.profileE11)
    {N : Fin 3 → Fin 3 → V} (hN : ∀ l, N l ∈ Dtr M) (hsym : ∀ k l, N l k = N k l)
    (h1 : finrank F (LinearMap.range (Fintype.linearCombination F N)) = 1) :
    ∃ c : Fin 3 → F, c ≠ 0 ∧ ∃ f ∈ Jspace M, f ≠ 0 ∧
      ∀ t ∈ Yset M, f t ≠ 0 → ∀ k, c k = c 0 * aVec M k t := by
  set φ := Fintype.linearCombination F N with hφdef
  have hrange : LinearMap.range φ ≤ Dtr M := by
    rw [hφdef, Fintype.range_linearCombination, Submodule.span_le]
    rintro _ ⟨l, rfl⟩
    exact hN l
  obtain ⟨v, hv0, hv⟩ := finrank_eq_one_iff'.1 h1
  have hcol : ∀ l, ∃ c : F, c • (v : Fin 3 → V) = N l := fun l => by
    obtain ⟨c, hc⟩ := hv ⟨N l, LinearMap.mem_range.2 ⟨Pi.single l 1, by
      rw [hφdef, Fintype.linearCombination_apply_single, one_smul]⟩⟩
    exact ⟨c, congrArg Subtype.val hc⟩
  choose c hc using hcol
  have hv0' : (v : Fin 3 → V) ≠ 0 := fun h => hv0 (Subtype.ext h)
  have hvD : (v : Fin 3 → V) ∈ Dtr M := hrange v.2
  have hc0 : c ≠ 0 := by
    intro h
    obtain ⟨z, hz⟩ := v.2
    apply hv0'
    rw [← hz, hφdef, Fintype.linearCombination_apply]
    refine Finset.sum_eq_zero fun l _ => ?_
    rw [← hc l, h, Pi.zero_apply, zero_smul, smul_zero]
  obtain ⟨l0, hl0⟩ := Function.ne_iff.1 hc0
  have hl0' : c l0 ≠ 0 := hl0
  have hentry : ∀ l k, N l k = c l • (v : Fin 3 → V) k := fun l k => by
    rw [← hc l]; rfl
  have hvk : ∀ k, (v : Fin 3 → V) k = c k • ((c l0)⁻¹ • (v : Fin 3 → V) l0) := fun k => by
    have e := hsym k l0
    rw [hentry, hentry] at e
    rw [smul_smul, mul_comm, ← smul_smul, ← e, smul_smul, inv_mul_cancel₀ hl0', one_smul]
  refine ⟨c, hc0, (c l0)⁻¹ • (v : Fin 3 → V) l0,
    Submodule.smul_mem _ _ (mem_piU.1 hvD.1 l0), fun hf => hv0' (funext fun k => ?_),
    fun t ht hft k => ?_⟩
  · rw [hvk k, hf, smul_zero, Pi.zero_apply]
  · have e := col_on_Y hm hs hP hvD ht k
    rw [hvk k, hvk 0] at e
    simp only [Pi.smul_apply, smul_eq_mul] at e hft
    have e' : (c k - c 0 * aVec M k t) * ((c l0)⁻¹ * (v : Fin 3 → V) l0 t) = 0 := by
      linear_combination e
    rcases mul_eq_zero.1 e' with h | h
    · exact sub_eq_zero.1 h
    · exact absurd h hft

/-- **Rank three, first step** (Astra §4, eighth paragraph): if `x ↦ N x` has rank three, the
preimage of `a·H` has dimension at least two; for two independent `x, y` in it the relation
`(x·a) h_y = (y·a) h_x` is a nonzero linear `H`-relation, so every coordinate of `R` vanishes at
the common zero `x × y` of `x` and `y`. -/
theorem rank_three (hm : Slope.Moves alg M) (hs : Scaled M)
    (hP : (Slope.v M, Slope.g M, Slope.d M, Slope.e M, Slope.hStar M, Slope.n M, Slope.s M) =
      Slope.Binary.profileE11) (hk : finrank F HP₁ᴱ = 11) (hu : Slope.Brent.uDim M = 2)
    {N : Fin 3 → Fin 3 → V} (hN : ∀ l, N l ∈ Dtr M) (hsym : ∀ k l, N l k = N k l)
    (h3 : finrank F (LinearMap.range (Fintype.linearCombination F N)) = 3)
    (h : Fin 4 → V) (R : Fin 4 → MvPolynomial (Fin 3) F)
    (hR : MovingFrame.Rel F (aVec M) h 1 = (MovingFrame.Pdeg F 0).map (MovingFrame.byVec 4 R))
    (hh : Submodule.span F (Set.range h) = Hᴱ) :
    2 ≤ finrank F ((Dker M).comap (Fintype.linearCombination F N)) ∧
    ∃ x y : Fin 3 → F, crs3 x y ≠ 0 ∧ Fintype.linearCombination F N x ∈ Dker M ∧
      Fintype.linearCombination F N y ∈ Dker M ∧ ∀ j, eval (crs3 x y) (R j) = 0 := by
  obtain ⟨h0, -⟩ := E11Bridge.e11_data hm hs hP
  set φ := Fintype.linearCombination F N with hφdef
  have hrange : LinearMap.range φ ≤ Dtr M := by
    rw [hφdef, Fintype.range_linearCombination, Submodule.span_le]
    rintro _ ⟨l, rfl⟩
    exact hN l
  have hDle : Dker M ≤ Dtr M := (five_le_finrank_D hm hs hP hk hu).1.le
  have e := Submodule.finrank_sup_add_finrank_inf_eq (LinearMap.range φ) (Dker M)
  have hsup := Submodule.finrank_mono (sup_le hrange hDle)
  rw [finrank_D hm hs hP hk hu] at hsup
  rw [h3, finrank_Dker hm hs hP] at e
  have hpre : 2 ≤ finrank F ((Dker M).comap φ) := by
    have := Submodule.finrank_map_le φ ((Dker M).comap φ)
    rw [Submodule.map_comap_eq] at this
    omega
  refine ⟨hpre, ?_⟩
  have r := LinearMap.finrank_range_add_finrank_ker φ
  rw [h3, Module.finrank_fin_fun] at r
  have hker : LinearMap.ker φ = ⊥ := Submodule.finrank_eq_zero.1 (by omega)
  obtain ⟨x, hxP, hx0⟩ := Submodule.exists_mem_ne_zero_of_ne_bot
    (Submodule.one_le_finrank_iff.1 (by omega : 1 ≤ finrank F ((Dker M).comap φ)))
  have hlt : finrank F (F ∙ x) < finrank F ((Dker M).comap φ) := by
    rw [finrank_span_singleton hx0]; omega
  obtain ⟨y, hyP, hyx⟩ := IsConcreteLE.exists_of_lt (Submodule.lt_of_le_of_finrank_lt_finrank
    ((Submodule.span_singleton_le_iff_mem _ _).2 hxP) hlt)
  have hxy : crs3 x y ≠ 0 := fun hc => by
    obtain ⟨μ, hμ⟩ := eq_smul_of_crs3 hx0 hc
    exact hyx (hμ ▸ Submodule.smul_mem _ μ (Submodule.mem_span_singleton_self x))
  have hy0 : y ≠ 0 := fun h' => hyx (h' ▸ Submodule.zero_mem _)
  obtain ⟨hHx, hxk⟩ := mem_Dker_iff hm hs hP (show φ x ∈ Dker M from hxP)
  obtain ⟨hHy, hyk⟩ := mem_Dker_iff hm hs hP (show φ y ∈ Dker M from hyP)
  have hnz : ∀ z : Fin 3 → F, z ≠ 0 → φ z ∈ Dker M → φ z 0 ≠ 0 := fun z hz hzD hz0 => by
    have hzk := (mem_Dker_iff hm hs hP hzD).2
    have hφz : φ z = 0 := funext fun k => by rw [hzk k, hz0, mul_zero]; rfl
    have hmem : z ∈ LinearMap.ker φ := hφz
    rw [hker] at hmem
    exact hz ((Submodule.mem_bot F).1 hmem)
  have hhx := hnz x hx0 hxP
  obtain ⟨α, hα⟩ := (Submodule.mem_span_range_iff_exists_fun F).1 (by rw [hh]; exact hHx)
  obtain ⟨β, hβ⟩ := (Submodule.mem_span_range_iff_exists_fun F).1 (by rw [hh]; exact hHy)
  have key : ∀ t, (∑ i, x i * aVec M i t) * φ y 0 t = (∑ i, y i * aVec M i t) * φ x 0 t := by
    intro t
    have e := congrFun (sym_pair hsym x y) t
    simp only [Finset.sum_apply, Pi.smul_apply, smul_eq_mul] at e
    have ey : ∑ k, x k * φ y k t = (∑ k, x k * aVec M k t) * φ y 0 t := by
      rw [Finset.sum_mul]
      exact Finset.sum_congr rfl fun k _ => by rw [hyk k, Pi.mul_apply]; ring
    have ex : ∑ k, y k * φ x k t = (∑ k, y k * aVec M k t) * φ x 0 t := by
      rw [Finset.sum_mul]
      exact Finset.sum_congr rfl fun k _ => by rw [hxk k, Pi.mul_apply]; ring
    rw [← ey, ← ex]
    exact e
  let ℓ : (Fin 3 → F) → MvPolynomial (Fin 3) F := fun z => ∑ i, C (z i) * X i
  have hℓh : ∀ z, (ℓ z).IsHomogeneous 1 := fun z =>
    IsHomogeneous.sum _ _ _ fun i _ => isHomogeneous_C_mul_X _ i
  have hℓev : ∀ z t, (aeval (aVec M) (ℓ z)) t = ∑ i, z i * aVec M i t := fun z t => by
    simp [ℓ, Finset.sum_apply, Algebra.algebraMap_eq_smul_one]
  have hℓs : ∀ z i, eval (Pi.single i 1) (ℓ z) = z i := fun z i => by
    simp [ℓ, Pi.single_apply]
  let f : Fin 4 → MvPolynomial (Fin 3) F := fun j => C (β j) * ℓ x - C (α j) * ℓ y
  have hαt : ∀ t, ∑ j, α j * h j t = φ x 0 t := fun t => by
    rw [← hα]; simp [Finset.sum_apply]
  have hβt : ∀ t, ∑ j, β j * h j t = φ y 0 t := fun t => by
    rw [← hβ]; simp [Finset.sum_apply]
  have hfR : f ∈ MovingFrame.Rel F (aVec M) h 1 := by
    refine MovingFrame.mem_Rel.2 ⟨fun j => ((hℓh x).C_mul _).sub ((hℓh y).C_mul _), ?_⟩
    rw [MovingFrame.fev_apply]
    funext t
    have e := key t
    rw [← hαt, ← hβt, Finset.mul_sum, Finset.mul_sum, ← sub_eq_zero,
      ← Finset.sum_sub_distrib] at e
    simp only [Finset.sum_apply, Pi.mul_apply, Pi.zero_apply, f, map_sub, map_mul, aeval_C,
      Pi.sub_apply, hℓev]
    rw [← e]
    refine Finset.sum_congr rfl fun j _ => ?_
    simp only [Pi.algebraMap_apply, Algebra.algebraMap_self, RingHom.id_apply]
    ring
  rw [hR] at hfR
  obtain ⟨p, hp, hpf⟩ := hfR
  have hpj : ∀ j, p * R j = f j := fun j => congrFun hpf j
  have hpC : p = C (p.coeff 0) := totalDegree_eq_zero_iff_eq_C.1
    (Nat.le_zero.1 (hp : p.IsHomogeneous 0).totalDegree_le)
  have hc : p.coeff 0 ≠ 0 := by
    intro hc0
    rw [hc0, C_0] at hpC
    have hf0 : ∀ j i, β j * x i = α j * y i := fun j i => by
      have e := congrArg (eval (Pi.single i 1)) (hpj j)
      rw [hpC, zero_mul] at e
      simp only [f, map_sub, map_mul, eval_C, hℓs, map_zero] at e
      linear_combination -e
    have hα0 : α ≠ 0 := fun h' => hhx (by rw [← hα, h']; simp)
    obtain ⟨j, hj⟩ := Function.ne_iff.1 hα0
    have hj' : α j ≠ 0 := hj
    apply hxy
    have hyx' : y = ((α j)⁻¹ * β j) • x := funext fun i => by
      simp only [Pi.smul_apply, smul_eq_mul]
      rw [mul_assoc, hf0 j i, ← mul_assoc, inv_mul_cancel₀ hj', one_mul]
    rw [hyx']
    exact crs3_smul_self x _
  refine ⟨x, y, hxy, hxP, hyP, fun j => ?_⟩
  have e := congrArg (eval (crs3 x y)) (hpj j)
  rw [map_mul, hpC, eval_C] at e
  have hf : eval (crs3 x y) (f j) = 0 := by
    simp [f, ℓ, crs3, Fin.sum_univ_three]
    ring
  rw [hf] at e
  exact (mul_eq_zero.1 e).resolve_left hc

end E11

end YangBounds.E11Elf
