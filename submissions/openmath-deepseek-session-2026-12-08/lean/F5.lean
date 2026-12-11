import Mathlib

/-!
# F5 — the slack arithmetic behind the Carter–O'Bryant–Tao Corollary 1.1

Claim, for `k ≥ 2` and `c = 945/1000`, with `k^{3/2}` written as `k * √k`:

  k^2 * (1/(1 + c/√k) - c/√k) - 1  ≥  k^2 - 2*c*k^{3/2}.

Independent route (derived here from scratch, then compared with the project's
`reproductions/cot26-diameter-of-sidon-sets/lean/SidonSlack.lean`):

* put `t = √k`, so `k = t^2`, `k^{3/2} = t^3`, and `1/(1 + c/t) = t/(t+c)`;
* the left side minus the right side is exactly `(c^2 t^3 - t - c)/(t + c)`
  (the polynomial division `t^2 - c t - c^2 = (t+c)(t-2c) + c^2`);
* hence the claim is *equivalent* to `c^2 t^3 ≥ t + c`; on `t ≥ √2` one has `t^3 ≥ 2t`,
  which reduces everything to `(2c^2 - 1) t ≥ c`, with `2c^2 - 1 = 15721/20000 > 0`.

Section 5 sharpens this: for `0 < c` the cubic inequality holds on all of `[√2,∞)`
iff `c ≥ (1+√17)/(4√2) = 0.905645...`, so `0.945` has ≈ 4% of slack in the constant.
-/

namespace F5

/-! ## 1. The identity: the gap between the paper's two lower bounds -/

/-- The exact gap, at `k = t^2`. -/
theorem slack_identity (c t : ℝ) (hc : 0 < c) (ht : 0 < t) :
    (t ^ 2) ^ 2 * (1 / (1 + c / t) - c / t) - 1 - ((t ^ 2) ^ 2 - 2 * c * (t ^ 2) * t)
      = (c ^ 2 * t ^ 3 - t - c) / (t + c) := by
  have h1 : (1 + c / t) ≠ 0 := by positivity
  have h2 : t + c ≠ 0 := by positivity
  field_simp
  ring

/-! ## 2. The cubic inequality `c^2 t^3 ≥ t + c` on `t ≥ √2` -/

theorem seven_fifths_le_sqrt_two : (7 / 5 : ℝ) ≤ Real.sqrt 2 := by
  rw [Real.le_sqrt (by norm_num) (by norm_num)]
  norm_num

theorem sq_ge_two {t : ℝ} (ht : Real.sqrt 2 ≤ t) : 2 ≤ t ^ 2 := by
  nlinarith [ht, Real.sq_sqrt (show (0 : ℝ) ≤ 2 by norm_num), Real.sqrt_nonneg 2]

/-- For `t ≥ √2` and `c = 945/1000` the numerator of the identity is positive. -/
theorem cubic_pos (t : ℝ) (ht : Real.sqrt 2 ≤ t) :
    0 < (945 / 1000 : ℝ) ^ 2 * t ^ 3 - t - 945 / 1000 := by
  have ht0 : (0 : ℝ) ≤ t := le_trans (Real.sqrt_nonneg 2) ht
  have ht2 : 2 ≤ t ^ 2 := sq_ge_two ht
  have h14 : (7 / 5 : ℝ) ≤ t := le_trans seven_fifths_le_sqrt_two ht
  have hcube : 2 * t ≤ t ^ 3 := by nlinarith [ht2, ht0]
  have hc2 : (945 / 1000 : ℝ) ^ 2 = 35721 / 40000 := by norm_num
  have hcoef : (0 : ℝ) ≤ 2 * (35721 / 40000) - 1 := by norm_num
  have hstep : (2 * (35721 / 40000) - 1) * (7 / 5) ≤ (2 * (35721 / 40000) - 1) * t :=
    mul_le_mul_of_nonneg_left h14 hcoef
  rw [hc2]
  nlinarith [hcube, hstep]

/-! ## 3. The main statement -/

