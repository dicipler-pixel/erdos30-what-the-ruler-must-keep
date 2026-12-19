import Mathlib

/-!
# The counterexample in I7 of Carter--O'Bryant--Tao, Theorem 6.1

All integrals are Bochner integrals with respect to Lebesgue measure.  The
convolution `h` is written directly as its integral over `[0,1]`.
-/

noncomputable section

open scoped Interval
open MeasureTheory Set

/-- The window function. -/
def w : ℝ → ℝ := (Icc 0 1).indicator (fun _ => 1)

/-- The piecewise-constant test function. -/
def t : ℝ → ℝ := fun x =>
  (Ico (-1) (-1/2)).indicator (fun _ => -1) x +
  (Ico (-1/2) 0).indicator (fun _ => 3) x +
  (Ico 0 2).indicator (fun _ => 1) x

/-- The convolution, written as the integral over the support of `w`. -/
def h : ℝ → ℝ := fun x => ∫ y in (0:ℝ)..1, t (x - y)

/-- The nonnegative function exhibiting the failure. -/
def f : ℝ → ℝ := fun x =>
  (1/2) * (Icc 1 2).indicator (fun _ => 1) x +
  25 * (Icc (-19/25) (-37/50)).indicator (fun _ => 1) x

/-- The indicator of the open interval `(0,2)`. -/
def window : ℝ → ℝ := (Ioo 0 2).indicator (fun _ => 1)

/-- The real pairing used in the paper. -/
def pair (g k : ℝ → ℝ) : ℝ := ∫ x, g x * k x

private lemma integrable_t : Integrable t := by
  have h₁ : Integrable ((Ico (-1 : ℝ) (-1/2)).indicator (fun _ => (-1 : ℝ))) :=
    (integrable_indicator_iff measurableSet_Ico).2
      (integrableOn_const (by simp [Real.volume_Ico]))
  have h₂ : Integrable ((Ico (-1/2 : ℝ) 0).indicator (fun _ => (3 : ℝ))) :=
    (integrable_indicator_iff measurableSet_Ico).2
      (integrableOn_const (by simp [Real.volume_Ico]))
  have h₃ : Integrable ((Ico (0 : ℝ) 2).indicator (fun _ => (1 : ℝ))) :=
    (integrable_indicator_iff measurableSet_Ico).2
      (integrableOn_const (by simp [Real.volume_Ico]))
  exact (h₁.add h₂).add h₃

private lemma interval_integrable_t (x a b : ℝ) :
    IntervalIntegrable (fun y => t (x - y)) volume a b :=
  (integrable_t.comp_sub_left x).intervalIntegrable

/-- Convert a whole-line integral over an indicator on a closed interval to
an interval integral. -/
private lemma integral_indicator_Icc (a b : ℝ) (g : ℝ → ℝ) (hab : a ≤ b) :
    (∫ x, (Icc a b).indicator g x) = ∫ x in a..b, g x := by
  rw [integral_indicator measurableSet_Icc, integral_Icc_eq_integral_Ioc,
    ← intervalIntegral.integral_of_le hab]

/-- Convert a whole-line integral over an indicator on a half-open interval
to an interval integral. -/
private lemma integral_indicator_Ico (a b : ℝ) (g : ℝ → ℝ) (hab : a ≤ b) :
    (∫ x, (Ico a b).indicator g x) = ∫ x in a..b, g x := by
  rw [integral_indicator measurableSet_Ico, integral_Ico_eq_integral_Ioc,
    ← intervalIntegral.integral_of_le hab]

/-- The displayed interval integral really is the whole-line convolution
integral `∫ y, w y * t (x-y)`. -/
theorem h_eq_convolution_integral (x : ℝ) :
    h x = ∫ y, w y * t (x - y) := by
  calc
    h x = ∫ y, (Icc (0:ℝ) 1).indicator (fun y => t (x-y)) y := by
      rw [h, integral_indicator_Icc 0 1 _ (by norm_num)]
    _ = ∫ y, w y * t (x-y) := by
      congr 1
      funext y
      by_cases hy : y ∈ Icc (0:ℝ) 1
      · simp [w, Set.indicator_of_mem hy]
      · simp [w, Set.indicator_of_notMem hy]

