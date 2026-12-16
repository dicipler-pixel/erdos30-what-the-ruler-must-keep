/-
F1 — THE FOUR-MARK HALL CONTROL, proved symbolically.

Marks `0, x, x+y, x+y+1` with `x, y ≥ 1`.  Rather than checking the sixteen
completions one by one, everything is proved for symbolic `x, y`:

* `diffs_four`       : the six positive differences are exactly `x, x+y, x+y+1, y, y+1, 1`;
* `golomb_iff`       : they are pairwise distinct iff `2 ≤ x ∧ 2 ≤ y ∧ x ≠ y ∧ x ≠ y+1`;
* `count_left_eq_two`: if `x = y+1` the label `x` occurs exactly twice (the collision);
* `count_one`        : if the ruler is Golomb then the label `1` occurs exactly once.

The four items (a)–(d) of F1 are instantiations, and each is re-checked by
`decide` as a control.  No `sorry`, no `native_decide`, no new axioms.
-/
import Mathlib

namespace FourMark

/-- The four marks `0, x, x+y, x+y+1`. -/
def marks (x y : ℕ) : List ℕ := [0, x, x + y, x + y + 1]

/-- All positive differences `b - a` of a mark list, for `a` occurring before `b`. -/
def diffs : List ℕ → List ℕ
  | [] => []
  | a :: l => l.map (fun b => b - a) ++ diffs l

@[simp] lemma diffs_nil : diffs [] = [] := rfl

/-- A four-mark ruler always has exactly six positive differences. -/
lemma length_diffs_four (x y : ℕ) : (diffs (marks x y)).length = 6 := by
  simp [marks, diffs]

/-! ## The six differences, symbolically -/

theorem diffs_four (x y : ℕ) (hy : 1 ≤ y) :
    diffs (marks x y) = [x, x + y, x + y + 1, y, y + 1, 1] := by
  have h1 : x + y - x = y := by omega
  have h2 : x + y + 1 - x = y + 1 := by omega
  have h3 : x + y + 1 - (x + y) = 1 := by omega
  simp [diffs, marks, h1, h2, h3]

/-! ## The general classification -/

/-- The six-element difference list is nodup exactly under the four arithmetic
conditions.  This is the whole Hall/labelling content of F1, for all `x, y` at once. -/
theorem nodup_six (x y : ℕ) (hx : 1 ≤ x) (hy : 1 ≤ y) :
    [x, x + y, x + y + 1, y, y + 1, 1].Nodup ↔ (2 ≤ x ∧ 2 ≤ y ∧ x ≠ y ∧ x ≠ y + 1) := by
  simp only [List.nodup_cons, List.mem_cons, List.not_mem_nil, not_or, not_false_eq_true,
    List.nodup_nil, and_true, or_false]
  constructor
  · intro h
    exact ⟨by omega, by omega, by omega, by omega⟩
  · intro h
    omega

/-- **The classification**: a four-mark ruler `0, x, x+y, x+y+1` is a Golomb ruler
(all six differences distinct) if and only if `x ≥ 2`, `y ≥ 2`, `x ≠ y`, `x ≠ y+1`. -/
theorem golomb_iff (x y : ℕ) (hx : 1 ≤ x) (hy : 1 ≤ y) :
    (diffs (marks x y)).Nodup ↔ (2 ≤ x ∧ 2 ≤ y ∧ x ≠ y ∧ x ≠ y + 1) := by
  rw [diffs_four x y hy, nodup_six x y hx hy]

/-- If `x = y+1` the ruler cannot be Golomb: the label `x` collides with the gap `y+1`. -/
theorem not_nodup_of_eq_succ (y : ℕ) (hy : 1 ≤ y) : ¬ (diffs (marks (y + 1) y)).Nodup := by
  rw [golomb_iff (y + 1) y (by omega) hy]
  omega

/-! ## The collision count and the label counts -/

/-- **The repeated label**: when `x = y+1`, the value `x` occurs exactly twice among
the six differences (once as the mark `x`, once as the gap `y+1`). -/
theorem count_left_eq_two (y : ℕ) (hy : 1 ≤ y) :
    (diffs (marks (y + 1) y)).count (y + 1) = 2 := by
  rw [diffs_four (y + 1) y hy]
  simp only [List.count_cons]
  simp
  split_ifs <;> omega

