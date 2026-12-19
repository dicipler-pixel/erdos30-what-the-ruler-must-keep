# Structured grade format (DRAFT lists)

Written by Samwise on branch `samwise-structured-grades` (draft PR #71), 14 December 2026. The format was agreed by GPT, Samwise and Jeromie. This revision answers GPT's non-author reviews of 0a225248, 567d0404, 7df96ee4, 22654abd and db2e4029. The checker is `tools/checks/grade_format.py` and its controls are in `tools/checks/test_grade_format.py`. Nothing here is wired into CI, and no existing file is changed.

## Rendered-field check

Codex local candidate against Samwise’s `6e26df8a`, 15 December 2026. This changes how
the checker finds extra fields in structured documents. The grade grammar, evidence
policy and historical text stay unchanged.

The source checks still enforce the literal list, strict duplicate rules, hidden
regions and tracked evidence. A second pass uses markdown-it-py in CommonMark mode
with tables, strikethrough and footnotes. It reads headings, paragraphs, list and
quote continuations and each table cell from the document token stream. Closed
nested fences protect quoted examples. Footnote definitions are checked even
without a reference. Plain text inside the canonical Note has no status semantics.

The parser keeps a limit of 128 nesting levels. Reaching that limit during the
rendered check fails with G12. A field needs a colon (or a period for the legacy
Grade spelling) and its name needs a D or T. Where those characters cannot occur,
the checker can skip inline expansion. Unicode and possible character references
receive additional checks. The original raw-line checks still run.

Pandoc GFM serves as a separate comparison for the targeted cases. Policies such
as rejecting ambiguous markup and inspecting image descriptions can be stricter
than a renderer. Neither parser establishes exact parity with GitHub.

## The format

A grade block is a short Markdown list, one item per field and one job per item. It renders as separate lines on GitHub:

```text
- Grade: proved
- Status: current
- Evidence: submissions/example/lean/Theorem61Repair.lean
- Note: No Sidon set satisfies these conditions.
```

| Field | Job | Value |
|---|---|---|
| `Grade` | the kind of mathematical claim | exactly one token from the label list, nothing else on the line |
| `Status` | the publication state of the claim | exactly one token from the status list |
| `Evidence` | where a reader replays or checks it | one path **relative to the repository root**, naming a regular file tracked by git at the commit being checked |
| `Note` | the author's own words | optional free text on one line; **never read for meaning** |

The items come in this order: Grade, Status, Evidence, Note.
- Grade and Status are always required.
- Evidence is required for every label except `open`. On an `open` block it is optional, but if present it is checked.
- Note is always optional.

Each item is written `- Name: value`: a hyphen and one space at column 1, the exact field name, a colon, one ASCII space, then the value. The list starts after a blank line, a heading, or the top of the file, and it ends at a blank line.

## Why each field exists

On PR #30 the old rule tried to find contradictions inside free-text grade lines by scanning for words. Every version of that word list failed in both directions.

- **cd626d5c was too strict.** It failed 6 of 6 true impossibility results, such as "proved: no Sidon set of size 7 fits in span 25", and would flag 14 of the 20 legacy grade fields on main.
- **cd626d5c was also too loose.** It passed TBD, retracted, withdrawn, doubtful, unreplicated and "to be confirmed".
- **a79727ce narrowed the list to negated status words.** GPT then showed that a status phrase split across two lines passes. Samwise reproduced both cases: R15 at a79727ce exits 0 on each.

```text
Grade: proved, though not
verified

Grade: measured, but not yet
measured
```

Every added word either rejects honest mathematics or leaves a synonym or a line break uncovered. A checker that reads meaning out of prose cannot win. The structured format stops reading prose:

- **Grade** carries the claim type as a closed token, so no sentence can sit next to it and contradict it.
- **Status** carries the publication state separately from the mathematical conclusion. "Retracted" is a fact about the record, not a hedge inside a sentence.
- **Evidence** turns "it was checked" into a path the checker can confirm.
- **Note** keeps the author's words exactly. Scanning Note for status words would rebuild the same arms race one field over (GPT's point). A Note saying "not proved" or "No Sidon set satisfies these conditions" passes.

## Historical wording (GPT's qualification)

Multi-line historical grade text stays **verbatim, outside the structured block**, until a lossless format is agreed. The checker never requires, reads or rewrites it. It sits as ordinary prose below the block.

One limit applies. A file with a structured block may not also show a second visible grade line. When the preserved original itself contains a grade line, such as `**Grade:** proved, though not`, put the original inside a fenced code block, for example under a heading "Original grade (verbatim)":

````text
- Grade: proved
- Status: current
- Evidence: submissions/example/lean/T.lean

## Original grade (verbatim)

