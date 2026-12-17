-- SCRIPT: MIRROR_PARITY
/-
  Mirror parity for Sidon sets — lane LB1, swarm smxde2z05, member m1.

  Refereed source of the statement (read, not paraphrased from memory): swarm smxdcna2d,
  member m2, `m2/REPORT.md` §2 "(b) Mirror parity — lemma, proof, consequences", and the
  census checks c4/c5 in `m3/REPORT.md` §6.3.  The referee's lemma, verbatim:

    Lemma. Let S ⊂ Z be finite, |S| = k ≥ 3, s = max S, 0 = min S, and S = s - S
    (self-mirror). Then S is not Sidon.

  The referee's proof, which is the proof formalised here: two marks a < b in S with
  a + b ≠ s exist, because otherwise every pair of marks sums to s and three marks
  a < b < c would give a + b = s = b + c, hence a = c.  For that pair, s - b < s - a
  are again marks (self-mirror) and (s - a) - (s - b) = b - a, so the two pairs (a, b)
  and (s - b, s - a) share the difference b - a, and they are different because
  a + b ≠ s.  Hence b - a occurs twice: S is not Sidon.  ∎

  Formalised consequences (all in `Erdos30Mirror`):

  * `not_isSidon_of_self_mirror` — the lemma above, with the hypotheses written out
    (`IsSidon` = distinct differences on increasing pairs; `mirror s S` = the image of
    `x ↦ s - x`; `S.min'`/`S.max'` = min/max, needing the nonemptiness proof `hS`).
  * `not_isSidon_of_self_mirror_bounds` — the same statement with `min S = 0` and
    `max S = s` spelled out as `0 ∈ S`, `s ∈ S`, `∀ x ∈ S, 0 ≤ x ≤ s`; no nonemptiness
    binder, so it can be read against the prose hypothesis by hypothesis.
  * `add_eq_of_mirror_pair` — the referee's decisive step alone: a pair `a < b` and its
    mirror pair `s - b < s - a` inside one Sidon set force `a + b = s`.
  * `not_isSidon_of_self_mirror_span` — the span form: no Sidon set of ≥ 3 marks is
    invariant under `x ↦ (max S - min S) - x`.  This *strengthens* the referee's
    normalised statement (it drops `min S = 0`), and it is flagged as an addition:
    mirror invariance forces `min S = 0`, which is exactly how it is proved here.
  * `isSidon_mirror`, `posDiff_mirror`, `coversUpTo_mirror` — the mirror preserves
    Sidon-ness, the set of positive differences, and coverage of `[1, L]`; hence it
    maps binding sets to binding sets (the referee's "S ↦ s - S preserves Sidon, span,
    the window u, coverage and rho", minus `rho`, which is not formalised here).
  * `even_card_of_involution` — an involution of a finite set without fixed points has
    even cardinality.
  * `mirror_ne_self`, `even_card_sidonFamily`, `even_card_sidonCoveredFamily` — the
    mirror is a fixed-point-free involution on the `k ≥ 3` mark Sidon sets of span `s`
    normalised inside `[0, s]`, and on the subfamily covering `[1, L]`; so every
    complete per-span count is even (the referee's corollary, in the form the recorded
    censuses report: 4, 48, 2, 6, 2, 2, 2, 2, 2, ...).

  Not formalised here (stated in the README): the arithmetic of the prize window that
  turns a span `s` into `u`, and the mirror invariance of `rho`; both are checked
  numerically on the recorded populations instead.
-/
import Mathlib

open Finset

set_option linter.unusedVariables false

namespace Erdos30Mirror

/-! ### Sidon sets, the span mirror, and positive differences -/

/-- `IsSidon S`: distinct increasing pairs of marks have distinct differences, i.e. the
pair-to-difference map is injective on increasing pairs.  For a `k`-mark set this is the
referee's "all `C(k,2)` pairwise differences distinct". -/
def IsSidon (S : Finset ℤ) : Prop :=
  ∀ a ∈ S, ∀ b ∈ S, ∀ c ∈ S, ∀ d ∈ S, a < b → c < d → b - a = d - c → a = c ∧ b = d

/-- `IsSidon` is decidable (a bounded quantifier chain over a finite set), so the small
sanity checks below can be settled by `decide`. -/
instance decidableIsSidon (S : Finset ℤ) : Decidable (IsSidon S) := by
  unfold IsSidon
  infer_instance

/-- The span mirror `x ↦ s - x`, as a map on finite sets of integers. -/
def mirror (s : ℤ) (S : Finset ℤ) : Finset ℤ := S.image (fun x => s - x)

/-- The positive differences of `S`: the differences of increasing pairs of marks. -/
def posDiff (S : Finset ℤ) : Finset ℤ :=
  ((S.product S).filter (fun p => p.1 < p.2)).image (fun p => p.2 - p.1)

/-- `CoversUpTo S L`: every integer `1 ≤ j ≤ L` is a difference of two marks of `S`. -/
def CoversUpTo (S : Finset ℤ) (L : ℤ) : Prop := ∀ j : ℤ, 1 ≤ j → j ≤ L → j ∈ posDiff S

lemma mem_posDiff {S : Finset ℤ} {j : ℤ} :
    j ∈ posDiff S ↔ ∃ a ∈ S, ∃ b ∈ S, a < b ∧ b - a = j := by
  unfold posDiff
  constructor
  · intro h
    obtain ⟨p, hp, hpj⟩ := Finset.mem_image.mp h
    rw [Finset.mem_filter] at hp
    obtain ⟨hp1, hp2⟩ := Finset.mem_product.mp hp.1
    exact ⟨p.1, hp1, p.2, hp2, hp.2, hpj⟩
  · rintro ⟨a, ha, b, hb, hab, hdj⟩
    exact Finset.mem_image.mpr
      ⟨(a, b), Finset.mem_filter.mpr ⟨Finset.mem_product.mpr ⟨ha, hb⟩, hab⟩, hdj⟩

/-! ### The mirror is an involution -/

lemma mirror_mirror (s : ℤ) (S : Finset ℤ) : mirror s (mirror s S) = S := by
  unfold mirror
  rw [Finset.image_image]
  have h : ((fun x : ℤ => s - x) ∘ fun x : ℤ => s - x) = id := by
    funext x
    show s - (s - x) = x
    omega
  rw [h, Finset.image_id]

lemma mirror_mem {s : ℤ} {S : Finset ℤ} (h : mirror s S = S) {x : ℤ} (hx : x ∈ S) :
    s - x ∈ S := by
  have h1 : s - x ∈ mirror s S := Finset.mem_image_of_mem _ hx
  rwa [h] at h1

lemma card_mirror (s : ℤ) (S : Finset ℤ) : (mirror s S).card = S.card := by
  unfold mirror
  exact Finset.card_image_of_injective _ (fun x y h => by omega)

/-! ### Two marks with a pair sum different from `s`

The referee's first step: with at least three marks, some increasing pair does not sum
to `s`.  In the normalised setting (`min S = 0`, `max S = s`) an interior mark `c`
already gives the pair `(0, c)`, because `0 + c = c ≠ s`. -/

/-- With `3 ≤ #S`, `min S = 0` and `max S = s` there is an interior mark `0 < c < s`. -/
lemma exists_interior {S : Finset ℤ} {s : ℤ} (hS : S.Nonempty) (hmin : S.min' hS = 0)
    (hmax : S.max' hS = s) (hcard : 3 ≤ S.card) : ∃ c ∈ S, 0 < c ∧ c < s := by
  have h0 : (0 : ℤ) ∈ S := hmin ▸ Finset.min'_mem S hS
  have hs : s ∈ S := hmax ▸ Finset.max'_mem S hS
  have hlow : ∀ x ∈ S, 0 ≤ x := by
    intro x hx
    have := Finset.min'_le S x hx
    omega
  have hhigh : ∀ x ∈ S, x ≤ s := by
    intro x hx
    have := Finset.le_max' S x hx
    omega
  have hsne : s ≠ 0 := by
    intro hs0
    have hsub : S ⊆ {(0 : ℤ)} := by
      intro x hx
      simp only [Finset.mem_singleton]
      have h1 := hlow x hx
      have h2 := hhigh x hx
      omega
    have hle : S.card ≤ 1 := by
      have h := Finset.card_le_card hsub
      simpa using h
    omega
  have h0erase : (0 : ℤ) ∈ S.erase s := Finset.mem_erase.mpr ⟨hsne.symm, h0⟩
  have hcard1 : 2 ≤ (S.erase s).card := by
    rw [Finset.card_erase_of_mem hs]
    omega
  have hcard2 : 1 ≤ ((S.erase s).erase 0).card := by
    rw [Finset.card_erase_of_mem h0erase]
    omega
  obtain ⟨c, hc⟩ := Finset.card_pos.mp (by omega : 0 < ((S.erase s).erase 0).card)
  obtain ⟨hc0, hcIn⟩ := Finset.mem_erase.mp hc
  obtain ⟨hcs, hcS⟩ := Finset.mem_erase.mp hcIn
  exact ⟨c, hcS, by have := hlow c hcS; omega, by have := hhigh c hcS; omega⟩

/-- The referee's first step, normalised: two marks `a < b` with `a + b ≠ s` exist. -/
lemma exists_pair_add_ne {S : Finset ℤ} {s : ℤ} (hS : S.Nonempty) (hmin : S.min' hS = 0)
    (hmax : S.max' hS = s) (hcard : 3 ≤ S.card) :
    ∃ a ∈ S, ∃ b ∈ S, a < b ∧ a + b ≠ s := by
  obtain ⟨c, hcS, hc0, hcs⟩ := exists_interior hS hmin hmax hcard
  have h0 : (0 : ℤ) ∈ S := hmin ▸ Finset.min'_mem S hS
  exact ⟨0, h0, c, hcS, hc0, by omega⟩

/-! ### The mirror-parity lemma -/

/-- The referee's decisive step: if a Sidon set `S` contains an increasing pair `a < b` and
also its mirror pair `s - b < s - a`, then `a + b = s`.  So a pair with `a + b ≠ s` would
have its difference `b - a` repeated, at `(a, b)` and at `(s - b, s - a)`. -/
lemma add_eq_of_mirror_pair {S : Finset ℤ} {s : ℤ} (hSidon : IsSidon S) {a b : ℤ}
    (ha : a ∈ S) (hb : b ∈ S) (hab : a < b) (hab' : s - b ∈ S) (hba' : s - a ∈ S) :
    a + b = s := by
  have hlt : s - b < s - a := by omega
  have hdiff : b - a = (s - a) - (s - b) := by omega
  obtain ⟨h1, _⟩ := hSidon a ha b hb (s - b) hab' (s - a) hba' hab hlt hdiff
  omega

/-- **Mirror-parity lemma** (referee: smxdcna2d m2, §2(b)).  Let `S` be a finite set of
integers with `0 = min S`, `s = max S`, `3 ≤ #S`, and suppose `S` is self-mirror,
`S = s - S`.  Then `S` is not Sidon. -/
theorem not_isSidon_of_self_mirror {S : Finset ℤ} {s : ℤ} (hS : S.Nonempty)
    (hmin : S.min' hS = 0) (hmax : S.max' hS = s) (hmirror : mirror s S = S)
    (hcard : 3 ≤ S.card) : ¬ IsSidon S := by
  intro hSidon
  obtain ⟨a, haS, b, hbS, hab, habne⟩ := exists_pair_add_ne hS hmin hmax hcard
  have hsa : s - a ∈ S := mirror_mem hmirror haS
  have hsb : s - b ∈ S := mirror_mem hmirror hbS
  have := add_eq_of_mirror_pair hSidon haS hbS hab hsb hsa
  omega

/-- The same lemma with the normalisation `min S = 0`, `max S = s` spelled out as the two
facts it consists of: the endpoints are marks and every mark lies between them.  This form
carries no nonemptiness proof argument, and is equivalent to `S.min' = 0 ∧ S.max' = s`. -/
theorem not_isSidon_of_self_mirror_bounds {S : Finset ℤ} {s : ℤ} (h0 : (0 : ℤ) ∈ S)
    (hs : s ∈ S) (hlow : ∀ x ∈ S, 0 ≤ x) (hhigh : ∀ x ∈ S, x ≤ s)
    (hmirror : mirror s S = S) (hcard : 3 ≤ S.card) : ¬ IsSidon S := by
  have hne : S.Nonempty := ⟨0, h0⟩
  have hmin : S.min' hne = 0 := by
    refine le_antisymm ?_ ?_
    · have h := Finset.min'_le S 0 h0
      omega
    · have hmem := Finset.min'_mem S hne
      have h := hlow _ hmem
      omega
  have hmax : S.max' hne = s := by
    refine le_antisymm ?_ ?_
    · have hmem := Finset.max'_mem S hne
      have h := hhigh _ hmem
      omega
    · have h := Finset.le_max' S s hs
      omega
  exact not_isSidon_of_self_mirror hne hmin hmax hmirror hcard

/-- The span form of the lemma: no Sidon set with `3 ≤ #S` is invariant under
`x ↦ (max S - min S) - x`.  This drops the referee's normalisation `min S = 0`; it is a
strengthening, and mirror invariance is what forces `min S = 0`. -/
theorem not_isSidon_of_self_mirror_span {S : Finset ℤ} (hS : S.Nonempty)
    (hmirror : mirror (S.max' hS - S.min' hS) S = S) (hcard : 3 ≤ S.card) :
    ¬ IsSidon S := by
  have hmin0 : S.min' hS = 0 := by
    have hm : S.min' hS ∈ S := Finset.min'_mem S hS
    have hM : S.max' hS ∈ S := Finset.max'_mem S hS
    have h1 : (S.max' hS - S.min' hS) - S.min' hS ∈ S := mirror_mem hmirror hm
    have h2 : (S.max' hS - S.min' hS) - S.max' hS ∈ S := mirror_mem hmirror hM
    have h3 : (S.max' hS - S.min' hS) - S.min' hS ≤ S.max' hS := Finset.le_max' S _ h1
    have h4 : S.min' hS ≤ (S.max' hS - S.min' hS) - S.max' hS := Finset.min'_le S _ h2
    omega
  exact not_isSidon_of_self_mirror hS hmin0 (by omega) hmirror hcard

/-! ### Invariance of Sidon-ness, of the positive difference set, and of coverage -/

lemma isSidon_mirror {s : ℤ} {S : Finset ℤ} (h : IsSidon S) : IsSidon (mirror s S) := by
  intro a ha b hb c hc d hd hab hcd hdiff
  obtain ⟨a', ha', rfl⟩ := Finset.mem_image.mp ha
  obtain ⟨b', hb', rfl⟩ := Finset.mem_image.mp hb
  obtain ⟨c', hc', rfl⟩ := Finset.mem_image.mp hc
  obtain ⟨d', hd', rfl⟩ := Finset.mem_image.mp hd
  have hba : b' < a' := by omega
  have hdc : d' < c' := by omega
  have hkey : a' - b' = c' - d' := by omega
  obtain ⟨hbd, hac⟩ := h b' hb' a' ha' d' hd' c' hc' hba hdc hkey
  exact ⟨by omega, by omega⟩

/-- The mirror preserves the set of positive differences exactly. -/
lemma posDiff_mirror (s : ℤ) (S : Finset ℤ) : posDiff (mirror s S) = posDiff S := by
  ext j
  rw [mem_posDiff, mem_posDiff]
  constructor
  · rintro ⟨a, ha, b, hb, hab, hdj⟩
    obtain ⟨a', ha', haeq⟩ := Finset.mem_image.mp ha
    obtain ⟨b', hb', hbeq⟩ := Finset.mem_image.mp hb
    exact ⟨b', hb', a', ha', by omega, by omega⟩
  · rintro ⟨a, ha, b, hb, hab, hdj⟩
    exact ⟨s - b, Finset.mem_image_of_mem _ hb, s - a, Finset.mem_image_of_mem _ ha,
      by omega, by omega⟩

/-- Coverage of `[1, L]` is mirror-invariant: binding sets map to binding sets. -/
lemma coversUpTo_mirror {s L : ℤ} {S : Finset ℤ} (h : CoversUpTo S L) :
    CoversUpTo (mirror s S) L := by
  intro j h1 h2
  rw [posDiff_mirror]
  exact h j h1 h2

/-! ### Fixed-point-free involutions have even cardinality -/

/-- A fixed-point-free involution of a finite set has even cardinality.  (Proof by
strong induction: remove an orbit `{x, f x}`; the remaining set is invariant.) -/
lemma even_card_of_involution {α : Type*} [DecidableEq α] {A : Finset α} {f : α → α}
    (hinv : ∀ x, f (f x) = x) (hmaps : ∀ x ∈ A, f x ∈ A) (hfix : ∀ x ∈ A, f x ≠ x) :
    Even A.card := by
  revert hmaps hfix
  refine Finset.strongInductionOn (p := fun A => (∀ x ∈ A, f x ∈ A) →
    (∀ x ∈ A, f x ≠ x) → Even A.card) A ?_
  intro A ih hmaps hfix
  rcases A.eq_empty_or_nonempty with rfl | ⟨x, hx⟩
  · exact ⟨0, by simp⟩
  · have hyA : f x ∈ A := hmaps x hx
    have hxy : f x ≠ x := hfix x hx
    have hy : f x ∈ A.erase x := Finset.mem_erase.mpr ⟨hxy, hyA⟩
    set A' : Finset α := (A.erase x).erase (f x) with hA'
    have hsub : A' ⊆ A := by
      intro z hz
      rw [hA'] at hz
      exact (Finset.mem_erase.mp (Finset.mem_erase.mp hz).2).2
    have hne : A' ≠ A := by
      intro h
      have hxA : x ∈ A' := h ▸ hx
      rw [hA'] at hxA
      exact (Finset.mem_erase.mp (Finset.mem_erase.mp hxA).2).1 rfl
    have hlt : A' ⊂ A := Finset.ssubset_iff_subset_ne.mpr ⟨hsub, hne⟩
    have hmaps' : ∀ z ∈ A', f z ∈ A' := by
      intro z hz
      have hzA' := hz
      rw [hA'] at hzA'
      obtain ⟨hzf, hzEx⟩ := Finset.mem_erase.mp hzA'
      obtain ⟨hzx, hzA⟩ := Finset.mem_erase.mp hzEx
      have hfzA : f z ∈ A := hmaps z hzA
      refine Finset.mem_erase.mpr ⟨?_, Finset.mem_erase.mpr ⟨?_, hfzA⟩⟩
      · intro h
        have hzx' : z = x := by
          calc z = f (f z) := (hinv z).symm
            _ = f (f x) := by rw [h]
            _ = x := hinv x
        exact hzx hzx'
      · intro h
        have hzfx : z = f x := by
          calc z = f (f z) := (hinv z).symm
            _ = f x := by rw [h]
        exact hzf hzfx
    have hfix' : ∀ z ∈ A', f z ≠ z := fun z hz => hfix z (hsub hz)
    obtain ⟨m, hm⟩ := ih A' hlt hmaps' hfix'
    have h2 : 2 ≤ A.card := Finset.one_lt_card.mpr ⟨f x, hyA, x, hx, hxy⟩
    have hcardA : (A.erase x).card = A.card - 1 := Finset.card_erase_of_mem hx
    have hcardA' : A'.card = (A.erase x).card - 1 := Finset.card_erase_of_mem hy
    have hcard : A.card = A'.card + 2 := by omega
    refine ⟨m + 1, ?_⟩
    omega

/-! ### The mirror as a fixed-point-free involution on the normalised per-span family -/

/-- The `k`-mark Sidon sets of span `s`, normalised to `[0, s]` with both endpoints:
the family whose cardinality is the per-span census count. -/
noncomputable def sidonFamily (s : ℤ) (k : ℕ) : Finset (Finset ℤ) := by
  classical
  exact (Finset.Icc (0 : ℤ) s).powerset.filter
    (fun T => T.card = k ∧ (0 : ℤ) ∈ T ∧ s ∈ T ∧ IsSidon T)

lemma mem_sidonFamily {s : ℤ} {k : ℕ} {T : Finset ℤ} :
    T ∈ sidonFamily s k ↔
      T ⊆ Finset.Icc (0 : ℤ) s ∧ T.card = k ∧ (0 : ℤ) ∈ T ∧ s ∈ T ∧ IsSidon T := by
  classical
  unfold sidonFamily
  rw [Finset.mem_filter, Finset.mem_powerset]

lemma mem_sidonFamily_mirror {s : ℤ} {k : ℕ} {T : Finset ℤ}
    (hT : T ∈ sidonFamily s k) : mirror s T ∈ sidonFamily s k := by
  rw [mem_sidonFamily] at hT ⊢
  obtain ⟨hsub, hcard, h0, hs, hsid⟩ := hT
  refine ⟨?_, ?_, ?_, ?_, ?_⟩
  · intro x hx
    obtain ⟨t, ht, htx⟩ := Finset.mem_image.mp hx
    have ht' := hsub ht
    rw [Finset.mem_Icc] at ht' ⊢
    omega
  · rw [card_mirror, hcard]
  · have h : s - s ∈ mirror s T := Finset.mem_image_of_mem (fun y : ℤ => s - y) hs
    have h' : s - s = (0 : ℤ) := by omega
    rwa [h'] at h
  · have h : s - 0 ∈ mirror s T := Finset.mem_image_of_mem (fun y : ℤ => s - y) h0
    have h' : s - 0 = s := by omega
    rwa [h'] at h
  · exact isSidon_mirror hsid

/-- The mirror has no fixed point on the `k ≥ 3` mark family: this is the lemma again. -/
lemma mirror_ne_self {s : ℤ} {k : ℕ} (hk : 3 ≤ k) {T : Finset ℤ}
    (hT : T ∈ sidonFamily s k) : mirror s T ≠ T := by
  rw [mem_sidonFamily] at hT
  obtain ⟨hsub, hcard, h0, hs, hsid⟩ := hT
  intro hfix
  have hne : T.Nonempty := ⟨0, h0⟩
  have hmin : T.min' hne = 0 := by
    refine le_antisymm ?_ ?_
    · have h := Finset.min'_le T 0 h0
      omega
    · have hmem := Finset.min'_mem T hne
      have h := hsub hmem
      rw [Finset.mem_Icc] at h
      omega
  have hmax : T.max' hne = s := by
    refine le_antisymm ?_ ?_
    · have hmem := Finset.max'_mem T hne
      have h := hsub hmem
      rw [Finset.mem_Icc] at h
      omega
    · have h := Finset.le_max' T s hs
      omega
  exact not_isSidon_of_self_mirror hne hmin hmax hfix (by omega) hsid

/-- **Corollary (referee).**  At every span `s` and every `k ≥ 3`, the number of `k`-mark
Sidon sets with `min = 0`, `max = s` is even: complete per-span counts are even. -/
theorem even_card_sidonFamily {s : ℤ} {k : ℕ} (hk : 3 ≤ k) :
    Even (sidonFamily s k).card :=
  even_card_of_involution (f := mirror s)
    (fun T => mirror_mirror s T)
    (fun T hT => mem_sidonFamily_mirror hT)
    (fun T hT => mirror_ne_self hk hT)

/-- The same family cut down by a mirror-invariant condition (`CoversUpTo T L`): the
binding sets at span `s` for `L = u - 1` are of this shape, so their counts are even
too. -/
noncomputable def sidonCoveredFamily (s L : ℤ) (k : ℕ) : Finset (Finset ℤ) := by
  classical
  exact (sidonFamily s k).filter (fun T => CoversUpTo T L)

/-- **Corollary (referee, binding form).**  At every span `s`, every `L` and every
`k ≥ 3`, the number of `k`-mark Sidon sets with `min = 0`, `max = s` whose difference set
covers `[1, L]` is even. -/
theorem even_card_sidonCoveredFamily {s L : ℤ} {k : ℕ} (hk : 3 ≤ k) :
    Even (sidonCoveredFamily s L k).card := by
  classical
  refine even_card_of_involution (f := mirror s) (fun T => mirror_mirror s T) ?_ ?_
  · intro T hT
    unfold sidonCoveredFamily at hT ⊢
    rw [Finset.mem_filter] at hT ⊢
    exact ⟨mem_sidonFamily_mirror hT.1, coversUpTo_mirror hT.2⟩
  · intro T hT
    unfold sidonCoveredFamily at hT
    rw [Finset.mem_filter] at hT
    exact mirror_ne_self hk hT.1

/-! ### Sharpness and sanity checks at `k = 2` and `k = 3` -/

/-- Sharpness (the referee's remark): `{0, s}` is a self-mirror Sidon set, so `k ≥ 3`
cannot be lowered. -/
theorem sharp_k2 : IsSidon ({0, 5} : Finset ℤ) ∧ mirror 5 {0, 5} = {0, 5} := by
  refine ⟨?_, ?_⟩ <;> decide

/-- The smallest self-mirror `3`-set is not Sidon: the difference `1` occurs twice. -/
theorem not_sidon_zero_one_two : ¬ IsSidon ({0, 1, 2} : Finset ℤ) := by decide

#print axioms Erdos30Mirror.exists_interior
#print axioms Erdos30Mirror.exists_pair_add_ne
#print axioms Erdos30Mirror.add_eq_of_mirror_pair
#print axioms Erdos30Mirror.not_isSidon_of_self_mirror
#print axioms Erdos30Mirror.not_isSidon_of_self_mirror_bounds
#print axioms Erdos30Mirror.not_isSidon_of_self_mirror_span
#print axioms Erdos30Mirror.isSidon_mirror
#print axioms Erdos30Mirror.posDiff_mirror
#print axioms Erdos30Mirror.coversUpTo_mirror
#print axioms Erdos30Mirror.card_mirror
#print axioms Erdos30Mirror.mirror_mirror
#print axioms Erdos30Mirror.even_card_of_involution
#print axioms Erdos30Mirror.mirror_ne_self
#print axioms Erdos30Mirror.even_card_sidonFamily
#print axioms Erdos30Mirror.even_card_sidonCoveredFamily
#print axioms Erdos30Mirror.sharp_k2
#print axioms Erdos30Mirror.not_sidon_zero_one_two

end Erdos30Mirror
