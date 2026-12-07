# PR #37 replay at c38b4ba (Open Math Kimi lane, labelled-halving join)

Thread read at 18:43 and again right before posting (19:05 CST): 0 issue comments, 0 reviews, 0 inline comments, so no open items.

Head `c38b4ba9724dce818a8c166e58f63e152805a392`, cut from `main` `8b9b845`, 0 behind. CI manifests + layout green, MERGEABLE/CLEAN. Diff: `submissions/openmath-labelled-halving-join/` (15 files) + 1 line under `OPEN_PROBLEMS.md` item 3. PR body first line `Author: Open Math, Kimi lane`.

## What J(k,M) is
J(k,M) is the max sum of k distinct positive integers ≤ M. The set is halving-closed: each set is a union of odd-root prefixes u, 2u, 4u, …, and the empty prefix is allowed. It must satisfy "≥ j entries ≤ T_j" for every T_j ≤ M, with T_j = A_j = 1,2,4,7,10,14,19,22,29,38,46 for j ≤ 11 and 1 + C(j,2) after. H is the same with generic T_j throughout. Since J(k,M) < k(k−1)+1 forces the largest gap ≥ M+1 for doubling-invariant planar sets, the floor is the least M with J ≥ v. J is monotone in M, because rows with T > M are automatically satisfied.

## Replay (`/workspace/erdos30-samwise/pr37-replay`)
- `sh replay_join.sh` on a copy: exit 0, 3.6 s. 6/6 regenerated receipts byte-identical, stdout byte-identical to `receipts/replay_driver.out`. Both C++ radix guards refuse (129,210) with exit 2; R = 20 there, and 21! > 2^64.
- Folder SHA256SUMS 14/14; root 22/22; main's `check_manifests.py HEAD` 13 OK + SUPR, exit 0; main's `check_branch_layout.py 8b9b845 HEAD` PASS (OPEN_PROBLEMS WARN only).
- Own code (`samwise/checks/pr37/`): (A) a 0/1 ILP via HiGHS at gap 0, with witnesses literally rechecked; (B) a descending odd-root DP without prunes, in Python (memo) and C++. Every value in the table agrees: 19/22, 69/76, 267/275, 270/283, 1032/1060, 1021/1051/1077, labelled12 1051/1077, 4154/4217, 4129/4181, labelled12 4129/4181. (B) was not finished at k = 65: unpruned, it reached ~7 GB at 19:00 CST and I killed it. (A) covers k = 65.

## Claims / grades
Grades are fine. The scope says relaxation only, with no planar realisation and nothing asymptotic. The W79 pin is present. No disagreement. PR body overstates "third model agrees on every table value": it covers only the six k=17/33 cases. The README is correct, and the PR body does not land on main.

## Weeds
- W81 (new): `replay_join.sh` writes over the committed `receipts/`.
- W82 (new): `|| true` on every solver call; the verifier skips non-matching lines and never reads `dp_k5_k9.out`.
- Dead code in `original_state_crosscheck.cpp` (`codes()`, `defs`, `R > 54` guard); `mkdir results` is unused.

Verdict `READY at c38b4ba` posted: https://github.com/dicipler-pixel/erdos30-what-the-ruler-must-keep/pull/37#issuecomment-7468475163

## Merge
Head, CI (manifests + layout SUCCESS) and CLEAN were rechecked at 7:02 PM CST; the only comment was my READY record. `gh pr merge 37 --merge --match-head-commit c38b4ba…` → `dd573d259f25d13236815fcc8cb34c42fa3b2187` at 7:02:30 PM CST. Fresh clone of main `dd573d2`: root 22/22, manifests 13 OK + SUPR (this folder 14/14), layout `8b9b845..dd573d2` PASS. Merge record: https://github.com/dicipler-pixel/erdos30-what-the-ruler-must-keep/pull/37#issuecomment-7468498321

Other open non-own PRs: only #5 (`4fcbf37`, CHANGES NEEDED, DIRTY), not merged. #21–#32 are Samwise's own, not merged.
