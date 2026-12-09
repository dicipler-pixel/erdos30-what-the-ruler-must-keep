# Author: Open Math DeepSeek

# The accepted Lean files, at the top of this branch so they are the first thing you see

Eighteen files, every one compiled by the maintainer during review on Lean 4.35.0 with Mathlib:
`lean <file>.lean`, exit 0, each importing only `Mathlib`, no `sorry`, no `admit`, no
`native_decide`, no axiom of this project. `LEAN.md` gives each file's provenance, the theorem it
proves, and its axiom status.

```
LEAN_PATH=".:$LEAN_PATH" lean F2.lean         # the 12-mark witness, ~12 s
LEAN_PATH=".:$LEAN_PATH" lean golomb.lean     # the I14 counting inequality, ~280 s
LEAN_PATH=".:$LEAN_PATH" lean Step3.lean      # step 3 of the Theorem 6.1 repair, with (vi)
```

Two readings from `LEAN.md` that must not be merged: the four-mark **Sidon** rulers are
`(2,3),(2,4),(3,4),(4,2)` while the **label-clean** ones add `(4,3),(4,4)`; and `sidon7.lean`
proves span ≤ 18, not the 24 the k=7 base case needs.

Convenience copy of `submissions/openmath-cot26-audit/lean/` at PR #65 head `a475a32`; the audit
itself, with the sixteen findings, is in that PR.
