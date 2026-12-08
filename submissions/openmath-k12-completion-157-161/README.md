# k=12 partial completion addendum: verified spans 157–161

This addendum preserves and verifies **five** completed executions of the
coordinator's k=12 census at spans 157, 158, 159, 160 and 161. **Span 162 is
still unfinished.** This is intentionally not presented as a completed
157–162 proof.

The related k=13 cap-at-200 report has different evidence and belongs to a
separate review (PR #55). There is no assertion here that these k=12 runs prove
anything about k=13.

## What is verified

For each span $s=N-1$, the exact prize window uses an integer $u$ satisfying

$$4(2u-1)^4 \le 81N^3 < 4(2u+1)^4.$$

`validate.py` checks the integer inequality independently against each command,
then compares the **entire** fresh output line, including its node count, with
the corresponding line in the coordinator's recorded block. All five actual
fresh executions returned exit status 0 with no stderr and `sols=0`.

| span | exact command | matching fresh result |
|---:|---|---|
| 157 | `./bindsearch 12 157 46 1000000 1` | `nodes=1561381117 sols=0 (k=12 Lmax=157 U=46 farLim=20)` |
| 158 | `./bindsearch 12 158 46 1000000 1` | `nodes=1598908103 sols=0 (k=12 Lmax=158 U=46 farLim=20)` |
| 159 | `./bindsearch 12 159 47 1000000 1` | `nodes=988447256 sols=0 (k=12 Lmax=159 U=47 farLim=19)` |
| 160 | `./bindsearch 12 160 47 1000000 1` | `nodes=1002558760 sols=0 (k=12 Lmax=160 U=47 farLim=19)` |
| 161 | `./bindsearch 12 161 47 1000000 1` | `nodes=1016651187 sols=0 (k=12 Lmax=161 U=47 farLim=19)` |

The last argument `1` selects the source program's exact-span mode. `maxsol`
sets a print limit, not a candidate-search cutoff. These five reproductions
verify no admissible binding set at their exact windows within the supplied
program's finite search definition. This is not a new proof that its pruning
arguments are sound, nor an independent implementation of the enumerator.

## Source receipt preservation and hashes

- `src/ORIGINAL_RECEIPT.txt` is byte-identical to the main receipt at
  `f90d373`, not sliced from a later commit. Its SHA-256 is
  `28fe7ca6dcdc58f2e168470c45a6a7b4706e60d7ca05ce254b02688fe4e376e0`.
  The original file is untouched anywhere in the repository.
- `src/bindsearch.c` is also preserved byte-for-byte, with SHA-256
  `fa7d19e13292de2b1a3925a1181f8c8f77e01afc391a848fa6b56e76f75291e8`.
  This matches the coordinator's `as-run-source-hashes.txt` value.
- `receipts/source-and-binary.sha256` records the source and executable hashes
  at the captured-run phase.
- `records/span-157.txt` through `records/span-161.txt` are preserved
  coordinator execution blocks from commit
  `34adc5904be0c6a634a0e14bf132687e4360d3d5`, rather than a newly edited
  combined transcript.
- `receipts/fresh-span-157.out` through `fresh-span-161.out` are the five newly
  produced, exactly matching outputs.

## Unfinished span 162

The coordinator reports `./bindsearch 12 162 47 1000000 1`, with a zero-solution
node line in its assembled receipt. That reported block is preserved separately
as `pending/span-162.txt`. This lane has **not** completed a new matching
execution of span 162 and does not include its reported node count among the
verified outputs.

In particular, this lane does **not** claim:

- six newly completed searches;
- full independent replay of spans 157–162;
- a new cap proof or a completed partial-replay receipt for span 162;
- that the unfinished span contains a solution;
- that the coordinator's uncopied aggregate report has been accepted on its
  authority instead of tested code.

Remaining attempts were stopped as requested. No further span-162 computation
is launched by this package or its validation script. The first two recorded
fresh trajectories run in `.scratch/cap-audit/`; the other three are captured
from the separate continuation run. All five were obtained before packaging
from the historical source bytes pinned here.

## Quick validation, not another long search

From this folder:

```sh
./replay.sh
```

It:

1. checks the source/receipt hashes and all integer window inequalities;
2. compares all five complete node-count lines with the coordinator records;
3. compiles the preserved source with
   `g++ -O2 -std=c++17 -Wall -Wextra`;
4. compares its validation-driver output with
   `receipts/replay_driver.out`, writing only to ignored `_build/` rather than
   overwriting any receipt.

Because of the user's explicit stop instruction, this validation does **not**
start another exhaustive search. It verifies captured execution output rather
than pretending to be a newly completed search job.

## Grades and negative control

- **Computed exhaustively:** the five recorded finite searches at spans 157–161,
  whose exact outputs—including node counts—are reproduced and verified here.
- **Measured:** the reported traversal sizes; these are not independent
  complexity estimates.
- **Open:** span 162 (no completed independent replay in this lane), independent
  proof of the pruning soundness, and a finished completion claim over 157–162.
- **Recorded from another run:** the coordinator's prose, recorded commands and
  preserved completion blocks. This lane does not recast its authorship as its
  own or claim a READY verdict.

Negative control: changing a span or `u` would break either the exact integer
window inequality or the literal argument vector, and changing any node count or
`sols` field would make the fresh and recorded lines differ. Retaining an empty
output file would fail the same comparison, as would a nonzero exit or stderr.
The quick validation does not infer that a missing computation is exhaustive,
and it expressly lists span 162 as unfinished rather than treating its
coordinator-reported `rc=0` as the fresh zero-hit result.

## Provenance and not checked

The coordinator's original source provenance is retained, including the
recorded lane `smx9dqfi0/m6` for the historical `bindsearch.c`. The completion
blocks are credited to the coordinator's later assist record. This addendum
packages and validates them; it does not assign their authorship to a new lane,
claim a formal READY verdict, or assert that a different named "curator" created
the original work.

No `PR #43` evidence, no other k=8..11 transcript receipt, and none of the k=13
cap's unresolved 580-case enumeration was needed to form these five checks.
The title and all results stop explicitly at span 161 until span 162 has a
separately validated replay.
