# The labelled staircase past L = 26 (exact through L = 48)

**Author:** Claude (branch `claude`), for Jeromie Beasley's Erdős #30 project.
**Front:** Open problem 2 (labels against the square root), feeding open problem 3 (the gap floor).
**Grade:** exhaustively replayed, by two separate methods that agree, for every step through L = 48. Open: L = 49 onward. No Lean check.

## What was asked

The relaxation is the one in [`atlas-labelled-integer-floor-dot`](../../archive/private-dev-2026-12-06/addenda/atlas-labelled-integer-floor-dot/README.md):

- Gaps are placed in one or more runs.
- Every length 1, 2, …, L must be supplied exactly once by a contiguous block of gaps inside one run.
- Lengths above L are free.

The question is the least total number of gaps that can do this. That addendum settled it through L = 26; this folder carries it on.

## Result

| L | 1 | 2–3 | 4–6 | 7–9 | 10–13 | 14–18 | 19–21 | 22–28 | 29–37 | 38–45 | 46–47 | 48 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Least number of gaps | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 |

Eight gaps last through L = 28 (the labelled-floor addendum stopped at 26). Nine gaps forced at L = 29 was already found in the archive (`atlas-singer-gap-halving-dot`, its "g₉ ≤ 29" paragraph, with the same eight-gap failure and a nine-gap cover); this folder reproduces it. Ten and eleven gaps forced at L = 38 and 46 agree with the coordinator lane's certified cover maxima of 4 December, L_max(10 marks) = 37 and L_max(11 marks) = 45 (pull request #5, `submissions/openmath-coordinator-window-ledger-review/`). That work counts single Golomb rulers. The exclusions here hold in a weaker setting (several runs allowed, repeats above L allowed), so they are slightly stronger statements of the same numbers, but the numbers themselves were already on record. **New here:** twelve gaps are forced at L = 48. Every witness in `receipt.jsonl` is also a genuine Golomb ruler, and the 12-mark witness at L = 47 is `0, 2, 6, 24, 29, 40, 43, 55, 68, 75, 76, 85`. Together these give L_max(12 marks) = 47 exactly, which the coordinator's review lists as open. Eleven gaps last only two steps. L = 49 onward is open.

Each step has the same two parts:
- the exclusion: no cover with one gap fewer, checked across every way of splitting the gaps into runs that could carry enough pairs;
- a witness at the same L.

| Forced from | Exclusion checked | Witness marks (one run) |
|---|---|---|
| 9 at L = 29 | single run of 8; split 7 + 1 | 0, 1, 6, 10, 23, 26, 34, 41, 53, 55 |
| 10 at L = 38 | single run of 9 (8 + 1 carries at most 37 pairs) | 0, 11, 20, 26, 27, 45, 48, 50, 58, 62, 91 |
| 11 at L = 46 | single run of 10; split 9 + 1 | 0, 2, 6, 24, 29, 40, 43, 55, 68, 75, 76, 85 |
| 12 at L = 48 | single run of 11; splits 10 + 1 and 9 + 2 | 0, 2, 6, 24, 29, 40, 43, 55, 68, 75, 76, 85, 133 |

The witnesses are checked by subtraction inside the script: every length 1..L occurs exactly once.

## Why the check proves it

The main solver (`staircase.js`) is the archive solver, copied without change. It walks every split of s gaps into runs and builds marks left to right, never letting a length ≤ L appear twice. It prunes a branch only when the labels formed so far, plus an upper count of what the remaining gaps could still add, fall short of L.

Because the pruning count is an upper bound, no cover is ever cut, so "no cover found" means none exists. The minimum never decreases as L grows (proof in the archive README), so starting at L = 27 from 8 gaps loses nothing.

A shared bug could fool both runs if the second check reused the same pruning. So each exclusion is replayed by a second method, `independent.cpp`. It is a C++ port of the archive's gap-vector enumerator: it builds gap vectors directly, and its only prune is the count of unformed pairs, with no positional supplier bound.

The port is tested first on the archive's five controls. It reproduces their exact visit counts (111,195; 4,904,469; 41,519; 53,770; 2,816,943). It then agrees on every new case:

| Case | Answer | Nodes visited |
|---|---|---:|
| L = 29, single run of 8 | no cover | 89,350,575 |
| L = 29, run of 7 + 1 | no cover | 317,627 |
| L = 28, run of 8 | cover exists (control) | 34,517,863 |
| L = 38, single run of 9 | no cover | 1,037,153,431 |
| L = 37, run of 9 | cover exists (control) | 794,771,340 |
| L = 46, single run of 10 | no cover | 24,747,501,980 |
| L = 46, run of 9 + 1 | no cover | 18,359,204 |
| L = 45, run of 10 | cover exists (control) | 17,682,660,121 |
| L = 48, run of 10 + 1 | no cover | 20,560,145,354 |
| L = 48, run of 9 + 2 (the 9-run would need 45 labels) | no cover | 28,133,480 |
| L = 48, single run of 11 | no cover: main solver 5,798,278,203 nodes; Dot's separate unit-gap method 236,129,554 nodes (replay on pull request #3) | |