private lemma integral_neg_add_one (a b : ℝ) :
    (∫ x in a..b, -(x+1)) =
      -(b+1)^2/2 + (a+1)^2/2 := by
  have heq : (fun x : ℝ => -(x+1)) = (fun x => -x - 1) := by
    funext x
    ring
  rw [heq, intervalIntegral.integral_sub
    (f := fun x : ℝ => -x) (g := fun _ => 1)
    (continuous_id.neg.intervalIntegrable _ _)
    (continuous_const.intervalIntegrable _ _),
    intervalIntegral.integral_neg, integral_id,
    intervalIntegral.integral_const]
  simp only [smul_eq_mul]
  ring

/-- (C1) The negative lobe of the convolution. -/
theorem C1 (x : ℝ) (hx : x ∈ Ioo (-1) (-1/2)) : h x = -(x+1) := by
  rcases hx with ⟨hxlo, hxhi⟩
  have hsplit : (0:ℝ) ≤ x+1 := by linarith
  have hsplit' : x+1 ≤ (1:ℝ) := by linarith
  calc
    h x = (∫ y in (0:ℝ)..(x+1), t (x-y)) +
        ∫ y in (x+1)..1, t (x-y) :=
      (intervalIntegral.integral_add_adjacent_intervals
        (interval_integrable_t x 0 (x+1))
        (interval_integrable_t x (x+1) 1)).symm
    _ = (∫ _y in (0:ℝ)..(x+1), (-1:ℝ)) +
        ∫ _y in (x+1)..1, (0:ℝ) := by
      congr 1
      · apply intervalIntegral.integral_congr_Ioo_of_le hsplit
        intro y hy
        simp only [t]
        have hz₁ : x-y ∈ Ico (-1 : ℝ) (-1/2) := by
          constructor <;> linarith [hy.1, hy.2]
        have hz₂ : x-y ∉ Ico (-1/2 : ℝ) 0 := by
          simp only [mem_Ico, not_and, not_lt]
          intro _
          linarith [hy.1]
        have hz₃ : x-y ∉ Ico (0 : ℝ) 2 := by
          simp only [mem_Ico, not_and, not_lt]
          intro h
          linarith [hy.1]
        simp [Set.indicator_of_mem hz₁, Set.indicator_of_notMem hz₂,
          Set.indicator_of_notMem hz₃]
      · apply intervalIntegral.integral_congr_Ioo_of_le hsplit'
        intro y hy
        simp only [t]
        have hz₁ : x-y ∉ Ico (-1 : ℝ) (-1/2) := by
          simp only [mem_Ico, not_and, not_lt]
          intro h
          linarith [hy.1]
        have hz₂ : x-y ∉ Ico (-1/2 : ℝ) 0 := by
          simp only [mem_Ico, not_and, not_lt]
          intro h
          linarith [hy.1]
        have hz₃ : x-y ∉ Ico (0:ℝ) 2 := by
          simp only [mem_Ico, not_and, not_lt]
          intro h
          linarith [hy.1]
        simp [Set.indicator_of_notMem hz₁, Set.indicator_of_notMem hz₂,
          Set.indicator_of_notMem hz₃]
    _ = -(x+1) := by
      simp only [intervalIntegral.integral_const, smul_eq_mul]
      ring

