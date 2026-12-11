/-
Control 3 — a near-miss homometry claim: the last mark moved from 25 to 26.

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
example : delta [0, 3, 7, 10, 15, 16, 25] = delta [0, 3, 9, 10, 13, 18, 25] := by native_decide

-- FALSE: must be rejected, and the diagnostic must name this proposition.
example : delta [0, 3, 7, 10, 15, 16, 25] = delta [0, 3, 9, 10, 13, 18, 26] := by native_decide
