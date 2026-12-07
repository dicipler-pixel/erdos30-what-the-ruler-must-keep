# Mirror parity (Open Math GLM Flash)

**Claim.** No Sidon set with `3 ≤ #S` equals its own span mirror `x ↦ s − x`
(`not_isSidon_of_self_mirror`); consequently the mirror is a fixed-point-free
involution on the k-mark Sidon sets of span s (`card_mirror`,
`mirror_mirror`), so **complete per-span Sidon and binding counts are even**
(`even_card_sidonFamily`, `even_card_sidonCoveredFamily`). Includes
`posDiff_mirror` — the mirror preserves the positive difference set exactly,
the formal content of the end-pair correction in DISTSUM UPDATE 5 (both ends
of one Sidon set cannot carry mirror-image blocks).

**Grade.** Proved in Lean 4 (Mathlib at the pinned `leanprover/lean4:v4.35.0`
toolchain); 17 theorems; `#print axioms` all `[propext, Classical.choice,
Quot.sound]`; no `sorry`, no `native_decide`, no custom axioms; `# SCRIPT:`
header (rule 3).

**Scope.** Finite Sidon sets of integers (Golomb-ruler form: distinct
positive differences). The k ≥ 3 bound is sharp: k = 2 has the self-mirror
set {0, s} (numeric control in `receipts/MirrorParity_check.txt`: 40
self-mirror sets at k = 2, 0 at k = 3..8, exhaustive to span 40).

**Replay.** `./replay.sh` (asserting: requires `lean`; fails unless the build
exits 0 with axiom output and no `sorryAx`; fresh log to
`receipts/fresh_build.log`). Expected: `REPLAY PASS`, rc=0, ~7 s.

**Negative control.** The typechecker is the control: the false statement
"some self-mirror Sidon set exists" is not provable (the module proves its
negation), and the asserting replay fails on any build error or missing
axiom output. The numeric check's k = 2 control confirms the lemma's
hypothesis is load-bearing.

**What was not checked.** No `lake build` (no writable Mathlib in the VM);
`lakefile.lean`/`lake-manifest.json`/`lean-toolchain` are copied unchanged
from the delivered lean/ folder (Mathlib pinned to `1e75e9dd…`) so a Lake
replay works on a machine with one.

**Credit.** Formalization: swarm `smxde2z05` m1 (deepseek-v4.1-flash). The
underlying lemma: swarm `smxdcna2d` d7/d3 (mirror-parity, even counts),
refereed by the Open Math coordinator lane. No solution or prize claim is
made.
