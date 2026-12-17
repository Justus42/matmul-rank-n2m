module
-- Außerhalb der Stufen, ungeprüft, kein Status.

public import YangBounds.YangN4Haupt

@[expose] public section

/-!
# Stapleton plus one: the multiplication budget (3)

Package `paket-plus-eins` (`erkundung/stufe17-vorbereitung/lean/paket-plus-eins/`), outside the
project stages, not checked, no status.

Role in this package: the multiplication budget (3) in abstract form, used by `PlusOneDual.lean`.
Needed for the end theorems `stapleton_plus_one_all`, `plus_one_bundle`,
`three_three_plus_one_ge_five` (`PlusOneFamilySolution.lean`).

Origin: `erkundung/format-npm/lean/paket-stapleton/PlusOneBudget.lean`. Declarations that no end
theorem needs were removed in the clean-up round; sources, plans, tasks and stage names below refer
to that origin.

Prose source: `erkundung/format-npm/chatgpt-stapleton-plus-eins.md` (called S1 below), §4.2,
inequality (3). Plan: `erkundung/format-npm/opus-buendelung-stapleton-yang.md` (stage E2).

Everything here is abstract: `V` is a finite-dimensional commutative `K`-algebra (later the
coordinate space `Fin r → K` with the pointwise product, i.e. Hadamard products), products of
subspaces are Mathlib's `Submodule` products (`span` of all products).

Setting (S1 §3, §4.2): `q : Fin (d+1) → V` with `q 0 = 1` spans `𝒜`, `β : U → V` is linear with
range `B`, `P = 𝒜 B`, and `𝒦 ⊇ P` is any subspace. `F_i : U → V/B`, `F_i(η) = [q_{i+1} β(η)]`
(`i = 1, …, d` in S1), and `h` is the rank of the alternating augmentation `skewExt (sumMap F)`
(taken from `lean/YangBounds/YangN4Haupt.lean`: `skewSpace`, `skewExt`, `sumMap`,
`skew_sum_eq_zero`, unchanged).

Main result `mul_budget`: `dim 𝒜𝒦 + h + d·dim B ≤ (d+1)·dim 𝒦`. With `dim B = b`,
`dim 𝒦 = b + m + e` this is S1 (3), `dim 𝒜𝒦 ≤ b + n(m+e) − h`.

The proof follows S1 §4.2 in two steps:
* `mulP_budget`: `dim 𝒜P + h + d·dim B ≤ (d+1)·dim P` (the map `(P/B)^d → 𝒜P/P` is onto and
  kills the image of `H`);
* `finrank_mul_le_of_le`: `dim 𝒜𝒦 + n·dim P ≤ dim 𝒜P + n·dim 𝒦` (`𝒜 ⊗ 𝒦/P` spans `𝒜𝒦/𝒜P`).
-/

namespace YangBounds
namespace PlusOne

open Module YangN4Haupt

universe u v w

section General

variable {K : Type u} [Field K] {E : Type v} [AddCommGroup E] [Module K E] [FiniteDimensional K E]
  {V : Type w} [AddCommGroup V] [Module K V]

/-- Images of nested subspaces: `dim f(Z) + dim Y ≤ dim f(Y) + dim Z` for `Y ≤ Z`. -/
theorem finrank_map_le_of_le (f : E →ₗ[K] V) {Y Z : Submodule K E} (h : Y ≤ Z) :
    finrank K (Z.map f) + finrank K Y ≤ finrank K (Y.map f) + finrank K Z := by
  have hZ := YangN3Teil3.finrank_map_add_finrank_inf_ker f Z
  have hY := YangN3Teil3.finrank_map_add_finrank_inf_ker f Y
  have := Submodule.finrank_mono (inf_le_inf_right (LinearMap.ker f) h)
  omega

end General

theorem finrank_fun_sub {K : Type u} [Field K] {V : Type v} [AddCommGroup V] [Module K V]
    [FiniteDimensional K V] (n : ℕ) (S : Submodule K V) :
    finrank K (Fin n → S) = n * finrank K S := by
  rw [Module.finrank_pi_fintype]
  simp

section Budget

variable {K : Type u} [Field K] {V : Type v} [CommRing V] [Algebra K V] [FiniteDimensional K V]
  {U : Type w} [AddCommGroup U] [Module K U]

/-- `Λ_S : S^n → V`, `(s_i) ↦ ∑ q_i s_i`. -/
def lam {n : ℕ} (q : Fin n → V) (S : Submodule K V) : (Fin n → S) →ₗ[K] V :=
  ∑ i, (LinearMap.mulLeft K (q i)) ∘ₗ S.subtype ∘ₗ LinearMap.proj i

omit [FiniteDimensional K V] in
theorem lam_apply {n : ℕ} (q : Fin n → V) (S : Submodule K V) (w : Fin n → S) :
    lam q S w = ∑ i, q i * (w i : V) := by
  simp [lam]

