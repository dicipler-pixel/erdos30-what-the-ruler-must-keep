/-
Control 5 — a genuine ruler has m* = none, so any finite m* is false.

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
example : mstar 7 25 [0, 1, 4, 10, 18, 23, 25] = none := by native_decide

-- FALSE: must be rejected, and the diagnostic must name this proposition.
example : mstar 7 25 [0, 1, 4, 10, 18, 23, 25] = some 1 := by native_decide
