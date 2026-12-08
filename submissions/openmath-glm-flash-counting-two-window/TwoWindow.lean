-- # SCRIPT: TWO_WINDOW_BOUND
/-
Lane LB4 (part B): the two-window bound at k = 13 and the emptiness theorem
"no binding 13-mark Sidon set has span >= 205"  (DISTSUM_FULL_STACK_SCAN.md, UPDATE 9).

Refereed claims formalised here.
* L1 (forced exactness): for a binding set the differences <= L are exactly [1,L], so the
  number of far pairs (mark pairs at distance > L) is exactly C(13,2) - L = 78 - L.
  `card_farPairs` proves this for every mark count, from Sidon + `Covers`.
* L2 (two-window bound): if the span satisfies S > 3L, and a = #{marks <= L},
  b = #{marks >= S-L}, then the far pairs number at least a*b + 2*(k-a-b)
  = (a-2)(b-2) + 22.  `far_bound` is the count; the family exhibited is the a*b cross
  pairs plus both end pairs of each of the k-a-b middle marks.
* Theorem 1 (s >= 205 empty): the window index of N = S+1 is at least 58 at S >= 205
  (`window_L_ge_57`: 4*115^4 <= 81*206^3), so L >= 57 and 78 - L <= 21 < 22 <= a*b +
  2*(13-a-b) whenever a, b >= 2 -- contradiction.  `no_binding_span_ge_205_ends` is that
  statement.  The residual cases a = 1 and b = 1 are covered by
  `no_binding_span_ge_205`, which takes the committed certification L_max(12) <= 47 as the
  single explicit hypothesis `NoCover12 48` (a 12-mark set cannot realise all of 1..48).

Statement fidelity notes.
* Marks are Nat-valued and translated so that the left end is 0; spans, distances and the
  Sidon condition are translation invariant.  The right end is S = max of the mark set.
* `SidonMarks` is the Golomb-ruler form (distinct positive differences between marks),
  equivalent to "all signed differences of distinct marks are distinct".
* `Covers A L` is the covering half of the binding property; distinctness of the short
  differences is not assumed, it is derived from `SidonMarks`.
* `IsWindow N L` is the prize-window condition of lane LB2 in wall form with u = L+1:
  4*(2L+1)^4 <= 81*N^3 < 4*(2L+3)^4.
-/
import Mathlib

namespace Erdos30

open Finset

/-- The Sidon condition (distinct positive differences, "Golomb ruler"): distinct ordered
pairs of marks, smaller element first, have distinct differences. -/
def SidonMarks (A : Finset ℕ) : Prop :=
  ∀ a ∈ A, ∀ b ∈ A, ∀ c ∈ A, ∀ d ∈ A, a < b → c < d → b - a = d - c → a = c ∧ b = d

/-- `v` is realised by `A`: two marks of `A` at distance `v`. -/
def Realises (A : Finset ℕ) (v : ℕ) : Prop := ∃ x ∈ A, ∃ y ∈ A, x < y ∧ y - x = v

/-- `A` covers `1..L`: every short value is a distance between two marks (the covering
half of the refereed "binding" property). -/
def Covers (A : Finset ℕ) (L : ℕ) : Prop := ∀ v, 1 ≤ v → v ≤ L → Realises A v

/-- Ordered pairs of distinct marks, smaller element first. -/
def ordPairs (A : Finset ℕ) : Finset (ℕ × ℕ) := (A ×ˢ A).filter fun p => p.1 < p.2

/-- Mark pairs at distance at most `L` (the short pairs). -/
def closePairs (A : Finset ℕ) (L : ℕ) : Finset (ℕ × ℕ) :=
  (ordPairs A).filter fun p => p.2 - p.1 ≤ L

/-- Mark pairs at distance greater than `L` (the far pairs). -/
def farPairs (A : Finset ℕ) (L : ℕ) : Finset (ℕ × ℕ) :=
  (ordPairs A).filter fun p => L < p.2 - p.1

/-- The marks at most `L` (left window). -/
def leftPart (A : Finset ℕ) (L : ℕ) : Finset ℕ := A.filter fun x => x ≤ L

/-- The marks at least `S - L` (right window). -/
def rightPart (A : Finset ℕ) (S L : ℕ) : Finset ℕ := A.filter fun x => S - L ≤ x

/-- The marks strictly between the two windows. -/
def midPart (A : Finset ℕ) (S L : ℕ) : Finset ℕ := A.filter fun x => L < x ∧ x < S - L

