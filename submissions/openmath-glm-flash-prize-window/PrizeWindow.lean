-- SCRIPT: PrizeWindow.lean -- the Erdős #30 prize window is an exact rounding condition (LB2, swarm smxde2z05).
/-
# The prize window of the distance-sum problem: exactness, uniqueness, rounding

Let `N ≥ 1` (a span/window length; in the census `N = span + 1`) and `u ≥ 1` (the
distance-sum parameter).  The *prize window* is the pair of integer inequalities

    (8u² − 8u + 2)² ≤ 81·N³ < (8u² + 8u + 2)².

This module formalises, for every `N ≥ 1`:

* `lo_eq`, `hi_eq` — the two walls are `4(2u−1)⁴` and `4(2u+1)⁴`;
* `prize_window` — there is **exactly one** `u ≥ 1` in the window (the refereed
  statement, verbatim);
* `prize_window_iff_round` — that condition is *equivalent* to
  `u − ½ ≤ (3/√8)·N^{3/4} < u + ½`, so the window value is the rounding of
  `(3/√8)N^{3/4}`;
* `no_tie` — `81N³ = 4m⁴` is impossible for `m` odd, so `N` never sits on a wall;
* `round_exists_unique` — consequently **every** rounding convention (half-up,
  half-down, half-even, …) agrees: there is exactly one integer within `½` of
  `(3/√8)N^{3/4}`;
* `prizeU_floor` — that integer is `⌊(3/√8)N^{3/4} + ½⌋` (round half up);
* `census_u*` — instantiations on the recorded census windows
  `u = 16, 19, 22, 28, 32` and on the committed cross-check `u = 131` at `N = 612`.

