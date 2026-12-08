module

public import YangBounds.SlopeSixteenCharTwoClose
public import YangBounds.SlopeSixtyThree

@[expose] public section

/-! # The triangle witness with image in `𝒟′` (characteristic 2)

Prose source: `erkundung/char2-allgemein/opus-kette-63-13.md`, §3.4.

* `jDiag f = (f₀, a₁f₁, a₂f₂)` and
  `𝒟′ = {f ∈ D_E : u₁(f₁) = u₂(f₂) = 0, u_B(j(f)) = 0}` (`DEprime`).
* `brentU_jDiag_eq_zero`: for `f ∈ D_E` with `u₁(f₁) = u₂(f₂) = 0` and `2 = 0`, the first Brent
  error of `j(f)` vanishes as soon as its `Y`-part does. On `Ω` this is the triangle coupling
  for the diagonal matrix `diag(f₀, f₁, f₂)`, whose gradient tuple is `2·j(f) = 0`.
* `triangle_witness'`: `dim K₂(E) ≤ q_Y + 3·dim EE + dim 𝒟′`.
* `quadratic_budget_two`: LPQ in the form of `weighted_Z63` with `δ = dim 𝒟′`.
* `weighted_Z63_two`: `weighted_Z63` for `2 = 0` with `δ = dim 𝒟′`; RET-v stays a hypothesis. -/

noncomputable section

namespace YangBounds.Slope.Brent

open S4BedingterAusschluss K327 Fam Fam3 Module
open R328 (cLam lVec)

universe u

section WitnessPrime

variable {k : Type u} [Field k] {m r : ℕ}
variable {alg : BilinearAlgorithm k 3 2 m r}
variable {M : BilinearAlgorithm (RatFunc k) 3 2 m r}

local notation "F" => RatFunc k
local notation "V" => (Fin r → F)
local notation "H" => S8.f0N

variable (M) in
/-- `j(f) = (f₀, a₁f₁, a₂f₂)`. -/
def jDiag (f : Fin 3 → H M) : Fin 3 → V :=
  ![(f 0 : V), aVec M 1 * (f 1 : V), aVec M 2 * (f 2 : V)]

theorem jDiag_add (f g : Fin 3 → H M) : jDiag M (f + g) = jDiag M f + jDiag M g := by
  funext i
  fin_cases i <;> simp [jDiag, mul_add]

theorem jDiag_smul (c : F) (f : Fin 3 → H M) : jDiag M (c • f) = c • jDiag M f := by
  funext i t
  fin_cases i <;> simp [jDiag]

variable (M) in
/-- `𝒟′ = {f ∈ D_E : u₁(f₁) = u₂(f₂) = 0, u_B(j(f)) = 0}`. -/
def DEprime : Submodule F (Fin 3 → H M) where
  carrier := {f | f ∈ DE M ∧ uOnH M (direction 0) (f 1) = 0 ∧
    uOnH M (direction 1) (f 2) = 0 ∧ ∃ hj : jDiag M f ∈ J30 M, brentU M ⟨_, hj⟩ = 0}
  add_mem' {f g} hf hg := by
    obtain ⟨hf0, hf1, hf2, hfj, hfb⟩ := hf
    obtain ⟨hg0, hg1, hg2, hgj, hgb⟩ := hg
    refine ⟨add_mem hf0 hg0, ?_, ?_, ?_⟩
    · simp [hf1, hg1]
    · simp [hf2, hg2]
    · refine ⟨jDiag_add f g ▸ add_mem hfj hgj, ?_⟩
      have he : (⟨jDiag M (f + g), jDiag_add f g ▸ add_mem hfj hgj⟩ : J30 M) =
          ⟨jDiag M f, hfj⟩ + ⟨jDiag M g, hgj⟩ := Subtype.ext (jDiag_add f g)
      rw [he, map_add, hfb, hgb, add_zero]
  zero_mem' := by
    refine ⟨(DE M).zero_mem, by simp, by simp, ?_⟩
    have h0 : jDiag M 0 = 0 := by
      funext i
      fin_cases i <;> simp [jDiag]
    refine ⟨h0 ▸ (J30 M).zero_mem, ?_⟩
    have he : (⟨jDiag M 0, h0 ▸ (J30 M).zero_mem⟩ : J30 M) = 0 := Subtype.ext h0
    rw [he, map_zero]
  smul_mem' c f hf := by
    obtain ⟨hf0, hf1, hf2, hfj, hfb⟩ := hf
    refine ⟨(DE M).smul_mem c hf0, ?_, ?_, ?_⟩
    · simp [hf1]
    · simp [hf2]
    · refine ⟨jDiag_smul c f ▸ (J30 M).smul_mem c hfj, ?_⟩
      have he : (⟨jDiag M (c • f), jDiag_smul c f ▸ (J30 M).smul_mem c hfj⟩ : J30 M) =
          c • ⟨jDiag M f, hfj⟩ := Subtype.ext (jDiag_smul c f)
      rw [he, map_smul, hfb, smul_zero]

