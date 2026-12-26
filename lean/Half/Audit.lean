import Half.Threshold
import Half.Remarks
import Half.Examples

/-! Prints the definitions in the two theorems and in the examples, their statements and their axioms; `check.sh` compares the output with `audit.txt`. -/

#print Halfspace.Cube
#print Halfspace.sg
#print Halfspace.lin
#print Halfspace.Ex
#print Halfspace.W
#print Halfspace.dot
#print Halfspace.sd
#print Halfspace.H
#print Halfspace.Delta
#print Halfspace.IsPair
#check @Halfspace.regular_halfspaces
#check @Halfspace.regular_halfspaces_threshold
#check @Halfspace.exists_regular
#check @Halfspace.Delta_small
#check @Halfspace.pair_sd
#check @Halfspace.pair_H
#check @Halfspace.pair_Delta
#check @Halfspace.majority_even
#check @Halfspace.majority_odd
#print axioms Halfspace.regular_halfspaces
#print axioms Halfspace.regular_halfspaces_threshold
#print axioms Halfspace.exists_regular
#print axioms Halfspace.Delta_small
#print axioms Halfspace.pair_sd
#print axioms Halfspace.pair_H
#print axioms Halfspace.pair_Delta
#print axioms Halfspace.majority_even
#print axioms Halfspace.majority_odd