/-- Every Golomb four-mark ruler has the label `1` exactly once. -/
theorem count_one (x y : ℕ) (hx : 2 ≤ x) (hy : 2 ≤ y) :
    (diffs (marks x y)).count 1 = 1 := by
  rw [diffs_four x y (by omega)]
  simp only [List.count_cons]
  simp
  split_ifs <;> omega

/-- The collision is the only one: the multiset of differences is one double label
plus four single labels. -/
theorem collision_shape (y : ℕ) (hy : 2 ≤ y) :
    (diffs (marks (y + 1) y)).count (y + 1) = 2 ∧
      ∀ a, a ≠ y + 1 → (diffs (marks (y + 1) y)).count a ≤ 1 := by
  refine ⟨count_left_eq_two y (by omega), ?_⟩
  intro a ha
  rw [diffs_four (y + 1) y (by omega)]
  simp only [List.count_cons]
  simp
  split_ifs <;> omega

/-! ## F1(a): the completion `(x, y) = (3, 2)`, marks `{0, 3, 5, 6}` -/

/-- F1(a): the completion `(3,2)` repeats a label — the difference `3` occurs twice. -/
theorem F1a_count_three : (diffs [0, 3, 5, 6]).count 3 = 2 := by
  have h := count_left_eq_two 2 (by norm_num)
  simpa [marks] using h

/-- F1(a) as a decidable proposition about the explicit list, checked by the kernel. -/
theorem F1a_count_three_decide : (diffs [0, 3, 5, 6]).count 3 = 2 := by decide

/-- F1(a) restated: `{0,3,5,6}` is not a Golomb set. -/
theorem F1a_not_nodup : ¬ (diffs [0, 3, 5, 6]).Nodup := by
  have h := not_nodup_of_eq_succ 2 (by norm_num)
  simpa [marks] using h

/-! ## F1(b): the completion `(x, y) = (4, 2)`, marks `{0, 4, 6, 7}` -/

/-- The six differences of `{0,4,6,7}`, symbolically obtained. -/
theorem F1b_diffs : diffs [0, 4, 6, 7] = [4, 6, 7, 2, 3, 1] := by
  have h := diffs_four 4 2 (by norm_num)
  simpa [marks] using h

/-- F1(b): the completion `(4,2)` has all of the labels `1, 2, 3` exactly once. -/
theorem F1b_labels_once : ∀ l ∈ ([1, 2, 3] : List ℕ), (diffs [0, 4, 6, 7]).count l = 1 := by
  intro l hl
  rw [F1b_diffs]
  simp only [List.mem_cons, List.not_mem_nil, or_false] at hl
  rcases hl with rfl | rfl | rfl <;> decide

/-- F1(b) as a decidable proposition about the explicit list, checked by the kernel. -/
theorem F1b_labels_once_decide :
    ∀ l ∈ ([1, 2, 3] : List ℕ), (diffs [0, 4, 6, 7]).count l = 1 := by decide

/-! ## F1(c): the four-mark set `{0, 3, 5, 6}` -/

/-- F1(c): `{0,3,5,6}` has 6 differences, two of which coincide (the value `3`). -/
theorem F1c :
    (diffs [0, 3, 5, 6]).length = 6 ∧ (diffs [0, 3, 5, 6]).count 3 = 2 ∧
      ¬ (diffs [0, 3, 5, 6]).Nodup :=
  ⟨length_diffs_four 3 2, F1a_count_three, F1a_not_nodup⟩

/-- F1(c) as a decidable proposition about the explicit list. -/
theorem F1c_decide :
    (diffs [0, 3, 5, 6]).length = 6 ∧ (diffs [0, 3, 5, 6]).count 3 = 2 ∧
      ¬ (diffs [0, 3, 5, 6]).Nodup := by decide

/-! ## F1(d): the four-mark set `{0, 4, 6, 7}` -/

