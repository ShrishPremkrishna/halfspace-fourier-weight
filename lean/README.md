# Lean proof: halfspaces with small coefficients

For a unit vector `a` with small coefficients and no ties, the sign of `a.x` has weight at least `2/π + c ∑ a_i^4` on degree one (`Half/Main.lean`, `regular_halfspaces`); for every threshold and either value on ties the weight on degrees zero and one is at least `2/π` (`Half/Threshold.lean`, `regular_halfspaces_threshold`). `δ` and `c` exist; no values are given.

- **Check:** `LEAN_PACKAGE_DIR=<folder with the packages of lake-manifest.json> JOBS=4 ./check.sh` builds everything from nothing in about a minute, refuses `sorry`, new axioms and changes of the language, and compares definitions, statements and axioms with `audit.txt`.
- **Two other kernels:** `./second-kernel.sh` after it. con-leche and nanoda read the theorems with everything they use; con-leche also compares them with `Challenge.lean`, which states definitions and theorems with mathlib alone.
- **What to read:** `Half/Defs.lean` (`Cube`, `sg`, `lin`, `Ex`, `W` are all the definitions in the two theorems) and `audit.txt`. `Half/Remarks.lean` shows that the hypotheses can be met for every `δ`. `Half/Examples.lean` has the weight of majority and the example of equality; for the latter `audit.txt` also prints `dot`, `sd`, `H`, `Delta` and `IsPair`.

| Files | Content |
|---|---|
| Basic, Cube, Szarek, Normal | finite sums over the cube, Bessel, Szarek's inequality with stability, normal forms near a tie |
| Majorant, Rounding | Szarek's inequality for rounding errors, and what follows from near equality |
| Fourier1d, Dist, Tail, Moment, CaseA, Resonance, Lattice | the first moment as an integral; either it exceeds the normal one, or `a` is close to a multiple of integer vectors with one resonance |
| CosProd, LatInt, Moments, Conc, Fold, FirstMoment, SignLin, SliceCos, SliceMoment, Slices | the integer form: first moment, sign, slices |
| Excess, TieAlg, TieTools, CaseI, CaseII, Finish, Main | the excess, breaking of ties, the theorem |
| QFun, Threshold | every threshold |
| Remarks, Examples | the hypotheses can be met; majority and Wallis' product, equality for a pair |
