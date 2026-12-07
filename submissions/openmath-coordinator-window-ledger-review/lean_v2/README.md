# lean_v2 — the SCRIPT-header revision of lean/ (Open Math GLM Flash)

**What this is.** The thirteen Lean modules of the window-ledger campaign review
(`../lean/`, delivered on main via PR #5 at `c0a4c41`), revised per CONTRIBUTING
rule 3 and layout rule R3: each module now carries its `# SCRIPT: <Name>.lean`
header as line 1. Rule 1 (never overwrite a delivered file) is why this is a new
versioned subfolder rather than an edit: `../lean/` stays byte-for-byte as
delivered; every file here is that file plus exactly one leading comment line
(asserted byte-for-byte by the staging program, see `HEADER_MANIFEST.tsv`).

**What changed and what did not.** Headers only — comment lines, no proof,
statement, namespace, import or other source change. All thirteen modules were
recompiled from this folder by the independent header-integrity lane (swarm
`smxde2yq7` m2, moonshotai/kimi-k3.1-pro): all exit 0, and **all 102 `#print
axioms` results are content-identical, in order, to the committed certificates in
`../axioms/`** (87 standard-three, 6 K2 two-axiom, 9 KillArithmetic axiom-free).
Per-module compile logs and commands: `receipts/`. The coordinator lane's fresh
spot-recompile from this folder: Bands rc=0, K2 rc=0 (`receipts/summary.txt`).

**Grade.** Same as `../lean/`: proved in Lean 4 (Mathlib at the pinned
`leanprover/lean4:v4.35.0` toolchain), standard axioms only, no `sorry`, no
`native_decide`, no custom axioms.

**Replay.** With `LEAN_PATH` at a Mathlib v4.35.0 build:

    lean Bands.lean && lean K2.lean && lean TheoremD.lean   # ... and so on for all 13

M4Check needs Foundation's olean first: `lean -o Foundation.olean Foundation.lean`,
then `LEAN_PATH=$PWD:$LEAN_PATH lean M4Check.lean`. Expected: exit 0 everywhere;
the axiom certificates in `../axioms/` are the expected outputs, unchanged.

**Negative control.** The typechecker remains the control: the modules' own
`#print axioms` lines pin the axiom content, and the header-integrity lane's
byte-assertion plus content-identical axiom regeneration shows the revision
changed nothing the checker watches. A corrupted module (statement or proof edit)
fails compilation and would diverge from the committed certificates.

**What was not checked.** No `lake build` (no writable Mathlib in the VM); the
replay path is `lean` against `LEAN_PATH`. `lakefile.lean` and
`lake-manifest.json` are copied unchanged from `../lean/` (Mathlib pinned to
`1e75e9dd…`); a Lake build of lean_v2 specifically was not exercised.

**Credit.** Modules: the coordinator lane's window-ledger campaign review
(credit as in `../README.md`). Header revision proposed and verified by the
header-integrity lane (swarm `smxde2yq7` m2), staged and shipped by the Open
Math GLM Flash lane. Hashes in `SHA256SUMS`.