private lemma h_small (x : ℝ) (hx₀ : 0 ≤ x) (hx : x ≤ 1/2) :
    h x = 1 + 2*x := by
  have hxmid : x ≤ x+1/2 := by linarith
  have hxmid' : x+1/2 ≤ (1:ℝ) := by linarith
  calc
    h x = ((∫ y in (0:ℝ)..x, t (x-y)) +
        ∫ y in x..(x+1/2), t (x-y)) +
        ∫ y in (x+1/2)..1, t (x-y) := by
      rw [intervalIntegral.integral_add_adjacent_intervals
        (interval_integrable_t x 0 x)
        (interval_integrable_t x x (x+1/2)),
        intervalIntegral.integral_add_adjacent_intervals
        (interval_integrable_t x 0 (x+1/2))
        (interval_integrable_t x (x+1/2) 1)]
      rfl
    _ = ((∫ _y in (0:ℝ)..x, (1:ℝ)) +
        ∫ _y in x..(x+1/2), (3:ℝ)) +
        ∫ _y in (x+1/2)..1, (-1:ℝ) := by
      congr 1
      · congr 1
        · apply intervalIntegral.integral_congr_Ioo_of_le hx₀
          intro y hy
          have hz₁ : x-y ∉ Ico (-1 : ℝ) (-1/2) := by
            simp only [mem_Ico, not_and, not_lt]
            intro h
            linarith [hy.2]
          have hz₂ : x-y ∉ Ico (-1/2 : ℝ) 0 := by
            simp only [mem_Ico, not_and, not_lt]
            intro h
            linarith [hy.2]
          have hz₃ : x-y ∈ Ico (0:ℝ) 2 := by
            constructor <;> linarith [hy.1, hy.2]
          simp [t, Set.indicator_of_notMem hz₁, Set.indicator_of_notMem hz₂,
            Set.indicator_of_mem hz₃]
        · apply intervalIntegral.integral_congr_Ioo_of_le hxmid
          intro y hy
          have hz₁ : x-y ∉ Ico (-1 : ℝ) (-1/2) := by
            simp only [mem_Ico, not_and, not_lt]
            intro h
            linarith [hy.2]
          have hz₂ : x-y ∈ Ico (-1/2 : ℝ) 0 := by
            constructor <;> linarith [hy.1, hy.2]
          have hz₃ : x-y ∉ Ico (0:ℝ) 2 := by
            simp only [mem_Ico, not_and, not_lt]
            intro h
            linarith [hy.1]
          simp [t, Set.indicator_of_notMem hz₁,
            Set.indicator_of_mem hz₂, Set.indicator_of_notMem hz₃]
      · apply intervalIntegral.integral_congr_Ioo_of_le hxmid'
        intro y hy
        have hz₁ : x-y ∈ Ico (-1 : ℝ) (-1/2) := by
          constructor <;> linarith [hy.1, hy.2]
        have hz₂ : x-y ∉ Ico (-1/2 : ℝ) 0 := by
          simp only [mem_Ico, not_and, not_lt]
          intro h
          linarith [hy.1]
        have hz₃ : x-y ∉ Ico (0:ℝ) 2 := by
          simp only [mem_Ico, not_and, not_lt]
          intro h
          linarith [hy.1]
        simp [t, Set.indicator_of_mem hz₁, Set.indicator_of_notMem hz₂,
          Set.indicator_of_notMem hz₃]
    _ = 1 + 2*x := by
      simp only [intervalIntegral.integral_const, smul_eq_mul]
      ring

