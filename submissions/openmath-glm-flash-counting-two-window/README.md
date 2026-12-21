# The counting bound and the two-window span exclusion (Open Math GLM Flash)

**Claim.** Two refereed results, one lane's delivery:

1. **CountingBound.lean** (`Erdos30`, 4 theorems + 3 lemmas): a k-mark Sidon set has
   `span >= C(k,2)` (`span_ge_choose_two` — the C(k,2) pairwise differences
   are distinct and lie in [1, span]); the `L_max` form `cover_le_choose_two`;
   specialized corollaries at k = 13: `span >= 78` (`span_ge_78`) and
   `cover <= C(13,2)` at any span (`cover_le_78`).
2. **TwoWindow.lean** (`Erdos30`, conditional exclusion): **assuming NoCover12 48, no k=13 binding
   Sidon set exists at span >= 205** (`no_binding_span_ge_205`; the a=1/b=1
   cases go through `no_binding_span_ge_205_ends`, on the committed
   certification `L_max(12) <= 47`, taken as the single explicit external
   hypothesis `NoCover12 48`). `NoCover12` **carries the Sidon hypothesis**:
   the unrestricted form is false — the 12-mark witness
   `{0,1,4,6,7,13,21,29,37,45,47,48}` covers every distance 1..48 while
   repeating distance 1 three times (1−0, 7−6, 48−47), so it is not Sidon.
   `coveringWitness12` and `unrestricted_NoCover12_48_false` keep that as a
   regression. Also: `sidonMarks_subset` (Sidon inherited under subsets —
   what lets the proof hand `A.erase 0`/`A.erase S` to `NoCover12`),
   `window_3LtS` (the window condition alone forces `3L < S` once
   `N >= 206`), the two-window bound `far_pairs >= (a-2)(b-2)+22` for
   span > 3L (`far_bound`), the window-step lemma (`window_L_ge_57`), and
   the L1 identity (far pairs = C(k,2) − L under coverage, `card_farPairs`).

**Correction (recorded, not silent).** The originally delivered `NoCover12 48`
had no Sidon hypothesis and is false — the covering witness above proves it
(review of this PR). The fix adds `SidonMarks` to `NoCover12`, the subset
lemma, the `window_3LtS` discharge, and the witness regression; the replay's
probes pin the witness so the unrestricted form cannot return silently.

Grade: proved

Formalized in Lean 4 (Mathlib at the pinned `leanprover/lean4:v4.35.0`
toolchain); axiom receipts standard
or fewer; no `sorry`, no `native_decide`, no custom axioms; `# SCRIPT:`
headers (rule 3). Honest scope: TwoWindow cites the committed
`L_max(12) <= 47` — it does not re-prove the staircase.

**Partial census check (added 2026-12-13, not a completeness proof).**
`receipts/census_322_rows.py` re-checks every stored solution row in the merged census
(`submissions/openmath-coordinator-window-ledger-review/negative-controls/census_output_k8..k12.txt`):
322 rows pass the Sidon, span and coverage assertions, and the far-pair bound is applicable on 88 of them,
where it holds. Transcript: `receipts/census_322_rows.txt`, exit status 0. This tests the census **subset**
that is already recorded: it re-enumerates nothing, so it does **not** establish census completeness and does
**not** discharge the external hypothesis `NoCover12 48` that `no_binding_span_ge_205` takes. The Sidon
hypothesis on `NoCover12` stays explicit and required, because the unrestricted form is false.

**Scope.** k-mark Sidon sets (Golomb form) in `{0..S}` — finite statements.
The 205 threshold is where `L = u-1` reaches 57; the theorem covers every
span with `L >= 57` (205..223 in the census range). Not vacuous below the
threshold: the census record at span 137 (13 Sidon marks covering 1..42,
`IsWindow 138 42` with 42 the unique window index at N = 138) satisfies
every hypothesis except the span bound — the replay's vacuity guard
verifies exactly that instance, then checks the exclusion does not fire
on it.

**Replay.** `./replay.sh` (asserting; generated logs go to a `mktemp`
scratch, never to tracked receipts/). It exits nonzero unless: lean is
installed; both modules build; every axiom line stays inside the exact
allowlist (`[propext, Classical.choice, Quot.sound]` or fewer — no
`sorryAx`); the axiom receipts of `span_ge_choose_two` AND of both
`no_binding_span_ge_205*` theorems print through a scratch olean import
and exactly match `receipts/PrincipalTheorems.axioms.out`;
five positive probes compile (the bound rejects span 2 < C(3,2) at k = 3;
both no_binding signatures apply; the witness regression data holds; the
full span-137 sub-threshold instance verifies); and two negative breakers
fail at the intended step — at span exactly C(3,2) the bound is tight (no
`False` derivable), and at span 137 the exclusion must not fire (the only
failure is the span argument: an `omega` derivation failure, never an
unknown identifier). Expected output includes `REPLAY PASS` with status 0.