/-- The exhibited far-pair family: all left-right cross pairs, and both end pairs of every
middle mark. -/
def farFamily (A : Finset ℕ) (S L : ℕ) : Finset (ℕ × ℕ) :=
  leftPart A L ×ˢ rightPart A S L ∪
    (({0} : Finset ℕ) ×ˢ midPart A S L ∪ midPart A S L ×ˢ ({S} : Finset ℕ))

lemma mem_leftPart {A : Finset ℕ} {L x : ℕ} : x ∈ leftPart A L ↔ x ∈ A ∧ x ≤ L := by
  simp [leftPart]

lemma mem_rightPart {A : Finset ℕ} {S L x : ℕ} :
    x ∈ rightPart A S L ↔ x ∈ A ∧ S - L ≤ x := by
  simp [rightPart]

lemma mem_midPart {A : Finset ℕ} {S L x : ℕ} :
    x ∈ midPart A S L ↔ x ∈ A ∧ L < x ∧ x < S - L := by
  simp [midPart]

lemma mem_ordPairs {A : Finset ℕ} {p : ℕ × ℕ} :
    p ∈ ordPairs A ↔ p.1 ∈ A ∧ p.2 ∈ A ∧ p.1 < p.2 := by
  rw [ordPairs, Finset.mem_filter, Finset.mem_product]
  tauto

/-- The `C(13,2)` mark pairs split into short and far pairs. -/
lemma card_close_add_far (A : Finset ℕ) (L : ℕ) :
    (closePairs A L).card + (farPairs A L).card = A.card.choose 2 := by
  have hdisj : Disjoint (closePairs A L) (farPairs A L) := by
    rw [Finset.disjoint_left]
    intro p hp hq
    rw [closePairs, Finset.mem_filter] at hp
    rw [farPairs, Finset.mem_filter] at hq
    obtain ⟨-, hclose⟩ := hp
    obtain ⟨-, hfar⟩ := hq
    omega
  have hunion : closePairs A L ∪ farPairs A L = ordPairs A := by
    ext p
    constructor
    · intro hp
      rcases Finset.mem_union.mp hp with h | h
      · rw [closePairs, Finset.mem_filter] at h
        exact h.1
      · rw [farPairs, Finset.mem_filter] at h
        exact h.1
    · intro hp
      rw [Finset.mem_union, closePairs, Finset.mem_filter, farPairs, Finset.mem_filter]
      by_cases h : p.2 - p.1 ≤ L
      · exact Or.inl ⟨hp, h⟩
      · exact Or.inr ⟨hp, by omega⟩
  calc (closePairs A L).card + (farPairs A L).card
      = (closePairs A L ∪ farPairs A L).card := by rw [Finset.card_union_of_disjoint hdisj]
    _ = (ordPairs A).card := by rw [hunion]
    _ = A.card.choose 2 := by
          simpa [ordPairs] using Finset.card_product_filter_lt (s := A)

/-- **L1, count form**: for Sidon marks covering every value `1..L`, the short pairs are
in bijection with `1..L`, so there are exactly `L` of them. -/
lemma card_closePairs (A : Finset ℕ) (L : ℕ) (hs : SidonMarks A) (hc : Covers A L) :
    (closePairs A L).card = L := by
  have himg : (closePairs A L).image (fun p : ℕ × ℕ => p.2 - p.1) = Finset.Icc 1 L := by
    ext v
    rw [Finset.mem_image, Finset.mem_Icc]
    constructor
    · rintro ⟨p, hp, rfl⟩
      rw [closePairs, Finset.mem_filter, mem_ordPairs] at hp
      obtain ⟨⟨-, -, hlt⟩, hclose⟩ := hp
      omega
    · rintro ⟨hv1, hv2⟩
      obtain ⟨x, hx, y, hy, hxy, hdiff⟩ := hc v hv1 hv2
      refine ⟨(x, y), ?_, hdiff⟩
      rw [closePairs, Finset.mem_filter, mem_ordPairs]
      exact ⟨⟨hx, hy, hxy⟩, by omega⟩
  have hinj : Set.InjOn (fun p : ℕ × ℕ => p.2 - p.1) ↑(closePairs A L) := by
    intro p hp q hq hpq
    rw [Finset.mem_coe, closePairs, Finset.mem_filter, mem_ordPairs] at hp hq
    obtain ⟨⟨hp1, hp2, hplt⟩, -⟩ := hp
    obtain ⟨⟨hq1, hq2, hqlt⟩, -⟩ := hq
    obtain ⟨h1, h2⟩ := hs p.1 hp1 p.2 hp2 q.1 hq1 q.2 hq2 hplt hqlt hpq
    exact Prod.ext h1 h2
  have hcard : (closePairs A L).card =
      ((closePairs A L).image (fun p : ℕ × ℕ => p.2 - p.1)).card :=
    (Finset.card_image_of_injOn hinj).symm
  rw [himg] at hcard
  have hIcc : (Finset.Icc 1 L).card = L := by simp
  omega