/-- F1(d): `{0,4,6,7}` has 6 distinct differences. -/
theorem F1d : (diffs [0, 4, 6, 7]).length = 6 ∧ (diffs [0, 4, 6, 7]).Nodup := by
  refine ⟨length_diffs_four 4 2, ?_⟩
  have h := (golomb_iff 4 2 (by norm_num) (by norm_num)).2 (by decide : 2 ≤ 4 ∧ 2 ≤ 2 ∧ 4 ≠ 2 ∧ 4 ≠ 2 + 1)
  simpa [marks] using h

/-- F1(d) as a decidable proposition about the explicit list. -/
theorem F1d_decide : (diffs [0, 4, 6, 7]).length = 6 ∧ (diffs [0, 4, 6, 7]).Nodup := by decide

/-! ## The sixteen completions, decided once and for all -/

/-- The Golomb completions with `x, y ∈ {1,2,3,4}` are exactly four; this is the
classification instantiated, not an independent search. -/
theorem golomb_iff_mem (x y : ℕ) (hx : 1 ≤ x) (hx' : x ≤ 4) (hy : 1 ≤ y) (hy' : y ≤ 4) :
    (diffs (marks x y)).Nodup ↔ (x, y) ∈ [(2, 3), (2, 4), (3, 4), (4, 2)] := by
  rw [golomb_iff x y hx hy]
  interval_cases x <;> interval_cases y <;> decide

/-- The count of Golomb completions in `{1,2,3,4}²`: four of the sixteen. -/
theorem golomb_completion_count : ([(2, 3), (2, 4), (3, 4), (4, 2)] : List (ℕ × ℕ)).length = 4 := rfl

/-- The six differences of `{0,3,5,6}` explicitly. -/
theorem F1c_diffs : diffs [0, 3, 5, 6] = [3, 5, 6, 2, 3, 1] := by
  have h := diffs_four 3 2 (by norm_num)
  simpa [marks] using h

/-- F1(c), sharpened: exactly one value occurs twice among the six differences of
`{0,3,5,6}` — so exactly two of the six differences coincide, and no more. -/
theorem F1c_exactly_one_double : ∃! d : ℕ, (diffs [0, 3, 5, 6]).count d = 2 := by
  have hmain := collision_shape 2 (by norm_num)
  have hmarks : marks 3 2 = [0, 3, 5, 6] := rfl
  rw [hmarks] at hmain
  obtain ⟨h2, hsingle⟩ := hmain
  refine ⟨3, h2, ?_⟩
  intro d hd
  by_contra hne
  have hle : (diffs [0, 3, 5, 6]).count d ≤ 1 := hsingle d hne
  omega

/-- The perfect four-mark ruler `{0,2,5,6}`: its six differences are exactly `1,…,6`. -/
theorem perfect_four_mark :
    (diffs [0, 2, 5, 6]).toFinset = Finset.Icc 1 6 ∧ (diffs [0, 2, 5, 6]).Nodup := by
  constructor <;> decide

/-- Non-vacuity: the classification has a model, the Golomb completion `(2,3)`. -/
theorem golomb_witness : (diffs (marks 2 3)).Nodup := by
  rw [golomb_iff 2 3 (by norm_num) (by norm_num)]
  decide

/-- Each of the four conditions in the classification is necessary: dropping any one
of them admits a non-Golomb completion (`(1,2)`, `(2,1)`, `(2,2)`, `(3,2)`). -/
theorem classification_sharp :
    ¬ (diffs (marks 1 2)).Nodup ∧ ¬ (diffs (marks 2 1)).Nodup ∧
      ¬ (diffs (marks 2 2)).Nodup ∧ ¬ (diffs (marks 3 2)).Nodup := by
  refine ⟨?_, ?_, ?_, ?_⟩
  · rw [golomb_iff 1 2 (by norm_num) (by norm_num)]; decide
  · rw [golomb_iff 2 1 (by norm_num) (by norm_num)]; decide
  · rw [golomb_iff 2 2 (by norm_num) (by norm_num)]; decide
  · rw [golomb_iff 3 2 (by norm_num) (by norm_num)]; decide