omit [FiniteDimensional K V] in
theorem lam_single {n : ℕ} (q : Fin n → V) (S : Submodule K V) (i : Fin n) (s : S) :
    lam q S (Pi.single i s) = q i * (s : V) := by
  classical
  rw [lam_apply, Finset.sum_eq_single i]
  · simp
  · intro j _ hj; simp [Pi.single_eq_of_ne hj]
  · simp

omit [FiniteDimensional K V] in
/-- `range Λ_S = 𝒜 S` with `𝒜 = span q`. -/
theorem range_lam {n : ℕ} (q : Fin n → V) (S : Submodule K V) :
    LinearMap.range (lam q S) = Submodule.span K (Set.range q) * S := by
  apply le_antisymm
  · rintro _ ⟨w, rfl⟩
    rw [lam_apply]
    exact Submodule.sum_mem _ fun i _ =>
      Submodule.mul_mem_mul (Submodule.subset_span ⟨i, rfl⟩) (w i).2
  · rw [Submodule.mul_le]
    intro a ha s hs
    induction ha using Submodule.span_induction with
    | mem x hx =>
      obtain ⟨i, rfl⟩ := hx
      exact ⟨Pi.single i ⟨s, hs⟩, lam_single q S i ⟨s, hs⟩⟩
    | zero => simp
    | add x y _ _ hx hy => rw [add_mul]; exact add_mem hx hy
    | smul c x _ hx => rw [smul_mul_assoc]; exact Submodule.smul_mem _ c hx

/-- Step 2 of S1 §4.2: `dim 𝒜𝒦 + n·dim P ≤ dim 𝒜P + n·dim 𝒦` for `P ≤ 𝒦`. -/
theorem finrank_mul_le_of_le {n : ℕ} (q : Fin n → V) {P Kk : Submodule K V} (h : P ≤ Kk) :
    finrank K (Submodule.span K (Set.range q) * Kk) + n * finrank K P ≤
      finrank K (Submodule.span K (Set.range q) * P) + n * finrank K Kk := by
  let ι : (Fin n → P) →ₗ[K] (Fin n → Kk) :=
    LinearMap.pi fun i => (Submodule.inclusion h) ∘ₗ LinearMap.proj i
  have hι : Function.Injective ι := by
    intro w w' hw
    funext i
    have := congrFun hw i
    exact Submodule.inclusion_injective h this
  have hcomp : lam q P = lam q Kk ∘ₗ ι := by
    apply LinearMap.ext; intro w
    simp [lam_apply, ι]
  have h1 := finrank_map_le_of_le (lam q Kk) (le_top : LinearMap.range ι ≤ ⊤)
  rw [Submodule.map_top, range_lam, ← LinearMap.range_comp, ← hcomp, range_lam,
    finrank_top, LinearMap.finrank_range_of_inj hι, finrank_fun_sub, finrank_fun_sub] at h1
  exact h1

variable {d : ℕ} (q : Fin (d + 1) → V) (β : U →ₗ[K] V)

/-- `F_i : U → V/B`, `F_i(η) = [q_{i+1} β(η)]` (S1 §3, `i = 1, …, d`). -/
def Fmap (i : Fin d) : U →ₗ[K] V ⧸ LinearMap.range β :=
  (LinearMap.range β).mkQ ∘ₗ (LinearMap.mulLeft K (q i.succ)) ∘ₗ β

omit [FiniteDimensional K V] in
theorem le_mul_of_q0 (hq0 : q 0 = 1) :
    LinearMap.range β ≤ Submodule.span K (Set.range q) * LinearMap.range β := by
  intro b hb
  have := Submodule.mul_mem_mul (Submodule.subset_span ⟨0, rfl⟩ : q 0 ∈ Submodule.span K
    (Set.range q)) hb
  rwa [hq0, one_mul] at this

