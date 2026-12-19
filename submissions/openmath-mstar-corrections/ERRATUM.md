# Erratum to the merged m* defect checker and its repair control

Two holes in this folder's own testing survived the merge of #40. The nine defect records, the numerical witnesses, and the original scripts and receipts are unchanged: `check_defects.py`, `repair_control.py`, `receipt.out`, and `repair_control.out` are byte-identical to `main` at `f90d373`. Those originals are kept as historical evidence only and must not be run or copied as the checker. The only recommended replay is `check_defects_v2.py`, `repair_control_v2.py`, and `erratum_control.py`. The pointer to this file is in the living index, `OPEN_PROBLEMS.md`, not in the original README.

Raised on #40 as `Verdict: CHANGES NEEDED at 5a940b5`, 10 seconds after a READY record at the same head. The branch was then updated and merged as `f90d373` at head `f52bd70` with those two items still open. The corrections folder at `f52bd70` is byte-identical to `5a940b5`. Checked against `main` at `f90d373`.

## 1. The C1 detector accepts an in-place qualification of the cited sentence

**Where.** `submissions/openmath-mstar-corrections/check_defects.py` lines 62–67 (line numbers as of `main` at `f90d373`). The cited sentence is `submissions/openmath-order-invariant/README.md` line 119. Pointer: `OPEN_PROBLEMS.md`, the erratum line for this folder.

**As delivered.** The detector sets `CLAIM = "The identity is proved in general"` and tests `CLAIM in oi_readme`. That is a prefix of the cited sentence, which ends with a semicolon: "The identity is proved in general; the counts are these two orders only."

**Why it is wrong.** An in-place qualification keeps the prefix and still reports the defect present. In a scratch copy, changing line 119 to "The identity is proved in general when the ruler pool is nonempty;" still gives 9 of 9, `RESULT: PASS`, exit 0. The folder's central claim is that the checker fails if the defect has been repaired. A qualified sentence is no longer the unqualified claim this folder recorded, and v1 does not notice.

**Corrected script.** `check_defects_v2.py` (new file). It requires the complete unqualified sentence, including the semicolon, and runs a mutation test over appended qualifiers before it will pass. The same qualification, and the other qualifiers in that test, give `RESULT: FAIL`, exit 1, and `DEFECT PRESENT: False` in the C1 section.

## 2. The repair control counts a late crash as a caught repair

**Where.** `submissions/openmath-mstar-corrections/repair_control.py` lines 105–107 and 135–147 (same numbering as on `main` at `f90d373`).

**As delivered.** `caught = code != 0`, and the control only also needs the "defects confirmed present" count line to appear.

**Why it is wrong.** A checker that prints the count line and then crashes has a nonzero exit, so every repair is marked "caught". In a scratch copy, replacing the checker's `RESULT: FAIL` print with a late exception still produces a PASS receipt, exit 0, byte-identical in substance to the committed `repair_control.out`.

**Corrected script.** `repair_control_v2.py` (new file). A catch requires a clean failure only: exit 1, an explicit `RESULT: FAIL` line, `DEFECT PRESENT: False` in the intended section, `CHECK COMPLETE`, a completely empty stderr, and a final stdout line `EXIT: 1`. `check_defects_v2.py` prints that line as its last act, carrying the exit code it will return, and the control matches it against the real exit code; nothing may follow it. A crash anywhere — before or after the FAIL line, or a fatal exit after `CHECK COMPLETE` — is a failed control, not a catch. That includes `raise SystemExit("fatal checker abort after sentinel")`, which exits 1 and writes plain text to stderr with no traceback, `os._exit(3)`, and `SIGABRT` or `SIGKILL`, which leave stderr empty. Review of `ff9b525` found that the earlier gate accepted the `SystemExit` case. It also tests the in-place C1 qualification from item 1, and it carries crash-before-FAIL, crash-after-FAIL and four fatal-after-sentinel rejection cases that must not be counted as a catch.