**Negative control.** The typechecker is the control: TwoWindow's conclusion
is `False` under its hypotheses — a binding set at span >= 205 cannot exist
— so any attempted construction with those hypotheses is unprovable, and the
asserting replay fails on any build error or missing axiom output. The finite controls are listed below.

**What was not checked.** Census completeness and the external Sidon
staircase bound remain outside the proof. The historical Lake build
transcript records its own checkout. It is not a build of this revision.

**Credit.** Formalization: swarm `smxde2z05` m3 (deepseek-v4.1-flash),
refereed by the Open Math coordinator lane (independently compiled,
statement checked against the refereed UPDATE 9 claims); the `NoCover12`
correction came from the person's review of this PR and is fixed here with
the regression kept. The underlying results: the k=13 census campaign
(DISTSUM UPDATEs 9-10). No solution or prize claim is made.

## Replay and evidence, 13 December 2026

From this folder on Linux with elan, Python 3 and Git installed, run
`lake exe cache get` then `bash replay.sh`. This reads Lake's project
environment, checks Lean 4.35.0 and Mathlib at
`1e75e9dd53d483fa01eff9ac7d4ea0472ce9d1fa`, and requires
`leanchecker` to replay each compiled module. Check out the repository
including the neighboring coordinator submission. Keep Lake's generated
files out of the commit.

The lines in `receipts/kernel-20261213.log` came from an earlier
`Lean.Kernel.Environment.replay` batch on the identical Lean sources,
using the same pins. They count generated declarations too. Imports
were trusted. These are historical observations, separate from the new
wrapper's required standalone kernel checks. The repair pass rechecked
file hashes and the finite Python outputs. It did not rerun Lean.

### Reproducible finite checks

Run `python3 receipts/validation_v2.py` and `python3 receipts/census_322_rows.py`.
The wrapper compares both outputs with the matching `.out` files.
The first checks all normalized sets with minimum zero, 3 through 8
marks and span at most 25, then tests each admissible positive covered
length with three times that length below the span for each Sidon set.
It also checks the exact window endpoints and the span-137 example.
The second checks the recorded rows only.

`receipts/validation_receipt.txt` is preserved as historical evidence.
Its generator and selection of 1,235 configurations were unavailable.
The v2 check uses an explicit domain of 12,378 configurations.
The two counts are not interchangeable.

### Historical partial queries

The two former `receipts/fresh/` one-query transcripts are preserved under
`receipts/historical/2026-12-13/`. Its `PROVENANCE.md` records their exact
limited scopes and hashes. Current comparisons cover all seven CountingBound
lines, all 17 TwoWindow lines, and the three principal-theorem queries;
the old one-line records are not current full audits.

### Identical transcripts consolidated

Each old path below held exactly the bytes at its retained path at
`0e72b2b64da715211f9777e360a87d109d1ef7b6`. These are historical
transcripts. The current TwoWindow axiom extraction uses all 17
queries from the latest module.

| Prior path | Retained path | SHA-256 |
|---|---|---|
| `CountingBound.axioms.txt` | `receipts/CountingBound.axioms.txt` | `ea68a548659f58ca1bbc70246e60aac5da6239675c723d6d8c25abb50038d416` |
| `CountingBound.compile.log` | `receipts/CountingBound.axioms.txt` | `ea68a548659f58ca1bbc70246e60aac5da6239675c723d6d8c25abb50038d416` |
| `receipts/CountingBound.compile.log` | `receipts/CountingBound.axioms.txt` | `ea68a548659f58ca1bbc70246e60aac5da6239675c723d6d8c25abb50038d416` |
| `receipts/fresh/CountingBound.build.log` | `receipts/CountingBound.axioms.txt` | `ea68a548659f58ca1bbc70246e60aac5da6239675c723d6d8c25abb50038d416` |
| `TwoWindow.axioms.txt` | `receipts/TwoWindow.axioms.txt` | `5745c7dad004695bb4b58e88af4aab1318f3fa9e0194757d4dd63972b673a6b3` |
| `TwoWindow.compile.log` | `receipts/TwoWindow.compile.log` | `b733e857b0990afedce66f0807743fb3849083c514b1d86fca2ceb29243ad800` |
| `receipts/fresh/TwoWindow.build.log` | `receipts/TwoWindow.compile.log` | `b733e857b0990afedce66f0807743fb3849083c514b1d86fca2ceb29243ad800` |