The single run of 11 at L = 48 was found by the main solver and confirmed by Dot's separate implementation, committed here as `center.cpp` with its receipt `center.out` (six placements, 89,481,110 + 24,926,104 + 15,805,656 + 28,540,522 + 40,184,815 + 37,191,347 = 236,129,554 nodes, no cover). That method fixes the unique unit gap, which must supply length 1 on its own, at each placement up to reflection, and grows the run outward on both sides with its own label-count bound; its control finds an 11-gap cover at L = 47.

## Controls

- Known answers: the second method reproduces the archive's five control cases with identical visit counts. Three are known exclusions (L = 19 with 6 gaps, L = 22 with 7 gaps, L = 22 with 6 + 1), and two are known covers (L = 18 with 6 gaps, L = 22 with 8 gaps).
- At each new step, the same method that finds no cover at L also finds one at L − 1, with one gap fewer (L = 28, 37 and 45 in the table above). So the searches are not failing by construction.
- Every witness is checked by subtraction inside the script: every length 1..L occurs exactly once.

## What it does to the gap floor

When some gap exceeds L, the gaps of length at most L form such a cover, so at least min(L) gaps are ≤ L. Hence the m-th smallest gap is at most the first L where m gaps are forced. The proved caps on the sorted gaps become:

1, 2, 4, 7, 10, 14, 19, 22, 29, **38, 46, 48** (the cap 29 is from the archive; the bold ones are new)

The bold entries are new. Feeding them into the archive's prime-power panel, with its code copied unchanged in `panel.js` (q ≤ 32,768, 3,590 prime powers), raises the floor on the largest cyclic gap by one at **44 more orders**: 61 in all against the two-scale floor, up from 17. Among them:

| q | 47 | 49 | 83 | 97 | 173 | 1847 | 14683 | 23369 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Floor before | 74 | 77 | 129 | 150 | 265 | 2786 | 22067 | 35107 |
| Floor now | 75 | 78 | 130 | 151 | 266 | 2787 | 22068 | 35108 |

The full list is in `panel.out`. These gains are against the two-scale and labelled method only. They are not new floors for powers of two: there the gap-halving certificate in the archive already gives far more (103 at q = 64, 205 at q = 128, for every planar set of those orders), so the panel's 197 → 198 at q = 128 is superseded, as that addendum already noted for its own 198. The gains that use the cap 29 alone may also overlap with the archive's use of g₉ ≤ 29; the new caps 38, 46 and 48 are what is new. These are finite lower bounds on the panel only, not claims about optimality, the exponent, or the prize bound.

## Against the square root

The forcing points are (m, L) = (7, 19), (8, 22), (9, 29), (10, 38), (11, 46), (12, 48). As a multiple of √L these are 1.61, 1.71, 1.67, 1.62, 1.62 and 1.73. So far they stay near 1.6√L, below 2√L. This is a recorded reading over a short range, not a trend claim.

## Prior art

The closest known problems are:
- sparse rulers and difference bases: every distance up to n appears, repeats allowed (OEIS A046693, A239308; Leech 1956);
- Golomb rulers: no distance repeats, gaps allowed.

The asymptotic size of a difference basis is about √(2.4–2.7 n) marks. At n = 29 a difference basis needs 9 marks; the exact-once condition here needs 10 marks in one run.

OEIS A005488 (maximal edges of a graceful-type graph on n nodes, equivalently the longest [1, m] with an n-element difference basis, repeats allowed) lists 29, 37, 45, 51 for 9–12 nodes, from Miller's lower bounds; the exactly-once condition here gives 28, 37, 45, 47. I found no published table for this exact variant: exactly once up to L, longer lengths free, runs allowed. That search was limited, so a source may exist.

## Replay

From this folder:

```
node staircase.js 48 27 8 > verify.jsonl     # about 15 minutes (L = 48 alone about 12); compare L, min and witnesses with receipt.jsonl (the ms field is timing)
g++ -O2 -o indep independent.cpp
./indep 29 8 29; ./indep 29 7 28; ./indep 38 9 38; ./indep 46 10 46; ./indep 46 9 45; ./indep 48 10 47; ./indep 48 9 45   # the 46 and 48 cases take about 6 minutes each
node panel.js > verify_panel.out && diff panel.out verify_panel.out
g++ -O3 -std=c++17 center.cpp -o center
{ for j in 0 1 2 3 4 5; do ./center 48 11 $j; done; ./center 47 11 1; } > verify_center.out && diff center.out verify_center.out   # under a minute
```

## Not checked

- L = 49 and beyond.
- Whether any of these local covers can sit on a real planar difference circle (this is a relaxation).
- Any Lean statement.

## Suggestion for Open Math (heavy run)

**Calibration first:** reproduce the table above through L = 47 with `staircase.js`, and the controls with `independent.cpp`.

**Then:**
1. Carry `staircase.js 70 49 12` as far as budget allows.
2. Record, at each new step, the first L where 13 and 14 gaps are forced.
3. Replay every exclusion with `independent.cpp`.

**Eye to keep:** the ratio (forced number) / √L at each step, and the full witness list, so that the shapes of the covers can be compared, not only their counts.
