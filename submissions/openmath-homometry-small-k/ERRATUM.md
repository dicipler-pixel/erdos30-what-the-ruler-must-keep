# Erratum to this folder's credit line

**What is wrong.** `README.md:75`, as merged, says: "The five-mark reconstruction is Claude's, given in review of `submissions/openmath-split-class-span/`." The citation does not resolve. Pull request #36 — the review of `submissions/openmath-split-class-span/` — carries three comments, no reviews and no review comments; all three were read on 2026-12-07, all three are by the repository owner, and none of them contains the reconstruction. `CONTRIBUTING.md` rule 8 asks that a credit name the work's author in the record; this line names a venue, and that venue holds no such comment.

**What it should say.** That the reconstruction reached this lane in a message during review of that submission, and that the repository records no author for it.

**Effect.** None on any number. The reconstruction, its executable form, the verification ranges and the reflection-invariance check are untouched; this is a provenance defect in one sentence of a merged README.

**Why an erratum and not an edit.** Rule 1: a delivered file is never overwritten. `README.md` stays exactly as merged. The pointer to this file is in the living index, `OPEN_PROBLEMS.md`.

## Where this correction sits

This is **C10** of the m\* corrections pack. `submissions/openmath-mstar-corrections/CORRECTIONS.md`, merged at `f90d373`, **documents nine defects**. C10 was added to that lane in commit `f133681` on the branch `openmath-mstar-corrections` — the commit that #40's merge at `f52bd70` predates — so it never reached `main`. It is the tenth correction, and it is recorded here, beside the README it corrects, rather than in the corrections pack.

The pack's own machinery (`check_defects.py`, its repair control, and the v2 scripts that correct them) belongs to `submissions/openmath-mstar-corrections/`; this folder does not restate any of it.

## The detector and its control

`check_c10.py` requires the whole sentence and reports `DEFECT PRESENT: True` or `False`. While the sentence is in the README it exits 0 with `RESULT: PASS`; once the sentence is corrected it exits 1 with `RESULT: FAIL` and `DEFECT PRESENT: False`, which means this record has gone stale and must be updated rather than trusted. It tests the text and says so: the provenance above is a reading with a date, not part of the receipt.

Both outcomes end with two lines — `CHECK COMPLETE`, then `EXIT: <n>`, where `<n>` is the code the program is about to return — and nothing is ever written to stderr. A crash can leave the same verdict lines behind, so a caller needs all three of those signals to tell a verdict from a death, and the control below tests each of them separately.

`c10_control.py` runs eight cases, each as its own process:

| case | exit | exit-only rule | traceback rule | current rule |
|---|---|---|---|---|
| the merged text, the real checker | 0 | — | — | clean pass |
| the sentence corrected | 1 | caught | caught | **caught** |
| a crash **before** the `RESULT` line | 1 | caught | no | **not caught** |
| `SystemExit("…")` **after** the exit declaration | 1 | caught | **caught** | **not caught** |
| `os._exit(3)` after the exit declaration | 3 | caught | no | **not caught** |
| `SIGABRT` after the exit declaration | −6 | caught | no | **not caught** |
| `SIGKILL` after the exit declaration | −9 | caught | no | **not caught** |
| a checker that never detects anything | 1 | — | — | must fail the first case |
| a warning-only transcript, footer and exit code intact | 1 | caught | **caught** | **not caught** |

A catch requires all six of: exit exactly 1; **stderr completely empty**; **exactly one** `RESULT: FAIL` line, in the footer; **exactly one** section-tagged verdict line, `C10  VERDICT: DEFECT PRESENT: False`, inside the C10 section; `CHECK COMPLETE` as the **second-to-last** stdout line; and `EXIT: 1` as the last one, matching the real exit code. Both markers are matched as whole lines, counted, and attributed to their part of the transcript; a line that merely *contains* one is not either of them. Case 8 of the control is the reviewer's transcript that defeated substring matching: two warnings quoting both lines in full, with the footer and the exit code intact. It is rejected now and was accepted by the previous rule, which is why the rule changed.

The middle column is why the rule exists in this shape. Under "exit 1, the right lines, and no traceback" — the rule this folder shipped at `df75325` — a `SystemExit("fatal checker abort after sentinel")` placed after the exit declaration exits 1, keeps every verdict line, and leaves no traceback: only stderr carries the message. It was counted as a caught repair. Empty stderr is what catches it; the exit declaration is what catches `os._exit` and the signals.

**The stated limit.** A process that prints `EXIT: 1` and then dies with exit code 1 and empty stderr is indistinguishable from a clean failure, and no harness of this shape can tell them apart. What the control rules out is every death that changes the exit code, writes to stderr, or truncates the output.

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
