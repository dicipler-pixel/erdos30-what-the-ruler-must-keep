-- SCRIPT: Constants.lean
/-
  m7 (lane d7, the constant bookkeeping): the two exact numeric certificates that the
  archive's constant statements rest on, checked in Lean 4 / Mathlib.

  `b` is the boundary cost of the 512-kernel certificate, recomputed in this session
  from `data/varlamov_certificate.json` (exact rational; see scripts/independent_certificate_check.py):

      b = 1172814639933515173834491879581015223161385476153 /
          1759218604441600000000000000000000000000000000000 = 0.666667938238285407…

  What is proved here:
    (1) a*b <= (0.9428094912)^2 with a = 349525/262144  (so sqrt(ab) <= 0.9428094912),
    (2) 8/9 < a*b                                        (so sqrt(ab) > 2 sqrt2/3),
    (3) sqrt(8/9) = 2*sqrt(2)/3                          (the barrier identity),
  which together give  2 sqrt2 / 3 < sqrt(ab) <= 0.9428094912 .
-/
import Mathlib

namespace Erdos30Constants

/-- the kernel energy `a` of the 512-kernel certificate -/
def aQ : ℚ := 349525 / 262144

/-- the boundary cost `b` of the 512-kernel certificate (exact) -/
def bQ : ℚ :=
  1172814639933515173834491879581015223161385476153 /
    1759218604441600000000000000000000000000000000000

/-- the printed ceiling -/
def cQ : ℚ := 9428094912 / 10 ^ 10

theorem ab_le_ceiling_sq : aQ * bQ ≤ cQ ^ 2 := by
  unfold aQ bQ cQ
  norm_num

theorem eight_ninths_lt_ab : (8 : ℚ) / 9 < aQ * bQ := by
  unfold aQ bQ
  norm_num

theorem ab_pos : (0 : ℚ) < aQ * bQ := by
  unfold aQ bQ
  norm_num

/-- **The ceiling, in ℝ**: `sqrt(ab) <= 0.9428094912`. -/
theorem sqrt_ab_le : Real.sqrt ((aQ : ℝ) * bQ) ≤ (cQ : ℝ) := by
  have h : (aQ : ℝ) * bQ ≤ (cQ : ℝ) ^ 2 := by
    exact_mod_cast ab_le_ceiling_sq
  calc Real.sqrt ((aQ : ℝ) * bQ) ≤ Real.sqrt ((cQ : ℝ) ^ 2) := Real.sqrt_le_sqrt h
    _ = (cQ : ℝ) := Real.sqrt_sq (by unfold cQ; norm_num)

/-- **The barrier, in ℝ**: `2 sqrt2 / 3 < sqrt(ab)`. -/
theorem two_sqrt_two_thirds_lt : 2 * Real.sqrt 2 / 3 < Real.sqrt ((aQ : ℝ) * bQ) := by
  have h89 : (8 : ℝ) / 9 < (aQ : ℝ) * bQ := by
    have hq : ((8 : ℚ) / 9 : ℝ) < ((aQ * bQ : ℚ) : ℝ) := by
      exact_mod_cast eight_ninths_lt_ab
    simpa using hq
  have hpos : (0 : ℝ) ≤ (8 : ℝ) / 9 := by norm_num
  have h8 : (2 * Real.sqrt 2 / 3) ^ 2 = 8 / 9 := by
    rw [div_pow, mul_pow, Real.sq_sqrt (by norm_num : (0 : ℝ) ≤ 2)]
    norm_num
  calc 2 * Real.sqrt 2 / 3 = Real.sqrt ((2 * Real.sqrt 2 / 3) ^ 2) := by
        rw [Real.sqrt_sq (by positivity)]
    _ = Real.sqrt ((8 : ℝ) / 9) := by rw [h8]
    _ < Real.sqrt ((aQ : ℝ) * bQ) := Real.sqrt_lt_sqrt hpos h89

/-- The one-line statement the report quotes. -/
theorem barrier_lt_gamma_le_ceiling :
    2 * Real.sqrt 2 / 3 < Real.sqrt ((aQ : ℝ) * bQ) ∧
      Real.sqrt ((aQ : ℝ) * bQ) ≤ (cQ : ℝ) :=
  ⟨two_sqrt_two_thirds_lt, sqrt_ab_le⟩

#print axioms ab_le_ceiling_sq
#print axioms eight_ninths_lt_ab
#print axioms ab_pos
#print axioms sqrt_ab_le
#print axioms two_sqrt_two_thirds_lt
#print axioms barrier_lt_gamma_le_ceiling

end Erdos30Constants
