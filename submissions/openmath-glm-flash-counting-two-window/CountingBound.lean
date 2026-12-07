-- # SCRIPT: COUNTING_BOUND
/-
Lane LB4 (part A): the counting bound  C(k,2) <= span  for Sidon mark sets.

Refereed claim (DISTSUM_FULL_STACK_SCAN.md, UPDATE 4, "Cap formula and tightness"):
for a k-mark Sidon set the C(k,2) positive differences are distinct, hence the span is
at least C(k,2); at k = 13 that is the unconditional statement L_max(13) <= C(13,2) = 78
("<= C(13,2) = 78 unconditionally"), used to bound the k = 13 census range.

Statement fidelity notes.
* Marks are Nat-valued.  A set of integers is translated so that its minimum is 0; spans
  and differences are translation invariant, so this loses nothing.
* `SidonMarks A` is the Golomb-ruler form of the Sidon condition: two distinct ordered
  pairs of marks, each written with the smaller element first, have distinct differences.
  This is equivalent to "all signed differences x - y with x != y are distinct": a signed
  difference equals +-(a positive difference), so signed collisions <=> positive ones.
* `diffSet A` is the Finset of realised positive differences; `card_diffSet` counts it,
  `span_ge_choose_two` bounds the span, `cover_le_choose_two` is the "L_max" form.
-/
import Mathlib

namespace Erdos30

open Finset

/-- The Sidon condition (distinct positive differences, "Golomb ruler") on a finite set of
marks: distinct ordered pairs, smaller element first, have distinct differences. -/
def SidonMarks (A : Finset ℕ) : Prop :=
  ∀ a ∈ A, ∀ b ∈ A, ∀ c ∈ A, ∀ d ∈ A, a < b → c < d → b - a = d - c → a = c ∧ b = d

/-- The finite set of positive differences realised by two marks of `A`. -/
def diffSet (A : Finset ℕ) : Finset ℕ :=
  ((A ×ˢ A).filter (fun p : ℕ × ℕ => p.1 < p.2)).image fun p => p.2 - p.1

lemma mem_diffSet {A : Finset ℕ} {v : ℕ} :
    v ∈ diffSet A ↔ ∃ a ∈ A, ∃ b ∈ A, a < b ∧ b - a = v := by
  rw [diffSet, Finset.mem_image]
  constructor
  · rintro ⟨p, hp, rfl⟩
    rw [Finset.mem_filter, Finset.mem_product] at hp
    exact ⟨p.1, hp.1.1, p.2, hp.1.2, hp.2, rfl⟩
  · rintro ⟨a, ha, b, hb, hab, rfl⟩
    refine ⟨(a, b), ?_, rfl⟩
    rw [Finset.mem_filter, Finset.mem_product]
    exact ⟨⟨ha, hb⟩, hab⟩

/-- For Sidon marks the difference map is injective on the ordered mark pairs, so the
realised difference set has exactly `C(k,2)` elements. -/
lemma card_diffSet (A : Finset ℕ) (h : SidonMarks A) : (diffSet A).card = A.card.choose 2 := by
  rw [diffSet, Finset.card_image_of_injOn, Finset.card_product_filter_lt]
  intro p hp q hq hpq
  simp only [Finset.mem_coe, Finset.mem_filter, Finset.mem_product] at hp hq
  obtain ⟨h1, h2⟩ := h p.1 hp.1.1 p.2 hp.1.2 q.1 hq.1.1 q.2 hq.1.2 hp.2 hq.2 hpq
  exact Prod.ext h1 h2

/-- Every realised positive difference is at most the span (and at least 1). -/
lemma diffSet_subset_Icc (A : Finset ℕ) (hA : A.Nonempty) :
    diffSet A ⊆ Finset.Icc 1 (A.max' hA - A.min' hA) := by
  intro v hv
  rw [mem_diffSet] at hv
  obtain ⟨a, ha, b, hb, hab, rfl⟩ := hv
  rw [Finset.mem_Icc]
  have h1 : A.min' hA ≤ a := A.min'_le a ha
  have h2 : b ≤ A.max' hA := A.le_max' b hb
  omega

/-- **Counting bound**: a Sidon set of `k` marks has span at least `C(k,2)`. -/
theorem span_ge_choose_two (A : Finset ℕ) (hA : A.Nonempty) (h : SidonMarks A) :
    A.card.choose 2 ≤ A.max' hA - A.min' hA := by
  have hcard : (diffSet A).card = A.card.choose 2 := card_diffSet A h
  have hle : (diffSet A).card ≤ (Finset.Icc 1 (A.max' hA - A.min' hA)).card :=
    Finset.card_le_card (diffSet_subset_Icc A hA)
  have hIcc : (Finset.Icc 1 (A.max' hA - A.min' hA)).card = A.max' hA - A.min' hA := by
    simp
  omega

/-- **The `L_max` form**: if every value `1..L` is realised as a difference of two marks,
then `L <= C(k,2)` (the count of distinct realised differences). -/
theorem cover_le_choose_two (A : Finset ℕ) (h : SidonMarks A) (L : ℕ)
    (hcover : ∀ v, 1 ≤ v → v ≤ L → v ∈ diffSet A) : L ≤ A.card.choose 2 := by
  have hsub : Finset.Icc 1 L ⊆ diffSet A := by
    intro v hv
    rw [Finset.mem_Icc] at hv
    exact hcover v hv.1 hv.2
  have hle : (Finset.Icc 1 L).card ≤ (diffSet A).card := Finset.card_le_card hsub
  have hIcc : (Finset.Icc 1 L).card = L := by simp
  rw [card_diffSet A h] at hle
  omega

/-- Instantiation at `k = 13`: a 13-mark Sidon set has span at least `78`. -/
theorem span_ge_78 (A : Finset ℕ) (hA : A.Nonempty) (hcard : A.card = 13)
    (h : SidonMarks A) : 78 ≤ A.max' hA - A.min' hA := by
  have h78 : (13 : ℕ).choose 2 = 78 := by decide
  have := span_ge_choose_two A hA h
  rw [hcard, h78] at this
  exact this

/-- Instantiation of the `L_max` form at `k = 13`: `L_max(13) <= 78`, unconditionally. -/
theorem cover_le_78 (A : Finset ℕ) (hcard : A.card = 13) (h : SidonMarks A) (L : ℕ)
    (hcover : ∀ v, 1 ≤ v → v ≤ L → v ∈ diffSet A) : L ≤ 78 := by
  have h78 : (13 : ℕ).choose 2 = 78 := by decide
  have := cover_le_choose_two A h L hcover
  rw [hcard, h78] at this
  exact this

#print axioms mem_diffSet
#print axioms card_diffSet
#print axioms diffSet_subset_Icc
#print axioms span_ge_choose_two
#print axioms cover_le_choose_two
#print axioms span_ge_78
#print axioms cover_le_78

end Erdos30
