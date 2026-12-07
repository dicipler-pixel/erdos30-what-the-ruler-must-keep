import Cert

/-! ## No split below the least ruler span, machine-checked at `k = 7`

Mathematical remark (two lines, not formalised here): if no genuine ruler has
`(k,D)` then no ruler agrees with any mark set of that span at level 1, so every
`m*` equals 1 and no homometry class of that span can split.  Below we check the
concrete case `k = 7`: every span `D <= 24` carries no ruler and every mark set
of those spans has `m* = 1`, while span 25 carries a split class.  Hence the
least span carrying a split class at `k = 7` is exactly 25.
-/

open Marks

/-- For every span `D <= 24` at `k = 7`: there is no genuine ruler, and every mark
set of that span has `m* = 1` (so no class of those spans can split). -/
theorem no_split_below_25 :
    (∀ D ∈ List.range 25, rulers 7 D = []) ∧
      (∀ D ∈ List.range 25, ∀ A ∈ marksets 7 D, mstarR (rulers 7 D) D A = some 1) := by
  refine ⟨?_, ?_⟩ <;> native_decide

/-- **The least split span at `k = 7` is 25**: no span `<= 24` can split, and span
25 carries two non-rulers with a common difference multiset and `m* = 2` vs `1`. -/
theorem least_split_span_seven :
    (∀ D ∈ List.range 25, ∀ A ∈ marksets 7 D, mstarR (rulers 7 D) D A = some 1) ∧
      ∃ A B : List ℕ, A ∈ marksets 7 25 ∧ B ∈ marksets 7 25 ∧
        delta A = delta B ∧ mstar 7 25 A = some 2 ∧ mstar 7 25 B = some 1 := by
  refine ⟨?_, ?_⟩
  · native_decide
  · exact ⟨[0, 3, 7, 10, 15, 16, 25], [0, 3, 9, 10, 13, 18, 25],
      by native_decide, by native_decide, by native_decide, by native_decide,
      by native_decide⟩
