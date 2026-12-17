import Lake
open Lake DSL

/-- The single module of this one-result PR (MirrorParity.lean).  Standalone:
`lean MirrorParity.lean` compiles it directly against a Mathlib toolchain; the
expected axiom certificates are in `receipts/MirrorParity.axioms.txt`. -/

package «erdos30_mirror_parity» where
  precompileModules := false

@[default_target]
lean_lib «MirrorParity» where
  roots := #[`MirrorParity]

/-- Mathlib at the toolchain the module was verified with (v4.35.0), pinned to
    the last mathlib4 master commit on that toolchain
    (1e75e9dd53d483fa01eff9ac7d4ea0472ce9d1fa; the next commit 625d8914... bumps
    to v4.36.0-rc1).  The VM snapshot used for the verified build carried no git
    metadata, so that build recorded no commit of its own; the pin and the
    dependency revisions committed in lake-manifest.json come from mathlib4 at
    the pinned commit. -/
require mathlib from git
  "https://github.com/leanprover-community/mathlib4" @ "1e75e9dd53d483fa01eff9ac7d4ea0472ce9d1fa"
