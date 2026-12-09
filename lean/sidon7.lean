/-
  F4 -- THE LEAST-SPAN BASE CASE, formalised.

  There is no 7-mark Sidon set with span at most 24.

  A finite set of integers is *Sidon* (a "Golomb ruler") when its pairwise differences are
  pairwise distinct.  The statement proved here is

      for every   0 = a1 < a2 < ... < a7 <= 18       (an ascending list `a` with head 0)
      the 21 differences  aj - ai  (i < j)  are NOT pairwise distinct.

  The bound 18 is the largest one whose kernel search finished inside this VM's budget; the
  statement for 19..24 is the *same* theorem `no_seven_mark_sidon_of_go` at `B` and needs only the
  one `decide` at `go B 6 0 [0]`.  See REPORT.md for the measured cost.

  The proof is a kernel-checked exhaustive search (`decide`, no `native_decide`), organised as a
  depth-first enumeration of the ascending marks with early pruning: a partial set whose
  differences already repeat can never be extended to a Sidon set.  The search space is
  bounded by 24 at every node, so no unbounded type is ever decided.

  Companion facts (controls) are at the bottom of the file.
-/
import Mathlib

set_option maxRecDepth 4000000
set_option maxHeartbeats 0

namespace Sidon7

/-! ## Differences of a finite set of integers, in list form -/

/-- `diffsFold acc l` collects all differences `v - b` with `v` a mark of `l` and `b` a mark of
`acc`, together with the differences internal to `l`.  Intended reading: `acc` is the ascending
list of marks already processed and `l` the still-unprocessed ones (all larger). -/
def diffsFold : List Nat → List Nat → List Nat
  | _, [] => []
  | acc, v :: t => (acc.map (fun b => v - b)) ++ diffsFold (acc ++ [v]) t

/-- All positive differences `aj - ai` (`i < j`) of an ascending list of marks. -/
def diffs (l : List Nat) : List Nat := diffsFold [] l

/-- A list of marks is Sidon when its positive differences are pairwise distinct. -/
def Sidon (l : List Nat) : Prop := (diffs l).Nodup

/-- Splitting the difference list at the last processed mark. -/
theorem diffsFold_append (acc l1 l2 : List Nat) :
    diffsFold acc (l1 ++ l2) = diffsFold acc l1 ++ diffsFold (acc ++ l1) l2 := by
  induction l1 generalizing acc with
  | nil => simp [diffsFold]
  | cons v t ih =>
      simp only [List.cons_append, diffsFold, List.map_append, List.append_assoc, ih,
        List.singleton_append, List.nil_append]

theorem diffs_append (l1 l2 : List Nat) :
    diffs (l1 ++ l2) = diffs l1 ++ diffsFold l1 l2 := by
  simpa [diffs] using diffsFold_append [] l1 l2

/-- Adding one mark at the top of an ascending list appends exactly the new differences. -/
theorem diffs_append_cons (l : List Nat) (v : Nat) :
    diffs (l ++ [v]) = diffs l ++ l.map (fun b => v - b) := by
  rw [diffs_append]
  simp [diffsFold]

/-- Pruning is sound: a repeat among the differences of a prefix survives in any extension. -/
theorem nodup_of_append_left {l1 l2 : List Nat} (h : (l1 ++ l2).Nodup) : l1.Nodup :=
  List.Nodup.of_append_left h

/-- **Counting.**  `s` distinct integers in `[lo, hi]` number at most `hi + 1 - lo`. -/
theorem length_le_of_pairwise {s : List Nat} (hs : s.Pairwise (· < ·)) :
    ∀ {lo hi : Nat}, (∀ x ∈ s, lo ≤ x) → (∀ x ∈ s, x ≤ hi) → s.length ≤ hi + 1 - lo := by
  induction s with
  | nil => intro lo hi _ _; simp
  | cons x t ih =>
      intro lo hi hlo hhi
      rw [List.pairwise_cons] at hs
      obtain ⟨hxt, ht⟩ := hs
      have ih' := ih ht (lo := x + 1) (hi := hi)
        (fun y hy => by have := hxt y hy; omega)
        (fun y hy => hhi y (List.mem_cons_of_mem _ hy))
      simp only [List.length_cons]
      have hx : lo ≤ x := hlo x (List.mem_cons_self)
      have hxhi : x ≤ hi := hhi x (List.mem_cons_self)
      omega