private lemma h_middle (x : ℝ) (hx₀ : 1/2 ≤ x) (hx : x ≤ 1) :
    h x = 3 - 2*x := by
  have hxnonneg : (0:ℝ) ≤ x := by linarith
  calc
    h x = (∫ y in (0:ℝ)..x, t (x-y)) + ∫ y in x..1, t (x-y) :=
      (intervalIntegral.integral_add_adjacent_intervals
        (interval_integrable_t x 0 x) (interval_integrable_t x x 1)).symm
    _ = (∫ _y in (0:ℝ)..x, (1:ℝ)) + ∫ _y in x..1, (3:ℝ) := by
      congr 1
      · apply intervalIntegral.integral_congr_Ioo_of_le hxnonneg
        intro y hy
        have hz₁ : x-y ∉ Ico (-1 : ℝ) (-1/2) := by
          simp only [mem_Ico, not_and, not_lt]
          intro h
          linarith [hy.2]
        have hz₂ : x-y ∉ Ico (-1/2 : ℝ) 0 := by
          simp only [mem_Ico, not_and, not_lt]
          intro h
          linarith [hy.2]
        have hz₃ : x-y ∈ Ico (0:ℝ) 2 := by
          constructor <;> linarith [hy.1, hy.2]
        simp [t, Set.indicator_of_notMem hz₁, Set.indicator_of_notMem hz₂,
          Set.indicator_of_mem hz₃]
      · apply intervalIntegral.integral_congr_Ioo_of_le hx
        intro y hy
        have hz₁ : x-y ∉ Ico (-1 : ℝ) (-1/2) := by
          simp only [mem_Ico, not_and, not_lt]
          intro h
          linarith [hy.2]
        have hz₂ : x-y ∈ Ico (-1/2 : ℝ) 0 := by
          constructor <;> linarith [hy.1, hy.2]
        have hz₃ : x-y ∉ Ico (0:ℝ) 2 := by
          simp only [mem_Ico, not_and, not_lt]
          intro h
          linarith [hy.1]
        simp [t, Set.indicator_of_notMem hz₁,
          Set.indicator_of_mem hz₂, Set.indicator_of_notMem hz₃]
    _ = 3 - 2*x := by
      simp only [intervalIntegral.integral_const, smul_eq_mul]
      ring

private lemma h_large (x : ℝ) (hx₀ : 1 ≤ x) (hx : x ≤ 2) : h x = 1 := by
  calc
    h x = ∫ _y in (0:ℝ)..1, (1:ℝ) := by
      apply intervalIntegral.integral_congr_Ioo_of_le (by norm_num)
      intro y hy
      have hz₁ : x-y ∉ Ico (-1 : ℝ) (-1/2) := by
        simp only [mem_Ico, not_and, not_lt]
        intro h
        linarith [hy.1, hy.2]
      have hz₂ : x-y ∉ Ico (-1/2 : ℝ) 0 := by
        simp only [mem_Ico, not_and, not_lt]
        intro h
        linarith [hy.1, hy.2]
      have hz₃ : x-y ∈ Ico (0:ℝ) 2 := by
        constructor <;> linarith [hy.1, hy.2]
      simp [t, Set.indicator_of_notMem hz₁, Set.indicator_of_notMem hz₂,
        Set.indicator_of_mem hz₃]
    _ = 1 := by norm_num [intervalIntegral.integral_const]

/-- (C2) The pointwise lower bound on the closed interval `[0,2]`. -/
theorem C2 (x : ℝ) (hx : x ∈ Icc 0 2) : 1 ≤ h x := by
  rcases hx with ⟨hx₀, hx₂⟩
  by_cases hxhalf : x ≤ 1/2
  · rw [h_small x hx₀ hxhalf]
    linarith
  · by_cases hxone : x ≤ 1
    · rw [h_middle x (by linarith) hxone]
      linarith
    · rw [h_large x (by linarith) hx₂]

private lemma h_on_positive_support :
    (Icc (1:ℝ) 2).indicator h = (Icc 1 2).indicator (fun _ => 1) := by
  apply Set.indicator_congr
  intro x hx
  exact h_large x hx.1 hx.2

private lemma h_on_negative_support :
    (Icc (-19/25 : ℝ) (-37/50)).indicator h =
      (Icc (-19/25) (-37/50)).indicator (fun x => -(x+1)) := by
  apply Set.indicator_congr
  intro x hx
  apply C1
  constructor <;> simp only [mem_Icc] at hx <;> linarith [hx.1, hx.2]