/-- **L1**: a binding Sidon set with `k` marks has exactly `C(k,2) - L` far pairs. -/
theorem card_farPairs (A : Finset ℕ) (L : ℕ) (hs : SidonMarks A) (hc : Covers A L) :
    (farPairs A L).card = A.card.choose 2 - L := by
  have h1 := card_close_add_far A L
  have h2 := card_closePairs A L hs hc
  omega

/-- The exhibited family is a family of far pairs. -/
lemma farFamily_subset_farPairs (A : Finset ℕ) (S L : ℕ) (h0 : 0 ∈ A)
    (hSmem : S ∈ A) (hSle : ∀ x ∈ A, x ≤ S) (h3L : 3 * L < S) :
    farFamily A S L ⊆ farPairs A L := by
  rintro ⟨x, y⟩ hp
  rw [farPairs, Finset.mem_filter, mem_ordPairs]
  rcases Finset.mem_union.mp hp with hX | hYZ
  · rw [Finset.mem_product] at hX
    obtain ⟨hx, hy⟩ := hX
    rw [mem_leftPart] at hx
    rw [mem_rightPart] at hy
    obtain ⟨hxA, hxL⟩ := hx
    obtain ⟨hyA, hyR⟩ := hy
    exact ⟨⟨hxA, hyA, by omega⟩, by omega⟩
  · rcases Finset.mem_union.mp hYZ with hY | hZ
    · rw [Finset.mem_product, Finset.mem_singleton] at hY
      obtain ⟨rfl, hm⟩ := hY
      rw [mem_midPart] at hm
      obtain ⟨hmA, hmL, hmS⟩ := hm
      exact ⟨⟨h0, hmA, by omega⟩, by omega⟩
    · rw [Finset.mem_product, Finset.mem_singleton] at hZ
      obtain ⟨hm, rfl⟩ := hZ
      rw [mem_midPart] at hm
      obtain ⟨hmA, hmL, hmS⟩ := hm
      exact ⟨⟨hmA, hSmem, by omega⟩, by omega⟩

/-- Cardinality of the exhibited family. -/
lemma card_farFamily (A : Finset ℕ) (S L : ℕ) (h0 : 0 ∈ A)
    (hSle : ∀ x ∈ A, x ≤ S) (h3L : 3 * L < S) :
    (farFamily A S L).card
      = (leftPart A L).card * (rightPart A S L).card + 2 * (midPart A S L).card := by
  set X : Finset (ℕ × ℕ) := leftPart A L ×ˢ rightPart A S L with hX
  set Y : Finset (ℕ × ℕ) := ({0} : Finset ℕ) ×ˢ midPart A S L with hY
  set Z : Finset (ℕ × ℕ) := midPart A S L ×ˢ ({S} : Finset ℕ) with hZ
  have hXY : Disjoint X Y := by
    rw [Finset.disjoint_left]
    intro p hp hq
    simp only [hX, hY, Finset.mem_product, rightPart, midPart, Finset.mem_filter,
      Finset.mem_singleton] at hp hq
    omega
  have hXZ : Disjoint X Z := by
    rw [Finset.disjoint_left]
    intro p hp hq
    simp only [hX, hZ, Finset.mem_product, leftPart, midPart, Finset.mem_filter,
      Finset.mem_singleton] at hp hq
    omega
  have hYZ : Disjoint Y Z := by
    rw [Finset.disjoint_left]
    intro p hp hq
    simp only [hY, hZ, Finset.mem_product, midPart, Finset.mem_filter,
      Finset.mem_singleton] at hp hq
    omega
  have hXdisj : Disjoint X (Y ∪ Z) := by
    rw [Finset.disjoint_union_right]
    exact ⟨hXY, hXZ⟩
  have hcardX : X.card = (leftPart A L).card * (rightPart A S L).card := by
    rw [hX, Finset.card_product]
  have hcardY : Y.card = (midPart A S L).card := by
    rw [hY, Finset.card_product, Finset.card_singleton, one_mul]
  have hcardZ : Z.card = (midPart A S L).card := by
    rw [hZ, Finset.card_product, Finset.card_singleton, mul_one]
  have hYZcard : (Y ∪ Z).card = 2 * (midPart A S L).card := by
    rw [Finset.card_union_of_disjoint hYZ, hcardY, hcardZ, two_mul]
  calc (farFamily A S L).card = (X ∪ (Y ∪ Z)).card := by
        simp only [farFamily, hX, hY, hZ]
    _ = X.card + (Y ∪ Z).card := by rw [Finset.card_union_of_disjoint hXdisj]
    _ = (leftPart A L).card * (rightPart A S L).card + 2 * (midPart A S L).card := by
          rw [hcardX, hYZcard]

