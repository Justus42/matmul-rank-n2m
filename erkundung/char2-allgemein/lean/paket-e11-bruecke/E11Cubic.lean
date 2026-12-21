module

public import YangBounds.MovingBudget

@[expose] public section

/-! # Astra's cubic budget, abstract parts (a), (b), (d), (e) and the binary normal identity

Außerhalb der Stufen, ungeprüft, kein Status.

Prose source: `erkundung/a10-a12/codex-astra-e11-c12-f2.md` §2 (second and third paragraph,
table). The setting is that of `MovingSpaces`: a field `K`, a commutative `K`-algebra `A`,
three columns `a : Fin 3 → A`, subspaces `H ⊆ X ⊆ J ⊆ A`.

* (a) `cross a`, the cross product `h ↦ a × h` on `A³`. On `H³` it is injective as soon as no
  nonzero `h ∈ H` has `P₁h ⊆ H` (`cross_injective`, needs `a₀ = 1`), and its image consists of
  linear relations of `HP₁` (`cross_mem_Tsp`). Hence `3 dim H ≤ dim T(HP₁)` (`finrank_cross_le`).
* (b) `t_bounds`: `3 dim H ≤ 3k − L ≤ dim T(J)`, where `k = dim HP₁`, `L = dim HP₂`.
* (c) only the binary normal identity `(p + zq) × (p + zq)^[2] = z(1+z)(p × q)` for binary
  columns over a ring of characteristic two (`binary_normal`). The inclusion `λ⁻¹Z₄ ⊆ HP₃` and
  the count of twelve dimensions above the restriction to `Y` are not formalized.
* (d) `cubic_budget`: if the Koszul bound is an equality, `J = X ⊕ W`, then
  `dim XP₂ + 6 dim W + 3 dim T(X) ≤ dim JP₂ + 3 dim T(J)`.
  With `X = HP₁` this is `3m + 1 ≥ dim HP₃ + 6G − 3(m − 11 − t)`.
* (e) `budget_table_e11`: the arithmetic of Astra's program part `budgets` at `m = 11`, with the
  second inequality of (c) (`L − u + 12 ≤ dim HP₃`) and `u ≤ 2` as hypotheses. -/

noncomputable section

namespace YangBounds.MovingFrame

open Module

universe u v

variable {K : Type u} [Field K] {A : Type v} [CommRing A] [Algebra K A]

section Cross

variable (K) in
/-- The cross product `h ↦ a × h`. -/
def cross (a : Fin 3 → A) : (Fin 3 → A) →ₗ[K] (Fin 3 → A) where
  toFun h := ![a 1 * h 2 - a 2 * h 1, a 2 * h 0 - a 0 * h 2, a 0 * h 1 - a 1 * h 0]
  map_add' x y := by funext i; fin_cases i <;> simp <;> ring
  map_smul' c x := by
    funext i; fin_cases i <;> simp [Algebra.mul_smul_comm, smul_sub]

variable {a : Fin 3 → A}

theorem cross_apply (h : Fin 3 → A) :
    cross K a h = ![a 1 * h 2 - a 2 * h 1, a 2 * h 0 - a 0 * h 2, a 0 * h 1 - a 1 * h 0] := rfl

/-- `a · (a × h) = 0`. -/
theorem lin_cross (h : Fin 3 → A) : lin K a (cross K a h) = 0 := by
  rw [lin_apply, Fin.sum_univ_three, cross_apply]
  simp only [Matrix.cons_val]
  ring

/-- (a), image: for `h ∈ H³` the triple `a × h` is a linear relation of `H·P₁`. -/
theorem cross_mem_Tsp {H : Submodule K A} {h : Fin 3 → A} (hh : h ∈ piU 3 H) :
    cross K a h ∈ Tsp a (mulP1 a H) := by
  have hm := mem_piU.1 hh
  refine ⟨mem_piU.2 fun i => ?_, lin_cross h⟩
  rw [cross_apply]
  fin_cases i <;> simp only [Fin.zero_eta, Fin.mk_one, Fin.reduceFinMk, Matrix.cons_val] <;>
    exact Submodule.sub_mem _ (mul_mem_mulP1 (hm _) _) (mul_mem_mulP1 (hm _) _)

