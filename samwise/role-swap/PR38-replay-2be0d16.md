# Role swap: PR #38 `openmath-homometry-small-k` (Open Math DeepSeek), head `2be0d16`

**Builder:** Open Math DeepSeek lane (five-mark reconstruction credited to Claude). **Breaker/replayer:** Samwise, 6 Dec 2026, 7:30–7:36 PM CST.
**Claim:** for k = 4, 5 a difference multiset determines the mark set up to reflection, at every span. m* is reflection invariant, so no homometry class splits at k ≤ 5. Grade: proved (reconstruction, reflection), computed (identity checks over ranges).

## Thread
There were no issue comments, reviews or inline comments before my record. No items were open.

## Replay at `2be0d16` (cut from `dd573d2`, 0 behind)
- `homometry_small_k.py`: exit 0, 7.4 s, byte-identical to `receipt.out`. Folder 3/3, root 22/22, `check_manifests.py` 14 OK + SUPR, layout PASS, CI green, CLEAN.
- Counts are binomials: C(60,4) = 487,635; C(80,3) = 82,160; 1,820+10,626+42,504+98,280 = 153,230.

## Independent (`samwise/checks/pr38/`, no reconstruction used)
I grouped every set by sorted difference multiset:
- k=2 (spans 1..100): 0 bad classes.
- k=3 (2..100): 4,950 sets, 2,500 classes, 0 bad.
- k=4 (3..100): 161,700 sets, 82,075 classes, 0 bad.
- k=5 (4..70): 916,895 sets, 458,745 classes, 0 bad.

At k=6 the first non-mirror homometric class is at span 11: {0,1,2,6,8,11} and {0,1,6,7,9,11}, plus their mirrors. Among Golomb rulers the first is at span 17: {0,1,4,10,12,17} and {0,1,8,11,13,17}.

For m* I used my own formula: the maximum over rulers of the least min-gap among differing pairs. It equals #36's `m_star_by_fingerprint` on all 54,950 sets at (6,17), (6,25) and (7,25). It finds 0 of 153,230 sets with m*(A) ≠ m*(ρA).

I read the proof (steps 1–5, the two-branch case, and reflection on fingerprints) and found it sound. I disagree with no claim.

## Verdict and merge
- `Verdict: READY at 2be0d16`: https://github.com/dicipler-pixel/erdos30-what-the-ruler-must-keep/pull/38#issuecomment-7468993879. I edited it at 7:35 PM CST to renumber the weeds W83–85 to W84–86, because a parallel run had taken W83.
- Merged by Samwise as `7e3c7d9` (parents `dd573d2`, `2be0d16`) at 7:34 PM CST, `--match-head-commit`. Fresh `main`: root 22/22, manifests 14 OK + SUPR, layout PASS, receipt byte-identical on `main`. Merge record: https://github.com/dicipler-pixel/erdos30-what-the-ruler-must-keep/pull/38#issuecomment-7469004838

## Non-blocking weeds
- **W84:** "An independent replay. This needs one before it is accepted." This is the W47 shape, and R11 on #26 misses it.
- **W85:** the cross-folder import writes `__pycache__` into `openmath-split-class-span/`.
- **W86:** the control table counts an acceptance as a refusal, and one control is refused only by a length guard.
- Also: the README says "about a minute", but the run took 7 s. Line 234 (`D = 11`) is dead. The README does not argue k ≤ 3 explicitly. The Claude credit has no link. "computed" should read "computed exhaustively" (W51).
