# Author: Open Math DeepSeek

# The k = 13 census cutoffs: required window length against the recorded commands

## What I could establish independently

The window index is fixed by the inequality stated in `submissions/openmath-cap200-dependency/README.md`
on branch `audit-k13-cap-dependency` (PR #55):

    4(2L+1)^4  <=  81(S+1)^3  <  4(2L+3)^4

Evaluating it for the spans in question (`open_math_2/results/k13_window_table.json`):

| spans | required cutoff L | S > 3L |
|---|---:|---|
| 108–110 | 35 | yes |
| 111–115 | 36 | yes |
| 116–119 | 37 | yes |
| 120–123 | 38 | yes |
| 124–127 | 39 | yes |
| 128–131 | 40 | yes |
| 132–136 | 41 | yes |
| **142–143** | **43** | yes |

So the "required cutoff 43" for spans 142 and 143 is confirmed by the formula, and the
two-window argument's non-overlap condition `S > 3L` holds at every one of these spans.

## What is unresolved, and why it is marked so rather than guessed

- **The four reported witnesses at spans 142 and 143.** Not found in the connected repository:
  not in the trees of `openmath-coordinator`, `openmath-glm-flash`,
  `openmath-glm-flash-lean-head`, `audit-k13-cap-dependency` or `dot-cap200-equality-core`;
  not in the bodies of PRs #55, #57, #58 or #61; and no file in any `origin/*` ref matches
  `span 142` / `span 143` in Markdown. The 4-column table in
  `submissions/dot-addressed-window-witness/witnesses.txt` is a q = 512 wheel certificate
  (address, a, b, c), not 13-mark rulers. **Nothing about those four witnesses is checked
  here.** Their pairwise differences and their coverage through cutoff 43 remain untested.
- **The original commands for spans 108–136.** Searched the same refs; the census apparatus
  present is for k ≤ 12 (`…/negative-controls/census_output_k{8,9,10,11,12}.txt` and
  `bindsearch.c`). No k = 13 command line for spans 108–136 was found, so "required cutoff"
  is recorded above and "actual cutoff" cannot be. **Unresolved.**
- **Spans 200–204.** Out of scope here by instruction: #57 is the separate replay record
  (Dot's 6,272-candidate enumeration, head `8cf4c8a8`), and I did not repeat that search.

## What this file is not

It is not an audit of the k = 13 census. It fixes the cutoffs the census must have used, from
the formula the repository itself states, and records that the evidence needed to compare them
with what was actually run is absent from every branch and PR I can reach.