/-- (a), kernel: with `a₀ = 1` and no nonzero `h ∈ H` with `P₁h ⊆ H`, the cross product is
injective on `H³`. A kernel triple is `a·h₀` with `P₁h₀ ⊆ H`. -/
theorem cross_injective (h0 : a 0 = 1) {H : Submodule K A} (hV : Hsp a H = ⊥)
    {h : Fin 3 → A} (hh : h ∈ piU 3 H) (hc : cross K a h = 0) : h = 0 := by
  have hm := mem_piU.1 hh
  have e1 := congrFun hc 1
  have e2 := congrFun hc 2
  simp only [cross_apply, Matrix.cons_val, Pi.zero_apply, h0, one_mul] at e1 e2
  have h1 : h 1 = a 1 * h 0 := by linear_combination e2
  have h2 : h 2 = a 2 * h 0 := by linear_combination -e1
  have hH : h 0 ∈ Hsp a H := by
    refine mem_Hsp.2 ⟨hm 0, fun i => ?_⟩
    fin_cases i
    · simpa [h0] using hm 0
    · simpa [← h1] using hm 1
    · simpa [← h2] using hm 2
  rw [hV, Submodule.mem_bot] at hH
  funext i
  fin_cases i
  · simpa using hH
  · simp [h1, hH]
  · simp [h2, hH]

/-- (a): `3 dim H ≤ dim T(H·P₁)`. -/
theorem finrank_cross_le (h0 : a 0 = 1) {H : Submodule K A} [FiniteDimensional K H]
    (hV : Hsp a H = ⊥) : 3 * finrank K H ≤ finrank K (Tsp a (mulP1 a H)) := by
  have hle : (piU 3 H).map (cross K a) ≤ Tsp a (mulP1 a H) := by
    rintro _ ⟨h, hh, rfl⟩
    exact cross_mem_Tsp hh
  have hker : piU 3 H ⊓ LinearMap.ker (cross K a) = ⊥ := by
    rw [eq_bot_iff]
    rintro h ⟨hh, hc⟩
    exact (Submodule.mem_bot K).2 (cross_injective h0 hV hh hc)
  have hr := finrank_map_add_inf_ker (cross K a) (piU 3 H)
  rw [hker, finrank_bot, finrank_piU] at hr
  have := Submodule.finrank_mono hle
  omega

end Cross

section Bounds

variable {a : Fin 3 → A}

theorem Tsp_mono {X J : Submodule K A} (h : X ≤ J) : Tsp a X ≤ Tsp a J := fun _ hx =>
  ⟨mem_piU.2 fun i => h (mem_piU.1 hx.1 i), hx.2⟩

/-- (b): with `k = dim HP₁` and `L = dim HP₂`, `3 dim H ≤ 3k − L ≤ dim T(J)` for `H·P₁ ⊆ J`.
In Astra's notation `t = 3k − L − 12 ≥ 0` (`dim H = 4`) and `t ≤ m − 11` (`dim T = m + 1`). -/
theorem t_bounds (h0 : a 0 = 1) {H J : Submodule K A} [FiniteDimensional K J]
    (hHJ : mulP1 a H ≤ J) (hV : Hsp a H = ⊥) :
    3 * finrank K H + finrank K (HP a H 2) ≤ 3 * finrank K (HP a H 1) ∧
      3 * finrank K (HP a H 1) ≤ finrank K (Tsp a J) + finrank K (HP a H 2) := by
  have : FiniteDimensional K (mulP1 a H) := Submodule.finiteDimensional_of_le hHJ
  have : FiniteDimensional K H := Submodule.finiteDimensional_of_le ((le_mulP1 h0 H).trans hHJ)
  have hX := finrank_Tsp (a := a) (J := mulP1 a H)
  have hc := finrank_cross_le h0 hV (H := H)
  have hm := Submodule.finrank_mono (Tsp_mono (a := a) hHJ)
  have e1 : HP a H 1 = mulP1 a H := rfl
  have e2 : HP a H 2 = mulP1 a (mulP1 a H) := rfl
  rw [e1, e2]
  omega

end Bounds

section Budget

variable {a : Fin 3 → A}

/-- Coordinatewise reduction modulo `X`. -/
def modVec (n : ℕ) (X : Submodule K A) : (Fin n → A) →ₗ[K] (Fin n → A ⧸ X) :=
  LinearMap.pi fun k => X.mkQ.comp (LinearMap.proj k)

theorem modVec_apply (n : ℕ) (X : Submodule K A) (x : Fin n → A) (k : Fin n) :
    modVec n X x k = X.mkQ (x k) := rfl

theorem modVec_eq_zero {n : ℕ} {X : Submodule K A} {x : Fin n → A} :
    modVec n X x = 0 ↔ x ∈ piU n X := by
  rw [mem_piU, funext_iff]
  simp [modVec_apply, Submodule.Quotient.mk_eq_zero]