private lemma integrable_positive_h :
    Integrable ((Icc (1:ℝ) 2).indicator h) := by
  rw [h_on_positive_support]
  exact (integrable_indicator_iff measurableSet_Icc).2
    continuousOn_const.integrableOn_Icc

private lemma integrable_negative_h :
    Integrable ((Icc (-19/25 : ℝ) (-37/50)).indicator h) := by
  rw [h_on_negative_support]
  apply (integrable_indicator_iff measurableSet_Icc).2
  exact ((continuous_id.add continuous_const).neg).continuousOn.integrableOn_Icc

/-- (C3) The convolution pairing is exactly `3/8`. -/
theorem C3 : pair f h = 3/8 := by
  have hdecomp : (fun x => f x * h x) = fun x =>
      (1/2) * (Icc (1:ℝ) 2).indicator h x +
      25 * (Icc (-19/25 : ℝ) (-37/50)).indicator h x := by
    funext x
    simp only [f, Set.indicator]
    split_ifs <;> ring
  rw [pair, hdecomp,
    integral_add (integrable_positive_h.const_mul _)
      (integrable_negative_h.const_mul _),
    integral_const_mul, integral_const_mul,
    h_on_positive_support, h_on_negative_support,
    integral_indicator_Icc 1 2 _ (by norm_num),
    integral_indicator_Icc (-19/25) (-37/50) _ (by norm_num),
    intervalIntegral.integral_const, integral_neg_add_one]
  norm_num

/-- (C4) The pairing with the open-window indicator is exactly `1/2`. -/
theorem C4 : pair f window = 1/2 := by
  have hwindow : (fun x => f x * window x) = fun x =>
      (1/2) * (Ico (1:ℝ) 2).indicator (fun _ => 1) x := by
    funext x
    by_cases hxw : x ∈ Ioo (0:ℝ) 2
    · have hxneg : x ∉ Icc (-19/25 : ℝ) (-37/50) := by
        intro hx
        rw [mem_Ioo] at hxw
        rw [mem_Icc] at hx
        linarith [hx.1, hxw.1]
      by_cases hxp : x ∈ Icc (1:ℝ) 2
      · have hxi : x ∈ Ico (1:ℝ) 2 := ⟨hxp.1, hxw.2⟩
        simp [f, window, Set.indicator, hxw, hxneg, hxp, hxi]
      · have hxi : x ∉ Ico (1:ℝ) 2 := by
          intro hi
          exact hxp ⟨hi.1, hi.2.le⟩
        simp [f, window, Set.indicator, hxw, hxneg, hxp, hxi]
    · have hxi : x ∉ Ico (1:ℝ) 2 := by
        intro hi
        apply hxw
        exact ⟨by linarith [hi.1], hi.2⟩
      simp [window, Set.indicator, hxw, hxi]
  rw [pair, hwindow, integral_const_mul,
    integral_indicator_Ico 1 2 _ (by norm_num)]
  norm_num [intervalIntegral.integral_const]

/-- The nonnegative hypothesis in the paper holds for this `f`. -/
theorem f_nonneg (x : ℝ) : 0 ≤ f x := by
  simp only [f, Set.indicator]
  split_ifs <;> norm_num

/-- (C5) The paper's displayed middle inequality fails for this nonnegative
function, even though `1 ≤ h` throughout `[0,2]`. -/
theorem C5 : pair f h < pair f window := by
  rw [C3, C4]
  norm_num

/-- The two hypotheses and the strict failure, packaged together. -/
theorem counterexample :
    (∀ x, 0 ≤ f x) ∧ (∀ x ∈ Icc (0:ℝ) 2, 1 ≤ h x) ∧
      pair f h < pair f window :=
  ⟨f_nonneg, C2, C5⟩

#print axioms h_eq_convolution_integral
#print axioms f_nonneg
#print axioms C1
#print axioms C2
#print axioms C3
#print axioms C4
#print axioms C5
#print axioms counterexample