/-- The three windows partition the marks. -/
lemma card_midPart (A : Finset ℕ) (S L : ℕ) (hSle : ∀ x ∈ A, x ≤ S) (h2L : 2 * L < S) :
    (midPart A S L).card
      = A.card - (leftPart A L).card - (rightPart A S L).card := by
  have hlm : Disjoint (leftPart A L) (midPart A S L) := by
    rw [Finset.disjoint_left]
    intro x hx hy
    rw [mem_leftPart] at hx
    rw [mem_midPart] at hy
    obtain ⟨-, hxL⟩ := hx
    obtain ⟨-, hLx, -⟩ := hy
    omega
  have hlr : Disjoint (leftPart A L) (rightPart A S L) := by
    rw [Finset.disjoint_left]
    intro x hx hy
    rw [mem_leftPart] at hx
    rw [mem_rightPart] at hy
    obtain ⟨-, hxL⟩ := hx
    obtain ⟨-, hRx⟩ := hy
    omega
  have hmr : Disjoint (midPart A S L) (rightPart A S L) := by
    rw [Finset.disjoint_left]
    intro x hx hy
    rw [mem_midPart] at hx
    rw [mem_rightPart] at hy
    obtain ⟨-, -, hxS⟩ := hx
    obtain ⟨-, hRx⟩ := hy
    omega
  have hpart : leftPart A L ∪ midPart A S L ∪ rightPart A S L = A := by
    ext x
    simp only [Finset.mem_union, Finset.mem_filter, leftPart, midPart, rightPart]
    constructor
    · rintro ((⟨hx, _⟩ | ⟨hx, _, _⟩) | ⟨hx, _⟩) <;> exact hx
    · intro hx
      by_cases h : x ≤ L
      · exact Or.inl (Or.inl ⟨hx, h⟩)
      · by_cases h2 : x < S - L
        · exact Or.inl (Or.inr ⟨hx, by omega, h2⟩)
        · exact Or.inr ⟨hx, by omega⟩
  have hcard : (leftPart A L ∪ midPart A S L ∪ rightPart A S L).card
      = (leftPart A L).card + (midPart A S L).card + (rightPart A S L).card := by
    rw [Finset.card_union_of_disjoint (Finset.disjoint_union_left.mpr ⟨hlr, hmr⟩),
      Finset.card_union_of_disjoint hlm]
  rw [hpart] at hcard
  omega

/-- **L2 (two-window bound)**: with span `S > 3L`, the far pairs number at least
`a*b + 2*(k-a-b)`, where `a = #{marks <= L}` and `b = #{marks >= S-L}`. -/
theorem far_bound (A : Finset ℕ) (S L : ℕ) (hs : SidonMarks A) (hc : Covers A L)
    (h0 : 0 ∈ A) (hSmem : S ∈ A) (hSle : ∀ x ∈ A, x ≤ S) (h3L : 3 * L < S) :
    (leftPart A L).card * (rightPart A S L).card
        + 2 * (A.card - (leftPart A L).card - (rightPart A S L).card)
      ≤ A.card.choose 2 - L := by
  have h2L : 2 * L < S := by omega
  have hsub := farFamily_subset_farPairs A S L h0 hSmem hSle h3L
  have hle : (farFamily A S L).card ≤ (farPairs A L).card := Finset.card_le_card hsub
  rw [card_farFamily A S L h0 hSle h3L, card_midPart A S L hSle h2L, card_farPairs A L hs hc]
    at hle
  exact hle

