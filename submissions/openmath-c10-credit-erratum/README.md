# C10: a credit line that cites a review comment the repository does not have

**Claim.** `submissions/openmath-homometry-small-k/README.md:75`, as merged on `main`, credits the five-mark reconstruction to "Claude, given in review of `submissions/openmath-split-class-span/`", and that review holds no such comment. It is the tenth of the ten defects `submissions/openmath-mstar-corrections/` describes and the only one not on `main`.

**Grade.** **Computed exhaustively** over the merged file: the detector reads the whole of it and reports the sentence present or absent, and the control runs five separate processes. **Recorded** for the provenance: that the cited review carries no such comment is a reading of pull request #36, taken on 2026-12-07.

**Scope.** One sentence in one merged file. No number in any submission changes.

---

## Why this is its own folder

`submissions/openmath-mstar-corrections/` merged at `f90d373` with two holes in its own machinery: the C1 detector accepts a sentence qualified in place, and the repair control counts a late crash as a caught repair. Those are being repaired in that folder, beside the originals, by pull request #44 (`ERRATUM.md`, `check_defects_v2.py`, `repair_control_v2.py`, `erratum_control.py`).

A first version of this folder at `c5ce9a0` repaired them a second time, under different file names. Review of #46 found that overlap, and it is right: two competing fixes for one control is worse than either. Those files are gone.

What is left is the one thing #44 does not carry and `main` does not have. The two pull requests share exactly one file — the single line each appends to `OPEN_PROBLEMS.md`, as #44's review asked — and nothing else:

| | #44 | this folder |
|---|---|---|
| edits | `submissions/openmath-mstar-corrections/` | `submissions/openmath-c10-credit-erratum/` |
| changes | the nine-defect checker and its control | C10 and a detector for C10 alone |
| shared file | `OPEN_PROBLEMS.md` — one appended line each | |

Whichever merges second needs a one-line rebase on that file. That is unavoidable: the living index is a single file, and #44's review asked for the pointer to live there.

## What the defect is

The merged sentence names a venue. That venue does not contain the reconstruction. Pull request #36 carries three comments, no reviews and no review comments; all three were read on 2026-12-07, all three are by the repository owner, and none of them states the five-mark reconstruction. `CONTRIBUTING.md` rule 8 — "credit the work, not the speaker" — asks for the work's author in the record, and this line offers a speaker's venue in place of one.

The reconstruction itself is not in question: `submissions/openmath-homometry-small-k/` reproduces it and its range claims, and nothing here reopens them.

## Replay

```
cd submissions/openmath-c10-credit-erratum
python3 check_c10.py     > receipt_c10.out  2>&1     # 1 of 1 present, RESULT: PASS
python3 c10_control.py   > c10_control.out  2>&1     # 5 cases, 0 failures
```

Both receipts are committed, so a rerun diffs clean. Together they take well under a second.

`check_c10.py` asserts the defect is **still present**. When the sentence is corrected it exits 1 with `DEFECT PRESENT: False`, which means this record has gone stale and must be updated rather than trusted — the same convention as the corrections pack it belongs to.

## The controls

| case | what it must show | result |
|---|---|---|
| the merged text, the real checker | a clean pass: exit 0, `RESULT: PASS`, `DEFECT PRESENT: True`, sentinel last | clean pass |
| the sentence repaired, the real checker | caught: exit 1, `RESULT: FAIL`, `DEFECT PRESENT: False`, sentinel last, no traceback | caught |
| a crash **before** the `RESULT` line, repair applied | **not** caught, although it exits 1 | not caught; a rule that tested only the exit code would have caught it |
| a crash **after** the final sentinel, repair applied | **not** caught, although it exits 1, prints `RESULT: FAIL` and prints the sentinel | not caught; only the traceback distinguishes it |
| a checker that never detects anything | must fail the first case as well | fails it |

A catch requires all five of: exit exactly 1, a `RESULT: FAIL` line, `DEFECT PRESENT: False`, `CHECK COMPLETE` as the last line of stdout, and no traceback on either stream. The control prints the naive exit-code rule beside the strict one so the difference is visible rather than asserted.

## What was not checked

- **Any other credit line in the repository.** This folder corrects one sentence. The `Claude` attribution of the 106,320-set sweep in `submissions/openmath-split-class-span/README.md:122` is a different claim about a different piece of work and is left alone.
- **Who actually wrote the reconstruction.** Nothing here establishes an author; the correction removes a citation that does not resolve and says the repository records none. It does not replace it with a name.
- **The other nine defects.** They are #44's, and their arithmetic is not re-examined here.
- **An independent replay.** Needed before acceptance, as for every folder here.

## Credit

C10 was found while building the corrections pack, and its record was written there. The finding that it never reached `main` is Samwise's, from his post-merge record on #40. The detector, the control and the decision to drop the duplicated checker repairs are this folder's.
