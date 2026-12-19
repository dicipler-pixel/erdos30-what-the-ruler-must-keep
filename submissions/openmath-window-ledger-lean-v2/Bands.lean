-- SCRIPT: Bands.lean
/-
Erdős #30 campaign — lane d3 (board id d6): the ν*-minimisation and the certifying bands.

Everything is exact algebra over ℝ (rational functions on ν > 0): `field_simp` + `ring` for the
identities, `linarith`/`nlinarith` for the order steps, `norm_num` for the concrete rational bands.
No analysis, no limits, no measure theory.  Prose companion: BANDS_PROSE.md.

§1 `bandL` and the S4 transfer (C0)          §5 the band: (B0) non-emptiness, (B2) symmetry
§2 the GS square-completion lemma (GS), (GS=) §6 the campaign's concrete numbers, re-verified
§3 the excess formula (EX)                    §7 axioms
§4 convexity: two endpoint checks certify a band (B4)
-/
import Mathlib.Analysis.Real.Sqrt
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Ring
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Positivity

namespace Erdos30.Bands

noncomputable section

/-! ## §1 The half-leading-coefficient function -/

/-- `bandL θ ν = ½((1-θ)ν + 1/ν)`: exactly ½ times the coefficient of `w³` in the S4 excess
formula `[(1-θ₀)ν + 1/ν - 2c]w³` of the Conjecture-2″ ledger. -/
def bandL (θ ν : ℝ) : ℝ := (1 / 2) * ((1 - θ) * ν + 1 / ν)

/-- **(C0) Transfer.** The S4 `w³` coefficient `[(1-θ)ν + 1/ν - 2c]` is `≤ 0` exactly at
`c ≥ bandL θ ν`.  This is the direction the certification uses: at a window `ν` inside the band
`{bandL ≤ c_tgt}` a set with `c > c_tgt` has a strictly negative `w³` coefficient, which the exact
S4 identity cannot sustain as `w → ∞`.  (The opposite inequality `0 ≤ …` is *not* equivalent to
`bandL θ ν ≤ c`, and is false inside the band.) -/
theorem leading_coeff_nonpos {θ ν c : ℝ} (hν : 0 < ν) :
    (1 - θ) * ν + 1 / ν - 2 * c ≤ 0 ↔ bandL θ ν ≤ c := by
  have e : (1 - θ) * ν + 1 / ν - 2 * c = -(2 * (c - bandL θ ν)) := by
    unfold bandL
    ring
  rw [e, neg_nonpos, mul_nonneg_iff_of_pos_left (by norm_num : (0:ℝ) < 2)]
  exact sub_nonneg

