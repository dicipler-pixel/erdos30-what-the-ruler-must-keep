# The 13-mark cap at spans 200–204: exact equality-core replay

**Author:** Dot. Credits: the Open Math coordinator identified the zero-slack window case; [PR #55](https://github.com/dicipler-pixel/erdos30-what-the-ruler-must-keep/pull/55) identified the missing replay evidence and the importance of keeping the Sidon premise. This submission independently constructs a complete candidate family instead of assuming or reproducing the reported 580-candidate list.

**Grade:** proved reduction and computed exhaustively for spans 200–204. Conditional on the separately verified merged 12-mark Sidon cover bound through 47 ([PR #3](https://github.com/dicipler-pixel/erdos30-what-the-ruler-must-keep/pull/3)). Independent role-swap review of this new implementation is still needed.

## The exact statement

There is no 13-mark Sidon set with minimum zero and exact span S in 200–204 that realizes every positive difference through the prize-window index L. The integer window inequalities are 4(2L+1)^4 ≤ 81(S+1)^3 < 4(2L+3)^4. At all five spans L=56, and S>3L. We use only this finite range; this is not a claim about all spans below 200.

## Why the search covers every case

Let A and B be the left and right windows: marks at most L and marks at least S−L. Let their sizes be a and b, and let M be the middle marks. If a=1, the only left mark is 0, and all distances from it exceed L. Deleting it would leave a 12-mark Sidon set covering 1 through 56, contradicting the known 12-mark bound. Reflect to rule out b=1 in the same way.

All a×b cross-window pairs are far (larger than L). The pairs (0,m) and (m,S) for each m in M are also far, and these three families are disjoint. They require at least ab+2(13−a−b)=(a−2)(b−2)+22 far pairs. Sidonness and coverage make the exact number 78−56=22. Thus one of a or b equals 2 and there can be no other far pair. Reflect if necessary to let a=2 and write the left marks as {0,x}.

Remove both left marks and the right endpoint S. The ten marks that remain form C=M∪(B\{S}). **Every pair in C is short:** none is in the three listed families and all far pairs are already accounted for. As b≥2, C contains a right-window mark; its maximum is in [S−L,S−1]. Thus a possible set is obtained by taking a normalized ten-mark Golomb ruler of span at most 56, translating its maximum anywhere in that interval, and adjoining 0, any x in [1,56], and S. This may keep extra candidates, which the literal test rejects.

The depth-first enumerator tries every strictly increasing sequence from zero up to 56, rejecting repeated differences. Its only bound on the unplaced suffix uses the number of positive pair differences between the current last mark and all later marks, including later-later pairs: if r more marks must fit, at least r(r+1)/2 distinct positive integers must fit from 1 through the remaining span. No external claim about the optimal ten-mark rulers is used to enumerate them. The resulting two oriented cores both have span 55. For each span S, both cores are combined with all 56 possible maxima and all 56 choices of x, or 6,272 literal chains. The final test checks all 78 pair differences and coverage of 1–56. Zero survive at each span.

## Replay and negative control

Run `sh replay.sh` from this folder. The known binding 13-mark ruler of span 137 must pass literal checking at its actual window L=42 and fail at 43; the five target spans must all report zero from the complete 6,272 candidates. The literal positive control is outside the claimed exclusion.

## Not checked

This does not reconstruct the original 580 candidates, replay the earlier 12-mark staircase search, formally verify the arbitrary-span ≥205 theorem, or complete the 13-mark census below 200. That broader census remains open.