/-- The prize-window condition of LB2 in wall form: `L+1` is the window index of `N`. -/
def IsWindow (N L : ℕ) : Prop :=
  4 * (2 * L + 1) ^ 4 ≤ 81 * N ^ 3 ∧ 81 * N ^ 3 < 4 * (2 * L + 3) ^ 4

/-- At `N >= 206` the window index is at least 58, i.e. `L >= 57`: `4*115^4 = 699602500
<= 81*206^3 = 708087096`. -/
theorem window_L_ge_57 (N L : ℕ) (hN : 206 ≤ N) (h : IsWindow N L) : 57 ≤ L := by
  obtain ⟨hlo, hhi⟩ := h
  by_contra hcon
  push_neg at hcon
  have h1 : 2 * L + 3 ≤ 115 := by omega
  have h2 : (2 * L + 3) ^ 4 ≤ 115 ^ 4 := by
    have h0 : (0 : ℕ) ≤ 2 * L + 3 := Nat.zero_le _
    exact pow_le_pow_left' h1 4
  have hN3 : 206 ^ 3 ≤ N ^ 3 := pow_le_pow_left' hN 3
  have h3 : 81 * 206 ^ 3 ≤ 81 * N ^ 3 := by
    exact Nat.mul_le_mul_left 81 hN3
  have h4 : 4 * 115 ^ 4 = 699602500 := by decide
  have h5 : 81 * 206 ^ 3 = 708087096 := by decide
  omega

/-- Arithmetic of the `k = 13` budget: with `a, b >= 2` and `a + b <= 13`,
`a*b + 2*(13-a-b) >= 22`. -/
lemma budget_thirteen (a b : ℕ) (ha : 2 ≤ a) (hb : 2 ≤ b) (hab : a + b ≤ 13) :
    22 ≤ a * b + 2 * (13 - a - b) := by
  obtain ⟨x, rfl⟩ : ∃ x, a = 2 + x := ⟨a - 2, by omega⟩
  obtain ⟨y, rfl⟩ : ∃ y, b = 2 + y := ⟨b - 2, by omega⟩
  have hxy : x + y ≤ 9 := by omega
  have hsub : 13 - (2 + x) - (2 + y) = 9 - x - y := by omega
  have hsub2 : 9 - x - y = 9 - (x + y) := by omega
  rw [hsub, hsub2]
  have h9 : 9 - (x + y) + (x + y) = 9 := Nat.sub_add_cancel hxy
  nlinarith

/-- `NoCover12 c`: no **Sidon** 12-mark set realises every value `1..c`.  This is the
committed certification `L_max(12) = 47`, i.e. `NoCover12 48`, used as an explicit
hypothesis.  The Sidon hypothesis is load-bearing: `{0,1,4,6,7,13,21,29,37,45,47,48}`
covers all of `1..48` without being Sidon (see `unrestricted_NoCover12_48_false`). -/
def NoCover12 (c : ℕ) : Prop :=
  ∀ B : Finset ℕ, B.card = 12 → SidonMarks B → ∃ v, 1 ≤ v ∧ v ≤ c ∧ ¬ Realises B v

/-- Sidon-ness is inherited under subsets: the pairwise differences of `s` are a
sub-multiset of those of `A`.  This is what lets `no_binding_span_ge_205` hand
`A.erase 0` and `A.erase S` to `NoCover12`. -/
theorem sidonMarks_subset {A : Finset ℕ} (h : SidonMarks A) {s : Finset ℕ} (hs : s ⊆ A) :
    SidonMarks s := by
  intro a ha b hb c hc d hd hab hcd hdiff
  exact h a (hs ha) b (hs hb) c (hs hc) d (hs hd) hab hcd hdiff

/-- The 12-mark witness `{0,1,4,6,7,13,21,29,37,45,47,48}`: it covers every distance
`1..48` while repeating distance 1 three times (1−0, 7−6, 48−47), so it is **not**
Sidon.  Kept as a regression for the old, unrestricted `NoCover12` statement —
`unrestricted_NoCover12_48_false` below shows that statement is false because of
exactly this set. -/
def coveringWitness12 : Finset ℕ :=
  {0, 1, 4, 6, 7, 13, 21, 29, 37, 45, 47, 48}

theorem coveringWitness12_card : coveringWitness12.card = 12 := by decide

