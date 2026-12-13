module

public import YangBounds.PappusCheck

@[expose] public section

namespace MatMulRank.Pappus

variable {R : Type} (a : Arithmetic R)

/-- The output test of `check` for one pair of input matrix units. -/
def checkRow (m : Nat) (ts : List Term) (i j k l : Nat) : Bool :=
  let x := i * 2 + j
  let y := k * m + l
  let us := active a.base x y ts
  (List.range 3).all fun p => (List.range m).all fun q =>
    a.test (dot a x y (p * m + q) us) (i == p && j == k && l == q)

/-- The columns `c * s, ..., c * s + s - 1` of the right input. -/
def checkChunk (m : Nat) (ts : List Term) (s i j k c : Nat) : Bool :=
  (List.range s).all fun t => checkRow a m ts i j k (c * s + t)

variable {a}

theorem upto_zero {P : Nat → Prop} : ∀ n < 0, P n := fun _ h => absurd h (Nat.not_lt_zero _)

theorem upto_succ {P : Nat → Prop} {N : Nat} (h : ∀ n < N, P n) (hN : P N) :
    ∀ n < N + 1, P n := by
  intro n hn
  rcases Nat.lt_succ_iff_lt_or_eq.mp hn with h' | rfl
  · exact h n h'
  · exact hN

theorem upto_two {P : Nat → Prop} (h0 : P 0) (h1 : P 1) : ∀ n < 2, P n :=
  upto_succ (upto_succ upto_zero h0) h1

theorem upto_three {P : Nat → Prop} (h0 : P 0) (h1 : P 1) (h2 : P 2) : ∀ n < 3, P n :=
  upto_succ (upto_two h0 h1) h2

/-- Reassemble `check` from chunks of `s` consecutive columns of the right input. -/
theorem check_of_chunks {m s N : Nat} {ts : List Term} (hs : m ≤ N * s)
    (h : ∀ i < 3, ∀ j < 2, ∀ k < 2, ∀ c < N, checkChunk a m ts s i j k c = true) :
    check a m ts = true := by
  simp only [check, List.all_eq_true, List.mem_range]
  intro i hi j hj k hk l hl
  have hsp : 0 < s := by
    rcases Nat.eq_zero_or_pos s with rfl | hsp
    · omega
    · exact hsp
  have hc := h i hi j hj k hk (l / s) (by rw [Nat.div_lt_iff_lt_mul hsp]; omega)
  simp only [checkChunk, List.all_eq_true, List.mem_range] at hc
  have e := hc (l % s) (Nat.mod_lt _ hsp)
  rw [Nat.div_add_mod'] at e
  simpa only [checkRow, List.all_eq_true, List.mem_range] using e

end MatMulRank.Pappus
