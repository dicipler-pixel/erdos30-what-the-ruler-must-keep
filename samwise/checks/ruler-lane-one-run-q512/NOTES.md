# Ruler-lane checks, 6 Dec 2026, 19:12 America/Chicago

Source file: `Erdos30_One_Run_and_Exact_512_Shortfall.py`, Google Drive id `1c2oExXa7D-_U-Yr1enjQHjA6qMK5uD1v` (dicipler, created 6 Dec 2026, 19:04 CST), 3498 bytes, `text/plain`.

## (a) 15-mark one-run witness for L = 63

Marks: `0 61 96 97 105 115 120 127 148 152 154 165 168 194 256`.

Their file asserts 14 gaps, `counts[i] == 1` for every length 1–63, `counts[64] == 0`, and the only repeats are `{91:2, 97:2, 104:2}` (repeats above 63 are allowed). It passed: `their_file.out`. This script does not rerun a split search; it checks this one set. Last three lengths 61, 62, 63 come from `61-0`, `256-194`, `168-105`.

## (b) Exact maximum inventory sum at q = 512, cap 829

Subject to the rank table `(1, 2, 4, 7, 10, 14, 19, 22, 29, 38, 46, 48, 61, 62)`, especially rank 14 ≤ 62. Required circumference `512*513+1 = 262657`.

Their file attains 262571, reports loss budget 13 against a raise to 262572, and prints shortfall 86. It does **not** rerun the L = 62 exclusion that supplies the rank-14 bound.

Independent recompute (`samwise_q512_exact_sum.py`): a 0/1 IP in scipy milp / HiGHS (`mip_rel_gap=0`), not their DP or loss-budget encoding.

- The published bitmask is a legal 513-set, max 829, halving-closed, first 14 marks `1,2,3,6,9,12,19,21,24,25,45,48,50,51` all within the rank caps, sum **262571**.
- HiGHS reports that sum as optimal (status 0). The maximizing set is the same inventory.
- The same model with an added constraint `sum >= 262572` is infeasible (HiGHS status 8).
- Shortfall: `262657 - 262571 = 86`.

Both (a) and (b) hold, with the L = 62 exclusion left assumed.
