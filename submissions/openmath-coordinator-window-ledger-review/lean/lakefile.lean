import Lake
open Lake DSL

/-- The thirteen Lean modules of the window-ledger campaign review
(submissions/openmath-coordinator-window-ledger-review).  Each module is
standalone: `lean <Module>.lean` compiles it directly against a Mathlib
toolchain, and the expected axiom certificates are in `../axioms/`. -/

package «erdos30_review_lean» where
  precompileModules := false

@[default_target]
lean_lib «Erdos30Review» where
  roots := #[`Bands, `Bridge, `Constants, `FlatSpectra, `Foundation, `K2,
             `KillArithmetic, `LagDeficit, `M4Check, `SixPhase, `TheoremA,
             `TheoremD, `lemma2prime]

/-- Mathlib at the toolchain the modules were verified with (v4.35.0).
    Pin the revision to your own Mathlib checkout's commit when replaying:
    the snapshot used for the verified build carries no git metadata, so the
    re-player records the commit they built against (see BUILD.md). -/
require mathlib from git
  "https://github.com/leanprover-community/mathlib4" @ "master"
