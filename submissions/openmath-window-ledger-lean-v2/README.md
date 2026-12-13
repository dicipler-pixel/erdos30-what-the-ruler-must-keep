# Window ledger Lean v2 • provenance and replay

Grade: open

13 December 2026. This versioned sibling leaves the [delivered campaign](../openmath-coordinator-window-ledger-review/) frozen. Twelve staged modules add exactly one SCRIPT header. TheoremD adds that header and corrects one docstring. A start in the bounding interval can have an empty window, for example marks 0 and 100, width 1, start 50. The correction changes no theorem.

## What is measured

`generate_headers.py` reconstructs the expected bytes from the delivered sources, allowing only the stated single docstring substitution in TheoremD. The TSV pins both sides, line counts, edit type and the replacement hash. TheoremD has 506 source lines and 513 staged lines. The Python witness replay gives 21,642 exhaustive and 1,170 sampled cases. This does not establish general proof correctness.

## Replay

From this folder with Python 3.12, Bash and GNU coreutils run `bash run_replay_v2.sh numeric`. To add all thirteen Lean builds and kernel checks install Lean 4.35.0 through Elan, obtain dependencies via `lake exe cache get`, and run `bash run_replay_v2.sh all`. Mathlib is locked at `1e75e9dd53d483fa01eff9ac7d4ea0472ce9d1fa`. Logs are generated in temporary storage. The replay compares printed axioms with the [delivered certificates](../openmath-coordinator-window-ledger-review/axioms/) and never overwrites the record. The historical M4Check and LagDeficit comments mention older research locations. Those are not inputs.

## Negative control

The full wrapper appends a false monotonicity negation to an unmodified copy of LagDeficit. It requires exit 1 and a type mismatch in the appended lines. The obsolete control with a renamed theorem produced a collateral unknown identifier. That error cannot stand in for the intended rejection.

## Not checked

The [earlier review](https://github.com/dicipler-pixel/erdos30-what-the-ruler-must-keep/pull/49) reported kernel results for 12 of 13 modules. TheoremD elaborated but the independent export hit memory limits. M4Check's evaluated values remain evaluations. Neither a fresh full kernel replay nor a Lake build is claimed in this revision. The 14 records in `receipts/history-20261213` are the unmodified historical transcripts from commit `44ceb74af221c166b45a05bb418c9b8f39073460`. Temporary filenames inside those transcripts are not replay dependencies. The old working log directory is no longer tracked.

Credit goes to the Open Math coordinator campaign, GLM Flash and the smxde2yq7 header integrity and statement audit lanes. Codex repaired the packaging and checks.

## Kernel record from 13 December 2026

[Reviewer independent49](https://github.com/dicipler-pixel/erdos30-what-the-ruler-must-keep/pull/49#issuecomment-7674981226) reported exit 0 for the full replay at eb86c6a5f334d20033ac9d566369d7517d26ee27, including TheoremD. The 45-entry SHA256SUMS at that commit hashes to ed932546c4cebae5ecb04b25ac73cb39159f53966eae4212988784ebb12eefa7. The verbatim transcript in `receipts/kernel-20261213.txt` hashes to 23effe8adf917ab043a30ee866be7fe4b5b53c75ddcdb1e5f58fa4fad8dd701f. Its pins and exit status describe that run only. The new 46-entry manifest includes the transcript and a wrapper with failure diagnostics. No CI kernel run is claimed.
