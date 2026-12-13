import Mathlib

open scoped MeasureTheory Convolution
open MeasureTheory

namespace WTRepair

/-- Squared Cauchy--Schwarz for real Bochner integrals, with no probability or
finiteness assumption on the measure. -/
theorem integral_mul_sq_le
    {Ω : Type*} [MeasurableSpace Ω] {P : Measure Ω} (F G : Ω → ℝ)
    (hF : MemLp F 2 P) (hG : MemLp G 2 P) :
    (∫ ω, F ω * G ω ∂P) ^ 2 ≤
      (∫ ω, F ω ^ 2 ∂P) * (∫ ω, G ω ^ 2 ∂P) := by
  have hholder := integral_mul_norm_le_Lp_mul_Lq (μ := P) (f := F) (g := G)
    Real.HolderConjugate.two_two (by simpa using hF) (by simpa using hG)
  have hholder' : ∫ ω, |F ω| * |G ω| ∂P ≤
      (∫ ω, |F ω| ^ 2 ∂P) ^ (1 / (2 : ℝ)) *
        (∫ ω, |G ω| ^ 2 ∂P) ^ (1 / (2 : ℝ)) := by
    simpa only [Real.norm_eq_abs, Real.rpow_two] using hholder
  rw [← Real.sqrt_eq_rpow, ← Real.sqrt_eq_rpow] at hholder'
  have habs : |∫ ω, F ω * G ω ∂P| ≤
      (∫ ω, F ω ^ 2 ∂P).sqrt * (∫ ω, G ω ^ 2 ∂P).sqrt := by
    calc
      |∫ ω, F ω * G ω ∂P| ≤ ∫ ω, |F ω * G ω| ∂P :=
        abs_integral_le_integral_abs
      _ = ∫ ω, |F ω| * |G ω| ∂P := by
        apply integral_congr_ae
        filter_upwards with ω
        exact abs_mul _ _
      _ ≤ (∫ ω, F ω ^ 2 ∂P).sqrt * (∫ ω, G ω ^ 2 ∂P).sqrt := by
        simpa only [sq_abs] using hholder'
  have hA : 0 ≤ ∫ ω, F ω ^ 2 ∂P :=
    integral_nonneg_of_ae (ae_of_all _ fun ω ↦ sq_nonneg (F ω))
  have hB : 0 ≤ ∫ ω, G ω ^ 2 ∂P :=
    integral_nonneg_of_ae (ae_of_all _ fun ω ↦ sq_nonneg (G ω))
  rw [← sq_abs]
  calc
    |∫ ω, F ω * G ω ∂P| ^ 2 ≤
        ((∫ ω, F ω ^ 2 ∂P).sqrt * (∫ ω, G ω ^ 2 ∂P).sqrt) ^ 2 :=
      (sq_le_sq₀ (abs_nonneg _)
        (mul_nonneg (Real.sqrt_nonneg _) (Real.sqrt_nonneg _))).mpr habs
    _ = (∫ ω, F ω ^ 2 ∂P) * (∫ ω, G ω ^ 2 ∂P) := by
      rw [mul_pow, Real.sq_sqrt hA, Real.sq_sqrt hB]



/-- Squaring an upper bound obtained by sample-wise Cauchy--Schwarz and then
applying Cauchy--Schwarz on the ensemble. -/
theorem integral_sq_le_energy_of_pointwise
    {Ω : Type*} [MeasurableSpace Ω] {P : Measure Ω}
    (q A B : Ω → ℝ)
    (hq : Integrable q P) (hq0 : 0 ≤ ∫ ω, q ω ∂P)
    (hA : MemLp A 2 P) (hB : MemLp B 2 P)
    (hpoint : ∀ ω, q ω ≤ A ω * B ω) :
    (∫ ω, q ω ∂P) ^ 2 ≤
      (∫ ω, A ω ^ 2 ∂P) * (∫ ω, B ω ^ 2 ∂P) := by
  have hAB : Integrable (A * B) P := hA.integrable_mul hB
  have hupper : (∫ ω, q ω ∂P) ≤ ∫ ω, A ω * B ω ∂P :=
    integral_mono hq hAB hpoint
  have hsquare : (∫ ω, q ω ∂P) ^ 2 ≤ (∫ ω, A ω * B ω ∂P) ^ 2 :=
    (sq_le_sq₀ hq0 (hq0.trans hupper)).mpr hupper
  exact hsquare.trans (integral_mul_sq_le A B hA hB)

