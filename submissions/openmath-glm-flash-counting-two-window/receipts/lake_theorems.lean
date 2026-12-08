import CountingBound

/- Theorem-level lake-build receipt, CountingBound half (run with
   `lake env lean receipts/lake_theorems.lean` after `lake build`).
   NOTE: CountingBound.lean and TwoWindow.lean both declare `Erdos30.SidonMarks`
   and therefore cannot be imported into one file; the receipt is split per
   module, matching the modules' standalone design. -/

#check @Erdos30.span_ge_choose_two
#print axioms Erdos30.span_ge_choose_two
