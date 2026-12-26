# State of the Lean proof

Both theorems are proved: `regular_halfspaces` and `regular_halfspaces_threshold`; so are the remarks on majority and Example 7.2 (`Half/Examples.lean`). All with the axioms `propext`, `Classical.choice` and `Quot.sound` only (December 25, 2026). There is no `sorry`.

In a fresh copy `check.sh` passes from nothing (36 files, 70 s). `second-kernel.sh` passes (about a minute, up to 6.5 GB): con-leche accepts 58,585 declarations and finds the statements of `Challenge.lean`, nanoda accepts, and the control with 3/π in place of 2/π is refused.

Before the proof the finite statements were tested on 30,000 random vectors with up to 8 coordinates.

To build one file and what it imports while working: `DRAFT=1 LEAN_PACKAGE_DIR=... python3 build.py Half/Main` (`DRAFT` lets `sorry` pass).

Open: a reading of the definitions and final statements by a person.

## Notes on the statements

- `Lat n` takes the lengths `n : ℕ → ℕ` as a parameter: a subsequence is `L.comp φ hφ : Lat (fun m => n (φ m))`, no casts. `four` holds for large `m` only.
- `IsPair u`: `u = ± e_i ± e_j`; `case_one` and `pair_lower` speak of `u`, so `t > 0` is no restriction. `pair_lower` uses the event `lin u x = 0`.
- `slice_moment`, `case_one`, `case_two`: the constant depends only on the bound `B` of `L.B` (and `M`), **not on L**. This is needed: η is chosen from the constant before passing to a subsequence. `case_two` has `C * η`.
- `Lat.slice` and `Lat.slice_on` treat `|y|`, `1` and `y` in one statement (`g`), with the shift `c`. For `g = id` the right side is `k0 * Ex(...)`, that is `k0 * c`, not 0.
- `W_ge` takes orthogonal vectors, not normalized; the terms are divided by `dot e e`.
- `Lat.Orth L w`: `|w.k| ≤ ε √N |w|` for large `m`. It includes `w = 0`.
- `Lat.modify`: at most `M` places change, new entries at most `M` larger; the new `L'.B` is `16 * L.B + 1`, and `N'/N → 1`.
- `dichotomy`: no sign condition on `a`; the first alternative holds for the whole sequence; `(∑ a^4) * N ≤ C`.
- `trichotomy` needs no bound on `|w|`.
- `case_one` has the constant 1/10: with `t ≤ 3/5` the first two terms lose `(√2 t - 1/√2)^2 ≤ 1/50`, and 1/8 - 1/50 = 0.105.
- `cos_prod_bound` has explicit errors; `holder_period` uses Jensen's inequality for exp; `slice_on` shifts the form by π/2 on subsets of `A`, so `Lat.modify` is not needed there; `slice_dep` (TieTools) is the version for functions of the signs on `A`.
- `even_small` is stated with `Delta`: for `σ² ≤ 1/2` it is exactly `(E H)² / σ² - 1/2`.
- Case A (`tail_far`): split at `t = β^(-1/2)`; the integral of `exp (-c D²) / t²` comes from the linear bound for the integral of `exp (-c D²)` by one integration by parts (`int_div_sq_le`).
- The proof of the majorant: increasing up to the sign change of the second derivative, concave after it.
- `QFun`: `Q^2 / (1 + s^2)` is shown to increase through `Q = s Q' + k0 e^{-s^2/2}`; no closed form of `Q` is used. `Threshold`: ties are removed by a small shift of `s`, and `s` becomes the coefficient of one more coordinate (`W_cons`).