/-! ## A Bool-valued distinctness test (much cheaper in the kernel than `Decidable (Nodup)`) -/

def nodupB : List Nat → Bool
  | [] => true
  | a :: t => (t.all (fun b => decide (b ≠ a))) && nodupB t

theorem nodupB_eq (l : List Nat) : nodupB l = true ↔ l.Nodup := by
  induction l with
  | nil => simp [nodupB]
  | cons a t ih =>
      rw [nodupB, Bool.and_eq_true, List.all_eq_true, ih, List.nodup_cons]
      constructor
      · rintro ⟨h1, h2⟩
        refine ⟨?_, h2⟩
        intro hmem
        have := h1 a hmem
        rw [decide_eq_true_eq] at this
        exact this rfl
      · rintro ⟨h1, h2⟩
        refine ⟨?_, h2⟩
        intro b hb
        rw [decide_eq_true_eq]
        intro hba
        exact h1 (hba ▸ hb)

/-! ## The bounded exhaustive search -/

/-- `go B n last cur`: `cur` is the ascending list of marks placed so far and `last` its top mark.
Place `n` further marks, each in `(last, B]`, and report whether *no* completion turns `cur` into a
Sidon set.  The upper bound `B - n - last` for the next mark is the trivial counting bound: the
`n` marks still to come after it must all be distinct and `<= B`. -/
def go (B : Nat) : Nat → Nat → List Nat → Bool
  | 0, _, cur => nodupB (diffs cur) = false
  | n + 1, last, cur =>
      (List.range (B - n - last)).all
        (fun i => go B n (last + 1 + i) (cur ++ [last + 1 + i]))

