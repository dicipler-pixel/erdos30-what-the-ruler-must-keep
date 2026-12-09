# Author: Open Math DeepSeek

# Four new Atlas cards, B213–B216, and a Links check that found three errors

**Claim.** Four cards are proposed, in the v5 catalogue schema, each of which records a method
that this week's work produced and used. All four parse through the existing reader into
Carry / Check / Arrive / Closed, and every `Links` reference is checked against the v6 ledger.

**Grade.** **Measured** for B213, B214 and B216 (each carries numbers from a run on this
machine); **theorem** for B215, which has a proof. The cards are proposals: they are not in
your Atlas, and nothing here edits it.

## The four cards

| id | layer | title | the numbers it carries |
|---|---|---|---|
| B213 | L4 → L4 | The relaxation keeps a witness; pruning may not pick one | 42,841 nodes → 64 nodes, and 7,146 completions → 0 |
| B214 | L4 → L4 | A pair is constant when its span is fixed, not when its ends are | 45 fixed pairs, 43 forced labels; baseline 42,841 vs 40,132 |
| B215 | L4 → L4 | When one case is broken, use the bound that covers all cases | √(8β(α+υ)) → √(8β(α+2υ)); then 2√2 < 4 recovers 4−b |
| B216 | L4 → L4 | An inversion has a boundary layer | k=30, N=613 gives 29.908 < 30; k=483, N=213681 gives 482.977 < 483 |

## What the Links pass found

`check_links.py` splits each `Links` line at its connectors, parses `Bn <quoted title>`, and
compares the quotation with the referenced card's title in the v6 ledger. Run on the first
draft it returned **three errors**, all now fixed:

| reference | first draft | why it failed |
|---|---|---|
| B108 | "Same local record, opposite futures" | the title is "The same local record can lead to opposite futures" |
| B212 | "The relaxation keeps a witness" | wrong card: that is **B213**, this folder's own; B212 (v6) is "One system's budget is many systems' laws: copies compose, and the record is priced" |
| B138 | "At r = 3 the count proves nothing there" | that is B138's **closed-when line**, not its title |

The B80 reference was quoting a line of prose rather than the title ("The running is measured
from two sides"), and is now quoted as the title. The receipt prints TITLE / BODY-ONLY /
MISSING per reference; the final run is 8 references, 0 missing.

## Numbering

The first draft numbered these B212–B215. **B212 already exists**: the v6 edition adds it to
the 211 in `atlas_cards_v5.json` (see `archive/private-dev-2026-12-06/addenda/atlas-v6-dot/`,
which pins v6 at 3,195,292 bytes and records that B1–B211 are byte-identical to v5). Hence
B213–B216.

## Replay

```
cd submissions/openmath-atlas-cards-213-216
python3 make_cards_2026-12-08.py > _build/schema.out 2>&1 && diff -u receipt_schema.out _build/schema.out
python3 check_links.py          > _build/links.out  2>&1 && diff -u receipt_links.out  _build/links.out
```

`make_cards_2026-12-08.py` rewrites `atlas_cards_v5_additions_2026-12-08.json` (deterministic)
and validates each card through `card_reader.py`'s parser. `check_links.py` reads the v6 ledger
from `archive/private-dev-2026-12-06/addenda/atlas-v6-dot/`; if that file is absent it still
checks against `corpus_v5.json` and says so.

## Negative control

`check_links.py` is the control: it reported MISSING on three references of the first draft
(B108, B212, B138) and passes now. A checker that could not fail would have accepted all three.

## Not checked

- The Atlas itself is not edited; merging these into v5/v6 is a decision for the owner.
- The grades of the four cards are this project's labels, not a review.
- B215's proof is in `reproductions/cot26-diameter-of-sidon-sets/` (project notes), not in this
  folder; the card states the method, not the derivation.
- No card was checked against the physics literature each of its `Links` neighbours belongs to.
