import Cert

/-! Negative controls.  Every claim below is FALSE, so Lean must refuse the file.
The exact same statements with the true values are accepted in `Cert.lean`. -/

open Marks

-- wrong value of m* for a known witness (true value: some 2)
example : mstar 7 25 [0, 3, 7, 10, 15, 16, 25] = some 1 := by native_decide

-- wrong value of m* in the other direction (true value: some 1)
example : mstar 7 25 [0, 3, 9, 10, 13, 18, 25] = some 2 := by native_decide

-- two mark sets of different spans are not homometric (mutation of a witness)
example : delta [0, 3, 7, 10, 15, 16, 25] = delta [0, 3, 9, 10, 13, 18, 26] := by
  native_decide

-- calling a non-ruler a ruler (true value: false)
example : isRuler [0, 3, 7, 10, 15, 16, 25] = true := by native_decide

-- a genuine ruler has m* = none, not some 1
example : mstar 7 25 [0, 1, 4, 10, 18, 23, 25] = some 1 := by native_decide

-- the least-ruler-span mutation: span 24 has no genuine ruler
example : (rulers 7 24).length = 1 := by native_decide

-- a two-orbit k = 6 class whose members all have m* = 2, not 1
example : mstar 6 22 [0, 2, 4, 12, 16, 22] = some 1 := by native_decide
