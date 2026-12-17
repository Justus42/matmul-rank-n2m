module
-- Außerhalb der Stufen, ungeprüft, kein Status.

public import YangBounds.YangN3Teil3

@[expose] public section

/-!
# ⟨3,3,m⟩ plus one: the return chain and the growth bound (MAC2)

Package `paket-plus-eins` (`erkundung/stufe17-vorbereitung/lean/paket-plus-eins/`), outside the
project stages, not checked, no status.

Role in this package: the return chain and the growth bound (MAC2) for `⟨3,3,m⟩`, used by
`ThreeThreeBalance.lean`. Needed for the end theorem `three_three_plus_one_ge_five`
(`PlusOneFamilySolution.lean`).

Origin: `erkundung/format-npm/lean/paket-stapleton/ThreeThreeChain.lean`. Declarations that no end
theorem needs were removed in the clean-up round; sources, plans, tasks and stage names below refer
to that origin.

Prose source: `erkundung/fable-333-plus-eins.md` (Fable), §4.1–§4.2.

Everything here is abstract linear algebra: a finite-dimensional space `V` over a field `F`,
two commuting endomorphisms `T₁, T₂` (later: multiplication by `q₁, q₂`), a subspace `P` and a
subspace `J ≤ P` with `T_i J ≤ P`. The chain is

`E 0 = P`, `E 1 = J`, `E (n+2) = E (n+1) ⊓ T₁⁻¹ E (n+1) ⊓ T₂⁻¹ E (n+1)`.

In Fable's notation `E (k+2) = C_k`, and the layers are `V_j = E j / E (j+1)`. The recursive
definition *is* (GI) (Fable §4.1): a vector of `E (n+1)` whose two images lie in `E (n+1)`
lies in `E (n+2)`. Fable's definition through monomials of degree `≤ k+1` gives the same chain
(Fable §4.1, first paragraph); it is not needed here.

No quotient modules are used: all statements are about the dimensions `e n = dim E n`, and
`dim V_j = e j − e (j+1)`.

## Main results

* `chain_antitone`, `T_chain_le`: `E (n+1) ≤ E n` and `T_i (E (n+1)) ≤ E n`.
* `layer_two_le` (Fable (L12), here for the chain): `dim V₂ ≤ 2·dim V₁ − dim V₀`, written as
  `e 2 + 2 e 1 + e 1 ≤ ... `, see the statement.
* `mac2` (Fable (MAC2)): for `n ≥ 1` and a field with at least `n + 1` elements,
  `(n+1)·(e(n+1) − e(n+2)) ≤ (n+2)·(e n − e(n+1))`, which is equivalent to
  `dim V_{n+1} ≤ dim V_n + ⌊dim V_n / (n+1)⌋`; also stated with the floor (`mac2_floor`).
* `layer_le_of_le_two` and `chain_lower` (Fable (K)): if `dim V₂ ≤ g ≤ 2`, then
  `e (k+2) + k·g ≥ e 2` for every `k`.

## Deviation from the prose

Fable §4.2 (b) shows the directness of the kernels `ker ℓ_i` on `V_n` with the forms of degree
`n` (via step (a)). Here the directness is shown by induction on `n`: apply the last linear
form and use the statement on `V_{n−1}`, then (GI). This needs no polynomials. The linear forms
are `ℓ_c = T₁ + c·T₂` for `n + 1` distinct `c ∈ F`.

No `sorry`, no own axiom, no `native_decide`.
-/

namespace YangBounds
namespace ThreeThree

open Module

universe u v

section Count

variable {F : Type u} [Field F] {V : Type v} [AddCommGroup V] [Module F V]
  [FiniteDimensional F V]

/-- **Counting lemma.** If `f` maps `A` into `B` and `C ≤ B`, then
`dim A + dim C ≤ dim B + dim (A ⊓ f⁻¹ C)`. -/
theorem count_le {W : Type v} [AddCommGroup W] [Module F W] [FiniteDimensional F W]
    (f : V →ₗ[F] W) {A : Submodule F V} {B C : Submodule F W} (hAB : A.map f ≤ B)
    (hCB : C ≤ B) :
    finrank F A + finrank F C ≤ finrank F B + finrank F (A ⊓ C.comap f : Submodule F V) := by
  have h1 := YangN3Teil3.finrank_map_add_finrank_inf_ker (C.mkQ ∘ₗ f) A
  have hker : LinearMap.ker (C.mkQ ∘ₗ f) = C.comap f := by
    rw [LinearMap.ker_comp, Submodule.ker_mkQ]
  rw [hker] at h1
  have h2 := YangN3Teil3.finrank_map_mkQ_add B C hCB
  have h3 : A.map (C.mkQ ∘ₗ f) ≤ B.map C.mkQ := by
    rw [Submodule.map_comp]
    exact Submodule.map_mono hAB
  have h4 := Submodule.finrank_mono h3
  omega

end Count

section Chain

variable {F : Type u} [Field F] {V : Type v} [AddCommGroup V] [Module F V]
variable (T₁ T₂ : V →ₗ[F] V) (P J : Submodule F V)