/-- The witness covers every distance `1..48` — decided on the 48 finitely many
values against the finitely many pairs of the witness. -/
theorem covers_Icc : ∀ v ∈ Finset.Icc 1 48, Realises coveringWitness12 v := by
  intro v hv
  obtain ⟨hv1, hv48⟩ := Finset.mem_Icc.mp hv
  interval_cases v
  all_goals (unfold Realises; decide)

theorem covers_coveringWitness12 : Covers coveringWitness12 48 := fun v hv1 hv48 =>
  covers_Icc v (Finset.mem_Icc.mpr ⟨hv1, hv48⟩)

theorem coveringWitness12_notSidon : ¬ SidonMarks coveringWitness12 := by
  intro hs
  have h := hs (6 : ℕ) (by decide) (7 : ℕ) (by decide) (0 : ℕ) (by decide) (1 : ℕ)
    (by decide) (by norm_num) (by norm_num) (by norm_num)
  exact absurd h.1 (by norm_num)

/-- The old, unrestricted `NoCover12 48` (no Sidon hypothesis) is **false**: the
witness above covers all of `1..48`.  This is why `NoCover12` carries the `SidonMarks`
hypothesis. -/
def NoCover12_unrestricted (c : ℕ) : Prop :=
  ∀ B : Finset ℕ, B.card = 12 → ∃ v, 1 ≤ v ∧ v ≤ c ∧ ¬ Realises B v

theorem unrestricted_NoCover12_48_false : ¬ NoCover12_unrestricted 48 := by
  intro h
  obtain ⟨v, hv1, hv48, hvnot⟩ := h coveringWitness12 coveringWitness12_card
  exact hvnot (covers_coveringWitness12 v hv1 hv48)

/-- The window condition with `N ≥ 206` forces `3L < S = N − 1`: assuming `3L ≥ N − 1`
gives `3(2L+1) ≥ 2N+1`, whose fourth power (`(3x)^4 = 81x^4`) against the lower window
wall `4(2L+1)^4 ≤ 81N^3` yields `64N^4 ≤ 6561N^3`, i.e. `64N ≤ 6561`, i.e. `N ≤ 102` —
contradicting `N ≥ 206`.  This discharges the `3L < S` hypothesis of
`no_binding_span_ge_205` from the window condition alone. -/
theorem window_3LtS {N L : ℕ} (hwin : IsWindow N L) (hN : 206 ≤ N) : 3 * L < N - 1 := by
  by_contra h
  push_neg at h
  have hN1 : 1 ≤ N := by omega
  have hB : 2 * N + 1 ≤ 3 * (2 * L + 1) := by omega
  have hmono : (2 * N + 1) ^ 4 ≤ (3 * (2 * L + 1)) ^ 4 := Nat.pow_le_pow_left (by omega) 4
  have hexp : (3 * (2 * L + 1)) ^ 4 = 81 * (2 * L + 1) ^ 4 := by ring
  have h2N4 : (2 * N) ^ 4 = 16 * N ^ 4 := by ring
  have h16 : 16 * N ^ 4 ≤ (2 * N + 1) ^ 4 := by
    have hm := Nat.pow_le_pow_left (show 2 * N ≤ 2 * N + 1 by omega) 4
    rwa [h2N4] at hm
  have h1 : 324 * (2 * L + 1) ^ 4 ≤ 6561 * N ^ 3 := by linarith [hwin.1]
  have h2 : 64 * N ^ 4 ≤ 324 * (2 * L + 1) ^ 4 := by linarith [hmono, hexp, h16]
  have hcomb : 64 * N ^ 4 ≤ 6561 * N ^ 3 := by linarith [h1, h2]
  have hN4 : 64 * N ^ 4 = (64 * N) * N ^ 3 := by ring
  rw [hN4] at hcomb
  have hle : 64 * N ≤ 6561 := Nat.le_of_mul_le_mul_right hcomb ((by positivity))
  omega

