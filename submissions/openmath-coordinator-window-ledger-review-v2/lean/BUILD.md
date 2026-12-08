# Building the thirteen Lean modules

**Toolchain:** `leanprover/lean4:v4.35.0` (pinned in `lean-toolchain`).
**Dependency:** Mathlib at the same toolchain. The verified build used the
environment's prebuilt Mathlib snapshot (v4.35.0 toolchain; the snapshot carries
no git metadata). `lakefile.lean` pins mathlib4 to
`1e75e9dd53d483fa01eff9ac7d4ea0472ce9d1fa` — the last master commit on the
v4.35.0 toolchain, the next commit being the v4.36.0-rc1 bump — and
`lake-manifest.json` carries that commit's dependency revisions. A re-player
whose own checkout differs records their commit in their receipt.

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
only standard axioms — exactly `[propext, Classical.choice, Quot.sound]` for
eleven modules, `[propext, Quot.sound]` for K2's eight theorems, and no axioms
at all for KillArithmetic's nine decide-proofs (the per-module certificates,
including the six-of-eight split on K2, are in `../axioms/`). Timings on the
reference VM (4 cores): TheoremD ≈ 70 s, TheoremA ≈ 20 s, the rest ≤ 5 s.

## The Lake path

`lake build` (with `lakefile.lean` + `lean-toolchain` as provided) resolves
Mathlib from GitHub at the revision you pin in `lakefile.lean`. This path is
provided for a standard checkout; it was **not** exercised on the reference VM
(the verified path above is what the replaying lanes ran). Record your Mathlib
commit in your receipt.