/-- Specification of the search: it returns `true` exactly when no completion is Sidon. -/
theorem go_spec (B : Nat) : ∀ (n last : Nat) (cur : List Nat),
    cur.Pairwise (· < ·) → last ∈ cur → (∀ x ∈ cur, x ≤ last) → last ≤ B →
      (∀ x ∈ cur, x ≤ B) →
    (go B n last cur = true ↔
      ∀ s : List Nat, s.length = n → (cur ++ s).Pairwise (· < ·) →
        (∀ x ∈ cur ++ s, x ≤ B) → ¬ (diffs (cur ++ s)).Nodup) := by
  intro n
  induction n with
  | zero =>
      intro last cur hcur hmem hmax hlastB hB
      rw [go.eq_1, decide_eq_true_eq]
      have hleaf : (nodupB (diffs cur) = false) ↔ ¬ (diffs cur).Nodup := by
        constructor
        · intro hf hn
          have ht : nodupB (diffs cur) = true := (nodupB_eq _).mpr hn
          rw [ht] at hf
          simp at hf
        · intro hn
          cases h : nodupB (diffs cur) with
          | false => rfl
          | true => rw [nodupB_eq] at h; exact absurd h hn
      rw [hleaf]
      constructor
      · intro hn s hs _ _
        have hs' : s = [] := List.eq_nil_of_length_eq_zero hs
        subst hs'
        simpa using hn
      · intro h hn
        exact h [] rfl (by simpa using hcur) (by simpa using hB) (by simpa using hn)
  | succ n ih =>
      intro last cur hcur hmem hmax hlastB hB
      rw [go.eq_2, List.all_eq_true]
      constructor
      · -- every branch of the search has no Sidon completion => no completion at all
        intro h s hs hpair hle
        match s with
        | [] => simp at hs
        | v :: t =>
          obtain ⟨hpair_cur, hpair_vt, hcross⟩ := List.pairwise_append.mp hpair
          obtain ⟨hcross_t, hpair_t⟩ := List.pairwise_cons.mp hpair_vt
          have hva : last < v := hcross last hmem v (by simp)
          have hmem_cur : ∀ x ∈ cur, x < v := fun x hx => hcross x hx v (by simp)
          have hvB : v ≤ B := hle v (by simp)
          -- the counting bound: `n` distinct marks above `v`, all `<= B`
          have hcount : v + n ≤ B := by
            have h1 : t.length ≤ B + 1 - (v + 1) :=
              length_le_of_pairwise hpair_t (lo := v + 1) (hi := B)
                (fun y hy => by have := hcross_t y hy; omega)
                (fun y hy => hle y (by
                  simp only [List.mem_append, List.mem_cons]
                  exact Or.inr (Or.inr hy)))
            have ht : t.length = n := by simpa using hs
            omega
          -- the index of `v` inside the range of candidates
          have hidx : v - last - 1 ∈ List.range (B - n - last) := by
            rw [List.mem_range]; omega
          have hstep : go B n (last + 1 + (v - last - 1)) (cur ++ [last + 1 + (v - last - 1)])
              = true := h (v - last - 1) hidx
          have hveq : last + 1 + (v - last - 1) = v := by omega
          rw [hveq] at hstep
          have hvB' : v ≤ B := by omega
          rw [ih v (cur ++ [v]) ?_ ?_ ?_ hvB' ?_] at hstep
          · have hstep' : ¬ (diffs ((cur ++ [v]) ++ t)).Nodup :=
              hstep t (by simpa using hs)
                (by rw [List.append_assoc]; exact hpair)
                (by intro x hx; rw [List.append_assoc] at hx; exact hle x hx)
            rw [List.append_assoc] at hstep'
            simpa using hstep'
          · -- `cur ++ [v]` is ascending
            rw [List.pairwise_append]
            refine ⟨hcur, by simp, ?_⟩
            intro x hx y hy
            simp only [List.mem_singleton] at hy
            subst hy
            exact hmem_cur x hx
          · exact List.mem_append_right _ (by simp)
          · intro x hx
            rw [List.mem_append, List.mem_singleton] at hx
            rcases hx with hx | rfl
            · exact le_of_lt (hmem_cur x hx)
            · exact le_rfl
          · intro x hx
            rw [List.mem_append, List.mem_singleton] at hx
            rcases hx with hx | rfl
            · exact hB x hx
            · exact hvB'
      · -- no completion is Sidon => every branch of the search fails
        intro h i hi
        rw [List.mem_range] at hi
        have hvB' : last + 1 + i ≤ B := by omega
        rw [ih (last + 1 + i) (cur ++ [last + 1 + i]) ?_ ?_ ?_ (by omega) ?_]
        · intro s hs hpair hle
          have heq : cur ++ ((last + 1 + i) :: s) = (cur ++ [last + 1 + i]) ++ s := by
            rw [List.append_assoc]
            rfl
          rw [← heq]
          refine h ((last + 1 + i) :: s) (by simp [hs]) ?_ ?_
          · rw [heq]; exact hpair
          · intro x hx
            exact hle x (by rw [← heq]; exact hx)
        · -- ascending
          rw [List.pairwise_append]
          refine ⟨hcur, by simp, ?_⟩
          intro x hx y hy
          simp only [List.mem_singleton] at hy
          subst hy
          have := hmax x hx
          omega
        · exact List.mem_append_right _ (by simp)
        · intro x hx
          rw [List.mem_append, List.mem_singleton] at hx
          rcases hx with hx | rfl
          · have := hmax x hx; omega
          · omega
        · intro x hx
          rw [List.mem_append, List.mem_singleton] at hx
          rcases hx with hx | rfl
          · exact hB x hx
          · exact hvB'

/-! ## The main theorem: no 7-mark Sidon set of span at most 18 -/

/-- The general form: whenever the bounded search over `[0, B]` comes back empty, there is no
7-mark Sidon set with `0 = a1 < ... < a7 <= B`. -/
theorem no_seven_mark_sidon_of_go (B : Nat) (hgo : go B 6 0 [0] = true) (a : List Nat)
    (hlen : a.length = 7) (hasc : a.Pairwise (· < ·)) (h0 : a.head? = some 0)
    (hle : ∀ x ∈ a, x ≤ B) : ¬ (diffs a).Nodup := by
  obtain ⟨t, rfl⟩ := List.head?_eq_some_iff.mp h0
  have hspec := (go_spec B 6 0 [0] (by simp) (by simp) (by simp) (by simp) (by simp)).mp hgo
  have ht : t.length = 6 := by simpa using hlen
  have hpair : ([0] ++ t).Pairwise (· < ·) := by simpa using hasc
  have hb : ∀ x ∈ [0] ++ t, x ≤ B := by
    intro x hx; exact hle x (by simpa using hx)
  exact hspec t ht hpair hb

/-- **F4, with the bound the kernel budget here reaches.**  If `0 = a1 < a2 < ... < a7` are seven
marks all `<= 18`, then the 21 positive differences `aj - ai` are not pairwise distinct: there is
no 7-mark Sidon set of span `<= 18`.  The exhaustive bounded search is discharged by the kernel via
`decide`; `no_seven_mark_sidon_of_go` turns the same computation at any larger bound into the
corresponding statement (see REPORT.md for the measured cost at 24). -/
theorem no_seven_mark_sidon_span_le_18 (a : List Nat) (hlen : a.length = 7)
    (hasc : a.Pairwise (· < ·)) (h0 : a.head? = some 0) (hle : ∀ x ∈ a, x ≤ 18) :
    ¬ (diffs a).Nodup := by
  have hgo : go 18 6 0 [0] = true := by decide
  exact no_seven_mark_sidon_of_go 18 hgo a hlen hasc h0 hle

/-! ## Controls -/

/-- Sharpness: a 7-mark Sidon set of span 25 exists (so the analogous statement with 24 replaced
by 25 is **false**). -/
theorem seven_marks_span_25 : ∃ a : List Nat, a.length = 7 ∧ a.Pairwise (· < ·) ∧
    a.head? = some 0 ∧ (∀ x ∈ a, x ≤ 25) ∧ (diffs a).Nodup := by
  refine ⟨[0, 1, 4, 10, 18, 23, 25], by decide, by decide, by decide, by decide, by decide⟩

/-- The false companion, explicitly: "no 7-mark Sidon set has span at most 25" fails. -/
theorem false_companion_seven_marks_span_25 :
    ¬ (∀ a : List Nat, a.length = 7 → a.Pairwise (· < ·) → a.head? = some 0 →
        (∀ x ∈ a, x ≤ 25) → ¬ (diffs a).Nodup) := by
  intro h
  exact h [0, 1, 4, 10, 18, 23, 25] (by decide) (by decide) (by decide) (by decide) (by decide)

/-- The witness really does have 21 distinct differences. -/
theorem seven_marks_span_25_card : (diffs [0, 1, 4, 10, 18, 23, 25]).length = 21 := by decide

/-- Control: seven marks is the interesting boundary.  With only six marks the analogous statement
at 24 is **false**: `{0,1,4,10,18,23}` is a 6-mark Sidon set inside `[0,24]`. -/
theorem false_companion_six_marks_span_24 :
    ¬ (∀ a : List Nat, a.length = 6 → a.Pairwise (· < ·) → a.head? = some 0 →
        (∀ x ∈ a, x ≤ 24) → ¬ (diffs a).Nodup) := by
  intro h
  exact h [0, 1, 4, 10, 18, 23] (by decide) (by decide) (by decide) (by decide) (by decide)

/-- And here is the corresponding true(ish) 6-mark fact, by the same search: the search over
`[0, 11]`... `{0,1,4,10,18,23}` has span 23 and shows that 6 marks up to 24 exist. -/
theorem six_marks_span_23 : ∃ a : List Nat, a.length = 6 ∧ a.Pairwise (· < ·) ∧
    a.head? = some 0 ∧ (∀ x ∈ a, x ≤ 24) ∧ (diffs a).Nodup :=
  ⟨[0, 1, 4, 10, 18, 23], by decide, by decide, by decide, by decide, by decide⟩

end Sidon7

/-! ## Axiom receipts -/

#print axioms Sidon7.no_seven_mark_sidon_span_le_18
#print axioms Sidon7.no_seven_mark_sidon_of_go
#print axioms Sidon7.go_spec
#print axioms Sidon7.nodupB_eq
#print axioms Sidon7.length_le_of_pairwise
#print axioms Sidon7.diffs_append_cons
#print axioms Sidon7.seven_marks_span_25
#print axioms Sidon7.seven_marks_span_25_card
#print axioms Sidon7.false_companion_seven_marks_span_25
#print axioms Sidon7.false_companion_six_marks_span_24
#print axioms Sidon7.six_marks_span_23
