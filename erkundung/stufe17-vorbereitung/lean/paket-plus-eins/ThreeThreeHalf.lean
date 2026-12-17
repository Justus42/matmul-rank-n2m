module
-- Außerhalb der Stufen, ungeprüft, kein Status.

public import YangBounds.ThreeThreeBalance

@[expose] public section

/-!
# ⟨3,3,m⟩ plus one: the half `g ≤ 2`

Package `paket-plus-eins` (`erkundung/stufe17-vorbereitung/lean/paket-plus-eins/`), outside the
project stages, not checked, no status.

Role in this package: the half `g ≤ 2`, used by `ThreeThreeClosure.lean`. Needed for the end theorem
`three_three_plus_one_ge_five` (`PlusOneFamilySolution.lean`).

Origin: `erkundung/format-npm/lean/paket-stapleton/ThreeThreeHalf.lean`. Declarations that no end
theorem needs were removed in the clean-up round; sources, plans, tasks and stage names below refer
to that origin.

Prose source: `erkundung/fable-333-plus-eins.md` (Fable), §4.3, §6.1.

## Main results

* `HigherClosure alg`: Fable's (AS) for the chain, in the form used in §6.1: for `0 ≠ v ∈ C_k`
  the vectors `q₁^α q₂^β ⊙ v` with `α + β ≤ k + 1` are linearly independent. (Fable states
  (AS) as the injectivity of `Π ↦ Π(1, q₁, q₂) ⊙ v` on the forms of degree `k + 1` in three
  variables; dehomogenising at the first variable gives exactly these monomials.)
* `closure_bound`: under `HigherClosure`, `C_k ≠ 0` implies `(k+2)(k+3) ≤ 2·dim J`, i.e.
  Fable's `C(k+3, 2) ≤ 2m`.
* `half_g_le_two` (Fable §6.1): over an infinite field, with SN1 and `HigherClosure`, there is
  no algorithm for `⟨3,3,m⟩` of length `6m + e` with `e ≤ 1`, `g = 2h − l ≤ 2` and `m ≥ 6`.
* `gen_half_g_le_two`: the same at the generic point, for every decomposition with nonzero
  left forms over any field `K`, with `HigherClosure` for `genAlg alg` as hypothesis.

**Open in this file:** `HigherClosure` itself, i.e. (AS) in every degree and every
characteristic, is a hypothesis here and not proved (see the report).

## Deviation from the prose

Fable §6.1 splits into `g = 0, 1, 2`. Here one choice `k = ⌊(s − 1)/2⌋` covers all three cases:
then `s − k·g ≥ s − 2k ≥ 1`, and `4k + 7 ≥ 3m` from `2s ≥ 3m − 3`. The final inequality
`(3m + 1)(3m + 5) > 64 m` holds for `m ≥ 6`, as in Fable's case `g = 2`.

No `sorry`, no own axiom, no `native_decide`.
-/

namespace YangBounds
namespace ThreeThree

open Module PlusOne

universe u

section Half

variable {K : Type u} [Field K] {a m r : ℕ} (alg : BilinearAlgorithm K (2 + 1) (a + 1) m r)

/-- Index set `{(α, β) : α + β ≤ k + 1}` as `Σ j < k + 2, Fin (j + 1)` (`α = i`, `β = j − i`). -/
abbrev MonIdx (k : ℕ) := Σ j : Fin (k + 2), Fin (j.val + 1)

/-- The monomial vectors `q₁^α q₂^β ⊙ v`, `α + β ≤ k + 1`. -/
def monVec (k : ℕ) (v : Fin r → K) : MonIdx k → (Fin r → K) := fun p =>
  (Tq alg 1 ^ (p.2 : ℕ)) ((Tq alg 2 ^ (p.1.val - p.2.val)) v)

/-- **(AS) for the chain** (Fable §4.3, in the form used in §6.1). -/
def HigherClosure : Prop :=
  ∀ (k : ℕ) (v : Fin r → K), v ∈ chain33 alg (k + 2) → v ≠ 0 →
    LinearIndependent K (monVec alg k v)

theorem card_monIdx (k : ℕ) : 2 * Fintype.card (MonIdx k) = (k + 2) * (k + 3) := by
  rw [Fintype.card_sigma]
  simp only [Fintype.card_fin]
  rw [Fin.sum_univ_eq_sum_range (fun j => j + 1) (k + 2)]
  induction k with
  | zero => simp [Finset.sum_range_succ]
  | succ k ih =>
    rw [Finset.sum_range_succ, Nat.mul_add, ih]
    ring

/-- **The bound from (AS)**: if `C_k ≠ 0`, then `(k+2)(k+3) ≤ 2·dim J`, i.e.
`C(k+3, 2) ≤ dim J`. -/
theorem closure_bound (h1 : SN1 alg) (hAS : HigherClosure alg) (k : ℕ)
    (hne : chain33 alg (k + 2) ≠ ⊥) : (k + 2) * (k + 3) ≤ 2 * (a * m) := by
  obtain ⟨v, hv, hv0⟩ := Submodule.exists_mem_ne_zero_of_ne_bot hne
  have hli := hAS k v hv hv0
  obtain ⟨hJP, hT1, hT2, _⟩ := chain33_hyps alg h1
  have hspan : Submodule.span K (Set.range (monVec alg k v)) ≤ J alg := by
    rw [Submodule.span_le]
    rintro _ ⟨p, rfl⟩
    have := pow_mem_chain_one hJP hT1 hT2 (p.2 : ℕ) (p.1.val - p.2.val) (k + 1) v
      (by have := p.2.2; have := p.1.2; omega) hv
    exact this
  have h := Submodule.finrank_mono hspan
  rw [finrank_span_eq_card hli, finrank_J alg h1] at h
  have hc := card_monIdx k
  omega