/-- Membership at `ν = 1`: `bandL θ 1 = 1 - θ/2`.  (The writeup's "contains ν = 1" column.) -/
theorem bandL_one (θ : ℝ) : bandL θ 1 = 1 - θ / 2 := by
  unfold bandL
  norm_num
  ring

/-! ## §2 The GS (square-completion) lemma -/

/-- **(GS-id)** The exact square completion. -/
theorem sq_completion {a ν : ℝ} (hν : 0 < ν) :
    a ^ 2 * ν + 1 / ν - 2 * a = (a * ν - 1) ^ 2 / ν := by
  have h : ν ≠ 0 := ne_of_gt hν
  field_simp
  ring

/-- **(GS)** `2a ≤ a²ν + 1/ν` for `a ≥ 0`, `ν > 0`. -/
theorem two_sqrt_le {a ν : ℝ} (ha : 0 ≤ a) (hν : 0 < ν) :
    2 * a ≤ a ^ 2 * ν + 1 / ν := by
  have h : 0 ≤ (a * ν - 1) ^ 2 / ν := div_nonneg (sq_nonneg _) hν.le
  rw [← sq_completion hν] at h
  linarith

/-- **(GS=)** Equality in (GS) holds exactly at `aν = 1`. -/
theorem two_sqrt_le_eq {a ν : ℝ} (ha : 0 ≤ a) (hν : 0 < ν) :
    a ^ 2 * ν + 1 / ν = 2 * a ↔ a * ν = 1 := by
  have hne : ν ≠ 0 := ne_of_gt hν
  constructor
  · intro h
    have h0 : (a * ν - 1) ^ 2 / ν = 0 := by rw [← sq_completion hν]; linarith
    have hmul := congrArg (· * ν) h0
    rw [div_mul_cancel₀ _ hne, zero_mul] at hmul
    rw [sq_eq_zero_iff] at hmul
    linarith
  · intro h
    have h2 : a ^ 2 * ν + 1 / ν - 2 * a = (a * ν - 1) ^ 2 / ν := sq_completion hν
    rw [h] at h2
    have h4 : ((1:ℝ) - 1) ^ 2 / ν = 0 := by simp
    rw [h4] at h2
    linarith

/-- The campaign form: `θ ≤ 1` gives `2√(1-θ) ≤ (1-θ)ν + 1/ν`. -/
theorem two_sqrt_one_sub_le {θ ν : ℝ} (hθ : θ ≤ 1) (hν : 0 < ν) :
    2 * Real.sqrt (1 - θ) ≤ (1 - θ) * ν + 1 / ν := by
  have h : 0 ≤ 1 - θ := by linarith
  have h1 := two_sqrt_le (Real.sqrt_nonneg (1 - θ)) hν
  rwa [Real.sq_sqrt h] at h1

/-- **(B0)**, the lower half in campaign normalisation: `bandL θ ν ≥ √(1-θ)`. -/
theorem sqrt_le_bandL {θ ν : ℝ} (hθ : θ ≤ 1) (hν : 0 < ν) :
    Real.sqrt (1 - θ) ≤ bandL θ ν := by
  unfold bandL
  linarith [two_sqrt_one_sub_le hθ hν]

/-- The minimum of `bandL θ ·` is `√(1-θ)`, attained at `ν* = 1/√(1-θ)`. -/
theorem bandL_at_minimiser {θ : ℝ} (hθ : θ < 1) :
    bandL θ (1 / Real.sqrt (1 - θ)) = Real.sqrt (1 - θ) := by
  have h : 0 < 1 - θ := by linarith
  have hs : 0 < Real.sqrt (1 - θ) := Real.sqrt_pos.2 h
  have hs2 : Real.sqrt (1 - θ) ^ 2 = 1 - θ := Real.sq_sqrt h.le
  have hsne : Real.sqrt (1 - θ) ≠ 0 := ne_of_gt hs
  unfold bandL
  have e1 : (1 - θ) * (1 / Real.sqrt (1 - θ)) = Real.sqrt (1 - θ) := by
    field_simp
    nlinarith [hs2]
  have e2 : 1 / (1 / Real.sqrt (1 - θ)) = Real.sqrt (1 - θ) := by
    field_simp
  rw [e1, e2]
  ring

/-! ## §3 The excess formula -/

/-- **(EX)** The excess over the minimum, in `ν`-form. -/
theorem excess_eq {a ν : ℝ} (hν : 0 < ν) :
    (1 / 2) * (a ^ 2 * ν + 1 / ν) - a = (a * ν - 1) ^ 2 / (2 * ν) := by
  have h : ν ≠ 0 := ne_of_gt hν
  field_simp
  ring

/-- **(EX)** The excess over the minimum, in the coordinate `t = ν/ν* - 1`, i.e. `ν = (1+t)/a`. -/
theorem excess_eq_t {a t : ℝ} (ha : 0 < a) (ht : -1 < t) :
    (1 / 2) * (a ^ 2 * ((1 + t) / a) + 1 / ((1 + t) / a)) - a = a * t ^ 2 / (2 * (1 + t)) := by
  have ha0 : a ≠ 0 := ne_of_gt ha
  have ht0 : (1 + t) ≠ 0 := by linarith
  have h1 : a * (1 + t) ≠ 0 := mul_ne_zero ha0 ht0
  field_simp
  ring

/-! ## §4 Convexity: two endpoint checks certify the whole band -/

/-- **(B4)** A convex quadratic that is `≤ 0` at both endpoints is `≤ 0` in between.
Proof by the exact interpolation identity
`(hi-lo)·q(x) = (hi-x)·q(lo) + (x-lo)·q(hi) - A·(hi-x)·(x-lo)·(hi-lo)`. -/
theorem quad_nonpos_between {A B C lo hi x : ℝ} (hA : 0 < A) (hlx : lo ≤ x) (hxh : x ≤ hi)
    (hlohi : lo < hi) (hlo : A * lo ^ 2 + B * lo + C ≤ 0)
    (hhi : A * hi ^ 2 + B * hi + C ≤ 0) :
    A * x ^ 2 + B * x + C ≤ 0 := by
  have key : (hi - lo) * (A * x ^ 2 + B * x + C)
      = (hi - x) * (A * lo ^ 2 + B * lo + C) + (x - lo) * (A * hi ^ 2 + B * hi + C)
        - A * (hi - x) * (x - lo) * (hi - lo) := by ring
  have h1 : (hi - x) * (A * lo ^ 2 + B * lo + C) ≤ 0 :=
    mul_nonpos_of_nonneg_of_nonpos (by linarith) hlo
  have h2 : (x - lo) * (A * hi ^ 2 + B * hi + C) ≤ 0 :=
    mul_nonpos_of_nonneg_of_nonpos (by linarith) hhi
  have h3 : 0 ≤ A * (hi - x) * (x - lo) * (hi - lo) := by
    have h4 : 0 ≤ hi - x := by linarith
    have h5 : 0 ≤ x - lo := by linarith
    have h6 : 0 ≤ hi - lo := by linarith
    exact mul_nonneg (mul_nonneg (mul_nonneg hA.le h4) h5) h6
  have hq : (hi - lo) * (A * x ^ 2 + B * x + C) ≤ 0 := by nlinarith [key, h1, h2, h3]
  have hD : 0 < hi - lo := by linarith
  have hDne : hi - lo ≠ 0 := ne_of_gt hD
  have hq' : (hi - lo) * (A * x ^ 2 + B * x + C) / (hi - lo) ≤ 0 :=
    div_nonpos_of_nonpos_of_nonneg hq hD.le
  have e : (hi - lo) * (A * x ^ 2 + B * x + C) / (hi - lo)
      = (A * x ^ 2 + B * x + C) := by
    field_simp
  linarith [e ▸ hq']

/-- **(B4) in band form.** If `a2·ν + 1/ν ≤ 2c` at both endpoints `lo ≤ hi` of a band containing
`ν`, then it holds at `ν` too: two exact endpoint checks certify the whole band. -/
theorem band_of_endpoints {a2 c lo hi ν : ℝ} (ha2 : 0 < a2) (hlo : 0 < lo) (hlohi : lo ≤ hi)
    (h1 : lo ≤ ν) (h2 : ν ≤ hi) (hlo' : a2 * lo + 1 / lo ≤ 2 * c)
    (hhi' : a2 * hi + 1 / hi ≤ 2 * c) :
    a2 * ν + 1 / ν ≤ 2 * c := by
  have hhi : 0 < hi := lt_of_lt_of_le hlo hlohi
  have hν : 0 < ν := lt_of_lt_of_le hlo h1
  have hlone : lo ≠ 0 := ne_of_gt hlo
  have hhine : hi ≠ 0 := ne_of_gt hhi
  have hνne : ν ≠ 0 := ne_of_gt hν
  rcases lt_or_eq_of_le hlohi with hlt | heq
  · have qlo : a2 * lo ^ 2 + (-(2 * c)) * lo + 1 ≤ 0 := by
      have e : lo * (a2 * lo + 1 / lo) = a2 * lo ^ 2 + 1 := by
        field_simp
      have hm : lo * (a2 * lo + 1 / lo) ≤ lo * (2 * c) :=
        mul_le_mul_of_nonneg_left hlo' hlo.le
      rw [e] at hm
      linarith
    have qhi : a2 * hi ^ 2 + (-(2 * c)) * hi + 1 ≤ 0 := by
      have e : hi * (a2 * hi + 1 / hi) = a2 * hi ^ 2 + 1 := by
        field_simp
      have hm : hi * (a2 * hi + 1 / hi) ≤ hi * (2 * c) :=
        mul_le_mul_of_nonneg_left hhi' hhi.le
      rw [e] at hm
      linarith
    have hq : a2 * ν ^ 2 + (-(2 * c)) * ν + 1 ≤ 0 :=
      quad_nonpos_between ha2 h1 h2 hlt qlo qhi
    have e2 : ν * (a2 * ν + 1 / ν - 2 * c) = a2 * ν ^ 2 + (-(2 * c)) * ν + 1 := by
      field_simp
      ring
    have hmul : ν * (a2 * ν + 1 / ν - 2 * c) ≤ 0 := by rw [e2]; linarith
    have hdiv : ν * (a2 * ν + 1 / ν - 2 * c) / ν ≤ 0 :=
      div_nonpos_of_nonpos_of_nonneg hmul hν.le
    have e3 : ν * (a2 * ν + 1 / ν - 2 * c) / ν = (a2 * ν + 1 / ν - 2 * c) := by
      field_simp
    linarith [e3 ▸ hdiv]
  · have hνlo : ν = lo := le_antisymm (heq.symm ▸ h2) h1
    rw [hνlo]
    exact hlo'

/-- **(B4) in `bandL` form**: the workhorse for the concrete bands. -/
theorem band_of_endpoints_L {θ c lo hi ν : ℝ} (hθ : θ < 1) (hlo : 0 < lo) (hlohi : lo ≤ hi)
    (h1 : lo ≤ ν) (h2 : ν ≤ hi) (hlo' : (1 - θ) * lo + 1 / lo ≤ 2 * c)
    (hhi' : (1 - θ) * hi + 1 / hi ≤ 2 * c) :
    bandL θ ν ≤ c := by
  have ha2 : 0 < 1 - θ := by linarith
  have h := band_of_endpoints ha2 hlo hlohi h1 h2 hlo' hhi'
  unfold bandL
  linarith

/-! ## §5 The band: non-emptiness and symmetry -/

/-- **(B0)** A certifying band exists iff `c ≥ √(1-θ)`. -/
theorem band_nonempty_iff {θ c : ℝ} (hθ : θ < 1) :
    (∃ ν : ℝ, 0 < ν ∧ (1 - θ) * ν + 1 / ν ≤ 2 * c) ↔ Real.sqrt (1 - θ) ≤ c := by
  have h : 0 < 1 - θ := by linarith
  have hs : 0 < Real.sqrt (1 - θ) := Real.sqrt_pos.2 h
  have hs2 : Real.sqrt (1 - θ) ^ 2 = 1 - θ := Real.sq_sqrt h.le
  have hsne : Real.sqrt (1 - θ) ≠ 0 := ne_of_gt hs
  constructor
  · rintro ⟨ν, hν, hle⟩
    have := two_sqrt_one_sub_le hθ.le hν
    linarith
  · intro hc
    refine ⟨1 / Real.sqrt (1 - θ), div_pos one_pos hs, ?_⟩
    have e1 : (1 - θ) * (1 / Real.sqrt (1 - θ)) = Real.sqrt (1 - θ) := by
      field_simp
      nlinarith [hs2]
    have e2 : 1 / (1 / Real.sqrt (1 - θ)) = Real.sqrt (1 - θ) := by
      field_simp
    rw [e1, e2]
    linarith

/-- **(B0′)** The campaign form: a band exists iff `θ ≥ 1 - c²` (for `c ≥ 0`, `θ < 1`). -/
theorem band_nonempty_iff_theta {θ c : ℝ} (hθ : θ < 1) (hc : 0 ≤ c) :
    (∃ ν : ℝ, 0 < ν ∧ (1 - θ) * ν + 1 / ν ≤ 2 * c) ↔ 1 - c ^ 2 ≤ θ := by
  have h : 0 ≤ 1 - θ := by linarith
  have hs2 : Real.sqrt (1 - θ) ^ 2 = 1 - θ := Real.sq_sqrt h
  have hs0 : 0 ≤ Real.sqrt (1 - θ) := Real.sqrt_nonneg _
  rw [band_nonempty_iff hθ]
  constructor
  · intro hle
    have hp : Real.sqrt (1 - θ) * Real.sqrt (1 - θ) ≤ c * c := mul_le_mul hle hle hs0 hc
    nlinarith [hp, hs2]
  · intro hle
    by_contra hcon
    have hcon' : c < Real.sqrt (1 - θ) := not_le.mp hcon
    have hp : c * c ≤ Real.sqrt (1 - θ) * Real.sqrt (1 - θ) :=
      mul_le_mul hcon'.le hcon'.le hc hs0
    nlinarith [hp, hs2]

/-- **(B2)** Multiplicative symmetry of the band: `ν₋·ν₊ = ν*² = 1/(1-θ)`. -/
theorem band_endpoints_mul {θ c : ℝ} (hθ : θ < 1) (hc : Real.sqrt (1 - θ) ≤ c) :
    ((c - Real.sqrt (c ^ 2 - (1 - θ))) / (1 - θ)) *
      ((c + Real.sqrt (c ^ 2 - (1 - θ))) / (1 - θ)) = 1 / (1 - θ) := by
  have ha2 : (0:ℝ) < 1 - θ := by linarith
  have ha2ne : (1 - θ) ≠ 0 := ne_of_gt ha2
  have hs0 : 0 ≤ Real.sqrt (1 - θ) := Real.sqrt_nonneg _
  have hc0 : 0 ≤ c := le_trans hs0 hc
  have hs2 : Real.sqrt (1 - θ) ^ 2 = 1 - θ := Real.sq_sqrt ha2.le
  have hd : 0 ≤ c ^ 2 - (1 - θ) := by
    have hp : Real.sqrt (1 - θ) * Real.sqrt (1 - θ) ≤ c * c := mul_le_mul hc hc hs0 hc0
    nlinarith [hp, hs2]
  have hd2 : Real.sqrt (c ^ 2 - (1 - θ)) ^ 2 = c ^ 2 - (1 - θ) := Real.sq_sqrt hd
  have hcd : (c - Real.sqrt (c ^ 2 - (1 - θ))) * (c + Real.sqrt (c ^ 2 - (1 - θ))) = (1 - θ) := by
    have e : (c - Real.sqrt (c ^ 2 - (1 - θ))) * (c + Real.sqrt (c ^ 2 - (1 - θ)))
        = c ^ 2 - Real.sqrt (c ^ 2 - (1 - θ)) ^ 2 := by ring
    rw [e, hd2]
    ring
  field_simp
  linarith [hcd]

/-- **(B3)** Exact band width: `ν₊ - ν₋ = 2√(c²-(1-θ))/(1-θ)`. -/
theorem band_width {θ c : ℝ} (hθ : θ < 1) (hc : Real.sqrt (1 - θ) ≤ c) :
    (c + Real.sqrt (c ^ 2 - (1 - θ))) / (1 - θ)
        - (c - Real.sqrt (c ^ 2 - (1 - θ))) / (1 - θ)
      = 2 * Real.sqrt (c ^ 2 - (1 - θ)) / (1 - θ) := by
  have ha2 : (0:ℝ) < 1 - θ := by linarith
  have ha2ne : (1 - θ) ≠ 0 := ne_of_gt ha2
  field_simp
  ring

/-- The sublevel interval of an upward parabola in factored form: on `[lo,hi]` the product
`(x-lo)(x-hi)` is `≤ 0`, and outside it is `> 0`. -/
theorem mul_sub_nonpos_iff {lo hi x : ℝ} (h : lo ≤ hi) :
    (x - lo) * (x - hi) ≤ 0 ↔ lo ≤ x ∧ x ≤ hi := by
  constructor
  · intro hx
    constructor
    · by_contra h1
      have h1' : x < lo := not_le.mp h1
      have h2' : x < hi := lt_of_lt_of_le h1' h
      have hp : 0 < (x - lo) * (x - hi) :=
        mul_pos_of_neg_of_neg (sub_neg.mpr h1') (sub_neg.mpr h2')
      linarith only [hx, hp]
    · by_contra h2
      have h2' : hi < x := not_le.mp h2
      have hp : 0 < (x - lo) * (x - hi) :=
        mul_pos (sub_pos.mpr (lt_of_le_of_lt h h2')) (sub_pos.mpr h2')
      linarith only [hx, hp]
  · rintro ⟨h1, h2⟩
    exact mul_nonpos_of_nonneg_of_nonpos (sub_nonneg.mpr h1) (sub_nonpos.mpr h2)

/-- **(B1) The band is exactly `[ν₋,ν₊]`.**  For `θ < 1` and `c ≥ √(1-θ)` (the case in which the
band is non-empty), an arbitrary `ν > 0` certifies `c` iff it lies between the two roots
`ν± = (c ± √(c²-(1-θ)))/(1-θ)`. -/
theorem mem_band_iff {θ c ν : ℝ} (hθ : θ < 1) (hc : Real.sqrt (1 - θ) ≤ c) (hν : 0 < ν) :
    (1 - θ) * ν + 1 / ν ≤ 2 * c ↔
      (c - Real.sqrt (c ^ 2 - (1 - θ))) / (1 - θ) ≤ ν ∧
        ν ≤ (c + Real.sqrt (c ^ 2 - (1 - θ))) / (1 - θ) := by
  have ha2 : (0:ℝ) < 1 - θ := by linarith
  have ha2ne : (1 - θ) ≠ 0 := ne_of_gt ha2
  have hs0 : 0 ≤ Real.sqrt (1 - θ) := Real.sqrt_nonneg _
  have hs2 : Real.sqrt (1 - θ) ^ 2 = 1 - θ := Real.sq_sqrt ha2.le
  have hc0 : 0 ≤ c := le_trans hs0 hc
  have hd : 0 ≤ c ^ 2 - (1 - θ) := by
    have hp : Real.sqrt (1 - θ) * Real.sqrt (1 - θ) ≤ c * c := mul_le_mul hc hc hs0 hc0
    nlinarith [hp, hs2]
  have hd2 : Real.sqrt (c ^ 2 - (1 - θ)) ^ 2 = c ^ 2 - (1 - θ) := Real.sq_sqrt hd
  have hd0 : 0 ≤ Real.sqrt (c ^ 2 - (1 - θ)) := Real.sqrt_nonneg _
  set d := Real.sqrt (c ^ 2 - (1 - θ)) with hddef
  set lo := (c - d) / (1 - θ) with hlodef
  set hi := (c + d) / (1 - θ) with hidef
  have hsum : lo + hi = 2 * c / (1 - θ) := by
    rw [hlodef, hidef]; field_simp; ring
  have hcd : (c - d) * (c + d) = (1 - θ) := by
    have e : (c - d) * (c + d) = c ^ 2 - d ^ 2 := by ring
    rw [e, hddef, hd2]; ring
  have hprod : lo * hi = 1 / (1 - θ) := by
    rw [hlodef, hidef]
    field_simp
    linarith only [hcd]
  have hlohi : lo ≤ hi := by
    have e : hi - lo = 2 * d / (1 - θ) := by rw [hidef, hlodef]; field_simp; ring
    have h2 : 0 ≤ 2 * d / (1 - θ) := div_nonneg (by linarith only [hd0]) ha2.le
    have h3 : 0 ≤ hi - lo := by rw [e]; exact h2
    exact sub_nonneg.mp h3
  have hfac : ∀ x : ℝ, (1 - θ) * x ^ 2 - 2 * c * x + 1 = (1 - θ) * ((x - lo) * (x - hi)) := by
    intro x
    have e1 : (x - lo) * (x - hi) = x ^ 2 - (lo + hi) * x + lo * hi := by ring
    rw [e1, hsum, hprod]
    field_simp
  have hquad : (1 - θ) * ν ^ 2 - 2 * c * ν + 1 ≤ 0 ↔ lo ≤ ν ∧ ν ≤ hi := by
    rw [hfac ν]
    have h' : (1 - θ) * ((ν - lo) * (ν - hi)) ≤ 0 ↔ (ν - lo) * (ν - hi) ≤ 0 := by
      constructor
      · intro hh
        have h2 : (1 - θ) * ((ν - lo) * (ν - hi)) / (1 - θ) ≤ 0 :=
          div_nonpos_of_nonpos_of_nonneg hh ha2.le
        have e : (1 - θ) * ((ν - lo) * (ν - hi)) / (1 - θ) = (ν - lo) * (ν - hi) := by
          field_simp
        exact e ▸ h2
      · intro hh
        exact mul_nonpos_of_nonneg_of_nonpos ha2.le hh
    rw [h']
    exact mul_sub_nonpos_iff hlohi
  have hmul : ((1 - θ) * ν + 1 / ν ≤ 2 * c) ↔ ((1 - θ) * ν ^ 2 - 2 * c * ν + 1 ≤ 0) := by
    have hνne : ν ≠ 0 := ne_of_gt hν
    constructor
    · intro h
      have hm : ν * ((1 - θ) * ν + 1 / ν) ≤ ν * (2 * c) :=
        mul_le_mul_of_nonneg_left h hν.le
      have e : ν * ((1 - θ) * ν + 1 / ν) = (1 - θ) * ν ^ 2 + 1 := by field_simp
      rw [e] at hm
      linarith only [hm]
    · intro h
      have e : ν * ((1 - θ) * ν + 1 / ν - 2 * c) = (1 - θ) * ν ^ 2 - 2 * c * ν + 1 := by
        field_simp; ring
      have hm : ν * ((1 - θ) * ν + 1 / ν - 2 * c) ≤ 0 := by rw [e]; linarith only [h]
      have hdiv : ν * ((1 - θ) * ν + 1 / ν - 2 * c) / ν ≤ 0 :=
        div_nonpos_of_nonpos_of_nonneg hm hν.le
      have e2 : ν * ((1 - θ) * ν + 1 / ν - 2 * c) / ν = ((1 - θ) * ν + 1 / ν - 2 * c) := by
        field_simp
      linarith only [e2 ▸ hdiv]
  exact hmul.trans hquad

/-! ## §6 The campaign's concrete numbers, re-verified

All statements are exact rational inequalities (or the one exact square-root identity) at
`c_tgt = 9430339/10^7`, the COT26 record constant used by the campaign. -/

/-- The sharp constant at `θ₀ = 1/9`: `√(8/9) = 2√2/3 = 0.9428090415…`. -/
theorem sqrt_eight_ninths : Real.sqrt (8 / 9 : ℝ) = 2 * Real.sqrt 2 / 3 := by
  have h2 : Real.sqrt 2 ^ 2 = 2 := Real.sq_sqrt (by norm_num)
  have hr : (2 * Real.sqrt 2 / 3) ^ 2 = (8 / 9 : ℝ) := by
    rw [div_pow, mul_pow, h2]
    norm_num
  rw [← hr]
  exact Real.sqrt_sq (by positivity)

/-- `θ₀_min = 1 - c_tgt²` at `c_tgt = 0.9430339`. -/
theorem theta0_min_value :
    1 - (9430339 / 10000000 : ℝ) ^ 2 = 11068706345079 / 100000000000000 := by
  norm_num

/-- `θ₀ = 1/9` clears the threshold `1 - c_tgt²` by exactly `381642894289/(9·10^14)`:
the knife-edge of the `θ₀ = 1/9` band. -/
theorem theta0_ninth_margin :
    (1 / 9 : ℝ) - (1 - (9430339 / 10000000) ^ 2) = 381642894289 / 900000000000000 := by
  norm_num

/-- Hence a certifying band at `c_tgt` exists at `θ₀ = 1/9` (B0′). -/
theorem theta0_ninth_feasible :
    ∃ ν : ℝ, 0 < ν ∧ (1 - 1 / 9) * ν + 1 / ν ≤ 2 * (9430339 / 10000000) := by
  have h : (1 / 9 : ℝ) < 1 := by norm_num
  rw [band_nonempty_iff_theta h (by norm_num)]
  norm_num

/-- **Corrected band, `θ₀ = 1/9`** (the published upper endpoint `1.0841` overshoots; see
`published_upper_10841_fails`).  Every `ν ∈ [1.0378, 1.0840]` certifies `c ≤ c_tgt`. -/
theorem band_ninth {ν : ℝ} (h1 : (10378 / 10000 : ℝ) ≤ ν) (h2 : ν ≤ 10840 / 10000) :
    bandL (1 / 9) ν ≤ 9430339 / 10000000 :=
  band_of_endpoints_L (by norm_num) (by norm_num) (by norm_num) h1 h2 (by norm_num) (by norm_num)

/-- **Corrected band, `θ₀ = 0.12`** (published upper endpoint `1.1813` overshoots). -/
theorem band_twelve {ν : ℝ} (h1 : (9620 / 10000 : ℝ) ≤ ν) (h2 : ν ≤ 11812 / 10000) :
    bandL (12 / 100) ν ≤ 9430339 / 10000000 :=
  band_of_endpoints_L (by norm_num) (by norm_num) (by norm_num) h1 h2 (by norm_num) (by norm_num)

/-- **Corrected band, `θ₀ = 0.193`** (published upper endpoint `1.5241` overshoots). -/
theorem band_nineteen_three {ν : ℝ} (h1 : (8131 / 10000 : ℝ) ≤ ν) (h2 : ν ≤ 15240 / 10000) :
    bandL (193 / 1000) ν ≤ 9430339 / 10000000 :=
  band_of_endpoints_L (by norm_num) (by norm_num) (by norm_num) h1 h2 (by norm_num) (by norm_num)

/-- **Refutation**: the published upper endpoint `1.0841` at `θ₀ = 1/9` does *not* certify
`c_tgt`; it exceeds the true `ν₊ = 1.0840796…`. -/
theorem published_upper_10841_fails :
    9430339 / 10000000 < bandL (1 / 9) (10841 / 10000) := by
  unfold bandL
  norm_num

/-- **Refutation**: the published upper endpoint `1.1813` at `θ₀ = 0.12`. -/
theorem published_upper_11813_fails :
    9430339 / 10000000 < bandL (12 / 100) (11813 / 10000) := by
  unfold bandL
  norm_num

/-- **Refutation**: the published upper endpoint `1.5241` at `θ₀ = 0.193`. -/
theorem published_upper_15241_fails :
    9430339 / 10000000 < bandL (193 / 1000) (15241 / 10000) := by
  unfold bandL
  norm_num

/-- The published *lower* endpoints pass (they are rounded inward), `θ₀ = 1/9`. -/
theorem published_lower_10378_ok : bandL (1 / 9) (10378 / 10000) ≤ 9430339 / 10000000 := by
  unfold bandL
  norm_num

/-- The published *lower* endpoints pass, `θ₀ = 0.12`. -/
theorem published_lower_9620_ok : bandL (12 / 100) (9620 / 10000) ≤ 9430339 / 10000000 := by
  unfold bandL
  norm_num

/-- The published *lower* endpoints pass, `θ₀ = 0.193`. -/
theorem published_lower_8131_ok : bandL (193 / 1000) (8131 / 10000) ≤ 9430339 / 10000000 := by
  unfold bandL
  norm_num

/-- The "contains `ν = 1`" column, row `θ₀ = 1/9`: `bandL = 17/18 > c_tgt`. -/
theorem one_ninth_not_mem : ¬ (bandL (1 / 9) 1 ≤ 9430339 / 10000000) := by
  unfold bandL
  norm_num

/-- The "contains `ν = 1`" column, row `θ₀ = 0.12`: `bandL = 47/50 ≤ c_tgt`. -/
theorem one_twelve_mem : bandL (12 / 100) 1 ≤ 9430339 / 10000000 := by
  unfold bandL
  norm_num

/-- The "contains `ν = 1`" column, row `θ₀ = 0.193`: `bandL = 1807/2000 ≤ c_tgt`. -/
theorem one_nineteen_three_mem : bandL (193 / 1000) 1 ≤ 9430339 / 10000000 := by
  unfold bandL
  norm_num

/-- **Refutation, raw form**: the published upper endpoint `1.0841` at `θ₀ = 1/9` fails the
certifying inequality `(1-θ)ν + 1/ν ≤ 2c` (this is the form the S4 coefficient is written in). -/
theorem published_upper_10841_fails_raw :
    2 * (9430339 / 10000000) < (1 - 1 / 9) * (10841 / 10000) + 1 / (10841 / 10000) := by
  norm_num

/-- **Refutation, raw form**: the published upper endpoint `1.1813` at `θ₀ = 0.12`. -/
theorem published_upper_11813_fails_raw :
    2 * (9430339 / 10000000) < (1 - 12 / 100) * (11813 / 10000) + 1 / (11813 / 10000) := by
  norm_num

/-- **Refutation, raw form**: the published upper endpoint `1.5241` at `θ₀ = 0.193`. -/
theorem published_upper_15241_fails_raw :
    2 * (9430339 / 10000000) < (1 - 193 / 1000) * (15241 / 10000) + 1 / (15241 / 10000) := by
  norm_num

/-! ## §7 Axioms -/

#print axioms Erdos30.Bands.two_sqrt_le
#print axioms Erdos30.Bands.two_sqrt_le_eq
#print axioms Erdos30.Bands.excess_eq_t
#print axioms Erdos30.Bands.bandL_at_minimiser
#print axioms Erdos30.Bands.quad_nonpos_between
#print axioms Erdos30.Bands.band_of_endpoints_L
#print axioms Erdos30.Bands.band_nonempty_iff_theta
#print axioms Erdos30.Bands.band_endpoints_mul
#print axioms Erdos30.Bands.sqrt_eight_ninths
#print axioms Erdos30.Bands.band_ninth
#print axioms Erdos30.Bands.band_twelve
#print axioms Erdos30.Bands.band_nineteen_three
#print axioms Erdos30.Bands.published_upper_10841_fails
#print axioms Erdos30.Bands.mem_band_iff
#print axioms Erdos30.Bands.band_width
#print axioms Erdos30.Bands.published_upper_10841_fails_raw
#print axioms Erdos30.Bands.theta0_ninth_feasible

end

end Erdos30.Bands
