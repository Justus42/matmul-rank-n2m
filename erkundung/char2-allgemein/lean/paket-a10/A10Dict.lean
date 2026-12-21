module

public import YangBounds.Basic
public import YangBounds.A10Lower

@[expose] public section

/-! # The binary dictionary for `⟨3,2,m⟩` over `F₂` and the open part of the `m = 10` chain

Außerhalb der Stufen, ungeprüft, kein Status.

Prose source: `erkundung/a10-a12/fable-beweisarchitektur.md`, §1 (colours, left and right values,
rank-two terms `Ω`, frames).

For an algorithm `alg` for `⟨3,2,m⟩` over `ZMod 2` with factors `A_t` (`3 × 2`) and `B_t`
(`2 × m`) the colours `c = 0, 1, 2` are `v₀ = e₁, v₁ = e₂, v₂ = e₁ + e₂`, and

* `leftVal alg t c = A_t v_c ∈ F₂³` (Fable's `ℓ_c(t)`),
* `rightVal alg t c = B_tᵀ J v_c ∈ F₂^m` with `J = [[0,1],[1,0]]` (Fable's `ρ_c(t)`):
  row `1` of `B_t` for `c = 0`, row `0` for `c = 1`, their sum for `c = 2`;
* `OmegaT alg`: the terms with `ℓ_c(t) ≠ 0` for all three colours (left rank two);
* `frameOf alg t c`: `ℓ_c(t)` in the encoding of `A10Fano.lean`.

`frame_valid` and `rightVal_sum` show that these data meet the standing hypotheses of
`A10Tail.lean` and `A10Lower.lean`. **`OpenA10 alg`** collects the remaining hypotheses of
`no_two_relations_of_pointS1` for these concrete data: at most eleven rank-two terms, nonzero right
values on them, (L), `PointS1` and two different nonempty relations. They are the open part of
Fable's chain (K3–K7, see the report). `not_openA10` shows that they cannot hold together, and
`ten_rank_of_openA10` turns them into `50 ≤ tensorRank (ZMod 2) 3 2 10`. -/

namespace YangBounds.A10

open Finset Module

/-- Bits of a vector of `F₂³` as a point of the encoded Fano plane. -/
def encode (v : Fin 3 → ZMod 2) : Fin 8 :=
  ⟨(v 0).val + 2 * (v 1).val + 4 * (v 2).val, by
    have h0 := (v 0).isLt; have h1 := (v 1).isLt; have h2 := (v 2).isLt
    simp only [ZMod.val] at *
    omega⟩

set_option maxRecDepth 100000 in
theorem encode_add : ∀ v w : Fin 3 → ZMod 2, encode (v + w) = encode v ^^^ encode w := by
  decide +kernel

set_option maxRecDepth 100000 in
theorem encode_eq_zero : ∀ v : Fin 3 → ZMod 2, encode v = 0 → v = 0 := by
  decide +kernel

section Dict

variable {m r : ℕ} (alg : BilinearAlgorithm (ZMod 2) 3 2 m r)

/-- `A_t`, entry `(i, j)` is `α_t(e_{ij})`. -/
def amat (t : Fin r) (i : Fin 3) (j : Fin 2) : ZMod 2 := alg.alpha t (unitMatrix i j)

/-- `B_t`, entry `(i, j)` is `β_t(e_{ij})`. -/
def bmat (t : Fin r) (i : Fin 2) (j : Fin m) : ZMod 2 := alg.beta t (unitMatrix i j)

/-- Fable's left value `ℓ_c(t) = A_t v_c`. -/
def leftVal (t : Fin r) : Fin 3 → Fin 3 → ZMod 2
  | 0 => fun i => amat alg t i 0
  | 1 => fun i => amat alg t i 1
  | 2 => fun i => amat alg t i 0 + amat alg t i 1

/-- Fable's right value `ρ_c(t) = B_tᵀ J v_c`. -/
def rightVal (t : Fin r) : Fin 3 → Fin m → ZMod 2
  | 0 => fun j => bmat alg t 1 j
  | 1 => fun j => bmat alg t 0 j
  | 2 => fun j => bmat alg t 0 j + bmat alg t 1 j

/-- The rank-two terms `Ω`. -/
def OmegaT : Type := {t : Fin r // ∀ c, leftVal alg t c ≠ 0}

instance : Fintype (OmegaT alg) := by unfold OmegaT; infer_instance

instance : DecidableEq (OmegaT alg) := by unfold OmegaT; infer_instance

/-- The frame of a rank-two term. -/
def frameOf (t : OmegaT alg) : Fin 3 → Fin 8 := fun c => encode (leftVal alg t.1 c)

/-- The right values of a rank-two term. -/
def rval (t : OmegaT alg) : Fin 3 → Fin m → ZMod 2 := fun c => rightVal alg t.1 c

theorem frame_valid (t : OmegaT alg) : Valid (frameOf alg t) := by
  have hne : ∀ c, frameOf alg t c ≠ 0 := fun c h => t.2 c (encode_eq_zero _ h)
  have h2 : leftVal alg t.1 2 = leftVal alg t.1 0 + leftVal alg t.1 1 := by
    funext i; simp [leftVal]
  refine ⟨hne 0, hne 1, ?_, ?_⟩
  · intro h
    apply t.2 2
    rw [h2]
    have : encode (leftVal alg t.1 0 + leftVal alg t.1 1) = 0 := by
      rw [encode_add]; simp only [frameOf] at h; rw [h]; simp
    exact encode_eq_zero _ this
  · simp only [frameOf]
    rw [h2, encode_add]

theorem rightVal_sum (t : OmegaT alg) : rval alg t 0 + rval alg t 1 + rval alg t 2 = 0 := by
  funext j
  simp only [rval, rightVal, Pi.add_apply, Pi.zero_apply]
  have : ∀ a b : ZMod 2, b + a + (a + b) = 0 := by decide
  exact this _ _

/-- **The open part at `m = 10`** (Fable's K3–K7 for these data): at most eleven rank-two terms
(K3 and the counting identity), nonzero right values on them ((T3)), (L) (Lemma R2), S1 with point
directness (Lemma S, Lemma H, Lemma P) and two different nonempty relations (Lemma R1). -/
def OpenA10 : Prop :=
  Fintype.card (OmegaT alg) ≤ 11 ∧ (∀ t c, rval alg t c ≠ 0) ∧
    (∀ T, IsMinRel (frameOf alg) (rval alg) T → 6 ≤ (lines (frameOf alg) T).card) ∧
    PointS1 (frameOf alg) (rval alg) ∧
    ∃ T₁ T₂ : Finset (OmegaT alg), IsRel (frameOf alg) (rval alg) T₁ ∧
      IsRel (frameOf alg) (rval alg) T₂ ∧ T₁.Nonempty ∧ T₂.Nonempty ∧ T₁ ≠ T₂

/-- The open hypotheses cannot hold together. -/
theorem not_openA10 : ¬OpenA10 alg := by
  rintro ⟨hΩ, hRne, hL, hPS, T₁, T₂, h₁, h₂, hn₁, hn₂, hne⟩
  exact no_two_relations_of_pointS1 hΩ (frame_valid alg) (rightVal_sum alg) hRne hL hPS h₁ h₂
    hn₁ hn₂ hne

end Dict

/-- **Reduction of `50 ≤ R_{F₂}(⟨3,2,10⟩)` to the open part.** If every algorithm of length 49
over `ZMod 2` satisfied `OpenA10`, and the rank is at least 49, the rank is at least 50. The
lower bound 49 is in `paket-f2-rest` (`binary_slope` with `binaryCoeffs_zmod_two`). -/
theorem ten_rank_of_openA10 (h49 : 49 ≤ YangBounds.tensorRank (ZMod 2) 3 2 10)
    (hOpen : ∀ alg : BilinearAlgorithm (ZMod 2) 3 2 10 49, OpenA10 alg) :
    50 ≤ YangBounds.tensorRank (ZMod 2) 3 2 10 := by
  by_contra h
  have heq : YangBounds.tensorRank (ZMod 2) 3 2 10 = 49 := by omega
  obtain ⟨alg⟩ := tensorRank_attained (K := ZMod 2) (n := 3) (l := 2) (m := 10)
  rw [heq] at alg
  exact not_openA10 alg (hOpen alg)

end YangBounds.A10
