import Mathlib

/-!
The definitions and the theorems, written with mathlib alone; nothing of `Half/` is imported. For an independent kernel (`con-leche --compare`, see
`second-kernel.sh`): it accepts the proof only if it proves exactly these statements about exactly these definitions. This file is not part of the proof.
-/

namespace Halfspace

open Real

abbrev Cube (n : ℕ) := Fin n → Bool

def sg (b : Bool) : ℝ := if b then 1 else -1

def lin {n : ℕ} (a : Fin n → ℝ) (x : Cube n) : ℝ := ∑ i, a i * sg (x i)

noncomputable def Ex {n : ℕ} (F : Cube n → ℝ) : ℝ := (∑ x, F x) / 2 ^ n

noncomputable def W {n : ℕ} (a : Fin n → ℝ) : ℝ := ∑ i, (Ex fun x => Real.sign (lin a x) * sg (x i)) ^ 2

theorem regular_halfspaces : ∃ δ > 0, ∃ c > 0, ∀ (n : ℕ) (a : Fin n → ℝ), ∑ i, a i ^ 2 = 1 →
    (∀ i, |a i| ≤ δ) → (∀ x, lin a x ≠ 0) → 2 / π + c * ∑ i, a i ^ 4 ≤ W a := sorry

theorem regular_halfspaces_threshold : ∃ δ > 0, ∀ (n : ℕ) (a : Fin n → ℝ) (s b : ℝ), b = 1 ∨ b = -1 →
    ∑ i, a i ^ 2 = 1 → (∀ i, |a i| ≤ δ) →
    let f : Cube n → ℝ := fun x => if lin a x = s then b else Real.sign (lin a x - s)
    2 / π ≤ (Ex f) ^ 2 + ∑ i, (Ex fun x => f x * sg (x i)) ^ 2 := sorry

theorem exists_regular {δ : ℝ} (hδ : 0 < δ) : ∃ (n : ℕ) (a : Fin n → ℝ), ∑ i, a i ^ 2 = 1 ∧ (∀ i, |a i| ≤ δ) ∧ ∀ x, lin a x ≠ 0 := sorry

end Halfspace
