module

public import YangBounds.K327Defs
public import YangBounds.K327VectorW
public import YangBounds.K327SatzG
public import YangBounds.K327SatzG4
public import YangBounds.K327Local

@[expose] public section

/-!
# G-22: the core (Kern)

Task S6-04 (stage 6, round 2): skeleton, composition G-22 of `lean/prosa/s6_327_bauplan.md`
(Section 3.4). This statement is **proved** here from G-05, G-18, G-19 and G-21 (each
proved in its own file); it has no `sorry` of its own.
-/

namespace YangBounds
namespace K327

open S4BedingterAusschluss MvPolynomial Module

universe u

variable {K : Type u} [Field K]

/-- **G-22** (the core). Over any field there is no algorithm of length 34 for `⟨3,2,7⟩` that
is scaled (SC), satisfies (SN2) and has the fibre property (FE). -/
theorem kern (alg : BilinearAlgorithm K 3 2 7 34) (hs : Scaled alg)
    (h2 : YangN3Teil3.SN2 alg) (hf : FiberProp alg) : False := by
  obtain ⟨w, hw⟩ := (vector_w alg hs h2).1
  obtain ⟨-, -, -, -, -, hOm, -⟩ := satzG_G0_G3 alg hs h2 hf hw
  obtain ⟨z, hz⟩ : (Om alg).Nonempty := Finset.card_pos.mp (by omega)
  exact (satzG_G4 alg hs h2 hf hw z hz).2 (local_contradiction alg hs h2 hf hw z hz)

end K327
end YangBounds