/-- The sharp arithmetic endpoint, with no measure-theoretic hypotheses. -/
theorem two_mul_le_add_of_sq_le_mul {x y m : ℝ}
    (hx : 0 < x) (hy : 0 < y) (hm : 0 ≤ m) (hsq : m ^ 2 ≤ x * y) :
    2 * m ≤ x + y := by
  have hsquares : (2 * m) ^ 2 ≤ (x + y) ^ 2 := by
    nlinarith [sq_nonneg (x - y)]
  exact (sq_le_sq₀ (by positivity) (by positivity)).mp hsquares

/-- The printed arithmetic consequence `α + β ≥ 2 * μ - ν - σ`. -/
theorem repair_arithmetic {α β ν σ μ : ℝ}
    (hνβ : 0 < ν + β) (hσα : 0 < σ + α) (hμ : 0 ≤ μ)
    (hsq : μ ^ 2 ≤ (ν + β) * (σ + α)) :
    2 * μ - ν - σ ≤ α + β := by
  have h := two_mul_le_add_of_sq_le_mul hνβ hσα hμ hsq
  linarith

/-- Lower bound for an expected pairing.

Here `P` is the ensemble measure, `ρ` is the spatial measure, and `a ω` is the
function paired with `f₀` in sample `ω`.  Joint integrability `hprod` gives both
Fubini and the integrability needed in the monotonicity step. -/
theorem mass_le_expectedPairing
    {Ω X : Type*} [MeasurableSpace Ω] [MeasurableSpace X]
    {P : Measure Ω} {ρ : Measure X} [SFinite P] [SFinite ρ]
    (f₀ : X → ℝ) (a : Ω → X → ℝ) (μ : ℝ)
    (hf₀ : Integrable f₀ ρ)
    (hf₀_nonneg : ∀ x, 0 ≤ f₀ x)
    (hprod : Integrable (fun p : Ω × X ↦ f₀ p.2 * a p.1 p.2) (P.prod ρ))
    (havg : ∀ x, f₀ x ≠ 0 → 1 ≤ ∫ ω, a ω x ∂P)
    (hmass : μ ≤ ∫ x, f₀ x ∂ρ) :
    μ ≤ ∫ ω, ∫ x, f₀ x * a ω x ∂ρ ∂P := by
  have hweighted : Integrable (fun x ↦ f₀ x * ∫ ω, a ω x ∂P) ρ := by
    simpa only [integral_const_mul] using hprod.integral_prod_right
  have hpoint : ∀ x, f₀ x ≤ f₀ x * ∫ ω, a ω x ∂P := by
    intro x
    by_cases hx : f₀ x = 0
    · simp [hx]
    · calc
        f₀ x = f₀ x * 1 := (mul_one _).symm
        _ ≤ f₀ x * ∫ ω, a ω x ∂P :=
          mul_le_mul_of_nonneg_left (havg x hx) (hf₀_nonneg x)
  calc
    μ ≤ ∫ x, f₀ x ∂ρ := hmass
    _ ≤ ∫ x, f₀ x * ∫ ω, a ω x ∂P ∂ρ :=
      integral_mono hf₀ hweighted hpoint
    _ = ∫ x, ∫ ω, f₀ x * a ω x ∂P ∂ρ := by
      apply integral_congr_ae
      filter_upwards with x
      rw [integral_const_mul]
    _ = ∫ ω, ∫ x, f₀ x * a ω x ∂ρ ∂P :=
      (integral_integral_swap hprod).symm

