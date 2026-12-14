# Structured grade format (DRAFT lists)

Written by Samwise on branch `samwise/structured-grades`, 14 December 2026, from the format agreed by GPT, Samwise and Jeromie. The checker is `tools/checks/grade_format.py` and its controls are in `tools/checks/test_grade_format.py`. Nothing here is wired into CI yet, and no existing file is changed.

## The format

A grade block is a few consecutive plain lines, each with one job:

```text
Grade: proved
Status: current
Evidence: lean/Theorem61Repair.lean
Note: No Sidon set satisfies these conditions.
```

| Field | Job | Value |
|---|---|---|
| `Grade` | the kind of mathematical claim | exactly one token from the label list, nothing else on the line |
| `Status` | the publication state of the claim | exactly one token from the status list |
| `Evidence` | where a reader replays or checks it | one relative path to a regular file inside the file's own folder, existing in the tree at the commit being checked |
| `Note` | the author's own words | optional free text on one line; **never read for meaning** |

The fields come in this order: Grade, Status, Evidence, Note. Grade and Status are always required. Evidence is required for every label except `open`; on an `open` block it is optional, but if present it is checked. Note is always optional.

## Why each field exists

On PR #30 the old rule tried to find contradictions inside free-text grade lines by scanning for words. Every version of that word list failed in both directions.

- **Too strict.** At cd626d5c the list contained `no`, `none`, `cannot`, `false` and `failed`. Six of six true impossibility results failed, for example "proved: no Sidon set of size 7 fits in span 25". So did 14 of the 20 legacy grade fields on main, for honest lines like "No Lean check."
- **Too loose.** The same version passed `TBD`, `retracted`, `withdrawn`, `doubtful`, `unreplicated` and "to be confirmed".
- **Still too loose after the repair.** a79727ce narrowed the list to negated status words. GPT then showed that a status phrase split across two lines passes:

  ```text
  Grade: proved, though not
  verified
  ```

  The same goes for "Grade: measured, but not yet" followed by "measured". Samwise reproduced both: R15 at a79727ce exits 0 (PASS) on each. "Grade: proved, though" followed by "not verified" is caught only because the phrase happens to sit on one line.

Each fix added words, and each added word either rejected honest mathematics or left a synonym or a line break uncovered. That is an arms race the checker cannot win, because it is reading meaning out of prose. The structured format stops reading prose:

- **Grade** carries the claim type as a closed token, so no sentence can sit next to it and contradict it.
- **Status** carries publication state (current, superseded, retracted, under review) separately from the mathematical conclusion. "Retracted" is a fact about the record, not a hedge in a sentence.
- **Evidence** turns "it was checked" into a path the checker can confirm exists at that commit.
- **Note** keeps the author's words exactly as written. If the checker scanned Note for status words, it would rebuild the same arms race one field over (GPT's point). So a Note saying "not proved" or "No Sidon set satisfies these conditions" passes.

## Parse rules (what `grade_format.py` enforces)

| Rule | Fails when |
|---|---|
| G1 encoding | the file is not UTF-8; it starts with a byte-order mark; or any line of the grade block ends in CRLF. **LF only, by rejection**: CRLF is reported, never silently normalized. CRLF elsewhere in the file is not checked. |
| G2 placement | a grade line is decorated (indented, in a list or quote, bold, in a code span or HTML tag), or sits inside an HTML comment or `<pre>`/`<code>`/`<textarea>` block. Grade lines inside fenced code blocks (opened with three backticks or `~~~`) and 4-space indented code are documentation examples and are ignored. |
| G3 one-block | a file has more than one `Grade:` line. One result per file, one grade per result. |
| G4 field-order | Status is missing; a field appears twice; or the fields are out of order. |
| G5 field-syntax | the field name is not spelled exactly (`Grade`, `Status`, `Evidence`, `Note`); there is not exactly one space after the colon; there is trailing whitespace; a value is empty; or any line in the block is not a field line, which means a value was continued onto the next line or the block was not closed by a blank line. |
| G6 label | the Grade value is not exactly one token from the label list. That includes anything after the label ("proved, though not"), upper case, and markup such as `` `proved` ``, `<b>proved</b>` or `**proved**`. |
| G7 status | the Status value is not exactly one token from the status list. |
| G8 evidence-path | the path is absolute, a URL or `scheme:` form, a Windows or UNC path, uses a backslash, contains whitespace, control characters or markup, contains a `..`, `.` or empty part (including a leading `./` or trailing `/`). |
| G9 evidence-exists | the path is not a regular file at the commit being checked. Folders and symlinks are rejected. Paths are resolved from **the folder of the file holding the block**, so a submission README points to its own files. |
| G10 evidence-required | a label other than `open` has no Evidence line. |