/-- Step 1 of S1 §4.2: `dim 𝒜P + h + d·dim B ≤ (d+1)·dim P`, `P = 𝒜B`. -/
theorem mulP_budget (hq0 : q 0 = 1) :
    finrank K (Submodule.span K (Set.range q) *
        (Submodule.span K (Set.range q) * LinearMap.range β)) +
      finrank K (LinearMap.range (skewExt (sumMap (Fmap q β)))) +
      d * finrank K (LinearMap.range β) ≤
      (d + 1) * finrank K (Submodule.span K (Set.range q) * LinearMap.range β) := by
  classical
  set A := Submodule.span K (Set.range q) with hA
  set B := LinearMap.range β with hB
  set P := A * B with hP
  have hBP : B ≤ P := le_mul_of_q0 q β hq0
  have hqP : ∀ i, ∀ b ∈ B, q i * b ∈ P := fun i b hb =>
    Submodule.mul_mem_mul (Submodule.subset_span ⟨i, rfl⟩) hb
  let qs : Fin d → V := fun i => q i.succ
  let lam' := lam qs P
  -- (a) `𝒜P ≤ P ⊔ range Λ'`
  have ha : A * P ≤ P ⊔ LinearMap.range lam' := by
    rw [hA, ← range_lam]
    rintro _ ⟨w, rfl⟩
    rw [lam_apply, Fin.sum_univ_succ, hq0, one_mul]
    refine Submodule.add_mem_sup (w 0).2 ⟨fun i => w i.succ, ?_⟩
    rw [lam_apply]
  -- (b) `dim (P ⊔ R) = dim P + dim [R]`
  set Ψ := P.mkQ ∘ₗ lam' with hΨ
  have hb : finrank K (P ⊔ LinearMap.range lam' : Submodule K V) =
      finrank K P + finrank K (LinearMap.range Ψ) := by
    have e1 := Submodule.finrank_sup_add_finrank_inf_eq P (LinearMap.range lam')
    have e2 := YangN3Teil3.finrank_map_add_finrank_inf_ker P.mkQ (LinearMap.range lam')
    rw [Submodule.ker_mkQ, ← LinearMap.range_comp, ← hΨ] at e2
    rw [inf_comm] at e1
    omega
  -- (c) rank–nullity for `Ψ`
  have hc := LinearMap.finrank_range_add_finrank_ker Ψ
  rw [finrank_fun_sub] at hc
  -- (d) `dim ker Ψ ≥ h + d·dim B`
  set X := LinearMap.ker Ψ with hX
  let π : (Fin d → P) →ₗ[K] (Fin d → V ⧸ B) :=
    LinearMap.pi fun i => B.mkQ ∘ₗ P.subtype ∘ₗ LinearMap.proj i
  let ιB : (Fin d → B) →ₗ[K] (Fin d → P) :=
    LinearMap.pi fun i => (Submodule.inclusion hBP) ∘ₗ LinearMap.proj i
  have hιB : Function.Injective ιB := by
    intro w w' hw
    funext i
    exact Submodule.inclusion_injective hBP (congrFun hw i)
  have hιBX : LinearMap.range ιB ≤ X ⊓ LinearMap.ker π := by
    rintro _ ⟨w, rfl⟩
    refine ⟨LinearMap.mem_ker.2 ?_, LinearMap.mem_ker.2 ?_⟩
    · rw [hΨ, LinearMap.comp_apply, Submodule.mkQ_apply, Submodule.Quotient.mk_eq_zero]
      show lam qs P (ιB w) ∈ P
      rw [lam_apply]
      exact Submodule.sum_mem _ fun i _ => hqP i.succ _ (w i).2
    · funext i
      simp only [π, ιB, LinearMap.pi_apply, LinearMap.comp_apply, LinearMap.coe_proj,
        Function.eval, Submodule.coe_subtype, Submodule.coe_inclusion, Submodule.mkQ_apply,
        Pi.zero_apply, Submodule.Quotient.mk_eq_zero]
      exact (w i).2
  have hHX : LinearMap.range (skewExt (sumMap (Fmap q β))) ≤ X.map π := by
    rintro _ ⟨c, rfl⟩
    let w : Fin d → P := fun i =>
      ⟨∑ j, q j.succ * β ((c : Fin d → Fin d → U) i j),
        Submodule.sum_mem _ fun j _ => hqP j.succ _ ⟨_, rfl⟩⟩
    refine ⟨w, ?_, ?_⟩
    · rw [SetLike.mem_coe, hX, LinearMap.mem_ker, hΨ, LinearMap.comp_apply, lam_apply]
      have := skew_sum_eq_zero (K := K) β qs c
      simp only [w, qs] at this ⊢
      rw [this, map_zero]
    · funext i
      simp only [π, w, LinearMap.pi_apply, LinearMap.comp_apply, LinearMap.coe_proj,
        Function.eval, Submodule.coe_subtype, skewExt_apply, sumMap_apply, Fmap,
        LinearMap.mulLeft_apply, map_sum]
      rfl
  have hd1 := YangN3Teil3.finrank_map_add_finrank_inf_ker π X
  have hd2 : finrank K (LinearMap.range (skewExt (sumMap (Fmap q β)))) +
      finrank K (X ⊓ LinearMap.ker π : Submodule K _) ≤ finrank K X := by
    rw [← hd1]
    exact Nat.add_le_add_right (Submodule.finrank_mono hHX) _
  have hBB : d * finrank K B = d * finrank K (LinearMap.range β) := rfl
  have hd3 := Submodule.finrank_mono hιBX
  rw [LinearMap.finrank_range_of_inj hιB, finrank_fun_sub] at hd3
  have ha' := Submodule.finrank_mono ha
  rw [Nat.succ_mul]
  omega

/-- **Multiplication budget (3)** (S1 §4.2): for every subspace `𝒦 ⊇ 𝒜B`,
`dim 𝒜𝒦 + h + d·dim B ≤ (d+1)·dim 𝒦`. -/
theorem mul_budget (hq0 : q 0 = 1) {Kk : Submodule K V}
    (hPK : Submodule.span K (Set.range q) * LinearMap.range β ≤ Kk) :
    finrank K (Submodule.span K (Set.range q) * Kk) +
      finrank K (LinearMap.range (skewExt (sumMap (Fmap q β)))) +
      d * finrank K (LinearMap.range β) ≤ (d + 1) * finrank K Kk := by
  have h1 := mulP_budget q β hq0
  have h2 := finrank_mul_le_of_le q hPK
  omega

end Budget

end PlusOne
end YangBounds