/-- The chain `E 0 = P`, `E 1 = J`, `E (n+2) = E (n+1) ⊓ T₁⁻¹ E (n+1) ⊓ T₂⁻¹ E (n+1)`. -/
def chain : ℕ → Submodule F V
  | 0 => P
  | 1 => J
  | (n + 2) => chain (n + 1) ⊓ (chain (n + 1)).comap T₁ ⊓ (chain (n + 1)).comap T₂

theorem chain_one : chain T₁ T₂ P J 1 = J := rfl

theorem chain_succ_succ (n : ℕ) : chain T₁ T₂ P J (n + 2) =
    chain T₁ T₂ P J (n + 1) ⊓ (chain T₁ T₂ P J (n + 1)).comap T₁ ⊓
      (chain T₁ T₂ P J (n + 1)).comap T₂ := rfl

/-- **(GI)** (Fable §4.1): `v ∈ E (n+1)` with `T₁ v, T₂ v ∈ E (n+1)` lies in `E (n+2)`. -/
theorem mem_chain_succ_succ {n : ℕ} {v : V} :
    v ∈ chain T₁ T₂ P J (n + 2) ↔
      v ∈ chain T₁ T₂ P J (n + 1) ∧ T₁ v ∈ chain T₁ T₂ P J (n + 1) ∧
        T₂ v ∈ chain T₁ T₂ P J (n + 1) := by
  rw [chain_succ_succ]
  simp only [Submodule.mem_inf, Submodule.mem_comap]
  tauto

variable {T₁ T₂ P J}

theorem chain_succ_le (hJP : J ≤ P) (n : ℕ) : chain T₁ T₂ P J (n + 1) ≤ chain T₁ T₂ P J n := by
  rcases n with _ | n
  · exact hJP
  · intro v hv
    exact ((mem_chain_succ_succ T₁ T₂ P J).1 hv).1

theorem chain_antitone (hJP : J ≤ P) {n k : ℕ} (h : n ≤ k) :
    chain T₁ T₂ P J k ≤ chain T₁ T₂ P J n := by
  induction h with
  | refl => exact le_rfl
  | step _ ih => exact (chain_succ_le hJP _).trans ih

theorem T₁_chain (hT₁ : J.map T₁ ≤ P) (n : ℕ) {v : V} (hv : v ∈ chain T₁ T₂ P J (n + 1)) :
    T₁ v ∈ chain T₁ T₂ P J n := by
  rcases n with _ | n
  · exact hT₁ ⟨v, hv, rfl⟩
  · exact ((mem_chain_succ_succ T₁ T₂ P J).1 hv).2.1

theorem T₂_chain (hT₂ : J.map T₂ ≤ P) (n : ℕ) {v : V} (hv : v ∈ chain T₁ T₂ P J (n + 1)) :
    T₂ v ∈ chain T₁ T₂ P J n := by
  rcases n with _ | n
  · exact hT₂ ⟨v, hv, rfl⟩
  · exact ((mem_chain_succ_succ T₁ T₂ P J).1 hv).2.2

/-- The linear form `ℓ_c = T₁ + c·T₂`. -/
def ell (T₁ T₂ : V →ₗ[F] V) (c : F) : V →ₗ[F] V := T₁ + c • T₂

theorem ell_apply (c : F) (v : V) : ell T₁ T₂ c v = T₁ v + c • T₂ v := rfl

/-- The lifted kernel of `ℓ_c` on `V_n`: `N c n = E n ⊓ ℓ_c⁻¹ (E n)`. -/
def kerL (T₁ T₂ : V →ₗ[F] V) (P J : Submodule F V) (c : F) (n : ℕ) : Submodule F V :=
  chain T₁ T₂ P J n ⊓ (chain T₁ T₂ P J n).comap (ell T₁ T₂ c)

theorem ell_chain (hT₁ : J.map T₁ ≤ P) (hT₂ : J.map T₂ ≤ P) (c : F) (n : ℕ) {v : V}
    (hv : v ∈ chain T₁ T₂ P J (n + 1)) : ell T₁ T₂ c v ∈ chain T₁ T₂ P J n :=
  Submodule.add_mem _ (T₁_chain hT₁ n hv) (Submodule.smul_mem _ c (T₂_chain hT₂ n hv))

/-- `E (n+1) ≤ N c n`. -/
theorem chain_le_kerL (hJP : J ≤ P) (hT₁ : J.map T₁ ≤ P) (hT₂ : J.map T₂ ≤ P) (c : F)
    (n : ℕ) : chain T₁ T₂ P J (n + 1) ≤ kerL T₁ T₂ P J c n := fun _ hv =>
  ⟨chain_succ_le hJP n hv, ell_chain hT₁ hT₂ c n hv⟩