/-- With equality in the Koszul bound, every formal quadratic relation of `J` comes from `T`. -/
theorem rel2_eq_koszul (h0 : a 0 = 1) {J : Submodule K A} [FiniteDimensional K J]
    (heq : finrank K (mulP1 a (mulP1 a J)) + 3 * finrank K J =
      3 * finrank K (mulP1 a J) + finrank K (Hsp a J)) :
    (T3 a J).map (koszul K) = piU 6 J ⊓ LinearMap.ker (eval2 K a) := by
  apply Submodule.eq_of_le_of_finrank_eq map_koszul_le
  have h1 := finrank_Tsp (a := a) (J := J)
  have h2 := finrank_map_add_inf_ker (koszul K) (T3 a J)
  rw [finrank_ker_koszul h0, T3, finrank_piU] at h2
  have h3 := finrank_eval2 (a := a) (J := J)
  rw [T3]
  omega

/-- **(d), the cubic budget.** Let `J = X ⊕ W` and suppose the Koszul bound for `J` is an
equality. A formal element of `W ⊗ P₂` whose value lies in `X·P₂` is the `W`-part of a formal
quadratic relation of `J`, hence of a `P₁`-combination of relations in `T(J)`; relations in
`T(X)` contribute nothing. So the kernel of `W ⊗ P₂ → JP₂/XP₂` has dimension at most
`3(dim T(J) − dim T(X))`, and

  `dim XP₂ + 6 dim W + 3 dim T(X) ≤ dim JP₂ + 3 dim T(J)`. -/
theorem cubic_budget (h0 : a 0 = 1) {X W J : Submodule K A} [FiniteDimensional K J]
    (hXW : X ⊓ W = ⊥) (hJ : X ⊔ W = J)
    (heq : finrank K (mulP1 a (mulP1 a J)) + 3 * finrank K J =
      3 * finrank K (mulP1 a J) + finrank K (Hsp a J)) :
    finrank K (mulP1 a (mulP1 a X)) + 6 * finrank K W + 3 * finrank K (Tsp a X) ≤
      finrank K (mulP1 a (mulP1 a J)) + 3 * finrank K (Tsp a J) := by
  have hXJ : X ≤ J := hJ ▸ le_sup_left
  have hWJ : W ≤ J := hJ ▸ le_sup_right
  have : FiniteDimensional K X := Submodule.finiteDimensional_of_le hXJ
  have : FiniteDimensional K W := Submodule.finiteDimensional_of_le hWJ
  set E := eval2 K a with hE
  set P := mulP1 a (mulP1 a X) with hP
  set C := mulP1 a (mulP1 a J) with hC
  set L := (piU 6 W).map E with hL
  set N := piU 6 W ⊓ (P.comap E) with hN
  have : FiniteDimensional K N := Submodule.finiteDimensional_of_le inf_le_left
  -- `dim (P ⊔ L) + dim N = dim P + 6 dim W`
  have hNmap : N.map E = L ⊓ P := by
    apply le_antisymm
    · rintro _ ⟨w, ⟨hw, hwP⟩, rfl⟩
      exact ⟨⟨w, hw, rfl⟩, hwP⟩
    · rintro _ ⟨⟨w, hw, rfl⟩, hwP⟩
      exact ⟨w, ⟨hw, hwP⟩, rfl⟩
  have hNker : N ⊓ LinearMap.ker E = piU 6 W ⊓ LinearMap.ker E := by
    apply le_antisymm
    · exact inf_le_inf_right _ inf_le_left
    · rintro w ⟨hw, hk⟩
      refine ⟨⟨hw, ?_⟩, hk⟩
      change E w ∈ P
      rw [LinearMap.mem_ker.1 hk]; exact P.zero_mem
  have r1 := finrank_map_add_inf_ker E N
  have r2 := finrank_map_add_inf_ker E (piU 6 W)
  rw [hNmap, hNker] at r1
  rw [finrank_piU] at r2
  change finrank K L + _ = _ at r2
  have r3 := Submodule.finrank_sup_add_finrank_inf_eq L P
  -- `P ⊔ L ≤ C`
  have hPC : P ⊔ L ≤ C := by
    have hP' : P = (piU 6 X).map E := (map_eval2 (a := a) (J := X)).symm
    have hC' : C = (piU 6 J).map E := (map_eval2 (a := a) (J := J)).symm
    rw [hP', hC', hL]
    exact sup_le (Submodule.map_mono fun x hx => mem_piU.2 fun i => hXJ (mem_piU.1 hx i))
      (Submodule.map_mono fun x hx => mem_piU.2 fun i => hWJ (mem_piU.1 hx i))
  have r4 := Submodule.finrank_mono hPC
  rw [sup_comm] at r4
  -- `dim N ≤ 3 (dim T(J) − dim T(X))`
  set Q := modVec 6 X with hQ
  have hQinj : N ⊓ LinearMap.ker Q = ⊥ := by
    rw [eq_bot_iff]
    rintro w ⟨hw, hk⟩
    have h1 := mem_piU.1 hw.1
    have h2 := mem_piU.1 (modVec_eq_zero.1 (LinearMap.mem_ker.1 hk))
    rw [Submodule.mem_bot]
    funext i
    have : w i ∈ X ⊓ W := ⟨h2 i, h1 i⟩
    rw [hXW] at this
    exact (Submodule.mem_bot K).1 this
  have r5 := finrank_map_add_inf_ker Q N
  rw [hQinj, finrank_bot] at r5
  have hrel := rel2_eq_koszul h0 heq
  have hNQ : N.map Q ≤ (piU 3 (Tsp a J)).map (Q.comp (koszul K)) := by
    rintro _ ⟨w, ⟨hw, hwP⟩, rfl⟩
    have hwP' : E w ∈ (piU 6 X).map E := (map_eval2 (a := a) (J := X)).symm ▸ hwP
    obtain ⟨x, hx, hxw⟩ := hwP'
    have hmem : w - x ∈ piU 6 J ⊓ LinearMap.ker E := by
      refine ⟨mem_piU.2 fun i => J.sub_mem (hWJ (mem_piU.1 hw i)) (hXJ (mem_piU.1 hx i)), ?_⟩
      show E (w - x) = 0
      rw [map_sub, hxw, sub_self]
    rw [← hrel] at hmem
    obtain ⟨t, ht, hte⟩ := hmem
    refine ⟨t, ht, ?_⟩
    rw [LinearMap.comp_apply, hte, map_sub, (modVec_eq_zero (X := X)).2 hx, sub_zero]
  have hT3 : piU 3 (Tsp a X) ≤ piU 3 (Tsp a J) ⊓ LinearMap.ker (Q.comp (koszul K)) := by
    intro t ht
    refine ⟨mem_piU.2 fun j => Tsp_mono hXJ (mem_piU.1 ht j), ?_⟩
    show (Q.comp (koszul K)) t = 0
    rw [LinearMap.comp_apply, modVec_eq_zero, mem_piU]
    have hm := fun j i => mem_piU.1 (mem_piU.1 ht j).1 i
    intro k
    rw [koszul_apply]
    fin_cases k <;> simp only [Fin.zero_eta, Fin.mk_one, Fin.reduceFinMk, Matrix.cons_val] <;>
      first
      | exact hm _ _
      | exact X.add_mem (hm _ _) (hm _ _)
  have r6 := finrank_map_add_inf_ker (Q.comp (koszul K)) (piU 3 (Tsp a J))
  have r7 := Submodule.finrank_mono hNQ
  have r8 := Submodule.finrank_mono hT3
  rw [finrank_piU] at r6 r8
  omega

