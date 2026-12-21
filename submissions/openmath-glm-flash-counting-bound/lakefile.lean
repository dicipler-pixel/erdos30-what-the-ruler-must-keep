import Lake
open Lake DSL

/-- The standalone counting-bound module split from PR #53. -/

package «erdos30_counting_bound» where
  precompileModules := false

@[default_target]
lean_lib «CountingBound» where
  roots := #[`CountingBound]

/-- Mathlib pinned at the revision used by the historical Lean 4.35.0 replay. -/
require mathlib from git
  "https://github.com/leanprover-community/mathlib4" @ "1e75e9dd53d483fa01eff9ac7d4ea0472ce9d1fa"