/-- **(GI) for two forms**: `N c (n+1) ⊓ N c' (n+1) ≤ E (n+2)` for `c ≠ c'`. -/
theorem kerL_inf_le {c c' : F} (hcc : c ≠ c') (n : ℕ) :
    kerL T₁ T₂ P J c (n + 1) ⊓ kerL T₁ T₂ P J c' (n + 1) ≤ chain T₁ T₂ P J (n + 2) := by
  rintro v ⟨⟨hv, hc⟩, ⟨-, hc'⟩⟩
  change T₁ v + c • T₂ v ∈ chain T₁ T₂ P J (n + 1) at hc
  change T₁ v + c' • T₂ v ∈ chain T₁ T₂ P J (n + 1) at hc'
  have hsub : (c - c') • T₂ v ∈ chain T₁ T₂ P J (n + 1) := by
    have := Submodule.sub_mem _ hc hc'
    rwa [add_sub_add_left_eq_sub, ← sub_smul] at this
  have h2 : T₂ v ∈ chain T₁ T₂ P J (n + 1) := by
    have := Submodule.smul_mem _ (c - c')⁻¹ hsub
    rwa [smul_smul, inv_mul_cancel₀ (sub_ne_zero.2 hcc), one_smul] at this
  have h1 : T₁ v ∈ chain T₁ T₂ P J (n + 1) := by
    have := Submodule.sub_mem _ hc (Submodule.smul_mem _ c h2)
    rwa [add_sub_cancel_right] at this
  exact (mem_chain_succ_succ T₁ T₂ P J).2 ⟨hv, h1, h2⟩

/-- `ℓ_{c'}` maps `N c (n+1)` into `N c n` (the forms commute). -/
theorem ell_kerL (hT₁ : J.map T₁ ≤ P) (hT₂ : J.map T₂ ≤ P)
    (hcomm : T₁ ∘ₗ T₂ = T₂ ∘ₗ T₁) (c c' : F) (n : ℕ) {v : V}
    (hv : v ∈ kerL T₁ T₂ P J c (n + 1)) : ell T₁ T₂ c' v ∈ kerL T₁ T₂ P J c n := by
  obtain ⟨hv1, hv2⟩ := hv
  refine ⟨ell_chain hT₁ hT₂ c' n hv1, ?_⟩
  change ell T₁ T₂ c v ∈ chain T₁ T₂ P J (n + 1) at hv2
  change ell T₁ T₂ c (ell T₁ T₂ c' v) ∈ chain T₁ T₂ P J n
  have hc : ell T₁ T₂ c (ell T₁ T₂ c' v) = ell T₁ T₂ c' (ell T₁ T₂ c v) := by
    have h12 : ∀ w, T₁ (T₂ w) = T₂ (T₁ w) := fun w => LinearMap.congr_fun hcomm w
    simp only [ell_apply, map_add, map_smul, h12, smul_add, smul_smul, mul_comm c c']
    abel
  rw [hc]
  exact ell_chain hT₁ hT₂ c' n hv2

/-- **Directness of the kernels** (Fable §4.2 (b), by induction on `n`): for a finite set `S`
of at most `n + 1` scalars, `∑_{c ∈ S} k c ∈ E (n+1)` with `k c ∈ N c n` forces
`k c ∈ E (n+1)` for every `c ∈ S`. -/
theorem kerL_indep (hT₁ : J.map T₁ ≤ P) (hT₂ : J.map T₂ ≤ P)
    (hcomm : T₁ ∘ₗ T₂ = T₂ ∘ₗ T₁) (n : ℕ) :
    ∀ (S : Finset F), S.card ≤ n + 1 → ∀ k : F → V, (∀ c ∈ S, k c ∈ kerL T₁ T₂ P J c n) →
      ∑ c ∈ S, k c ∈ chain T₁ T₂ P J (n + 1) → ∀ c ∈ S, k c ∈ chain T₁ T₂ P J (n + 1) := by
  classical
  induction n with
  | zero =>
    intro S hS k _ hsum c hc
    rcases Nat.le_one_iff_eq_zero_or_eq_one.1 hS with h | h
    · rw [Finset.card_eq_zero] at h
      subst h
      exact absurd hc (Finset.notMem_empty c)
    obtain ⟨c₀, rfl⟩ := Finset.card_eq_one.1 h
    rw [Finset.mem_singleton] at hc
    subst hc
    simpa using hsum
  | succ n ih =>
    intro S hS k hk hsum
    rcases S.eq_empty_or_nonempty with rfl | ⟨c₀, hc₀⟩
    · simp
    set S' := S.erase c₀ with hS'
    have hcard : S'.card ≤ n + 1 := by
      rw [Finset.card_erase_of_mem hc₀]; omega
    have hsplit : ∑ c ∈ S, k c = k c₀ + ∑ c ∈ S', k c := (Finset.add_sum_erase S k hc₀).symm
    -- apply `ℓ_{c₀}`
    have happ : ∑ c ∈ S', ell T₁ T₂ c₀ (k c) ∈ chain T₁ T₂ P J (n + 1) := by
      have h1 : ell T₁ T₂ c₀ (∑ c ∈ S, k c) ∈ chain T₁ T₂ P J (n + 1) :=
        ell_chain hT₁ hT₂ c₀ (n + 1) hsum
      have h2 : ell T₁ T₂ c₀ (k c₀) ∈ chain T₁ T₂ P J (n + 1) := (hk c₀ hc₀).2
      rw [hsplit, map_add, map_sum] at h1
      have := Submodule.sub_mem _ h1 h2
      rwa [add_sub_cancel_left] at this
    have hk' : ∀ c ∈ S', ell T₁ T₂ c₀ (k c) ∈ kerL T₁ T₂ P J c n := fun c hc =>
      ell_kerL hT₁ hT₂ hcomm c c₀ n (hk c (Finset.mem_of_mem_erase hc))
    have hrest := ih S' hcard (fun c => ell T₁ T₂ c₀ (k c)) hk' happ
    have hS'mem : ∀ c ∈ S', k c ∈ chain T₁ T₂ P J (n + 2) := by
      intro c hc
      have hne : c ≠ c₀ := Finset.ne_of_mem_erase hc
      refine kerL_inf_le hne n ⟨hk c (Finset.mem_of_mem_erase hc), ?_⟩
      exact ⟨(hk c (Finset.mem_of_mem_erase hc)).1, hrest c hc⟩
    have hc₀mem : k c₀ ∈ chain T₁ T₂ P J (n + 2) := by
      have h1 : ∑ c ∈ S', k c ∈ chain T₁ T₂ P J (n + 2) := Submodule.sum_mem _ hS'mem
      have := Submodule.sub_mem _ hsum h1
      rwa [hsplit, add_sub_cancel_right] at this
    intro c hc
    by_cases h : c = c₀
    · subst h; exact hc₀mem
    · exact hS'mem c (Finset.mem_erase.2 ⟨h, hc⟩)

variable [FiniteDimensional F V]

/-- The dimension form of the directness: for `|S| ≤ n + 1`,
`∑_{c ∈ S} dim N c n ≤ dim E n + (|S| − 1)·dim E (n+1)` (for `S ≠ ∅`), written without
subtraction as `∑_{c ∈ S} dim N c n + e(n+1) ≤ e n + |S|·e(n+1)`. -/
theorem sum_finrank_kerL_le (hJP : J ≤ P) (hT₁ : J.map T₁ ≤ P) (hT₂ : J.map T₂ ≤ P)
    (hcomm : T₁ ∘ₗ T₂ = T₂ ∘ₗ T₁) (n : ℕ) (S : Finset F) (hS : S.card ≤ n + 1) :
    ∑ c ∈ S, finrank F (kerL T₁ T₂ P J c n) + finrank F (chain T₁ T₂ P J (n + 1)) ≤
      finrank F (chain T₁ T₂ P J n) + S.card * finrank F (chain T₁ T₂ P J (n + 1)) := by
  classical
  -- the sums `Σ_S = E (n+1) ⊔ ⨆_{c ∈ S} N c n`
  let Sig : Finset F → Submodule F V := fun T =>
    chain T₁ T₂ P J (n + 1) ⊔ ⨆ c ∈ T, kerL T₁ T₂ P J c n
  have hSig_le : ∀ T : Finset F, Sig T ≤ chain T₁ T₂ P J n := by
    intro T
    refine sup_le (chain_succ_le hJP n) (iSup₂_le fun c _ => inf_le_left)
  -- key claim for every `T ⊆ S`
  have key : ∀ T ⊆ S, ∑ c ∈ T, finrank F (kerL T₁ T₂ P J c n) +
      finrank F (chain T₁ T₂ P J (n + 1)) ≤ finrank F (Sig T) +
        T.card * finrank F (chain T₁ T₂ P J (n + 1)) := by
    intro T
    induction T using Finset.induction_on with
    | empty =>
      intro _
      simp only [Finset.sum_empty, Finset.card_empty, zero_mul, zero_add, add_zero]
      exact Submodule.finrank_mono le_sup_left
    | @insert c₀ T hc₀ ih =>
      intro hTS
      have ih' := ih ((Finset.subset_insert _ _).trans hTS)
      have hSig : Sig (insert c₀ T) = kerL T₁ T₂ P J c₀ n ⊔ Sig T := by
        simp only [Sig, Finset.iSup_insert]
        exact sup_left_comm _ _ _
      -- the intersection is `E (n+1)`
      have hinf : kerL T₁ T₂ P J c₀ n ⊓ Sig T ≤ chain T₁ T₂ P J (n + 1) := by
        rintro x ⟨hx0, hxT⟩
        obtain ⟨y, hy, z, hz, rfl⟩ := Submodule.mem_sup.1 hxT
        -- `z ∈ ⨆_{c ∈ T} N c n` is a sum of elements `k c ∈ N c n`
        have hz' : z ∈ ⨆ c ∈ T, kerL T₁ T₂ P J c n := hz
        rw [Submodule.mem_iSup_finset_iff_exists_sum] at hz'
        obtain ⟨μ, hμ⟩ := hz'
        let k : F → V := fun c => if c = c₀ then -(y + z) else (μ c : V)
        have hkS : ∀ c ∈ insert c₀ T, k c ∈ kerL T₁ T₂ P J c n := by
          intro c hc
          by_cases h : c = c₀
          · subst h
            simp only [k, if_pos rfl]
            exact Submodule.neg_mem _ hx0
          · simp only [k, if_neg h]
            exact (μ c).2
        have hsum : ∑ c ∈ insert c₀ T, k c ∈ chain T₁ T₂ P J (n + 1) := by
          rw [Finset.sum_insert hc₀]
          have hT : ∑ c ∈ T, k c = z := by
            rw [← hμ]
            refine Finset.sum_congr rfl fun c hc => ?_
            have : c ≠ c₀ := fun h => hc₀ (h ▸ hc)
            simp only [k, if_neg this]
          rw [hT]
          simp only [k, if_pos rfl]
          have : -(y + z) + z = -y := by abel
          rw [this]
          exact Submodule.neg_mem _ hy
        have hcard : (insert c₀ T).card ≤ n + 1 := (Finset.card_le_card hTS).trans hS
        have := kerL_indep hT₁ hT₂ hcomm n (insert c₀ T) hcard k hkS hsum c₀
          (Finset.mem_insert_self _ _)
        have h' : k c₀ = -(y + z) := if_pos rfl
        rw [h'] at this
        have := Submodule.neg_mem _ this
        rwa [neg_neg] at this
      have hdim := Submodule.finrank_sup_add_finrank_inf_eq (kerL T₁ T₂ P J c₀ n) (Sig T)
      have hle := Submodule.finrank_mono hinf
      rw [Finset.sum_insert hc₀, Finset.card_insert_of_notMem hc₀, hSig]
      nlinarith
  have := key S le_rfl
  have h2 := Submodule.finrank_mono (hSig_le S)
  omega

/-- **(MAC2), step (c)** (Fable §4.2 (c)): for every `c`,
`dim V_{n+1} ≤ dim ker(ℓ_c | V_n) + dim V_n`, written without subtraction. -/
theorem step_c (hJP : J ≤ P) (hT₁ : J.map T₁ ≤ P) (hT₂ : J.map T₂ ≤ P)
    (hcomm : T₁ ∘ₗ T₂ = T₂ ∘ₗ T₁) (c : F) (n : ℕ) :
    finrank F (chain T₁ T₂ P J (n + 1)) + 2 * finrank F (chain T₁ T₂ P J (n + 1)) ≤
      finrank F (kerL T₁ T₂ P J c n) + finrank F (chain T₁ T₂ P J n) +
        finrank F (chain T₁ T₂ P J (n + 2)) := by
  -- part 1: `ℓ_c : E (n+1) → E n` with lifted kernel `N c (n+1)`
  have p1 := count_le (ell T₁ T₂ c) (A := chain T₁ T₂ P J (n + 1)) (B := chain T₁ T₂ P J n)
    (C := chain T₁ T₂ P J (n + 1))
    (by rintro _ ⟨v, hv, rfl⟩; exact ell_chain hT₁ hT₂ c n hv) (chain_succ_le hJP n)
  -- part 2: `ℓ_{c+1} : N c (n+1) → N c n` with lifted kernel inside `E (n+2)`
  have hne : c ≠ c + 1 := by
    intro h
    have : (0 : F) = 1 := by simpa using congrArg (· - c) h
    exact zero_ne_one this
  have p2 := count_le (ell T₁ T₂ (c + 1)) (A := kerL T₁ T₂ P J c (n + 1))
    (B := kerL T₁ T₂ P J c n) (C := chain T₁ T₂ P J (n + 1))
    (by rintro _ ⟨v, hv, rfl⟩; exact ell_kerL hT₁ hT₂ hcomm c (c + 1) n hv)
    (chain_le_kerL hJP hT₁ hT₂ c n)
  have hk : kerL T₁ T₂ P J c (n + 1) ⊓ (chain T₁ T₂ P J (n + 1)).comap (ell T₁ T₂ (c + 1)) ≤
      chain T₁ T₂ P J (n + 2) := by
    rintro v ⟨hv, hv'⟩
    exact kerL_inf_le hne n ⟨hv, hv.1, hv'⟩
  have p3 := Submodule.finrank_mono hk
  have p1' : finrank F (chain T₁ T₂ P J (n + 1) ⊓
      (chain T₁ T₂ P J (n + 1)).comap (ell T₁ T₂ c) : Submodule F V) =
      finrank F (kerL T₁ T₂ P J c (n + 1)) := rfl
  omega

/-- **(MAC2)** (Fable §4.2): for `n ≥ 1` and `n + 1` distinct scalars,
`(n+1)·dim V_{n+1} ≤ (n+2)·dim V_n`, i.e. `dim V_{n+1} ≤ dim V_n + dim V_n / (n+1)`. Written
with `x = e n − e(n+1)`, `y = e(n+1) − e(n+2)`. -/
theorem mac2 (hJP : J ≤ P) (hT₁ : J.map T₁ ≤ P) (hT₂ : J.map T₂ ≤ P)
    (hcomm : T₁ ∘ₗ T₂ = T₂ ∘ₗ T₁) (n : ℕ) (S : Finset F) (hS : S.card = n + 1) :
    finrank F (chain T₁ T₂ P J (n + 1)) - finrank F (chain T₁ T₂ P J (n + 2)) ≤
      finrank F (chain T₁ T₂ P J n) - finrank F (chain T₁ T₂ P J (n + 1)) +
        (finrank F (chain T₁ T₂ P J n) - finrank F (chain T₁ T₂ P J (n + 1))) / (n + 1) := by
  classical
  have hsum := sum_finrank_kerL_le hJP hT₁ hT₂ hcomm n S hS.le
  have hS0 : S.Nonempty := Finset.card_pos.1 (by omega)
  -- some `c ∈ S` has a small kernel
  obtain ⟨c, hc, hmin⟩ := S.exists_min_image (fun c => finrank F (kerL T₁ T₂ P J c n)) hS0
  have hlow : S.card * finrank F (kerL T₁ T₂ P J c n) ≤
      ∑ c ∈ S, finrank F (kerL T₁ T₂ P J c n) := by
    rw [← smul_eq_mul, ← Finset.sum_const]
    exact Finset.sum_le_sum fun c' hc' => hmin c' hc'
  have hstep := step_c hJP hT₁ hT₂ hcomm c n
  have hge : finrank F (chain T₁ T₂ P J (n + 1)) ≤ finrank F (kerL T₁ T₂ P J c n) :=
    Submodule.finrank_mono (chain_le_kerL hJP hT₁ hT₂ c n)
  have h12 : finrank F (chain T₁ T₂ P J (n + 2)) ≤ finrank F (chain T₁ T₂ P J (n + 1)) :=
    Submodule.finrank_mono (chain_succ_le hJP (n + 1))
  have h01 : finrank F (chain T₁ T₂ P J (n + 1)) ≤ finrank F (chain T₁ T₂ P J n) :=
    Submodule.finrank_mono (chain_succ_le hJP n)
  rw [hS] at hlow
  -- `(n+1)·(N − e₁) ≤ e₀ − e₁`, hence `N − e₁ ≤ (e₀ − e₁)/(n+1)`
  set e0 := finrank F (chain T₁ T₂ P J n)
  set e1 := finrank F (chain T₁ T₂ P J (n + 1))
  set e2 := finrank F (chain T₁ T₂ P J (n + 2))
  set N := finrank F (kerL T₁ T₂ P J c n)
  have hN : (n + 1) * (N - e1) ≤ e0 - e1 := by
    rw [Nat.mul_sub]
    rw [hS] at hsum
    omega
  have hdiv : N - e1 ≤ (e0 - e1) / (n + 1) := by
    rw [Nat.le_div_iff_mul_le (Nat.succ_pos n)]
    linarith [Nat.mul_comm (n + 1) (N - e1)]
  omega

/-- **(L12)** (Fable §4.1, #1234 Lemma 12) for the chain: if `P ≤ J + T₁ J + T₂ J`, then
`dim V₂ + dim V₀ ≤ 2·dim V₁`, with `V_j = E j / E (j+1)`. -/
theorem layer_two_le (hJP : J ≤ P) (hT₁ : J.map T₁ ≤ P) (hT₂ : J.map T₂ ≤ P)
    (hcomm : T₁ ∘ₗ T₂ = T₂ ∘ₗ T₁) (hP : P ≤ J ⊔ J.map T₁ ⊔ J.map T₂) :
    finrank F (chain T₁ T₂ P J 2) - finrank F (chain T₁ T₂ P J 3) +
      (finrank F (chain T₁ T₂ P J 0) - finrank F (chain T₁ T₂ P J 1)) ≤
      2 * (finrank F (chain T₁ T₂ P J 1) - finrank F (chain T₁ T₂ P J 2)) := by
  -- `σ : (v₁, v₂) ↦ T₁ v₁ + T₂ v₂` on `A = E 1 × E 1`
  let σ : (V × V) →ₗ[F] V := T₁ ∘ₗ LinearMap.fst F V V + T₂ ∘ₗ LinearMap.snd F V V
  let A : Submodule F (V × V) := (chain T₁ T₂ P J 1).prod (chain T₁ T₂ P J 1)
  let B : Submodule F (V × V) := (chain T₁ T₂ P J 2).prod (chain T₁ T₂ P J 2)
  have hσapp : ∀ x : V × V, σ x = T₁ x.1 + T₂ x.2 := fun x => rfl
  have hfA : finrank F A = 2 * finrank F J := by
    rw [(Submodule.prodEquiv _ _).finrank_eq, Module.finrank_prod, chain_one]; ring
  have hfB : finrank F B = 2 * finrank F (chain T₁ T₂ P J 2) := by
    rw [(Submodule.prodEquiv _ _).finrank_eq, Module.finrank_prod]; ring
  have hsA : A.map σ = J.map T₁ ⊔ J.map T₂ := by
    apply le_antisymm
    · rintro _ ⟨⟨v₁, v₂⟩, ⟨h1, h2⟩, rfl⟩
      exact Submodule.add_mem_sup ⟨v₁, h1, rfl⟩ ⟨v₂, h2, rfl⟩
    · refine sup_le ?_ ?_
      · rintro _ ⟨v, hv, rfl⟩
        exact ⟨(v, 0), ⟨hv, Submodule.zero_mem _⟩, by simp [hσapp]⟩
      · rintro _ ⟨v, hv, rfl⟩
        exact ⟨(0, v), ⟨Submodule.zero_mem _, hv⟩, by simp [hσapp]⟩
  have hσ := YangN3Teil3.finrank_map_add_finrank_inf_ker (J.mkQ ∘ₗ σ) A
  have hker : LinearMap.ker (J.mkQ ∘ₗ σ) = J.comap σ := by
    rw [LinearMap.ker_comp, Submodule.ker_mkQ]
  rw [hker] at hσ
  have himg : A.map (J.mkQ ∘ₗ σ) = P.map J.mkQ := by
    apply le_antisymm
    · rw [Submodule.map_comp, hsA]; exact Submodule.map_mono (sup_le hT₁ hT₂)
    · rintro _ ⟨p, hp, rfl⟩
      have hp' : p ∈ J ⊔ A.map σ := by rw [hsA, ← sup_assoc]; exact hP hp
      obtain ⟨j, hj, w, hw, rfl⟩ := Submodule.mem_sup.1 hp'
      obtain ⟨x, hx, rfl⟩ := hw
      refine ⟨x, hx, ?_⟩
      simp only [LinearMap.comp_apply, Submodule.mkQ_apply, Submodule.Quotient.mk_add,
        (Submodule.Quotient.mk_eq_zero J).2 hj, zero_add]
  rw [himg] at hσ
  have hPJ := YangN3Teil3.finrank_map_mkQ_add P J hJP
  -- `τ : v ↦ (T₂ v, −T₁ v)` maps `E 2` into `A ⊓ σ⁻¹ J`, and `E 2 ⊓ τ⁻¹ B ≤ E 3`
  let τ : V →ₗ[F] (V × V) := LinearMap.prod T₂ (-T₁)
  have hτapp : ∀ v, τ v = (T₂ v, -T₁ v) := fun v => rfl
  have hcomm' : ∀ w, T₁ (T₂ w) = T₂ (T₁ w) := fun w => LinearMap.congr_fun hcomm w
  have hBle : B ≤ A ⊓ J.comap σ := by
    rintro ⟨v₁, v₂⟩ ⟨h1, h2⟩
    refine ⟨⟨chain_succ_le hJP 1 h1, chain_succ_le hJP 1 h2⟩, ?_⟩
    show T₁ v₁ + T₂ v₂ ∈ J
    exact Submodule.add_mem _ (T₁_chain hT₁ 1 h1) (T₂_chain hT₂ 1 h2)
  have hτ := count_le τ (A := chain T₁ T₂ P J 2) (B := A ⊓ J.comap σ) (C := B)
    (by
      rintro _ ⟨v, hv, rfl⟩
      refine ⟨⟨T₂_chain hT₂ 1 hv, Submodule.neg_mem _ (T₁_chain hT₁ 1 hv)⟩, ?_⟩
      simp [hσapp, hτapp, hcomm'])
    hBle
  have hk : (chain T₁ T₂ P J 2 ⊓ B.comap τ : Submodule F V) ≤ chain T₁ T₂ P J 3 := by
    rintro v ⟨hv, h1, h2⟩
    simp only [hτapp] at h1 h2
    have h2' : T₁ v ∈ chain T₁ T₂ P J 2 := by simpa using Submodule.neg_mem _ h2
    exact (mem_chain_succ_succ T₁ T₂ P J).2 ⟨hv, h2', h1⟩
  have hk' := Submodule.finrank_mono hk
  have m1 : finrank F J ≤ finrank F P := Submodule.finrank_mono hJP
  have m2 : finrank F (chain T₁ T₂ P J 2) ≤ finrank F J :=
    Submodule.finrank_mono (chain_succ_le hJP 1)
  have m3 : finrank F (chain T₁ T₂ P J 3) ≤ finrank F (chain T₁ T₂ P J 2) :=
    Submodule.finrank_mono (chain_succ_le hJP 2)
  show finrank F (chain T₁ T₂ P J 2) - finrank F (chain T₁ T₂ P J 3) +
      (finrank F P - finrank F J) ≤ 2 * (finrank F J - finrank F (chain T₁ T₂ P J 2))
  omega


/-- Over an infinite field, (MAC2) holds for every `n`. -/
theorem mac2_inf [Infinite F] (hJP : J ≤ P) (hT₁ : J.map T₁ ≤ P) (hT₂ : J.map T₂ ≤ P)
    (hcomm : T₁ ∘ₗ T₂ = T₂ ∘ₗ T₁) (n : ℕ) :
    finrank F (chain T₁ T₂ P J (n + 1)) - finrank F (chain T₁ T₂ P J (n + 2)) ≤
      finrank F (chain T₁ T₂ P J n) - finrank F (chain T₁ T₂ P J (n + 1)) +
        (finrank F (chain T₁ T₂ P J n) - finrank F (chain T₁ T₂ P J (n + 1))) / (n + 1) := by
  obtain ⟨S, hS⟩ := Infinite.exists_subset_card_eq F (n + 1)
  exact mac2 hJP hT₁ hT₂ hcomm n S hS

/-- **Thin layers stay thin** (Fable §4.2, Folgerung): over an infinite field, if
`dim V₂ ≤ g ≤ 2`, then `dim V_n ≤ g` for every `n ≥ 2`. -/
theorem layer_le_of_le_two [Infinite F] (hJP : J ≤ P) (hT₁ : J.map T₁ ≤ P)
    (hT₂ : J.map T₂ ≤ P) (hcomm : T₁ ∘ₗ T₂ = T₂ ∘ₗ T₁) {g : ℕ} (hg : g ≤ 2)
    (h2 : finrank F (chain T₁ T₂ P J 2) - finrank F (chain T₁ T₂ P J 3) ≤ g) :
    ∀ n, finrank F (chain T₁ T₂ P J (n + 2)) - finrank F (chain T₁ T₂ P J (n + 3)) ≤ g := by
  intro n
  induction n with
  | zero => exact h2
  | succ n ih =>
    have h := mac2_inf hJP hT₁ hT₂ hcomm (n + 2)
    have hdiv : (finrank F (chain T₁ T₂ P J (n + 2)) - finrank F (chain T₁ T₂ P J (n + 3))) /
        (n + 2 + 1) = 0 := Nat.div_eq_of_lt (by omega)
    rw [hdiv] at h
    exact h.trans ih

/-- **(K)** (Fable §4.2): over an infinite field, if `dim V₂ ≤ g ≤ 2`, then
`dim C_k ≥ s − k·g`, i.e. `e 2 ≤ e (k+2) + k·g` (`C_k = E (k+2)`, `s = e 2`). -/
theorem chain_lower [Infinite F] (hJP : J ≤ P) (hT₁ : J.map T₁ ≤ P)
    (hT₂ : J.map T₂ ≤ P) (hcomm : T₁ ∘ₗ T₂ = T₂ ∘ₗ T₁) {g : ℕ} (hg : g ≤ 2)
    (h2 : finrank F (chain T₁ T₂ P J 2) - finrank F (chain T₁ T₂ P J 3) ≤ g) (k : ℕ) :
    finrank F (chain T₁ T₂ P J 2) ≤ finrank F (chain T₁ T₂ P J (k + 2)) + k * g := by
  induction k with
  | zero => simp
  | succ k ih =>
    have hl := layer_le_of_le_two hJP hT₁ hT₂ hcomm hg h2 k
    have hm : finrank F (chain T₁ T₂ P J (k + 3)) ≤ finrank F (chain T₁ T₂ P J (k + 2)) :=
      Submodule.finrank_mono (chain_succ_le hJP (k + 2))
    rw [show k + 1 + 2 = k + 3 by ring]
    have : (k + 1) * g = k * g + g := by ring
    omega

/-- Powers lower the index: if `T` maps `E (k+1)` into `E k` for every `k`, then
`T^j (E (k+j)) ≤ E k`. -/
theorem pow_mem_chain (T : V →ₗ[F] V)
    (hT : ∀ k (v : V), v ∈ chain T₁ T₂ P J (k + 1) → T v ∈ chain T₁ T₂ P J k) :
    ∀ (j k : ℕ) (v : V), v ∈ chain T₁ T₂ P J (k + j) → (T ^ j) v ∈ chain T₁ T₂ P J k := by
  intro j
  induction j with
  | zero => intro k v hv; simpa using hv
  | succ j ih =>
    intro k v hv
    rw [pow_succ, Module.End.mul_apply]
    exact ih k (T v) (hT (k + j) v (by rwa [← add_assoc] at hv))

/-- Monomials of degree `≤ n` map `E (n+1)` into `E 1 = J`. -/
theorem pow_mem_chain_one (hJP : J ≤ P) (hT₁ : J.map T₁ ≤ P) (hT₂ : J.map T₂ ≤ P)
    (α β n : ℕ) (v : V) (hn : α + β ≤ n) (hv : v ∈ chain T₁ T₂ P J (n + 1)) :
    (T₁ ^ α) ((T₂ ^ β) v) ∈ chain T₁ T₂ P J 1 := by
  have hv' : v ∈ chain T₁ T₂ P J (1 + α + β) := chain_antitone hJP (by omega) hv
  have h2 := pow_mem_chain T₂ (fun k v hv => T₂_chain hT₂ k hv) β (1 + α) v hv'
  exact pow_mem_chain T₁ (fun k v hv => T₁_chain hT₁ k hv) α 1 _ h2

end Chain

end ThreeThree
end YangBounds
