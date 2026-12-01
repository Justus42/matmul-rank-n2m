module

public import YangBounds.R328Endsatz
public import YangBounds.Fam3Endsatz

@[expose] public section

/-!
# L-35: `24k + 16 ≤ R(⟨3,2,5k+3⟩)` for every `k ≥ 1` (addendum without status)

Task S12-10 (stage 12, round 3): skeleton, composition L-35 of `lean/prosa/s12_328_bauplan.md`
(Section 7.4, Section 12 item 7, Section 14). **Composed** from L-31 (`k = 1`) and
`Fam3.lower_bound_family3` (`k ≥ 2`). No `sorry` of its own. The files of B-037 are not
changed; this theorem is not in a statement file and has no comparator configuration.
-/

namespace YangBounds
namespace R328

universe u

/-- **L-35** (addendum). For every field `K` and every `k ≥ 1`:
`24k + 16 ≤ R_K(⟨3,2,5k+3⟩)`. -/
theorem lower_bound_family3_ge_one (K : Type u) [Field K] (k : ℕ) (hk : 1 ≤ k) :
    24 * k + 16 ≤ tensorRank K 3 2 (5 * k + 3) := by
  rcases Nat.lt_or_ge k 2 with h | h
  · have hk1 : k = 1 := by omega
    subst hk1
    exact lower_bound_328 K
  · exact Fam3.lower_bound_family3 K k h

end R328
end YangBounds