/-- A complement of `X` inside `J`. -/
theorem exists_compl_in {X J : Submodule K A} (h : X ≤ J) :
    ∃ W : Submodule K A, X ⊓ W = ⊥ ∧ X ⊔ W = J := by
  obtain ⟨W', hW'⟩ := Submodule.exists_isCompl X
  refine ⟨W' ⊓ J, ?_, ?_⟩
  · rw [← inf_assoc, hW'.inf_eq_bot, bot_inf_eq]
  · rw [← sup_inf_assoc_of_le W' h, hW'.sup_eq_top, top_inf_eq]

/-- (d) in Astra's form: with `dim J = m`, `dim S = 2m − 1`, `dim C = 3m + 1`, `dim H = 4`,
`k = dim HP₁`, `L = dim HP₂`, `G = m − k`:

  `dim HP₃ + 6G + 3(3k − L) ≤ (3m + 1) + 3(m + 1)`,

i.e. `3m + 1 ≥ dim HP₃ + 6G − 3(m − 11 − t)` with `t = 3k − L − 12`. -/
theorem cubic_budget_frame (h0 : a 0 = 1) {J : Submodule K A} [FiniteDimensional K J] {m : ℕ}
    (dJ : finrank K J = m) (dS : finrank K (mulP1 a J) = 2 * m - 1)
    (dC : finrank K (mulP1 a (mulP1 a J)) = 3 * m + 1) (dH : finrank K (Hsp a J) = 4)
    (hm : 1 ≤ m) :
    finrank K (HP a (Hsp a J) 3) + 6 * (m - finrank K (HP a (Hsp a J) 1)) +
        3 * (3 * finrank K (HP a (Hsp a J) 1) - finrank K (HP a (Hsp a J) 2)) ≤
      (3 * m + 1) + 3 * (m + 1) := by
  set X := mulP1 a (Hsp a J) with hX
  have hXJ : X ≤ J := mulP1_Hsp_le J
  have : FiniteDimensional K X := Submodule.finiteDimensional_of_le hXJ
  obtain ⟨W, hXW, hJ⟩ := exists_compl_in hXJ
  have : FiniteDimensional K W := Submodule.finiteDimensional_of_le (hJ ▸ le_sup_right)
  have heq : finrank K (mulP1 a (mulP1 a J)) + 3 * finrank K J =
      3 * finrank K (mulP1 a J) + finrank K (Hsp a J) := by
    rw [dC, dJ, dS, dH]; omega
  have hb := cubic_budget h0 hXW hJ heq
  have hW : finrank K X + finrank K W = m := by
    have := Submodule.finrank_sup_add_finrank_inf_eq X W
    rw [hXW, finrank_bot, hJ, dJ] at this; omega
  have hTX := finrank_Tsp (a := a) (J := X)
  have hTJ := finrank_Tsp (a := a) (J := J)
  change finrank K (mulP1 a (mulP1 a X)) + 6 * (m - finrank K X) +
      3 * (3 * finrank K X - finrank K (mulP1 a X)) ≤ _
  rw [dJ, dS] at hTJ
  omega

end Budget

section Normal

/-- (c), the binary normal identity: for binary columns `p, q` (entries with `x² = x`) over a
ring of characteristic two, `(p + zq) × (p + zq)^[2] = z(1 + z)(p × q)`. -/
theorem binary_normal {R : Type*} [CommRing R] (h2 : (2 : R) = 0) (p q : Fin 3 → R)
    (hp : ∀ i, p i * p i = p i) (hq : ∀ i, q i * q i = q i) (z : R) :
    let v : Fin 3 → R := fun i => p i + z * q i
    let w : Fin 3 → R := fun i => v i * v i
    (![v 1 * w 2 - v 2 * w 1, v 2 * w 0 - v 0 * w 2, v 0 * w 1 - v 1 * w 0] : Fin 3 → R) =
      fun i => z * (1 + z) *
        (![p 1 * q 2 - p 2 * q 1, p 2 * q 0 - p 0 * q 2, p 0 * q 1 - p 1 * q 0] : Fin 3 → R) i := by
  intro v w
  have hw : ∀ i, w i = p i + z * z * q i := by
    intro i
    change (p i + z * q i) * (p i + z * q i) = _
    linear_combination hp i + z * z * hq i + z * p i * q i * h2
  funext i
  fin_cases i
  · simp only [Fin.zero_eta, Matrix.cons_val, hw, v]
    linear_combination (-z * (p 1 * q 2 - p 2 * q 1)) * h2
  · simp only [Fin.mk_one, Matrix.cons_val, hw, v]
    linear_combination (-z * (p 2 * q 0 - p 0 * q 2)) * h2
  · simp only [Fin.reduceFinMk, Matrix.cons_val, hw, v]
    linear_combination (-z * (p 0 * q 1 - p 1 * q 0)) * h2

end Normal

section Table

/-- **(e), the table at `m = 11`** (Astra's `budgets`, nachgerechnet as arithmetic). Inputs:
`k ≤ 11` (`HP₁ ⊆ J`), `L ≤ 21` (`HP₂ ⊆ S`), `L = 21` if `k = 11`, (b): `12 ≤ 3k − L ≤ 12`,
(d): `HP₃ + 6(11 − k) + 3(3k − L) ≤ 34 + 36`, and the second inequality of (c),
`L − u + 12 ≤ dim HP₃`, with `u ≤ 2`. Output: `(k, L) = (11, 21)` or `(k, L, u) = (10, 18, 2)`. -/
theorem budget_table_e11 {k L c3 u : ℕ} (hk : k ≤ 11) (hL : L ≤ 21) (_hkL : k = 11 → L = 21)
    (hb1 : 12 + L ≤ 3 * k) (hb2 : 3 * k ≤ 12 + L)
    (hd : c3 + 6 * (11 - k) + 3 * (3 * k - L) ≤ 34 + 36) (hc : L + 12 ≤ c3 + u) (hu : u ≤ 2) :
    (k = 11 ∧ L = 21) ∨ (k = 10 ∧ L = 18 ∧ u = 2) := by
  omega

end Table

end YangBounds.MovingFrame
