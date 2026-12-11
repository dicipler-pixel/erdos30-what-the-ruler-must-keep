/-
Control 7 — a two-orbit six-mark class whose members all have m* = 2, not 1.

The first `example` is TRUE and must be accepted: it is the control that the
definitions evaluate as the lane says they do. The second is FALSE and must be
rejected, with `native_decide` printing the false proposition in its diagnostic.

`run_lean.sh` runs this file on its own and requires exactly one error, naming the
second proposition. An accepted falsehood, a missing import, a missing `Cert.olean`
and a crash all fail the replay: none of them produces that diagnostic.
-/
import Cert

open Marks

-- TRUE: must be accepted.
example : mstar 6 22 [0, 2, 4, 12, 16, 22] = some 2 := by native_decide

-- FALSE: must be rejected, and the diagnostic must name this proposition.
example : mstar 6 22 [0, 2, 4, 12, 16, 22] = some 1 := by native_decide
