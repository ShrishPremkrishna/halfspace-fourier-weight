# Each statement of the paper and its Lean theorem

All names are in the namespace `Halfspace`, in the folder `lean/Half`. `check.py` tests that every name below exists in the file given. In Lean `k0` is √(2/π), `Lat` is a resonant sequence (Definition 4.4), `L.N` is N, `L.b4` is θ, `sd` is the function s, and the parity is `p = 0` for even and `p = 1` for odd. Statements with o(1) are written with "for every ε > 0, for all large m". The table names the theorem in the form that the proof uses. Displayed formulas inside a proof are not listed one by one.

## Theorems

| Statement | Lean | File |
|---|---|---|
| Theorem 1.1 | `regular_halfspaces` | Main |
| Theorem 1.2 | `regular_halfspaces_threshold` | Threshold |
| For every δ > 0 some vector satisfies the hypotheses of Theorem 1.1 | `exists_regular` | Remarks |
| Majority in the introduction, even n (value 0 on ties): the formula for W, and W < 2/π | `majority_even` | Examples |
| Majority in the introduction, odd n: 2/π + 1/(πn) < W < 2/π + 1/(π(n − 1/2)) | `majority_odd` | Examples |
| its proof: the coefficients p_j; W = n p_j²; the two monotone sequences and their limits | `coef_odd`, `coef_even`; `W_one`; `tie_upper`, `tie_lower` | Examples |

## The proof

| Statement | Lean | File |
|---|---|---|
| (2.1), W(a) ≥ (E\|a·x\|)²/\|a\|² | `bessel`, `W_ge`; `W_ge_mean` | Cube, Cube; Threshold |
| (2.2) | `abs_cos_le`, `cos_le_quartic'`, `cos_ge_quartic` | Fourier1d |
| (1.3), also with a shift; (2.3) | `moment_eq`; `k0_eq_int` | Moment; Fourier1d |
| Lemma 3.1 | `third_moment` | Szarek |
| Proposition 3.2: (3.1); m ≥ 1/√2; stability | `szarek_excess`; `szarek`; `szarek_stable` | Szarek |
| Lemma 3.3 (i), (ii) | `pair_lower`, `cond_lower` | Szarek |
| (4.1) and the properties of D | `abs_prod_cos_le`, `D_add_le`, `D_small`, `D_neg_eq`, `continuous_D` | Dist |
| Lemma 4.1 | `first_resonance` | CaseA |
| Lemma 4.2 | `int_D`, `tail_D` | Tail |
| Proposition 4.3 | `case_A` | CaseA |
| Definition 4.4; 1 ≤ θ ≤ B; the largest entry | `Lat`; `Lat.one_le_b4`, `Lat.b4_le`; `Lat.max_entry` | Defs; Lattice, Lattice; Moments |
| Proposition 4.5 | `dichotomy` | Resonance |
| its steps 1 and 2 | `Seq.exists_sep`; `exists_min`, `lattice_of_sep` | Resonance |
| Lemma 5.1 | `Lat.period_le`, `Lat.tail`, `Lat.far` | LatInt |
| Lemma 5.2 | `cos_prod` | CosProd |
| (5.1) | `Lat.conc` | Conc |
| Lemma 5.3 | `Lat.first_moment` | FirstMoment |
| Lemma 5.4 | `Lat.sign_lin` | SignLin |
| Lemma 5.5 | `Lat.slice_moment`; `Lat.sum_moment` | SliceMoment; TieTools |
| Lemma 5.6: for F = 1 and for F the indicator of given signs on A; for finite sums over j of functions of the signs on A | `Lat.slice`, `Lat.slice_on`; `slice_dep` | Slices, Slices; TieTools |
| (5.3): for F = 1 and for F the indicator of given signs on A | `Lat.cos_slice`; `Lat.cos_slice_on` | SliceCos; Slices |
| (6.1), (6.2): Lean defines H by (6.2) and shows that H is at most the sum (6.1) cut off at l, plus y² for \|y\| > l | `H_trunc`; `sd_sq_H` | Majorant; Excess |
| \|y\| ≤ H(y) ≤ \|y\| + y² in the even case | `H_ge_abs`, `H_le` | Majorant |
| Proposition 6.1 (i), (ii), (iii) | `Lat.excess_a`, `Lat.excess_b`, `Lat.excess` | Excess |
| Proposition 7.1 (i): the equality Δ(w) = (E H(V))²/\|w\|² − 1/2; the lower bound (E\|V\|)²/\|w\|² − 1/2 | `Delta_small`; `even_small` | Rounding |
| Proposition 7.1 (ii); c₁ ≥ 0 | `odd_all`; `c1_nonneg` | Rounding |
| Proposition 7.1 (iii) | `even_all`, `even_large` | Rounding |
| (7.1) | `majorant` | Majorant |
| Example 7.2, for all vectors t(± e_i ± e_j) with i ≠ j: E s(V)²; E H(V); Δ = 0 | `pair_sd`; `pair_H`; `pair_Delta` | Examples |
| Corollary 7.3 | `trichotomy` | Rounding |
| (8.1), (8.2) | `tie_ineq`, `flip_ineq` | Cube |
| Proposition 8.1, and its third direction | `case_one`, `one_third` | CaseI |
| Proposition 8.2, and its second direction | `case_two`, `two_third` | CaseII |
| (8.4) | `sign_sum` | TieTools |
| Section 9: (9.2) | `resonant` | Main |
| w ≠ 0 in the even case | `ne_zero_of_no_ties` | Main |
| Case (I); case (II) with \|A\| ≥ 4; with \|A\| = 2 | `finish_one`, `finish_two`, `finish_odd` | Finish |
| The decompositions of k + w in these cases | `decomp_one`, `decomp_two` | Normal |
| k' is resonant, \|k'\|²/N → 1 | `Lat.modify` | Lattice |
| Lemma 9.1, where Q is defined by its integral | `mean_shift` | Threshold |
| Lemma 9.2 | `Q_gt` | QFun |
| W^{≤1}(f) = W(a*) | `W_cons` | Threshold |

## Not formal

- The sum (6.1) without cut-off.
- Lemma 5.6 and (5.3) for a general function F and a moving j at once. This follows from the listed forms, because F is a combination of boundedly many indicators.
- The formula (1.4) and the text of "The idea" describe the proof. The proved statements are those of Sections 6 to 8.
- All statements about the results of others, among them the consequences for W^{≤1} that we draw from them, and the formula (1.2).
- The numerical remark in Section 11 (`check.py`).
