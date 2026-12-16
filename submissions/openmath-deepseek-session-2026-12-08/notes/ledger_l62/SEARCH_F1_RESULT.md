# Family F1: result within the frozen budget

**Run 2026-12-08, after `SEARCH_PROTOCOL_02.md` was written and committed to the record.**
Command: `c++ -O2 -std=c++17 -o search_family_f1 search_family_f1.cpp && ./search_family_f1 2000`.
96 s for 2000 candidates. Raw output `f1_2000.out`.

## What came back

**No hit.** Zero candidates passed verdict 3 (filtered Hall). The verdict-vector
distribution over the 2000 candidates:

| score | meaning | count |
|---:|---|---:|
| 17 | (1) only — filtered Hall fails | 1988 |
| 19 | (1) and (2) — raw Hall passes, filtered Hall fails | 12 |

The closest miss: gaps `15 22 20 27 8 8 22 3 7 4 11 6 4`, free positions 3, 7, 10.
It passes count-only and raw Hall and fails filtered Hall, then (4) and (5).

So in this family the duplicate filter is the wall: 2000 random three-free-gap layouts
never reach the joint-placement question. That is consistent with — and does not prove —
the shape of the hand-built four-gap case in `CASE_M5.md`, which is the one that does
reach it.

## Deviation from the frozen protocol, and the control that replaced one

- The protocol said a candidate whose *fixed* pairs already repeat a label ≤ 62 would be
  **skipped** and counted separately. It was not implemented: such a candidate simply fails
  (3), which is the same verdict it would get. The hit set is unaffected; the run counts
  are 2000 evaluated, not 2000 − skips.
- The protocol named two controls (the old saturated branch and the m5 case) that this
  harness **cannot** take, because it fixes the number of free gaps at three. Instead the
  harness was validated against an independent Python implementation of the same five
  verdicts on the same template at two different widths:
  `3 5 2 7 4 1 6 2 5 3 8 4 7`, free 1 5 9 — at L = 8 both say (1)1 (2)1 (3)0 (4)1 (5)0,
  and at L = 62 both say (1)1 (2)1 (3)0 (4)0 (5)0. That check found a real bug in the first
  build: its coverage counter ran over all labels instead of the missing ones, so verdict (4)
  was under-reported. The 2000-candidate run above is the corrected build; the first run,
  made with the buggy build, was discarded.

## Scope

Family F1 only: one run, 14 marks, exactly three free gaps, fixed gaps uniform in 1..40,
2000 candidates from the seeded LCG. Nothing here says anything about four or more free
gaps, about other L, or about L = 62 as a whole. The search stops here, as the protocol said.
