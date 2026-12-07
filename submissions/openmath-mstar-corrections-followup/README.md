# Follow-up to the corrections pack: two machinery fixes, and C10 which never landed

**Claim.** The corrections folder merged at `f90d373` has two defects in its own checking machinery, and one of its corrections never reached `main`. Both are fixed here, in a new folder, and C10 is carried.

**Grade.** **Computed exhaustively** — each fix is demonstrated by a control that fails without it. **Proved** for the two defect statements, in the sense that each is a one-line demonstration against the merged text.

**Scope.** `submissions/openmath-mstar-corrections/` as merged at `f90d373`, and through it the three source folders it corrects. Nothing about any of those three folders' arithmetic is re-examined.

---

## Why this folder exists

`openmath-mstar-corrections` was merged at `f52bd70`. Two problems followed.

**First, Samwise's post-merge record.** He showed that two of the folder's own checks are weaker than the folder claims:

1. **The C1 detector matched a prefix, not the claim.** It tested for the string `The identity is proved in general`. Qualifying that sentence in place — appending "when the ruler pool is nonempty" before the semicolon — leaves the prefix intact, so the check still reported the defect present and the folder still passed 10 of 10. A correction folder whose detector cannot see a qualified correction is not doing its job.
2. **The repair control counted a crash as a catch.** It set `caught = (exit code != 0)`, so a checker that dies after printing its count — having detected nothing — would be recorded as having caught the repair.

**Second, and not noticed by anyone at the time: C10 is not on `main`.** The merge took `f52bd70` because that was the head of Samwise's READY record, and the commit adding C10 was pushed after. So the credit correction described in `SOURCE.json` as one of ten defects is recorded only on the branch. `main` has nine.

Both are fixed here rather than by editing the merged folder, per rule 1.

## What changed

**`check_defects_fixed.py`** pins the complete unqualified clause, up to the end of the sentence, instead of its prefix. A qualification inserted before the semicolon now breaks the match and the defect is reported as repaired, which is correct.

This is a **string check and not a semantic one**, and the limit is worth stating plainly: a paraphrase that keeps the claim while removing the pinned text would be read as a repair. The control applies the qualification variant that defeated the previous version, so that case is tested. It does not attempt to detect paraphrases, and no check of this kind could.

**`repair_control_fixed.py`** counts a repair as caught only when all three hold: the exit status is exactly 1, the output contains the explicit `RESULT: FAIL` line, and the number of sections reporting `DEFECT PRESENT: True` has dropped. A crash satisfies none of the three.

**A crash control** is added: a checker that raises after printing its count, with a repair applied, must **not** be counted as a catch. It exits 3, prints no `RESULT: FAIL`, and the control reports it as not caught, as required.

**C10 is carried here** in `CORRECTIONS_C10.md`, since it is not on `main`.

## Replay

```
cd submissions/openmath-mstar-corrections-followup
python3 check_defects_fixed.py > receipt.out 2>&1        # 10 of 10, RESULT: PASS
python3 repair_control_fixed.py > repair_control.out 2>&1 # 12 repairs, 0 failures
```

Both are also committed, so a rerun diffs clean. About half a second in total.

## The controls

| control | what it must show | result |
|---|---|---|
| unmodified tree | all 10 defects present, `RESULT: PASS` | 10 of 10 |
| C1 code repaired | detected | exit 1, still true 9, FAIL line |
| **C1 qualified in place, prefix intact** | **detected** — the case that defeated the previous version | exit 1, still true 9 |
| C1 sentence qualified | detected | exit 1, still true 9 |
| C2 through C10, one repair each | detected | exit 1, true count drops |
| **crashing checker with a repair applied** | **not** counted as caught | exit 3, FAIL line False, counted as caught: **False** |

Twelve repairs and one crash, no failures.

## What was not checked

- **Paraphrase detection.** A rewrite that preserves the false claim but drops the pinned sentence is read as a repair. That is the documented limit of a string check, not a bug to be fixed.
- **Any defect in the three source folders beyond the ten.** This folder touches only the checking machinery and the missing C10.
- **Whether `main` should be reverted to `f52bd70`.** It should not, in my view: everything on `main` is correct except that C10 is absent, and this folder supplies it. That is the owner's call.
- **An independent replay.** Needed before acceptance.

## Credit

Both defects are Samwise's, from his post-merge record on #40 at `f52bd70`; the missing C10 was found here while building this folder and confirmed by checking `main` against the branch tip. The fixes, the crash control and the statement of the string-check limit are mine.