/-- **Theorem 1 of UPDATE 9** (the `a, b >= 2` case).  A binding 13-mark Sidon set whose
span `S >= 205` and whose span exceeds three windows of length `L = u - 1` has at least two
marks in each window, and the two-window bound contradicts `78 - L <= 21`. -/
theorem no_binding_span_ge_205_ends
    (A : Finset ℕ) (S L : ℕ) (hA : A.Nonempty)
    (h0 : 0 ∈ A) (hS : A.max' hA = S) (hcard : A.card = 13)
    (hsidon : SidonMarks A) (hcov : Covers A L)
    (hspan : 205 ≤ S) (hwin : IsWindow (S + 1) L) (h3L : 3 * L < S)
    (ha2 : 2 ≤ (leftPart A L).card) (hb2 : 2 ≤ (rightPart A S L).card) : False := by
  have hL57 : 57 ≤ L := window_L_ge_57 (S + 1) L (by omega) hwin
  have hSmem : S ∈ A := by rw [← hS]; exact A.max'_mem hA
  have hSle : ∀ x ∈ A, x ≤ S := by
    intro x hx
    rw [← hS]
    exact A.le_max' x hx
  have hbound := far_bound A S L hsidon hcov h0 hSmem hSle h3L
  rw [hcard] at hbound
  have h78 : (13 : ℕ).choose 2 = 78 := by decide
  rw [h78] at hbound
  have hsum : (leftPart A L).card + (rightPart A S L).card ≤ 13 := by
    have hdisj : Disjoint (leftPart A L) (rightPart A S L) := by
      rw [Finset.disjoint_left]
      intro x hx hy
      simp only [leftPart, rightPart, Finset.mem_filter] at hx hy
      omega
    have hsub : leftPart A L ∪ rightPart A S L ⊆ A := by
      intro x hx
      simp only [Finset.mem_union, leftPart, rightPart, Finset.mem_filter] at hx
      tauto
    have h1 : (leftPart A L ∪ rightPart A S L).card ≤ A.card := Finset.card_le_card hsub
    rw [Finset.card_union_of_disjoint hdisj, hcard] at h1
    exact h1
  have hkey := budget_thirteen (leftPart A L).card (rightPart A S L).card ha2 hb2 hsum
  omega

/-- **Theorem 1 of UPDATE 9**, full statement.  No 13-mark Sidon set at a span `S >= 205`
with `S > 3L`, `L >= 57` (both forced by the prize window of `N = S+1`), whose differences
realise every value `1..L`, exists -- the residual one-mark windows being excluded by the
committed certification `L_max(12) <= 47` (`NoCover12 48`). -/
theorem no_binding_span_ge_205
    (A : Finset ℕ) (S L : ℕ) (hA : A.Nonempty)
    (h0 : 0 ∈ A) (hS : A.max' hA = S) (hcard : A.card = 13)
    (hsidon : SidonMarks A) (hcov : Covers A L)
    (hspan : 205 ≤ S) (hwin : IsWindow (S + 1) L)
    (h12 : NoCover12 48) : False := by
  have h3L : 3 * L < S := window_3LtS hwin (by omega)
  have hL57 : 57 ≤ L := window_L_ge_57 (S + 1) L (by omega) hwin
  have hSmem : S ∈ A := by rw [← hS]; exact A.max'_mem hA
  have hSle : ∀ x ∈ A, x ≤ S := by
    intro x hx; rw [← hS]; exact A.le_max' x hx
  by_cases ha2 : 2 ≤ (leftPart A L).card
  · by_cases hb2 : 2 ≤ (rightPart A S L).card
    · exact no_binding_span_ge_205_ends A S L hA h0 hS hcard hsidon hcov hspan hwin h3L ha2 hb2
    · -- b <= 1: the right window holds only S, drop it and contradict the 12-mark input
      push_neg at hb2
      have hb1 : (rightPart A S L).card = 1 := by
        have hpos : 0 < (rightPart A S L).card := by
          rw [Finset.card_pos]
          exact ⟨S, by rw [mem_rightPart]; exact ⟨hSmem, by omega⟩⟩
        omega
      obtain ⟨v, hv1, hv48, hvnot⟩ := h12 (A.erase S) (by
        rw [Finset.card_erase_of_mem hSmem, hcard])
        (sidonMarks_subset hsidon (Finset.erase_subset S A))
      obtain ⟨x, hx, y, hy, hxy, hdiff⟩ := hcov v hv1 (by omega)
      apply hvnot
      have hxne : x ≠ S := by
        intro hxS
        have hyS : y ≤ S := hSle y hy
        omega
      have hyne : y ≠ S := by
        intro hyS
        have hxright : x ∈ rightPart A S L := by
          rw [mem_rightPart]
          exact ⟨hx, by omega⟩
        have hSmemr : S ∈ rightPart A S L := by
          rw [mem_rightPart]
          exact ⟨hSmem, by omega⟩
        have hsub : ({x, S} : Finset ℕ) ⊆ rightPart A S L := by
          intro z hz
          rw [Finset.mem_insert, Finset.mem_singleton] at hz
          rcases hz with rfl | rfl
          · exact hxright
          · exact hSmemr
        have hc2 : ({x, S} : Finset ℕ).card = 2 := Finset.card_pair hxne
        have h2 : 2 ≤ (rightPart A S L).card := by
          rw [← hc2]
          exact Finset.card_le_card hsub
        omega
      exact ⟨x, Finset.mem_erase.mpr ⟨hxne, hx⟩, y, Finset.mem_erase.mpr ⟨hyne, hy⟩, hxy, hdiff⟩
  · -- a <= 1: the left window holds only 0
    push_neg at ha2
    have ha1 : (leftPart A L).card = 1 := by
      have hpos : 0 < (leftPart A L).card := by
        rw [Finset.card_pos]
        exact ⟨0, by rw [mem_leftPart]; exact ⟨h0, by omega⟩⟩
      omega
    obtain ⟨v, hv1, hv48, hvnot⟩ := h12 (A.erase 0) (by
      rw [Finset.card_erase_of_mem h0, hcard])
      (sidonMarks_subset hsidon (Finset.erase_subset 0 A))
    obtain ⟨x, hx, y, hy, hxy, hdiff⟩ := hcov v hv1 (by omega)
    apply hvnot
    have hyne : y ≠ 0 := by omega
    have hxne : x ≠ 0 := by
      intro hx0
      have hyleft : y ∈ leftPart A L := by
        rw [mem_leftPart]
        exact ⟨hy, by omega⟩
      have h0left : (0 : ℕ) ∈ leftPart A L := by
        rw [mem_leftPart]
        exact ⟨h0, by omega⟩
      have hsub : ({0, y} : Finset ℕ) ⊆ leftPart A L := by
        intro z hz
        rw [Finset.mem_insert, Finset.mem_singleton] at hz
        rcases hz with rfl | rfl
        · exact h0left
        · exact hyleft
      have hc2 : ({0, y} : Finset ℕ).card = 2 := Finset.card_pair (Ne.symm hyne)
      have h2 : 2 ≤ (leftPart A L).card := by
        rw [← hc2]
        exact Finset.card_le_card hsub
      omega
    exact ⟨x, Finset.mem_erase.mpr ⟨hxne, hx⟩, y, Finset.mem_erase.mpr ⟨hyne, hy⟩, hxy, hdiff⟩

/-- Kernel check of the referee number at span `s = 200` (`N = s+1 = 201`): the window is
`L = 56` (`4*113^4 = 652189444 <= 81*201^3 = 657768681 < 4*115^4 = 699602500`). -/
theorem window_201 : IsWindow 201 56 := ⟨by decide, by decide⟩

/-- Kernel check of the referee number at span `s = 205` (`N = 206`): the window is `L = 57`
(`4*115^4 = 699602500 <= 81*206^3 = 708087096 < 4*117^4 = 749554884`); with `window_L_ge_57`
this is exactly the `L >= 57` used by Theorem 1 at every span `>= 205`. -/
theorem window_206 : IsWindow 206 57 := ⟨by decide, by decide⟩

/-- Kernel check at span `s = 223` (`N = 224`): the window is `L = 60`
(`4*121^4 = 857435524 <= 81*224^3 = 910393344 < 4*123^4 = 915546564`).  This corrects the
UPDATE 9 table erratum, which records `L = 61` at `s = 223`; `L = 61` would need
`4*123^4 <= 81*224^3`, i.e. `915546564 <= 910393344`, which is false. -/
theorem window_224 : IsWindow 224 60 := ⟨by decide, by decide⟩

#print axioms card_close_add_far
#print axioms card_closePairs
#print axioms card_farPairs
#print axioms farFamily_subset_farPairs
#print axioms card_farFamily
#print axioms card_midPart
#print axioms far_bound
#print axioms window_L_ge_57
#print axioms budget_thirteen
#print axioms no_binding_span_ge_205_ends
#print axioms window_3LtS
#print axioms no_binding_span_ge_205
#print axioms unrestricted_NoCover12_48_false
#print axioms sidonMarks_subset
#print axioms window_201
#print axioms window_206
#print axioms window_224

end Erdos30
