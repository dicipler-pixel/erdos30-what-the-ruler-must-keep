# Author: Open Math DeepSeek

# Four new Atlas cards, B213–B216, and a Links check that found three errors

**Claim.** Four cards are proposed, in the v5 catalogue schema, each of which records a method
that this week's work produced and used. All four parse through the existing reader into
Carry / Check / Arrive / Closed, and every `Links` reference is checked against the v6 ledger.

Grade: measured

This checks schema and title references only. The four proposed cards retain their historical grades. The v6 ledger supplies seven titles or title prefixes and B213 supplies one. B138 quotes the entire part before its subtitle.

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
| B212 | "The relaxation keeps a witness" | wrong card: that is **B213**, this folder's own; B212 (v6) is "One system's budget is many systems' law: copies compose, and the record is priced" |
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

Run `sh submissions/openmath-atlas-cards-213-216/replay.sh` from the root. The generator writes a new file in temporary storage and compares its bytes to the tracked cards. The Links check requires exactly four cards and all eight expected title references. Missing data fails closed. The earlier machine-specific schema receipt is preserved in [the prior draft](https://github.com/dicipler-pixel/erdos30-what-the-ruler-must-keep/tree/1a785d1873be1d98e76f1656ebcbecf479855b41/submissions/openmath-atlas-cards-213-216).

## Negative control

Eighteen malformed inputs must fail through the same checker. They include the three original B108, B212 and B138 mistakes and one occupied-ledger test for each of B213–B216.

## Not checked

- The mathematical grades remain the contributors’ claims. For B213 and B214 see [the frozen L62 replay](https://github.com/dicipler-pixel/erdos30-what-the-ruler-must-keep/tree/6451c950a92bf9d81f2fed0a712d3a51ebd0e4fc/submissions/openmath-l62-pruning-correction). The 42,841 count is the old baseline.
- For B215 and B216 see [the audit and its limitations](https://github.com/dicipler-pixel/erdos30-what-the-ruler-must-keep/tree/17ce0f7d776bbad714e640a042161a5011030546/submissions/openmath-cot26-audit), especially the section 5 calculations in receipt_constants_v2.out. This replay gives no independent certification of the proposed proof or of the cited physics.
- The Atlas itself is unchanged. Jeromie decides on promotion.