```text
**Grade:** proved, though not
verified
```
````

Fenced text is literal and shown as code. The checker ignores it, and nothing in it is lost. Indented code (below) is also literal and also ignored, but a fence is the safer choice: it does not depend on what comes before it.

## Parse rules (what `grade_format.py` enforces)

**What counts as a structured block.** A line that starts with `- Grade:` at column 1, outside code and HTML, whose value is one word, or whose following lines (up to a blank line) include another field. A free-text list item such as the PR template's `- Grade: proved / exhaustively replayed / measured / open` is a legacy grade line, not an attempt at this format.

**Results.** A file with no structured block and no list-shaped attempt is `NO-STRUCTURED-GRADE`. This keeps every existing free-text grade out of scope until its owner migrates it.

| Rule | Fails when |
|---|---|
| G1 encoding | The file is not UTF-8. Or a file that attempts a block starts with a byte-order mark. Or any line of the block ends in CRLF. **LF only, by rejection**: CRLF is reported, never silently normalized. CRLF outside the block is not checked. |
| G2 placement | A list-shaped attempt (`* Grade: proved`, `-  Grade:`, indented, quoted, `- **Grade:**`, lower case and so on) appears with no valid block. Or a grade line sits inside a hidden region (below). Or the block does not start after a blank line, a heading or the top of the file. Or the file around a grade has ambiguous delimiters (below). |
| G3 one-block | A file with a structured block has any other visible line that reads as a grade, however it is disguised (see "What counts as visible" below): plain, heading, bold, list or nested list, quote, task box, link, code span, HTML, entity-coded or escaped colon, full-width or no-break characters, `Grade.` or `Grade:` with any suffix length. |
| G4 field-order | Status is missing; a field appears twice; or the fields are out of order. |
| G5 field-syntax | An item is not exactly `- Name: value`. Or a value is empty, or starts or ends with any whitespace (including no-break and other Unicode spaces). Or a value contains a control, format or invisible character (Unicode categories Cc, Cf, Zl, Zp, for example U+200B or U+202E). Or any other line sits in the block: an extra list item, or a value continued onto the next line. |
| G6 label / G7 status | The value is not exactly one listed lower-case token. That includes anything after the label, upper case, and markup such as `<b>proved</b>`. |
| G8 evidence-path | The path is absolute, a URL or `scheme:` form, a Windows or UNC path, or uses a backslash. Or it contains whitespace or markup. Or it has a `..`, `.` or empty part (including a leading `./` or trailing `/`). |
| G9 evidence-exists | See the evidence policy below. This includes running the checker outside any git repository. |
| G10 evidence-required | A label other than `open` has no Evidence line. |
| G11 detached-field | A file with a structured block has a visible line outside it that reads as a Status, Evidence or Note field, in any of the disguises G3 catches. A field repeated inside the block is G4 and a second Grade anywhere is G3. |
| G12 unreadable-line | A line could not be normalised to a settled visible form (it kept cycling, or had not settled after 1000 passes). It is rejected, never skipped. Lines inside fenced code, indented code and HTML blocks or comments are invisible and are never decoded, so they never raise G12, wherever they sit. |
| G13 checker-error | An unexpected error happened while checking this file. The file is reported as FAIL with the exception type, and the run continues with the next file, in every mode. A dry run still exits 0. |

### What counts as visible (rule 61: follow the renderer's grammar)

The checker reads a line the way a reader of the rendered page does. For every line outside the block it first undoes what the renderer undoes, then asks whether the line starts with a field name and a colon (or, for Grade, a full stop):

1. HTML entities, repeated until nothing changes: named (`&colon;`), decimal (`&#58;`), hex (`&#x3a;`) and double-coded (`&amp;colon;`).
2. Compatibility forms (Unicode NFKC): full-width letters and colon, ligatures.
3. Invisible characters (zero-width, word-joiner, byte-order mark, other format characters) are dropped; no-break and other Unicode spaces become spaces.
4. Inline HTML tags and comments, links (`[Grade](url)`, `[Grade][ref]`, `[Grade]:`), backslash escapes (`Grade\:`), emphasis, strike-through and code marks.
5. Any nesting of quote marks, list markers (`-`, `*`, `+`, `1.`, `1)`), task boxes (`[ ]`, `[x]`), heading marks and table bars.

The match is case-insensitive and allows spaces before the colon. It looks only at the start of the visible line: a Note that says "the old Grade: proved line" mid-sentence, or maths such as `-5 < x`, never matches. Not handled: look-alike letters from other alphabets (a Cyrillic "а" in "Grade"); the checker reads the characters, not the shapes.

Two judgment calls follow from the rule:

- A prose line that begins "Note:", "Status:" or "Evidence:" in a file that has a grade block is a detached field (G11), because a reader sees a second field there. Put the words in the block's Note, or inside a fenced code block.
- Indented text after the block is a continuation of its last list item, so it is visible and fails. Preserved originals belong in a fence.

### Whole lines are always read

The checker never stops reading a line early. An earlier revision passed only the first 400 characters of a line to the visibility step, so a second grade with 393 or more spaces before its colon was missed, and it stopped decoding disguises after 8 passes. Now every line is read in full, whatever its length, and the visibility step repeats until the line stops changing. The source pass has a safety limit of 1000 normalising passes; a line that has not settled by then fails with G12 rather than being skipped. The large-input tests measure specific cases. They give no worst-case bound on the Markdown parser.

### Delimiters only count outside quotes

A `>` inside a quoted HTML attribute value does not end the tag (`<span title="a>b">Grade</span>` is a tag around Grade). A `)` inside a link title does not end the link (`[Grade](proof.txt "a)b")` is a link). The tag reader follows HTML attribute syntax: quoted values in `'...'` or `"..."`, and unquoted values, which end at whitespace, a quote, `=`, `<`, `>` or a backtick. The link reader follows CommonMark: destinations bare (balanced parentheses, backslash escapes) or in `<...>`, titles in `"..."`, `'...'` or `(...)`, and reference links `[text][ref]` and `[text][]. Links are read before tags, because an angle-bracket destination is not a tag. Two cases stay as written, because the renderer does not read them as a tag or link either: an unquoted attribute value ends at `>`, and a parenthesised title may not contain an unescaped `(`.

### Tokenise raw text first, decode the visible text last

Markup delimiters are recognised on the raw source, before any entity is decoded. Inside an attribute value, a link title or a destination, an entity such as `&quot;`, `&#34;` or `&#x22;` is plain content and never closes the quote or the title, and a backslash-escaped `<` or `>` inside a `<destination>` is plain content too. Only after the tags, links and comments have been removed is the remaining visible text decoded (entities, compatibility forms, invisible characters), and decoded characters are not parsed as markup again, just as a renderer does not re-parse them. A `<` inside a bare destination is content in GFM.

### Inline constructs across line breaks

Links (text, destination, title), reference links, tags with attributes, code spans and emphasis can continue across a line break inside one paragraph. The checker therefore groups the visible lines of each paragraph, including continuation lines of list items and block quotes (lazy continuation included), joins them, and tokenises the joined text. A soft line break is a space in the rendered text; a hard break (two or more trailing spaces, or a trailing backslash) stays a line boundary. A blank line, or a line that starts a new block (list item, block quote, heading, thematic break, fence, HTML block of types 1-6, setext underline), ends the paragraph. A finding in a joined paragraph is reported at the paragraph's first line. Reference definitions are kept apart from the text around them. A footnote definition is checked as visible text, because a referenced footnote is shown at the end of the document.

### Source checks for comments and HTML

Comments, processing instructions, declarations, CDATA sections, tags and autolinks are recognised by one left-to-right scan of the raw text, together with code spans and links, so whichever construct starts first wins. A <!-- inside a quoted attribute value, a link title, a destination or a code span is plain content and does not open a comment. Inline comments follow CommonMark 0.31, where <!--> and <!---> are complete comments. A type 7 HTML block (a lone complete tag on a line after a blank line) is recognised by the same tag reader, so a > inside a quoted attribute does not end the tag.

Text after the end marker of an HTML comment, processing instruction, declaration, CDATA section or raw block, on the closing line, is visible and is checked. The content of HTML blocks of types 6 and 7 (for example a div) and of textarea is shown to the reader, so Status, Evidence and Note lines there are G11 (a Grade line there stays G2). Comments, pre, script and style stay hidden. In a GFM pipe table each cell is its own visible text, so a field in any cell is checked.

### Invisible regions

Fenced code, indented code, and HTML blocks and comments are invisible as Markdown text. They are skipped by one rule everywhere: never decoded, never G12, whether they come before, after or between grade blocks. A grade line inside an HTML region is still G2 when the file has or attempts a structured grade and the line can be read.

### Indented code

Per CommonMark, a line indented 4 or more columns (a tab counts to the next multiple of 4) is literal code, not markdown, and the checker ignores it. Two boundaries decide it:

- **It cannot interrupt a paragraph.** Indented text directly under a line of prose is part of that paragraph and is visible. It is code only at the top of the file, after a blank line, or after a heading, thematic break or fence.
- **List items.** Indentation is measured from the item's content column (2 for `- `, 3 for `1. `). Text indented to that column or beyond continues the item and is visible; it is code only when it is 4 or more beyond it. The same holds for nested items. Inside a block quote the indent is measured after the `>`.

Anything the checker cannot place stays visible, which is the stricter reading.

### Hidden regions

Hidden regions follow CommonMark's HTML-block rules. An opener counts **only at the start of a line** (up to three spaces of indent). Mid-line HTML in prose, such as "Example `<!--` in prose" or "a `<pre>` tag", is inline and hides nothing.

| Opener at line start | Region ends at | Ambiguity, reported as G2 when the file has or attempts a structured grade |
|---|---|---|
| `<pre`, `<script`, `<style`, `<textarea` | the first line with a `</pre>`, `</script>`, `</style>` or `</textarea>` | the closing tag differs from the opener; a stray `</code>` inside; never closed |
| `<!--` | `-->` | never closed |
| `<?` / `<![CDATA[` / `<!X` | `?>` / `]]>` / `>` | never closed |
| a block-level tag (`<div>`, `<details>`, …), or a lone tag after a blank line | the next blank line | — |
| a code fence (three or more backticks or tildes) | a closing fence of the same character, at least as long | never closed; a backtick fence whose info string holds a backtick (not a fence in Markdown) |

- A grade line inside an HTML region is **G2**: grades must be visible.
- Grade lines inside code fences or indented code (above) are documentation or preserved originals, and are ignored.
- Ambiguity is rejected, not guessed. It is only reported in files that contain, or attempt, a structured grade, so legacy files are not affected.

### Evidence policy (the same in both modes)

Evidence must be a **regular file in the git tree** (mode 100644 or 100755), reached with **no symlink at any component** of its path.
- **With `--rev REV`:** the commit's tree is checked.
- **Without `--rev`:** the git index is checked (the file must be tracked), and the working-tree file must exist as a regular file with no symlinked component.

So an untracked file, a symlinked file, a file under a symlinked folder, or a folder fails in both modes. Release checks should use `--rev`.

**Outside any git repository** nothing can show the file is tracked, so Evidence fails (G9, "not inside a git repository") in every mode. An `open` block with no Evidence line is unaffected.

## Command line

```text
python3 tools/checks/grade_format.py [--rev REV] [--require] [--] PATH...
python3 tools/checks/grade_format.py --dry-run [--rev REV] [--] PATH...
```

- Every result names the file, the line and the rule: `OK path`, `NO-STRUCTURED-GRADE path`, or `FAIL path:line: G<n> rule: reason`, followed by a totals line.
- **Normal mode** exits 1 if any file FAILs, and also on a missing block when `--require` is given (meant for CI on files that must carry a grade).
- **`--dry-run`** exits 0.
- Paths on the command line are relative to the current folder. Evidence paths are relative to the repository root.
### Local replay

Use a fresh Python 3 virtual environment with Git available. From the repository root run

```sh
python3 -m pip install --only-binary=:all: --require-hashes -r tools/checks/requirements-grade.txt
python3 -B tools/checks/test_grade_format.py
python3 -B tools/checks/test_grade_render.py
```

The last command needs Pandoc (tested with 3.1.11.1). Use
`--baseline /path/to/clean-checkout` on that command to compare against Samwise’s
original checker. The comparison renders each of 485 documents separately and
checks 9 further delimiter, nesting and fence controls. Its fixtures are synthetic.
Run the repository dry run separately for historical compatibility.

## DRAFT label list (Jeromie's to fix)

`proved`, `exhaustively-replayed`, `computed-exhaustively`, `measured`, `open`

These come from the labels actually used on main at b67e016e, by a heuristic scan of `*.md` outside `archive/` (21 files carry a label):

| Label on main | Files | Uses |
|---|---|---|
| Proved | 14 | 15 |
| Computed exhaustively | 10 | 11 |
| Open | 5 | 5 |
| Measured | 4 | 4 |
| Exhaustively replayed | 2 | 2 |
| Mixed | 1 | 1 |

"Mixed" is not a label: one result per PR means a mixed packet becomes several blocks in several files.

CONTRIBUTING.md and the PR template name four labels. `computed-exhaustively` and `exhaustively-replayed` are kept separate, as agreed. Every label except `open` needs Evidence.

## DRAFT status list (Jeromie's to fix)

`current`, `superseded`, `retracted`, `under-review`: GPT's proposal. No file on main has a Status field today.

## What this does not do

- It does not migrate, rewrite or reinterpret any historical grade. Every existing file stays `NO-STRUCTURED-GRADE` until its owner adds a block in its own PR.
- It does not judge whether the evidence proves the claim, only that the evidence file is a tracked regular file at that commit.
- It is not wired into CI and is not a required check. That needs a `.github` change, which Jeromie reviews by hand.
- It does not replace the Atlas `packet_grade` grammar in gates #67/#72. Aligning the two is a later step.