/-- **F5.** For `k ≥ 2` and `c = 945/1000`,
`k^2 (1/(1 + c/√k) - c/√k) - 1 ≥ k^2 - 2c k^{3/2}`, the last term written `k * √k`. -/
theorem slack (k : ℝ) (hk : 2 ≤ k) :
    k ^ 2 * (1 / (1 + (945 : ℝ) / 1000 / Real.sqrt k) - (945 : ℝ) / 1000 / Real.sqrt k) - 1
      ≥ k ^ 2 - 2 * ((945 : ℝ) / 1000) * (k * Real.sqrt k) := by
  have hk0 : (0 : ℝ) < k := by linarith
  set t := Real.sqrt k with htdef
  have ht0 : (0 : ℝ) < t := htdef.symm ▸ Real.sqrt_pos.mpr hk0
  have hkt : t ^ 2 = k := htdef.symm ▸ Real.sq_sqrt hk0.le
  have hts : Real.sqrt 2 ≤ t := htdef.symm ▸ Real.sqrt_le_sqrt hk
  have hid := slack_identity (945 / 1000 : ℝ) t (by norm_num) ht0
  have hnum := cubic_pos t hts
  have hden : (0 : ℝ) < t + 945 / 1000 := by linarith
  have hq : 0 ≤ ((945 / 1000 : ℝ) ^ 2 * t ^ 3 - t - 945 / 1000) / (t + 945 / 1000) :=
    le_of_lt (div_pos hnum hden)
  rw [← hkt] at *
  nlinarith [hid, hq]

/-! ## 4. The controls: deliberately false companions -/

/-- **False companion 1.** Replacing `≥` by `≤` gives a false statement: it fails at `k = 2`,
where the two sides differ by `0.0706…` in the good direction. -/
theorem reversed_fails :
    ¬ (∀ k : ℝ, 2 ≤ k →
      k ^ 2 * (1 / (1 + (945 : ℝ) / 1000 / Real.sqrt k) - (945 : ℝ) / 1000 / Real.sqrt k) - 1
        ≤ k ^ 2 - 2 * ((945 : ℝ) / 1000) * (k * Real.sqrt k)) := by
  intro h
  have h2 := h 2 (by norm_num)
  have ht0 : (0 : ℝ) < Real.sqrt 2 := Real.sqrt_pos.mpr (by norm_num)
  have hid := slack_identity (945 / 1000 : ℝ) (Real.sqrt 2) (by norm_num) ht0
  rw [Real.sq_sqrt (by norm_num : (0 : ℝ) ≤ 2)] at hid
  have hnum := cubic_pos (Real.sqrt 2) le_rfl
  have hden : (0 : ℝ) < Real.sqrt 2 + 945 / 1000 := by
    have := Real.sqrt_nonneg 2; linarith
  have hq : 0 < ((945 / 1000 : ℝ) ^ 2 * (Real.sqrt 2) ^ 3 - Real.sqrt 2 - 945 / 1000)
      / (Real.sqrt 2 + 945 / 1000) := div_pos hnum hden
  linarith [hid, hq, h2]

/-- **False companion 2.** The hypothesis `k ≥ 2` is needed: at `k = 1` the statement fails
(the gap is `-0.5408…`). -/
theorem weak_hypothesis_fails :
    ¬ (∀ k : ℝ, 1 ≤ k →
      k ^ 2 * (1 / (1 + (945 : ℝ) / 1000 / Real.sqrt k) - (945 : ℝ) / 1000 / Real.sqrt k) - 1
        ≥ k ^ 2 - 2 * ((945 : ℝ) / 1000) * (k * Real.sqrt k)) := by
  intro h
  have h1 := h 1 le_rfl
  norm_num at h1

