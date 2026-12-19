/-
F3 — THE ELEVEN-MARK CONTROL, and a correction.

The project states: B = {0,18,19,22,31,42,48,56,58,63,91} has 11 elements, 55 pairwise
distinct positive differences, every value 1..45 among them, and 46..48 not among them.

The first four claims are TRUE.  The last one is FALSE: 48 is a difference, namely
48 - 0.  What is true is that 46 and 47 do not occur (and 48 is the only value in
46..48 that does).  The exact difference set is
  {1,...,45} ∪ {48, 49, 56, 58, 60, 63, 69, 72, 73, 91},
55 values in all.

Everything below is a computation on explicit lists, checked by the kernel (`decide`);
the false companion statements are refuted the same way.
-/
import Mathlib

namespace ElevenMark

/-- The eleven-mark set of F3. -/
def B : List ℕ := [0, 18, 19, 22, 31, 42, 48, 56, 58, 63, 91]

/-- All positive differences `b - a` of a mark list, for `a` occurring before `b`. -/
def diffs : List ℕ → List ℕ
  | [] => []
  | a :: l => l.map (fun b => b - a) ++ diffs l

/-! ## The true part of F3 -/

/-- F3: `B` has 11 elements. -/
theorem B_length : B.length = 11 := by decide

/-- F3: the eleven marks are distinct. -/
theorem B_nodup : B.Nodup := by decide

/-- F3: the 55 positive differences are pairwise distinct. -/
theorem B_diffs_nodup : (diffs B).Nodup := by decide

/-- F3: there are 55 positive differences. -/
theorem B_diffs_length : (diffs B).length = 55 := by decide

/-- The number of distinct differences is 55 as well (so no collision). -/
theorem B_diffs_card : (diffs B).toFinset.card = 55 := by decide

/-- F3: every integer `1..45` occurs among the differences. -/
theorem B_covers : ∀ k ∈ List.range 45, (k + 1) ∈ diffs B := by decide

/-- F3, the part that survives: `46` does not occur. -/
theorem B_not46 : 46 ∉ diffs B := by decide

/-- F3, the part that survives: `47` does not occur. -/
theorem B_not47 : 47 ∉ diffs B := by decide

/-! ## The correction: `48` DOES occur, so F3 is false as literally stated -/

/-- `48` is a difference of `B`: `48 - 0`. -/
theorem B_48 : 48 ∈ diffs B := by decide

/-- **F3 is false as stated**: "46, 47 and 48 do not occur" fails, at 48. -/
theorem F3_literal_false : ¬ (46 ∉ diffs B ∧ 47 ∉ diffs B ∧ 48 ∉ diffs B) := by
  intro h
  exact h.2.2 B_48

/-- The corrected statement, all in one: `B` has 11 distinct marks, 55 pairwise distinct
differences, all of `1..45` occur, `46` and `47` do not, and `48` does. -/
theorem F3_corrected :
    B.length = 11 ∧ B.Nodup ∧ (diffs B).Nodup ∧ (diffs B).length = 55 ∧
      (∀ k ∈ List.range 45, (k + 1) ∈ diffs B) ∧ 46 ∉ diffs B ∧ 47 ∉ diffs B ∧
        48 ∈ diffs B :=
  ⟨B_length, B_nodup, B_diffs_nodup, B_diffs_length, B_covers, B_not46, B_not47, B_48⟩

/-- The exact difference set of `B`. -/
theorem B_diffset :
    (diffs B).toFinset =
      (Finset.Icc 1 45 ∪ ({48, 49, 56, 58, 60, 63, 69, 72, 73, 91} : Finset ℕ)) := by
  set_option maxRecDepth 20000 in
  decide

/-- The differences beyond `45`, listed: `48, 49, 56, 58, 60, 63, 69, 72, 73, 91`. -/
theorem B_diffset_card :
    ((diffs B).toFinset \ Finset.Icc 1 45) =
      ({48, 49, 56, 58, 60, 63, 69, 72, 73, 91} : Finset ℕ) := by
  decide

/-! ## False companions, each refuted -/

/-- Companion: "46 occurs among the differences" — false. -/
theorem companion_46 : ¬ (46 ∈ diffs B) := B_not46

/-- Companion: "45 does not occur" — false. -/
theorem companion_45_missing : ¬ (45 ∉ diffs B) := by decide

/-- Companion: "two of the 55 differences coincide" — false; every value occurs at most once. -/
theorem companion_no_collision : ¬ ∃ d : ℕ, 2 ≤ (diffs B).count d := by
  have h := (List.nodup_iff_count_le_one (l := diffs B)).1 B_diffs_nodup
  intro ⟨d, hd⟩
  have := h d
  omega

/-- Companion: "the difference set is exactly `1..55`" — false (91 is a difference but 55 is not). -/
theorem companion_range_wrong : ¬ ((diffs B).toFinset = Finset.Icc 1 55) := by decide

end ElevenMark

/-! ## Axiom receipts -/

#print axioms ElevenMark.B_length
#print axioms ElevenMark.B_nodup
#print axioms ElevenMark.B_diffs_nodup
#print axioms ElevenMark.B_diffs_length
#print axioms ElevenMark.B_diffs_card
#print axioms ElevenMark.B_covers
#print axioms ElevenMark.B_not46
#print axioms ElevenMark.B_not47
#print axioms ElevenMark.B_48
#print axioms ElevenMark.F3_literal_false
#print axioms ElevenMark.F3_corrected
#print axioms ElevenMark.B_diffset
#print axioms ElevenMark.B_diffset_card
#print axioms ElevenMark.companion_46
#print axioms ElevenMark.companion_45_missing
#print axioms ElevenMark.companion_no_collision
#print axioms ElevenMark.companion_range_wrong