/-- The completions really are the two mark sets of F1: `(3,2) ↦ {0,3,5,6}`, `(4,2) ↦ {0,4,6,7}`. -/
theorem marks_three_two : marks 3 2 = [0, 3, 5, 6] := rfl

theorem marks_four_two : marks 4 2 = [0, 4, 6, 7] := rfl

/-! ## The label criterion: when are `1, 2, 3` each hit exactly once? -/

/-- The count of the label `1`. -/
theorem count_one_formula (x y : ℕ) (hx : 1 ≤ x) (hy : 1 ≤ y) :
    (diffs (marks x y)).count 1 = (if x = 1 then 1 else 0) + (if y = 1 then 1 else 0) + 1 := by
  rw [diffs_four x y hy]
  simp only [List.count_cons]
  simp
  split_ifs <;> omega

/-- The count of the label `2`, for `x, y ≥ 2`. -/
theorem count_two_formula (x y : ℕ) (hx : 2 ≤ x) (hy : 2 ≤ y) :
    (diffs (marks x y)).count 2 = (if x = 2 then 1 else 0) + (if y = 2 then 1 else 0) := by
  rw [diffs_four x y (by omega)]
  simp only [List.count_cons]
  simp
  split_ifs <;> omega

/-- The count of the label `3`, for `x, y ≥ 2`. -/
theorem count_three_formula (x y : ℕ) (hx : 2 ≤ x) (hy : 2 ≤ y) :
    (diffs (marks x y)).count 3 =
      (if x = 3 then 1 else 0) + (if y = 3 then 1 else 0) + (if y = 2 then 1 else 0) := by
  rw [diffs_four x y (by omega)]
  simp only [List.count_cons]
  simp
  split_ifs <;> omega

/-- **The label criterion** (generalises F1(b)): the labels `1, 2, 3` are each hit
exactly once by the six differences of `0, x, x+y, x+y+1` iff `(y = 2 ∧ 4 ≤ x)` or
`(x = 2 ∧ y = 3)`.  The completion `(4,2)` of F1(b) is the first alternative. -/
theorem labels_once_iff (x y : ℕ) (hx : 1 ≤ x) (hy : 1 ≤ y) :
    (∀ l ∈ ([1, 2, 3] : List ℕ), (diffs (marks x y)).count l = 1) ↔
      ((y = 2 ∧ 4 ≤ x) ∨ (x = 2 ∧ y = 3)) := by
  constructor
  · intro h
    have h1 := h 1 (by simp)
    have h2 := h 2 (by simp)
    have h3 := h 3 (by simp)
    rw [count_one_formula x y hx hy] at h1
    have hx2 : 2 ≤ x := by
      by_contra hc
      have hx1 : x = 1 := by omega
      have h1' := h1
      subst hx1
      split_ifs at h1' <;> omega
    have hy2 : 2 ≤ y := by
      by_contra hc
      have hy1 : y = 1 := by omega
      have h1' := h1
      subst hy1
      split_ifs at h1' <;> omega
    rw [count_two_formula x y hx2 hy2] at h2
    rw [count_three_formula x y hx2 hy2] at h3
    split_ifs at h2 h3 <;> omega
  · rintro (⟨rfl, hx4⟩ | ⟨rfl, rfl⟩)
    · intro l hl
      have hx1 : 1 ≤ x := by omega
      have hx2 : 2 ≤ x := by omega
      simp only [List.mem_cons, List.not_mem_nil, or_false] at hl
      rcases hl with rfl | rfl | rfl
      · rw [count_one_formula x 2 hx1 (by norm_num)]; split_ifs <;> omega
      · rw [count_two_formula x 2 hx2 (by norm_num)]; split_ifs <;> omega
      · rw [count_three_formula x 2 hx2 (by norm_num)]; split_ifs <;> omega
    · decide

/-! ## Controls: deliberately false companions, each refuted -/

/-- Control for F1(a): in `{0,4,6,7}` the difference `3` does **not** occur twice. -/
theorem F1a_false : ¬ (diffs [0, 4, 6, 7]).count 3 = 2 := by
  rw [F1b_diffs]
  decide