/-- **False companion 3.** The constant matters: the same statement with `c = 9/10` is false,
failing at `k = 2`, where `0.81·2√2 - √2 - 0.9 < 0`. -/
theorem smaller_c_fails :
    ¬ (∀ k : ℝ, 2 ≤ k →
      k ^ 2 * (1 / (1 + (9 : ℝ) / 10 / Real.sqrt k) - (9 : ℝ) / 10 / Real.sqrt k) - 1
        ≥ k ^ 2 - 2 * ((9 : ℝ) / 10) * (k * Real.sqrt k)) := by
  intro h
  have h2 := h 2 (by norm_num)
  have ht0 : (0 : ℝ) < Real.sqrt 2 := Real.sqrt_pos.mpr (by norm_num)
  have hid := slack_identity (9 / 10 : ℝ) (Real.sqrt 2) (by norm_num) ht0
  have hsq2 : (Real.sqrt 2) ^ 2 = 2 := Real.sq_sqrt (by norm_num)
  have hcube2 : (Real.sqrt 2) ^ 3 = 2 * Real.sqrt 2 := by
    rw [show (3 : ℕ) = 2 + 1 by norm_num, pow_succ, hsq2]
  rw [Real.sq_sqrt (by norm_num : (0 : ℝ) ≤ 2), hcube2] at hid
  have h142 : Real.sqrt 2 < 142 / 100 := by
    rw [Real.sqrt_lt (by norm_num) (by norm_num)]
    norm_num
  have hneg : ((9 / 10 : ℝ) ^ 2 * (2 * Real.sqrt 2) - Real.sqrt 2 - 9 / 10) < 0 := by
    nlinarith [h142]
  have hden : (0 : ℝ) < Real.sqrt 2 + 9 / 10 := by
    have := Real.sqrt_nonneg 2; linarith
  have hq : ((9 / 10 : ℝ) ^ 2 * (2 * Real.sqrt 2) - Real.sqrt 2 - 9 / 10)
      / (Real.sqrt 2 + 9 / 10) < 0 := div_neg_of_neg_of_pos hneg hden
  linarith [hid, hq, h2]

/-! ## 5. The paper's notation, and how much slack the constant `0.945` has -/

/-- `k ^ (3/2) = k * √k` for `k > 0`. -/
theorem rpow_three_halves {k : ℝ} (hk : 0 < k) : k ^ ((3 : ℝ) / 2) = k * Real.sqrt k := by
  have h : ((3 : ℝ) / 2) = 1 + 1 / 2 := by norm_num
  rw [h, Real.rpow_add hk, Real.rpow_one, ← Real.sqrt_eq_rpow]

/-- **F5** in the paper's own notation, with `k^{3/2}` as a real power. -/
theorem slack_rpow (k : ℝ) (hk : 2 ≤ k) :
    k ^ 2 * (1 / (1 + (945 : ℝ) / 1000 / Real.sqrt k) - (945 : ℝ) / 1000 / Real.sqrt k) - 1
      ≥ k ^ 2 - 2 * ((945 : ℝ) / 1000) * k ^ ((3 : ℝ) / 2) := by
  rw [rpow_three_halves (by linarith : (0 : ℝ) < k)]
  exact slack k hk

/-- The worst case of the cubic inequality `c^2 t^3 ≥ t + c` on `t ≥ √2` is `t = √2`:
the statement for all `t ≥ √2` is equivalent to its instance at `t = √2`. -/
theorem cubic_iff (c : ℝ) (hc : 0 < c) :
    (∀ t : ℝ, Real.sqrt 2 ≤ t → c ^ 2 * t ^ 3 ≥ t + c)
      ↔ 2 * Real.sqrt 2 * c ^ 2 ≥ c + Real.sqrt 2 := by
  constructor
  · intro h
    have h2 := h (Real.sqrt 2) le_rfl
    have hsq : (Real.sqrt 2) ^ 2 = 2 := Real.sq_sqrt (by norm_num)
    have hcube : (Real.sqrt 2) ^ 3 = 2 * Real.sqrt 2 := by
      rw [show (3 : ℕ) = 2 + 1 by norm_num, pow_succ, hsq]
    rw [hcube] at h2
    linarith
  · intro h t ht
    have hs : (0 : ℝ) < Real.sqrt 2 := Real.sqrt_pos.mpr (by norm_num)
    have ht0 : (0 : ℝ) ≤ t := le_trans (Real.sqrt_nonneg 2) ht
    have ht2 : 2 ≤ t ^ 2 := sq_ge_two ht
    have hcube : 2 * t ≤ t ^ 3 := by nlinarith [ht2, ht0]
    have h1 : (c + Real.sqrt 2) / (2 * Real.sqrt 2) ≤ c ^ 2 := by
      rw [div_le_iff₀ (by positivity : (0 : ℝ) < 2 * Real.sqrt 2)]
      linarith
    have h2 : ((c + Real.sqrt 2) / (2 * Real.sqrt 2)) * (2 * t) ≤ c ^ 2 * t ^ 3 :=
      mul_le_mul h1 hcube (by linarith) (sq_nonneg c)
    have h3 : t + c ≤ ((c + Real.sqrt 2) / (2 * Real.sqrt 2)) * (2 * t) := by
      rw [show ((c + Real.sqrt 2) / (2 * Real.sqrt 2)) * (2 * t)
          = (c + Real.sqrt 2) * t / Real.sqrt 2 by field_simp]
      rw [le_div_iff₀ hs]
      nlinarith [ht, hc.le]
    linarith

