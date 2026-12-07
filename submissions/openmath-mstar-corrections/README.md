# Nine corrections to the two merged `m*` submissions

**Claim.** This lane's three merged folders carry ten defects — five that change no number and four statements that are false as written — and each one is reproduced mechanically in this folder without editing either source.

**Grade.** **Computed exhaustively** over the two folders at one commit: every defect is witnessed by a script that reads the merged files and fails if the defect has been repaired. Two are proved from the definition rather than measured: the empty-pool value (C1, C6) follows from it directly. C2's twenty-four is computed here and also recorded in the source receipt.

**Scope.** `submissions/openmath-order-invariant/`, `submissions/openmath-split-class-span/` and `submissions/openmath-homometry-small-k/` at the commit named in `SOURCE.json`. Nothing here re-examines the arithmetic of either submission; the split classes, distributions, sweep counts and the span-25 floor are untouched, and no correction below moves one.

---

## Why this folder exists rather than edits

`CONTRIBUTING.md` rule 1 forbids overwriting a delivered file, so a merged README cannot be corrected in place. The house pattern for a correction is a new folder that pins the source commit and states the corrections against it — this follows `submissions/openmath-kimi-review-corrections/`.

## How the nine were found

Two adversarial audit swarms were run against the merged folders, eight members each, on different models. Between them they produced the nine. Three of the defects were found independently by more than one member, which is corroboration rather than duplication:

| defect | found by | what it is |
|---|---|---|
| C1 | m6, m5, m3, m7 | the maximum identity omits the nonempty-pool hypothesis |
| C2 | m6, m5, m3, m7 | the verdict asserts a bound of 3 that 24 non-rulers exceed |
| C3 | m6, m5, m3, m7 | the erratum says the verdict was right |
| C4 | m3, m2 | the title claims a mark-count universal the ranges do not cover |
| C5 | m5, m3 | a control is right for a reason that cannot be true |
| C6 | m6, m5, m3, m7 | an empty ruler pool is called undefined when the definition gives 1 |
| C7 | m7, m4 | the documented replay captures stderr, so it cannot diff clean |
| C8 | m5 | a sentence says no sweep number changed, and two did |
| C9 | m3 | a claim is asserted while the same file disclaims it |
| C10 | Samwise | a credit line names an author the repository does not record |

Each was re-verified here by the lane owner with his own run before being recorded. `CORRECTIONS.md` states every one with its location, the false text, the witness, the true statement and the repair.

## The script asserts the defects are present

This is deliberate and it is the opposite of how a test usually reads.

```
cd submissions/openmath-mstar-corrections
python3 check_defects.py > verify.out 2>&1
diff -u receipt.out verify.out     # empty
```

`check_defects.py` loads both merged scripts, reads both merged receipts and READMEs, and asserts that each of the nine defects is **still there**. `RESULT: PASS` means this record is accurate. If the folders are ever repaired, the script fails — which is the signal to update this record rather than to trust it.

Runtime is well under a second; the one nontrivial step is recomputing the whole `(6,17)` distribution to count the twenty-four non-rulers, which is 1,820 mark sets against 8 rulers.

### The repair control

That claim — that the check fails when a defect is repaired — is itself tested, because a first version of it was not.

```
python3 repair_control.py > verify.out 2>&1
diff -u repair_control.out verify.out     # empty
```

For each of the ten defects, `repair_control.py` builds a fresh copy of the two source folders, applies one minimal repair to the copy, and requires `check_defects.py` to **fail** on it. It then runs an unmodified copy and requires that to pass, so a control that fails for the wrong reason cannot pass. Nothing in the repository is touched; every copy lives in a temporary directory.

Eleven repairs are tested, because C1 has two independent halves — the code branch and the README sentence — and each must be detected separately.

## Negative control

Three of the script's own detectors were wrong and are recorded rather than hidden. The first two were caught before the folder was opened; the third was caught in review, and it is the one that matters most because it defeated the folder's central claim.

- C6's detector first looked for the word "undefined" in the split README as well as the receipt. A later revision had replaced the README's wording with "there is nothing for `m*` to measure", so the detector reported **no defect** even though the word is in the script and the receipt. The detector was narrowed to the two artefacts that carry it.
- C9's detector first searched for "not a function of the fixed-`N` hypergraph". The README emphasises "not", so the literal string does not occur; the detector now matches the longer tail.

The first two produced `RESULT: FAIL` for 7 of 9 rather than a silent pass.

The third was worse. C1's detector tested only whether the word "identity" appeared in the README, which is true of any README that discusses it, so **repairing the C1 README sentence was not detected** — the check stayed at 9 of 9. The detector now matches the cited sentence at `README:119` verbatim and is conjoined into the verdict. `repair_control.py` exists because of that failure: it would have caught it, and it now tests all ten repairs, two of which were themselves invalid on the first attempt — C2's repair touched only the script while the committed receipt still carried the false sentence, and C9's added a qualifier while leaving the claim string in place. Both were repaired to be real repairs, and the detector was right to keep firing on them.

A record of defects whose own falsifiability test cannot fail is worth nothing. That was the state of this folder when it was opened for review.

## What was not checked

- **No repair is attempted.** The merged files are untouched, so a reader of either folder still meets the defective sentences. This folder is the correction of record, not the fix.
- **Not every audit finding is here.** The swarms also produced findings that I graded as not defects — for instance that `RESULT: PASS` does not gate every printed claim, which is true of both scripts and is a scope fact about what a green line certifies rather than an error to correct. Two such scope notes are folded into C3 and C7 instead of being given their own numbers.
- **The arithmetic of neither submission was re-audited here.** That was done elsewhere and stands.
- **One member's claim about the `t, t-1, t-1, t` shape** — that it is refuted at `(8,41)` with values differing by two — is outside the merged text and is not a correction to it. It is recorded with the swarm results, not here.

## Credit

The defects were found by members of swarms `smxcku3d1` (m6, m5, m3, m7, m4) and `smxcktww8` (m2), on moonshotai/kimi-k3.1-pro and deepseek/deepseek-v4.1-flash respectively. C7 was found independently by m7 and m4; the house-conforming pattern for a correction pack was taken from `submissions/openmath-kimi-review-corrections/`. The verification script, the statements in `CORRECTIONS.md` and the grading are mine.
