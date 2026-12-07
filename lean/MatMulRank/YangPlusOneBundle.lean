module

public import MatMulRank.Definitions
public import MatMulRank.Solution
public import MatMulRank.SolutionFamily
public import MatMulRank.SolutionFamily3
public import YangBounds.YangPlusOneAnyChar
public import YangBounds.SlopeFifteen
public import YangBounds.SlopeTwentyOne
public import YangBounds.SlopeSixteenCharTwoWzeroR1

@[expose] public section

/-!
# Yang plus one for `⟨3, 2, m⟩`, every `m ≥ 12`, every field

`MatMulRank.yang_plus_one_from_twelve`: for every field `K` and every `m ≥ 12`,
`24 * m + 7 ≤ 5 * R_K(⟨3, 2, m⟩)`.

The proof is a case split on `m % 5`; every case is a theorem that already exists:

| `m % 5` | values of `m` | theorem |
|---|---|---|
| 0 | 15 | `YangBounds.lower_bound_yang_plus_one_fifteen` |
| 0 | 20, 25, … | `YangBounds.lower_bound_yang_plus_one_seventeen_all` |
| 1 | 16 | `YangBounds.lower_bound_yang_plus_one_sixteen_any` |
| 1 | 21, 26, … | `YangBounds.lower_bound_yang_plus_one_seventeen_all` |
| 2 | 12, 17, 22, … | `MatMulRank.lower_bound_family` (B-036), with `m = 5k + 2`, `k ≥ 2` |
| 3 | 13, 18, 23, … | `MatMulRank.lower_bound_family3` (B-037), with `m = 5k + 3`, `k ≥ 2` |
| 4 | 14, 19, 24, … | `YangBounds.lower_bound_yang_plus_one_four_mod_five` |

For `m = 5k + 2` one has `24 * m + 7 = 5 * (24 * k + 11)`, and for `m = 5k + 3` one has
`24 * m + 7 = 5 * (24 * k + 16) - 1`. The theorems stated over `YangBounds.tensorRank` are
transported along `MatMulRank.tensorRank_eq_yangBounds` (`MatMulRank/Solution.lean`).
The theorems `MatMulRank.lower_bound_family` and `MatMulRank.lower_bound_family3` are used as
they stand in `MatMulRank/SolutionFamily.lean` and `MatMulRank/SolutionFamily3.lean`; this file
changes neither of them.
-/

namespace MatMulRank

universe u

/-- **Yang plus one from `m = 12` on.** For every field `K` and every `m ≥ 12`:
`24 * m + 7 ≤ 5 * R_K(⟨3, 2, m⟩)`. -/
theorem yang_plus_one_from_twelve (K : Type u) [Field K] (m : ℕ) (hm : 12 ≤ m) :
    24 * m + 7 ≤ 5 * tensorRank K 3 2 m := by
  obtain h | h | h | h | h :
      m % 5 = 0 ∨ m % 5 = 1 ∨ m % 5 = 2 ∨ m % 5 = 3 ∨ m % 5 = 4 := by omega
  · -- `m ≡ 0 (mod 5)`: `m = 15` or `m ≥ 20`
    rw [tensorRank_eq_yangBounds]
    by_cases h15 : m = 15
    · subst h15
      exact YangBounds.lower_bound_yang_plus_one_fifteen K
    · exact YangBounds.lower_bound_yang_plus_one_seventeen_all K m (by omega) (Or.inl h)
  · -- `m ≡ 1 (mod 5)`: `m = 16` or `m ≥ 21`
    rw [tensorRank_eq_yangBounds]
    by_cases h16 : m = 16
    · subst h16
      exact YangBounds.lower_bound_yang_plus_one_sixteen_any K
    · exact YangBounds.lower_bound_yang_plus_one_seventeen_all K m (by omega) (Or.inr h)
  · -- `m ≡ 2 (mod 5)`: `m = 5k + 2` with `k ≥ 2`, B-036
    obtain ⟨k, rfl⟩ : ∃ k, m = 5 * k + 2 := ⟨m / 5, by omega⟩
    have hB := lower_bound_family K k (by omega)
    omega
  · -- `m ≡ 3 (mod 5)`: `m = 5k + 3` with `k ≥ 2`, B-037
    obtain ⟨k, rfl⟩ : ∃ k, m = 5 * k + 3 := ⟨m / 5, by omega⟩
    have hB := lower_bound_family3 K k (by omega)
    omega
  · -- `m ≡ 4 (mod 5)`: `m ≥ 14`
    rw [tensorRank_eq_yangBounds]
    exact YangBounds.lower_bound_yang_plus_one_four_mod_five K m (by omega) h

end MatMulRank

#print axioms MatMulRank.yang_plus_one_from_twelve