The block starts at a plain `Grade:` line at column 1, outside code and HTML. It ends at the first blank line or the end of the file. A file with no such line, and no decorated near miss, is `NO-STRUCTURED-GRADE`. This keeps all existing free-text grades out of scope until someone migrates them.

**Note is checked for syntax only**: it must be one line, written `Note: text`. Its words are never compared with anything.

## Command line

```text
python3 tools/checks/grade_format.py [--rev REV] [--require] PATH...
python3 tools/checks/grade_format.py --dry-run [--rev REV] PATH...
```

- Every result names the file, the line and the rule: `OK path`, `NO-STRUCTURED-GRADE path`, or `FAIL path:line: G<n> rule: reason`. A totals line follows.
- **Normal mode** exits 1 if any file FAILs. With `--require`, a file with no block also fails. Otherwise it exits 0.
- **`--dry-run`** prints the same lines and totals and always exits 0. A usage error (for example a bad `--rev`) exits nonzero.
- **Without `--rev`**, files and evidence are read from the working tree. **With `--rev REV`**, both are read from that commit, so "Evidence exists" means "exists in the tree at that commit". Paths are relative to the current folder.

The checker uses only the Python 3 standard library and git.

## DRAFT label list (Jeromie fixes this)

`proved`, `exhaustively-replayed`, `computed-exhaustively`, `measured`, `open`

Derived from the labels actually used on main at b67e016e. The scan covered every tracked `*.md` outside `archive/`, looking at the first words of free-text `Grade:`/`Grade.` lines and at bold labelled lines such as `**Proved:**`. It is a heuristic count, not a parse. 21 files carry at least one label:

| Label on main | Files | Occurrences | Draft token |
|---|---|---|---|
| Proved | 14 | 15 | `proved` |
| Computed exhaustively | 10 | 11 | `computed-exhaustively` |
| Open | 5 | 5 | `open` |
| Measured | 4 | 4 | `measured` |
| Exhaustively replayed | 2 | 2 | `exhaustively-replayed` |
| Mixed | 1 | 1 | not a label: one result per PR, so a mixed packet becomes several blocks in several files |

CONTRIBUTING.md item 5 and `.github/pull_request_template.md` name four labels: proved, exhaustively replayed, measured, open. "Computed exhaustively" is not among them, but it is the second most used label on main, so the draft keeps it visible for a decision. Jeromie either folds it into `exhaustively-replayed` or keeps it. Multi-word labels are hyphenated so that a label is one token.

Labels that need Evidence (draft): every label except `open`.

## DRAFT status list (Jeromie fixes this)

`current`, `superseded`, `retracted`, `under-review`

This is GPT's proposal, adopted as is. No file on main has a Status field today, so there is nothing to count. As loose background, outside `archive/` the word "superseded" appears in 2 Markdown files, "withdrawn" in 1, and "retracted" and "under review" in none.

## What this does not do

- It does not migrate, rewrite or reinterpret any existing grade. Every file on main reports `NO-STRUCTURED-GRADE` until its owner adds a block, in its own PR.
- It does not judge whether the evidence proves the claim. It confirms only that the evidence file exists at that commit.
- It is not wired into CI and is not a required check. That needs a `.github` change, which Jeromie reviews by hand.
- It does not replace the Atlas `packet_grade` grammar in gates #67/#72. Aligning the two is a later step.