/-- The quadratic condition of `cubic_iff` in root form:
`2√2 c^2 ≥ c + √2 ↔ 4√2 c ≥ 1 + √17`. -/
theorem threshold_root (c : ℝ) (hc : 0 < c) :
    (2 * Real.sqrt 2 * c ^ 2 ≥ c + Real.sqrt 2) ↔ (1 + Real.sqrt 17 ≤ 4 * Real.sqrt 2 * c) := by
  have hs2 : (Real.sqrt 2) ^ 2 = 2 := Real.sq_sqrt (by norm_num)
  have hs17 : (Real.sqrt 17) ^ 2 = 17 := Real.sq_sqrt (by norm_num)
  have hs2pos : (0 : ℝ) < Real.sqrt 2 := Real.sqrt_pos.mpr (by norm_num)
  have hs17pos : (0 : ℝ) < Real.sqrt 17 := Real.sqrt_pos.mpr (by norm_num)
  have key : 8 * Real.sqrt 2 * (2 * Real.sqrt 2 * c ^ 2 - c - Real.sqrt 2)
      = (4 * Real.sqrt 2 * c - (1 + Real.sqrt 17))
        * (4 * Real.sqrt 2 * c + (1 + Real.sqrt 17) - 2) := by
    linear_combination (-8 : ℝ) * hs2 + (1 : ℝ) * hs17
  constructor
  · intro h
    have hA : 0 < 4 * Real.sqrt 2 * c + (1 + Real.sqrt 17) - 2 := by
      nlinarith [hs2pos, hs17pos, hc]
    have hprod : 0 ≤ (4 * Real.sqrt 2 * c - (1 + Real.sqrt 17))
        * (4 * Real.sqrt 2 * c + (1 + Real.sqrt 17) - 2) := by
      rw [← key]
      nlinarith [hs2pos, h]
    rcases le_total 0 (4 * Real.sqrt 2 * c - (1 + Real.sqrt 17)) with h' | h'
    · linarith
    · rcases lt_or_eq_of_le h' with h'' | h''
      · exfalso
        have hneg : (4 * Real.sqrt 2 * c - (1 + Real.sqrt 17))
            * (4 * Real.sqrt 2 * c + (1 + Real.sqrt 17) - 2) < 0 :=
          mul_neg_of_neg_of_pos h'' hA
        linarith
      · linarith [h'']
  · intro h
    have hA : 0 < 4 * Real.sqrt 2 * c + (1 + Real.sqrt 17) - 2 := by
      nlinarith [hs2pos, hs17pos, hc]
    have hAB : 0 ≤ 4 * Real.sqrt 2 * c - (1 + Real.sqrt 17) := by linarith
    have hprod : 0 ≤ (4 * Real.sqrt 2 * c - (1 + Real.sqrt 17))
        * (4 * Real.sqrt 2 * c + (1 + Real.sqrt 17) - 2) := mul_nonneg hAB hA.le
    rw [← key] at hprod
    nlinarith [hprod, hs2pos]

/-- **The sharp constant.** For `0 < c`, the cubic inequality `c^2 t^3 ≥ t + c` holds for every
`t ≥ √2` exactly when `c ≥ (1 + √17)/(4√2) = 0.9056456…`. So `c = 945/1000 = 0.945` is
sufficient with room to spare, and `c = 9/10` is not. -/
theorem sharp_constant (c : ℝ) (hc : 0 < c) :
    (∀ t : ℝ, Real.sqrt 2 ≤ t → c ^ 2 * t ^ 3 ≥ t + c)
      ↔ (1 + Real.sqrt 17) / (4 * Real.sqrt 2) ≤ c := by
  rw [cubic_iff c hc, threshold_root c hc, div_le_iff₀ (by positivity : (0 : ℝ) < 4 * Real.sqrt 2)]
  constructor <;> intro h <;> linarith

