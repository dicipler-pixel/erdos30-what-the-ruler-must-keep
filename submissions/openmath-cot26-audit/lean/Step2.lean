import Mathlib

/-!
# Step 2 of the WT repair: monotonicity of the autocorrelation pairing

We use `A₀`, `A` for the two autocorrelations and `K` for the expected
reflected-convolution kernel. The analytic identities identifying squared
`L²` norms with pairings are hypotheses of the main theorem; they are not
proved here.
-/

namespace WTRepair

open MeasureTheory
open scoped Convolution

/-- Reflection of a function on `ℝ`, denoted by a tilde in the review. -/
def reflect (f : ℝ → ℝ) : ℝ → ℝ := fun x ↦ f (-x)

variable {X Ω H : Type*}
variable [MeasurableSpace X] [MeasurableSpace Ω]

/-- If `K` is nonnegative, the pairing `A ↦ ∫ A * K` is monotone.
Integrability of both products is necessary for the Bochner-integral
monotonicity theorem and is therefore an explicit hypothesis. -/
theorem integral_pairing_mono
    {μ : Measure X} {A₀ A K : X → ℝ}
    (hint₀ : Integrable (fun x ↦ A₀ x * K x) μ)
    (hint : Integrable (fun x ↦ A x * K x) μ)
    (hA : ∀ x, A₀ x ≤ A x)
    (hK : ∀ x, 0 ≤ K x) :
    (∫ x, A₀ x * K x ∂μ) ≤ (∫ x, A x * K x ∂μ) := by
  exact integral_mono hint₀ hint fun x ↦
    mul_le_mul_of_nonneg_right (hA x) (hK x)

/-- **Conditional Step 2.** Think of `g₀ ω = f₀ * (w ω)~` and
`g ω = f * (w ω)~`, while `P` is the ensemble measure. The hypotheses
`hpair₀` and `hpair` are the two norm/autocorrelation identities, and
`hfw` is hypothesis (ii) combined with `E‖w‖² ≤ β`. -/
theorem step2_expected_sqnorm_le
    [NormedAddCommGroup H]
    {P : Measure Ω} {μ : Measure X}
    {g₀ g : Ω → H} {A₀ A K : X → ℝ} {ν β : ℝ}
    (hint₀ : Integrable (fun x ↦ A₀ x * K x) μ)
    (hint : Integrable (fun x ↦ A x * K x) μ)
    (hA : ∀ x, A₀ x ≤ A x)
    (hK : ∀ x, 0 ≤ K x)
    (hpair₀ : (∫ ω, ‖g₀ ω‖ ^ 2 ∂P) = (∫ x, A₀ x * K x ∂μ))
    (hpair : (∫ ω, ‖g ω‖ ^ 2 ∂P) = (∫ x, A x * K x ∂μ))
    (hfw : (∫ ω, ‖g ω‖ ^ 2 ∂P) ≤ ν + β) :
    (∫ ω, ‖g₀ ω‖ ^ 2 ∂P) ≤ ν + β := by
  calc
    (∫ ω, ‖g₀ ω‖ ^ 2 ∂P) = (∫ x, A₀ x * K x ∂μ) := hpair₀
    _ ≤ (∫ x, A x * K x ∂μ) := integral_pairing_mono hint₀ hint hA hK
    _ = (∫ ω, ‖g ω‖ ^ 2 ∂P) := hpair.symm
    _ ≤ ν + β := hfw

/-- **Conditional Step 2 in the paper's real-convolution notation.**
Here `f₀` is the truncated function and `K = E[w * w~]`; the kernel `K` is
kept as a function because its defining expectation formula is not needed for
this inequality.  The two `hpair` hypotheses are precisely the identities
between expected squared `L²` norms and autocorrelation pairings. -/
theorem step2_real_convolution
    {P : Measure Ω} {f₀ f : ℝ → ℝ} {w : Ω → ℝ → ℝ}
    {K : ℝ → ℝ} {ν β : ℝ}
    (hint₀ : Integrable (fun x ↦ (f₀ ⋆ reflect f₀) x * K x))
    (hint : Integrable (fun x ↦ (f ⋆ reflect f) x * K x))
    (hA : ∀ x, (f₀ ⋆ reflect f₀) x ≤ (f ⋆ reflect f) x)
    (hK : ∀ x, 0 ≤ K x)
    (hpair₀ : (∫ ω, (∫ x, ((f₀ ⋆ reflect (w ω)) x) ^ 2) ∂P) =
      (∫ x, (f₀ ⋆ reflect f₀) x * K x))
    (hpair : (∫ ω, (∫ x, ((f ⋆ reflect (w ω)) x) ^ 2) ∂P) =
      (∫ x, (f ⋆ reflect f) x * K x))
    (hfw : (∫ ω, (∫ x, ((f ⋆ reflect (w ω)) x) ^ 2) ∂P) ≤ ν + β) :
    (∫ ω, (∫ x, ((f₀ ⋆ reflect (w ω)) x) ^ 2) ∂P) ≤ ν + β := by
  calc
    (∫ ω, (∫ x, ((f₀ ⋆ reflect (w ω)) x) ^ 2) ∂P) =
        (∫ x, (f₀ ⋆ reflect f₀) x * K x) := hpair₀
    _ ≤ (∫ x, (f ⋆ reflect f) x * K x) :=
      integral_pairing_mono hint₀ hint hA hK
    _ = (∫ ω, (∫ x, ((f ⋆ reflect (w ω)) x) ^ 2) ∂P) := hpair.symm
    _ ≤ ν + β := hfw

#print axioms WTRepair.integral_pairing_mono
#print axioms WTRepair.step2_expected_sqnorm_le
#print axioms WTRepair.step2_real_convolution

end WTRepair