/-- Step 3 for the truncation `f₀ = s.indicator f`. -/
theorem mass_le_expectedPairing_truncated
    {Ω X : Type*} [MeasurableSpace Ω] [MeasurableSpace X]
    {P : Measure Ω} {ρ : Measure X} [SFinite P] [SFinite ρ]
    (s : Set X) (f : X → ℝ) (a : Ω → X → ℝ) (μ : ℝ)
    (hs : MeasurableSet s)
    (hf : IntegrableOn f s ρ)
    (hf_nonneg : ∀ x, 0 ≤ f x)
    (hprod : Integrable
      (fun p : Ω × X ↦ s.indicator f p.2 * a p.1 p.2) (P.prod ρ))
    (havg : ∀ x ∈ s, 1 ≤ ∫ ω, a ω x ∂P)
    (hmass : μ ≤ ∫ x in s, f x ∂ρ) :
    μ ≤ ∫ ω, ∫ x, s.indicator f x * a ω x ∂ρ ∂P := by
  apply mass_le_expectedPairing (s.indicator f) a μ
      (hf.integrable_indicator hs)
      (fun x ↦ Set.indicator_nonneg (fun y _ ↦ hf_nonneg y) x) hprod _ _
  · intro x hx
    have hxs : x ∈ s := by
      by_contra hxs
      exact hx (Set.indicator_of_notMem hxs f)
    exact havg x hxs
  · simpa only [integral_indicator hs] using hmass

/-- Step 3 with `a` instantiated to the actual real convolution `w ω ⋆ t`.
The ensemble is a probability space and the spatial measure is Lebesgue measure.
The binder `hvi` is exactly WT condition (vi): the expected convolution is at
least one on `Ioo 0 σ`. -/
theorem mass_le_expectedPairing_convolution
    {Ω : Type*} [MeasurableSpace Ω] {P : Measure Ω} [IsProbabilityMeasure P]
    (w : Ω → ℝ → ℝ) (t f : ℝ → ℝ) (σ μ : ℝ)
    (hf : IntegrableOn f (Set.Ioo 0 σ))
    (hf_nonneg : ∀ x, 0 ≤ f x)
    (hprod : Integrable
      (fun p : Ω × ℝ ↦ (Set.Ioo 0 σ).indicator f p.2 * (w p.1 ⋆ t) p.2)
      (P.prod MeasureSpace.volume))
    (hvi : ∀ x ∈ Set.Ioo 0 σ, 1 ≤ ∫ ω, (w ω ⋆ t) x ∂P)
    (hmass : μ ≤ ∫ x in Set.Ioo 0 σ, f x) :
    μ ≤ ∫ ω, ∫ x, (Set.Ioo 0 σ).indicator f x * (w ω ⋆ t) x ∂MeasureSpace.volume ∂P := by
  exact mass_le_expectedPairing_truncated (Set.Ioo 0 σ) f
    (fun ω ↦ w ω ⋆ t) μ measurableSet_Ioo hf hf_nonneg hprod hvi hmass

/-- Conditional final assembly.  The single named analytic input still needed after
Step 3 is the squared Cauchy--Schwarz bound `hcs`. -/
theorem repaired_bound_of_step3_and_cauchySchwarz
    {Ω : Type*} [MeasurableSpace Ω] {P : Measure Ω} [IsProbabilityMeasure P]
    (w : Ω → ℝ → ℝ) (t f : ℝ → ℝ) (α β ν σ μ : ℝ)
    (hf : IntegrableOn f (Set.Ioo 0 σ))
    (hf_nonneg : ∀ x, 0 ≤ f x)
    (hprod : Integrable
      (fun p : Ω × ℝ ↦ (Set.Ioo 0 σ).indicator f p.2 * (w p.1 ⋆ t) p.2)
      (P.prod MeasureSpace.volume))
    (hvi : ∀ x ∈ Set.Ioo 0 σ, 1 ≤ ∫ ω, (w ω ⋆ t) x ∂P)
    (hmass : μ ≤ ∫ x in Set.Ioo 0 σ, f x)
    (hνβ : 0 < ν + β) (hσα : 0 < σ + α) (hμ : 0 ≤ μ)
    (hcs : (∫ ω, ∫ x, (Set.Ioo 0 σ).indicator f x * (w ω ⋆ t) x ∂MeasureSpace.volume ∂P) ^ 2 ≤
      (ν + β) * (σ + α)) :
    2 * μ - ν - σ ≤ α + β := by
  have hlower := mass_le_expectedPairing_convolution w t f σ μ
    hf hf_nonneg hprod hvi hmass
  have hμsq : μ ^ 2 ≤
      (∫ ω, ∫ x, (Set.Ioo 0 σ).indicator f x * (w ω ⋆ t) x ∂MeasureSpace.volume ∂P) ^ 2 :=
    (sq_le_sq₀ hμ (hμ.trans hlower)).mpr hlower
  exact repair_arithmetic hνβ hσα hμ (hμsq.trans hcs)

