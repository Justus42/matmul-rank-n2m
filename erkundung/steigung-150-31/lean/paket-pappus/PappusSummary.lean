module

public import YangBounds.PappusBinary16
public import YangBounds.PappusFloor
public import YangBounds.Slope1722

/-! # Pappus rank bounds and the slope away from characteristic two

Display the statements with their field hypotheses and audit their dependencies.
The slope theorem uses the equivalent rank definition in `YangBounds`. -/

open MatMulRank.Pappus

#check rank14_of_third
#check ranks_of_third
#check rank16
#check rank17_upper
#check rank17_lower
#check upper_bound_floor14
#check YangBounds.lower_bound_slope_1722_355

#print axioms rank14_of_third
#print axioms ranks_of_third
#print axioms rank16
#print axioms rank17_upper
#print axioms rank17_lower
#print axioms upper_bound_floor14
#print axioms YangBounds.lower_bound_slope_1722_355
