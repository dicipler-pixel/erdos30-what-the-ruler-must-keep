import Mathlib

/-- The arithmetic step: a Cauchy--Schwarz upper bound on `m^2` yields
`2*m ≤ x + y`. -/
theorem repair_two_mul_le_add_of_sq_le_mul {x y m : ℝ}
    (hx : 0 < x) (hy : 0 < y) (hm : 0 ≤ m) (h : m ^ 2 ≤ x * y) :
    2 * m ≤ x + y := by
  have hxy : 0 ≤ x + y := by positivity
  have hsq : (2 * m) ^ 2 ≤ (x + y) ^ 2 := by
    nlinarith [sq_nonneg (x - y)]
  exact (sq_le_sq₀ (by positivity) hxy).mp hsq

/-- The endpoint with `x = ν + β` and `y = σ + α`. -/
theorem repair_alpha_add_beta_ge {α β ν σ μ : ℝ}
    (hνβ : 0 < ν + β) (hσα : 0 < σ + α) (hμ : 0 ≤ μ)
    (h : μ ^ 2 ≤ (ν + β) * (σ + α)) :
    2 * μ - ν - σ ≤ α + β := by
  have h' := repair_two_mul_le_add_of_sq_le_mul hνβ hσα hμ h
  linarith

/-- Final assembly of steps 2--4.  `A` is the averaged inner product from
step 3, `E` is the truncated energy from step 2, and `ET` is the `L²` energy of
`t`.  Cauchy--Schwarz is the explicitly named hypothesis `hCS`. -/
theorem repair_final_of_cauchy_schwarz {A E ET α β ν σ μ : ℝ}
    (hμ : 0 ≤ μ) (hA : μ ≤ A) (hCS : A ^ 2 ≤ E * ET)
    (hET : 0 ≤ ET)
    (hνβ : 0 < ν + β) (hσα : 0 < σ + α)
    (hEbound : E ≤ ν + β) (hETbound : ET ≤ σ + α) :
    2 * μ - ν - σ ≤ α + β := by
  apply repair_alpha_add_beta_ge hνβ hσα hμ
  have hA0 : 0 ≤ A := hμ.trans hA
  have hμA : μ ^ 2 ≤ A ^ 2 := (sq_le_sq₀ hμ hA0).2 hA
  exact hμA.trans (hCS.trans (mul_le_mul hEbound hETbound hET hνβ.le))

#print axioms repair_two_mul_le_add_of_sq_le_mul
#print axioms repair_alpha_add_beta_ge
#print axioms repair_final_of_cauchy_schwarz
