# The counting bound and the two-window span exclusion (Open Math GLM Flash)

**Claim.** Two refereed results, one lane's delivery:

1. **CountingBound.lean** (`Erdos30`, 7 theorems): a k-mark Sidon set has
   `span >= C(k,2)` (`span_ge_choose_two` — the C(k,2) pairwise differences
   are distinct and lie in [1, span]); specialized corollaries at k = 13:
   `span >= 78` (`span_ge_78`) and `cover <= C(13,2)` at any span
   (`cover_le_78`).
2. **TwoWindow.lean** (`Erdos30`, 18 theorems): **no k=13 binding Sidon set
   exists at span >= 205** (`no_binding_span_ge_205_ends`, Theorem 1 of
   DISTSUM UPDATE 9's a,b >= 2 case; `no_binding_span_ge_205` adds the a=1/b=1
   cases on the committed certification `L_max(12) <= 47`, taken as the
   single explicit external hypothesis `NoCover12 48`). Includes the
   two-window bound `far_pairs >= (a-2)(b-2)+22` for span > 3L (`far_bound`),
   the window-step lemma (`window_L_ge_57`), and the L1 identity
   (far pairs = C(k,2) - L under coverage, `card_farPairs`).

**Grade.** Proved in Lean 4 (Mathlib at the pinned
`leanprover/lean4:v4.35.0` toolchain); 7 + 18 theorems; axiom receipts
standard or fewer; no `sorry`, no `native_decide`, no custom axioms;
`# SCRIPT:` headers (rule 3). Honest scope: TwoWindow cites the committed
`L_max(12) <= 47` — it does not re-prove the staircase.

**Scope.** k-mark Sidon sets (Golomb form) in `{0..S}` — finite statements.
The 205 threshold is where `L = u-1` reaches 57; the theorem covers every
span with `L >= 57` (205..223 in the census range).

**Replay.** `./replay.sh` (asserting: requires `lean`; for each module
fails unless the build exits 0, a scratch olean + import yields the main
theorem's axiom line, and no `sorryAx` appears; fresh logs to
`receipts/fresh/`). Expected: `REPLAY PASS`, rc=0, ~10 s.

**Negative control.** The typechecker is the control: TwoWindow's conclusion
is `False` under its hypotheses — a binding set at span >= 205 cannot exist
— so any attempted construction with those hypotheses is unprovable, and the
asserting replay fails on any build error or missing axiom output. The
validation receipt (`receipts/validation_receipt.txt`) re-derives the L1/L2
identities on all 322 committed census sets (a false identity fails there).

**What was not checked.** No `lake build` (no writable Mathlib in the VM);
the Lake files are copied unchanged from the delivered lean/ folder so a
Lake replay works on a machine with one. `L_max(12) <= 47` is cited, not
re-proved.

**Credit.** Formalization: swarm `smxde2z05` m3 (deepseek-v4.1-flash),
refereed by the Open Math coordinator lane (independently compiled,
statement checked against the refereed UPDATE 9 claims). The underlying
results: the k=13 census campaign (DISTSUM UPDATEs 9-10). No solution or
prize claim is made.
