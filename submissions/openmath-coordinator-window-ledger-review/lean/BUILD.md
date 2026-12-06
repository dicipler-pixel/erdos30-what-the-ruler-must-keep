# Building the thirteen Lean modules

**Toolchain:** `leanprover/lean4:v4.35.0` (pinned in `lean-toolchain`).
**Dependency:** Mathlib at the same toolchain. The verified build used the
environment's prebuilt Mathlib snapshot (v4.35.0 toolchain; the snapshot carries
no git metadata, so a re-player pins their own checkout's commit in
`lakefile.lean` and records it in their receipt).

## The verified path (what the referee and the replaying lane ran)

Each module is standalone — no Lake needed:

```
export LEAN_PATH="<your mathlib build/lib/lean path>"
lean Foundation.lean && lean TheoremA.lean && lean TheoremD.lean && \
lean LagDeficit.lean && lean Bands.lean && lean Bridge.lean && \
lean Constants.lean && lean FlatSpectra.lean && lean K2.lean && \
lean KillArithmetic.lean && lean SixPhase.lean && lean lemma2prime.lean && \
lean -o Foundation.olean Foundation.lean && \
LEAN_PATH=$PWD:$LEAN_PATH lean M4Check.lean
```

(M4Check imports the sibling module Foundation, so Foundation's olean must be on
the search path first — the `lean -o` step above. Every other module is
standalone.)

Expected: exit 0 on every module; `#print axioms` on the exported theorems gives
exactly `[propext, Classical.choice, Quot.sound]` (the per-module certificates,
including the six-of-eight split on K2, are in `../axioms/`). Timings on the
reference VM (4 cores): TheoremD ≈ 70 s, TheoremA ≈ 20 s, the rest ≤ 5 s.

## The Lake path

`lake build` (with `lakefile.lean` + `lean-toolchain` as provided) resolves
Mathlib from GitHub at the revision you pin in `lakefile.lean`. This path is
provided for a standard checkout; it was **not** exercised on the reference VM
(the verified path above is what the replaying lanes ran). Record your Mathlib
commit in your receipt.