The control matches whole result and defect lines in the appropriate section. Warning-only transcripts that merely quote the FAIL, PASS, or defect marker are rejected with the original clean footer still present.

**Limit.** A process that has printed the exit declaration and then dies with exactly the declared code and an empty stderr is, from the outside, the same as a clean exit. The declaration is the checker's last statement before it returns, so nothing in the checker runs between the two.

## Recommended replay

The only recommended replay is the v2 scripts below. Do not run or copy `check_defects.py` or `repair_control.py` as the checker; they remain in the folder only so a reader can see what was merged, and so `erratum_control.py` can show that those originals still miss the holes.

## Verify from this folder

```
cd submissions/openmath-mstar-corrections
python3 check_defects_v2.py > verify_v2.out 2>&1 && diff -u receipt_v2.out verify_v2.out
python3 repair_control_v2.py > verify_rc2.out 2>&1 && diff -u repair_control_v2.out verify_rc2.out
python3 erratum_control.py > verify_err.out 2>&1 && diff -u erratum_control.out verify_err.out
# each diff must be empty
git diff f90d373 -- check_defects.py repair_control.py receipt.out repair_control.out CORRECTIONS.md SOURCE.json README.md .gitignore
# must be empty: the original files are untouched
grep -n 'openmath-mstar-corrections/ERRATUM.md' ../../OPEN_PROBLEMS.md
sha256sum -c SHA256SUMS
```

The four original scripts and receipts must match `f90d373` byte for byte; they are evidence, not the checker to run. The living-index grep must show the pointer to this file. `erratum_control.py` must show that v1 still misses the C1 qualifications, a crash before or after the FAIL line, and a fatal exit after `CHECK COMPLETE`, and that v2 catches all four.

## Negative control

A claim that must not be accepted from this folder:

| planted claim | why it must fail |
|---|---|
| "qualifying the C1 sentence in place, as in 'The identity is proved in general when the ruler pool is nonempty;', is caught by `check_defects.py`" | that mutation still gives 9 of 9, `RESULT: PASS`, exit 0; `erratum_control.py` replays it, and the other appended qualifiers in the same script |
| "a crash before the FAIL line makes `repair_control.py` fail" | that mutation still gives `RESULT: PASS`, exit 0; `erratum_control.py` replays it |
| "a crash after the FAIL line makes `repair_control.py` fail" | that mutation also still gives `RESULT: PASS`, exit 0: `RESULT: FAIL` is printed, then an exception, both exit 1, and v1 ignores the traceback; `erratum_control.py` replays it, and `repair_control_v2.py` rejects it |
| "a fatal exit after `CHECK COMPLETE` makes `repair_control.py` fail" | `SystemExit` with a message, `os._exit(3)`, `SIGABRT` and `SIGKILL` after the sentinel all still give `RESULT: PASS`, exit 0, from v1; `erratum_control.py` section 4 replays them, and `repair_control_v2.py` rejects them |

`erratum_control.out` is the committed receipt for these planted claims.

## Not checked

- The nine defect records themselves, and the numerical witnesses (including the 24 non-rulers at (6,17)), which this erratum does not reopen.
- Whether a later repair of either merged source folder should rewrite this record; the v2 checker is the updated detector, and a repair would still make it fail.
- The original README, which is left as it stood at merge.

## Credit

Both holes were raised on #40 by a parallel Samwise replay at `5a940b5`, and they were still present on main after the merge. The wording and the v2 scripts here are Samwise's. The original scripts, receipts, corrections, and source pin are unchanged from `main` at `f90d373` and are historical evidence only.

## 13 December 2026 · transcript correction

The v2 control now checks the full set C1 through C9 on both passing and repaired transcripts.
A contradictory or repeated section, a second marker in a section or an orphaned marker
invalidates the transcript. The exact C1 mutation-test heading is a separate diagnostic.
The last two lines are `CHECK COMPLETE` and then `EXIT: n`, where n must equal the process status.
The original merged files remain unchanged. Codex supplied this additional control after the
independent replay exposed the first-section-only parser.
