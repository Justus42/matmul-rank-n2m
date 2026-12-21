module

public import YangBounds.A10Dict
public import YangBounds.M11Eight
public import YangBounds.M11Reduce

@[expose] public section

/-! # The open part of the `m = 11` chain over `F₂` (profile `A₁₁`)

Außerhalb der Stufen, ungeprüft, kein Status.

Prose source: `erkundung/a10-a12/fable-beweisarchitektur.md`, §§1–6 (Satz 3 at `m = 11`), and
`erkundung/a10-a12/codex-astra-a11-a12-f2.md` (A₁₁ by the colour decomposition; the exception
`r = (9,6,6)` with `e_c ≤ 1`).

The dictionary of `A10Dict.lean` (`paket-a10`) is defined for every `m`. **`OpenA11 alg`** collects,
for an algorithm of length 54 for `⟨3,2,11⟩` over `ZMod 2`, the hypotheses of
`no_two_relations_eleven` that Fable's steps K3–K7 at `m = 11` have to supply: at most twelve
rank-two terms, nonzero right values on them, (L), `PointS1` and two different nonempty relations.
`not_openA11` shows that they cannot hold together (with the eight-term table `eightCore` from
`M11Eight.lean`), and `eleven_rank_of_openA11` turns them into
`55 ≤ tensorRank (ZMod 2) 3 2 11`. -/

namespace YangBounds.A10

open Finset Module

section Dict

variable {m r : ℕ} (alg : BilinearAlgorithm (ZMod 2) 3 2 m r)

/-- **The open part at `m = 11`** (Fable's K3–K7 at `m = 11` for these data): at most twelve
rank-two terms (frame bridge and counting identity, `|Ω| = m + 1`), nonzero right values ((T3)),
(L) (Lemma R2), S1 with point directness (Lemma S, Lemma H, Lemma P; at `m = 11` including the
exception `r = (9,6,6)`) and two different nonempty relations (Lemma R1). -/
def OpenA11 : Prop :=
  Fintype.card (OmegaT alg) ≤ 12 ∧ (∀ t c, rval alg t c ≠ 0) ∧
    (∀ T, IsMinRel (frameOf alg) (rval alg) T → 6 ≤ (lines (frameOf alg) T).card) ∧
    PointS1 (frameOf alg) (rval alg) ∧
    ∃ T₁ T₂ : Finset (OmegaT alg), IsRel (frameOf alg) (rval alg) T₁ ∧
      IsRel (frameOf alg) (rval alg) T₂ ∧ T₁.Nonempty ∧ T₂.Nonempty ∧ T₁ ≠ T₂

/-- The open hypotheses at `m = 11` cannot hold together. -/
theorem not_openA11 : ¬OpenA11 alg := by
  rintro ⟨hΩ, hRne, hL, hPS, T₁, T₂, h₁, h₂, hn₁, hn₂, hne⟩
  exact no_two_relations_eleven eightCore hΩ (frame_valid alg) (rightVal_sum alg) hRne hL hPS h₁ h₂
    hn₁ hn₂ hne

end Dict

/-- **Reduction of `55 ≤ R_{F₂}(⟨3,2,11⟩)` to the open part.** If every algorithm of length 54
over `ZMod 2` satisfies `OpenA11`, the rank is at least 55. The
lower bound 54 is `binary_eleven_rank_ge_54` (`M11Reduce.lean`). -/
theorem eleven_rank_of_openA11
    (hOpen : ∀ alg : BilinearAlgorithm (ZMod 2) 3 2 11 54, OpenA11 alg) :
    55 ≤ YangBounds.tensorRank (ZMod 2) 3 2 11 := by
  have h54 := YangBounds.Slope.Binary.binary_eleven_rank_ge_54
  by_contra h
  have heq : YangBounds.tensorRank (ZMod 2) 3 2 11 = 54 := by omega
  obtain ⟨alg⟩ := tensorRank_attained (K := ZMod 2) (n := 3) (l := 2) (m := 11)
  rw [heq] at alg
  exact not_openA11 alg (hOpen alg)

end YangBounds.A10