/-- The exact threshold `0.9056456…` lies strictly between `0.905` and `0.906`. -/
theorem threshold_bracket :
    2 * Real.sqrt 2 * (905 / 1000 : ℝ) ^ 2 < 905 / 1000 + Real.sqrt 2
      ∧ 906 / 1000 + Real.sqrt 2 < 2 * Real.sqrt 2 * (906 / 1000 : ℝ) ^ 2 := by
  have h1 : (14142 / 10000 : ℝ) < Real.sqrt 2 := by
    rw [Real.lt_sqrt (by norm_num)]
    norm_num
  have h2 : Real.sqrt 2 < 14143 / 10000 := by
    rw [Real.sqrt_lt (by norm_num) (by norm_num)]
    norm_num
  constructor <;> nlinarith

/-- **False companion 4.** `c = 905/1000` is below the sharp threshold, so the cubic inequality
(and with it F5) fails for it — again at `t = √2`. -/
theorem c905_fails :
    ¬ (∀ t : ℝ, Real.sqrt 2 ≤ t → (905 / 1000 : ℝ) ^ 2 * t ^ 3 ≥ t + 905 / 1000) := by
  intro h
  have h2 := h (Real.sqrt 2) le_rfl
  have hsq : (Real.sqrt 2) ^ 2 = 2 := Real.sq_sqrt (by norm_num)
  have hcube : (Real.sqrt 2) ^ 3 = 2 * Real.sqrt 2 := by
    rw [show (3 : ℕ) = 2 + 1 by norm_num, pow_succ, hsq]
  rw [hcube] at h2
  linarith [threshold_bracket.1]

/-- The gap at the smallest admissible `k`, `k = 2`, is `0.0706…` — the figure the project's
COT26 notes record. Concrete bracket `7/100 ≤ gap ≤ 71/1000`. -/
theorem gap_at_two :
    (7 : ℝ) / 100 ≤ ((945 / 1000 : ℝ) ^ 2 * (Real.sqrt 2) ^ 3 - Real.sqrt 2 - 945 / 1000)
        / (Real.sqrt 2 + 945 / 1000)
      ∧ ((945 / 1000 : ℝ) ^ 2 * (Real.sqrt 2) ^ 3 - Real.sqrt 2 - 945 / 1000)
        / (Real.sqrt 2 + 945 / 1000) ≤ 71 / 1000 := by
  have hsq2 : (Real.sqrt 2) ^ 2 = 2 := Real.sq_sqrt (by norm_num)
  have hcube : (Real.sqrt 2) ^ 3 = 2 * Real.sqrt 2 := by
    rw [show (3 : ℕ) = 2 + 1 by norm_num, pow_succ, hsq2]
  have hden : (0 : ℝ) < Real.sqrt 2 + 945 / 1000 := by
    have := Real.sqrt_nonneg 2; linarith
  have h1 : (14142 / 10000 : ℝ) < Real.sqrt 2 := by
    rw [Real.lt_sqrt (by norm_num)]
    norm_num
  have h2 : Real.sqrt 2 < 14143 / 10000 := by
    rw [Real.sqrt_lt (by norm_num) (by norm_num)]
    norm_num
  constructor
  · rw [le_div_iff₀ hden, hcube]
    nlinarith
  · rw [div_le_iff₀ hden, hcube]
    nlinarith

end F5

#print axioms F5.slack_identity
#print axioms F5.gap_at_two
#print axioms F5.seven_fifths_le_sqrt_two
#print axioms F5.sq_ge_two
#print axioms F5.cubic_pos
#print axioms F5.slack
#print axioms F5.reversed_fails
#print axioms F5.weak_hypothesis_fails
#print axioms F5.smaller_c_fails
#print axioms F5.rpow_three_halves
#print axioms F5.slack_rpow
#print axioms F5.cubic_iff
#print axioms F5.threshold_root
#print axioms F5.sharp_constant
#print axioms F5.threshold_bracket
#print axioms F5.c905_fails
