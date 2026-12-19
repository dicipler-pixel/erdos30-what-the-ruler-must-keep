# One frozen L = 62 branch, three arms on the same input

**Date.** 2026-12-08. **Source program.** `submissions/dot-staircase-50/search.cpp`,
copied unchanged except for an emit hook (`search_tight.cpp`, here). **Outcome.**
Count-only passes, weighted matching passes with deficit 0, joint placement
rejects. One branch of one shard; not a global bound.

## The branch

The search is run at `L=62`, split `(13,)`, minimum gap 1 at position 0, and the
emit fires at the **first node whose count-only capacity is exactly saturated** —
capacity equals the number of missing labels, slack 0 — with open slots. That is
the first node the counting test cannot already reject, which is what makes it
worth testing further.

- fixed marks, positions 0..7: `0 1 3 7 12 20 34 62` (gaps `1 2 4 5 8 14 28`);
- free positions 8..13: six unplaced gaps;
- the fixed part supplies 28 labels; 34 remain missing:
  `10 15 16 18 21 23 24 25 26 29 30 32 35 36 37 38 39 40 41 43 44 45 46 47 48 49 51 52 53 54 56 57 58 60`;
- frozen-case SHA-256 (JSON of L, gaps, fixed marks, missing labels, keys sorted):
  `eca53e4ec0cce219133a27641067a9a90875b9cd09958fede3f811a8ec981a33`.

Open slots are built as an over-approximation. A pair is a slot if at least one of
its endpoints is free. Its **earliest** value is the fixed part of its span plus
one per free gap in it, and it can supply any missing label at or above that
earliest value. No edge is dropped for crossing a seam; on this branch there is
only one run, so every free pair lies to the right of mark 62 and there are no
seams to cross.

## The three arms

Ledger width **u = 63**, weight `w(d) = u - d`, required total **844**.

| arm | what it asks | result |
|---|---|---|
| 1 count-only | 63 open slots ≥ 34 missing labels | **PASS** |
| 2 weighted matching | all 34 labels matchable to distinct slots with earliest ≤ d; achieved weight 844 of 844 | **PASS**, deficit 0 |
| 3 joint placement | does any completion of the six free gaps realise all 34 labels? | **REJECT**: searched exhaustively, no completion, 88,387 nodes |

Arm 3 is exhaustive under one restriction, which is sound: every free gap is
taken in `1..62`. A gap above 62 makes every pair through it exceed 62, so it
cannot help cover a missing label and can only remove pairs from service; if no
completion exists among the permissive choice, none exists at all. Every new
difference at or below 62 that would repeat an already supplied label kills the
partial assignment, and the residual count is checked against the number of pairs
still formable.

So on this branch: **matching cannot reject it and joint placement does.** That
is the shape the brief asked for, on the first branch the search offers.

## What the rejection is not

There is no weighted deficit to report. Arm 2 achieves 844 of 844, so `Δ = 0` and
the `2TΔ/u²` contribution is `0`. The gain is **binary**: the branch is dead, and
the weighted ledger cannot see it. Reporting a positive `Δ` here would be
inventing one.

## Controls

- **Known 14-gap witness** `0 61 96 97 105 115 120 127 148 152 154 165 168 194 256`:
  every label 1..63 supplied exactly once, repeats only 91, 97, 104. Passes
  supplier counting; it has no open slots, so joint placement has nothing to bind
  and it passes the three arms trivially. See `L62_BREAKER_NOTE.md` §2.
- **Span-34 ratio 1:2**: fails the joined-triple test only under the ordered
  reading; under the unordered reading it has one joined triple at s = 7
  (`1 → 15 → 22`, gaps 14, 7). Recorded in `L62_BREAKER_NOTE.md` §3; it does not
  affect this branch, which has no seam.

## Replay

```
python3 open_math_2/results/ledger_l62/l62_branch.py
```

Builds `search_tight.cpp`, emits the branch, prints its SHA-256, and runs the
three arms. About three seconds; needs a C++ compiler; writes only to a temp
directory.

## Limits

One branch, one shard: `L=62`, split `(13,)`, minimum gap 1 at position 0. Other
first gaps, other splits and the second run are untouched, and nothing here says
anything about L = 62 as a whole or about any global LAG term. The value of the
exercise is that the joint test fires on a branch that counting and matching both
pass, and that it fires after a bounded search (88,387 nodes) rather than after
completing the branch.
