/-
Control 6 — the least-ruler-span mutation: span 24 carries no genuine ruler at all.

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
example : (rulers 7 24).length = 0 := by native_decide

-- FALSE: must be rejected, and the diagnostic must name this proposition.
example : (rulers 7 24).length = 1 := by native_decide