theorem mem_DEprime {f : Fin 3 → H M} :
    f ∈ DEprime M ↔ f ∈ DE M ∧ uOnH M (direction 0) (f 1) = 0 ∧
      uOnH M (direction 1) (f 2) = 0 ∧ ∃ hj : jDiag M f ∈ J30 M, brentU M ⟨_, hj⟩ = 0 :=
  Iff.rfl

theorem DEprime_le_DE : DEprime M ≤ DE M := fun _ hf => hf.1

/-- Characteristic 2: for `f ∈ D_E` with `u₁(f₁) = u₂(f₂) = 0`, the first Brent error of
`j(f)` vanishes if its `Y`-part does. -/
theorem brentU_jDiag_eq_zero (hs : Scaled M) (hTwo : (2 : F) = 0) {f : Fin 3 → H M}
    (hf : f ∈ DE M) (hu1 : uOnH M (direction 0) (f 1) = 0)
    (hu2 : uOnH M (direction 1) (f 2) = 0) (hj : jDiag M f ∈ J30 M)
    (hY : onSet (Yset M) (brentU M ⟨_, hj⟩) = 0) : brentU M ⟨_, hj⟩ = 0 := by
  classical
  have ha0 : aVec M 0 = 1 := basics_aVec_zero M hs
  have hE := ((mem_DE).mp hf).2
  obtain ⟨g, hg'⟩ := LinearMap.exists_extend (piJ M)
  have hg : ∀ (v : V) (hv : v ∈ S4BedingterAusschluss.Jspace M), g v = piJ M ⟨v, hv⟩ :=
    fun v hv => by rw [← hg']; rfl
  let T : Fin 3 → Fin 3 → H M := ![![f 0, 0, 0], ![0, f 1, 0], ![0, 0, f 2]]
  have hT : ∀ i k, psi M (T i k) = 0 := by
    intro i k
    fin_cases i <;> fin_cases k <;> simp [T, hE]
  have hsupp := onSet_Om_of_Y_zero M hs hY
  rw [← hsupp.2]
  funext t
  rw [onSet_apply]
  split_ifs with ht
  · have htri := triangle_coupling M hs hg T hT ht
    have hbr := congrFun (brentU_eq_ext M hg ⟨_, hj⟩) t
    have hu1t := congrFun hu1 t
    have hu2t := congrFun hu2 t
    have ha0t := congrFun ha0 t
    rw [Pi.zero_apply, hbr]
    simp only [Pi.zero_apply] at hu1t hu2t
    simp only [Pi.one_apply] at ha0t
    simp only [Theta_apply, Pi.mul_apply, Fin.sum_univ_three, Pi.add_apply,
      T, ha0, one_mul, Matrix.cons_val_zero, Matrix.cons_val_one, Matrix.cons_val_two, Matrix.vecHead,
      Matrix.vecTail, Function.comp_apply, Fin.succ_zero_eq_one, map_zero,
      ZeroMemClass.coe_zero, Pi.zero_apply, mul_zero, add_zero, zero_add, ha0t, one_mul,
      hu1t, hu2t] at htri
    simp only [Pi.sub_apply, Pi.mul_apply, Theta_apply, Fin.sum_univ_three,
      jDiag, Matrix.cons_val_zero, Matrix.cons_val_one, Matrix.cons_val_two, Matrix.vecHead,
      Matrix.vecTail, Function.comp_apply, Fin.succ_zero_eq_one, Pi.add_apply, ha0t, one_mul]
    have h2 : (2 : F) * ((bVec M 0 t * (f 0 : V) t + bVec M 1 t * (aVec M 1 t * (f 1 : V) t) +
        bVec M 2 t * (aVec M 2 t * (f 2 : V) t))) = 0 := by rw [hTwo, zero_mul]
    linear_combination -htri - h2
  · rfl

/-- (A6) with image in `𝒟′` (characteristic 2): `dim K₂(E) ≤ q_Y + 3·dim EE + dim 𝒟′`. -/
theorem triangle_witness' (hm : Moves alg M) (hs : Scaled M) (hTwo : (2 : F) = 0) :
    finrank F (K2E M) ≤ qY M + 3 * finrank F (EE M) + finrank F (DEprime M) := by
  classical
  obtain ⟨bU, hbU⟩ := LinearMap.exists_extend (brentU M)
  have hbU' : ∀ (j : Fin 3 → V) (hj : j ∈ J30 M), bU j = brentU M ⟨j, hj⟩ :=
    fun j hj => by rw [← hbU]; rfl
  let fY : (Fin 6 → H M) →ₗ[F] V := (onSet (Yset M)).comp (bU.comp (triJL M))
  let f (i : Fin 3) : (Fin 6 → H M) →ₗ[F] V := (LinearMap.proj i).comp (rowErrL M)
  let P1 := K2E M ⊓ LinearMap.ker fY
  let P2 := P1 ⊓ LinearMap.ker (f 0)
  let P3 := P2 ⊓ LinearMap.ker (f 1)
  let P4 := P3 ⊓ LinearMap.ker (f 2)
  have s1 : _ + finrank F P1 = _ := finrank_inf_ker_add (K2E M) fY
  have s2 : _ + finrank F P2 = _ := finrank_inf_ker_add P1 (f 0)
  have s3 : _ + finrank F P3 = _ := finrank_inf_ker_add P2 (f 1)
  have s4 : _ + finrank F P4 = _ := finrank_inf_ker_add P3 (f 2)
  have s5 := finrank_inf_ker_add P4 (diagPart M)
  have hfY (x : Fin 6 → H M) (hx : x ∈ K2E M) :
      fY x = onSet (Yset M) (brentU M ⟨_, triJ_mem hs hx⟩) := by
    change onSet (Yset M) (bU (triJ M (fun b => (x b : V)))) = _
    rw [hbU' _ (triJ_mem hs hx)]
  have b1 : finrank F ((K2E M).map fY) ≤ qY M := by
    have hle : (K2E M).map fY ≤ LinearMap.range ((onSet (Yset M)).comp (brentU M)) := by
      rintro _ ⟨x, hx, rfl⟩
      exact ⟨⟨_, triJ_mem hs hx⟩, (hfY x hx).symm⟩
    exact Submodule.finrank_mono hle
  have hEE (P : Submodule F (Fin 6 → H M)) (hP : P ≤ K2E M) (i : Fin 3) :
      finrank F (P.map (f i)) ≤ finrank F (EE M) := by
    apply Submodule.finrank_mono
    rintro _ ⟨x, hx, rfl⟩
    exact rowErr_mem_EE (Submodule.mem_inf.mp (hP hx)).1 i
  have hP1 : P1 ≤ K2E M := inf_le_left
  have hP2 : P2 ≤ K2E M := inf_le_left.trans hP1
  have hP3 : P3 ≤ K2E M := inf_le_left.trans hP2
  have b2 := hEE P1 hP1 0
  have b3 := hEE P2 hP2 1
  have b4 := hEE P3 hP3 2
  have hP4 (x : Fin 6 → H M) (hx : x ∈ P4) :
      diagPart M x ∈ DEprime M ∧ (x 1 : V) = 0 ∧ (x 2 : V) = 0 ∧ (x 4 : V) = 0 := by
    have hx4 := Submodule.mem_inf.mp hx
    have hx3 := Submodule.mem_inf.mp hx4.1
    have hx2 := Submodule.mem_inf.mp hx3.1
    have hx1 := Submodule.mem_inf.mp hx2.1
    have hK := hx1.1
    have hY : fY x = 0 := LinearMap.mem_ker.mp hx1.2
    have h0 : f 0 x = 0 := LinearMap.mem_ker.mp hx2.2
    have h1 : f 1 x = 0 := LinearMap.mem_ker.mp hx3.2
    have h2 : f 2 x = 0 := LinearMap.mem_ker.mp hx4.2
    have hrow : rowErr M x = 0 := by
      funext i
      fin_cases i
      · exact h0
      · exact h1
      · exact h2
    have hYb : onSet (Yset M) (brentU M ⟨_, triJ_mem hs hK⟩) = 0 := (hfY x hK).symm.trans hY
    obtain ⟨hD, z1, z2, z4⟩ := witness_kernel_diag hm hs hTwo hK hrow hYb
    have x4 : x 4 = 0 := Subtype.ext z4
    have hr1 : uOnH M (direction 0) (x 3) + uOnH M (direction 1) (x 4) = 0 := h1
    have hr2 : uOnH M (direction 1) (x 5) = 0 := h2
    rw [x4, map_zero, add_zero] at hr1
    have hjeq : jDiag M (diagPart M x) = triJ M (fun b => (x b : V)) := by
      funext i
      fin_cases i <;>
      · simp [jDiag, diagPart, triJ, z1, z2, z4]
    have hj : jDiag M (diagPart M x) ∈ J30 M := hjeq ▸ triJ_mem hs hK
    have hsub : (⟨jDiag M (diagPart M x), hj⟩ : J30 M) = ⟨_, triJ_mem hs hK⟩ :=
      Subtype.ext hjeq
    have hu1 : uOnH M (direction 0) (diagPart M x 1) = 0 := hr1
    have hu2 : uOnH M (direction 1) (diagPart M x 2) = 0 := hr2
    refine ⟨(mem_DEprime).mpr ⟨hD, hu1, hu2, hj, ?_⟩, z1, z2, z4⟩
    refine brentU_jDiag_eq_zero hs hTwo hD hu1 hu2 hj ?_
    rw [hsub]
    exact hYb
  have b5 : finrank F (P4.map (diagPart M)) ≤ finrank F (DEprime M) := by
    apply Submodule.finrank_mono
    rintro _ ⟨x, hx, rfl⟩
    exact (hP4 x hx).1
  have b6 : P4 ⊓ LinearMap.ker (diagPart M) = ⊥ := by
    rw [eq_bot_iff]
    intro x hx'
    obtain ⟨hx, hd⟩ := Submodule.mem_inf.mp hx'
    have hd : diagPart M x = 0 := LinearMap.mem_ker.mp hd
    obtain ⟨-, z1, z2, z4⟩ := hP4 x hx
    rw [Submodule.mem_bot]
    funext b
    apply Subtype.ext
    have d0 := congrArg Subtype.val (congrFun hd 0)
    have d1 := congrArg Subtype.val (congrFun hd 1)
    have d2 := congrArg Subtype.val (congrFun hd 2)
    simp only [diagPart, LinearMap.coe_mk, AddHom.coe_mk, Matrix.cons_val_zero,
      Matrix.cons_val_one, Matrix.cons_val_two, Matrix.vecHead, Matrix.vecTail,
      Function.comp_apply, Pi.zero_apply, ZeroMemClass.coe_zero] at d0 d1 d2
    fin_cases b
    · simpa using d0
    · simpa using z1
    · simpa using z2
    · simpa using d1
    · simpa using z4
    · simpa using d2
  rw [b6, finrank_bot] at s5
  omega

/-- LPQ for `2 = 0` in the form of `weighted_Z63`, with `δ = dim 𝒟′`: from `six_E_le`,
`triangle_witness'` and `n = dim E + B`. -/
theorem quadratic_budget_two (hm : Moves alg M) (hs : Scaled M) (hTwo : (2 : F) = 0) :
    6 * (n M - (bE M : ℤ)) ≤ (finrank F (HP2 M) : ℤ) + (qY M : ℤ) +
      3 * (finrank F (EE M) : ℤ) + (finrank F (DEprime M) : ℤ) := by
  have h6 := six_E_le M
  have hw := triangle_witness' hm hs hTwo
  have hrn := LinearMap.finrank_range_add_finrank_ker (psi M)
  change bE M + finrank F (HE M) = finrank F (H M) at hrn
  have hn : n M = (finrank F (H M) : ℤ) := rfl
  rw [hn]
  omega

/-- `weighted_Z63` for `2 = 0` with `δ = dim 𝒟′`. RET-v remains a hypothesis. -/
theorem weighted_Z63_two (hm : Moves alg M) (hs : Scaled M) (hTwo : (2 : F) = 0)
    (l : Fin 2 → F) (hl : l 0 = 1) (hgood : GoodDirection M l)
    (hRET : (finrank F (DEprime M) : ℤ) ≤ (n M - (bE M : ℤ)) + 4 * v M + (qY M : ℤ) +
      4 * (rE M l : ℤ) - 2 * (finrank F (EE M) : ℤ) + 2 * (nu M l : ℤ)) :
    63 * (m : ℤ) ≤ 13 * (r : ℤ) :=
  weighted_Z63 hm hs l hl hgood _ (quadratic_budget_two hm hs hTwo) hRET

end WitnessPrime

end YangBounds.Slope.Brent

open YangBounds.Slope.Brent in
#print axioms brentU_jDiag_eq_zero
open YangBounds.Slope.Brent in
#print axioms triangle_witness'
open YangBounds.Slope.Brent in
#print axioms quadratic_budget_two
open YangBounds.Slope.Brent in
#print axioms weighted_Z63_two