Refereed sources: `submissions/openmath-coordinator-window-ledger-review/
DISTSUM_FULL_STACK_SCAN.md` (UPDATE 4: "the prize window is an exact integer
condition, not an approximation … ties are impossible (they would force
`3·v₂(N) = 2`), so every rounding convention agrees") and
`submissions/openmath-coordinator-window-ledger-review/negative-controls/README.md`
("the prize window `u` is decided by the exact integer inequality
`(8u^2-8u+2)^2 <= 81*N^3 < (8u^2+8u+2)^2`, `N = s+1` (equivalently
`u-1/2 <= (3/sqrt8)N^(3/4) < u+1/2`; ties impossible, all rounding conventions
agree)").

Statement fidelity: nothing is weakened or strengthened — the wall inequalities
are the literal `ℕ` inequalities of the source; `x N` is literally
`(3/√8)·N^{3/4}`; the rounding statements are the half-open interval
`[u−½, u+½)` together with the strict `|x−u| < ½` form (equivalent because of the
tie obstruction, which is proved, not assumed).
-/
import Mathlib

set_option maxHeartbeats 1000000

namespace Erdos30PrizeWindow

/-! ## 1. The walls and the window predicate -/

/-- The lower prize wall `(8u^2 - 8u + 2)^2`. -/
def lo (u : ℕ) : ℕ := (8 * u ^ 2 - 8 * u + 2) ^ 2

/-- The upper prize wall `(8u^2 + 8u + 2)^2`. -/
def hi (u : ℕ) : ℕ := (8 * u ^ 2 + 8 * u + 2) ^ 2

/-- `u` lies in the prize window at `N`: `lo u ≤ 81N³ < hi u`. -/
def InWindow (N u : ℕ) : Prop := lo u ≤ 81 * N ^ 3 ∧ 81 * N ^ 3 < hi u

instance decidableInWindow (N u : ℕ) : Decidable (InWindow N u) := by
  unfold InWindow lo hi
  infer_instance

/-- The lower wall as an exact fourth power: `(8u² − 8u + 2)² = 4(2u−1)⁴`. -/
theorem lo_eq (u : ℕ) (hu : 1 ≤ u) : lo u = 4 * (2 * u - 1) ^ 4 := by
  obtain ⟨v, rfl⟩ : ∃ v, u = v + 1 := ⟨u - 1, by omega⟩
  have h2 : 2 * (v + 1) - 1 = 2 * v + 1 := by omega
  have e1 : (2 * v + 1) ^ 2 = 4 * v ^ 2 + 4 * v + 1 := by ring
  have e2 : 8 * (v + 1) ^ 2 = 8 * v ^ 2 + 16 * v + 8 := by ring
  have e3 : 8 * (v + 1) = 8 * v + 8 := by ring
  have key : 8 * (v + 1) ^ 2 - 8 * (v + 1) + 2 = 2 * (2 * v + 1) ^ 2 := by
    rw [e1, e2, e3]
    omega
  simp only [lo]
  rw [h2, key]
  ring

/-- The upper wall as an exact fourth power: `(8u² + 8u + 2)² = 4(2u+1)⁴`. -/
theorem hi_eq (u : ℕ) : hi u = 4 * (2 * u + 1) ^ 4 := by
  have key : 8 * u ^ 2 + 8 * u + 2 = 2 * (2 * u + 1) ^ 2 := by ring
  simp only [hi]
  rw [key]
  ring

/-- The window as a pair of fourth-power inequalities. -/
theorem inWindow_iff (N u : ℕ) (hu : 1 ≤ u) :
    InWindow N u ↔ 4 * (2 * u - 1) ^ 4 ≤ 81 * N ^ 3 ∧ 81 * N ^ 3 < 4 * (2 * u + 1) ^ 4 := by
  simp only [InWindow]
  rw [lo_eq u hu, hi_eq]

/-! ## 2. Existence and uniqueness of the window value -/

/-- **There is a value in the window.** -/
theorem window_exists (N : ℕ) (hN : 1 ≤ N) : ∃ u : ℕ, 1 ≤ u ∧ InWindow N u := by
  have hQ : ∃ u : ℕ, 81 * N ^ 3 < 4 * (2 * u + 1) ^ 4 := by
    refine ⟨81 * N ^ 3, ?_⟩
    have h1 : 2 * (81 * N ^ 3) + 1 ≤ (2 * (81 * N ^ 3) + 1) ^ 4 :=
      Nat.le_self_pow (by norm_num) _
    have h2 : 4 * (2 * (81 * N ^ 3) + 1) ≤ 4 * (2 * (81 * N ^ 3) + 1) ^ 4 :=
      Nat.mul_le_mul_left 4 h1
    omega
  set u := Nat.find hQ with hu_def
  have hupper : 81 * N ^ 3 < 4 * (2 * u + 1) ^ 4 := by rw [hu_def]; exact Nat.find_spec hQ
  have hu_pos : 1 ≤ u := by
    rcases Nat.eq_zero_or_pos u with h | h
    · exfalso
      have h4 : 4 * (2 * u + 1) ^ 4 = 4 := by rw [h]; norm_num
      rw [h4] at hupper
      have hN3 : 1 ≤ N ^ 3 := one_le_pow₀ hN
      have h81 : 81 ≤ 81 * N ^ 3 := by simpa using Nat.mul_le_mul_left 81 hN3
      omega
    · exact h
  have hlow : 4 * (2 * u - 1) ^ 4 ≤ 81 * N ^ 3 := by
    have hnot : ¬ (81 * N ^ 3 < 4 * (2 * (u - 1) + 1) ^ 4) := by
      rw [hu_def]
      exact Nat.find_min hQ (by omega)
    have heq : 2 * (u - 1) + 1 = 2 * u - 1 := by omega
    rw [heq] at hnot
    omega
  exact ⟨u, hu_pos, (inWindow_iff N u hu_pos).mpr ⟨hlow, hupper⟩⟩

/-- **The window value is unique** (the half-open windows tile `[4, ∞)`). -/
theorem window_le_of_le {N u v : ℕ} (hu : 1 ≤ u) (hv : 1 ≤ v) (huv : u ≤ v)
    (hu' : InWindow N u) (hv' : InWindow N v) : u = v := by
  rcases lt_or_eq_of_le huv with h | h
  · exfalso
    have h1 : 81 * N ^ 3 < 4 * (2 * u + 1) ^ 4 := ((inWindow_iff N u hu).mp hu').2
    have h2 : 4 * (2 * v - 1) ^ 4 ≤ 81 * N ^ 3 := ((inWindow_iff N v hv).mp hv').1
    have h3 : 2 * u + 1 ≤ 2 * v - 1 := by omega
    have h4 : (2 * u + 1) ^ 4 ≤ (2 * v - 1) ^ 4 := Nat.pow_le_pow_left h3 4
    have h5 : 4 * (2 * u + 1) ^ 4 ≤ 4 * (2 * v - 1) ^ 4 := Nat.mul_le_mul_left 4 h4
    omega
  · exact h

theorem window_unique {N u v : ℕ} (hu : 1 ≤ u) (hv : 1 ≤ v)
    (hu' : InWindow N u) (hv' : InWindow N v) : u = v := by
  rcases le_total u v with h | h
  · exact window_le_of_le hu hv h hu' hv'
  · exact (window_le_of_le hv hu h hv' hu').symm

theorem window_exists_unique (N : ℕ) (hN : 1 ≤ N) : ∃! u : ℕ, 1 ≤ u ∧ InWindow N u := by
  obtain ⟨u, hu⟩ := window_exists N hN
  exact ⟨u, hu, fun v hv => window_unique hv.1 hu.1 hv.2 hu.2⟩

/-! ## 3. Ties are impossible (the `3·v₂(N) = 2` obstruction, elementarily)

`81N³ = 4m⁴` with `m = 2u±1` odd would force `3·v₂(N) = 2`: the 2-adic exponent of
`81N³` is `3·v₂(N)`, that of `4m⁴` is `2`.  Below, the same argument is carried out
without p-adic valuations: `4 ∣ 81N³` forces `2 ∣ N`, and dividing the equation by
`4` then reads `162·(N/2)³ = m⁴`, an even number equal to an odd fourth power. -/

/-- **No tie at a wall.**  For `m` odd, `81N³ = 4m⁴` has no solution with `N ≥ 1`. -/
theorem no_tie (N m : ℕ) (hN : 1 ≤ N) (hm : Odd m) : 81 * N ^ 3 ≠ 4 * m ^ 4 := by
  intro h
  have h4 : 4 ∣ 81 * N ^ 3 := by
    rw [h]
    exact ⟨m ^ 4, by ring⟩
  have hcop : Nat.Coprime 4 81 := by norm_num
  have h4N : 4 ∣ N ^ 3 := hcop.dvd_of_dvd_mul_left h4
  have h2N3 : 2 ∣ N ^ 3 := dvd_trans (by norm_num : (2 : ℕ) ∣ 4) h4N
  have h2N : 2 ∣ N := Nat.Prime.dvd_of_dvd_pow (by norm_num) h2N3
  obtain ⟨N', rfl⟩ := h2N
  have h648 : 648 * N' ^ 3 = 4 * m ^ 4 := by
    have e : (2 * N') ^ 3 = 8 * N' ^ 3 := by ring
    rw [e] at h
    have e2 : 81 * (8 * N' ^ 3) = 648 * N' ^ 3 := by ring
    rw [e2] at h
    exact h
  have h162 : 162 * N' ^ 3 = m ^ 4 := by
    have e : 648 * N' ^ 3 = 4 * (162 * N' ^ 3) := by ring
    rw [e] at h648
    exact Nat.mul_left_cancel (by norm_num) h648
  have h2m4 : 2 ∣ m ^ 4 := by
    rw [← h162]
    exact ⟨81 * N' ^ 3, by ring⟩
  have h2m : 2 ∣ m := Nat.Prime.dvd_of_dvd_pow (by norm_num) h2m4
  exact (Nat.not_even_iff_odd.mpr hm) (even_iff_two_dvd.mpr h2m)

theorem odd_two_mul_sub_one (u : ℕ) (hu : 1 ≤ u) : Odd (2 * u - 1) :=
  ⟨u - 1, by omega⟩

theorem odd_two_mul_add_one (u : ℕ) : Odd (2 * u + 1) :=
  ⟨u, by ring⟩

theorem no_tie_lower (N u : ℕ) (hN : 1 ≤ N) (hu : 1 ≤ u) :
    81 * N ^ 3 ≠ 4 * (2 * u - 1) ^ 4 :=
  no_tie N (2 * u - 1) hN (odd_two_mul_sub_one u hu)

theorem no_tie_upper (N u : ℕ) (hN : 1 ≤ N) :
    81 * N ^ 3 ≠ 4 * (2 * u + 1) ^ 4 :=
  no_tie N (2 * u + 1) hN (odd_two_mul_add_one u)

/-! ## 4. The real quantity `(3/√8)·N^{3/4}` and its fourth power -/

/-- `(3/√8)·N^{3/4}`, the real quantity whose rounding is the prize-window value. -/
noncomputable def x (N : ℕ) : ℝ := (3 / Real.sqrt 8) * (N : ℝ) ^ (3 / 4 : ℝ)

theorem sqrt8_pos : (0 : ℝ) < Real.sqrt 8 := Real.sqrt_pos.mpr (by norm_num)

theorem x_nonneg (N : ℕ) : 0 ≤ x N := by
  have h8 : (0 : ℝ) ≤ 3 / Real.sqrt 8 := div_nonneg (by norm_num) (le_of_lt sqrt8_pos)
  have hN : (0 : ℝ) ≤ (N : ℝ) := Nat.cast_nonneg N
  exact mul_nonneg h8 (Real.rpow_nonneg hN (3 / 4))

theorem sqrt8_fourth : Real.sqrt 8 ^ 4 = 64 := by
  have h : Real.sqrt 8 ^ 2 = 8 := Real.sq_sqrt (by norm_num)
  nlinarith [Real.sqrt_nonneg 8]

theorem rpow_three_quarters_fourth (N : ℕ) :
    ((N : ℝ) ^ (3 / 4 : ℝ)) ^ 4 = (N : ℝ) ^ 3 := by
  have h : ((N : ℝ) ^ (3 / 4 : ℝ)) ^ ((4 : ℕ) : ℝ) = (N : ℝ) ^ ((3 : ℕ) : ℝ) := by
    rw [← Real.rpow_mul (Nat.cast_nonneg N) (3 / 4 : ℝ) ((4 : ℕ) : ℝ)]
    norm_num
  simpa only [Real.rpow_natCast] using h

/-- `((3/√8)N^{3/4})⁴ = 81N³/64`. -/
theorem x_fourth (N : ℕ) : x N ^ 4 = 81 * (N : ℝ) ^ 3 / 64 := by
  have h4 : ((N : ℝ) ^ (3 / 4 : ℝ)) ^ 4 = (N : ℝ) ^ 3 := rpow_three_quarters_fourth N
  simp only [x]
  rw [mul_pow, div_pow, sqrt8_fourth, h4]
  norm_num
  ring

/-! ## 5. The window is exactly the rounding interval `[u − ½, u + ½)` -/

theorem inWindow_iff_round (N u : ℕ) (hu : 1 ≤ u) :
    InWindow N u ↔ ((u : ℝ) - 1 / 2 ≤ x N ∧ x N < (u : ℝ) + 1 / 2) := by
  have hcast1 : ((4 * (2 * u - 1) ^ 4 : ℕ) : ℝ) = 4 * (2 * (u : ℝ) - 1) ^ 4 := by
    have h2u : 1 ≤ 2 * u := by omega
    push_cast [Nat.cast_sub h2u]
    ring
  have hcast2 : ((81 * N ^ 3 : ℕ) : ℝ) = 81 * (N : ℝ) ^ 3 := by
    push_cast
    ring
  have hcast3 : ((4 * (2 * u + 1) ^ 4 : ℕ) : ℝ) = 4 * (2 * (u : ℝ) + 1) ^ 4 := by
    push_cast
    ring
  have hiff1 : (4 * (2 * u - 1) ^ 4 ≤ 81 * N ^ 3) ↔
      4 * (2 * (u : ℝ) - 1) ^ 4 ≤ 81 * (N : ℝ) ^ 3 := by
    rw [← hcast1, ← hcast2, Nat.cast_le]
  have hiff2 : (81 * N ^ 3 < 4 * (2 * u + 1) ^ 4) ↔
      81 * (N : ℝ) ^ 3 < 4 * (2 * (u : ℝ) + 1) ^ 4 := by
    rw [← hcast3, ← hcast2, Nat.cast_lt]
  have huR : (1 : ℝ) ≤ (u : ℝ) := by exact_mod_cast hu
  have hA : 0 ≤ (2 * (u : ℝ) - 1) / 2 := by linarith
  have hB : 0 ≤ (2 * (u : ℝ) + 1) / 2 := by linarith
  have hx : 0 ≤ x N := x_nonneg N
  have k1 : ((2 * (u : ℝ) - 1) / 2) ^ 4 ≤ x N ^ 4 ↔
      4 * (2 * (u : ℝ) - 1) ^ 4 ≤ 81 * (N : ℝ) ^ 3 := by
    rw [x_fourth]
    constructor <;> intro hh <;> nlinarith
  have k2 : x N ^ 4 < ((2 * (u : ℝ) + 1) / 2) ^ 4 ↔
      81 * (N : ℝ) ^ 3 < 4 * (2 * (u : ℝ) + 1) ^ 4 := by
    rw [x_fourth]
    constructor <;> intro hh <;> nlinarith
  have e1 : (u : ℝ) - 1 / 2 = (2 * (u : ℝ) - 1) / 2 := by ring
  have e2 : (u : ℝ) + 1 / 2 = (2 * (u : ℝ) + 1) / 2 := by ring
  rw [inWindow_iff N u hu, hiff1, hiff2, e1, e2]
  constructor
  · rintro ⟨h1, h2⟩
    exact ⟨(pow_le_pow_iff_left₀ (n := 4) hA hx (by norm_num)).mp (k1.mpr h1),
      (pow_lt_pow_iff_left₀ (n := 4) hx hB (by norm_num)).mp (k2.mpr h2)⟩
  · rintro ⟨h1, h2⟩
    exact ⟨k1.mp ((pow_le_pow_iff_left₀ (n := 4) hA hx (by norm_num)).mpr h1),
      k2.mp ((pow_lt_pow_iff_left₀ (n := 4) hx hB (by norm_num)).mpr h2)⟩

/-- **Ties in the real quantity are impossible**: `(3/√8)N^{3/4} ≠ u ± ½`. -/
theorem no_half (N u : ℕ) (hN : 1 ≤ N) (hu : 1 ≤ u) :
    x N ≠ (u : ℝ) - 1 / 2 ∧ x N ≠ (u : ℝ) + 1 / 2 := by
  have hcast1 : ((4 * (2 * u - 1) ^ 4 : ℕ) : ℝ) = 4 * (2 * (u : ℝ) - 1) ^ 4 := by
    have h2u : 1 ≤ 2 * u := by omega
    push_cast [Nat.cast_sub h2u]
    ring
  have hcast2 : ((4 * (2 * u + 1) ^ 4 : ℕ) : ℝ) = 4 * (2 * (u : ℝ) + 1) ^ 4 := by
    push_cast
    ring
  have hcast3 : ((81 * N ^ 3 : ℕ) : ℝ) = 81 * (N : ℝ) ^ 3 := by
    push_cast
    ring
  constructor
  · intro h
    have hx : ((2 * (u : ℝ) - 1) / 2) ^ 4 = x N ^ 4 := by rw [h]; ring
    rw [x_fourth] at hx
    have hreal : (4 : ℝ) * (2 * (u : ℝ) - 1) ^ 4 = 81 * (N : ℝ) ^ 3 := by nlinarith
    exact no_tie_lower N u hN hu
      (Nat.cast_injective (R := ℝ) (by rw [hcast1, hcast3]; exact hreal.symm))
  · intro h
    have hx : ((2 * (u : ℝ) + 1) / 2) ^ 4 = x N ^ 4 := by rw [h]; ring
    rw [x_fourth] at hx
    have hreal : (4 : ℝ) * (2 * (u : ℝ) + 1) ^ 4 = 81 * (N : ℝ) ^ 3 := by nlinarith
    exact no_tie_upper N u hN
      (Nat.cast_injective (R := ℝ) (by rw [hcast2, hcast3]; exact hreal.symm))

/-! ## 6. The window value as a function, and round half up -/

/-- The window exists at every nonzero length (helper for the definition below). -/
theorem exists_window_of_ne_zero {N : ℕ} (h : N ≠ 0) : ∃ u : ℕ, 1 ≤ u ∧ InWindow N u :=
  window_exists N (Nat.pos_of_ne_zero h)

/-- The prize-window value at `N`: the unique `u ≥ 1` with `lo u ≤ 81N³ < hi u`
(junk value `0` only at `N = 0`, where `81N³ < 4 = lo 1` and the window is empty). -/
noncomputable def prizeU (N : ℕ) : ℕ :=
  if h : N = 0 then 0 else Nat.find (exists_window_of_ne_zero h)

theorem prizeU_spec (N : ℕ) (hN : 1 ≤ N) : 1 ≤ prizeU N ∧ InWindow N (prizeU N) := by
  have h0 : N ≠ 0 := by omega
  unfold prizeU
  split_ifs with h
  · omega
  · exact Nat.find_spec (exists_window_of_ne_zero h)

theorem prizeU_eq {N u : ℕ} (hN : 1 ≤ N) (hu : 1 ≤ u) (h : InWindow N u) :
    prizeU N = u :=
  window_unique (prizeU_spec N hN).1 hu (prizeU_spec N hN).2 h

/-- `prizeU N − ½ ≤ (3/√8)N^{3/4} < prizeU N + ½`. -/
theorem prizeU_round (N : ℕ) (hN : 1 ≤ N) :
    ((prizeU N : ℝ) - 1 / 2 ≤ x N ∧ x N < (prizeU N : ℝ) + 1 / 2) :=
  (inWindow_iff_round N (prizeU N) (prizeU_spec N hN).1).mp (prizeU_spec N hN).2

/-- `|(3/√8)N^{3/4} − prizeU N| < ½`. -/
theorem prizeU_strict (N : ℕ) (hN : 1 ≤ N) : |x N - (prizeU N : ℝ)| < 1 / 2 := by
  have h := prizeU_round N hN
  have hne := no_half N (prizeU N) hN (prizeU_spec N hN).1
  have h1 : (prizeU N : ℝ) - 1 / 2 < x N := lt_of_le_of_ne h.1 (Ne.symm hne.1)
  rw [abs_sub_lt_iff]
  constructor <;> linarith [h1, h.2]

/-- **Round half up**: `prizeU N = ⌊(3/√8)N^{3/4} + ½⌋`. -/
theorem prizeU_floor (N : ℕ) (hN : 1 ≤ N) : ⌊x N + 1 / 2⌋ = (prizeU N : ℤ) := by
  rw [Int.floor_eq_iff]
  have h := prizeU_round N hN
  constructor <;> push_cast <;> linarith [h.1, h.2]

/-- The half-open rounding statement: exactly one integer `u` with
`u − ½ ≤ (3/√8)N^{3/4} < u + ½`. -/
theorem round_halfopen (N : ℕ) (hN : 1 ≤ N) :
    ∃! u : ℤ, ((u : ℝ) - 1 / 2 ≤ x N ∧ x N < (u : ℝ) + 1 / 2) := by
  refine ⟨(prizeU N : ℤ), ?_, ?_⟩
  · have h := prizeU_round N hN
    constructor <;> push_cast <;> linarith [h.1, h.2]
  · intro v hv
    have hvfloor : ⌊x N + 1 / 2⌋ = v := by
      rw [Int.floor_eq_iff]
      constructor <;> linarith [hv.1, hv.2]
    have hufloor : ⌊x N + 1 / 2⌋ = (prizeU N : ℤ) := prizeU_floor N hN
    omega

/-- Any rounding convention gives the same integer: ties being impossible, exactly
one integer lies within `½` of `(3/√8)N^{3/4}`. -/
theorem round_exists_unique (N : ℕ) (hN : 1 ≤ N) : ∃! u : ℤ, |x N - (u : ℝ)| < 1 / 2 := by
  refine ⟨(prizeU N : ℤ), ?_, ?_⟩
  · push_cast
    exact prizeU_strict N hN
  · intro v hv
    have h := round_halfopen N hN
    obtain ⟨u₀, _, huniq⟩ := h
    rw [abs_sub_lt_iff] at hv
    have hv' : ((v : ℝ) - 1 / 2 ≤ x N ∧ x N < (v : ℝ) + 1 / 2) := by
      constructor <;> linarith [hv.1, hv.2]
    have hv_eq : v = u₀ := huniq v hv'
    have hu_eq : (prizeU N : ℤ) = u₀ := huniq (prizeU N : ℤ) (by
      have hp := prizeU_round N hN
      constructor <;> push_cast <;> linarith [hp.1, hp.2])
    omega

/-! ## 7. The refereed statements, verbatim -/

/-- **The prize window.**  For every `N ≥ 1` there is exactly one `u ≥ 1` with
`(8u²−8u+2)² ≤ 81N³ < (8u²+8u+2)²`. -/
theorem prize_window (N : ℕ) (hN : 1 ≤ N) :
    ∃! u : ℕ, 1 ≤ u ∧ (8 * u ^ 2 - 8 * u + 2) ^ 2 ≤ 81 * N ^ 3
      ∧ 81 * N ^ 3 < (8 * u ^ 2 + 8 * u + 2) ^ 2 := by
  simpa only [InWindow, lo, hi] using window_exists_unique N hN

/-- **The window is the rounding interval**: for `u ≥ 1`,
`(8u²−8u+2)² ≤ 81N³ < (8u²+8u+2)²` iff `u − ½ ≤ (3/√8)N^{3/4} < u + ½`. -/
theorem prize_window_iff_round (N u : ℕ) (hu : 1 ≤ u) :
    ((8 * u ^ 2 - 8 * u + 2) ^ 2 ≤ 81 * N ^ 3
        ∧ 81 * N ^ 3 < (8 * u ^ 2 + 8 * u + 2) ^ 2)
      ↔ ((u : ℝ) - 1 / 2 ≤ x N ∧ x N < (u : ℝ) + 1 / 2) := by
  have h := inWindow_iff_round N u hu
  simpa only [InWindow, lo, hi] using h

/-- **All rounding conventions agree** with the window inequality, at every `N ≥ 1`:
there is exactly one integer within `½` of `(3/√8)N^{3/4}`, and it is the window
value. -/
theorem prize_window_round (N : ℕ) (hN : 1 ≤ N) :
    ∃! u : ℤ, |x N - (u : ℝ)| < 1 / 2 :=
  round_exists_unique N hN

/-- **The prize-window theorem in one statement (the refereed form).**  For every
`N ≥ 1` there is a `u ≥ 1` with `(8u²−8u+2)² ≤ 81N³ < (8u²+8u+2)²`, this `u` is
`⌊(3/√8)N^{3/4} + ½⌋` (round half up) and satisfies `u − ½ ≤ (3/√8)N^{3/4} < u + ½`,
it is the only integer within `½` of `(3/√8)N^{3/4}`, and it is the only `v ≥ 1`
in the window. -/
theorem prize_window_main (N : ℕ) (hN : 1 ≤ N) :
    ∃ u : ℕ, 1 ≤ u
      ∧ (8 * u ^ 2 - 8 * u + 2) ^ 2 ≤ 81 * N ^ 3
      ∧ 81 * N ^ 3 < (8 * u ^ 2 + 8 * u + 2) ^ 2
      ∧ ⌊x N + 1 / 2⌋ = (u : ℤ)
      ∧ ((u : ℝ) - 1 / 2 ≤ x N ∧ x N < (u : ℝ) + 1 / 2)
      ∧ (∀ v : ℤ, |x N - (v : ℝ)| < 1 / 2 → v = (u : ℤ))
      ∧ (∀ v : ℕ, 1 ≤ v → InWindow N v → v = u) := by
  have hs := prizeU_spec N hN
  have hwin : (8 * (prizeU N) ^ 2 - 8 * (prizeU N) + 2) ^ 2 ≤ 81 * N ^ 3
      ∧ 81 * N ^ 3 < (8 * (prizeU N) ^ 2 + 8 * (prizeU N) + 2) ^ 2 := by
    simpa only [InWindow, lo, hi] using hs.2
  refine ⟨prizeU N, hs.1, hwin.1, hwin.2, prizeU_floor N hN, prizeU_round N hN, ?_, ?_⟩
  · intro v hv
    have hpu : (fun u : ℤ => |x N - (u : ℝ)| < 1 / 2) (prizeU N) := by
      push_cast
      exact prizeU_strict N hN
    exact ExistsUnique.unique (round_exists_unique N hN) hv hpu
  · intro v hv hwinv
    exact (prizeU_eq (N := N) (u := v) hN hv hwinv).symm

/-! ## 8. Instantiations on the recorded census windows

The census (`negative-controls/README.md`, moving-window convention `N = span + 1`)
uses the window value at each span.  Each recorded value below is pinned by
`prizeU_eq` on the literal integer inequality, with `decide` checking the inequality. -/

/-- `u = 16` at spans 35–37 (and the neighbours `u = 15` at `N = 35`, `u = 17` at `N = 39`). -/
theorem census_u16 :
    prizeU 35 = 15 ∧ prizeU 36 = 16 ∧ prizeU 37 = 16 ∧ prizeU 38 = 16 ∧ prizeU 39 = 17 := by
  refine ⟨?_, ?_, ?_, ?_, ?_⟩
  · exact prizeU_eq (N := 35) (u := 15) (by norm_num) (by norm_num) (by decide)
  · exact prizeU_eq (N := 36) (u := 16) (by norm_num) (by norm_num) (by decide)
  · exact prizeU_eq (N := 37) (u := 16) (by norm_num) (by norm_num) (by decide)
  · exact prizeU_eq (N := 38) (u := 16) (by norm_num) (by norm_num) (by decide)
  · exact prizeU_eq (N := 39) (u := 17) (by norm_num) (by norm_num) (by decide)

/-- `u = 19` at spans 45–47 (neighbours `u = 18` at `N = 45`, `u = 20` at `N = 49`). -/
theorem census_u19 :
    prizeU 45 = 18 ∧ prizeU 46 = 19 ∧ prizeU 47 = 19 ∧ prizeU 48 = 19 ∧ prizeU 49 = 20 := by
  refine ⟨?_, ?_, ?_, ?_, ?_⟩
  · exact prizeU_eq (N := 45) (u := 18) (by norm_num) (by norm_num) (by decide)
  · exact prizeU_eq (N := 46) (u := 19) (by norm_num) (by norm_num) (by decide)
  · exact prizeU_eq (N := 47) (u := 19) (by norm_num) (by norm_num) (by decide)
  · exact prizeU_eq (N := 48) (u := 19) (by norm_num) (by norm_num) (by decide)
  · exact prizeU_eq (N := 49) (u := 20) (by norm_num) (by norm_num) (by decide)

/-- `u = 22` at spans 55–57 (neighbours `u = 21` at `N = 55`, `u = 23` at `N = 59`). -/
theorem census_u22 :
    prizeU 55 = 21 ∧ prizeU 56 = 22 ∧ prizeU 57 = 22 ∧ prizeU 58 = 22 ∧ prizeU 59 = 23 := by
  refine ⟨?_, ?_, ?_, ?_, ?_⟩
  · exact prizeU_eq (N := 55) (u := 21) (by norm_num) (by norm_num) (by decide)
  · exact prizeU_eq (N := 56) (u := 22) (by norm_num) (by norm_num) (by decide)
  · exact prizeU_eq (N := 57) (u := 22) (by norm_num) (by norm_num) (by decide)
  · exact prizeU_eq (N := 58) (u := 22) (by norm_num) (by norm_num) (by decide)
  · exact prizeU_eq (N := 59) (u := 23) (by norm_num) (by norm_num) (by decide)

/-- `u = 28` at spans 76–79 (neighbours `u = 27` at `N = 76`, `u = 29` at `N = 81`). -/
theorem census_u28 :
    prizeU 76 = 27 ∧ prizeU 77 = 28 ∧ prizeU 78 = 28 ∧ prizeU 79 = 28 ∧ prizeU 80 = 28 ∧ prizeU 81 = 29 := by
  refine ⟨?_, ?_, ?_, ?_, ?_, ?_⟩
  · exact prizeU_eq (N := 76) (u := 27) (by norm_num) (by norm_num) (by decide)
  · exact prizeU_eq (N := 77) (u := 28) (by norm_num) (by norm_num) (by decide)
  · exact prizeU_eq (N := 78) (u := 28) (by norm_num) (by norm_num) (by decide)
  · exact prizeU_eq (N := 79) (u := 28) (by norm_num) (by norm_num) (by decide)
  · exact prizeU_eq (N := 80) (u := 28) (by norm_num) (by norm_num) (by decide)
  · exact prizeU_eq (N := 81) (u := 29) (by norm_num) (by norm_num) (by decide)

/-- `u = 32` at spans 91–94 (neighbours `u = 31` at `N = 91`, `u = 33` at `N = 96`). -/
theorem census_u32 :
    prizeU 91 = 31 ∧ prizeU 92 = 32 ∧ prizeU 93 = 32 ∧ prizeU 94 = 32 ∧ prizeU 95 = 32 ∧ prizeU 96 = 33 := by
  refine ⟨?_, ?_, ?_, ?_, ?_, ?_⟩
  · exact prizeU_eq (N := 91) (u := 31) (by norm_num) (by norm_num) (by decide)
  · exact prizeU_eq (N := 92) (u := 32) (by norm_num) (by norm_num) (by decide)
  · exact prizeU_eq (N := 93) (u := 32) (by norm_num) (by norm_num) (by decide)
  · exact prizeU_eq (N := 94) (u := 32) (by norm_num) (by norm_num) (by decide)
  · exact prizeU_eq (N := 95) (u := 32) (by norm_num) (by norm_num) (by decide)
  · exact prizeU_eq (N := 96) (u := 33) (by norm_num) (by norm_num) (by decide)

/-- `u = 131` at spans 611–617, cross-checking the committed `KillArithmetic.lean` (neighbours `u = 130` at `N = 611`, `u = 132` at `N = 619`). -/
theorem census_u131 :
    prizeU 611 = 130 ∧ prizeU 612 = 131 ∧ prizeU 613 = 131 ∧ prizeU 614 = 131 ∧ prizeU 615 = 131 ∧ prizeU 616 = 131 ∧ prizeU 617 = 131 ∧ prizeU 618 = 131 ∧ prizeU 619 = 132 := by
  refine ⟨?_, ?_, ?_, ?_, ?_, ?_, ?_, ?_, ?_⟩
  · exact prizeU_eq (N := 611) (u := 130) (by norm_num) (by norm_num) (by decide)
  · exact prizeU_eq (N := 612) (u := 131) (by norm_num) (by norm_num) (by decide)
  · exact prizeU_eq (N := 613) (u := 131) (by norm_num) (by norm_num) (by decide)
  · exact prizeU_eq (N := 614) (u := 131) (by norm_num) (by norm_num) (by decide)
  · exact prizeU_eq (N := 615) (u := 131) (by norm_num) (by norm_num) (by decide)
  · exact prizeU_eq (N := 616) (u := 131) (by norm_num) (by norm_num) (by decide)
  · exact prizeU_eq (N := 617) (u := 131) (by norm_num) (by norm_num) (by decide)
  · exact prizeU_eq (N := 618) (u := 131) (by norm_num) (by norm_num) (by decide)
  · exact prizeU_eq (N := 619) (u := 132) (by norm_num) (by norm_num) (by decide)

/-- The census caps of UPDATE 4 (`cap(k) = 57/83/119/153/162` for `k = 8..12`): the
window values at the cap lengths `N = cap + 1`. -/
theorem census_caps : prizeU 58 = 22 ∧ prizeU 84 = 29 ∧ prizeU 120 = 38
    ∧ prizeU 154 = 46 ∧ prizeU 163 = 48 := by
  refine ⟨?_, ?_, ?_, ?_, ?_⟩
  · exact prizeU_eq (N := 58) (u := 22) (by norm_num) (by norm_num) (by decide)
  · exact prizeU_eq (N := 84) (u := 29) (by norm_num) (by norm_num) (by decide)
  · exact prizeU_eq (N := 120) (u := 38) (by norm_num) (by norm_num) (by decide)
  · exact prizeU_eq (N := 154) (u := 46) (by norm_num) (by norm_num) (by decide)
  · exact prizeU_eq (N := 163) (u := 48) (by norm_num) (by norm_num) (by decide)

end Erdos30PrizeWindow