/-- Full assembly from Step 3, a named sample-wise spatial pairing bound, and
energy bounds.  The ensemble Cauchy--Schwarz step is proved, not assumed. -/
theorem repaired_bound_of_sample_pairing_bound
    {Ω : Type*} [MeasurableSpace Ω] {P : Measure Ω} [IsProbabilityMeasure P]
    (w : Ω → ℝ → ℝ) (t f : ℝ → ℝ) (A B : Ω → ℝ) (α β ν σ μ : ℝ)
    (hf : IntegrableOn f (Set.Ioo 0 σ))
    (hf_nonneg : ∀ x, 0 ≤ f x)
    (hprod : Integrable
      (fun p : Ω × ℝ ↦ (Set.Ioo 0 σ).indicator f p.2 * (w p.1 ⋆ t) p.2)
      (P.prod MeasureSpace.volume))
    (hvi : ∀ x ∈ Set.Ioo 0 σ, 1 ≤ ∫ ω, (w ω ⋆ t) x ∂P)
    (hmass : μ ≤ ∫ x in Set.Ioo 0 σ, f x)
    (hA : MemLp A 2 P) (hB : MemLp B 2 P)
    (hpoint : ∀ ω, (∫ x, (Set.Ioo 0 σ).indicator f x * (w ω ⋆ t) x) ≤ A ω * B ω)
    (hAenergy : (∫ ω, A ω ^ 2 ∂P) ≤ ν + β)
    (hBenergy : (∫ ω, B ω ^ 2 ∂P) ≤ σ + α)
    (hνβ : 0 < ν + β) (hσα : 0 < σ + α) (hμ : 0 ≤ μ) :
    2 * μ - ν - σ ≤ α + β := by
  let q : Ω → ℝ := fun ω ↦ ∫ x, (Set.Ioo 0 σ).indicator f x * (w ω ⋆ t) x
  have hlower : μ ≤ ∫ ω, q ω ∂P := by
    exact mass_le_expectedPairing_convolution w t f σ μ
      hf hf_nonneg hprod hvi hmass
  have hq : Integrable q P := by
    simpa only [q] using hprod.integral_prod_left
  have hq0 : 0 ≤ ∫ ω, q ω ∂P := hμ.trans hlower
  have hpoint' : ∀ ω, q ω ≤ A ω * B ω := by
    simpa only [q] using hpoint
  have hsqEnergy := integral_sq_le_energy_of_pointwise q A B hq hq0 hA hB hpoint'
  have hA0 : 0 ≤ ∫ ω, A ω ^ 2 ∂P :=
    integral_nonneg_of_ae (ae_of_all _ fun ω ↦ sq_nonneg (A ω))
  have hB0 : 0 ≤ ∫ ω, B ω ^ 2 ∂P :=
    integral_nonneg_of_ae (ae_of_all _ fun ω ↦ sq_nonneg (B ω))
  have hmul : (∫ ω, A ω ^ 2 ∂P) * (∫ ω, B ω ^ 2 ∂P) ≤
      (ν + β) * (σ + α) :=
    mul_le_mul hAenergy hBenergy hB0 hνβ.le
  have hsq : μ ^ 2 ≤ (ν + β) * (σ + α) := by
    have hμsq : μ ^ 2 ≤ (∫ ω, q ω ∂P) ^ 2 :=
      (sq_le_sq₀ hμ hq0).mpr hlower
    exact hμsq.trans (hsqEnergy.trans hmul)
  exact repair_arithmetic hνβ hσα hμ hsq

end WTRepair

#print axioms WTRepair.integral_mul_sq_le
#print axioms WTRepair.integral_sq_le_energy_of_pointwise
#print axioms WTRepair.two_mul_le_add_of_sq_le_mul
#print axioms WTRepair.repair_arithmetic
#print axioms WTRepair.mass_le_expectedPairing
#print axioms WTRepair.mass_le_expectedPairing_truncated
#print axioms WTRepair.mass_le_expectedPairing_convolution
#print axioms WTRepair.repaired_bound_of_step3_and_cauchySchwarz
#print axioms WTRepair.repaired_bound_of_sample_pairing_bound