/-- `l ≤ m + e`: `P ⊆ 𝒦` and `dim 𝒦 = (a+1)m + e`. -/
theorem l_le (h1 : SN1 alg) (e : ℕ) (hr : r = (2 + 1 + (a + 1)) * m + e) :
    a * m + finrank K (LinearMap.range (Lq alg)) ≤ (a + 1) * m + e := by
  have h := Submodule.finrank_mono (AJ_le_ker alg h1)
  rw [finrank_P alg h1, finrank_ker_W alg e hr] at h
  exact h

/-- The arithmetic of Fable §6.1, for all `g ≤ 2` at once. -/
theorem arith_half {m k : ℕ} (hm : 6 ≤ m) (hk : 3 * m ≤ 4 * k + 7)
    (hb : (k + 2) * (k + 3) ≤ 4 * m) : False := by
  nlinarith

/-- **The half `g ≤ 2`** (Fable §6.1): over an infinite field, with SN1 and (AS) for the chain,
no algorithm for `⟨3,3,m⟩` of length `6m + e` with `e ≤ 1`, `g = 2h − l ≤ 2` and `m ≥ 6`
exists. -/
theorem half_g_le_two [Infinite K] (alg : BilinearAlgorithm K (2 + 1) (2 + 1) m r)
    (h1 : SN1 alg) (hAS : HigherClosure alg) (e : ℕ) (he : e ≤ 1)
    (hr : r = (2 + 1 + (2 + 1)) * m + e) (hm : 6 ≤ m)
    (hg : 2 * finrank K (LinearMap.range (Hq alg)) ≤ finrank K (LinearMap.range (Lq alg)) + 2) :
    False := by
  obtain ⟨hJP, hT1, hT2, hc⟩ := chain33_hyps alg h1
  set h := finrank K (LinearMap.range (Hq alg))
  set l := finrank K (LinearMap.range (Lq alg))
  set s := finrank K (commonKer alg)
  have hl := l_le alg h1 e hr
  have hhs : h + s = 2 * m := finrank_range_Hq_two alg
  have hs2 : finrank K (chain33 alg 2) = s := finrank_chain33_two alg h1
  have hL12 := layer_two_le33 alg h1
  -- `dim V₂ ≤ g := 2h − l ≤ 2`
  set g := 2 * h - l with hgdef
  have hg2 : g ≤ 2 := by omega
  have hV2 : finrank K (chain33 alg 2) - finrank K (chain33 alg 3) ≤ g := by omega
  have hK := chain_lower hJP hT1 hT2 hc hg2 hV2
  -- `2s ≥ 3m − 3`, so `s ≥ 1`
  have hs : 3 * m ≤ 2 * s + 3 := by omega
  set k := (s - 1) / 2 with hkdef
  have hk1 : 2 * k + 1 ≤ s := by omega
  have hk2 : s ≤ 2 * k + 2 := by omega
  have hCk := hK k
  rw [← chain33, hs2] at hCk
  have hpos : 0 < finrank K (chain33 alg (k + 2)) := by
    have : k * g ≤ 2 * k := by rw [mul_comm 2 k]; exact Nat.mul_le_mul_left k hg2
    omega
  have hne : chain33 alg (k + 2) ≠ ⊥ := by
    intro hbot
    rw [hbot, finrank_bot] at hpos
    exact lt_irrefl 0 hpos
  have hb := closure_bound alg h1 hAS k hne
  exact arith_half (m := m) (k := k) hm (by omega) (by linarith)

/-- **The half `g ≤ 2` at the generic point**: for a decomposition of `⟨3,3,m⟩` of length
`6m + e`, `e ≤ 1`, `m ≥ 6`, with nonzero left forms over any field `K`, if (AS) holds for the
chain of `genAlg alg`, then `g = 2h − l ≥ 3` at the generic point. -/
theorem gen_half_g_le_two (alg : BilinearAlgorithm K (2 + 1) (2 + 1) m r)
    (hα : ∀ t, alg.alpha t ≠ 0) (hAS : HigherClosure (genAlg alg)) (e : ℕ) (he : e ≤ 1)
    (hr : r = (2 + 1 + (2 + 1)) * m + e) (hm : 6 ≤ m) :
    finrank (GField K 2 2) (LinearMap.range (Lq (genAlg alg))) + 3 ≤
      2 * finrank (GField K 2 2) (LinearMap.range (Hq (genAlg alg))) := by
  by_contra hcon
  exact half_g_le_two (genAlg alg) (genSN1 alg hα) hAS e he hr hm (by omega)

end Half

end ThreeThree
end YangBounds
