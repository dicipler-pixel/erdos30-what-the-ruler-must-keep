import Mathlib

/-!
# The slack in Carter–O'Bryant–Tao, Corollary 1.1

The paper states, for a Sidon set with `k ≥ 2` elements,

  diam ≥ k^2 (1/(1 + 0.945/√k) - 0.945/√k) - 1 ≥ k^2 - 1.89 k^{3/2}.

The second inequality is asserted without a line of algebra. It is equivalent to

  0.945^2 k / (1 + 0.945/√k) ≥ 1,

which with `s = √k` is `0.893025 s^3 ≥ s + 0.945`. Since `k ≥ 2` gives `s ≥ 3/2`,
it suffices to prove the cubic inequality for `s ≥ 3/2`, which is what this file does.
-/

namespace COT26

/-- The cubic inequality behind Corollary 1.1: for `s ≥ 3/2`, `0.945^2 · s^3 ≥ s + 0.945`. -/
theorem cubic_slack (s : ℝ) (hs : (3 : ℝ)/2 ≤ s) :
    (893025 : ℝ)/1000000 * s^3 ≥ s + 945/1000 := by
  nlinarith [sq_nonneg (s - 3/2), mul_nonneg (sq_nonneg (s - 3/2)) (le_of_lt (by linarith : (0:ℝ) < s))]

/-- The identity behind the second inequality, at `k = s^2` and `c = 0.945`:
the difference between the paper's two lower bounds is `c^2 k/(1 + c/√k) - 1`. -/
theorem slack_identity (s : ℝ) (hs : 0 < s) :
    (s^2)^2 * (1/(1 + (945:ℝ)/1000/s) - (945:ℝ)/1000/s) - 1
      - ((s^2)^2 - (189:ℝ)/100 * (s^2) * s)
    = (945:ℝ)^2/1000000 * (s^2) / (1 + (945:ℝ)/1000/s) - 1 := by
  field_simp
  ring

end COT26
