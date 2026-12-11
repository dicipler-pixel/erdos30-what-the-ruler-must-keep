import TwoWindow

/- Theorem-level lake-build receipt, TwoWindow half (run with
   `lake env lean receipts/lake_theorems_twowindow.lean` after `lake build`).
   Everything below must elaborate with exit 0. -/

-- (1) full published signatures, with implicit arguments
#check @Erdos30.no_binding_span_ge_205_ends
#check @Erdos30.no_binding_span_ge_205
#check @Erdos30.NoCover12
#check @Erdos30.IsWindow

-- (2) axiom receipts: the FULL theorem, not only _ends
#print axioms Erdos30.no_binding_span_ge_205_ends
#print axioms Erdos30.no_binding_span_ge_205
#print axioms Erdos30.window_3LtS
#print axioms Erdos30.unrestricted_NoCover12_48_false

-- (3) signature probes: both theorems apply at exactly these signatures
example (A : Finset ℕ) (S L : ℕ) (hA : A.Nonempty)
    (h0 : 0 ∈ A) (hS : A.max' hA = S) (hcard : A.card = 13)
    (hsidon : Erdos30.SidonMarks A) (hcov : Erdos30.Covers A L)
    (hspan : 205 ≤ S) (hwin : Erdos30.IsWindow (S + 1) L)
    (h12 : Erdos30.NoCover12 48) : False :=
  Erdos30.no_binding_span_ge_205 A S L hA h0 hS hcard hsidon hcov hspan hwin h12

example (A : Finset ℕ) (S L : ℕ) (hA : A.Nonempty)
    (h0 : 0 ∈ A) (hS : A.max' hA = S) (hcard : A.card = 13)
    (hsidon : Erdos30.SidonMarks A) (hcov : Erdos30.Covers A L)
    (hspan : 205 ≤ S) (hwin : Erdos30.IsWindow (S + 1) L) (h3L : 3 * L < S)
    (ha2 : 2 ≤ (Erdos30.leftPart A L).card)
    (hb2 : 2 ≤ (Erdos30.rightPart A S L).card) : False :=
  Erdos30.no_binding_span_ge_205_ends A S L hA h0 hS hcard hsidon hcov hspan hwin h3L ha2 hb2

-- (4) rounding-drift checks at the top of the census range, at kernel level:
--     L(223) = 60 (the module's window_224, whose docstring records the
--     withdrawn UPDATE 9 erratum) and L(224) = 61 (checked here).
#check @Erdos30.window_224
example : Erdos30.IsWindow 224 60 := Erdos30.window_224
example : Erdos30.IsWindow 225 61 := ⟨by decide, by decide⟩

-- (5) the 12-mark non-Sidon counterexample stays a failing control: the
-- UNRESTRICTED NoCover12 48 is false, witnessed by {0,1,4,6,7,13,21,29,37,45,47,48}.
#check @Erdos30.coveringWitness12
#check @Erdos30.coveringWitness12_card
#check @Erdos30.coveringWitness12_notSidon
#check @Erdos30.covers_coveringWitness12
example : Erdos30.coveringWitness12.card = 12 ∧
    ¬ Erdos30.SidonMarks Erdos30.coveringWitness12 ∧
    Erdos30.Covers Erdos30.coveringWitness12 48 :=
  ⟨Erdos30.coveringWitness12_card, Erdos30.coveringWitness12_notSidon,
    Erdos30.covers_coveringWitness12⟩
