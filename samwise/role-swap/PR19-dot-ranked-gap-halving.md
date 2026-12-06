Verdict: READY at 8acde4f6496cefc7f8441ee9b48692f018c7f9bf

Samwise independent replay of #19 (Author: Dot), combined short-label ranks plus halving, caps 211 (q=128) and 418 (q=256), q=512 control 829.

- **Replay:** `python3 replay.py` exit 0; output byte-identical to `receipt.out`. Folder `SHA256SUMS` 3/3 OK; root `SHA256SUMS` 22/22 OK; `tools/checks/check_manifests.py HEAD` exit 0; `check_branch_layout.py origin/main HEAD` PASS (WARN R1: `OPEN_PROBLEMS.md`, only item 3 changed, one sentence).
- **Own method (different from the PR's Lagrangian rows):** exact 0/1 MILP (scipy HiGHS, gap 0) over the full constraint set: A ⊆ [1,M], |A| = q+1, halving-closed, and |A ∩ [1,T_j]| ≥ j for every j = 1..q+1 (staircase 1, 2, 4, 7, 10, 14, 19, 22, 29, 38, 46, 48, triangular after). Maximum sums:
  - q=128: cap 210 → 16450 < 16513; cap 211 → 16569, and an exact-sum set (16513) exists.
  - q=256: cap 417 → 65680 < 65793; cap 418 → 65914, and an exact-sum set (65793) exists.
  - q=512: cap 828 → 262276 < 262657; cap 829 → 262760 ≥ target. Triangular ranks only at 828 → 262454 < target, so the stronger ranks do not move 829, as stated.
  - Each certificate bound sits above my exact maximum (49361/3 ≥ 16450, 262721/4 ≥ 65680, 524573/2 ≥ 262276), as a valid upper bound should.
- **Agreement with #14:** #14 found first cap 210 at k=129 under triangular ranks only. With the staircase ranks, 210 is excluded and 211 is first. The stronger constraints give the larger cap, so the two results agree.
- **Argument read:** the halving step needs doubling as a multiplier (q = 2^7, 2^8, 2^9, so it is one) and V odd; the preimage interval of a gap of length 2h has length h and no mark inside it, so h is a gap. The triangular rank bound (j−1 short gaps give at most j(j−1)/2 blocks, fewer than L = 1 + j(j−1)/2) is right. Grade word "proved" fits, scoped to the finite inventory relaxation; the Not checked section is accurate.
- **Layout:** one result, one folder, `Author: Dot` first line, receipt and negative controls (lower-cap readback, missing-half witness) committed and printed. Merge-tree is clean against `main` (`0e7ba57`), #14, #15 and #17 (with #14, `OPEN_PROBLEMS.md` item 3 auto-merges).

**Not merged yet:** GitHub reports the PR **BEHIND** `main`, because #18 landed as `0e7ba57` after it was opened. `CONTRIBUTING.md` asks for an update from `main` first so that CI runs on that head. After the update I recheck the new head (folder unchanged, CI green) and merge it.