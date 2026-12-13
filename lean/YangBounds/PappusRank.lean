module

public import MatMulRank.YangPlusOneBundle
public import YangBounds.PappusThree
public import YangBounds.PappusDyadic
public import YangBounds.PappusFour

@[expose] public section

namespace MatMulRank.Pappus

variable {K : Type*} [Field K]

theorem exact15 (alg : BilinearAlgorithm K 3 2 15 74) : tensorRank K 3 2 15 = 74 := by
  apply le_antisymm
  · rw [tensorRank_eq_yangBounds]
    exact YangBounds.tensorRank_le alg.toYangBounds
  · have := yang_plus_one_from_twelve K 15 (by decide)
    omega

theorem exact16 (alg : BilinearAlgorithm K 3 2 16 79) : tensorRank K 3 2 16 = 79 := by
  apply le_antisymm
  · rw [tensorRank_eq_yangBounds]
    exact YangBounds.tensorRank_le alg.toYangBounds
  · have := yang_plus_one_from_twelve K 16 (by decide)
    omega

theorem rank15_zmod : tensorRank (ZMod 3) 3 2 15 = 74 := exact15 alg15

theorem rank16_zmod : tensorRank (ZMod 3) 3 2 16 = 79 := exact16 alg16

theorem rank15_ne_two (h : ringChar K ≠ 2) : tensorRank K 3 2 15 = 74 :=
  exact15 (dyadic15 h)

theorem rank16_ne_two (h : ringChar K ≠ 2) : tensorRank K 3 2 16 = 79 :=
  exact16 (dyadic16 h)

theorem rank15_three [CharP K 3] : tensorRank K 3 2 15 = 74 := exact15 (three15 K)

theorem rank16_three [CharP K 3] : tensorRank K 3 2 16 = 79 := exact16 (three16 K)

theorem rank15_four [CharP K 2] (ω : K) (h : ω ^ 2 + ω + 1 = 0) :
    tensorRank K 3 2 15 = 74 := exact15 (four15 ω h)

theorem rank16_four [CharP K 2] (ω : K) (h : ω ^ 2 + ω + 1 = 0) :
    tensorRank K 3 2 16 = 79 := exact16 (four16 ω h)

end MatMulRank.Pappus
