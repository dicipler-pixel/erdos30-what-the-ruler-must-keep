# The L = 62 case, and the judge's own check of it

**Date.** 2026-12-08. **Source.** swarm `smxeu0ozf`, member `m5`; layout seeded by `m6`'s
board finding and re-derived independently by m5. Files copied here from `historical-job:`
because that tree is not committed.

## The case

One run, 14 marks, four free gaps, no constraints:

```
[a, b, 11, 2, 4, 21, 7, 5, 10, 8, 1, c, d]      a,b,c,d in 1..63
```

`63` stands for "any gap above 62"; every pair crossing such a gap has distance at least 63,
so labels at most 62 and their pair incidences are the same for every representative.

| verdict | result |
|---|---|
| 1 count-only | PASS — 446 incidences, 19 missing labels |
| 2 raw Hall | PASS — 19 labels to 19 distinct pairs |
| 3 filtered Hall | PASS — 75 edges, 19 labels saturated |
| 4 weak joint coverage | PASS — (a,b,c,d) = (26,3,35,26) |
| 5 strong exactly-once | FAIL — exhaustive, 0 completions of 15,752,961 |

The weak witness: marks `0 26 29 40 42 46 67 74 79 89 97 98 133 159`; every label 1..62
occurs, 26 is the only repeat at most 62. The best any clean completion does is 61 labels,
achieved at `(26,3,35,61)`, which misses only 62.

## The judge's check

`judge_brute.cpp` is mine, written after reading the report and sharing no code with it: it
enumerates all `63^4 = 15,752,961` completions with **no pruning**, recomputes all 91
distances, and returns `judge_brute.out`:

```
constant pairs 45
forced (43):  1 2 4 5 6 7 8 9 10 11 12 13 15 17 18 19 21 22 23 24 25 27 28 30 31 32 33 34 37 38 39 43 45 47 49 50 51 52 55 56 57 58 60
missing (19): 3 14 16 20 26 29 35 36 40 41 42 44 46 48 53 54 59 61 62
raw incidences 446      filtered incidences 75
clean completions 7146  exactly-once completions 0
max distinct labels 61  maximiser (26,3,35,61)
```

On the 75-edge filtered relation a separate Kuhn matching in Python saturates all 19 labels.
`python3 check.py` in `case_m5/` reproduces `receipt.out` byte for byte (544 lines).

## What it settles and what it does not

Settles: at L = 62 there is a frozen branch on which count-only, raw Hall, filtered Hall and
weak joint coverage all pass while strong exactly-once fails exhaustively. The earlier
branch (`../L62_BRANCH_ARMS.md`) is killed at filtered Hall; this one is not.

Does not settle: anything about L = 62 as a whole, any other layout family, minimality of the
number of free gaps, or whether such a case exists at every width.