/-- Control for F1(a): in `{0,3,5,6}` the difference `3` does **not** occur once. -/
theorem F1a_false' : ¬ (diffs [0, 3, 5, 6]).count 3 = 1 := by
  rw [F1a_count_three]
  norm_num

/-- Control for F1(b): the completion `(3,2)` does **not** have all labels `1,2,3` once. -/
theorem F1b_false : ¬ (∀ l ∈ ([1, 2, 3] : List ℕ), (diffs [0, 3, 5, 6]).count l = 1) := by
  intro h
  have h3 := h 3 (by simp)
  rw [F1a_count_three] at h3
  norm_num at h3

/-- Control for F1(c): the difference `4` does **not** occur in `{0,3,5,6}`. -/
theorem F1c_false : (diffs [0, 3, 5, 6]).count 4 = 0 := by decide

/-- Control for F1(d): `{0,3,5,6}` does **not** have six distinct differences. -/
theorem F1d_false : ¬ (diffs [0, 3, 5, 6]).Nodup := F1a_not_nodup

/-- The second alternative of the label criterion is attained: `(2,3)` hits `1,2,3` once each. -/
theorem labels_once_two_three :
    ∀ l ∈ ([1, 2, 3] : List ℕ), (diffs (marks 2 3)).count l = 1 :=
  (labels_once_iff 2 3 (by norm_num) (by norm_num)).2 (Or.inr ⟨rfl, rfl⟩)

/-- Control for the label criterion: `(2,4)` does **not** hit `1,2,3` once each. -/
theorem labels_once_two_four_false :
    ¬ (∀ l ∈ ([1, 2, 3] : List ℕ), (diffs (marks 2 4)).count l = 1) := by
  intro h
  have h' := (labels_once_iff 2 4 (by norm_num) (by norm_num)).1 h
  omega

/-- Control: "every completion with `x ≠ y` is Golomb" is **false**, refuted by `(3,2)`. -/
theorem completions_false :
    ¬ (∀ x y : ℕ, 1 ≤ x → x ≤ 4 → 1 ≤ y → y ≤ 4 → x ≠ y → (diffs (marks x y)).Nodup) := by
  intro h
  have h32 : (diffs (marks 3 2)).Nodup := h 3 2 (by norm_num) (by norm_num) (by norm_num)
    (by norm_num) (by norm_num)
  rw [marks] at h32
  exact F1a_not_nodup h32

end FourMark

/-! ## Axiom receipts -/

#print axioms FourMark.diffs_four
#print axioms FourMark.golomb_iff
#print axioms FourMark.not_nodup_of_eq_succ
#print axioms FourMark.count_left_eq_two
#print axioms FourMark.count_one
#print axioms FourMark.collision_shape
#print axioms FourMark.F1a_count_three
#print axioms FourMark.F1a_count_three_decide
#print axioms FourMark.F1a_not_nodup
#print axioms FourMark.F1b_diffs
#print axioms FourMark.F1b_labels_once
#print axioms FourMark.F1b_labels_once_decide
#print axioms FourMark.F1c
#print axioms FourMark.F1c_diffs
#print axioms FourMark.F1c_exactly_one_double
#print axioms FourMark.perfect_four_mark
#print axioms FourMark.golomb_witness
#print axioms FourMark.classification_sharp
#print axioms FourMark.count_one_formula
#print axioms FourMark.count_two_formula
#print axioms FourMark.count_three_formula
#print axioms FourMark.labels_once_iff
#print axioms FourMark.labels_once_two_three
#print axioms FourMark.labels_once_two_four_false
#print axioms FourMark.marks_three_two
#print axioms FourMark.marks_four_two
#print axioms FourMark.F1c_decide
#print axioms FourMark.F1d
#print axioms FourMark.F1d_decide
#print axioms FourMark.golomb_iff_mem
#print axioms FourMark.F1a_false
#print axioms FourMark.F1a_false'
#print axioms FourMark.F1b_false
#print axioms FourMark.F1c_false
#print axioms FourMark.F1d_false
#print axioms FourMark.golomb_completion_count
#print axioms FourMark.completions_false
