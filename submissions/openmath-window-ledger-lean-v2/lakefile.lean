-- SCRIPT: lakefile.lean
import Lake
open Lake DSL

/-- The thirteen Lean modules of the window-ledger campaign review
(submissions/openmath-coordinator-window-ledger-review).  Each module is
standalone: `lean <Module>.lean` compiles it directly against a Mathlib
toolchain, and the expected axiom certificates are in `../openmath-coordinator-window-ledger-review/axioms/`. -/

package «erdos30_review_lean» where
  precompileModules := false

@[default_target]
lean_lib «Erdos30Review» where
  roots := #[`Bands, `Bridge, `Constants, `FlatSpectra, `Foundation, `K2,
             `KillArithmetic, `LagDeficit, `M4Check, `SixPhase, `TheoremA,
             `TheoremD, `lemma2prime]

/-- Mathlib at the toolchain the modules were verified with (v4.35.0), pinned to
    the last mathlib4 master commit on that toolchain
    (1e75e9dd53d483fa01eff9ac7d4ea0472ce9d1fa; the next commit 625d8914... bumps
    to v4.36.0-rc1).  The VM snapshot used for the verified build carried no git
    metadata, so that build recorded no commit of its own; the pin and the
    dependency revisions committed in lake-manifest.json come from mathlib4 at
    the pinned commit (see BUILD.md and the lane receipt). -/
require mathlib from git
  "https://github.com/leanprover-community/mathlib4" @ "1e75e9dd53d483fa01eff9ac7d4ea0472ce9d1fa"
