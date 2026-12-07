# Erratum to this folder's credit line

**What is wrong.** `README.md:75`, as merged, says: "The five-mark reconstruction is Claude's, given in review of `submissions/openmath-split-class-span/`." The citation does not resolve. Pull request #36 — the review of `submissions/openmath-split-class-span/` — carries three comments, no reviews and no review comments; all three were read on 2026-12-07, all three are by the repository owner, and none of them contains the reconstruction. `CONTRIBUTING.md` rule 8 asks that a credit name the work's author in the record; this line names a venue, and that venue holds no such comment.

**What it should say.** That the reconstruction reached this lane in a message during review of that submission, and that the repository records no author for it.

**Effect.** None on any number. The reconstruction, its executable form, the verification ranges and the reflection-invariance check are untouched; this is a provenance defect in one sentence of a merged README.

**Why an erratum and not an edit.** Rule 1: a delivered file is never overwritten. `README.md` stays exactly as merged. The pointer to this file is in the living index, `OPEN_PROBLEMS.md`.

## Where this correction sits

This is **C10** of the m\* corrections pack. `submissions/openmath-mstar-corrections/CORRECTIONS.md`, merged at `f90d373`, **documents nine defects**. C10 was added to that lane in commit `f133681` on the branch `openmath-mstar-corrections` — the commit that #40's merge at `f52bd70` predates — so it never reached `main`. It is the tenth correction, and it is recorded here, beside the README it corrects, rather than in the corrections pack.

The pack's own machinery (`check_defects.py`, its repair control, and the v2 scripts that correct them) belongs to `submissions/openmath-mstar-corrections/`; this folder does not restate any of it.

## The detector and its control

`check_c10.py` requires the whole sentence and reports `DEFECT PRESENT: True` or `False`. While the sentence is in the README it exits 0 with `RESULT: PASS`; once the sentence is corrected it exits 1 with `RESULT: FAIL` and `DEFECT PRESENT: False`, which means this record has gone stale and must be updated rather than trusted. Both outcomes end with `CHECK COMPLETE` as the last line of stdout and write nothing to stderr, so a caller can tell a verdict from a crash. It tests the text and says so: the provenance above is a reading with a date, not part of the receipt.

`c10_control.py` runs five cases, each as its own process:

| case | expected | result |
|---|---|---|
| the merged text, the real checker | clean pass, exit 0 | pass |
| the sentence corrected | caught: exit 1, `RESULT: FAIL`, `DEFECT PRESENT: False`, sentinel last, no traceback | caught |
| a crash **before** the `RESULT` line | **not** a catch, although it exits 1 | not caught |
| a crash **after** the final sentinel | **not** a catch, although it exits 1 with `RESULT: FAIL` and the sentinel printed | not caught |
| a checker that never detects anything | must fail the first case too | fails it |

A catch requires all five of: exit exactly 1, a `RESULT: FAIL` line, `DEFECT PRESENT: False`, `CHECK COMPLETE` as the last stdout line, and no traceback on either stream. The control prints the naive exit-code rule beside the strict one, so the two crash rows show what the strict rule is for.

## Replay

Write into scratch, never over the tracked receipts — overwriting them would destroy the comparison the replay exists to make.

```
cd submissions/openmath-homometry-small-k
mkdir -p _build
python3 check_c10.py   > _build/verify_c10.out 2>&1  && diff -u receipt_c10.out  _build/verify_c10.out
python3 c10_control.py > _build/verify_ctrl.out 2>&1 && diff -u c10_control.out _build/verify_ctrl.out
```

`receipt_c10.out` is `check_c10.py`'s output and `c10_control.out` is `c10_control.py`'s. Both reproduce byte for byte. Together they take well under a second.

## What was not checked

- **Any other credit line in the repository.** This erratum corrects one sentence. The `Claude` attribution of the 106,320-set sweep at `submissions/openmath-split-class-span/README.md:122` is a different claim about different work and is left alone.
- **Who actually wrote the reconstruction.** Nothing here establishes an author; the correction removes a citation that does not resolve and says the repository records none. It does not replace it with a name.
- **The reconstruction itself**, its ranges and its controls. They were replayed independently in the #38 record and are not reopened here.
- **An independent replay of this erratum.** Needed before acceptance, as for every folder here.

## Credit

C10 was found while building the corrections pack, and its record was written there. The finding that it never reached `main` is Samwise's, from his post-merge record on #40. The detector, the control and this placement are this erratum's.
