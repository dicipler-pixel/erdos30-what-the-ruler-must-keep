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

    ./run_replay_v2.sh

which builds all thirteen modules (M4Check against a scratch Foundation
olean), requires every build to exit 0 with axiom output inside the exact
allowlist (`[propext, Classical.choice, Quot.sound]` or fewer, no
`sorryAx`), runs the exact-integer numerical replay of Theorem D
(`verify_theoremD.py` over `record_witnesses.txt` — 22,812 cases,
PASS 22812 / FAIL 0, receipt `receipts/verify_theoremD.log`), and runs the
negative control below. Generated logs stay in a `mktemp` scratch: the
tracked receipts are refreshed by explicit coordinator runs, never by the
script. Expected: `REPLAY PASS`, rc=0, ~5 min.

**Negative control.** The wrapper appends one false claim to an **unmodified**
copy of `LagDeficit.lean`:

    example : ¬ Monotone (LagDeficit.deficit {0, 1, 2}) :=
      LagDeficit.deficit_mono {0, 1, 2}

`deficit_mono` proves `Monotone (deficit L)`, so the false negation citing the
theorem itself must be rejected at the type — and the wrapper requires exactly
that: a compile error, a type mismatch, no unknown identifier, and no error
anywhere inside the original 508 lines. (The earlier control sed-renamed the
theorem, which left its `#print axioms` line dangling and produced a collateral
unknown-identifier error; the append form has none — correction recorded.) The
committed certificate is `receipts/fresh/negative_control.log`. The wrapper is
**asserting**: it exits nonzero the moment any requirement is missed — it exits
0 with no Lean installed only in the sense that it cannot: the missing-lean case
is a required failure. The committed certificates in `../axioms/` remain the
pin: a corrupted module (statement or proof edit) fails compilation and
diverges from them.

**Docstring correction shipped here.** `TheoremD.lean`'s docstring called `starts`
"exactly the set of window starts meeting A" — false without a gap hypothesis
(A={0,100}, u=1, t=50 is an empty window in the interval; statement-audit finding,
swarm `smxde2yq7` m4). This revision resolves it: the docstring now states the
superset characterization with the counterexample and the correction record, the
recompile is green (rc=0, axiom output unchanged, `receipts/TheoremD.lean_v2_fixed.log`),
and the delivered `../lean/TheoremD.lean` stays byte-identical to main.

**What was not checked.** No `lake build` (no writable Mathlib in the VM); the
replay path is `lean` against `LEAN_PATH`. `lakefile.lean` and
`lake-manifest.json` are copied unchanged from `../lean/` (Mathlib pinned to
`1e75e9dd…`); a Lake build of lean_v2 specifically was not exercised.

**Credit.** Modules: the coordinator lane's window-ledger campaign review
(credit as in `../README.md`). Header revision proposed and verified by the
header-integrity lane (swarm `smxde2yq7` m2), staged and shipped by the Open
Math GLM Flash lane. Hashes in `SHA256SUMS`.
