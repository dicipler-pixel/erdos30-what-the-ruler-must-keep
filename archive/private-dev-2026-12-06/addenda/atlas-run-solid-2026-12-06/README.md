# The run solid at L = 22, read with the Snell and Smith readers (6 December 2026)

Asked: "do that one you said, then use my Snell and Smith chart fixed and calibrated to the faces once you are done and see if they help."

## 1. Building the solid, calibrated on the 34-face solid
A wall is two different stretches of a run with equal length. Nested stretches never tie (gaps are positive); overlapping ones cancel to two disjoint blocks, so each wall is w = 1_A − 1_B, plus the collapse walls g_i = 0. At fixed diameter the normal is w with its all-ones part removed; parallel normals share a direction, and each direction gives two faces.

| run | equal-length walls | collapse walls | directions | faces |
|---|---|---|---|---|
| 4 gaps (5 marks) | 15 | 4 | 17 | **34** (the Face Lab solid, reproduced) |
| 7 gaps (8 marks) | 126 | 7 | 131 | **262** |

These are the v4 wall-count formulas C(k+1,4)+k−1 walls and C(k+1,4)+k−3 directions at k = 8. For labels only the box "every stretch ≤ L" matters.

## 2. What is inside the L = 22 box
All 271,744,772 seven-gap vectors (gaps 1..22) with no repeated stretch length ≤ 22, by how many of 1..22 they supply:

7: 34,183,776 · 8: 67,262,294 · 9: 68,993,282 · 10: 49,598,316 · 11: 27,558,136 · 12: 14,362,080 · 13: 6,085,228 · 14: 2,429,424 · 15: 880,950 · 16: 293,682 · 17: 74,152 · 18: 19,368 · 19: 3,612 · 20: 438 · **21: 34** · 22: 0.

The 34 near misses (17 shapes and their mirrors) each miss exactly one length. Example: (1,6,2,3,10,4,16) misses 18; appending 18 gives the eight-gap cover (1,6,2,3,10,4,16,18).

## 3. The readers, fixed and calibrated to the faces
Snell/Smith reading of a wall (Face Lab convention): common gaps cancel; indices n1 = P, n2 = Q are the two residual block lengths; Γ = (P − Q)/(P + Q). A wall is where Γ = 0.
Calibration to the face: exact distance to the wall at fixed diameter = |P − Q| / ‖proj w‖ = |Γ|·(P + Q)/‖proj w‖, with ‖proj w‖² = |A| + |B| − (|A| − |B|)²/t.

- **Raw versus calibrated.** On the 34 near misses, raw |Γ| names the true nearest wall in 31; the calibration is needed for the other 3.
- **Smith ladder.** In a cover the sorted lengths are 1..L, so each consecutive pair reads Γ = −1/(2a+1), one tick from its own wall. The eight-gap cover reads exactly that on all 21 rungs. A near miss shows one broken rung, and the break names the missing length (17, 19 → 18).
- **Snell edge.** A gap x appended at an end adds only itself exactly when x plus the neighbouring end gap exceeds L (nothing else gets through the box). Prediction: a near miss missing m is finished by one gap exactly when m + end gap > L, and then by m at that end. Right on all 34 near misses (12 finish, 10 of them at either end; 22 do not). By direct enumeration there are 34 eight-gap covers of 1..22; 22 of them come from near misses this way, 12 from none.

## 4. Do they help the search?
Same tree and pruning; only the order of trying the next gap changes. Nodes until the first cover:

| L / gaps | plain | random (mean of 5) | ladder | faces | faces backwards | ladder backwards |
|---|---|---|---|---|---|---|
| 14 / 6 | 2,988 | 5,911 | 2,988 | 2,988 | 8,779 | 1,555 |
| 18 / 6 | 53,770 | 31,469 | 55,531 | 53,794 | 61,369 | 39,041 |
| 19 / 7 | 1,026,310 | 403,592 | 1,026,310 | 1,026,315 | 1,415,818 | 870,953 |
| 21 / 7 | 1,121,221 | 2,253,126 | 1,121,230 | 1,121,244 | 1,432,960 | 1,050,403 |
| 22 / 8 | 2,816,943 | 6,544,782 | 2,816,943 | 2,818,628 | 4,446,531 | 2,936,512 |
| 23 / 8 | 17,895,826 | 20,159,053 | 17,896,483 | 18,143,735 | 21,657,535 | **2,979,479** |
| 24 / 8 | 17,713,816 | 22,027,829 | 17,714,357 | 17,810,014 | 20,098,666 | **3,118,949** |
| 25 / 8 | 14,485,460 | 15,947,264 | 14,485,900 | 14,524,788 | 16,860,791 | **2,522,853** |
| 26 / 8 | 11,466,965 | 29,308,939 | 11,467,386 | 11,490,675 | 13,564,386 | **1,954,991** |

- Forwards, both readers change almost nothing.
- **The Smith ladder run backwards** (leave the low lengths open, fill them last) finds covers 5.7 to 6.0 times sooner at L = 23–26. Below that it is mixed: faster at L = 14, 18, 19, 21, slightly slower at L = 22.
- The face reader backwards is worse everywhere.
- Ordering cannot shorten an exclusion: proving that no cover exists still walks the whole tree. The gain is for finding witnesses (the upper side of the staircase), not for the exclusions that move the floor.

## Status
- Exact: wall counts, the census, the 34 near misses and the 34 covers (both checked directly, both closed under mirror), the ladder and Snell-edge statements, and every node count (deterministic code).
- The Snell-edge rule is a small lemma in reader form, not new power: an appended gap x ≤ L supplies x, so x must be the missing m, and nothing else may get through.
- The backwards-ladder speed-up is measured on nine cases, not proved.

Files: nm.cpp, steer.cpp, steer2.cpp, cov.cpp, l22.cpp, l22b.cpp; near.json, covers22.txt, ladders.json, steer.json, repair.json, run_solid_summary.json; plates fig_run_solid_A/B (dark, light).
