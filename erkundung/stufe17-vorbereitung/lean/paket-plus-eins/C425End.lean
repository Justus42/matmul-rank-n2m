module
-- Außerhalb der Stufen, ungeprüft, kein Status.

public import YangBounds.A425
public import YangBounds.C425Satz

@[expose] public section

/-!
# `⟨4,2,5⟩`: the end theorem without hypotheses

Exploration package `erkundung/n2n/lean/paket-425/` (outside the project stages, not checked,
no status).

Stage E4 (`A425.lean`) gives `SatzA425` and the end theorem with `SatzC425` as the only
hypothesis (`A425.n425_rank_ge_of_C`); stage E2 (`C425Satz.lean`) gives `SatzC425`
(`C425.satzC425_holds`). Together: `32 ≤ R_K(⟨4,2,5⟩)` over every field, without hypotheses.

No `sorry`, no own axiom, no `native_decide`.
-/

namespace YangBounds
namespace C425

universe u

/-- **`32 ≤ R_K(⟨4,2,5⟩)` over every field**, without hypotheses. -/
theorem n425_rank_ge_final (K : Type u) [Field K] : 32 ≤ tensorRank K 4 2 5 :=
  A425.n425_rank_ge_of_C satzC425_holds K

end C425
end YangBounds

#print axioms YangBounds.C425.n425_rank_ge_final
